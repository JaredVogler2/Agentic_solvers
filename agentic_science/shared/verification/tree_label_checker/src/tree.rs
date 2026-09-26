//! Tree validation and an exact canonical form for unlabeled trees.
//!
//! Canonical form ("centre AHU code")
//! ----------------------------------
//! Encode a rooted tree as a balanced parenthesis word, written as bits with
//! '(' = 1 and ')' = 0:
//!
//!     code(v) = 1 . code(c_1) . code(c_2) ... code(c_k) . 0
//!
//! where c_1..c_k are the children of v ordered so that their codes are
//! non-decreasing in lexicographic order of bit strings (a proper prefix sorts
//! first). A subtree with s vertices has a code of exactly 2s bits, and the code
//! can be parsed back into the rooted tree, so for rooted trees
//! code(T1, r1) = code(T2, r2)  <=>  (T1, r1) and (T2, r2) are isomorphic
//! (Aho-Hopcroft-Ullman).
//!
//! For an unrooted tree the centre (1 or 2 vertices, found by repeatedly
//! deleting all leaves) is preserved by every isomorphism.
//!   * one centre c:           key = code(T rooted at c)
//!   * centres c1 ~ c2 (edge): delete the central edge, giving rooted halves
//!     (A, c1) and (B, c2); key = min(code A, code B) . max(code A, code B)
//! The key always has exactly 2n bits, so it is stored losslessly in a u128
//! (n <= 64); it is returned as an integer whose binary expansion is the word.
//! Two trees on n vertices get the same key iff they are isomorphic: the key
//! is an isomorphism invariant (built only from invariant data with a total
//! order), and it determines the tree (a key is either one primitive balanced
//! word = unicentral, or two primitive words = the two halves joined at their
//! roots). `decode` inverts it.

use std::cmp::Ordering;

pub const MAX_N: usize = 64;

#[derive(Clone, Copy, Debug, PartialEq, Eq)]
pub enum TreeError {
    ParentOutOfRange,
    SelfLoop,
    NoRoot,
    MultipleRoots,
    NotConnected,
}

impl TreeError {
    pub fn message(self) -> &'static str {
        match self {
            TreeError::ParentOutOfRange => "not a tree: a parent entry is outside 0..n",
            TreeError::SelfLoop => "not a tree: a vertex is its own parent",
            TreeError::NoRoot => "not a tree: no root (no parent entry equals 0)",
            TreeError::MultipleRoots => "not a tree: more than one root (several parent entries equal 0)",
            TreeError::NotConnected => "not a tree: graph is disconnected (parent pointers contain a cycle)",
        }
    }
}

/// Reusable per-line work space (no allocation per line).
pub struct TreeWork {
    n: usize,
    deg: [u8; MAX_N + 2],
    start: [u8; MAX_N + 2],
    adj: [u8; 2 * MAX_N],
    order: [u8; MAX_N],
    first_child: [u8; MAX_N + 1],
    nchild: [u8; MAX_N + 1],
    code: [u128; MAX_N + 1],
    clen: [u8; MAX_N + 1],
    kids: [(u128, u8); MAX_N],
}

/// Lexicographic order of bit strings (MSB first); a proper prefix sorts first.
/// `a = (bits, len)` stores the word in the low `len` bits of `bits`.
#[inline]
pub fn cmp_word(a: (u128, u8), b: (u128, u8)) -> Ordering {
    let (x, lx) = a;
    let (y, ly) = b;
    if lx == ly {
        return x.cmp(&y);
    }
    let k = lx.min(ly);
    let px = x >> (lx - k);
    let py = y >> (ly - k);
    match px.cmp(&py) {
        Ordering::Equal => lx.cmp(&ly),
        o => o,
    }
}

impl TreeWork {
    pub fn new(n: usize) -> TreeWork {
        assert!((2..=MAX_N).contains(&n), "n must be in 2..={}", MAX_N);
        TreeWork {
            n,
            deg: [0; MAX_N + 2],
            start: [0; MAX_N + 2],
            adj: [0; 2 * MAX_N],
            order: [0; MAX_N],
            first_child: [0; MAX_N + 1],
            nchild: [0; MAX_N + 1],
            code: [0; MAX_N + 1],
            clen: [0; MAX_N + 1],
            kids: [(0, 0); MAX_N],
        }
    }

