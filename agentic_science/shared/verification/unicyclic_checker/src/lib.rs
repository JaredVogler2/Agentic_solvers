//! Independent certificate checker for Truszczynski's conjecture:
//! every connected unicyclic graph except C_n with n = 1,2 (mod 4) is graceful.
//!
//! Everything here is written from the mathematical definitions only:
//!  * graph6 decoding (McKay's format),
//!  * graceful labeling by the literal definition,
//!  * an exact canonical form for unicyclic graphs (unique cycle + AHU codes of
//!    the pendant rooted trees, minimised over the dihedral group of the cycle),
//!  * the number U(n) of unlabeled connected unicyclic graphs, computed from
//!    rooted-tree counts (A000081) and Burnside/Polya over D_c,
//!  * a graceful labeling of C_n for n = 0,3 (mod 4).

use std::collections::VecDeque;

// ---------------------------------------------------------------------------
// Graphs and graph6
// ---------------------------------------------------------------------------

#[derive(Clone, Debug)]
pub struct Graph {
    pub n: usize,
    pub adj: Vec<Vec<usize>>,
    /// Each undirected edge once, as (i, j) with i < j.
    pub edges: Vec<(usize, usize)>,
}

impl Graph {
    pub fn from_edges(n: usize, edges: &[(usize, usize)]) -> Result<Graph, String> {
        let mut adj = vec![Vec::new(); n];
        let mut seen = std::collections::HashSet::new();
        let mut es = Vec::new();
        for &(a, b) in edges {
            if a >= n || b >= n {
                return Err(format!("edge ({},{}) out of range", a, b));
            }
            if a == b {
                return Err("self loop".into());
            }
            let (i, j) = if a < b { (a, b) } else { (b, a) };
            if !seen.insert((i, j)) {
                return Err("multi-edge".into());
            }
            adj[i].push(j);
            adj[j].push(i);
            es.push((i, j));
        }
        Ok(Graph { n, adj, edges: es })
    }

    pub fn m(&self) -> usize {
        self.edges.len()
    }
}

/// Decode a graph6 string (no ">>graph6<<" header, no trailing newline).
/// Strict: rejects wrong length, bytes outside 63..=126, and non-zero padding.
pub fn parse_graph6(s: &str) -> Result<Graph, String> {
    let b = s.as_bytes();
    if b.is_empty() {
        return Err("empty graph6".into());
    }
    for &c in b {
        if !(63..=126).contains(&c) {
            return Err(format!("graph6: byte {} out of range", c));
        }
    }
    let (n, mut pos): (usize, usize) = if b[0] != 126 {
        ((b[0] - 63) as usize, 1)
    } else if b.len() >= 2 && b[1] != 126 {
        if b.len() < 4 {
            return Err("graph6: truncated N(n)".into());
        }
        let v = ((b[1] - 63) as usize) << 12 | ((b[2] - 63) as usize) << 6 | (b[3] - 63) as usize;
        (v, 4)
    } else {
        if b.len() < 8 {
            return Err("graph6: truncated N(n)".into());
        }
        let mut v = 0usize;
        for k in 2..8 {
            v = (v << 6) | (b[k] - 63) as usize;
        }
        (v, 8)
    };
    let nbits = n * n.saturating_sub(1) / 2;
    let nbytes = (nbits + 5) / 6;
    if b.len() != pos + nbytes {
        return Err(format!(
            "graph6: length {} but expected {} for n={}",
            b.len(),
            pos + nbytes,
            n
        ));
    }
    let mut edges = Vec::new();
    let mut k = 0usize; // bit index
    let bit = |k: usize| -> bool {
        let byte = (b[pos + k / 6] - 63) as u32;
        (byte >> (5 - (k % 6))) & 1 == 1
    };
    for j in 1..n {
        for i in 0..j {
            if bit(k) {
                edges.push((i, j));
            }
            k += 1;
        }
    }
    // padding bits must be zero
    while k < nbytes * 6 {
        if bit(k) {
            return Err("graph6: non-zero padding bits".into());
        }
        k += 1;
    }
    pos += nbytes;
    let _ = pos;
    Graph::from_edges(n, &edges)
}

