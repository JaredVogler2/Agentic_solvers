# An exact one-dimensional reduction for the hexagonal nonnegativity problem in dual phosphorylation

**Draft manuscript — 2026-09-26. Not for submission until readiness gates pass.**

## Abstract
The dual phosphorylation cycle has a remaining parameter regime a(eta)>0, b(eta)<0 whose monostationarity is equivalent, by prior work, to nonnegativity of a bivariate polynomial supported on a hexagonal Newton-polytope face. Recent work classifies all 16 pure SONC circuit covers and investigates restricted weighted covers, but reports the unrestricted symbolic weighting problem as computationally infeasible. We observe that after division by the unique negative monomial x^2 y, the positive part of the face polynomial has the form A(x)/y+B(x)+C(x)y. Eliminating y exactly yields the necessary-and-sufficient condition d <= min_{x>0}(B(x)+2 sqrt(A(x)C(x))). The normalized positive signomial is strictly convex and coercive in logarithmic coordinates, so the minimizer is unique. Its x-coordinate satisfies an unsquared radical stationarity equation whose squared, denominator-cleared form has degree at most 12. Thus the previously bivariate nonnegativity decision reduces to a one-dimensional globally convex problem and a finite algebraic root-isolation problem. Combining the reduction with the established equivalence between face nonnegativity and monostationarity gives a simple exact one-dimensional decision criterion for the a>0,b<0 regime. Feliu et al. already provide a complete kinetic-space characterization by different boundary-parametrization machinery; our contribution is an alternative reduction, not the first complete classification. Numerical adversarial tests and a 30,000-point kinetic benchmark support the implementation; formal and interval verification are ongoing.

## 1. Introduction
Dual phosphorylation is a canonical biochemical signaling motif. Feliu, Kaihnsa, de Wolff and Yürük relate its multistationarity to signs of a parameterized polynomial. Cai, Himmelmann and Ostermann subsequently study the difficult hexagonal face using SONC decompositions, classify all 16 pure circuit covers, and empirically investigate weighted combinations.

For a>0,b<0, the only negative face coefficient occurs at the interior exponent m=(2,1). Prior work states that, when a>=0, the network is monostationary if and only if the polynomial supported on this face is nonnegative on the positive orthant. Feliu et al. already give a complete kinetic-space characterization and boundary parametrization. Our aim is instead to simplify the face decision itself and connect it directly to the weighted-cover optimization studied later.

Our main observation is elementary but consequential: the three y-levels of the projected support permit one variable to be eliminated exactly.

## 2. Hexagonal face
Write the projected face polynomial as
p(x,y)=sum_{i=1}^{10} c_i x^{alpha_i1}y^{alpha_i2}-d x^2y,
where c_i,d>0 and the positive support is
(0,0),(1,0),(2,0),(4,1),(4,2),(3,2),(2,2),(0,1),(3,1),(1,1).

After division by x^2y>0 define
A(x)=c1/x^2+c2/x+c3,
B(x)=c4*x^2+c8/x^2+c9*x+c10/x,
C(x)=c5*x^2+c6*x+c7.
Then
p(x,y)/(x^2y)=A(x)/y+B(x)+C(x)y-d.

## 3. Main theorem
**Theorem.** For positive c_i,d, the following are equivalent:
1. p(x,y)>=0 for every x,y>0.
2. d <= T(c):=min_{x>0} [B(x)+2 sqrt(A(x)C(x))].

The minimizer x* is unique.

**Proof.** For fixed x, A,C>0. AM-GM gives
A/y+Cy >= 2sqrt(AC),
with equality exactly at y=sqrt(A/C). Therefore the global infimum over x,y equals min_x[B+2sqrt(AC)]-d.

For uniqueness set x=e^s,y=e^t. The normalized positive part is
F(s,t)=sum_i c_i exp((alpha_i-m) dot (s,t)).
Its Hessian is the positive weighted sum of rank-one matrices v_i v_i^T. Since the support differences span R^2, this Hessian is positive definite. Since m is in the interior of the convex hull of the positive support, F is coercive. Thus F has a unique global minimizer, and exact minimization over t preserves its unique s-coordinate. QED.

## 4. Algebraic decision
At x*,
B'(x*) sqrt(A(x*)C(x*)) + A'(x*)C(x*)+A(x*)C'(x*)=0.
Squaring gives
B'(x)^2 A(x)C(x)-(A'(x)C(x)+A(x)C'(x))^2=0.
After clearing denominators the polynomial has degree at most 12. Squaring introduces extraneous roots, so candidate roots must be filtered through the original unsquared equation. Strict convexity identifies the unique valid minimizer.

## 5. Consequence and relation to the existing complete characterization
Prior work classifies the sign cases of a(eta),b(eta). Cases a>=0,b>=0; a<0; and a=0,b<0 have existing classifications. In the remaining a>0,b<0 case, monostationarity is equivalent to nonnegativity of p_(eta,H). Substitution of the published coefficients into the theorem therefore gives a necessary-and-sufficient one-variable criterion for this case.

This is an exact one-dimensional representation of the case-4 decision. It must be compared explicitly with the existing Feliu Section 4 boundary parametrization; we do not claim a new complete network classification.

## 6. Validation
- 3,000 random positive coefficient vectors spanning roughly 12 orders of magnitude: zero discrepancies above 1e-7 between the 1-D criterion and independent 2-D log-space minimization; worst relative discrepancy ~4.5e-12.
- Retained kinetic witness recomputed at 80 digits: exact threshold 482.53528672453108778..., required d=469.70566200948541469..., positive margin 12.82962471504567309....
- Exact-rational stationary polynomial for the witness: degree 12; two positive roots after squaring, one extraneous and one valid.
- 30,000 kinetic samples conditioned on a>0,b<0: exact criterion classifies 29,603 monostationary; union of all 16 pure covers certifies 29,574; 29 exact-only; zero pure-cover false positives.

## 7. Relation to SONC
The contribution is not generic convex SONC optimization, which is established prior art. Rather, the special three-level support permits analytical elimination of one variable, directly solving the face nonnegativity problem without selecting a cover. The result can also be interpreted as computing the optimal nonnegativity threshold that weighted SONC decompositions seek.

## 8. Limitations and remaining verification
Before submission:
- finish Lean compilation of the elementary reduction;
- exact interval/root certificate for retained examples;
- reproduce the full published sampling protocol and weighted homotopies;
- complete citation-chain novelty audit;
- obtain external CRNT/SONC expert review.

## References
1. E. Feliu, N. Kaihnsa, T. de Wolff, O. Yürük, *The kinetic space of multistationarity in dual phosphorylation*, 2020/2022, arXiv:2001.08285.
2. M. Cai, M. Himmelmann, B. Ostermann, *Empirically exploring the space of monostationarity in dual phosphorylation*, Journal of Mathematical Chemistry 63 (2025), 666–692, DOI 10.1007/s10910-024-01687-5.
3. D. Papp, work on optimal SONC bounds by column generation / convex optimization; exact bibliographic entry to be finalized in the citation audit.
