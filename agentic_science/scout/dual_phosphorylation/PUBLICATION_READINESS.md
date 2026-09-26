# Publication readiness matrix — DP hexagon

Date: 2026-09-26

| Gate | Status | Evidence / next action |
|---|---|---|
| Precise theorem statement | PASS-draft | exact y-elimination / 1-D threshold |
| Human proof | PASS-draft | AM-GM elimination + log-convex uniqueness |
| Independent numerical reproduction | PASS | 3000 random vectors, max rel disagreement ~4.5e-12 |
| High precision witness | PASS | 80-digit recomputation |
| Exact retained-witness certificate | PASS-core | rational degree-12 root isolation, exact sign filtering, rational positive margin lower bound in dp_009 |
| Generic symbolic stationary equation | PASS | degree 12, 13 nonzero powers generically |
| Lean lower-bound lemma | FORMALLY VERIFIED | Lean 4.24 + Mathlib CI run 36251813245 passed; merged to main in a8dcb7c5 |
| Lean attainment lemma | FORMALLY VERIFIED | repaired proof compiled in Lean 4.24 + Mathlib CI run 36251813245; merged to main in a8dcb7c5 |
| Full Lean reduction/uniqueness | OPEN | after elementary lemmas compile |
| Pure-cover benchmark | PASS-initial | 30k case-4 samples, exact-only 29, false-positive 0 |
| Published sampling-protocol reproduction | OPEN | match Cai box sizes/sample process exactly |
| Weighted-cover comparison | PARTIAL | toy optimum + unrestricted optimizer; all published homotopies pending |
| SONC prior-art audit | PARTIAL | generic optimization known |
| Feliu 2020/2022 audit | CRITICAL CORRECTION COMPLETE at high level | Feliu already completely determines kinetic region and parameterizes boundary |
| Novelty vs Feliu Section 4 boundary | HIGH-RISK PARTIAL COLLISION | Theorem 4.4 already analytically eliminates x3 and parametrizes boundary by s=x1; DP-only dimensional-reduction novelty is unsafe. Exact formula identity test remains. |
| Manuscript | DRAFT | paper/PAPER_DRAFT.md, scope corrected |
| External expert review | OPEN | essential before submission |

## Current publication thesis
NOT: first complete classification of dual phosphorylation.

Candidate thesis:
A support-specific exact analytical elimination reduces the hexagonal face nonnegativity problem to a unique one-dimensional minimization / degree-12 algebraic decision, providing a simpler exact representation and computational method than the existing boundary parametrization and clarifying the optimum sought by weighted SONC covers.

## Submission rule
Do not submit until:
1. Lean elementary core is green or removed from claims;
2. comparison with Feliu Section 4 establishes a genuinely new theorem, simplification, algorithmic advantage, or generalization;
3. citation-chain audit finds no equivalent reduction;
4. published experiment reproduction and benchmark are complete;
5. external CRNT/SONC expert reviews the novelty framing.
