# Reproduction of published computational results

Before extending any bound, the search engine had to reproduce what is already published. All runs used the environment in `../ENVIRONMENT.md`.

## R1. Trees without an α-labeling, n ≤ 15 — REPRODUCED

**Published:** Brinkmann, Crevals, Mélot, Rylands, Steffen, "α-Labelings and the Structure of Trees with Nonzero α-Deficit", *DMTCS* 14:1 (2012) 159–174, Appendix A (https://dmtcs.episciences.org/569). It tabulates trees with nonzero α-deficit by maximum degree, for n ≤ 26.

**Ours:** `nauty-gentreeg -q -p n | labeler alpha 2000000000 7`. Every tree is either given an α-labeling (a certificate) or the search runs to exhaustion (`NONE`). No run hit the cap.

| n | trees | NONE (ours) | nonzero α-deficit (Brinkmann et al., summed over the table) |
|---|---|---|---|
| ≤ 6 | — | 0 | 0 ("no trees with nonzero deficit and less than 7 vertices") |
| 7 | 11 | 1 | 1 |
| 8 | 23 | 2 | 1 + 1 = 2 |
| 9 | 47 | 5 | 1 + 3 + 1 = 5 |
| 10 | 106 | 11 | 2 + 5 + 3 + 1 = 11 |
| 11 | 235 | 22 | 11 + 7 + 3 + 1 = 22 |
| 12 | 551 | 44 | 1 + 15 + 17 + 7 + 3 + 1 = 44 |
| 13 | 1301 | 82 | 81 (deficit 1) + 1 (deficit 2) = 82 |
| 14 | 3159 | 147 | 145 + 2 = 147 |
| 15 | 7741 | 254 | 250 + 4 = 254 |

All nine counts agree. This shows the exhaustive branch of the search is sound **in α mode**: its pruning and symmetry reductions keep at least one α-labeling for every tree that has one.

It does not by itself validate the `sem` and `odd` modes. Those have their own candidate masks, the `sem` window enumeration, and their own root restrictions. R5 covers them directly.

## R2. Super edge-magic trees, n ≤ 17 (Lee & Shan 2002) — REPRODUCED

Every tree with 2 ≤ n ≤ 17 vertices received a super edge-magic labeling (certificates in `/home/user/lc_runs/sem/`, summarized in `experiments/EXP-001-sem-odd-verification.md`). This matches the published claim. The independent-checker status is in the experiment record.

## R3. Odd-graceful trees, n ≤ 12 (Gnanajothi 1991; Barrientos) — REPRODUCED

Every tree with 2 ≤ n ≤ 12 vertices received an odd-graceful labeling. Same storage and checking as R2.

## R4. Tree counts

Our certificate streams have t(n) lines for every completed n, where t(n) is OEIS A000055 (1, 1, 1, 2, 3, 6, 11, 23, 47, 106, 235, 551, 1301, 3159, 7741, 19320, 48629, 123867, 317955, 823065, 2144505, 5623756, 14828074, 39299897, 104636890, 279793450, … for n = 1, 2, …). We computed t(n) with Otter's formula (`src/tree_counts.py`) before the runs, and the independent checker recomputes it separately.

## R5. Soundness of the search in every mode — VALIDATED (red team)

The red team built a counting variant of the production source: no early stop, no budget, construction off. It compared, tree by tree, the number of labelings the reduced search can reach against an independent brute-force count under the same root and sibling constraints:

| Mode | n |
|---|---|
| sem, fixed windows | ≤ 12 |
| sem, free window | ≤ 10 |
| odd | ≤ 11 (18,319,358 constrained labelings out of 226M at n = 11) |
| grac | ≤ 10 |
| alpha | ≤ 10, including all 19 trees with no α-labeling |

Every count matched. The constrained count was nonzero exactly when the unrestricted count was.

Separately, the production binary's NONE answers were compared with brute force on **all connected graphs**:
- sem with n ≤ 8 (7,854 NONE at n = 8);
- odd with n ≤ 8 (10,935 NONE at n = 8);
- sem free-window with n ≤ 7;
- grac with n ≤ 6.

There were 0 unsound NONE answers and 0 invalid labelings. The number of connected graphs found odd-graceful equals the number of connected bipartite graphs (OEIS A005142) for n ≤ 8.

The harness and the brute-force counts are in `validation/redteam/`.

## Discrepancies

None so far.