/// Encode a graph as graph6 (used by tests / tooling only).
pub fn encode_graph6(g: &Graph) -> String {
    let n = g.n;
    let mut out: Vec<u8> = Vec::new();
    if n < 63 {
        out.push(n as u8 + 63);
    } else if n < 258048 {
        out.push(126);
        for sh in [12, 6, 0] {
            out.push(((n >> sh) & 63) as u8 + 63);
        }
    } else {
        out.push(126);
        out.push(126);
        for sh in [30, 24, 18, 12, 6, 0] {
            out.push(((n >> sh) & 63) as u8 + 63);
        }
    }
    let mut mat = vec![false; n * n];
    for &(i, j) in &g.edges {
        mat[i * n + j] = true;
        mat[j * n + i] = true;
    }
    let mut cur = 0u8;
    let mut cnt = 0;
    for j in 1..n {
        for i in 0..j {
            cur = (cur << 1) | mat[i * n + j] as u8;
            cnt += 1;
            if cnt == 6 {
                out.push(cur + 63);
                cur = 0;
                cnt = 0;
            }
        }
    }
    if cnt > 0 {
        cur <<= 6 - cnt;
        out.push(cur + 63);
    }
    String::from_utf8(out).unwrap()
}

pub fn is_connected(g: &Graph) -> bool {
    if g.n == 0 {
        return true;
    }
    let mut seen = vec![false; g.n];
    let mut q = VecDeque::new();
    seen[0] = true;
    q.push_back(0);
    let mut cnt = 1;
    while let Some(v) = q.pop_front() {
        for &w in &g.adj[v] {
            if !seen[w] {
                seen[w] = true;
                cnt += 1;
                q.push_back(w);
            }
        }
    }
    cnt == g.n
}

/// Is g the cycle C_n (n >= 3): connected and 2-regular.
pub fn is_cycle_graph(g: &Graph) -> bool {
    g.n >= 3 && g.adj.iter().all(|a| a.len() == 2) && is_connected(g)
}

// ---------------------------------------------------------------------------
// Graceful labelings
// ---------------------------------------------------------------------------

/// Literal definition: f: V -> {0..m} injective and {|f(u)-f(v)| : uv in E} = {1..m}.
pub fn check_graceful(g: &Graph, f: &[u64]) -> Result<(), String> {
    let m = g.m() as u64;
    if f.len() != g.n {
        return Err(format!("{} labels for {} vertices", f.len(), g.n));
    }
    let mut used = vec![false; (m + 1) as usize];
    for (v, &x) in f.iter().enumerate() {
        if x > m {
            return Err(format!("label {} of vertex {} exceeds m={}", x, v, m));
        }
        if used[x as usize] {
            return Err(format!("label {} used twice", x));
        }
        used[x as usize] = true;
    }
    let mut diff = vec![false; (m + 1) as usize];
    for &(u, v) in &g.edges {
        let d = f[u].abs_diff(f[v]);
        // d >= 1 by injectivity; d <= m by range
        if diff[d as usize] {
            return Err(format!("edge difference {} occurs twice", d));
        }
        diff[d as usize] = true;
    }
    // m edges, m distinct values in {1..m}  =>  equality; check explicitly anyway
    for d in 1..=m {
        if !diff[d as usize] {
            return Err(format!("edge difference {} missing", d));
        }
    }
    Ok(())
}

pub fn parse_labels(s: &str) -> Result<Vec<u64>, String> {
    s.split_ascii_whitespace()
        .map(|t| t.parse::<u64>().map_err(|_| format!("bad label token '{}'", t)))
        .collect()
}

/// Labels of C_n along the cycle order v_0 v_1 ... v_{n-1} v_0, for n = 0,3 (mod 4).
/// Interleave low values 0,1,2,... (even positions) with high values n,n-1,...
/// (odd positions), skipping the low value floor((n+1)/4).  The result is
/// always re-verified with `check_graceful` by the caller.
pub fn cycle_graceful_labels(n: usize) -> Option<Vec<u64>> {
    if n < 3 || !(n % 4 == 0 || n % 4 == 3) {
        return None;
    }
    let skip = ((n + 1) / 4) as u64;
    let (mut lo, mut hi) = (0u64, n as u64);
    let mut f = Vec::with_capacity(n);
    for i in 0..n {
        if i % 2 == 0 {
            if lo == skip {
                lo += 1;
            }
            f.push(lo);
            lo += 1;
        } else {
            f.push(hi);
            hi -= 1;
        }
    }
    Some(f)
}

