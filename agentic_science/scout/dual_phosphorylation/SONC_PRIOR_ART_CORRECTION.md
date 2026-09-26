# SONC prior-art collision and revised target

Date: 2026-09-26

## Collision
Optimal SONC bounds are not a new optimization problem. Papp, "Duality of sum of nonnegative circuit polynomials and optimal SONC bounds" (arXiv:1912.04718), develops convex-duality machinery and an algorithm for selecting optimal circuits / computing optimal SONC bounds. Earlier SONC software also computes bounds using geometric programming and coefficient reallocation.

Therefore the project MUST NOT claim novelty for:
- observing that weighted geometric-mean allocation is concave;
- solving a fixed numerical weighted-cover allocation by generic convex optimization;
- the concept of an optimal SONC bound.

## Revised publication target
For the three-level / one-negative-term support class, prove something stronger and explicit:

1. **Analytic partial minimization theorem.**
   For F(u,y)=A(u)/y+B(u)+C(u)y-d with A,C>0,
   inf_y F = B+2sqrt(AC)-d.

2. **SONC exactness question.**
   Determine necessary/sufficient support conditions under which the optimal SONC certificate threshold equals the true nonnegativity threshold
   inf_u [B+2sqrt(AC)].
   Equality is NOT automatic for arbitrary supports.

3. **Certificate recovery.**
   If equality holds for the DP hexagon, derive optimal circuit allocations analytically from a minimizer x*, rather than invoking a generic relative-entropy/conic solver.

4. **Iterated elimination.**
   Characterize supports permitting a sequence of three-level eliminations. Prove dimension reduction and study whether SONC exactness is preserved.

5. **Applications beyond DP.**
   Find at least one additional CRN/signomial family where the theorem yields a new exact criterion or substantially simpler certified computation.

## Kill condition
If DP support SONC exactness is already an immediate corollary of published optimal-SONC theory and no broader support theorem/new application is obtained, the DP-specific paper is not strong enough. Retain it as a case study inside a broader methods paper.

## Sources
- D. Papp, Duality of sum of nonnegative circuit polynomials and optimal SONC bounds, arXiv:1912.04718.
- SONC Algorithm / Seidler-de Wolff software and geometric-programming literature.
- Cai-Himmelmann-Ostermann, DOI 10.1007/s10910-024-01687-5.
