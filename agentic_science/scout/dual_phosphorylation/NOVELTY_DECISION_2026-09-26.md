# Novelty decision checkpoint — 2026-09-26

## Finding
Direct comparison with Feliu et al. Theorem 4.4 shows that their exact boundary method already performs a one-variable reduction:
- p_(eta,H) is written linear in K4;
- the boundary minimizes -c0/c1 over x1,x3;
- x3 is eliminated analytically;
- the remaining boundary is parametrized by s=x1;
- an extremum equation in x1 determines the boundary.

Therefore the statement "we newly reduce the dual-phosphorylation face from two variables to one" is NOT safe as a novelty claim.

## What remains potentially publishable
A. A coefficient-agnostic theorem for arbitrary supports with three adjacent levels relative to a unique negative exponent.
B. An exact scalar threshold representation T(c)=min[B+2sqrt(AC)] and its algebraic/certified computation, contrasted with Feliu's kinetic-branch parametrization.
C. A proof that this threshold equals the unrestricted optimal SONC/SAGE certificate for this support, with recovery of optimal coefficient allocations.
D. Iterated elimination for supports admitting a sequence of three-level coordinates.
E. New applications where A-D solve a nonnegativity/CRN problem not already exactly parameterized.
F. Formal verification and certified root-isolation tooling as reproducibility contributions (supporting, not sufficient alone).

## Kill criterion for DP-only manuscript
If algebraic substitution shows Feliu's phi/psi construction is exactly the same threshold equation with only notation changed, and no new general theorem/SONC duality/algorithmic advantage is proved, do not submit a DP-only paper.

## Next experiments
1. Retrieve Feliu TeX/supplement formulas alpha1,beta1,alpha4,beta4 and implement phi/psi.
2. Numerically compare Feliu boundary and DP threshold on random eta'.
3. Symbolically test Q'(s)=0 and d=Q(s) under K1=psi(s), K4=phi(...).
4. Develop optimal-SONC duality proof.
5. Search for additional CRN/signomial supports satisfying three-level elimination.

## Stronger conclusion after proof-level read
Feliu Theorem 4.4 proof explicitly states that the boundary is determined by a two-variable minimization, analytically finds the unique positive x3 minimizer for fixed x1, substitutes it to obtain phi(x1,...), and then minimizes phi in x1. Thus the DP-specialized 2D-to-1D optimization pathway is prior-art-equivalent in substance. A formula-level identity test remains useful for exposition, but is no longer required to reject a DP-only novelty claim.

**Decision:** kill the DP-only 'new dimensional reduction' manuscript thesis. Retain DP as a worked application of the broader support-guided method and as a source of new consequences (support-direction uniqueness, degree-12 support bound, exact certificate pipeline, scaling invariance, and analytic weighted-cover bridge).
