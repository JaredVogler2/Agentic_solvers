# Certified verification of two tree-labeling conjectures: every tree with at most 22 vertices is super edge-magic and every tree with at most 24 vertices is odd-graceful

*Draft, 2026-09-27. Not peer reviewed. Status: `EXPERT_REVIEW_READY` for the computational claims (see
`../PUBLICATION_GATE_2026-09-26.md`). Novelty class C: a stronger verification of known open conjectures.*

## Abstract

Enomoto, Lladó, Nakamigawa and Ringel (1998) conjectured that every nontrivial tree is super edge-magic; the
published computer verification reaches 17 vertices (Lee and Shan, 2002). Gnanajothi (1991) conjectured that every
tree is odd-graceful; the published verification reaches 12 vertices (Barrientos). We verify the first conjecture for
every tree with at most 22 vertices (9,114,284 trees) and the second for every tree with at most 24 vertices
(63,242,255 trees). Every claim is backed by an explicit labeling of every tree. An independent checker, written from
the definitions alone, confirms each labeling, that the trees are pairwise non-isomorphic, and that their number equals
Otter's count t(n), so the result does not depend on the tree generator or the search program. We also observe that
the α-deficit computation of Brinkmann et al. (2012), combined with two classical implications, already covers all but
the *α-deficitary* trees; we identify these trees exactly for n ≤ 19 and publish explicit, re-checked labelings for
them. The certificate streams are regenerated deterministically from committed code by one command.

## 1. Introduction

A tree T has n vertices and m = n − 1 edges.

* **Super edge-magic.** By Figueroa-Centeno, Ichishima and Muntaner-Batle [FIM01, Lemma 1], T is super edge-magic iff
  there is a bijection f : V → {1, …, n} whose m edge sums f(u) + f(v) are m consecutive integers.
* **Odd-graceful.** An injection f : V → {0, 1, …, 2m − 1} whose m edge differences |f(u) − f(v)| are exactly
  {1, 3, …, 2m − 1}.

**Conjecture C1** [ELNR98]. Every tree with n ≥ 2 is super edge-magic.
**Conjecture C2** [Gna91]. Every tree is odd-graceful.

Both are listed as open in Gallian's *Dynamic Survey of Graph Labeling*, 28th ed. (2025), §5.2 and §3.6, and C1 in
[ILMT22]. The standing computational bounds are 17 vertices for C1 (Lee and Shan, a 2002 conference talk; no refereed
version found) and 12 vertices for C2 (Barrientos [Bar09], one sentence; the labelings were posted on a website).
These bounds are far below what is reachable for the graceful tree conjecture itself (35 vertices, Fang [Fan10]),
because gracefulness implies neither property.

**Main result.**

> **Theorem 1.** Every tree with 2 ≤ n ≤ 22 vertices is super edge-magic. Every tree with n ≤ 24 vertices is
> odd-graceful.

The proof is a finite computation whose output is a list of certificates (one labeling per tree) that anyone can
check. No counterexample exists in this range.

## 2. Relation to the α-deficit computation

A tree with an α-labeling is odd-graceful [Gna91; Bar09, Thm 1] and super edge-magic [Gallian §5.2; ILMT22, Thm 3.3].
Brinkmann, Crevals, Mélot, Rylands and Steffen [BCMRS12] computed the α-deficit of every tree with at most 26
vertices. Combined with the two implications, their data already imply both conjectures for every tree with at most 26
vertices **except the α-deficitary trees** (the trees with no α-labeling): about 1.5 × 10⁵ trees for each conjecture.
We found no source that states this consequence. It is not a certificate: [BCMRS12] published no labelings, and their
two programs were cross-checked only to 19 vertices.

Our Theorem 1 does not use [BCMRS12]. But to state precisely what is *new information* beyond the known bounds plus
[BCMRS12], we recomputed the α-deficitary trees independently (exhaustive α search; every non-deficitary tree gets an
α-labeling, every deficitary tree an exhausted search):

