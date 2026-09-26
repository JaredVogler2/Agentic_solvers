# TLE-3: support-only degree bound for the one-variable stationary equation

Date: 2026-09-26
Status: PROVED (elementary Laurent-support arithmetic); novelty audit pending.

After one exact TLE step let
Q(x)=B(x)+2 sqrt(A(x)C(x)), x>0,
where A,B,C are positive-coefficient Laurent polynomials.

At a stationary point with A,C>0,
B'(x) sqrt(A C) + A'C + A C' = 0.
Squaring gives
P(x)=4 A C (B')^2 - (A'C+AC')^2 = 0.

Let the exponent ranges be:
A: [aA,bA], B: [aB,bB], C: [aC,bC].
(Zero coefficients at endpoints should first be trimmed.)

The first term has exponent range contained in
L1 = aA+aC+2*aB-2,
U1 = bA+bC+2*bB-2.

The quantity R=A'C+AC' has range contained in
[aA+aC-1, bA+bC-1],
so R^2 has range
L2 = 2*(aA+aC-1),
U2 = 2*(bA+bC-1).

Therefore P has Laurent support in [L,U], where
L=min(L1,L2), U=max(U1,U2).
Multiplying by x^(-L) (when L<0) yields an ordinary polynomial of degree at most

D = U-L.

Cancellation can lower the actual degree but cannot increase it.

## Dual-phosphorylation specialization
For the normalized DP hexagon:
A exponents [-2,0],
B exponents [-2,2],
C exponents [0,2].

Thus:
L1=-2+0+2*(-2)-2=-8,
U1=0+2+2*2-2=4,
L2=2*(-2+0-1)=-6,
U2=2*(0+2-1)=2.

Hence L=-8, U=4 and D<=12.

The generic symbolic computation in DP-004 has 13 nonzero powers generically, so the degree bound is attained: degree exactly 12 after clearing x^-8.

## Consequence
For any two-variable one-negative-term signomial/polynomial admitting TLE to Laurent A,B,C in one variable, the boundary stationary candidates can be reduced to real-root isolation of an explicitly degree-bounded univariate polynomial plus the unsquared sign filter.

This gives an a priori algebraic-complexity certificate from support alone.

## Caveats
- Squaring introduces extraneous roots; exact sign filtering remains mandatory.
- Stationary roots alone do not replace coercivity/boundary analysis.
- This elementary degree bound must be checked against sparse-resultant/discriminant and signomial-elimination literature before novelty is claimed.