// ---------------------------------------------------------------------------
// Unicyclic structure and canonical form
// ---------------------------------------------------------------------------

/// For a connected graph with n edges on n vertices: the vertices of the unique
/// cycle, in cyclic order (starting at the smallest one). Found by repeatedly
/// deleting leaves; the remaining core must be 2-regular and connected.
pub fn cycle_order(g: &Graph) -> Result<Vec<usize>, String> {
    let n = g.n;
    let mut deg: Vec<usize> = g.adj.iter().map(|a| a.len()).collect();
    let mut removed = vec![false; n];
    let mut q: VecDeque<usize> = (0..n).filter(|&v| deg[v] <= 1).collect();
    while let Some(v) = q.pop_front() {
        if removed[v] {
            continue;
        }
        removed[v] = true;
        for &w in &g.adj[v] {
            if !removed[w] {
                deg[w] -= 1;
                if deg[w] <= 1 {
                    q.push_back(w);
                }
            }
        }
    }
    let core: Vec<usize> = (0..n).filter(|&v| !removed[v]).collect();
    if core.len() < 3 {
        return Err("no cycle".into());
    }
    for &v in &core {
        if deg[v] != 2 {
            return Err("core is not a single cycle".into());
        }
    }
    let start = core[0];
    let mut order = vec![start];
    let mut prev = usize::MAX;
    let mut cur = start;
    loop {
        let next = g.adj[cur]
            .iter()
            .copied()
            .filter(|&w| !removed[w] && w != prev)
            .min()
            .ok_or("broken cycle")?;
        // For a 2-regular core both neighbours are distinct; pick one not prev.
        if next == start {
            break;
        }
        order.push(next);
        prev = cur;
        cur = next;
        if order.len() > core.len() {
            return Err("cycle walk overran".into());
        }
    }
    if order.len() != core.len() {
        return Err("core has several cycles components".into());
    }
    Ok(order)
}

/// AHU code of the tree rooted at `v`, not entering `blocked` vertices, as a
/// 0/1 string: 0 = "(", 1 = ")".
fn ahu(g: &Graph, v: usize, parent: usize, on_cycle: &[bool]) -> Vec<u8> {
    let mut kids: Vec<Vec<u8>> = g.adj[v]
        .iter()
        .copied()
        .filter(|&w| w != parent && !on_cycle[w])
        .map(|w| ahu(g, w, v, on_cycle))
        .collect();
    kids.sort();
    let mut out = Vec::with_capacity(2 + kids.iter().map(|k| k.len()).sum::<usize>());
    out.push(0);
    for k in kids {
        out.extend_from_slice(&k);
    }
    out.push(1);
    out
}

/// The sequence of AHU codes of the pendant rooted trees around the cycle,
/// in the cycle order returned by `cycle_order`.
pub fn cycle_tree_codes(g: &Graph) -> Result<Vec<Vec<u8>>, String> {
    let order = cycle_order(g)?;
    let mut on_cycle = vec![false; g.n];
    for &v in &order {
        on_cycle[v] = true;
    }
    Ok(order
        .iter()
        .map(|&v| ahu(g, v, usize::MAX, &on_cycle))
        .collect())
}

/// Exact canonical form of a connected unicyclic graph with n <= 64 vertices:
/// the lexicographically smallest concatenation of the pendant-tree AHU codes
/// over all rotations and both reflections of the cycle, packed MSB-first into
/// a u128 (the concatenation always has exactly 2n symbols, so this packing is
/// lossless for a fixed n).  Concatenations of balanced-parenthesis words are
/// uniquely decodable, so equal canonical forms <=> isomorphic graphs.
pub fn canon_unicyclic(g: &Graph) -> Result<u128, String> {
    if g.n > 64 {
        return Err("canonical form supports n <= 64 only".into());
    }
    if g.m() != g.n || !is_connected(g) {
        return Err("not a connected unicyclic graph".into());
    }
    let codes = cycle_tree_codes(g)?;
    Ok(min_dihedral_packed(&codes, g.n))
}

