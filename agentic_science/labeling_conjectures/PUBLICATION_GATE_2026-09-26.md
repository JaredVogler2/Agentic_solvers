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
