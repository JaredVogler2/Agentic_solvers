# EXP-006: the α-deficitary trees on 19 vertices (second, independent run)

| Field | Value |
|---|---|
| ID | EXP-006. This run was numbered EXP-004 on branch `claude/adoring-davinci-vznrmb` (PR #11) and renumbered at merge, because `main` had meanwhile used EXP-004 for the unicyclic run. |
| Date | 2026-09-27 (scheduled run, fresh container) |
| Purpose | Extend gate item 4 of `../PUBLICATION_GATE_2026-09-26.md` from n ≤ 18 to n = 19. |
| Status | **Done.** |

## Setup
* `src/labeler.c` at the current `main` (built with gcc 13.3.0 `-O3 -march=native`; binary SHA-256
  `5739c6b7…eabc5`, not byte-identical to the phase-1 binary because later commits changed logging and the n = 1 / SKIPCYCLE
  paths; α-mode search logic unchanged). nauty 2.8.8+ds-5.
* α search split into two residue classes: `nauty-gentreeg -q -p 19 R/2 | labeler alpha 2000000000 7`, R = 0, 1.
* Odd-graceful and super edge-magic streams for the same two residue classes (so the generator order matches line
  for line): `labeler odd|sem 2000000000 (19·100003 + 7R + 2)`. 0 FAIL/NONE in all four runs.

## Result
| residue | trees | α-labeled | no α-labeling | α CPU (s) |
|---|---|---|---|---|
| 0/2 | 157,032 | 156,004 | 1,028 | 4,943 |
| 1/2 | 160,923 | 159,871 | 1,052 | 5,053 |
| **total** | **317,955** | 315,875 | **2,080** | 9,996 |

2,080 equals the n = 19 total of Brinkmann et al. (DMTCS 2012, Appendix A). No run hit the cap
(max 2.03 × 10⁸ backtracks on one tree).

`src/deficitary_certs.py` paired each of the 2,080 trees with its odd-graceful and super edge-magic labeling and
re-checked both in Python from the definitions: all certified. Output: `EXP-003/deficitary/n19.tsv` (2,080 lines).
Row added to `EXP-003/alpha_summary.csv` (the hash there is of the concatenated residue-0 then residue-1 α streams).

## What this adds
* C2: the α-deficitary trees now explicitly certified run over 13 ≤ n ≤ 19: 2,910 + 2,080 = **4,990 trees**.
* C1: over 18 ≤ n ≤ 19: 1,251 + 2,080 = **3,331 trees**.
* Brinkmann et al. cross-checked their two programs only to n = 19; our count is a third independent computation
  agreeing at n = 19.

For n = 20 the α search is estimated at ≈ 11 core-hours; not attempted.

## Merge note (2026-09-27)
A parallel session ran the same computation independently; that run is recorded in `EXP-003-regeneration-and-deficitary.md`.
* Both runs found the same 2,080 α-deficitary trees: the sorted parent arrays agree (SHA-256 `e066aec0…3732`).
* The labelings differ, because the two runs used different seeds.
* `EXP-003/deficitary/n19.tsv` and the n = 19 row of `EXP-003/alpha_summary.csv` are from the `main` run.
* This run's labelings are kept in `EXP-003/deficitary/n19_run2.tsv` as a second certificate set.
