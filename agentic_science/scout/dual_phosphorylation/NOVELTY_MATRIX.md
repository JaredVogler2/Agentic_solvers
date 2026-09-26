# Claim-by-claim novelty matrix

Date: 2026-09-26
Purpose: manuscript claims must be no stronger than this table.

| Claim | Status | Closest prior art / collision | Defensible delta before expert review |
|---|---|---|---|
| exact A/y+B+Cy elimination | KNOWN mathematics | sharp AM-GM / partial minimization | formalized building block, not novelty alone |
| global nonnegativity iff reduced threshold | VERIFIED, novelty weak | standard partial minimization | explicit theorem in support-preprocessing pipeline |
| DP exact kinetic classification | PRIOR ART | Feliu et al. 2020/2022 | none; never claim |
| DP one-variable boundary | PRIOR ART COLLISION | Feliu Theorem 4.4 | coefficient-agnostic threshold/certificate representation only |
| one-negative-term AGE/SONC exactness | PRIOR ART | SAGE/SONC/Wang | none |
| optimal SONC optimization | PRIOR ART | Papp and related algorithms | none |
| centered three-layer support detector | CANDIDATE | lattice-width algorithms exist | distinguished negative exponent + finite basis enumeration integrated with elimination |
| fixed-rank candidate bound | CANDIDATE | elementary linear algebra; likely implicit | explicit O(C(m,r)3^r) support-preprocessing guarantee |
| stationary Laurent degree bound | CANDIDATE | sparse elimination/fewnomial theory | explicit support-range bound; sharp degree 12 for DP |
| algebraic AGE certificate recovery after TLE | CANDIDATE | generic AGE primal-dual map known | surviving minimizer is univariate algebraic with degree bound; certificate recovered from isolated root |
| weighted-cover Example 3.3 identity | NEW DERIVATION, example-level | Cai numerical/discretized weighted optimum | exact quartic z^4-z-1 and w=z^-3 bridge |
| common-rate DP scaling invariance | CANDIDATE | homogeneity/projectivization likely known generally | exact consequence: Cai U[0,N]^12 conditional classification laws identical for all N |
| Pantea CRN signomial optimization | PRIOR ART COLLISION broadly | Murray conditional-SAGE application | only explicit seven-term TLE threshold/degree specialization remains candidate |
| iterated TLE when AC=D^2 | CANDIDATE but elementary | generic partial minimization/factorization | closure theorem + detection/application needed for significance |
| 8-15x computational speedups | EMPIRICAL only | generic solver comparisons | reproducible support-specific preprocessing benchmark; no universal performance claim |

## Current manuscript novelty thesis
Do not sell any single row as revolutionary. The candidate contribution is a coherent **support-guided preprocessing and certification pipeline**:
1. detect centered three-layer directions exactly from sparse exponent support;
2. eliminate one positive variable analytically;
3. in the two-variable case derive a support-only algebraic degree bound for the remaining stationary equation;
4. isolate/filter roots exactly and recover the sharp AGE certificate;
5. optionally iterate under a factorization closure condition;
6. apply to structured CRN polynomials with formal and reproducible verification.

## Expert question
Is this integrated theorem/algorithm package, with the stated complexity and algebraic-certificate consequences, sufficiently new relative to geometric programming variable projection, SAGE presolve, lattice-width methods, and sparse discriminant theory to merit publication? This is the principal human-expert judgment remaining after the autonomous audit.
