//! Number of unlabeled trees t(n) (OEIS A000055), exact integer arithmetic.
//!
//! r(n) = rooted unlabeled trees (A000081), from the classical recurrence
//!     r(1) = 1,  r(k+1) = (1/k) * sum_{j=1..k} ( sum_{d | j} d r(d) ) * r(k-j+1).
//!
//! Otter's formula (dissimilarity theorem), T(x) = R(x) - (R(x)^2 - R(x^2))/2:
//!     t(n) = r(n) - ( sum_{i=1..n-1} r(i) r(n-i) - [n even] r(n/2) ) / 2.
//!
//! Independent cross-check (Jordan's centroid): a tree has one centroid, where
//! every branch has < n/2 vertices, or two adjacent centroids splitting it into
//! two halves of n/2 vertices. Hence
//!     t(n) = a_h(n-1) + [n even] * r(n/2) (r(n/2)+1) / 2,
//! where a_h(s) counts multisets of rooted trees with total size s and every
//! tree of size <= h = floor((n-1)/2) (Euler transform restricted to sizes <= h).
//!
//! All arithmetic is checked u128; any overflow or non-exact division panics.

fn add(a: u128, b: u128) -> u128 {
    a.checked_add(b).expect("overflow in tree counting")
}
fn mul(a: u128, b: u128) -> u128 {
    a.checked_mul(b).expect("overflow in tree counting")
}
fn exact_div(a: u128, b: u128) -> u128 {
    assert!(b != 0 && a % b == 0, "non-exact division in tree counting");
    a / b
}

/// r[k] for k = 0..=nmax (r[0] = 0).
pub fn rooted_counts(nmax: usize) -> Vec<u128> {
    let mut r = vec![0u128; nmax.max(1) + 1];
    r[1] = 1;
    // s[j] = sum_{d | j} d * r(d)
    let mut s = vec![0u128; nmax.max(1) + 1];
    for k in 1..nmax {
        let mut sk = 0u128;
        for d in 1..=k {
            if k % d == 0 {
                sk = add(sk, mul(d as u128, r[d]));
            }
        }
        s[k] = sk;
        let mut acc = 0u128;
        for j in 1..=k {
            acc = add(acc, mul(s[j], r[k - j + 1]));
        }
        r[k + 1] = exact_div(acc, k as u128);
    }
    r
}

/// t(n) by Otter's formula; `r` must cover 0..=n.
pub fn otter_t(n: usize, r: &[u128]) -> u128 {
    assert!(n >= 1 && r.len() > n);
    let mut conv = 0u128;
    for i in 1..n {
        conv = add(conv, mul(r[i], r[n - i]));
    }
    if n % 2 == 0 {
        conv = conv.checked_sub(r[n / 2]).expect("underflow in Otter formula");
    }
    let half = exact_div(conv, 2);
    r[n].checked_sub(half).expect("underflow in Otter formula")
}

/// t(n) by the centroid decomposition (independent cross-check).
pub fn centroid_t(n: usize, r: &[u128]) -> u128 {
    assert!(n >= 1 && r.len() > n);
    let h = (n - 1) / 2;
    let target = n - 1;
    // b(j) = sum_{d | j, d <= h} d r(d);  a(0) = 1,  a(s) = (1/s) sum_{j=1..s} b(j) a(s-j)
    let mut b = vec![0u128; target + 1];
    for j in 1..=target {
        let mut bj = 0u128;
        for d in 1..=j.min(h) {
            if j % d == 0 {
                bj = add(bj, mul(d as u128, r[d]));
            }
        }
        b[j] = bj;
    }
    let mut a = vec![0u128; target + 1];
    a[0] = 1;
    for s in 1..=target {
        let mut acc = 0u128;
        for j in 1..=s {
            acc = add(acc, mul(b[j], a[s - j]));
        }
        a[s] = exact_div(acc, s as u128);
    }
    let mut t = a[target];
    if n % 2 == 0 {
        let q = r[n / 2];
        t = add(t, exact_div(mul(q, add(q, 1)), 2));
    }
    t
}

/// t(n) by Otter's formula, after asserting agreement with the centroid count.
pub fn tree_count(n: usize) -> u128 {
    let r = rooted_counts(n);
    let t1 = otter_t(n, &r);
    let t2 = centroid_t(n, &r);
    assert_eq!(t1, t2, "internal error: Otter and centroid counts disagree for n = {}", n);
    t1
}
