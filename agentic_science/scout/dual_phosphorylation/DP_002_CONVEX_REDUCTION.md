# DP-002 mathematical reduction — fixed-family weighted covers

Date: 2026-09-26
Status: DERIVED / requires independent proof audit and literature collision search.

## Source semantics checked
Cai–Himmelmann–Ostermann §3.6 defines weighted covers by splitting each positive vertex coefficient among multiple pure covers. For each vertex v the weights lie in [0,1] and sum to 1. The weighted circuit numbers use those allocated coefficients. Their Eq. (13) for CC(4)+CC(9) is explicitly a sum of square/cube/fourth-root monomials in the weights, and they state direct symbolic optimization is infeasible.

Primary: https://doi.org/10.1007/s10910-024-01687-5

## Reduction
Fix:
- positive coefficients c_v > 0;
- a finite family J of admissible circuits;
- barycentric vectors lambda_j over the positive vertices of each circuit j;
- allocation variables a_(j,v) >= 0 with sum_{j:v in j} a_(j,v)=c_v.

The circuit contribution is
Theta_j(a_j) = product_{v in j} (a_(j,v)/lambda_(j,v))^(lambda_(j,v)),
where lambda_(j,v)>0 and sum_v lambda_(j,v)=1.

Each Theta_j is a positive constant times a weighted geometric mean. The weighted geometric mean is concave on the nonnegative orthant. Therefore
Theta(a)=sum_j Theta_j(a_j)
is concave.

The feasible allocation set is a product-coupled polytope defined by affine equalities and nonnegativity. Consequently, maximizing Theta over this set is a convex-optimization problem in the standard sense (equivalently minimize -Theta, a convex function).

## What this does and does not solve
It DOES mean that for a fixed numerical eta (hence fixed coefficients) and fixed admitted circuit family, coarse discretization/Monte Carlo is unnecessary in principle: a global optimum can be obtained with convex-optimization machinery and certified by primal/dual/KKT conditions.

It DOES NOT immediately solve the paper's symbolic-coefficient problem. The optimizer can vary with eta, and deriving a closed symbolic description of the optimal value/active set over the 12-dimensional kinetic-parameter region remains nontrivial.

It also does not prove that restricting J to circuits arising from the 16 pure covers is globally sufficient among all SONC decompositions unless that combinatorial completeness is separately established.

## Research opportunity
1. Numerically solve the exact fixed-eta convex problem at large samples.
2. Record active-set patterns and dual multipliers.
3. Determine whether only a small number of active-set regimes occur.
4. Infer semialgebraic boundaries between regimes.
5. Prove those boundaries and derive symbolic piecewise-optimal weighted covers.
6. Compare certified region against CC(15), union of 16 pure covers, and paper's equal-weight homotopies.

A small active-set atlas could convert the authors' stated symbolic infeasibility into a finite symbolic classification.

## Adversarial checks required
- independent Hessian/concavity proof;
- CVXPY/geometric-program or conic formulation independent of SLSQP;
- reproduce Example 3.3 optimum w≈0.5497 and Theta≈3.7996;
- reproduce Eq. (13) CC(4)+CC(9);
- test boundary allocations where some a_(j,v)=0;
- compare against released Julia code;
- SONC/SAGE literature audit before novelty claim.
