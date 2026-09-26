# Reproduction log

## GR-001 — exact small-order deck uniqueness baseline

**Date:** 2026-09-26  
**Status:** REPRODUCED baseline / sanity check; not a novelty claim.

### Method
Used the NetworkX graph atlas, which contains all unlabeled simple graphs through order 7. Restricted to orders 3..7. For every graph, every one-vertex-deleted card was canonicalized by exhaustively testing every permutation of the card's vertices and selecting the lexicographically least upper-triangular adjacency bit string. The sorted multiset of card strings is the deck signature.

This intentionally slow implementation avoids probabilistic hashing and avoids depending on an external canonical-labeling algorithm.

### Coverage and result

| n | unlabeled graphs tested |
|---|---:|
| 3 | 4 |
| 4 | 11 |
| 5 | 34 |
| 6 | 156 |
| 7 | 1044 |
| **total** | **1249** |

Observed exact deck-signature collisions between nonisomorphic atlas graphs: **0**.

### Interpretation
This is expected from known reconstruction results and establishes only that our representation and first checker behave correctly on a complete small baseline. It is not evidence of novelty and does not materially advance the known reconstruction frontier.

### Next
GR-002 must be independently implemented without reusing canonicalization code, preferably using nauty/Traces canonical labels. Only after agreement do we use the pipeline for larger searches and near-collision mining.