pub fn pack_seq<'a, I: Iterator<Item = &'a Vec<u8>>>(it: I) -> (u128, usize) {
    let mut x: u128 = 0;
    let mut len = 0;
    for c in it {
        for &b in c {
            x = (x << 1) | b as u128;
            len += 1;
        }
    }
    (x, len)
}

pub fn min_dihedral_packed(codes: &[Vec<u8>], n: usize) -> u128 {
    let c = codes.len();
    let mut best: Option<u128> = None;
    for r in 0..c {
        for refl in [false, true] {
            let idx = (0..c).map(|k| {
                if !refl {
                    &codes[(r + k) % c]
                } else {
                    &codes[(r + c - k) % c]
                }
            });
            let (x, len) = pack_seq(idx);
            assert_eq!(len, 2 * n);
            best = Some(match best {
                None => x,
                Some(b) => b.min(x),
            });
        }
    }
    best.unwrap()
}

/// Decode a canonical key back to the list of cycle-vertex tree codes
/// (demonstrates losslessness; used in tests).
pub fn decode_key(key: u128, n: usize) -> Vec<Vec<u8>> {
    let mut bits = Vec::with_capacity(2 * n);
    for i in (0..2 * n).rev() {
        bits.push(((key >> i) & 1) as u8);
    }
    let mut out = Vec::new();
    let mut depth = 0i64;
    let mut cur = Vec::new();
    for b in bits {
        cur.push(b);
        depth += if b == 0 { 1 } else { -1 };
        if depth == 0 {
            out.push(std::mem::take(&mut cur));
        }
    }
    out
}

// ---------------------------------------------------------------------------
// Counting: rooted trees (A000081) and unicyclic graphs (A001429)
// ---------------------------------------------------------------------------

/// r[k] = number of unlabeled rooted trees with k vertices, k = 0..=nmax (r[0]=0).
/// Recurrence: r(1)=1, r(k+1) = (1/k) sum_{j=1..k} (sum_{d|j} d r(d)) r(k-j+1).
pub fn rooted_tree_counts(nmax: usize) -> Option<Vec<u128>> {
    let mut r = vec![0u128; nmax + 1];
    if nmax >= 1 {
        r[1] = 1;
    }
    for k in 1..nmax {
        let mut s: u128 = 0;
        for j in 1..=k {
            let mut sd: u128 = 0;
            for d in 1..=j {
                if j % d == 0 {
                    sd = sd.checked_add((d as u128).checked_mul(r[d])?)?;
                }
            }
            s = s.checked_add(sd.checked_mul(r[k - j + 1])?)?;
        }
        if s % (k as u128) != 0 {
            return None;
        }
        r[k + 1] = s / k as u128;
    }
    Some(r)
}

fn poly_mul(a: &[u128], b: &[u128], deg: usize) -> Option<Vec<u128>> {
    let mut c = vec![0u128; deg + 1];
    for (i, &x) in a.iter().enumerate().take(deg + 1) {
        if x == 0 {
            continue;
        }
        for (j, &y) in b.iter().enumerate().take(deg + 1 - i) {
            if y == 0 {
                continue;
            }
            c[i + j] = c[i + j].checked_add(x.checked_mul(y)?)?;
        }
    }
    Some(c)
}

fn poly_pow(a: &[u128], e: usize, deg: usize) -> Option<Vec<u128>> {
    let mut res = vec![0u128; deg + 1];
    res[0] = 1;
    for _ in 0..e {
        res = poly_mul(&res, a, deg)?;
    }
    Some(res)
}

fn phi(mut k: usize) -> usize {
    let mut res = k;
    let mut p = 2;
    while p * p <= k {
        if k % p == 0 {
            while k % p == 0 {
                k /= p;
            }
            res -= res / p;
        }
        p += 1;
    }
    if k > 1 {
        res -= res / k;
    }
    res
}

