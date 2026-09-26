# TLE literature audit checkpoint

Date: 2026-09-26
Status: targeted, not exhaustive.

## Established prior art that must be cited / excluded from novelty
1. Partial minimization of convex functions is a standard convex-analysis operation.
2. Signomial/geometric programming already exploits log-log convex structure.
3. AGE/SAGE gives exact relative-entropy representations for one-negative-term signomials.
4. One-negative-term nonnegative polynomials admit SONC decompositions in established work (Wang and related literature).
5. Optimal SONC bounds and circuit selection have dedicated convex-duality algorithms (Papp).
6. Exact SONC certificates can be obtained through SOC / numeric-symbolic methods (Magron-Wang).
7. Lattice width and algorithms for computing lattice-width directions are established in discrete geometry.

## What targeted searches did NOT immediately locate
No directly matching result was located that combines all of:
- a centered width-two / three-level Newton-support direction around the negative exponent;
- exact analytic elimination A/y+B+Cy -> B+2sqrt(AC);
- automatic support-level detection of that eliminable coordinate;
- an a priori Laurent stationary-polynomial degree bound after elimination;
- algebraic recovery of the sharp AGE certificate from the reduced univariate root;
- application to the dual-phosphorylation hexagon.

Absence from these searches is NOT proof of novelty.

## Terminology caution
"Three-level" is overloaded and should not be used as a final name until a broader search. The geometric condition is closely related to lattice width two plus the distinguished negative exponent lying on the middle lattice hyperplane and the support occupying only the three integer levels.

Potential neutral terminology:
- centered width-two elimination;
- lattice-width-two partial minimization;
- support-guided AM-GM elimination.

## Next literature searches
- sparse polynomial variable projection;
- elimination of variables in posynomials/geometric programs;
- Newton polytope width and polynomial optimization;
- circuit/AGE certificates for width-two supports;
- tropical / A-discriminant treatments of one-negative-term signomials;
- chemical-reaction-network parameter homogeneity/projectivization.


## Kill-or-survive claim matrix

| Candidate contribution | Closest known literature | Current assessment |
|---|---|---|
| AM-GM eliminate A/y+Cy | classical AM-GM / geometric programming | KNOWN; not novelty |
| one-negative-term nonnegativity | AGE/SAGE/SONC; Wang | KNOWN |
| optimal SONC allocation | Papp duality/column generation | KNOWN |
| DP exact kinetic boundary | Feliu Theorem 4.4 | KNOWN |
| DP x3 elimination / one-variable boundary | Feliu Theorem 4.4 | COLLISION |
| centered width-two support detector | lattice-width algorithms | OPEN; exact distinguished-middle formulation audit needed |
| fixed-dimension exact enumeration O(C(m,n)3^n) | computational geometry | OPEN |
| Laurent stationary-degree bound | sparse elimination/fewnomial theory | OPEN; likely elementary but useful |
| iterated elimination under AC=D^2 | variable elimination / GP factorization | OPEN |
| exact preprocessing before AGE/SONC with provable dimension reduction | signomial optimization | OPEN; strongest current target |
| detector + exact algebraic certificate generator | optimization software/presolve | OPEN, depends on theory and benchmarks |

Any collision found later must be added here immediately.