| n | trees t(n) | α-deficitary (ours) | [BCMRS12] |
|---|---|---|---|
| 7–12 | 11 … 551 | 1, 2, 5, 11, 22, 44 | same |
| 13 | 1,301 | 82 | 82 |
| 14 | 3,159 | 147 | 147 |
| 15 | 7,741 | 254 | 254 |
| 16 | 19,320 | 432 | 432 |
| 17 | 48,629 | 744 | 744 |
| 18 | 123,867 | 1,251 | 1,251 |
| 19 | 317,955 | 2,080 | 2,080 |

(n = 19: `../experiments/EXP-004-deficitary-n19.md`.)

So, taking the published bounds and [BCMRS12] as given, the trees for which our certificates are new information are:
* **C2:** the α-deficitary trees with 13 ≤ n ≤ 24 (explicitly listed with re-checked odd-graceful labelings for
  n ≤ 19);
* **C1:** the α-deficitary trees with 18 ≤ n ≤ 22 (explicitly listed with re-checked super edge-magic labelings for
  n ≤ 19).

For n ≥ 20 the deficitary trees are covered by our full certificate lists but are not yet individually identified;
the exhaustive α search costs about 5.7× more per vertex.

## 3. Method

### 3.1 Generation
`nauty-gentreeg` (nauty 2.8.8) lists each unlabeled tree on n vertices once and splits the list into residue classes
`res/mod`. Each tree is written as a parent array. Nothing downstream trusts the generator (§3.4).

### 3.2 Search (`src/labeler.c`)
A depth-first labeler with candidate masks, root and sibling symmetry restrictions and a per-tree backtrack cap of
2 × 10⁹ (never reached). Caterpillars, which are labeled by the classical two-row α construction, are built directly and
then checked. Every labeling is re-checked against the definition before it is printed. Seeds are deterministic
(`n·100003 + 7·res + mod`).

The search's restrictions are only used to *find* labelings; they matter for soundness only when the search answers
"no labeling". A red-team review (`../validation/redteam/`, `../REPRODUCTION.md` R5) compared, tree by tree, the number
of labelings the restricted search can reach with a brute-force count for n ≤ 10–12 in every mode, and compared its
"no labeling" answers with brute force on all connected graphs with n ≤ 8. All agreed.

### 3.3 Certificates
One line per tree: `parent array TAB labels`. Streams are zstd-compressed per `(property, n, chunk)`, with a JSON
summary holding the SHA-256 of the uncompressed stream (`../experiments/EXP-001/chunks/`).

### 3.4 Independent checker
`../../shared/verification/tree_label_checker` (Rust) was written from the definitions in `../PROBLEM.md` alone,
sharing no code with the search. For each (property, n), reading all chunks together, it confirms:
1. every line is a tree on exactly n vertices whose labeling satisfies the literal definition;
2. the trees are pairwise non-isomorphic, via an exact canonical form (AHU code at the centre, no hashing);
3. their number equals t(n), computed by the checker from Otter's formula and cross-checked by a centroid count;
4. there are no FAIL/NONE lines, and each chunk's SHA-256 matches its JSON.

(2)+(3) show that every isomorphism class of trees on n vertices is present. The checker itself passes an exhaustive
self-test to n = 10 and 152/152 fault-injection tests.

### 3.5 Deficitary-tree certificates
`src/deficitary_certs.py` pairs each α-deficitary tree with its odd-graceful and super edge-magic certificates and
re-checks both in Python from the definitions (a third implementation). Output:
`../experiments/EXP-003/deficitary/n{7..18}.tsv` and `…/n19.tsv`.

## 4. Results

| property | n | trees | FAIL/NONE | checker |
|---|---|---|---|---|
| super edge-magic | 2–17 | 1 … 48,629 | 0 | PASS |
| super edge-magic | 18 | 123,867 | 0 | PASS |
| super edge-magic | 19 | 317,955 | 0 | PASS |
| super edge-magic | 20 | 823,065 | 0 | PASS |
| super edge-magic | 21 | 2,144,505 | 0 | PASS |
| super edge-magic | 22 | 5,623,756 | 0 | PASS |
| odd-graceful | 2–18 | 1 … 123,867 | 0 | PASS |
| odd-graceful | 19 | 317,955 | 0 | PASS |
| odd-graceful | 20 | 823,065 | 0 | PASS |
| odd-graceful | 21 | 2,144,505 | 0 | PASS |
| odd-graceful | 22 | 5,623,756 | 0 | PASS |
| odd-graceful | 23 | 14,828,074 | 0 | PASS |
| odd-graceful | 24 | 39,299,897 | 0 | PASS |

