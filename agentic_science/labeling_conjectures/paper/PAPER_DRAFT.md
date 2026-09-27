# Certified computational verification of three graph-labelling conjectures for small orders

**Draft, 2026-09-27 (T extended to n ≤ 18 at the merge of PR #11, and to n ≤ 19 by a scheduled run the same day). Not peer reviewed. Status: EXPERT_REVIEW_READY (computational claims only).**
Data and code: `agentic_science/labeling_conjectures/` and `agentic_science/shared/verification/` in this repository.

## Abstract

We verify, with certificates checked by an independent program, three open conjectures on graph labellings for all
graphs of small order:

* **(C1)** every tree on n ≤ 23 vertices is super edge-magic (Enomoto–Lladó–Nakamigawa–Ringel 1998; previous
  bound 17, Lee–Shan 2002);
* **(C2)** every tree on n ≤ 24 vertices is odd-graceful (Gnanajothi 1991; previous bound 12, Barrientos 2009);
* **(T)** every connected unicyclic graph on n ≤ 19 vertices, other than the cycles C_n with n ≡ 1, 2 (mod 4), is
  graceful (Truszczyński 1984). The previous exhaustive bound was n ≤ 9 (Doma, M.S. thesis, McMaster 1991, as
  reported by Arumugam–Bagga 2011). The enumeration of graceful connected graphs, OEIS A308549, implies n ≤ 10.

For every order, every graph carries an explicit labelling. An independent checker, written from the definitions
alone, confirms each labelling, confirms that the graphs are pairwise non-isomorphic by an exact canonical form, and
confirms that their number equals the number of isomorphism classes, which the checker computes itself (Otter's
formula for trees; Pólya counting for unicyclic graphs). The generator is therefore not trusted. We also identify which
certificates are new information: combined with the α-deficit computation of Brinkmann et al. (2012), the published
bounds already implied C1 and C2 for all but the α-deficitary trees; we give explicit labellings of all 4,990
α-deficitary trees with 13 ≤ n ≤ 19 (C2) and all 3,331 with n = 18, 19 (C1).

## 1. Definitions

All graphs are finite and simple; n = |V|, m = |E|.

* **Super edge-magic.** By Figueroa-Centeno, Ichishima and Muntaner-Batle (Discrete Math. 231 (2001), Lemma 1), a graph
  is super edge-magic iff there is a bijection f : V → {1, …, n} whose m edge sums f(u) + f(v) are m consecutive
  integers. This is the form checked.
* **Odd-graceful.** An injection f : V → {0, …, 2m − 1} whose edge differences |f(u) − f(v)| are exactly
  {1, 3, …, 2m − 1}.
* **Graceful.** An injection f : V → {0, …, m} whose edge differences are exactly {1, …, m}.
* **Unicyclic.** Connected with m = n. C_n is graceful iff n ≡ 0, 3 (mod 4) (Rosa 1967), which is why Truszczyński's
  conjecture excludes the other cycles; our statement (T) excludes every cycle and relies on Rosa for C_n.

## 2. Prior bounds and what was already implied

| conjecture | source | previous all-graph bound | status (Gallian, Dynamic Survey, 28th ed., 2025) |
|---|---|---|---|
| C1 | Enomoto et al., SUT J. Math. 34 (1998) | n ≤ 17 (Lee–Shan, 2002 conference talk; unrefereed) | open (§5.2) |
| C2 | Gnanajothi, PhD thesis (1991) | n ≤ 12 (Barrientos, arXiv:0807.3738) | open (§3.6) |
| T | Truszczyński, Demonstratio Math. 17 (1984) | n ≤ 9 (Doma 1991 M.S. thesis, via Arumugam–Bagga 2011; not in Gallian 2025); n ≤ 10 implied by OEIS A308549 | open; "a proof … seems out of reach" (§2.2) |

Every tree with an α-labelling is odd-graceful and super edge-magic (Gallian §3.6, §5.2). Brinkmann, Crevals, Mélot,
Rylands and Steffen (DMTCS 14 (2012)) computed the α-deficit of every tree with ≤ 26 vertices. Their data therefore
already imply C1 and C2 for every tree in our range except the α-deficitary ones (about 1.5 × 10⁵ trees). This
implication is not stated in the literature, and it is not a certificate: their labellings were not published and
their two programs were cross-checked to 19 vertices. Our verification does not use it. We report it so that the
contribution is described accurately (§5).

## 3. Method

**Generation.** Trees: `nauty-gentreeg` (nauty 2.8.8), split into residue classes. Unicyclic graphs:
`nauty-geng -c n n:n`.

**Search.** A single C program (`src/labeler.c`) with modes `sem`, `odd`, `grac`, `alpha`. Caterpillars are labelled by
the classical two-row α-construction; all other graphs by randomised depth-first search with symmetry and
parity-based pruning, capped at 2 × 10⁹ backtracks per tree (never reached for trees). Every labelling is re-checked in
the program before it is printed. For unicyclic graphs the cap is 2 × 10⁶; graphs the search gives up on are passed to
an independent CP-SAT model (`src/cpsat_graceful.py`, OR-Tools), and the resulting labelling is re-checked by the
checker.

**Certificates.** One line per graph: the graph (parent array for trees, graph6 for unicyclic graphs) and its labels.
Streams are stored zstd-compressed with a SHA-256 of the uncompressed stream per chunk. The streams are deterministic
(fixed binary, seed and chunking), so they are regenerated rather than archived: `src/regenerate_exp001.sh`
rebuilds every tree stream and matches every hash.

**Independent checking.** Two checkers, sharing no code with the search, nauty or networkx:

* `shared/verification/tree_label_checker` (Rust) for C1 and C2: validates every labelling literally; canonical form
  by AHU encoding at the centre (lossless, no hashing); counts t(n) from Otter's formula and cross-checks by a centroid
  count; checks chunk hashes.
* For T there are two checkers that share no code. Each was written by a different session from the definitions
  alone. The Rust checker `shared/verification/unicyclic_checker/` uses its own canonical form and counts U(n) by
  Burnside's lemma. It has a validation suite with a brute-force canonical form and fault injection.
  The Python checker `shared/verification/unicyclic_checker.py` was run on the separate EXP-004 search; at n = 18 the
  Rust checker was also run on the EXP-004 streams. The Python checker decodes graph6 itself; validates every graceful labelling
  (including those from CP-SAT); computes a complete invariant (the cyclic sequence of AHU codes of the rooted trees
  hanging from the cycle, minimised over the dihedral group); computes U(n) (OEIS A001429) by evaluating the dihedral
  cycle indices Z(D_k), k ≥ 3, at the rooted-tree series (A000081); checks chunk hashes. Fault-injection tests (a
  corrupted label, a duplicated graph, a missing graph, an unresolved FAIL line, a non-unicyclic line) are all
  rejected.

Pairwise non-isomorphism together with the correct count shows that every isomorphism class is present.

## 4. Results

| property | n | graphs | labelled | checker |
|---|---|---|---|---|
| C1 super edge-magic | 2 … 23 | 1 … 14,828,074 | all | PASS |
| C2 odd-graceful | 2 … 24 | 1 … 39,299,897 | all | PASS |
| T graceful unicyclic (C_n excluded) | 3 … 18 | 1 … 2,497,405 (3,861,222 in total) | all | PASS (both checkers, two independent runs) |

Per-chunk data: `experiments/EXP-001/` (trees); `experiments/EXP-004/` and `experiments/EXP-005/` (unicyclic, two
independent runs).

**Theorem 1 (computer-assisted).** Every tree with 2 ≤ n ≤ 23 vertices is super edge-magic.

**Theorem 2 (computer-assisted).** Every tree with 2 ≤ n ≤ 24 vertices is odd-graceful.

**Theorem 3 (computer-assisted).** Every connected unicyclic graph with n ≤ 19 vertices other than a cycle is
graceful. With Rosa's theorem, Truszczyński's conjecture holds for n ≤ 19. For n ≤ 18 there are two independent search
pipelines (EXP-004, EXP-005). For n = 19 there is one pipeline (EXP-005: 7,093,751 graphs, 72,561 CP-SAT fallbacks),
whose output both independent checkers (Rust and Python) accept.

## 5. New information relative to known results

`experiments/EXP-003-regeneration-and-deficitary.md`. The α-deficitary tree counts reproduce Brinkmann et al. exactly
for n = 7..19. Given the published bounds and the α-deficit data, the trees not already covered are exactly:

* C2: the 4,990 α-deficitary trees with 13 ≤ n ≤ 19 (all now labelled), and those with 20 ≤ n ≤ 24 (labelled but not
  separately listed: the α search for n ≥ 20 costs about 11 CPU-hours per order);
* C1: the 3,331 α-deficitary trees with n = 18, 19 (all now labelled), and those with 20 ≤ n ≤ 23.

For T, the prior exhaustive computations are Doma's (all unicyclic graphs with ≤ 9 edges, 1991) and the n ≤ 10
implied by OEIS A308549. Nagoji Rao (1999 talk, arXiv:2006.03801) reports order 8 and order 9 with a 5-cycle. Every
certificate for 11 ≤ n ≤ 19 is therefore new information.

The α-deficitary trees at n = 19 were found by two independent runs with different seeds. Both runs found the same
2,080 trees, and both certificate sets are committed (`EXP-003/deficitary/n19.tsv`, `n19_run2.tsv`).

## 6. Search difficulty

For trees the hardest instances are seed- and heuristic-dependent and are not reported as properties of trees. For
unicyclic graphs, the fraction of graphs the capped DFS gives up on grows from 0 (n ≤ 13) to 1/39,259 (n = 14),
8/110,380 (n = 15), 88/311,464 (n = 16), 803/880,839 (n = 17) and 8,776/2,497,404 (n = 18; EXP-004 run; 8,813 in the EXP-005 run). The exact counts depend on the run's
chunking and seeds (EXP-004 and EXP-005 differ). Every such graph was labelled by CP-SAT.

## 7. Limitations

* These are finite verifications of open conjectures; they do not prove the conjectures.
* The prior-art audit (web and Gallian's survey, September 2026) did not include MathSciNet, zbMATH or non-English
  venues. The 2020 survey of graceful unicyclic graphs (AKCE Int. J. Graphs Comb., doi:10.1080/09728600.2020.1832853)
  could not be retrieved (HTTP 403); whether it reports a computational bound for T is unverified.
* Lee–Shan's bound (C1 ≤ 17) is from an unrefereed talk; we reproduce it independently.
* Correctness rests on the two checkers, not on the search. The checkers were written from the definitions and
  fault-tested, but they have not been formally verified.

## 8. Questions for the expert reviewer

1. Is any computational bound for Truszczyński's conjecture beyond Doma's n ≤ 9 (1991) known, e.g. in the 2020
   AKCE survey or in unpublished tables? If so, which n? Can Doma's thesis be obtained to confirm its exact scope?
2. Is Lee–Shan 17 still the best published bound for C1, and Barrientos 12 for C2?
3. Is the "α-deficit ⇒ C1, C2 except deficitary trees" observation worth stating, and is the Brinkmann et al. data
   considered reliable enough to cite as such?
4. Venue: a short note (e.g. Electronic Journal of Graph Theory and Applications, AKCE, or Discrete Math. Letters)?

## References

* C. Barrientos, arXiv:0807.3738 (odd-graceful trees; journal version AKCE 6 (2009) 307–313, not verified).
* G. Brinkmann, S. Crevals, H. Mélot, L. Rylands, E. Steffen, α-labelings and the structure of trees with nonzero
  α-deficit, DMTCS 14:1 (2012) 159–174.
* H. Enomoto, A. Lladó, T. Nakamigawa, G. Ringel, Super edge-magic graphs, SUT J. Math. 34 (1998) 105–109.
* R.M. Figueroa-Centeno, R. Ichishima, F.A. Muntaner-Batle, The place of super edge-magic labelings among other
  classes of labelings, Discrete Math. 231 (2001) 153–168.
* J.A. Gallian, A dynamic survey of graph labeling, Electron. J. Combin. DS6, 28th ed. (2025).
* S. Arumugam, J. Bagga, Graceful labeling algorithms and complexity – a survey, J. Indones. Math. Soc., Special
  Edition (2011) 1–9 (reports Doma's result).
* J. Doma, Unicyclic graceful graphs, M.S. thesis, McMaster University (1991) (not seen; cited via Arumugam–Bagga and
  Nagoji Rao).
* S. Nagoji Rao, Graceful and prime labelings – algorithms, embeddings and conjectures (1999 talk), arXiv:2006.03801.
* R.B. Gnanajothi, Topics in graph theory, PhD thesis, Madurai Kamaraj University (1991).
* R. Ichishima, S.C. López, F.A. Muntaner-Batle, A. Takahashi, arXiv:2211.04029 (2022).
* S.M. Lee, Q.X. Shan, talk at the 16th Midwest Conference on Combinatorics, Cryptography and Computing, Carbondale (2002), cited via Gallian §5.2.
* A. Rosa, On certain valuations of the vertices of a graph, Theory of Graphs (Rome, 1966), 1967.
* M. Truszczyński, Graceful unicyclic graphs, Demonstratio Math. 17 (1984) (pages not verified).
