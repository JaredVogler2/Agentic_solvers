# unicyclic_checker

An **independent** certificate checker for Truszczyński's conjecture:

> every connected unicyclic graph is graceful, except the cycles C_n with n ≡ 1, 2 (mod 4).

It was written only from the mathematical definitions below. The search code that produces the certificates (`labeler.c`, `run_unicyclic.py`, `cpsat_graceful.py`) and the existing `tree_label_checker` were **not read**. The crate has no dependencies. It uses only `std`, and `.zst` input is read by spawning `zstd -dc`.

## Build and test (single core)

```bash
cd shared/verification/unicyclic_checker
cargo build --release -j1          # -> target/release/unicyclic_checker
cargo test  --release -j1          # 9 unit tests (about 2 s)
tests/run_tests.sh                 # full validation (n = 3..10 positive; about 45 s)
NMAX=12 tests/run_tests.sh         # larger positive range
```

`tests/run_tests.sh` needs `python3`, `zstd`, `nauty-geng` and `nauty-showg`. It writes its data to a temporary directory; set `WORK=` to choose another one. It exits 0 only if every check passes.

## CLI

```
unicyclic_checker --n N [--streams a.zst,b.zst,...]... [--streams-from LISTFILE]
                        [--fallbacks a.fallback,...]... [--fallbacks-from LISTFILE]
                        [--report out.json] [--max-examples K]
```

* `--streams` and `--fallbacks` take comma-separated lists and may be repeated. `--*-from` reads one path per line; blank lines and lines starting with `#` are ignored.
* Paths ending in `.zst` are decompressed with `zstd -dc`. A non-zero zstd exit status, such as a truncated file, is an `io_error`. Other paths are read as plain text. `-` means stdin, which is also the default when no `--streams` is given.
* The JSON report goes to stdout, or to `--report` (then a one-line verdict goes to stderr).
* Exit code: **0 = PASS**, **1 = FAIL**, **2 = usage error**. N must be between 3 and 64 (the canonical key is a u128).

Helper subcommands:

| command | purpose |
|---|---|
| `unicyclic_checker count [--n N \| --from A --to B]` | print U(n) as computed by the checker |
| `unicyclic_checker cycle-label --n N` | print and verify the checker's own graceful labeling of C_n (n ≡ 0,3 mod 4) |
| `unicyclic_checker check-labelings FILE` | print 1 or 0 for each `<g6> TAB <labels>` line (cross-checks the graceful predicate) |
| `unicyclic_checker dump-edges FILE` | print the decoded edge list of each graph6 line (cross-checks the parser against `nauty-showg`) |

Example:

```bash
B=target/release/unicyclic_checker
$B --n 17 --streams "$(ls /path/n17_*.zst | paste -sd,)" \
          --fallbacks "$(ls /path/n17*.fallback | paste -sd,)" --report n17.json
```

### Input formats

Stream lines, one graph per line:

* `<graph6> TAB <f(0)> ... <f(n-1)>`: a labeling in graph6 vertex order
* `CYCLE TAB <graph6>`: the search skipped a cycle graph
* `FAIL TAB <graph6>` or `NONE TAB <graph6>`: the search gave up, or claimed there is no labeling

Fallback lines:

* `<graph6> TAB <labels>`
* `NONE TAB <graph6>` or `UNKNOWN TAB <graph6>`: unresolved. These are counted but never resolve anything.

Empty lines are ignored and counted in `blank_lines_ignored`. `UNKNOWN` inside a stream is a `parse_error`. Graph6 decoding is strict. It rejects bytes outside 63..126, a wrong length and non-zero padding bits.

## Acceptance criteria (verdict PASS if and only if the error list is empty)

