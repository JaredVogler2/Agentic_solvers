# EXP-004: Truszczyński's conjecture for unicyclic graphs, certified

| Field | Value |
|---|---|
| ID | EXP-004 (supersedes the uncertified F-LC-003 run, whose data lived only in a lost container) |
| Date | 2026-09-27 (scheduled run, fresh container) |
| Hypothesis | Every connected unicyclic graph on n vertices other than the cycle C_n is graceful (Truszczyński 1984; C_n itself is graceful iff n ≡ 0, 3 mod 4, Rosa 1967). |
| Status | **CERTIFIED for 3 ≤ n ≤ 18.** n = 18 added in the 2026-09-27 merge run; see the n = 18 section at the bottom. |
| Validation | New independent checker `../../shared/verification/unicyclic_checker.py` (no code shared with the search, nauty or networkx). |

## Pipeline

* **Generator:** `nauty-geng -q -c n n:n res/mod` (nauty 2.8.8+ds-5): connected graphs with n vertices and n edges.
* **Search:** `src/labeler.c` at commit `376cd58`, mode `grac`, built as `labeler2` with gcc 13.3.0
  `-O3 -march=native` from a file named `labeler.c` (binary SHA-256 `5739c6b7…abc5`, `EXP-004/labeler2.sha256`).
  `SKIPCYCLE=1` writes C_n as a `CYCLE` line. Cap 2 × 10⁶ backtracks per graph; seed `n·100003 + 7·res + mod`.
* **Fallback:** every graph the capped search gives up on (`FAIL`) goes to `src/cpsat_graceful.py` (OR-Tools 9.15
  CP-SAT, one worker, 600 s limit). Its labellings are committed in `EXP-004/fallback/` because CP-SAT output is not
  guaranteed to be reproducible. (It was reproducible for n = 14, 15 in a re-run.)
* **Driver:** `src/run_unicyclic.py`; chunk summaries (with the SHA-256 of each uncompressed stream) in
  `EXP-004/chunks/`.
* **One-command regeneration and check:** `src/regenerate_exp004.sh WORKDIR [MAXN] [JOBS]`. Tested for MAXN = 14:
  12/12 chunk hashes reproduce, checker PASS. A separate re-run of n = 14, 15 reproduced the stream hashes and the
  fallback files byte for byte.

## The independent checker

`shared/verification/unicyclic_checker.py`, written from the definitions. Per n, all chunks together, it confirms:
1. every line decodes (its own graph6 decoder) to a connected graph on n vertices with exactly n edges;
2. every labelling, from the stream or from a fallback file, is graceful: an injection into {0..n} whose n edge
   differences are {1..n};
3. every `FAIL`/`NONE` stream line is resolved by a valid fallback labelling of the same graph6 string;
4. exactly one `CYCLE` line, and it is C_n;
5. the graphs are pairwise non-isomorphic. The invariant is complete: a unicyclic graph is determined by the cyclic
   sequence of rooted trees hanging from its cycle, up to rotation and reflection; the checker encodes each rooted
   tree exactly by AHU codes (a global table, no hashing) and takes the lexicographic minimum over the dihedral group;
6. the number of lines equals U(n), the number of connected unicyclic graphs (OEIS A001429), which the checker
   computes as Σ_{k≥3} Z(D_k)[r(x)], the dihedral cycle index evaluated at the rooted-tree series r(x) (A000081,
   computed by the standard recurrence). Its output 1, 2, 5, 13, 33, 89, 240, 657, 1806, 5026, 13999, 39260, 110381,
   311465, 880840, 2497405, 7093751, 20187313 (n = 3..20) matches A001429;
7. each chunk's stream hashes to the SHA-256 in its JSON.

5 and 6 together show that every isomorphism class is present, without trusting geng.

**Fault injection** (n = 10 stream, each mutation re-hashed so that only the targeted test can catch it): a
corrupted label, a duplicated graph, a deleted graph, an unresolved `FAIL` line: all rejected; the unmodified stream
passes. Malformed graph6 and non-unicyclic inputs raise and are recorded as errors.

## Results (`EXP-004/checker_results.jsonl`)

