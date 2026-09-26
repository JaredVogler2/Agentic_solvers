//! Built-in self-tests (`tree_label_checker selftest [nmax]`).
//!
//! 1. SHA-256: NIST vectors for both back ends; the two back ends agree on
//!    random inputs split at random points.
//! 2. Tree counting: Otter == centroid count for n <= 64, and equal to the
//!    published OEIS A000055 / A000081 values for n <= 30 (the published values
//!    are used only here, never by the checker's verdict).
//! 3. Canonical form, exhaustively: for every labeled tree on n <= nmax
//!    vertices (all n^(n-2) Pruefer sequences), rooted at two different vertices,
//!    the key does not depend on the root, and the number of distinct keys is
//!    t(n). So the key is invariant (else > t(n) keys) and complete (else
//!    < t(n)) on all trees with n <= nmax. decode() inverts every key.
//! 4. Canonical form, randomised, 10 <= n <= 64: random trees under random
//!    vertex permutations and random roots keep their key; decode round trip.
//! 5. Labelings: for every tree with n <= 6 and every labeling in a range one
//!    wider than allowed, the fast checks agree with a naive, literal
//!    implementation (sorting / sets); every such tree has a labeling.
//! 6. Line parser and stream splitter: hand-written good and bad lines; lines
//!    split across reads of random sizes; random data vs naive newline search.

use std::collections::{BTreeSet, HashSet};
use std::io::Read;

use crate::labels;
use crate::otter;
use crate::sha256::{self, Sha256};
use crate::tree::{self, TreeWork, MAX_N};
use crate::{find_newline, Checker, Property, Pump, CAT_BAD_LABELING, CAT_FAIL_NONE, CAT_MALFORMED, CAT_NOT_TREE};

struct Rng(u64);
impl Rng {
    fn next(&mut self) -> u64 {
        self.0 = self.0.wrapping_add(0x9E37_79B9_7F4A_7C15);
        let mut z = self.0;
        z = (z ^ (z >> 30)).wrapping_mul(0xBF58_476D_1CE4_E5B9);
        z = (z ^ (z >> 27)).wrapping_mul(0x94D0_49BB_1331_11EB);
        z ^ (z >> 31)
    }
    fn below(&mut self, k: usize) -> usize {
        (self.next() % k as u64) as usize
    }
    fn shuffle<T>(&mut self, v: &mut [T]) {
        for i in (1..v.len()).rev() {
            let j = self.below(i + 1);
            v.swap(i, j);
        }
    }
}

struct Tally {
    checks: u64,
    failures: u64,
}
impl Tally {
    fn check(&mut self, ok: bool, what: impl FnOnce() -> String) {
        self.checks += 1;
        if !ok {
            self.failures += 1;
            if self.failures <= 40 {
                eprintln!("SELFTEST FAILURE: {}", what());
            }
        }
    }
}

pub fn run(nmax: usize) -> i32 {
    let mut t = Tally { checks: 0, failures: 0 };
    let t0 = std::time::Instant::now();
    test_sha(&mut t);
    eprintln!("[selftest] sha256 done ({} checks, {} failures)", t.checks, t.failures);
    test_counts(&mut t);
    eprintln!("[selftest] tree counts done ({} checks, {} failures)", t.checks, t.failures);
    test_lines(&mut t);
    test_stream(&mut t);
    eprintln!("[selftest] parser/stream done ({} checks, {} failures)", t.checks, t.failures);
    test_pruefer(&mut t, nmax);
    eprintln!("[selftest] exhaustive canonical-form test done ({} checks, {} failures)", t.checks, t.failures);
    test_random_invariance(&mut t);
    eprintln!("[selftest] random invariance done ({} checks, {} failures)", t.checks, t.failures);
    test_labels_bruteforce(&mut t, 6);
    eprintln!("[selftest] labeling brute force done ({} checks, {} failures)", t.checks, t.failures);
    println!(
        "{{\"selftest\":\"{}\",\"checks\":{},\"failures\":{},\"pruefer_nmax\":{},\"sha_ni\":{},\"seconds\":{:.1}}}",
        if t.failures == 0 { "PASS" } else { "FAIL" },
        t.checks,
        t.failures,
        nmax,
        sha256::ni_available(),
        t0.elapsed().as_secs_f64()
    );
    if t.failures == 0 {
        0
    } else {
        1
    }
}