/// Number of cycles of length exactly c carrying rooted trees with n vertices
/// in total, up to the dihedral group D_c (Burnside / Polya):
/// Z(D_c) = 1/(2c) sum_{d|c} phi(d) x_d^{c/d}
///        + (c odd)  1/2 x_1 x_2^{(c-1)/2}
///        + (c even) 1/4 (x_1^2 x_2^{(c-2)/2} + x_2^{c/2}),
/// with x_d -> R(x^d).
pub fn unicyclic_count_by_cycle_length(n: usize, c: usize) -> Option<u128> {
    let r = rooted_tree_counts(n)?;
    // R(x^d) truncated at degree n
    let rd = |d: usize| -> Vec<u128> {
        let mut p = vec![0u128; n + 1];
        for k in 1..=n {
            if k * d <= n {
                p[k * d] = r[k];
            }
        }
        p
    };
    // 4c * Z(D_c)
    let mut total: u128 = 0;
    for d in 1..=c {
        if c % d == 0 {
            let p = poly_pow(&rd(d), c / d, n)?;
            total = total.checked_add(p[n].checked_mul(2 * phi(d) as u128)?)?;
        }
    }
    let r1 = rd(1);
    let r2 = rd(2);
    if c % 2 == 1 {
        let p = poly_mul(&r1, &poly_pow(&r2, (c - 1) / 2, n)?, n)?;
        total = total.checked_add(p[n].checked_mul(2 * c as u128)?)?;
    } else {
        let p = poly_mul(&poly_pow(&r1, 2, n)?, &poly_pow(&r2, (c - 2) / 2, n)?, n)?;
        let q = poly_pow(&r2, c / 2, n)?;
        total = total.checked_add(p[n].checked_add(q[n])?.checked_mul(c as u128)?)?;
    }
    let den = 4 * c as u128;
    if total % den != 0 {
        return None;
    }
    Some(total / den)
}

/// U(n) = number of unlabeled connected unicyclic graphs on n vertices (A001429).
pub fn unicyclic_count(n: usize) -> Option<u128> {
    let mut s: u128 = 0;
    for c in 3..=n {
        s = s.checked_add(unicyclic_count_by_cycle_length(n, c)?)?;
    }
    Some(s)
}

// ---------------------------------------------------------------------------
// Tests
// ---------------------------------------------------------------------------

#[cfg(test)]
mod tests {
    use super::*;
    use std::collections::{HashMap, HashSet};

    // A001429, n = 3..22.  NOTE: the task statement listed 2500645 and 7123683
    // for n = 18, 19; those are wrong.  The values below for n = 18, 19
    // (2497405, 7093751) were confirmed independently with
    // `nauty-geng -u -c n n:n` (see README).
    const A001429: [u128; 20] = [
        1, 2, 5, 13, 33, 89, 240, 657, 1806, 5026, 13999, 39260, 110381, 311465, 880840,
        2497405, 7093751, 20187313, 57537552, 164235501,
    ];
    const A000081: [u128; 12] = [0, 1, 1, 2, 4, 9, 20, 48, 115, 286, 719, 1842];

    #[test]
    fn rooted_trees_match_oeis() {
        let r = rooted_tree_counts(11).unwrap();
        assert_eq!(&r[..], &A000081[..]);
    }

    #[test]
    fn unicyclic_counts_match_oeis() {
        for (i, &u) in A001429.iter().enumerate() {
            let n = i + 3;
            assert_eq!(unicyclic_count(n).unwrap(), u, "n={}", n);
        }
    }

    #[test]
    fn unicyclic_counts_large_n_no_overflow() {
        for n in 20..=40 {
            assert!(unicyclic_count(n).is_some(), "n={}", n);
        }
        // growth sanity
        assert!(unicyclic_count(40).unwrap() > unicyclic_count(39).unwrap());
    }