    pub fn n(&self) -> usize {
        self.n
    }

    /// `p[i-1]` is the parent of vertex i (1-based), 0 marks the root.
    /// Accepts iff the edges {i, p_i} (p_i != 0) form a tree on vertices 1..n:
    /// every entry in 0..n, no self-parent, exactly one root (so exactly n-1
    /// edges), and the graph is connected. A connected (multi)graph with n
    /// vertices and n-1 edges is a tree, so this also rules out cycles and
    /// repeated edges. Returns the root.
    pub fn load(&mut self, p: &[u32]) -> Result<usize, TreeError> {
        let n = self.n;
        assert_eq!(p.len(), n);
        let mut root = 0usize;
        let mut nroots = 0usize;
        self.deg[..=n].fill(0);
        for i in 1..=n {
            let q = p[i - 1] as usize;
            if q > n {
                return Err(TreeError::ParentOutOfRange);
            }
            if q == i {
                return Err(TreeError::SelfLoop);
            }
            if q == 0 {
                nroots += 1;
                root = i;
            } else {
                self.deg[i] += 1;
                self.deg[q] += 1;
            }
        }
        if nroots == 0 {
            return Err(TreeError::NoRoot);
        }
        if nroots > 1 {
            return Err(TreeError::MultipleRoots);
        }
        // Undirected adjacency in CSR form.
        self.start[1] = 0;
        for v in 1..=n {
            self.start[v + 1] = self.start[v] + self.deg[v];
        }
        let mut pos = [0u8; MAX_N + 1];
        pos[1..=n].copy_from_slice(&self.start[1..=n]);
        for i in 1..=n {
            let q = p[i - 1] as usize;
            if q != 0 {
                self.adj[pos[i] as usize] = q as u8;
                pos[i] += 1;
                self.adj[pos[q] as usize] = i as u8;
                pos[q] += 1;
            }
        }
        // Connectivity: BFS from the root must reach all n vertices.
        let mut seen: u128 = 1u128 << root;
        let mut queue = [0u8; MAX_N];
        queue[0] = root as u8;
        let (mut h, mut t) = (0usize, 1usize);
        while h < t {
            let v = queue[h] as usize;
            h += 1;
            for k in self.start[v] as usize..self.start[v + 1] as usize {
                let u = self.adj[k] as usize;
                if seen & (1u128 << u) == 0 {
                    seen |= 1u128 << u;
                    queue[t] = u as u8;
                    t += 1;
                }
            }
        }
        if t != n {
            return Err(TreeError::NotConnected);
        }
        Ok(root)
    }

