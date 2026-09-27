# EXP-003: clean regeneration of EXP-001, and certificates for the α-deficitary trees

| Field | Value |
|---|---|
| ID | EXP-003 |
| Date | 2026-09-26 (scheduled run, fresh container) |
| Purpose | Close items 1–4 of `../PUBLICATION_GATE_2026-09-26.md`. The EXP-001 certificate streams lived only in `/home/user/lc_runs` of a container that no longer exists. |
| Status | **Done** for items 1–3. Item 4 is done for n ≤ 19. |

## 1. Deterministic regeneration (gate items 1–3)

Setup:
* `src/labeler.c` was checked out at commit `5311a0a` and built with gcc 13.3.0 `-O3 -march=native`. The binary's
  SHA-256 is `bf200a4a…dcfb`, **byte-identical** to the phase-1 binary recorded in EXP-001.
* nauty 2.8.8+ds-5 (Ubuntu package) and the unchanged driver `src/run_verification.py`, with the same seeds and
  chunkings, 4 jobs.

Result: **all 93 chunks (odd n = 2..23, sem n = 2..22) reproduce the SHA-256, tree count and zero FAIL/NONE of their
committed EXP-001 chunk JSON.** Wall time was 3.6 labeler-hours, and the compressed streams total 0.81 GB.
* Per-chunk manifest: `EXP-003/regen_manifest.csv`. Columns: n, residue/mod, seed, trees, labelled, fail, none,
  runtime, compressed size, SHA-256, match flag, labeler binary hash and nauty version.

The independent Rust checker (`shared/verification/tree_label_checker`) was then run over the regenerated streams
(`EXP-003/checker_results.jsonl`):
* **PASS for all 43 (property, n)**: odd 2..23 and sem 2..22;
* every line is a valid labeling; the trees are pairwise non-isomorphic; the count equals Otter's t(n); there are no
  FAIL/NONE lines; each chunk's SHA-256 matches its JSON.

So the streams do not need to be archived to be reproducible. `src/regenerate_exp001.sh WORKDIR` rebuilds the binary,
regenerates every chunk, compares the hashes and runs the checker, all in one command.

## 2. The α-deficitary trees (gate item 4)

Every α-labeled tree is odd-graceful and super edge-magic (`../PROBLEM.md`). So the trees that the α-deficit
computation of Brinkmann et al. (DMTCS 2012) leaves open for C1 and C2 are exactly the trees with **no α-labeling**.

`nauty-gentreeg -q -p n | labeler alpha 2000000000 7` was run for n = 7..19. Every tree was either α-labeled or
exhausted; no run hit the cap. Summary in `EXP-003/alpha_summary.csv`:

| n | trees | no α-labeling (ours) | Brinkmann et al. 2012 | labeler s |
|---|---|---|---|---|
| 7–12 | 11 … 551 | 1, 2, 5, 11, 22, 44 | same | < 0.1 |
| 13 | 1,301 | 82 | 82 | 0.3 |
| 14 | 3,159 | 147 | 147 | 1.7 |
| 15 | 7,741 | 254 | 254 | 7.6 |
| 16 | 19,320 | 432 | 432 | 41 |
| 17 | 48,629 | 744 | 744 | 215 |
| 18 | 123,867 | **1,251** | 1,251 | 1,231 |
| 19 | 317,955 | **2,080** | 2,080 | 6,972 |

Previously R1 reproduced these counts to n = 15. They now agree to n = 19, the range to which Brinkmann et al.
cross-checked their own two programs.

`src/deficitary_certs.py` pairs each α-NONE tree, line by line, with its odd-graceful and super edge-magic
certificates from the regenerated streams. The trees are the same because the generator order is the same; this is
asserted on every line. It re-checks both labelings in Python directly from the definitions, with no code shared with
`labeler.c` or the Rust checker. Output: `EXP-003/deficitary/n{7..19}.tsv`, 5,075 trees, in the columns
`n, parent array, odd-graceful labels, super edge-magic labels`.

**What this settles that was not settled before.** These statements take the published bounds (C1 ≤ 17, C2 ≤ 12) and
Brinkmann's data as given:
* **C2 (odd-graceful):** the 82 + 147 + 254 + 432 + 744 + 1,251 + 2,080 = **4,990** α-deficitary trees with 13 ≤ n ≤ 19 are
  exactly the trees that neither the published odd-graceful bound nor the α-deficit data cover. Each now has an
  explicit, re-checked odd-graceful labeling.
* **C1 (super edge-magic):** the 1,251 + 2,080 = **3,331** α-deficitary trees with n = 18, 19 are exactly the trees
  at those sizes that neither Lee–Shan nor the α-deficit data cover. Each now has an explicit, re-checked super edge-magic labeling.

The certificates for all t(n) trees (EXP-001, reproduced here) do not depend on Brinkmann's uncertified data. This list
only identifies which of our certificates are *new information* rather than consequences of known results.

## Remaining gate items
* Item 4 beyond n = 19. The α search costs about 5.7× more per n (n = 19 took 1.9 h on one core; n = 20 would take
  about 11 h). For n ≥ 20 a faster α-deficit method (or Brinkmann's code) is needed.
* Item 5: a MathSciNet/zbMATH audit, or an expert, is still required.
* Item 6: the conservative headline supported by complete, reproducible data is **C1 for n ≤ 22 and C2 for n ≤ 23**.
* Item 7: paper draft.

## Addendum (2026-09-27): second independent regeneration, different binary

A later scheduled session, which had not seen this experiment (it ran concurrently), regenerated all 93 EXP-001 chunks
again in another fresh container. It used the same `5311a0a` source, nauty 2.8.8+ds-5 and the same seeds and chunking.
This time gcc 13.3.0 `-O3 -march=native` on a different host CPU gave a **different labeler binary**, with SHA-256
`c24f1c0a…2b87` rather than `bf200a4a…dcfb`.

Result: **93/93 chunks reproduce the committed SHA-256, tree count and zero FAIL/NONE**
(`EXP-003/regen2_second_container.csv`). Labeler wall time: sem n = 22 took 7,863 s and odd n = 23 took 2,169 s,
both on 4 jobs.

So the certificate streams are byte-deterministic across compiler code generation, not only across repeat runs of
one binary. Because the streams are identical, the checker PASS in §1 applies to this run too.