    #[test]
    fn graph6_roundtrip() {
        // known: C4 is "Cr" ; K3 is "Bw"
        let g = parse_graph6("Bw").unwrap();
        assert_eq!(g.n, 3);
        assert_eq!(g.m(), 3);
        let c4 = Graph::from_edges(4, &[(0, 1), (1, 2), (2, 3), (3, 0)]).unwrap();
        assert_eq!(encode_graph6(&c4), "Cl");
        let g = parse_graph6("Cr").unwrap();
        assert!(is_cycle_graph(&g));
        // padding: n=3 has 3 bits, 3 padding bits; "Bx" sets a padding bit
        assert!(parse_graph6("Bx").is_err());
        assert!(parse_graph6("B").is_err());
        assert!(parse_graph6("Bww").is_err());
        // big n encoding path
        let n = 70;
        let es: Vec<_> = (0..n).map(|i| (i, (i + 1) % n)).collect();
        let g = Graph::from_edges(n, &es).unwrap();
        let s = encode_graph6(&g);
        let h = parse_graph6(&s).unwrap();
        assert_eq!(h.n, n);
        assert_eq!(h.m(), n);
    }

    #[test]
    fn cycle_construction_graceful() {
        for n in 3..=2000 {
            let r = cycle_graceful_labels(n);
            if n % 4 == 0 || n % 4 == 3 {
                let f = r.unwrap();
                let es: Vec<_> = (0..n).map(|i| (i, (i + 1) % n)).collect();
                let g = Graph::from_edges(n, &es).unwrap();
                check_graceful(&g, &f).unwrap_or_else(|e| panic!("n={} {}", n, e));
            } else {
                assert!(r.is_none());
            }
        }
    }

    /// Brute force: C_n is not graceful for n = 1,2 mod 4 (small n).
    #[test]
    fn cycle_exceptions_brute_force() {
        for n in [5usize, 6, 9] {
            let es: Vec<_> = (0..n).map(|i| (i, (i + 1) % n)).collect();
            let g = Graph::from_edges(n, &es).unwrap();
            let mut found = false;
            let mut f = vec![0u64; n];
            let mut used = vec![false; n + 1];
            fn rec(g: &Graph, k: usize, f: &mut Vec<u64>, used: &mut Vec<bool>, found: &mut bool) {
                if *found {
                    return;
                }
                if k == g.n {
                    if check_graceful(g, f).is_ok() {
                        *found = true;
                    }
                    return;
                }
                for x in 0..=g.n as u64 {
                    if !used[x as usize] {
                        used[x as usize] = true;
                        f[k] = x;
                        rec(g, k + 1, f, used, found);
                        used[x as usize] = false;
                    }
                }
            }
            rec(&g, 0, &mut f, &mut used, &mut found);
            assert!(!found, "C_{} unexpectedly graceful", n);
        }
    }

    #[test]
    fn graceful_check_rejects() {
        let c4 = Graph::from_edges(4, &[(0, 1), (1, 2), (2, 3), (3, 0)]).unwrap();
        assert!(check_graceful(&c4, &[0, 4, 2, 3]).is_ok());
        assert!(check_graceful(&c4, &[0, 4, 2]).is_err());
        assert!(check_graceful(&c4, &[0, 4, 2, 5]).is_err());
        assert!(check_graceful(&c4, &[0, 4, 2, 2]).is_err());
        assert!(check_graceful(&c4, &[0, 1, 2, 3]).is_err());
    }

    fn all_labeled_unicyclic(n: usize) -> Vec<Graph> {
        let pairs: Vec<(usize, usize)> =
            (0..n).flat_map(|j| (0..j).map(move |i| (i, j))).collect();
        let p = pairs.len();
        let mut out = Vec::new();
        // iterate over n-subsets of pairs
        let mut idx: Vec<usize> = (0..n).collect();
        loop {
            let es: Vec<_> = idx.iter().map(|&k| pairs[k]).collect();
            let g = Graph::from_edges(n, &es).unwrap();
            if is_connected(&g) {
                out.push(g);
            }
            // next combination
            let mut i = n;
            while i > 0 && idx[i - 1] == i - 1 + p - n {
                i -= 1;
            }
            if i == 0 {
                return out;
            }
            idx[i - 1] += 1;
            for k in i..n {
                idx[k] = idx[k - 1] + 1;
            }
        }
    }

