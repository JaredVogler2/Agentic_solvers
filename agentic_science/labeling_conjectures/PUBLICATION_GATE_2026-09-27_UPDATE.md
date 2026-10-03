# Tree-labeling publication gate — update 2026-09-27

Supersedes the decision line of `PUBLICATION_GATE_2026-09-26.md`. **New decision: EXPERT_REVIEW_READY** for the
conservative claim below. Not publicly established; not priority-confirmed (no MathSciNet/zbMATH search yet).

## Claim
- **C1:** every tree with 2 ≤ n ≤ 22 vertices is super edge-magic (standing bound: 17, Lee–Shan 2002, unrefereed talk).
- **C2:** every tree with 2 ≤ n ≤ 23 vertices is odd-graceful (standing bound: 12, Barrientos).

## Gate items
| # | item | status |
|---|---|---|
| 1 | complete certificate streams committed or deterministically regenerable | **DONE.** `src/regenerate_exp001.py` regenerated all 93 chunks (43 (property, n) sets) on a fresh container from the repository alone: 0 SHA-256 mismatches against `experiments/EXP-001/chunks/`, 0 count mismatches. The streams are byte-identical although the labeler binary differs (different gcc/CPU from the original run), so the result does not depend on one binary. |
| 2 | experiment manifest (n, trees, accepted, unresolved, runtime, revision, SHA-256 per chunk) | **DONE.** `experiments/EXP-001/regen_2026-09-27/regen_manifest.json` (per-chunk SHA-256, t(n), verdict), `run_totals.txt` (runtimes), committed chunk JSONs (seed, counts, labeler commit). |
| 3 | Rust checker over every stream; count = independently computed Otter t(n) | **DONE.** `checker_results.jsonl`: PASS for every (property, n); lines = t(n) (checker's own Otter + centroid count); all canonical keys distinct; 0 FAIL/NONE. |
| 4 | deficitary trees reported separately | **DONE by counting, not by listing.** Every tree has a certificate, so every Brinkmann et al. (2012) deficitary tree is included. By their Appendix A totals, the certificates newly settle the α-deficitary trees that no known implication covers: 21,258 trees for C1 (n = 18..22) and 37,378 for C2 (n = 13..23). An explicit per-tree list would need an α-mode run to n = 23 (≈ hours); optional. |
| 5 | final prior-art audit incl. MathSciNet/zbMATH | **HUMAN/EXTERNAL.** Web audit (26 Sep 2026) found no later all-tree bound. |
| 6 | conservative bound supported by complete archived data | **DONE.** Only n with all chunks complete and PASS are claimed (22 and 23). No partial n is headlined. |
| 7 | paper draft + data availability | **DONE (draft).** `PAPER_DRAFT.md`. |

## Environment of the 2026-09-27 regeneration
4 cores, gcc 13.3.0, nauty 2.8.8+ds-5, labeler built from `src/labeler.c` at HEAD with the committed Makefile.
Wall times (4 jobs): sem n=22 5,359 s; odd n=23 1,892 s; total ≈ 2.8 h.

## Remaining human items
1. Specialist checks MathSciNet/zbMATH (and Chinese-language venues) for a bound above 17 (C1) or 12 (C2).
2. Expert judges whether a verification-bound paper is publishable (likely venue: a computational note, e.g.
   *AKCE Int. J. Graphs Comb.*, *EJGTA*, or *Ars Math. Contemp.*), and decides authorship/AI disclosure.
3. Optionally, a human spot-checks certificates with their own code (the format is one line per tree; see `PROBLEM.md`).
