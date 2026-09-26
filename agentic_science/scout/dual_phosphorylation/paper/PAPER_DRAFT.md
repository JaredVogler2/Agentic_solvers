# Three-level elimination for sparse one-negative-term signomials, with an application to dual phosphorylation

**Draft manuscript — 2026-09-26. Not for submission until novelty and comparison gates pass.**

## Abstract
We study sparse signomials with one negative term whose translated positive support occupies three centered levels in one lattice direction. After a monomial normalization and coordinate choice, such a function has the form
F(u,y)=A(u)/y+B(u)+C(u)y-d, with A,C>0.
The positive variable y can be eliminated exactly:
inf_{y>0} F(u,y)=B(u)+2 sqrt(A(u)C(u))-d,
attained at y=sqrt(A/C). This converts an n-variable global nonnegativity problem into an (n-1)-variable problem without relaxation. For a two-variable Laurent instance we derive an a priori support-only degree bound for the denominator-cleared squared stationary polynomial. Applied to the hexagonal face arising in dual phosphorylation, the support selects a unique primitive centered three-level direction up to sign and the degree bound is exactly 12. Lean 4.24/Mathlib formally verifies the elementary elimination and attainment lemmas; exact rational root isolation provides a machine-checkable route for retained examples. Feliu et al. already provide a complete kinetic-space characterization and themselves reduce the dual-phosphorylation boundary to one parameter, while one-negative-term AGE/SONC exactness and optimal SONC optimization are established prior art. Accordingly, the intended contribution is structural and algorithmic rather than a new classification of dual phosphorylation or a new SONC exactness theorem. Remaining work is to establish novelty of the support-level reduction/complexity result, compare against generic relative-entropy methods, and obtain an additional application.

## 1. Prior-art boundary and contribution discipline
Feliu, Kaihnsa, de Wolff and Yürük completely determine the kinetic multistationarity region for dual phosphorylation and parameterize its boundary. Their Theorem 4.4 analytically eliminates one state variable and uses the remaining x1 coordinate as a boundary parameter. Therefore we do not claim the first one-dimensional treatment or the first complete classification of that network.

Likewise, nonnegativity of one-negative-term signomials (AGE functions) has exact relative-entropy characterizations, one-negative-term nonnegative polynomials admit SONC decompositions under established hypotheses, and optimal SONC bounds have dedicated convex-duality algorithms. We do not claim those facts.

The candidate contribution is instead a support-detectable exact partial elimination, an algebraic-complexity bound for the reduced one-dimensional problem, formal/certified implementation, and identification of classes where such elimination can simplify generic AGE/SONC optimization.

## 2. Three-level elimination theorem
Translate the unique negative exponent beta to the origin. Suppose a primitive support direction can be chosen so that every positive exponent has level -h, 0, or +h. After rescaling the corresponding positive coordinate, write
F(u,y)=A(u)/y+B(u)+C(u)y-d,
where A(u),C(u)>0.

**Theorem 1 (TLE).**
For every fixed u,
inf_{y>0} F(u,y)=B(u)+2 sqrt(A(u)C(u))-d,
and the infimum is uniquely attained at y=sqrt(A(u)/C(u)).
Consequently
F(u,y)>=0 for all positive (u,y)
if and only if
B(u)+2 sqrt(A(u)C(u))-d>=0 for every positive u.

The proof is the sharp two-term AM-GM inequality. The lower-bound and attainment lemmas are formally verified in Lean 4.24 + Mathlib; the global iff is also formally verified in Lean 4.24 + Mathlib and repeatedly passes CI on main.

## 3. Support detection
For integer support S and negative exponent beta, translate S by -beta. A primitive integer vector v is a centered three-level direction when all positive levels <alpha-beta,v> lie in {-h,0,+h} for some h>0 and both extreme levels occur.

This property is decidable directly from the finite support. A reference enumerator is included. A complete exact detector works in the rational span of the translated support: enumerate rank-sized support bases, assign their normalized levels in {-1,0,+1}, solve the induced linear functional exactly, and filter on the full support. For fixed support rank r this requires at most C(m,r)3^r candidate linear systems before filtering. A rank-aware implementation is included and CI-tested.

### 3.1 Dual-phosphorylation support
The shifted positive support contains (-2,0),(-1,0),(1,0),(2,0). If v=(p,q) is centered three-level, then its level set contains {-2p,-p,p,2p}. For p != 0 these contain two distinct nonzero magnitudes, contradicting the three-level condition. Thus p=0; primitivity forces q=+/-1. Hence the elimination direction is unique up to sign.

## 4. Algebraic stationary-degree bound
After one TLE step in two variables let
Q(x)=B(x)+2 sqrt(A(x)C(x)),
with Laurent exponent ranges A:[aA,bA], B:[aB,bB], C:[aC,bC].