    /// Canonical key of the tree last accepted by `load` (see module docs).
    pub fn canonical(&mut self) -> u128 {
        let n = self.n;
        // ---- centre(s): delete all leaves, layer by layer, until <= 2 remain.
        let mut d = self.deg;
        let mut layer = [0u8; MAX_N];
        let mut ll = 0usize;
        for v in 1..=n {
            if d[v] <= 1 {
                layer[ll] = v as u8;
                ll += 1;
            }
        }
        let mut removed: u128 = 0;
        let mut remaining = n;
        while remaining > 2 {
            let mut next = [0u8; MAX_N];
            let mut nl = 0usize;
            for &v8 in &layer[..ll] {
                let v = v8 as usize;
                removed |= 1u128 << v;
                remaining -= 1;
                for k in self.start[v] as usize..self.start[v + 1] as usize {
                    let u = self.adj[k] as usize;
                    if removed & (1u128 << u) == 0 {
                        d[u] -= 1;
                        if d[u] == 1 {
                            next[nl] = u as u8;
                            nl += 1;
                        }
                    }
                }
            }
            layer = next;
            ll = nl;
        }
        let mut c = [0usize; 2];
        let mut nc = 0usize;
        for v in 1..=n {
            if removed & (1u128 << v) == 0 {
                assert!(nc < 2, "internal error: more than two centre vertices");
                c[nc] = v;
                nc += 1;
            }
        }
        assert!(nc >= 1, "internal error: no centre vertex");
        if nc == 2 {
            let (a, b) = (c[0], c[1]);
            let adjacent = (self.start[a] as usize..self.start[a + 1] as usize).any(|k| self.adj[k] as usize == b);
            assert!(adjacent, "internal error: bicentre vertices not adjacent");
        }

        // ---- BFS from the centre(s). With two centres both start in the queue,
        // so the central edge is never used and each half is rooted at its centre.
        // Children of a vertex occupy a contiguous range of `order`.
        let mut seen: u128 = 0;
        let mut t = 0usize;
        for &cv in &c[..nc] {
            self.order[t] = cv as u8;
            t += 1;
            seen |= 1u128 << cv;
        }
        let mut h = 0usize;
        while h < t {
            let v = self.order[h] as usize;
            h += 1;
            self.first_child[v] = t as u8;
            for k in self.start[v] as usize..self.start[v + 1] as usize {
                let u = self.adj[k] as usize;
                if seen & (1u128 << u) == 0 {
                    seen |= 1u128 << u;
                    self.order[t] = u as u8;
                    t += 1;
                }
            }
            self.nchild[v] = (t - self.first_child[v] as usize) as u8;
        }
        assert_eq!(t, n, "internal error: BFS from centre did not reach all vertices");

        // ---- AHU words bottom-up (reverse BFS order).
        for idx in (0..n).rev() {
            let v = self.order[idx] as usize;
            let k = self.nchild[v] as usize;
            if k == 0 {
                self.code[v] = 0b10;
                self.clen[v] = 2;
                continue;
            }
            let fc = self.first_child[v] as usize;
            for j in 0..k {
                let u = self.order[fc + j] as usize;
                self.kids[j] = (self.code[u], self.clen[u]);
            }
            // insertion sort (k is small; total order `cmp_word`)
            for j in 1..k {
                let x = self.kids[j];
                let mut i = j;
                while i > 0 && cmp_word(self.kids[i - 1], x) == Ordering::Greater {
                    self.kids[i] = self.kids[i - 1];
                    i -= 1;
                }
                self.kids[i] = x;
            }
            let mut acc: u128 = 1;
            let mut len: usize = 1;
            for j in 0..k {
                let (w, l) = self.kids[j];
                acc = (acc << l) | w;
                len += l as usize;
            }
            acc <<= 1;
            len += 1;
            debug_assert!(len <= 128);
            self.code[v] = acc;
            self.clen[v] = len as u8;
        }

        let key = if nc == 1 {
            debug_assert_eq!(self.clen[c[0]] as usize, 2 * n);
            self.code[c[0]]
        } else {
            let a = (self.code[c[0]], self.clen[c[0]]);
            let b = (self.code[c[1]], self.clen[c[1]]);
            let (x, y) = if cmp_word(a, b) != Ordering::Greater { (a, b) } else { (b, a) };
            debug_assert_eq!(x.1 as usize + y.1 as usize, 2 * n);
            (x.0 << y.1) | y.0
        };
        // A key has exactly 2n bits and its leading bit is 1.
        assert!(key >> (2 * n - 1) == 1 && (2 * n == 128 || key >> (2 * n) == 0), "internal error: key length");
        key
    }
}

/// Inverse of `canonical`: rebuilds a parent array (vertices numbered in
/// preorder, vertex 1 = first centre, root has parent 0). Returns None if `key`
/// is not a well-formed key for n vertices.
pub fn decode(key: u128, n: usize) -> Option<Vec<u32>> {
    if !(2..=MAX_N).contains(&n) {
        return None;
    }
    let total = 2 * n;
    if total < 128 && key >> total != 0 {
        return None;
    }
    let mut parent = vec![0u32; n];
    let mut stack: Vec<usize> = Vec::with_capacity(n);
    let mut next = 0usize;
    let mut components = 0usize;
    for pos in (0..total).rev() {
        if (key >> pos) & 1 == 1 {
            if next >= n {
                return None;
            }
            next += 1;
            let v = next;
            parent[v - 1] = match stack.last() {
                Some(&u) => u as u32,
                None => {
                    components += 1;
                    if components == 1 {
                        0
                    } else if components == 2 {
                        1 // second half of a bicentral tree hangs off vertex 1
                    } else {
                        return None;
                    }
                }
            };
            stack.push(v);
        } else if stack.pop().is_none() {
            return None;
        }
    }
    if next != n || !stack.is_empty() {
        return None;
    }
    Some(parent)
}
