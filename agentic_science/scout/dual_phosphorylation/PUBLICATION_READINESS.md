# Publication readiness matrix — TLE methods paper

Date: 2026-09-26

| Gate | Status | Evidence / next action |
|---|---|---|
| Elementary TLE lower bound + attainment | FORMALLY VERIFIED | Lean 4.24 + Mathlib CI run 36251813245; merged main a8dcb7c5 |
| Global nonnegativity iff after elimination | FORMALLY VERIFIED | Lean 4.24 + Mathlib; CI runs 36256424772, 36256429757, 36256437154 passed on main |
| DP exact rational witness | PASS-core | degree-12 rational root isolation, exact sign filter, rational positive margin |
| DP Feliu novelty | FAIL as standalone | Feliu Theorem 4.4 already eliminates x3 and parametrizes boundary by x1 |
| Generic AGE/SONC exactness novelty | FAIL as standalone | established one-negative-term AGE/SONC literature |
| Optimal SONC optimization novelty | FAIL as standalone | Papp and related work |
| Support-direction theorem | PASS for DP | unique primitive centered direction +/- (0,1) proved |
| General support detection algorithm | PASS-draft | exact rank-basis enumeration tle_002_exact_detect.py; fixed-dimension candidate bound O(C(m,n)3^n); rank-deficient quotient treatment/proof polish remains |
| Stationary degree bound | PASS-draft | support-only Laurent bound; DP gives degree <=12 |
| Weighted-cover bridge | PASS example | Cai Example 3.3: z^4-z-1=0, w*=z^-3, exact same optimum |
| Scaling invariance | PASS-draft | common kappa scaling proof + numerical regression; novelty audit open |
| Arbitrary-coefficient benchmark | REPRODUCED | N=1000 and N=5000, ~8x reference speedup, <=1.2e-14 discrepancy |
| Mature AGE/REP solver benchmark | PASS-initial | sageopt 0.6.1 + ECOS in reproducibility CI; 100-instance script active and workflow green. Need archive exact 100-instance metrics and optional MOSEK/expert benchmark |
| Second application | PASS-draft | Pantea-Koeppl-Craciun bivariate injectivity core; later SAGE collision audit open |
| Iterated elimination theorem | PASS-sufficient / novelty open | if A*C=D^2 in retained finite class, elimination remains finite and iterates; factorized subclass A=RS^2,C=RT^2. Need prior-art audit/natural application |
| Literature audit | PARTIAL | major Feliu/AGE/SONC/lattice-width collisions identified |
| Manuscript | REWRITTEN DRAFT | now methods-first TLE paper, DP + second CRN applications |
| Reproducibility CI | PASS | repeated green main runs including 36256470057; detector/scaling/bridge/direct benchmark/second CRN/SAGE comparison |
| External expert review | OPEN | CRNT + SAGE/SONC expert required before submission |

## Current publication thesis
A support-guided exact partial-minimization rule for centered width-two/three-level sparse one-negative-term signomials, with support detection, algebraic degree/certificate bounds, and applications to biochemical reaction-network nonnegativity.

Dual phosphorylation is an application, NOT a newly solved classification problem.

## Strongest new pieces at this checkpoint
1. Support-selected unique elimination direction for the DP Newton support.
2. Support-only stationary algebraic degree bound, attaining 12 for DP.
3. Exact algebraic primal/weighted-cover bridge for Cai Example 3.3.
4. Common-rate projective scaling invariance showing Cai's four uniform box experiments have identical theoretical classification distributions.
5. Second CRN application giving a sharp TLE threshold for the seven-term Pantea-Koeppl-Craciun bivariate determinant core.
6. Lean-verified elementary elimination core and exact rational DP certificate pipeline.

## Submission blockers
- broader novelty audit for width-two support-guided elimination;
- mature AGE/REP benchmark;
- stronger general theorem (iterated class or complexity/certificate theorem);
- later-SAGE audit of second CRN application;
- external expert novelty review;
- final theorem-proof polish, bibliography, figures, archived release/DOI.
