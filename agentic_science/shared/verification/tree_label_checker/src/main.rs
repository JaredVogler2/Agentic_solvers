//! tree_label_checker: independent certificate checker for the claims
//! "every tree on n vertices is super edge-magic" (C1, `sem`) and
//! "every tree on n vertices is odd-graceful" (C2, `odd`).
//!
//! Written from the specification (labeling_conjectures/PROBLEM.md) only; it
//! shares no code or method with the certificate generator. std only.
//!
//! USAGE
//!   zstd -dc chunk.zst | tree_label_checker <sem|odd> <n> [OPTIONS]
//!   cat a b c          | tree_label_checker <sem|odd> <n> [OPTIONS]
//!   tree_label_checker <sem|odd> <n> [OPTIONS] FILE...
//!       FILEs are read in the given order as ONE concatenated stream (exactly
//!       like `cat`); a FILE ending in .zst is decompressed with `zstd -dc`.
//!       The report then also lists bytes and SHA-256 of every FILE.
//!   tree_label_checker otter <nmax>      t(n), n = 1..nmax (Otter; centroid cross-check)
//!   tree_label_checker canon <n>         stdin: parent arrays -> canonical key + canonical tree
//!   tree_label_checker selftest [nmax]   built-in tests (exhaustive over all labeled trees, n <= nmax, default 9)
//!
//! OPTIONS
//!   --no-sha        do not hash the input
//!   --examples K    keep up to K offending lines / duplicated trees in the report (default 10)
//!   --progress      progress messages on stderr
//!
//! INPUT (PROBLEM.md, "Certificate format"): one line per tree,
//!   p_1 ... p_n <TAB> f(1) ... f(n)
//! integers in canonical decimal (no sign, no leading zeros), separated by single
//! spaces, exactly one TAB, lines terminated by LF. Anything else is invalid;
//! `FAIL<TAB>...` / `NONE<TAB>...` lines are counted separately as invalid.
//!
//! CHECKS (per line): exactly n parent entries and n labels; the parent array
//! is a tree on vertices 1..n (entries in 0..n, no self-parent, exactly one
//! root, connected; hence n-1 edges and acyclic); the labeling satisfies the
//! definition of the property literally (labels.rs). Distinctness: every valid
//! line's tree gets an exact canonical key (tree.rs); keys are sorted and must
//! be pairwise distinct. Completeness: t(n) is computed here by Otter's formula
//! in exact integer arithmetic, cross-checked by a centroid count (otter.rs).
//!
//! VERDICT: PASS iff lines == t(n), every line is a valid certificate, the
//! canonical keys are pairwise distinct, and no input error occurred.
//! Soundness: distinct keys => pairwise non-isomorphic trees (the key is an
//! isomorphism invariant), and t(n) pairwise non-isomorphic trees on n
//! vertices are all trees on n vertices.
//!
//! In stdin mode the checker cannot see a failure of the producer (e.g. zstd):
//! run pipelines with `set -o pipefail`. In FILE mode zstd failures are
//! detected and force FAIL.
//!
//! OUTPUT: one JSON object on stdout. Exit status 0 = PASS, 1 = FAIL, 2 = usage error.

mod labels;
mod otter;
mod selftest;
mod sha256;
mod tree;

use std::io::{self, BufRead, Read, Write};
use std::process::{Command, Stdio};
use std::time::Instant;

use sha256::Sha256;
use tree::{TreeWork, MAX_N};

#[derive(Clone, Copy, Debug, PartialEq, Eq)]
pub enum Property {
    Sem,
    Odd,
}

impl Property {
    pub fn name(self) -> &'static str {
        match self {
            Property::Sem => "sem",
            Property::Odd => "odd",
        }
    }
}

const BUF_SIZE: usize = 1 << 22;
const MAX_SHOWN_BYTES: usize = 400;

// invalid-line categories
const CAT_FAIL_NONE: usize = 0;
const CAT_MALFORMED: usize = 1;
const CAT_NOT_TREE: usize = 2;
const CAT_BAD_LABELING: usize = 3;
const CAT_NAMES: [&str; 4] = ["fail_or_none", "malformed", "not_a_tree", "bad_labeling"];

// ---------------------------------------------------------------- parsing

#[derive(Clone, Copy, Debug, PartialEq, Eq)]
pub enum ParseError {
    Empty,
    BadChar,
    TooLong,
    LeadingZero,
    TooMany,
    TooFew,
}