// ------------------------------------------------------------------ SHA-256

fn sha_hex(data: &[u8], ni: bool) -> String {
    let mut h = Sha256::with_ni(ni);
    h.update(data);
    h.finish_hex()
}

fn test_sha(t: &mut Tally) {
    let million_a = vec![b'a'; 1_000_000];
    let vectors: [(&[u8], &str); 5] = [
        (b"", "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"),
        (b"abc", "ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad"),
        (
            b"abcdbcdecdefdefgefghfghighijhijkijkljklmklmnlmnomnopnopq",
            "248d6a61d20638b8e5c026930c3e6039a33ce45964ff2167f6ecedd419db06c1",
        ),
        (
            b"abcdefghbcdefghicdefghijdefghijkefghijklfghijklmghijklmnhijklmnoijklmnopjklmnopqklmnopqrlmnopqrsmnopqrstnopqrstu",
            "cf5b16a778af8380036ce59e7b0492370b249b11e8f07a51afac45037afee9d1",
        ),
        (&million_a, "cdc76e5c9914fb9281a1c7e284d73e67f1809a48a497200e046d39ccc7112cd0"),
    ];
    for ni in [false, true] {
        if ni && !sha256::ni_available() {
            continue;
        }
        for (data, want) in vectors.iter() {
            let got = sha_hex(data, ni);
            t.check(got == *want, || format!("sha256(ni={}) of {} bytes: got {} want {}", ni, data.len(), got, want));
        }
    }
    // back ends agree on random data fed in random pieces
    let mut rng = Rng(12345);
    for trial in 0..300 {
        let len = if trial < 200 { trial } else { rng.below(20000) };
        let data: Vec<u8> = (0..len).map(|_| rng.next() as u8).collect();
        let reference = sha_hex(&data, false);
        let mut h = Sha256::with_ni(true);
        let mut pos = 0;
        while pos < data.len() {
            let k = 1 + rng.below(200).min(data.len() - pos - 1);
            h.update(&data[pos..pos + k]);
            pos += k;
        }
        let got = h.finish_hex();
        t.check(got == reference, || format!("sha256 back ends disagree on {} random bytes", len));
    }
}

// ------------------------------------------------------------------ counts

fn test_counts(t: &mut Tally) {
    // OEIS A000055, n = 0..30 (published values; test only)
    const A000055: [u128; 31] = [
        1, 1, 1, 1, 2, 3, 6, 11, 23, 47, 106, 235, 551, 1301, 3159, 7741, 19320, 48629, 123867, 317955, 823065,
        2144505, 5623756, 14828074, 39299897, 104636890, 279793450, 751065460, 2023443032, 5469566585, 14830871802,
    ];
    // OEIS A000081, n = 0..30
    const A000081: [u128; 31] = [
        0, 1, 1, 2, 4, 9, 20, 48, 115, 286, 719, 1842, 4766, 12486, 32973, 87811, 235381, 634847, 1721159, 4688676,
        12826228, 35221832, 97055181, 268282855, 743724984, 2067174645, 5759636510, 16083734329, 45007066269,
        126186554308, 354426847597,
    ];
    let r = otter::rooted_counts(64);
    for n in 1..=30 {
        t.check(r[n] == A000081[n], || format!("r({}) = {} but A000081 says {}", n, r[n], A000081[n]));
        let o = otter::otter_t(n, &r);
        t.check(o == A000055[n], || format!("Otter t({}) = {} but A000055 says {}", n, o, A000055[n]));
    }
    for n in 1..=64 {
        let o = otter::otter_t(n, &r);
        let c = otter::centroid_t(n, &r);
        t.check(o == c, || format!("t({}): Otter {} != centroid {}", n, o, c));
    }
}

// ------------------------------------------------------------------ lines