Source: `../experiments/EXP-001/summary.csv` and `../experiments/EXP-001/checker_reports/`. Search time for the
largest cases: 9,450 s (super edge-magic, n = 22) and 5,819 s (odd-graceful, n = 24) of labeler wall time on shared
cores. Backtrack counts depend on the seed and heuristic and are not properties of the trees; we do not report
"hardest trees".

## 5. Reproducibility and data availability

* `src/regenerate_exp001.sh WORKDIR` rebuilds the labeler from the committed source, regenerates every chunk, compares
  each SHA-256 with the committed chunk JSON, and runs the independent checker. On 2026-09-26 all 93 chunks for
  odd n ≤ 23 and super edge-magic n ≤ 22 reproduced byte for byte (`../experiments/EXP-003/regen_manifest.csv`). The
  odd n = 24 chunks were produced by the same binary and are regenerable with `src/run_verification.py … odd:24:32`.
* The compressed certificate streams (≈ 0.8 GB to n = 23, ≈ 1 GB more for n = 24) are not in git; they are
  deterministic outputs of committed code. For the published version they should be deposited (e.g. Zenodo), with
  the chunk hashes from this repository.
* Environment: `../../ENVIRONMENT.md`.

## 6. Limitations

* The result is a finite verification; it gives no structural insight toward either conjecture.
* The published bounds we extend (Lee–Shan 2002, Barrientos) are thinly documented; our prior-art audit (Gallian 2025,
  arXiv:2211.04029, targeted web searches on 2026-09-26 and 2026-09-27) found no later bound, but did not include
  MathSciNet or zbMATH. An expert or database check is required before publication.
* The only shared assumption between search and checker is the reading of the definitions; §1 states them exactly
  and cites the characterisation used for super edge-magic.

## 7. Possible extensions

* C1 to n = 23 (≈ 2.7× the n = 22 cost) and C2 to n = 25.
* Truszczyński's conjecture (every unicyclic graph except C_n, n ≡ 1, 2 mod 4, is graceful): no computational bound
  appears in Gallian 2025, and the complete enumeration of connected graceful graphs (OEIS A308549) implies it only for
  n ≤ 10. We have certified it for every unicyclic graph with at most 18 vertices (3,861,222 graphs; independent
  checker with its own canonical form and Burnside count of A001429): `../experiments/EXP-005-unicyclic.md`. This
  could be a third section of the paper.

## References

* [Bar09] C. Barrientos, Odd-graceful labelings of trees of diameter 5, *AKCE Int. J. Graphs Comb.* 6 (2009)
  307–313; arXiv:0807.3738.
* [BCMRS12] G. Brinkmann, S. Crevals, H. Mélot, L. Rylands, E. Steffen, α-labelings and the structure of trees with
  nonzero α-deficit, *DMTCS* 14:1 (2012) 159–174.
* [ELNR98] H. Enomoto, A. S. Lladó, T. Nakamigawa, G. Ringel, Super edge-magic graphs, *SUT J. Math.* 34 (1998)
  105–109.
* [Fan10] W. Fang, A computational approach to the graceful tree conjecture, arXiv:1003.3045.
* [FIM01] R. M. Figueroa-Centeno, R. Ichishima, F. A. Muntaner-Batle, The place of super edge-magic labelings among
  other classes of labelings, *Discrete Math.* 231 (2001) 153–168.
* [Gal25] J. A. Gallian, A dynamic survey of graph labeling, *Electron. J. Combin.* DS6, 28th ed. (2025).
* [Gna91] R. B. Gnanajothi, Topics in graph theory, PhD thesis, Madurai Kamaraj University (1991) (cited via Gallian).
* [ILMT22] R. Ichishima, S. C. López, F. A. Muntaner-Batle, Y. Takahashi, Recent studies on the super edge-magic
  deficiency of graphs, arXiv:2211.04029.
* [LS02] S. M. Lee, Q. X. Shan, All trees with at most 17 vertices are super edge-magic, 16th MCCCC, Carbondale (2002)
  (talk; cited via Gallian).