fn parse_message(e: ParseError, labels: bool) -> &'static str {
    use ParseError::*;
    match (labels, e) {
        (false, Empty) => "malformed parent array: empty field, or trailing/extra space",
        (false, BadChar) => "malformed parent array: unexpected character (only digits and single spaces allowed)",
        (false, TooLong) => "malformed parent array: integer too long",
        (false, LeadingZero) => "malformed parent array: integer with a leading zero",
        (false, TooMany) => "malformed parent array: more than n entries (tree has the wrong number of vertices)",
        (false, TooFew) => "malformed parent array: fewer than n entries (tree has the wrong number of vertices)",
        (true, Empty) => "malformed labels: empty field, or trailing/extra space",
        (true, BadChar) => "malformed labels: unexpected character (only digits and single spaces allowed)",
        (true, TooLong) => "malformed labels: integer too long",
        (true, LeadingZero) => "malformed labels: integer with a leading zero",
        (true, TooMany) => "malformed labels: more than n labels",
        (true, TooFew) => "malformed labels: fewer than n labels",
    }
}

/// Parses exactly `n` canonical non-negative decimal integers separated by
/// single spaces (no leading/trailing space) into `out[..n]`.
pub fn parse_ints(s: &[u8], n: usize, out: &mut [u32]) -> Result<(), ParseError> {
    let len = s.len();
    let mut i = 0usize;
    let mut k = 0usize;
    loop {
        let st = i;
        let mut v: u32 = 0;
        while i < len {
            let c = s[i];
            if !c.is_ascii_digit() {
                break;
            }
            if i - st >= 6 {
                return Err(ParseError::TooLong);
            }
            v = v * 10 + (c - b'0') as u32;
            i += 1;
        }
        if i == st {
            return Err(if st == len { ParseError::Empty } else { ParseError::BadChar });
        }
        if s[st] == b'0' && i - st > 1 {
            return Err(ParseError::LeadingZero);
        }
        if k == n {
            return Err(ParseError::TooMany);
        }
        out[k] = v;
        k += 1;
        if i == len {
            break;
        }
        if s[i] != b' ' {
            return Err(ParseError::BadChar);
        }
        i += 1;
    }
    if k != n {
        return Err(ParseError::TooFew);
    }
    Ok(())
}

/// Position of the first LF in `s` (word-at-a-time scan).
#[inline]
fn find_newline(s: &[u8]) -> Option<usize> {
    const LO: u64 = 0x0101_0101_0101_0101;
    const HI: u64 = 0x8080_8080_8080_8080;
    const NL: u64 = 0x0a0a_0a0a_0a0a_0a0a;
    let mut i = 0usize;
    while i + 8 <= s.len() {
        let w = u64::from_le_bytes([s[i], s[i + 1], s[i + 2], s[i + 3], s[i + 4], s[i + 5], s[i + 6], s[i + 7]]);
        let x = w ^ NL;
        let t = x.wrapping_sub(LO) & !x & HI;
        if t != 0 {
            return Some(i + (t.trailing_zeros() / 8) as usize);
        }
        i += 8;
    }
    while i < s.len() {
        if s[i] == b'\n' {
            return Some(i);
        }
        i += 1;
    }
    None
}

// ---------------------------------------------------------------- key store

/// Canonical keys of all valid certificate lines. Keys have exactly 2n bits,
/// so for n <= 32 they are stored losslessly in 8 bytes each.
enum KeyStore {
    Narrow(Vec<u64>),
    Wide(Vec<u128>),
}