fn test_lines(t: &mut Tally) {
    // (property, n, line, expected category or None for valid)
    let cases: Vec<(Property, usize, &str, Option<usize>)> = vec![
        (Property::Sem, 4, "0 1 1 1\t1 2 3 4", None), // the example in PROBLEM.md
        (Property::Sem, 4, "0 1 1 1\t2 1 3 4", Some(CAT_BAD_LABELING)), // sums 3,5,6
        (Property::Sem, 4, "0 1 1 1\t1 2 3 5", Some(CAT_BAD_LABELING)), // out of range
        (Property::Sem, 4, "0 1 1 1\t0 2 3 4", Some(CAT_BAD_LABELING)), // 0 not allowed for sem
        (Property::Sem, 4, "0 1 1 1\t1 2 2 4", Some(CAT_BAD_LABELING)), // not injective
        (Property::Sem, 4, "0 1 2 3\t1 3 2 4", Some(CAT_BAD_LABELING)), // path, sums 4,5,6 -> valid? see below
        (Property::Sem, 4, "0 1 2 3\t1 4 2 3", Some(CAT_BAD_LABELING)), // path sums 5,6,5
        (Property::Sem, 4, "0 1 2 3\t2 3 1 4", Some(CAT_BAD_LABELING)), // sums 5,4,5
        (Property::Sem, 4, "0 1 2 3\t1 3 2 4 ", Some(CAT_MALFORMED)),
        (Property::Sem, 4, "0 1 1 1 \t1 2 3 4", Some(CAT_MALFORMED)),
        (Property::Sem, 4, "0 1 1 1\t1 2 3 4\r", Some(CAT_MALFORMED)),
        (Property::Sem, 4, "0 1 1\t1 2 3 4", Some(CAT_MALFORMED)),
        (Property::Sem, 4, "0 1 1 1 1\t1 2 3 4", Some(CAT_MALFORMED)),
        (Property::Sem, 4, "0 1 1 1\t1 2 3", Some(CAT_MALFORMED)),
        (Property::Sem, 4, "0 1 1 1\t1 2 3 4 5", Some(CAT_MALFORMED)),
        (Property::Sem, 4, "0 1 1 1\t01 2 3 4", Some(CAT_MALFORMED)),
        (Property::Sem, 4, "0  1 1 1\t1 2 3 4", Some(CAT_MALFORMED)),
        (Property::Sem, 4, "0 1 1 1\t1 2 3 4\t5", Some(CAT_MALFORMED)),
        (Property::Sem, 4, "0 1 1 1\t\t1 2 3 4", Some(CAT_MALFORMED)),
        (Property::Sem, 4, "0 1 1 1 1 2 3 4", Some(CAT_MALFORMED)),
        (Property::Sem, 4, "0 1 1 1\t+1 2 3 4", Some(CAT_MALFORMED)),
        (Property::Sem, 4, "0 1 1 1\t-1 2 3 4", Some(CAT_MALFORMED)),
        (Property::Sem, 4, "0 1 1 1\t1 2 3 4000000", Some(CAT_MALFORMED)),
        (Property::Sem, 4, "", Some(CAT_MALFORMED)),
        (Property::Sem, 4, "\t", Some(CAT_MALFORMED)),
        (Property::Sem, 4, "FAIL\t0 1 1 1", Some(CAT_FAIL_NONE)),
        (Property::Sem, 4, "NONE\t0 1 1 1", Some(CAT_FAIL_NONE)),
        (Property::Odd, 4, "FAIL\t0 1 1 1", Some(CAT_FAIL_NONE)),
        (Property::Sem, 4, "0 1 1 5\t1 2 3 4", Some(CAT_NOT_TREE)), // parent out of range
        (Property::Sem, 4, "0 2 1 1\t1 2 3 4", Some(CAT_NOT_TREE)), // self parent
        (Property::Sem, 4, "0 0 1 1\t1 2 3 4", Some(CAT_NOT_TREE)), // two roots
        (Property::Sem, 4, "2 1 1 1\t1 2 3 4", Some(CAT_NOT_TREE)), // no root
        (Property::Sem, 4, "0 3 2 1\t1 2 3 4", Some(CAT_NOT_TREE)), // 2<->3 cycle
        (Property::Sem, 4, "0 3 4 2\t1 2 3 4", Some(CAT_NOT_TREE)), // 2->3->4->2 cycle
        (Property::Sem, 4, "2 0 2 2\t2 1 3 4", None),               // star, root = 2, centre label 1
        (Property::Sem, 4, "3 4 0 3\t1 4 2 3", None),               // path 1-3-4-2 labels 1,2,3,4 -> sums 3,5,7? no
        (Property::Odd, 4, "0 1 1 1\t0 1 3 5", None),
        (Property::Odd, 4, "0 1 1 1\t0 1 3 6", Some(CAT_BAD_LABELING)), // 6 > 2m-1 = 5
        (Property::Odd, 4, "0 1 1 1\t0 2 4 5", Some(CAT_BAD_LABELING)), // diffs 2,4,5
        (Property::Odd, 4, "0 1 1 1\t0 1 1 5", Some(CAT_BAD_LABELING)), // not injective
        (Property::Odd, 4, "0 1 2 3\t0 5 2 3", None),                   // path diffs 5,3,1
        (Property::Odd, 4, "0 1 2 3\t0 5 2 1", Some(CAT_BAD_LABELING)), // diffs 5,3,1? |1-2|=1 -> valid? see below
        (Property::Odd, 2, "0 1\t0 1", None),
        (Property::Odd, 2, "0 1\t1 0", None),
        (Property::Odd, 2, "0 1\t0 2", Some(CAT_BAD_LABELING)),
        (Property::Sem, 2, "0 1\t1 2", None),
        (Property::Sem, 2, "0 1\t2 1", None),
        (Property::Sem, 2, "0 1\t1 1", Some(CAT_BAD_LABELING)),
        (Property::Sem, 2, "2 0\t1 2", None),
        (Property::Sem, 2, "1 0\t1 2", Some(CAT_NOT_TREE)), // vertex 1 is its own parent
        (Property::Sem, 2, "0 0\t1 2", Some(CAT_NOT_TREE)),
        (Property::Sem, 2, "1 2\t1 2", Some(CAT_NOT_TREE)),
    ];
    for (prop, n, line, want) in cases {
        // Decide ground truth for the few cases annotated "see below" with the
        // naive implementation instead of trusting the annotation.
        let want = match line {
            "0 1 2 3\t1 3 2 4" | "3 4 0 3\t1 4 2 3" | "0 1 2 3\t0 5 2 1" => naive_line_category(prop, n, line),
            _ => want,
        };
        let mut ck = Checker::new(prop, n, otter::tree_count(n), 0);
        let got = ck.check_line(line.as_bytes()).err().map(|e| e.0);
        t.check(got == want, || format!("line {:?} ({:?}, n={}): category {:?}, expected {:?}", line, prop, n, got, want));
    }
}

