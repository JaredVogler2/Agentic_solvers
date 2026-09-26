//! The two labeling properties, implemented literally from PROBLEM.md.
//!
//! Both functions assume the parent array has already been accepted as a tree
//! on n vertices by `TreeWork::load` (so the edge set is {i, p_i : p_i != 0},
//! exactly m = n - 1 edges).
//!
//! C1, super edge-magic ("sem"): f is a bijection V -> {1, ..., n} and the
//! multiset { f(u) + f(v) : uv in E } is exactly m consecutive integers, i.e.
//! it equals {s, s+1, ..., s+m-1} (each value once) for some s.
//!
//! C2, odd-graceful ("odd"): f is an injection V -> {0, 1, ..., 2m-1} and the
//! set { |f(u) - f(v)| : uv in E } equals {1, 3, 5, ..., 2m-1}.

use crate::tree::MAX_N;

#[derive(Clone, Copy, Debug, PartialEq, Eq)]
pub enum LabelError {
    OutOfRange,
    NotInjective,
    EdgeCondition,
}

pub fn sem_message(e: LabelError) -> &'static str {
    match e {
        LabelError::OutOfRange => "sem: a label is outside {1,...,n}",
        LabelError::NotInjective => "sem: labels are not a bijection onto {1,...,n} (a label repeats)",
        LabelError::EdgeCondition => "sem: the edge sums are not m consecutive integers",
    }
}

pub fn odd_message(e: LabelError) -> &'static str {
    match e {
        LabelError::OutOfRange => "odd: a label is outside {0,...,2m-1}",
        LabelError::NotInjective => "odd: labels are not injective (a label repeats)",
        LabelError::EdgeCondition => "odd: the edge differences are not exactly {1,3,...,2m-1}",
    }
}

/// `p[i-1]` = parent of vertex i (0 = root), `f[i-1]` = label of vertex i.
pub fn check_sem(n: usize, p: &[u32], f: &[u32]) -> Result<(), LabelError> {
    let m = n - 1;
    // f : V -> {1..n}; n distinct values in an n-element set <=> bijection.
    let mut used = [false; MAX_N + 1];
    for i in 0..n {
        let x = f[i] as usize;
        if x < 1 || x > n {
            return Err(LabelError::OutOfRange);
        }
        if used[x] {
            return Err(LabelError::NotInjective);
        }
        used[x] = true;
    }
    // Multiset of edge sums (each sum lies in 3..=2n-1).
    let mut count = [0u8; 2 * MAX_N + 1];
    let mut smin = usize::MAX;
    let mut edges = 0usize;
    for i in 0..n {
        let q = p[i] as usize;
        if q != 0 {
            let s = f[i] as usize + f[q - 1] as usize;
            count[s] += 1;
            smin = smin.min(s);
            edges += 1;
        }
    }
    assert_eq!(edges, m, "internal error: tree does not have n-1 edges");
    // The multiset must be exactly {smin, ..., smin+m-1}: each of these m values
    // occurs exactly once, which accounts for all m edges.
    for k in 0..m {
        let s = smin + k;
        if s >= count.len() || count[s] != 1 {
            return Err(LabelError::EdgeCondition);
        }
    }
    Ok(())
}

/// `p[i-1]` = parent of vertex i (0 = root), `f[i-1]` = label of vertex i.
pub fn check_odd(n: usize, p: &[u32], f: &[u32]) -> Result<(), LabelError> {
    let m = n - 1;
    let top = 2 * m - 1; // labels allowed: 0..=top
    let mut used = [false; 2 * MAX_N];
    for i in 0..n {
        let x = f[i] as usize;
        if x > top {
            return Err(LabelError::OutOfRange);
        }
        if used[x] {
            return Err(LabelError::NotInjective);
        }
        used[x] = true;
    }
    // Edge differences (each in 1..=top because f is injective with range 0..=top).
    let mut count = [0u8; 2 * MAX_N];
    let mut edges = 0usize;
    for i in 0..n {
        let q = p[i] as usize;
        if q != 0 {
            let a = f[i] as usize;
            let b = f[q - 1] as usize;
            let diff = if a > b { a - b } else { b - a };
            count[diff] += 1;
            edges += 1;
        }
    }
    assert_eq!(edges, m, "internal error: tree does not have n-1 edges");
    // The set of differences must equal {1, 3, ..., 2m-1}. With m edges and m
    // target values this holds iff every odd value 1..2m-1 occurs exactly once.
    for k in 0..m {
        if count[2 * k + 1] != 1 {
            return Err(LabelError::EdgeCondition);
        }
    }
    Ok(())
}
