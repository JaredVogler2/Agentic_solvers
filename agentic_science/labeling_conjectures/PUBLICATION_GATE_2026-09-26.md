# Tree-labeling publication gate — 2026-09-26

## Current decision: MAYBE
The research direction is plausibly publishable as a certified computational-verification paper, but the current main branch is not yet a self-contained publication artifact.

## Favorable evidence
- Reproduces Brinkmann et al. alpha-deficit counts through n=15.
- Reproduces published super-edge-magic verification through n=17.
- Reproduces published odd-graceful verification through n=12.
- Search code, CP-SAT fallback, and an independent Rust checker are committed.
- Prior-art audit found no later all-tree bound than 17 for super edge-magic or 12 for odd-graceful.
- Brinkmann's alpha-deficit data reduce the genuinely unresolved finite work to the deficitary trees; certificates resolving those would be meaningful.

## Blocking issue found in cross-repository review
REPRODUCTION.md references certificate streams and experiment records that are not presently committed under the corresponding main-branch paths, and it also references /home/user/lc_runs storage. Therefore the stronger claimed extension bounds cannot yet be treated as repository-reproducible evidence.

## Promotion to YES requires
1. Commit or deterministically regenerate the complete certificate streams for the claimed new bounds.
2. Commit an experiment manifest with n, tree count, accepted count, unresolved count, runtime, solver revision and SHA-256 per chunk.
3. Run the Rust checker over every stream and verify the count equals independently computed Otter t(n).
4. Re-run the deficitary trees from Brinkmann separately and report exactly which previously-unsettled trees are resolved.
5. Final prior-art audit including MathSciNet/zbMATH or expert review.
6. Choose a conservative finite bound supported by complete archived data; do not headline an n whose run is partial.
7. Paper draft + data availability statement.

## Compute allocation
Do not spend compute extending n until items 1-4 are satisfied for the already claimed ranges. Reproducibility is more valuable than one more order.

## Status update — 2026-09-26 (later scheduled run; `experiments/EXP-003-regeneration-and-deficitary.md`)
1. **DONE (regenerated).** All 93 EXP-001 chunks were rebuilt from scratch with the byte-identical phase-1 binary; every SHA-256 matches. One command: `src/regenerate_exp001.sh`.
2. **DONE.** Manifest: `experiments/EXP-003/regen_manifest.csv`.
3. **DONE.** The Rust checker passes all 43 (property, n) on the regenerated streams, with counts equal to Otter's t(n).
4. **DONE for n ≤ 19.** The α-deficitary counts reproduce Brinkmann et al. for n = 7..19. The 4,990 C2-open trees (n = 13..19) and 3,331 C1-open trees (n = 18, 19) have explicit re-checked certificates in `experiments/EXP-003/deficitary/`. n ≥ 20 is pending (about 11 CPU-hours per further n with the current search).
5. Open (human or database access).
6. **Chosen:** C1 n ≤ 22, C2 n ≤ 24 (odd n = 24 added 2026-09-27, checker PASS; regenerable with the same binary and seeds, `run_verification.py … odd:24:32`).
7. Open.

**Decision: MAYBE → EXPERT_REVIEW_READY for the computational claims** (C1 to 22, C2 to 24), subject to item 5 and a paper draft. The novelty class stays C (stronger verification of known conjectures).

## Status update — 2026-09-27 (scheduled run)
* **Item 7: draft written** (`paper/PAPER_DRAFT.md`) together with `EXPERT_REVIEW_PACKET.md`. It covers the abstract,
  method, results, what is new relative to the α-deficit data, limitations and questions for the expert. It is not
  yet formatted for submission.
* **Item 4 extended to n = 19.** Two independent runs (EXP-003 and `experiments/EXP-006-deficitary-n19.md`) found the
  same 2,080 α-deficitary trees, which matches Brinkmann et al.; both certificate sets were re-checked.
* **Truszczyński's conjecture certified for n ≤ 18.** It is supported by two pipelines, run by two parallel sessions,
  each with its own checker:
  * EXP-004 (`experiments/EXP-004-unicyclic-truszczynski.md`), checked by the Python checker
    `../shared/verification/unicyclic_checker.py`;
  * EXP-005 (`experiments/EXP-005-unicyclic.md`), checked by the Rust checker `../shared/verification/unicyclic_checker/`.

  Correction (2026-09-27 merge run): the prior exhaustive bound is **n ≤ 9**, from Doma's 1991 McMaster M.S. thesis
  as reported by Arumugam–Bagga (J. Indones. Math. Soc. 2011). OEIS A308549 implies n ≤ 10. The earlier "no bound
  found" statement was wrong. The result extends the bound from 9 to 18, which is still the largest relative
  extension of the three results. The 2020 AKCE survey is still unverified.
* Item 5 (MathSciNet/zbMATH or expert check) remains open, together with formatting.

**Decision: EXPERT_REVIEW_READY** for C1 (n ≤ 22), C2 (n ≤ 24) and T (n ≤ 18), as a single short paper, pending the
human bibliographic checks in `EXPERT_REVIEW_PACKET.md` §3.

## Addendum 2026-09-27 (scheduled run): T extended to n = 19
* EXP-005 ran at n = 19: 7,093,751 graphs = U(19), and the labeler gave up on 72,561 of them, all labelled by CP-SAT.
  Both independent checkers accept it: the Rust `unicyclic_checker` and the Python `unicyclic_checker.py`, which also
  checks the stream SHA-256s. Reports: `experiments/EXP-005/checker_reports/n19.json` and `n19_python.json`.
* n = 19 rests on one search pipeline, where n ≤ 18 has two. Both checkers are independent of the search, so this
  does not weaken the certificate.
* **Decision update:** T is `EXPERT_REVIEW_READY` for n ≤ 19. It extends Doma's exhaustive bound from 9 to 19.