impl KeyStore {
    fn new(n: usize, expected: u128) -> KeyStore {
        let hint = expected.min(1u128 << 32) as usize + 16;
        if 2 * n <= 64 {
            let mut v: Vec<u64> = Vec::new();
            let _ = v.try_reserve_exact(hint);
            KeyStore::Narrow(v)
        } else {
            let mut v: Vec<u128> = Vec::new();
            let _ = v.try_reserve_exact(hint);
            KeyStore::Wide(v)
        }
    }
    fn len(&self) -> usize {
        match self {
            KeyStore::Narrow(v) => v.len(),
            KeyStore::Wide(v) => v.len(),
        }
    }
    #[inline]
    fn push(&mut self, key: u128) {
        match self {
            KeyStore::Narrow(v) => {
                assert!(key >> 64 == 0, "internal error: key does not fit 64 bits");
                v.push(key as u64)
            }
            KeyStore::Wide(v) => v.push(key),
        }
    }
    fn bytes_per_key(&self) -> usize {
        match self {
            KeyStore::Narrow(_) => 8,
            KeyStore::Wide(_) => 16,
        }
    }
    /// Sorts the keys; returns (duplicates, distinct, examples(key, multiplicity)).
    /// `duplicates` = number of stored keys equal to an earlier key.
    fn sort_and_count(&mut self, max_ex: usize) -> (u64, u64, Vec<(u128, u64)>) {
        fn go<T: Ord + Copy + Into<u128>>(v: &mut [T], max_ex: usize) -> (u64, u64, Vec<(u128, u64)>) {
            v.sort_unstable();
            let (mut dups, mut distinct) = (0u64, 0u64);
            let mut ex = Vec::new();
            let mut i = 0usize;
            while i < v.len() {
                let mut j = i + 1;
                while j < v.len() && v[j] == v[i] {
                    j += 1;
                }
                distinct += 1;
                let mult = (j - i) as u64;
                if mult > 1 {
                    dups += mult - 1;
                    if ex.len() < max_ex {
                        ex.push((v[i].into(), mult));
                    }
                }
                i = j;
            }
            (dups, distinct, ex)
        }
        match self {
            KeyStore::Narrow(v) => go(v, max_ex),
            KeyStore::Wide(v) => go(v, max_ex),
        }
    }
}

// ---------------------------------------------------------------- checker

struct Checker {
    prop: Property,
    n: usize,
    tw: TreeWork,
    p: [u32; MAX_N],
    f: [u32; MAX_N],
    lines: u64,
    valid: u64,
    by_cat: [u64; 4],
    examples: Vec<(u64, &'static str, Vec<u8>)>,
    max_examples: usize,
    keys: KeyStore,
    store_limit: usize,
    store_truncated: bool,
}

impl Checker {
    fn new(prop: Property, n: usize, expected: u128, max_examples: usize) -> Checker {
        let store_limit = expected.saturating_mul(2).saturating_add(1_000_000).min(usize::MAX as u128) as usize;
        Checker {
            prop,
            n,
            tw: TreeWork::new(n),
            p: [0; MAX_N],
            f: [0; MAX_N],
            lines: 0,
            valid: 0,
            by_cat: [0; 4],
            examples: Vec::new(),
            max_examples,
            keys: KeyStore::new(n, expected),
            store_limit,
            store_truncated: false,
        }
    }

    fn invalid(&self) -> u64 {
        self.by_cat.iter().sum()
    }

    /// Full check of one line (without its LF). Ok(canonical key of the tree)
    /// iff the line is a valid certificate.
    fn check_line(&mut self, line: &[u8]) -> Result<u128, (usize, &'static str)> {
        let n = self.n;
        if line.starts_with(b"FAIL\t") || line.starts_with(b"NONE\t") || line == b"FAIL" || line == b"NONE" {
            return Err((CAT_FAIL_NONE, "FAIL/NONE line: the search found no labeling for this tree"));
        }
        let tab = match line.iter().position(|&b| b == b'\t') {
            Some(t) => t,
            None => return Err((CAT_MALFORMED, "malformed line: no TAB between parent array and labels")),
        };
        let (left, right) = (&line[..tab], &line[tab + 1..]);
        parse_ints(left, n, &mut self.p).map_err(|e| (CAT_MALFORMED, parse_message(e, false)))?;
        parse_ints(right, n, &mut self.f).map_err(|e| (CAT_MALFORMED, parse_message(e, true)))?;
        self.tw.load(&self.p[..n]).map_err(|e| (CAT_NOT_TREE, e.message()))?;
        match self.prop {
            Property::Sem => labels::check_sem(n, &self.p[..n], &self.f[..n])
                .map_err(|e| (CAT_BAD_LABELING, labels::sem_message(e)))?,
            Property::Odd => labels::check_odd(n, &self.p[..n], &self.f[..n])
                .map_err(|e| (CAT_BAD_LABELING, labels::odd_message(e)))?,
        }
        Ok(self.tw.canonical())
    }