A stationary point satisfies
B' sqrt(AC)+A'C+AC'=0.
After squaring,
P=AC(B')^2-(A'C+AC')^2=0.

The Laurent support of P lies in [L,U], where
L=min(aA+aC+2aB-2, 2(aA+aC-1)),
U=max(bA+bC+2bB-2, 2(bA+bC-1)).
After clearing the lowest Laurent power, the ordinary polynomial degree is at most D=U-L. Squared roots must be filtered through the unsquared equation.

For the dual-phosphorylation hexagon:
A:[-2,0], B:[-2,2], C:[0,2],
so L=-8, U=4 and D<=12. Generic symbolic expansion attains degree 12.

## 5. Dual-phosphorylation application
For the projected face with positive support
(0,0),(1,0),(2,0),(4,1),(4,2),(3,2),(2,2),(0,1),(3,1),(1,1)
and negative exponent (2,1), division by x^2 y gives
A(x)/y+B(x)+C(x)y-d
with
A=c1/x^2+c2/x+c3,
B=c4*x^2+c8/x^2+c9*x+c10/x,
C=c5*x^2+c6*x+c7.

The TLE threshold is
T(c)=min_{x>0} [B(x)+2 sqrt(A(x)C(x))].
For kinetic coefficients, this is an alternative scalar representation of the exact face nonnegativity decision. It must not be presented as a new complete network classification; the exact algebraic relation to Feliu Theorem 4.4 remains a required comparison.

## 6. Common-rate scaling invariance
Under common scaling kappa_i -> lambda*kappa_i, all Michaelis-Menten K_i are invariant, a and b are homogeneous of degree 2, and all eleven face-coefficient magnitudes are homogeneous of degree 5. Hence the case-4 condition, face nonnegativity, TLE threshold decision, and every pure/weighted circuit-cover decision are invariant.

Consequently, if U is uniform on [0,1]^12, then N U is uniform on [0,N]^12 and conditioning on a>0,b<0 preserves the same projective distribution for every N>0. The N=0.1,1,10,100 box experiments used in prior empirical work therefore have identical theoretical classification probabilities; differences are Monte Carlo/numerical variation. This proposition should be checked for prior-art novelty, but it already simplifies the reproduction protocol and explains the reported weak dependence on box size.

## 7. Verification and computation
Completed:
- Lean verification of the sharp y-elimination lower bound and attainment;
- 3,000 adversarial coefficient vectors over roughly 12 orders of magnitude;
- 80-digit retained kinetic witness;
- exact rational degree-12 root isolation with sign filtering and a positive rational margin certificate;
- 30,000 case-4 kinetic samples against all 16 pure circuit covers;
- arbitrary-coefficient timing/correctness benchmarks:
  * N=1,000, max relative discrepancy 5.48e-15, reference speedup 8.67x;
  * N=5,000 independent seed, max relative discrepancy 1.18e-14, reference speedup 8.05x.
The timing baseline is direct two-dimensional BFGS and is not yet a fair comparison to a mature AGE/relative-entropy solver.

## 8. Relation to AGE/SONC
One-negative-term exactness and optimal SONC computation are prior art. The research question is whether centered three-level support yields a provable preprocessing/elimination rule that reduces generic relative-entropy/SONC problem dimension, admits explicit algebraic certificates, and can be detected from support geometry. For the DP application, an additional goal is to recover or interpret optimal circuit allocations from the TLE minimizer, but this is not yet claimed as new.

## 9. Iterated elimination
Exact repetition is not automatic because sqrt(A C) generally leaves the finite signomial class. A sufficient tractable case occurs when A(u)C(u) is a perfect square in the retained algebraic class, in which case the reduced expression remains finite and another centered three-level coordinate may be eliminated. A useful paper requires a nontrivial support/factorization characterization rather than this observation alone.

## 10. Second CRN application: injectivity core
Pantea, Koeppl and Craciun (2012) collect the only potentially negative species monomial in a six-species uni/bi-molecular CRN into a seven-term bivariate core
K00+K10*x+K01*y+K20*x^2+K11*x*y+K02*y^2+K12*x*y^2.
When K11<0, division by x*y gives the TLE form with
A=K00/x+K10+K20*x, B=K01/x, C=K02/x+K12.
Therefore the displayed core is nonnegative exactly when
-K11 <= min_x [K01/x+2 sqrt((K00/x+K10+K20*x)(K02/x+K12))].
All omitted determinant terms are positive, so this supplies a sufficient injectivity condition for the full CRN. The original paper explicitly notes the difficulty of optimally combining overlapping AM-GM domination inequalities. Later SAGE literature explicitly applies conditional SAGE to the Pantea–Koeppl–Craciun chemical-dynamics problem, so this is not a first modern signomial treatment. We retain only the explicit seven-term scalar threshold, degree bound, and algebraic specialization as a worked example pending expert novelty review.

For their Example 1, (K00,K10,K01,K20,-K11,K02,K12)=(88,48,60,2,10,8,4). The TLE threshold is approximately 42.9792, well above 10. The stationary polynomial factors as
-64 (x+2)^2 (x^4-4x^3-172x^2-98x-2156).

## 11. Remaining publication gates
1. Complete algebraic identity comparison with Feliu Theorem 4.4.
2. Complete literature audit of lattice-width-based variable elimination and partial minimization in geometric/signomial programming.
3. Maintain green CI for the Lean global iff theorem and exact support detector.
4. Retain the completed SAGE/ECOS benchmark and, if available to expert reviewers, compare against MOSEK-backed SAGE.
5. Polish the sufficient iterated-elimination theorem AC=D^2 and decide whether it belongs in the main theorem package or appendix.
6. Treat the Pantea-Koeppl-Craciun example as a worked algebraic specialization because later conditional-SAGE treatment is prior art.
7. Reproduce Cai et al. sampling/weighted-cover protocol exactly.
8. Independent external CRNT/SONC review.
9. Only then freeze theorem numbering, bibliography, figures, supplement and submission target.

## References
1. E. Feliu, N. Kaihnsa, T. de Wolff, O. Yürük, The kinetic space of multistationarity in dual phosphorylation, Journal of Dynamics and Differential Equations 34 (2022), 825–852; arXiv:2001.08285.
2. M. Cai, M. Himmelmann, B. Ostermann, Empirically exploring the space of monostationarity in dual phosphorylation, Journal of Mathematical Chemistry 63 (2025), 666–692.
3. D. Papp, Duality of sum of nonnegative circuit polynomials and optimal SONC bounds, arXiv:1912.04718.
4. J. Wang, work on supports of sums of nonnegative circuit polynomials / one-negative-term SONC decompositions.
5. SAGE/AGE and relative-entropy optimization references to be finalized in the citation audit.