/// Ground truth for a syntactically valid line whose tree is valid.
fn naive_line_category(prop: Property, n: usize, line: &str) -> Option<usize> {
    let (a, b) = line.split_once('\t').unwrap();
    let p: Vec<usize> = a.split(' ').map(|x| x.parse().unwrap()).collect();
    let f: Vec<i64> = b.split(' ').map(|x| x.parse().unwrap()).collect();
    let edges: Vec<(usize, usize)> = (1..=n).filter(|&i| p[i - 1] != 0).map(|i| (i, p[i - 1])).collect();
    let ok = match prop {
        Property::Sem => naive_sem(n, &edges, &f),
        Property::Odd => naive_odd(n, &edges, &f),
    };
    if ok {
        None
    } else {
        Some(CAT_BAD_LABELING)
    }
}

// ------------------------------------------------------------------ stream

struct ChunkyReader {
    data: Vec<u8>,
    pos: usize,
    rng: Rng,
    max_chunk: usize,
}
impl Read for ChunkyReader {
    fn read(&mut self, buf: &mut [u8]) -> std::io::Result<usize> {
        if self.pos >= self.data.len() || buf.is_empty() {
            return Ok(0);
        }
        let k = (1 + self.rng.below(self.max_chunk)).min(buf.len()).min(self.data.len() - self.pos);
        buf[..k].copy_from_slice(&self.data[self.pos..self.pos + k]);
        self.pos += k;
        Ok(k)
    }
}

fn pump_text(text: &[u8], bufsize: usize, seed: u64, prop: Property, n: usize) -> (u64, u64, u64, bool, String) {
    let mut ck = Checker::new(prop, n, otter::tree_count(n), 5);
    let mut pump = Pump {
        buf: vec![0u8; bufsize],
        carry: 0,
        skipping: false,
        total_bytes: 0,
        sha: Some(Sha256::new()),
        progress: false,
        next_progress: u64::MAX,
        started: std::time::Instant::now(),
    };
    let mut r = ChunkyReader { data: text.to_vec(), pos: 0, rng: Rng(seed), max_chunk: 37 };
    pump.run(&mut r, &mut ck, None).unwrap();
    let unterminated = pump.finish(&mut ck);
    let sha = pump.sha.take().unwrap().finish_hex();
    (ck.lines, ck.valid, ck.invalid(), unterminated, sha)
}

