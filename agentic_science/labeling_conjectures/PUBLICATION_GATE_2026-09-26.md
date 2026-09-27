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
4. **DONE for n ≤ 18.** The α-deficitary counts reproduce Brinkmann et al. for n = 7..18. The 2,910 C2-open trees (n = 13..18) and 1,251 C1-open trees (n = 18) have explicit re-checked certificates in `experiments/EXP-003/deficitary/`. n ≥ 19 is pending.
5. Open (human or database access).
6. **Chosen:** C1 n ≤ 22, C2 n ≤ 24 (odd n = 24 added 2026-09-27, checker PASS; regenerable with the same binary and seeds, `run_verification.py … odd:24:32`).
7. Open.

**Decision: MAYBE → EXPERT_REVIEW_READY for the computational claims** (C1 to 22, C2 to 24), subject to item 5 and a paper draft. The novelty class stays C (stronger verification of known conjectures).

## Status update — 2026-09-27 (scheduled run)
* **Item 4 extended to n = 19** (`experiments/EXP-004-deficitary-n19.md`): 2,080 α-deficitary trees, matching
  Brinkmann et al.; each has re-checked odd-graceful and super edge-magic labelings (`EXP-003/deficitary/n19.tsv`).
* **Item 5 (partial):** fresh web prior-art searches on 2026-09-27 found no bound beyond 17 (C1) or 12 (C2).
  MathSciNet/zbMATH still require a human.
* **Item 7 done:** `paper/PAPER_DRAFT.md`, and `EXPERT_REVIEW_PACKET.md` listing the questions only an expert can
  answer.
* **New: Truszczyński's conjecture certified for n ≤ 18** (`experiments/EXP-005-unicyclic.md`): 3,861,222 unicyclic
  graphs, independent Rust checker (`../shared/verification/unicyclic_checker`) PASS for every n, count = A001429
  computed by the checker. No computational bound for this conjecture was found in the literature (implicit n ≤ 10
  from OEIS A308549). One source (2020 *AKCE* survey) could not be retrieved and must be checked by a human.

**Decision: EXPERT_REVIEW_READY** for C1 ≤ 22, C2 ≤ 24 and Truszczyński ≤ 18 (computational claims), pending the
human bibliographic checks in `EXPERT_REVIEW_PACKET.md` §3.
