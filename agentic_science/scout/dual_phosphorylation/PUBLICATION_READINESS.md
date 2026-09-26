# Publication readiness matrix — DP hexagon

Date: 2026-09-26

| Gate | Status | Evidence / next action |
|---|---|---|
| Precise theorem statement | PASS-draft | THEOREM_DRAFT.md |
| Human proof | PASS-draft | AM-GM elimination + log-convex uniqueness |
| Independent numerical reproduction | PASS | 3000 random vectors, max rel disagreement 4.5e-12 |
| High precision retained witness | PASS-numerical | DP_006_HIGH_PRECISION.md, 80 digits |
| Exact interval witness | OPEN | rational root isolation + interval Q bound |
| Generic symbolic stationary equation | PASS | degree 12, 13 terms |
| Lean formalization source | IN PROGRESS | lean/DPHexagon.lean |
| Lean compiled | NOT YET | first CI failed before compilation due nested toolchain path; workflow corrected on PR #2, rerun pending |
| Pure-cover reproduction | PARTIAL | configurations/code audited; full published table reproduction pending |
| Weighted-cover comparison | PARTIAL | unrestricted optimum + paper toy example reproduced; all published homotopies pending |
| SONC prior-art audit | PARTIAL | generic convex SONC known; support-specific audit ongoing |
| CRN prior-art audit | PARTIAL | Feliu 2020 and Cai 2024 scope reconciled at high level; citation-chain audit pending |
| Large kinetic benchmark | OPEN | implement exact-vs-published criteria comparison |
| Independent code implementation | PARTIAL | direct 2-D and allocation formulations independent of 1-D threshold |
| Reproducibility manifest | OPEN | pin Python deps, seeds, hashes |
| Manuscript | OUTLINE | PAPER_OUTLINE.md |
| External expert review | OPEN | CRNT/SONC specialist recommended before submission |

## Submission rule
Do not submit or claim a new theorem as novel until:
1. Lean core compiles or the paper explicitly labels Lean as supplementary/incomplete;
2. exact/interval certificate exists for retained examples;
3. citation-chain novelty audit finds no equivalent reduction;
4. benchmark demonstrates material improvement/usefulness;
5. manuscript statements reconcile Feliu's complete kinetic-space result with Cai's unresolved face-certificate problem.