fn test_stream(t: &mut Tally) {
    // All 6 trees on 6 vertices have sem labelings; build a stream by brute force.
    let n = 6;
    let lines = all_class_representatives(n)
        .into_iter()
        .map(|p| {
            let edges = parent_edges(&p);
            let f = first_labeling(n, &edges, Property::Sem).expect("labeling");
            format!(
                "{}\t{}\n",
                p.iter().map(|x| x.to_string()).collect::<Vec<_>>().join(" "),
                f.iter().map(|x| x.to_string()).collect::<Vec<_>>().join(" ")
            )
        })
        .collect::<Vec<_>>();
    let text: Vec<u8> = lines.concat().into_bytes();
    let reference_sha = sha_hex(&text, false);
    for seed in 0..50u64 {
        let bufsize = 40 + (seed as usize % 7) * 13;
        let (l, v, inv, unterm, sha) = pump_text(&text, bufsize, seed, Property::Sem, n);
        t.check(l == 6 && v == 6 && inv == 0 && !unterm, || format!("stream split test: lines {} valid {} invalid {}", l, v, inv));
        t.check(sha == reference_sha, || "stream sha mismatch".to_string());
    }
    // no final newline: still 6 lines, flagged unterminated
    let (l, v, _, unterm, _) = pump_text(&text[..text.len() - 1], 64, 7, Property::Sem, n);
    t.check(l == 6 && v == 6 && unterm, || "unterminated final line handling".to_string());
    // blank line, and a line longer than the buffer
    let mut bad = text.clone();
    bad.extend_from_slice(b"\n");
    bad.extend_from_slice(&[b'1'; 500]);
    bad.extend_from_slice(b"\n");
    bad.extend_from_slice(lines[0].as_bytes());
    let (l, v, inv, _, _) = pump_text(&bad, 64, 9, Property::Sem, n);
    t.check(l == 9 && v == 7 && inv == 2, || format!("blank/overlong line handling: lines {} valid {} invalid {}", l, v, inv));
    // newline finder vs naive
    let mut rng = Rng(99);
    for _ in 0..2000 {
        let len = rng.below(40);
        let v: Vec<u8> = (0..len).map(|_| if rng.below(6) == 0 { b'\n' } else { (rng.next() as u8) | 0x80 }).collect();
        let naive = v.iter().position(|&b| b == b'\n');
        t.check(find_newline(&v) == naive, || format!("find_newline mismatch on {:?}", v));
    }
}

// ------------------------------------------------------------------ trees

fn parent_edges(p: &[u32]) -> Vec<(usize, usize)> {
    (1..=p.len()).filter(|&i| p[i - 1] != 0).map(|i| (i, p[i - 1] as usize)).collect()
}

fn edges_to_parents(n: usize, edges: &[(usize, usize)], root: usize) -> Vec<u32> {
    let mut adj = vec![Vec::new(); n + 1];
    for &(a, b) in edges {
        adj[a].push(b);
        adj[b].push(a);
    }
    let mut parent = vec![u32::MAX; n + 1];
    parent[root] = 0;
    let mut queue = vec![root];
    let mut h = 0;
    while h < queue.len() {
        let v = queue[h];
        h += 1;
        for &u in &adj[v] {
            if parent[u] == u32::MAX && u != root {
                parent[u] = v as u32;
                queue.push(u);
            }
        }
    }
    parent[1..].to_vec()
}

fn pruefer_edges(seq: &[usize], n: usize) -> Vec<(usize, usize)> {
    let mut degree = vec![1usize; n + 1];
    for &x in seq {
        degree[x] += 1;
    }
    let mut edges = Vec::with_capacity(n - 1);
    for &x in seq {
        let leaf = (1..=n).find(|&v| degree[v] == 1).unwrap();
        edges.push((leaf, x));
        degree[leaf] -= 1;
        degree[x] -= 1;
    }
    let rest: Vec<usize> = (1..=n).filter(|&v| degree[v] == 1).collect();
    assert_eq!(rest.len(), 2);
    edges.push((rest[0], rest[1]));
    edges
}

fn key_of(tw: &mut TreeWork, p: &[u32]) -> Option<u128> {
    tw.load(p).ok()?;
    Some(tw.canonical())
}