| n | unicyclic graphs U(n) | non-cycle graphs | labelled by DFS | labelled by CP-SAT | NONE | DFS CPU s | checker |
|---|---|---|---|---|---|---|---|
| 3–13 | 1 … 13,999 | 0 … 13,998 | all | 0 | 0 | ≤ 2.4 | PASS |
| 14 | 39,260 | 39,259 | 39,258 | 1 | 0 | 13 | PASS |
| 15 | 110,381 | 110,380 | 110,372 | 8 | 0 | 64 | PASS |
| 16 | 311,465 | 311,464 | 311,376 | 88 | 0 | 376 | PASS |
| 17 | 880,840 | 880,839 | 880,036 | 803 | 0 | 1,979 | PASS |
| 18 | 2,497,405 | 2,497,404 | 2,488,628 | 8,776 | 0 | 10,648 | PASS |

**Result (computer-assisted, CERTIFIED):** every connected unicyclic graph with at most 18 vertices, other than a
cycle, is graceful. With Rosa's theorem on cycles, Truszczyński's conjecture holds for all unicyclic graphs with
n ≤ 18.

## Prior art and novelty

* Gallian, Dynamic Survey DS6, 28th ed. (2025), §2.2 reports the conjecture as open and gives no computational bound.
* Web searches on 2026-09-27 ("Truszczyński conjecture graceful unicyclic computer verification", variants) found only
  structural results (classes of graceful unicyclic graphs; embeddings of forests into graceful unicyclic graphs), no
  exhaustive verification. OEIS has no "graceful unicyclic" sequence.
* The 2020 survey "A survey and a new class of graceful unicyclic graphs" (AKCE, doi:10.1080/09728600.2020.1832853)
  returned HTTP 403 and is **UNVERIFIED** on this point.
* **Correction (2026-09-27, merge run).** A prior exhaustive bound exists. Doma, *Unicyclic graceful graphs*, M.S.
  thesis, McMaster 1991, showed that every unicyclic graph with ≤ 9 edges, except C5, C6 and C9, is graceful. Source:
  Arumugam–Bagga, J. Indones. Math. Soc. Special Ed. (2011) 1–9, §3, read from the PDF. Nagoji Rao (arXiv:2006.03801)
  reports order 8 and order 9 with a 5-cycle. Our result extends n ≤ 9 to n ≤ 18.
* Novelty class: **B/C** — extension of a known computational bound (9 → 18) for a known open conjecture, if the unverified survey and
  a MathSciNet/zbMATH search confirm none exists. Not a proof of the conjecture.

## Caveats

* The number of graphs the capped DFS gives up on grows by about 9× per order (1, 8, 88, 803). CP-SAT labelled every
  one quickly, so this reflects the cap, not hardness.
* The earlier run in the lost container reported 790 fallbacks at n = 17; this run has 803 with the same cap. The
  counts depend on the run's chunking (the DFS seed is per chunk), so they are not comparable; only the checker verdict
  matters.

## n = 18 (2026-09-27 merge run)

* **Command:** `src/regenerate_exp004.sh /tmp/uni 16 4`, then `run_unicyclic.py /tmp/uni/runs 18:32 --jobs 4`.
* **Environment:** fresh container, 4 cores, nauty 2.8.8+ds-5, gcc 13.3.0, OR-Tools 9.15.
* **Regeneration first.** The labeler2 binary is byte-identical to the earlier one (SHA-256 `5739c6b7…eabc5`). All
  17/17 chunks for n ≤ 16 reproduce their committed SHA-256, and the checker passes for n = 3..16.
* **n = 18 search.** 32 chunks, 2,497,404 non-cycle graphs. The capped DFS gave up on 8,776 of them, and CP-SAT
  labelled all 8,776 (none `NONE`, none `unknown`). DFS time was 10,648 CPU-s; wall time was about 55 min.
* **Committed data.** Chunk JSONs, with stream SHA-256, are in `EXP-004/chunks/uni_n18_*`. Fallback labelings are in
  `EXP-004/fallback/uni_n18_*`. The streams (tens of MB) are regenerable and not committed.
* **Python checker** (`unicyclic_checker.py`): PASS, with 2,497,405 lines = U(18).
* **Cross-check with the Rust checker.** The Rust checker `shared/verification/unicyclic_checker` (PR #11; no code
  shared with the Python checker) was also run on these same streams and fallbacks. It passes, with 2,497,405 distinct
  graphs = U(18); 2,488,628 labelings verified directly and 8,776 resolved by fallback. The report is
  `EXP-004/rust_cross_check/n18_exp004_streams.json`.
* **Independence at n = 18.** Two sessions ran the search independently, with different chunking: EXP-004 (here) and
  EXP-005. Each run's output passes the Rust checker, and EXP-004's also passes the Python checker. Both runs use the
  same generator (nauty-geng); the checkers do not trust it.
