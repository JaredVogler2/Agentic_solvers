# Certified verification of the super edge-magic tree conjecture to 22 vertices and the odd-graceful tree conjecture to 23 vertices

*Draft, 2026-09-27. Not yet reviewed by a human expert. AI-assisted; authorship and disclosure to be decided by the human author.*

## Abstract
Enomoto, Lladó, Nakamigawa and Ringel (1998) conjectured that every nontrivial tree is super edge-magic; Gnanajothi
(1991) conjectured that every tree is odd-graceful. The published verification bounds are 17 vertices (Lee–Shan 2002)
and 12 vertices (Barrientos). We verify both conjectures for every tree with at most 22 and 23 vertices respectively:
9,114,284 trees (n = 2..22) with super edge-magic certificates and 23,942,358 trees (n = 2..23) with odd-graceful
certificates.
Every tree receives an explicit labeling that an independent checker, written from the definitions only, verifies;
the same checker proves completeness by showing the certified trees are pairwise non-isomorphic and that their number
equals the Otter count t(n). The certificate streams are regenerated bit-for-bit from the published code.

## 1. Definitions
A tree T on n vertices (m = n − 1 edges) is **super edge-magic** iff there is a bijection f : V → {1..n} whose m edge
sums f(u)+f(v) are m consecutive integers (Figueroa-Centeno, Ichishima, Muntaner-Batle 2001, Lemma 1). T is
**odd-graceful** if there is an injection f : V → {0..2m−1} whose edge differences |f(u)−f(v)| are exactly
{1, 3, …, 2m−1}.

## 2. Prior bounds and what is new
- C1: all trees with ≤ 17 vertices (Lee–Shan 2002; talk, no refereed version located). Gallian's survey (28th ed., 2025)
  and Ichishima et al. (arXiv:2211.04029) still cite 17.
- C2: all trees with ≤ 12 vertices (Barrientos, arXiv:0807.3738).
- α-labelings imply both properties for trees. Brinkmann et al. (DMTCS 14, 2012) computed the α-deficit of every tree
  with ≤ 26 vertices, which (by that implication) settles all *non*-deficitary trees in our range, but they published no
  labelings. Our certificates additionally settle the α-deficitary trees: 21,258 trees for C1 (n = 18..22) and 37,378
  for C2 (n = 13..23), counted from their Appendix A.

## 3. Method
1. `nauty-gentreeg` (2.8.8) lists the unlabeled trees on n vertices, split into residue classes.
2. `labeler.c`: caterpillars by the classical two-row α-construction (then checked against the target definition);
   all other trees by randomized backtracking with pruning and symmetry reduction, seed n·100003 + 7·res + mod, cap
   2·10⁹ backtracks (never reached). Soundness of the reduced search was validated against brute force for small n in
   every mode (`REPRODUCTION.md` R5).
3. The labeler is *not* trusted. An independent Rust checker, written from `PROBLEM.md` alone and sharing no code,
   checks each line literally, computes an exact canonical key (centre-rooted AHU) for every tree, requires all keys to
   be distinct, and requires the line count to equal t(n) computed by Otter's formula (cross-checked by a centroid
   count). Hence the result does not depend on nauty either.

## 4. Results
Table 1 (per order n; all verdicts PASS, 0 unresolved trees): see
`experiments/EXP-001/regen_2026-09-27/regen_manifest.json` and `run_totals.txt`. Selected rows:

| n | t(n) | C1 wall (s, 4 cores) | C2 wall (s, 4 cores) |
|---|---|---|---|
| 21 | 2,144,505 | 1,545 | 196 |
| 22 | 5,623,756 | 5,359 | 631 |
| 23 | 14,828,074 | — | 1,892 |

**Theorem (computer-assisted).** Every tree with 2 ≤ n ≤ 22 vertices is super edge-magic, and every tree with
2 ≤ n ≤ 23 vertices is odd-graceful.

## 5. Reproducibility and data availability
`python3 src/regenerate_exp001.py RUNS_DIR` rebuilds the labeler and the checker, regenerates all 93 chunks, compares
each chunk's SHA-256 with the committed record, and runs the checker (≈ 2.8 h on 4 cores). On 2026-09-27 a
regeneration on a different machine and compiler reproduced every chunk byte-for-byte. The compressed streams
(≈ 20 bytes/tree) will be deposited in an archive (e.g. Zenodo) with the SHA-256 manifest at submission.

## 6. Limitations
- The prior-art audit did not cover MathSciNet, zbMATH or Chinese-language venues.
- Lee–Shan's bound of 17 is known only from a talk; our bound would supersede it independently of that status.
- Both programs were written by AI agents; the checker's independence is algorithmic, not human authorship.

## References
Enomoto, Lladó, Nakamigawa, Ringel, *SUT J. Math.* 34 (1998) 105–109. — Figueroa-Centeno, Ichishima,
Muntaner-Batle, *Discrete Math.* 231 (2001) 153–168. — Gallian, *A Dynamic Survey of Graph Labeling*, 28th ed. (2025).
— Barrientos, arXiv:0807.3738. — Brinkmann, Crevals, Mélot, Rylands, Steffen, *DMTCS* 14:1 (2012) 159–174. —
Ichishima, López, Muntaner-Batle, Takahashi, arXiv:2211.04029. — McKay, Piperno, nauty 2.8.8. — Gnanajothi, PhD
thesis, Madurai Kamaraj Univ. (1991).