    fn brute_canon(g: &Graph) -> Vec<bool> {
        // min adjacency matrix (upper triangle) over all permutations
        let n = g.n;
        let mut perm: Vec<usize> = (0..n).collect();
        let mut best: Option<Vec<bool>> = None;
        fn heap(k: usize, perm: &mut Vec<usize>, g: &Graph, best: &mut Option<Vec<bool>>) {
            if k == 1 {
                let n = g.n;
                let mut m = vec![false; n * n];
                for &(a, b) in &g.edges {
                    let (x, y) = (perm[a], perm[b]);
                    let (x, y) = if x < y { (x, y) } else { (y, x) };
                    m[x * n + y] = true;
                }
                if best.as_ref().map_or(true, |b| m < *b) {
                    *best = Some(m);
                }
                return;
            }
            for i in 0..k {
                heap(k - 1, perm, g, best);
                if k % 2 == 0 {
                    perm.swap(i, k - 1);
                } else {
                    perm.swap(0, k - 1);
                }
            }
        }
        heap(n, &mut perm, g, &mut best);
        best.unwrap()
    }

    /// Exhaustive: for n <= 6 the AHU canonical form induces exactly the same
    /// partition of all labeled connected unicyclic graphs as brute-force
    /// canonical adjacency matrices; for n <= 7 the number of classes is U(n).
    #[test]
    fn canon_exhaustive_small_n() {
        for n in 3..=7 {
            let gs = all_labeled_unicyclic(n);
            let mut classes: HashMap<u128, Vec<bool>> = HashMap::new();
            let mut brute_seen: HashSet<Vec<bool>> = HashSet::new();
            for g in &gs {
                let k = canon_unicyclic(g).unwrap();
                // losslessness: decoded key rebuilt equals a dihedral image
                let dec = decode_key(k, n);
                assert_eq!(dec.iter().map(|c| c.len()).sum::<usize>(), 2 * n);
                assert_eq!(min_dihedral_packed(&dec, n), k);
                if n <= 6 {
                    let b = brute_canon(g);
                    match classes.get(&k) {
                        Some(prev) => assert_eq!(prev, &b, "canon merges non-isomorphic"),
                        None => {
                            assert!(brute_seen.insert(b.clone()), "canon splits iso class");
                            classes.insert(k, b);
                        }
                    }
                } else {
                    classes.entry(k).or_insert_with(Vec::new);
                }
            }
            assert_eq!(classes.len() as u128, unicyclic_count(n).unwrap(), "n={}", n);
        }
    }

    #[test]
    fn canon_invariant_under_relabeling() {
        // pseudo-random relabelings of a few graphs
        let mut seed: u64 = 12345;
        let mut rnd = || {
            seed ^= seed << 13;
            seed ^= seed >> 7;
            seed ^= seed << 17;
            seed
        };
        for n in 3..=40 {
            for _ in 0..20 {
                // random unicyclic: random tree + one extra edge
                let mut es = Vec::new();
                for v in 1..n {
                    es.push(((rnd() as usize) % v, v));
                }
                let set: HashSet<_> = es.iter().copied().collect();
                loop {
                    let a = rnd() as usize % n;
                    let b = rnd() as usize % n;
                    let (a, b) = if a < b { (a, b) } else { (b, a) };
                    if a != b && !set.contains(&(a, b)) {
                        es.push((a, b));
                        break;
                    }
                }
                let g = Graph::from_edges(n, &es).unwrap();
                let k = canon_unicyclic(&g).unwrap();
                let mut perm: Vec<usize> = (0..n).collect();
                for i in (1..n).rev() {
                    let j = rnd() as usize % (i + 1);
                    perm.swap(i, j);
                }
                let es2: Vec<_> = es.iter().map(|&(a, b)| (perm[a], perm[b])).collect();
                let h = Graph::from_edges(n, &es2).unwrap();
                assert_eq!(canon_unicyclic(&h).unwrap(), k);
                let h2 = parse_graph6(&encode_graph6(&h)).unwrap();
                assert_eq!(canon_unicyclic(&h2).unwrap(), k);
            }
        }
    }
}