    #[inline]
    fn process_line(&mut self, line: &[u8]) {
        self.lines += 1;
        match self.check_line(line) {
            Ok(key) => {
                self.valid += 1;
                if self.keys.len() < self.store_limit {
                    self.keys.push(key);
                } else {
                    self.store_truncated = true;
                }
            }
            Err((cat, why)) => self.record_invalid(cat, why, line),
        }
    }

    fn record_invalid(&mut self, cat: usize, why: &'static str, line: &[u8]) {
        self.by_cat[cat] += 1;
        if self.examples.len() < self.max_examples {
            let shown = &line[..line.len().min(MAX_SHOWN_BYTES)];
            self.examples.push((self.lines, why, shown.to_vec()));
        }
    }
}

// ---------------------------------------------------------------- streaming

/// Splits the concatenation of all inputs into LF-terminated lines.
struct Pump {
    buf: Vec<u8>,
    carry: usize,
    skipping: bool,
    total_bytes: u64,
    sha: Option<Sha256>,
    progress: bool,
    next_progress: u64,
    started: Instant,
}

impl Pump {
    /// Reads `r` to EOF, feeding complete lines to `ck`. Bytes are also hashed
    /// into `file_sha` (per-input hash) and the global hash.
    fn run<R: Read>(&mut self, r: &mut R, ck: &mut Checker, mut file_sha: Option<&mut Sha256>) -> io::Result<u64> {
        let mut file_bytes = 0u64;
        loop {
            let nread = match r.read(&mut self.buf[self.carry..]) {
                Ok(0) => break,
                Ok(k) => k,
                Err(e) if e.kind() == io::ErrorKind::Interrupted => continue,
                Err(e) => return Err(e),
            };
            let fresh = &self.buf[self.carry..self.carry + nread];
            if let Some(h) = self.sha.as_mut() {
                h.update(fresh);
            }
            if let Some(h) = file_sha.as_deref_mut() {
                h.update(fresh);
            }
            file_bytes += nread as u64;
            self.total_bytes += nread as u64;
            let filled = self.carry + nread;
            let mut s = 0usize;
            while let Some(off) = find_newline(&self.buf[s..filled]) {
                if self.skipping {
                    self.skipping = false; // tail of an over-long line, already counted
                } else {
                    ck.process_line(&self.buf[s..s + off]);
                }
                s += off + 1;
            }
            if s == 0 && filled == self.buf.len() {
                // A single line longer than the buffer: certainly malformed.
                if !self.skipping {
                    ck.lines += 1;
                    let head = self.buf[..MAX_SHOWN_BYTES.min(self.buf.len())].to_vec();
                    ck.record_invalid(CAT_MALFORMED, "malformed line: longer than the input buffer", &head);
                    self.skipping = true;
                }
                self.carry = 0;
            } else {
                self.buf.copy_within(s..filled, 0);
                self.carry = filled - s;
            }
            if self.progress && ck.lines >= self.next_progress {
                let secs = self.started.elapsed().as_secs_f64();
                eprintln!(
                    "[tree_label_checker] {} lines, {} invalid, {:.0} s, {:.0} lines/s",
                    ck.lines,
                    ck.invalid(),
                    secs,
                    ck.lines as f64 / secs.max(1e-9)
                );
                self.next_progress = ck.lines + (1 << 24);
            }
        }
        Ok(file_bytes)
    }

