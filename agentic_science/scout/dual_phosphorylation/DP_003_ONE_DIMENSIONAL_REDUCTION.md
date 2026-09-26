# DP-003 — exact one-dimensional reduction of the hexagon nonnegativity test

Date: 2026-09-26
Status: DERIVED + numerically cross-checked; novelty NOT yet established.

Let the ten positive coefficients of the hexagonal polynomial, in CRNHexagon.jl order, be c1,...,c10 and let the negative term be -d*x^2*y with d>0. The support points are
(0,0),(1,0),(2,0),(4,1),(4,2),(3,2),(2,2),(0,1),(3,1),(1,1)
and m=(2,1).

Divide the polynomial by x^2*y>0. The positive part becomes

F(x,y) = A(x)/y + B(x) + C(x)*y,

where
A(x)=c1*x^-2 + c2*x^-1 + c3,
B(x)=c4*x^2 + c8*x^-2 + c9*x + c10*x^-1,
C(x)=c5*x^2 + c6*x + c7.

For fixed x>0, AM-GM/calculus gives the exact minimum
min_{y>0} A/y + C*y = 2*sqrt(A*C)
at y=sqrt(A/C).

Therefore the hexagon polynomial is nonnegative on the positive orthant iff

d <= T(c) := min_{x>0} [ B(x) + 2*sqrt(A(x)*C(x)) ].

This is an exact reduction from a bivariate positivity / weighted-cover problem to a one-dimensional minimization.

## Convexity / uniqueness
In log variables s=log x,t=log y, the positive part divided by x^2*y is
sum_i c_i exp((alpha_i-m) dot (s,t)).
Because c_i>0, the exponent differences span R^2, and m lies in the interior of their convex hull, this function is coercive and strictly convex. Hence it has a unique global minimizer. Eliminating t analytically leaves the unique x-coordinate of that minimizer.

## Algebraic stationary equation
Let Q(x)=B(x)+2 sqrt(A(x)C(x)). Interior stationary points satisfy
B'(x) + (A'(x)C(x)+A(x)C'(x))/sqrt(A(x)C(x)) = 0.

After squaring and clearing x denominators, candidates are roots of the degree-at-most-12 polynomial
P(x)=numerator( B'(x)^2*A(x)*C(x) - (A'(x)C(x)+A(x)C'(x))^2 ).
The unsquared sign equation filters extraneous roots. Strict log-convexity selects the unique positive minimizer.

## Relationship to SONC
Cai–Himmelmann–Ostermann state that on this hexagonal face nonnegativity is equivalent to existence of a SONC decomposition. General optimal-SONC computation via convex/conic methods is established prior art (e.g. Papp). Thus the generic fact that the allocation problem is convex is not new.

The application-specific opportunity is that this support geometry collapses the complete numerical weighted-cover search to one dimension, whereas the 2024 paper describes the unrestricted non-equal-weight search as computationally infeasible and studies restricted homotopies.

Primary paper: https://doi.org/10.1007/s10910-024-01687-5
Optimal SONC prior art: https://arxiv.org/abs/1912.04718

## Required novelty audit
Search Feliu et al. 2020/2022, CRN literature, SONC/SAGE literature, theses, and code for an equivalent A/y+B+Cy elimination or univariate degree-12 criterion before any novelty claim.
