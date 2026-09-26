# Deep prior-art audit — publication scope

Date: 2026-09-26.

## Feliu–Kaihnsa–de Wolff–Yürük (2020/2022)
"The kinetic space of multistationarity in dual phosphorylation", arXiv:2001.08285.

The authors describe a complete determination of kinetic parameters enabling multistationarity at the network level. This means the new manuscript MUST NOT be marketed as "solving dual phosphorylation" or "completely classifying multistationarity" without a precise reconciliation of parameterizations/statements.

## Cai–Himmelmann–Ostermann (2024/2025)
"Empirically exploring the space of monostationarity in dual phosphorylation", DOI 10.1007/s10910-024-01687-5.

They explicitly focus on case a(eta)>0,b(eta)<0, the hexagonal face H, classify 16 pure covers, improve sufficient monostationarity conditions, and state that completely finding the optimal weighted cover is computationally infeasible for symbolic coefficients. They call further weighted-cover investigation future work.

This is the immediate comparison point.

## SONC/SAGE
Optimal SONC lower bounds via convex/conic optimization are prior art. Therefore:
- "weighted cover optimization is convex" is not a novelty claim;
- "we can numerically optimize SONC" is not a novelty claim.

Potential novelty must be support-/CRN-specific: exact analytical elimination, exact 1-D threshold, degree-12 stationary characterization, efficient certified algorithm, and/or a new explicit symbolic/semi-algebraic characterization of the face region.

## Search status
Targeted searches performed for combinations of:
- dual phosphorylation + hexagonal face + one-dimensional reduction;
- p_eta,H + nonnegativity;
- weighted covers + dual phosphorylation;
- exact characterization rate constants.

No equivalent A(x)/y+B(x)+C(x)y elimination has yet been located in the searched sources. This is NOT proof of novelty. Citation chasing through the Feliu paper, Cai paper, Wang's SONC/SAGE equivalence result, theses and citing papers remains required.

## Publication-safe framing
"An exact one-dimensional nonnegativity criterion for the hexagonal face polynomial arising in dual phosphorylation, with certified computational consequences."

Do not claim complete network classification.