/// One parent array per isomorphism class (via exhaustive Pruefer enumeration).
fn all_class_representatives(n: usize) -> Vec<Vec<u32>> {
    let mut tw = TreeWork::new(n);
    let mut seen = HashSet::new();
    let mut reps = Vec::new();
    let mut seq = vec![1usize; n.saturating_sub(2)];
    loop {
        let p = edges_to_parents(n, &pruefer_edges(&seq, n), 1);
        let k = key_of(&mut tw, &p).unwrap();
        if seen.insert(k) {
            reps.push(tree::decode(k, n).unwrap());
        }
        // next sequence in base n
        let mut i = 0;
        loop {
            if i == seq.len() {
                reps.sort();
                return reps;
            }
            if seq[i] < n {
                seq[i] += 1;
                break;
            }
            seq[i] = 1;
            i += 1;
        }
    }
}

fn test_pruefer(t: &mut Tally, nmax: usize) {
    for n in 2..=nmax.min(11) {
        let started = std::time::Instant::now();
        let mut tw = TreeWork::new(n);
        let mut keys: HashSet<u128> = HashSet::new();
        let mut seq = vec![1usize; n - 2];
        let mut labeled = 0u64;
        let mut root_mismatch = 0u64;
        'outer: loop {
            let edges = pruefer_edges(&seq, n);
            let p1 = edges_to_parents(n, &edges, 1);
            let pn = edges_to_parents(n, &edges, n);
            let k1 = key_of(&mut tw, &p1);
            let kn = key_of(&mut tw, &pn);
            labeled += 1;
            match (k1, kn) {
                (Some(a), Some(b)) => {
                    if a != b {
                        root_mismatch += 1;
                    }
                    keys.insert(a);
                }
                _ => root_mismatch += 1,
            }
            let mut i = 0;
            loop {
                if i == seq.len() {
                    break 'outer;
                }
                if seq[i] < n {
                    seq[i] += 1;
                    break;
                }
                seq[i] = 1;
                i += 1;
            }
        }
        let expect_labeled = (n as u64).pow((n - 2) as u32);
        t.check(labeled == expect_labeled, || format!("n={}: enumerated {} labeled trees, expected {}", n, labeled, expect_labeled));
        t.check(root_mismatch == 0, || format!("n={}: key depends on the root for {} labeled trees", n, root_mismatch));
        let tn = otter::tree_count(n);
        t.check(keys.len() as u128 == tn, || format!("n={}: {} distinct keys over all labeled trees, t(n) = {}", n, keys.len(), tn));
        for &k in &keys {
            let ok = tree::decode(k, n).and_then(|p| key_of(&mut tw, &p)) == Some(k);
            t.check(ok, || format!("n={}: decode round trip failed for key {:x}", n, k));
        }
        eprintln!(
            "[selftest]   n={}: {} labeled trees -> {} keys (t(n) = {}), {:.1}s",
            n,
            labeled,
            keys.len(),
            tn,
            started.elapsed().as_secs_f64()
        );
    }
}

fn test_random_invariance(t: &mut Tally) {
    let mut rng = Rng(2024);
    let mut sizes: Vec<usize> = (10..=MAX_N).collect();
    sizes.extend_from_slice(&[31, 32, 33, 63, 64, 64, 64]);
    for &n in &sizes {
        let mut tw = TreeWork::new(n);
        for trial in 0..60 {
            // random tree; a few structured ones
            let edges: Vec<(usize, usize)> = match trial {
                0 => (1..n).map(|i| (i, i + 1)).collect(),                    // path
                1 => (2..=n).map(|i| (1, i)).collect(),                        // star
                2 => (2..=n).map(|i| (i / 2, i)).collect(),                    // heap-shaped binary tree
                3 => (2..=n).map(|i| if i % 2 == 0 { (i - 1, i) } else { (i.saturating_sub(2).max(1), i) }).collect(),
                _ => {
                    let seq: Vec<usize> = (0..n - 2).map(|_| 1 + rng.below(n)).collect();
                    pruefer_edges(&seq, n)
                }
            };
            let r1 = 1 + rng.below(n);
            let p1 = edges_to_parents(n, &edges, r1);
            let k1 = key_of(&mut tw, &p1);
            t.check(k1.is_some(), || format!("n={} trial {}: generated tree rejected", n, trial));
            let k1 = match k1 {
                Some(k) => k,
                None => continue,
            };
            for _ in 0..3 {
                let mut perm: Vec<usize> = (0..=n).collect();
                rng.shuffle(&mut perm[1..]);
                let e2: Vec<(usize, usize)> = edges.iter().map(|&(a, b)| (perm[a], perm[b])).collect();
                let p2 = edges_to_parents(n, &e2, 1 + rng.below(n));
                let k2 = key_of(&mut tw, &p2);
                t.check(k2 == Some(k1), || format!("n={} trial {}: key changed under relabeling", n, trial));
            }
            let round = tree::decode(k1, n).and_then(|p| key_of(&mut tw, &p));
            t.check(round == Some(k1), || format!("n={} trial {}: decode round trip failed", n, trial));
        }
    }
}