    /// End of all input: a final line without LF is still a line.
    /// Returns true if there was such an unterminated final line.
    fn finish(&mut self, ck: &mut Checker) -> bool {
        if self.carry > 0 {
            if !self.skipping {
                let c = self.carry;
                ck.process_line(&self.buf[..c]);
            }
            self.carry = 0;
            true
        } else {
            false
        }
    }
}

// ---------------------------------------------------------------- JSON helpers

fn json_str(out: &mut String, bytes: &[u8]) {
    out.push('"');
    for &b in bytes {
        match b {
            b'"' => out.push_str("\\\""),
            b'\\' => out.push_str("\\\\"),
            b'\t' => out.push_str("\\t"),
            b'\n' => out.push_str("\\n"),
            b'\r' => out.push_str("\\r"),
            0x20..=0x7e => out.push(b as char),
            _ => out.push_str(&format!("\\u{:04x}", b)),
        }
    }
    out.push('"');
}

fn parent_array_string(p: &[u32]) -> String {
    p.iter().map(|x| x.to_string()).collect::<Vec<_>>().join(" ")
}

// ---------------------------------------------------------------- commands

fn usage_exit() -> ! {
    eprintln!(
        "usage:\n  zstd -dc FILE.zst | tree_label_checker <sem|odd> <n> [--no-sha] [--examples K] [--progress]\n  \
         tree_label_checker <sem|odd> <n> [OPTIONS] FILE...   (inputs concatenated; *.zst via `zstd -dc`)\n  \
         tree_label_checker otter <nmax>\n  tree_label_checker canon <n>\n  tree_label_checker selftest [nmax]\n\
         (2 <= n <= {})",
        MAX_N
    );
    std::process::exit(2);
}

fn parse_n(s: &str) -> usize {
    match s.parse::<usize>() {
        Ok(n) if (2..=MAX_N).contains(&n) => n,
        _ => {
            eprintln!("error: n must be an integer in 2..={}", MAX_N);
            usage_exit()
        }
    }
}

fn cmd_check(args: &[String]) -> i32 {
    let prop = match args[0].as_str() {
        "sem" => Property::Sem,
        "odd" => Property::Odd,
        _ => usage_exit(),
    };
    if args.len() < 2 {
        usage_exit();
    }
    let n = parse_n(&args[1]);
    let mut want_sha = true;
    let mut max_examples = 10usize;
    let mut progress = false;
    let mut files: Vec<String> = Vec::new();
    let mut i = 2;
    let mut opts_done = false;
    while i < args.len() {
        let a = &args[i];
        if !opts_done && a == "--" {
            opts_done = true;
        } else if !opts_done && a == "--no-sha" {
            want_sha = false;
        } else if !opts_done && a == "--progress" {
            progress = true;
        } else if !opts_done && a == "--examples" {
            i += 1;
            max_examples = args.get(i).and_then(|s| s.parse().ok()).unwrap_or_else(|| usage_exit());
        } else if !opts_done && a.starts_with("--") {
            eprintln!("error: unknown option {}", a);
            usage_exit();
        } else {
            files.push(a.clone());
        }
        i += 1;
    }

    let started = Instant::now();
    // Completeness target, computed here from Otter's formula (cross-checked).
    let expected = otter::tree_count(n);

    let mut ck = Checker::new(prop, n, expected, max_examples);
    let mut pump = Pump {
        buf: vec![0u8; BUF_SIZE],
        carry: 0,
        skipping: false,
        total_bytes: 0,
        sha: if want_sha { Some(Sha256::new()) } else { None },
        progress,
        next_progress: 1 << 24,
        started,
    };
    let sha_backend = pump.sha.as_ref().map(|h| h.backend()).unwrap_or("none");
    let mut input_errors: Vec<String> = Vec::new();
    let mut per_input: Vec<(String, u64, Option<String>)> = Vec::new();

    if files.is_empty() {
        let stdin = io::stdin();
        let mut lock = stdin.lock();
        if let Err(e) = pump.run(&mut lock, &mut ck, None) {
            input_errors.push(format!("stdin: read error: {}", e));
        }
    } else {
        for path in &files {
            let mut fsha = if want_sha { Some(Sha256::new()) } else { None };
            let result: Result<u64, String> = if path.ends_with(".zst") {
                match Command::new("zstd").arg("-dc").arg("--").arg(path).stdout(Stdio::piped()).spawn() {
                    Err(e) => Err(format!("{}: cannot start zstd: {}", path, e)),
                    Ok(mut child) => {
                        let mut out = child.stdout.take().expect("piped stdout");
                        let r = pump.run(&mut out, &mut ck, fsha.as_mut());
                        drop(out);
                        let status = child.wait();
                        match (r, status) {
                            (Err(e), _) => Err(format!("{}: read error: {}", path, e)),
                            (_, Err(e)) => Err(format!("{}: wait for zstd failed: {}", path, e)),
                            (Ok(_), Ok(st)) if !st.success() => Err(format!("{}: zstd failed ({})", path, st)),
                            (Ok(b), Ok(_)) => Ok(b),
                        }
                    }
                }
            } else {
                match std::fs::File::open(path) {
                    Err(e) => Err(format!("{}: cannot open: {}", path, e)),
                    Ok(mut fh) => pump.run(&mut fh, &mut ck, fsha.as_mut()).map_err(|e| format!("{}: read error: {}", path, e)),
                }
            };
            match result {
                Ok(b) => per_input.push((path.clone(), b, fsha.map(|h| h.finish_hex()))),
                Err(msg) => {
                    per_input.push((path.clone(), 0, None));
                    input_errors.push(msg);
                }
            }
        }
    }
    let unterminated = pump.finish(&mut ck);
    let read_secs = started.elapsed().as_secs_f64();

    // Distinctness: sort canonical keys, count repeats.
    let bytes_per_key = ck.keys.bytes_per_key();
    let stored = ck.keys.len() as u64;
    let (duplicates, distinct, dup_examples) = ck.keys.sort_and_count(max_examples);
    let total_secs = started.elapsed().as_secs_f64();

    let invalid = ck.invalid();
    let complete = ck.lines as u128 == expected;
    let all_valid = invalid == 0;
    let all_distinct = duplicates == 0 && !ck.store_truncated;
    let pass = complete && all_valid && all_distinct && input_errors.is_empty() && ck.lines > 0;

    // ---- report
    let mut o = String::with_capacity(4096);
    o.push('{');
    o.push_str(&format!("\"property\":\"{}\",\"n\":{},", prop.name(), n));
    o.push_str(&format!("\"lines\":{},\"expected\":{},", ck.lines, expected));
    o.push_str(&format!("\"valid\":{},\"invalid\":{},", ck.valid, invalid));
    o.push_str("\"invalid_by_category\":{");
    for (k, name) in CAT_NAMES.iter().enumerate() {
        if k > 0 {
            o.push(',');
        }
        o.push_str(&format!("\"{}\":{}", name, ck.by_cat[k]));
    }
    o.push_str("},\"invalid_examples\":[");
    for (k, (line_no, why, text)) in ck.examples.iter().enumerate() {
        if k > 0 {
            o.push(',');
        }
        o.push_str(&format!("{{\"line\":{},\"reason\":", line_no));
        json_str(&mut o, why.as_bytes());
        o.push_str(",\"text\":");
        json_str(&mut o, text);
        o.push('}');
    }
    o.push_str(&format!("],\"duplicates\":{},\"distinct_valid_trees\":{},", duplicates, distinct));
    o.push_str("\"duplicate_examples\":[");
    for (k, (key, mult)) in dup_examples.iter().enumerate() {
        if k > 0 {
            o.push(',');
        }
        let tree = tree::decode(*key, n).map(|p| parent_array_string(&p)).unwrap_or_else(|| "?".to_string());
        o.push_str(&format!("{{\"copies\":{},\"canonical_parent_array\":", mult));
        json_str(&mut o, tree.as_bytes());
        o.push('}');
    }
    o.push_str("],");
    o.push_str(&format!(
        "\"complete\":{},\"all_valid\":{},\"all_distinct\":{},\"verdict\":\"{}\",",
        complete,
        all_valid,
        all_distinct,
        if pass { "PASS" } else { "FAIL" }
    ));
    o.push_str(&format!(
        "\"unterminated_final_line\":{},\"key_store_truncated\":{},\"input_errors\":[",
        unterminated, ck.store_truncated
    ));
    for (k, e) in input_errors.iter().enumerate() {
        if k > 0 {
            o.push(',');
        }
        json_str(&mut o, e.as_bytes());
    }
    o.push_str(&format!("],\"bytes\":{},", pump.total_bytes));
    match pump.sha.take() {
        Some(h) => o.push_str(&format!("\"sha256\":\"{}\",", h.finish_hex())),
        None => o.push_str("\"sha256\":null,"),
    }
    o.push_str(&format!("\"sha_backend\":\"{}\",", sha_backend));
    if !files.is_empty() {
        o.push_str("\"inputs\":[");
        for (k, (path, b, h)) in per_input.iter().enumerate() {
            if k > 0 {
                o.push(',');
            }
            o.push_str("{\"path\":");
            json_str(&mut o, path.as_bytes());
            o.push_str(&format!(",\"bytes\":{},\"sha256\":", b));
            match h {
                Some(hx) => o.push_str(&format!("\"{}\"", hx)),
                None => o.push_str("null"),
            }
            o.push('}');
        }
        o.push_str("],");
    }
    o.push_str(&format!(
        "\"canonical_form\":\"centre-rooted AHU word, exact {}-bit key\",\"key_bytes\":{},\"keys_stored\":{},",
        2 * n,
        bytes_per_key,
        stored
    ));
    o.push_str(&format!(
        "\"read_check_seconds\":{:.3},\"total_seconds\":{:.3},\"lines_per_second\":{:.0},",
        read_secs,
        total_secs,
        ck.lines as f64 / read_secs.max(1e-9)
    ));
    match peak_rss_bytes() {
        Some(b) => o.push_str(&format!("\"peak_rss_bytes\":{}", b)),
        None => o.push_str("\"peak_rss_bytes\":null"),
    }
    o.push('}');
    let stdout = io::stdout();
    let mut w = stdout.lock();
    let _ = writeln!(w, "{}", o);
    let _ = w.flush();
    if pass {
        0
    } else {
        1
    }
}

/// Peak resident set size of this process (Linux /proc), if available.
fn peak_rss_bytes() -> Option<u64> {
    let status = std::fs::read_to_string("/proc/self/status").ok()?;
    let line = status.lines().find(|l| l.starts_with("VmHWM:"))?;
    let kb: u64 = line.split_whitespace().nth(1)?.parse().ok()?;
    Some(kb * 1024)
}

fn cmd_otter(args: &[String]) {
    let nmax: usize = args.get(1).and_then(|s| s.parse().ok()).unwrap_or(30);
    if !(1..=64).contains(&nmax) {
        eprintln!("error: nmax must be in 1..=64");
        std::process::exit(2);
    }
    let r = otter::rooted_counts(nmax);
    println!("n\tt(n)\tr(n)");
    for n in 1..=nmax {
        let t1 = otter::otter_t(n, &r);
        let t2 = otter::centroid_t(n, &r);
        assert_eq!(t1, t2, "Otter and centroid counts disagree at n = {}", n);
        println!("{}\t{}\t{}", n, t1, r[n]);
    }
}

fn cmd_canon(args: &[String]) {
    if args.len() < 2 {
        usage_exit();
    }
    let n = parse_n(&args[1]);
    let mut tw = TreeWork::new(n);
    let mut p = [0u32; MAX_N];
    let stdin = io::stdin();
    let stdout = io::stdout();
    let mut w = io::BufWriter::new(stdout.lock());
    for line in stdin.lock().split(b'\n') {
        let line = line.expect("read error");
        let field = match line.iter().position(|&b| b == b'\t') {
            Some(t) => &line[..t],
            None => &line[..],
        };
        let res = parse_ints(field, n, &mut p)
            .map_err(|e| parse_message(e, false))
            .and_then(|_| tw.load(&p[..n]).map_err(|e| e.message()));
        match res {
            Ok(_) => {
                let key = tw.canonical();
                let canon = tree::decode(key, n).expect("decode");
                let _ = writeln!(w, "{:032x}\t{}", key, parent_array_string(&canon));
            }
            Err(msg) => {
                let _ = writeln!(w, "ERROR\t{}", msg);
            }
        }
    }
}

fn main() {
    let args: Vec<String> = std::env::args().skip(1).collect();
    if args.is_empty() {
        usage_exit();
    }
    match args[0].as_str() {
        "sem" | "odd" => std::process::exit(cmd_check(&args)),
        "otter" => cmd_otter(&args),
        "canon" => cmd_canon(&args),
        "selftest" => {
            let nmax = args.get(1).and_then(|s| s.parse().ok()).unwrap_or(9);
            std::process::exit(selftest::run(nmax));
        }
        "-h" | "--help" | "help" => {
            let _ = usage_exit_ok();
        }
        _ => usage_exit(),
    }
}

fn usage_exit_ok() -> i32 {
    println!(
        "tree_label_checker <sem|odd> <n> [--no-sha] [--examples K] [--progress] [FILE...]\n\
         tree_label_checker otter <nmax> | canon <n> | selftest [nmax]\n\
         Reads certificate lines 'p_1 .. p_n<TAB>f(1) .. f(n)' (stdin, or FILEs concatenated),\n\
         prints a one-line JSON report; exit 0 = PASS, 1 = FAIL, 2 = usage error."
    );
    0
}

#[cfg(test)]
mod tests {
    /// `cargo test --release` runs the built-in self-tests (exhaustive up to n = 8).
    #[test]
    fn builtin_selftest() {
        assert_eq!(crate::selftest::run(8), 0);
    }
}