| | check | error category |
|---|---|---|
| a | every graph6 parses, has exactly n vertices and n edges, and is connected (so it is unicyclic; simple by construction) | `parse_error`, `wrong_vertex_count`, `wrong_edge_count`, `disconnected` |
| b | every labeled stream line is graceful by the literal definition: exactly n labels, all in {0..m}, pairwise distinct, and the multiset of the m edge differences equals {1..m} | `invalid_labeling` |
| c | every `CYCLE` line is really C_n (2-regular and connected). For n ≡ 0,3 (mod 4) the checker builds its own labeling of the given graph along its cycle order and verifies it. For n ≡ 1,2 (mod 4), C_n is reported as the excluded exception (`cycle_status`, `excluded_exception: true`). | `cycle_line_not_cycle`, `cycle_construction_failed` |
| d | every `FAIL` or `NONE` line is resolved by a fallback line for the **same graph** (equal canonical form, so the graph6 strings may differ) whose labeling verifies. The one exception is C_n itself, which is handled as in (c). Every labeled fallback line must verify. A bad fallback is always an error, even when it is not needed. | `unresolved_fail_none`, `fallback_invalid_labeling`, `fallback_parse_error` |
| e | the graphs are pairwise non-isomorphic (exact canonical form, see below). Duplicates include isomorphic copies with a different graph6 string. | `duplicate_graph` |
| f | the number of distinct graphs equals U(n), computed by the checker itself, and C_n is present | `count_mismatch`, `cycle_missing` |
| – | the files are readable and zstd succeeds | `io_error` |

Together, (a), (e) and (f) show that the stream covers every unlabeled connected unicyclic graph on n vertices exactly once. With (b), (c) and (d), each of them other than an excluded C_n has a verified graceful labeling. A PASS report states this in `"statement"`.

Informational fields (never errors): `orphan_fallback_graphs` counts fallback graphs with a verified labeling that no FAIL or NONE line needed, and `fallback_unresolved_entries` counts NONE and UNKNOWN lines in fallback files.

### Canonical form (criterion e)

Leaves are peeled off repeatedly. The remaining core must be a single cycle, 2-regular and connected, and it is walked in cyclic order. For each cycle vertex, the checker computes the AHU code of the rooted tree hanging from it: `( sorted child codes )`, written as bits. The key is the lexicographically smallest concatenation over all c rotations and both reflections of the cycle, packed into a u128. The concatenation always has exactly 2n symbols.

This is **lossless**. The concatenation of balanced-parenthesis words decodes uniquely back to the cyclic sequence of rooted trees (`decode_key`, which the tests check). The set it is minimised over is an isomorphism invariant. So equal keys means isomorphic graphs, and different keys means non-isomorphic ones. No hashing is used for identity: the `HashSet` is keyed on the full 2n-bit key.

### Counting U(n) (criterion f)

* r(k), the number of rooted trees (A000081): r(1) = 1, r(k+1) = (1/k) Σ_{j=1..k} (Σ_{d\|j} d·r(d)) · r(k−j+1).
* R(x) = Σ r(k) x^k. For each cycle length c = 3..n, take the coefficient of x^n in Z(D_c) with x_d ↦ R(x^d):
  Z(D_c) = (1/2c) Σ_{d\|c} φ(d) x_d^{c/d} + ½ x_1 x_2^{(c−1)/2} (c odd), or + ¼ (x_1² x_2^{(c−2)/2} + x_2^{c/2}) (c even).
  The code computes 4c·Z in exact u128 arithmetic with overflow checks and asserts that the division by 4c is exact.
* U(n) is the sum over c.

## IMPORTANT: two values in the reference list were wrong

The task statement gave U(18) = 2500645 and U(19) = 7123683. **Both are wrong.** The correct values are:

| n | checker (Burnside) | `nauty-geng -u -c n n:n` |
|---|---|---|
| 18 | 2497405 | 2497405 (20.8 s) |
| 19 | 7093751 | 7093751 (76.8 s) |

The same values appear in OEIS A001429 (…, 880840, 2497405, 7093751, 20187313, 57537552, …). The unit test uses the corrected list for n = 3..22. Values 3..17 match the task statement. Any other pipeline that hard-codes the old numbers will report false count mismatches, or accept an incomplete set, for n = 18 and 19.

## Validation performed

The results below are from `NMAX=12 tests/run_tests.sh`, plus the scale runs listed.

**Unit tests** (`cargo test --release -j1`, 9 tests, all pass):

* **rooted_trees_match_oeis:** r(0..11) matches A000081.
* **unicyclic_counts_match_oeis:** U(3..22) matches A001429, corrected as above.
* **unicyclic_counts_large_n_no_overflow:** U(20..40) computes with no u128 overflow.
* **graph6_roundtrip:** encoding and decoding work, including the n ≥ 63 header and rejection of bad length or padding.
* **cycle_construction_graceful:** the checker's C_n construction is verified graceful for every n ≡ 0,3 (mod 4) with 3 ≤ n ≤ 2000. The construction interleaves 0,1,2,… with n,n−1,… and skips the low value ⌊(n+1)/4⌋.
* **cycle_exceptions_brute_force:** C_5, C_6 and C_9 have no graceful labeling (exhaustive search).
* **graceful_check_rejects:** the gracefulness check rejects wrong labelings.
* **canon_exhaustive_small_n:**
  * For n = 3..6, **all** labeled connected unicyclic graphs were enumerated (every n-edge subset). The AHU key partition is *identical* to the partition by brute-force canonical adjacency matrices (minimum over all n! permutations). It never merges non-isomorphic graphs and never splits an isomorphism class.
  * For n = 3..7 the number of classes equals U(n).
  * Every key decodes and re-encodes to itself.
