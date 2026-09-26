# Theorem draft — exact reduction for the unresolved hexagonal face

Status: proof draft; novelty audit ongoing.

Let
p(x,y)=sum_{i=1}^{10} c_i x^{alpha_i1} y^{alpha_i2} - d x^2 y
with c_i,d>0 and positive support
(0,0),(1,0),(2,0),(4,1),(4,2),(3,2),(2,2),(0,1),(3,1),(1,1).

Define
A(x)=c1/x^2+c2/x+c3,
B(x)=c4*x^2+c8/x^2+c9*x+c10/x,
C(x)=c5*x^2+c6*x+c7.

Then the following are equivalent:
(i) p(x,y)>=0 for all x,y>0.
(ii) d <= min_{x>0} Q(x), Q(x)=B(x)+2 sqrt(A(x)C(x)).

Moreover Q has a unique minimizer x*>0.

Proof.
Since x^2 y>0,
p/(x^2 y)=A(x)/y+B(x)+C(x)y-d.
For fixed x, A,C>0 and AM-GM gives A/y+Cy >= 2 sqrt(AC), with equality exactly at y=sqrt(A/C). Hence the global infimum equals min_x Q(x)-d.

Set x=e^s,y=e^t. The positive part becomes
F(s,t)=sum_i c_i exp((alpha_i-m) dot (s,t)), m=(2,1).
Its Hessian is sum_i c_i exp(...) v_i v_i^T with v_i=alpha_i-m. Because the support differences span R^2, the Hessian is positive definite for every (s,t), so F is strictly convex. Because m is in the interior of the convex hull of the positive support, F is coercive. Thus F has a unique global minimizer. Exact minimization over t preserves the unique s-coordinate, proving uniqueness of x*.

At x*, the unsquared stationarity equation is
B'(x*) sqrt(A(x*)C(x*)) + A'(x*)C(x*)+A(x*)C'(x*)=0.
Squaring yields
B'^2 A C-(A'C+AC')^2=0.
After clearing denominators this is a polynomial of degree at most 12. The unsquared equation removes roots introduced by squaring; strict convexity identifies the unique positive minimizer.

## CRN consequence
For the dual-phosphorylation case a(eta)>0,b(eta)<0, substitute the ten positive coefficients from CRNHexagon.jl and d=-mcoef. Combining this criterion with the established implication from nonnegativity of the face polynomial to monostationarity yields a necessary-and-sufficient test for face-polynomial nonnegativity and hence a sufficient monostationarity certificate.

Important: do NOT state that this completely classifies monostationarity unless the reverse CRN implication is separately established.