// ------------------------------------------------------------------ labels

fn naive_sem(n: usize, edges: &[(usize, usize)], f: &[i64]) -> bool {
    let mut sorted = f.to_vec();
    sorted.sort();
    if sorted != (1..=n as i64).collect::<Vec<_>>() {
        return false; // not a bijection onto {1..n}
    }
    let mut sums: Vec<i64> = edges.iter().map(|&(a, b)| f[a - 1] + f[b - 1]).collect();
    sums.sort();
    sums.iter().enumerate().all(|(i, &s)| s == sums[0] + i as i64)
}

fn naive_odd(n: usize, edges: &[(usize, usize)], f: &[i64]) -> bool {
    let m = n as i64 - 1;
    if f.iter().any(|&x| x < 0 || x > 2 * m - 1) {
        return false;
    }
    if f.iter().collect::<BTreeSet<_>>().len() != n {
        return false;
    }
    let diffs: BTreeSet<i64> = edges.iter().map(|&(a, b)| (f[a - 1] - f[b - 1]).abs()).collect();
    let target: BTreeSet<i64> = (0..m).map(|k| 2 * k + 1).collect();
    diffs == target
}

fn first_labeling(n: usize, edges: &[(usize, usize)], prop: Property) -> Option<Vec<i64>> {
    let top = match prop {
        Property::Sem => n as i64,
        Property::Odd => 2 * (n as i64 - 1) - 1,
    };
    let lo = if prop == Property::Sem { 1 } else { 0 };
    let mut f = vec![lo; n];
    loop {
        let ok = match prop {
            Property::Sem => naive_sem(n, edges, &f),
            Property::Odd => naive_odd(n, edges, &f),
        };
        if ok {
            return Some(f);
        }
        let mut i = 0;
        loop {
            if i == n {
                return None;
            }
            if f[i] < top {
                f[i] += 1;
                break;
            }
            f[i] = lo;
            i += 1;
        }
    }
}

fn test_labels_bruteforce(t: &mut Tally, nmax: usize) {
    for n in 2..=nmax {
        for p in all_class_representatives(n) {
            let edges = parent_edges(&p);
            for prop in [Property::Sem, Property::Odd] {
                // labels range over one value beyond the allowed range on each side
                let (lo, hi): (i64, i64) = match prop {
                    Property::Sem => (0, n as i64 + 1),
                    Property::Odd => (0, 2 * (n as i64 - 1)),
                };
                let mut f = vec![lo; n];
                let mut valid = 0u64;
                let mut disagreements = 0u64;
                loop {
                    let fu: Vec<u32> = f.iter().map(|&x| x as u32).collect();
                    let fast = match prop {
                        Property::Sem => labels::check_sem(n, &p, &fu).is_ok(),
                        Property::Odd => labels::check_odd(n, &p, &fu).is_ok(),
                    };
                    let slow = match prop {
                        Property::Sem => naive_sem(n, &edges, &f),
                        Property::Odd => naive_odd(n, &edges, &f),
                    };
                    if fast != slow {
                        disagreements += 1;
                    }
                    if slow {
                        valid += 1;
                    }
                    let mut i = 0;
                    let done = loop {
                        if i == n {
                            break true;
                        }
                        if f[i] < hi {
                            f[i] += 1;
                            break false;
                        }
                        f[i] = lo;
                        i += 1;
                    };
                    if done {
                        break;
                    }
                }
                t.check(disagreements == 0, || format!("{:?} n={} tree {:?}: fast/naive disagree on {} labelings", prop, n, p, disagreements));
                t.check(valid > 0, || format!("{:?} n={} tree {:?}: no labeling found", prop, n, p));
            }
        }
    }
}