* **canon_invariant_under_relabeling:** for n = 3..40, 20 random unicyclic graphs each keep the same key under a random vertex permutation and a graph6 round trip.

**Script checks** (`tests/run_tests.sh`):

* **Counts against nauty:** U(n) from Burnside matches `nauty-geng -u` for n = 3..16. It also matches for 17, 18 and 19, run separately. For n = 3..6 it also matches a Python brute-force count (all edge sets, canonical form by permutations).
* **graph6 decoder:** the decoding of all 657 unicyclic graphs on 10 vertices is identical to `nauty-showg -e`.
* **Graceful predicate:** Rust and Python agree on **every** injective map V→{0..n} for every unicyclic graph, n = 3..7 (1,331,968 labelings at n=7), plus malformed labelings.
* **Positive runs, n = 3..12:**
  * Certificates come from `py/reference.py gen-certs`. Every graph from geng gets a random vertex relabeling, and its labeling is found by an independent Python backtracking search. About 20% of graphs are routed through `NONE` or `FAIL`, with the fallback given for a *different* isomorphic relabeling, so resolution must go through canonical forms. C_n is given as a `CYCLE` line. The streams are split into 3 zstd chunks, and the fallback includes an `UNKNOWN` line.
  * Every n passes with distinct = U(n). C_n is `constructed_graceful` for n ≡ 0,3 and `excluded_exception` for n ≡ 1,2.
  * For n ≤ 8 the Python reference checker, which uses a brute-force canonical form, geng counts and a search-based C_n labeling, also gives PASS.
  * Plain text on stdin works.
* **Fault injection:** 25 cases each for n = 6, 7, 8. Every FAIL case is rejected with the named error category, and every PASS case passes. The cases are:
  * corrupted label (a repeated value, a random non-graceful permutation, a value > m, too few labels, a non-numeric label)
  * duplicate graph (an isomorphic relabeled copy with a valid labeling, and an exact duplicate line)
  * missing graph
  * missing C_n
  * wrong n (on the CLI, and a line with an (n+1)-vertex graph)
  * a disconnected graph with n edges (C_3 + C_{n−3})
  * a tree (P_n with a graceful labeling)
  * garbage graph6
  * a line with no TAB
  * a CYCLE line on a non-cycle
  * NONE, and also FAIL, with no fallback
  * the fallback removed
  * a fallback for a different graph
  * an invalid fallback labeling
  * a fallback that only says NONE
  * a labeled C_6, n ≡ 2 (must be rejected)
  * positive cases: NONE on C_n, which is accepted (exception, or constructed by the checker), and a correctly labeled C_n inside the stream
  * separately: a truncated `.zst` file and a missing file (`io_error`)
* **Canonical form at scale:** all 311,465 unicyclic graphs from geng at n=16 get pairwise distinct keys. Each of their `nauty-ranlabg` random relabelings is detected as a duplicate, all 311,465 of them. This check is in the script.

## Scale runs (manual, 1 core)

* `nauty-geng -q -c 18 18:18 | awk '{print "NONE\t"$0}' | unicyclic_checker --n 18`: distinct_graphs = 2,497,405 = U(18) and no duplicates. The run takes 36 s, including geng. It reports unresolved NONE for every graph except C_18, as expected, because this stream has no labelings. Throughput is roughly 100k lines/s. The memory needed is one u128 per graph plus hash-set overhead, a few hundred MB at n=19.

## Files

* `src/lib.rs`: graph6, gracefulness, cycle construction, canonical form, counting, and the unit tests
* `src/main.rs`: CLI and JSON report
* `py/reference.py`: Python reference, used to generate certificates, brute-force counts, the predicate cross-check and a reference checker (n ≤ 8)
* `py/faults.py`: builds the fault-injection cases
* `tests/run_tests.sh`: the validation script
