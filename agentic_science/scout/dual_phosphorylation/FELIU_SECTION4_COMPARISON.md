# Feliu Section 4 comparison — critical novelty audit

Date: 2026-09-26
Status: substantive comparison in progress; important structural relationship established.

## What Feliu et al. already do
Feliu–Kaihnsa–de Wolff–Yürük, Theorem 4.4, provide a full parametric description of the mono/multistationarity regions. For the K4 branch they:
1. exploit that p_(eta,H)(x1,x3) is linear in K4, writing c1*K4+c0;
2. determine the boundary by minimizing -c0/c1 over x1,x3>0 subject to c1<0;
3. analytically minimize in x3 for fixed x1 (their x3,min);
4. reduce the remaining extremum to one variable x1;
5. solve the derivative condition for K1, defining K1=psi(x1,eta');
6. evaluate K4=phi(x1,psi(...),eta') to parametrize the boundary.
They state explicitly that the branch parameter s equals x1. Thus their boundary construction is already a one-variable parametrization after eliminating x3.

## Relationship to DP-003
DP-003:
1. divides the face polynomial by its unique negative monomial x1^2*x3;
2. groups all positive terms as A(x1)/x3+B(x1)+C(x1)*x3;
3. eliminates x3 immediately and coefficient-agnostically:
   x3*=sqrt(A/C),
   T=min_x1 [B+2sqrt(AC)];
4. tests the actual coefficient d directly against T.

Both approaches therefore share the same geometric minimization and the same surviving variable x1. The DP minimizer x* should correspond to Feliu's boundary parameter s=x1 at a boundary point.

## Novelty consequence
This materially lowers the novelty probability of claiming "new dimensional reduction": Feliu already eliminate x3 and parametrize the boundary by x1.

Potential differences that still require algebraic verification:
- DP-003 is coefficient-agnostic for the entire ten-positive/one-negative support family; Feliu's formulas are specialized to kinetic parameters and branches K1/K4.
- DP-003 expresses nonnegativity directly as a scalar threshold T(c), whereas Feliu parameterize a boundary in (K1,K4) conditional on eta'.
- DP-003 may give a simpler implementation and direct connection to the complete optimal weighted-SONC value.
- DP-003 generalizes immediately to arbitrary three-level supports, but the elementary elimination itself may be known in signomial/geometric-programming literature.

## Required algebraic test
For fixed eta', substitute K1=psi(s,eta') and K4=phi(s,psi(s,eta'),eta') into DP's boundary equations:
Q'(s)=0 and d=Q(s).
Simplify symbolically/numerically. If both vanish identically, the DP boundary is an alternative derivation/representation of Feliu Theorem 4.4 rather than a new boundary theorem.

## Publication decision
Do NOT submit a dual-phosphorylation-only paper until this identity test is completed.
If equivalent, publication must rely on a genuinely new contribution: general support theorem, optimal-SONC duality/weights, certified algorithmic simplification with strong benchmarks, or application to additional unresolved systems.
