# Graceful-tree research directions

Updated 2026-09-26.

## External-compute collision discovered

A live 2026 project, Graceful Tree Search / brutemath.org, is already running an exhaustive order-36 search. It reports 6,226,306,037,178 free trees at n=36 and is distributing the computation. We should not spend our limited compute trying to duplicate that race.

Sources:
- https://brutemath.org/graceful/
- https://theoremdb.org/statements/P40/

## Higher-value structural target

TheoremDB's executable small-tree record reports trees with no alpha-labeling through n=15:
n=7..15: 1, 2, 5, 11, 22, 44, 82, 147, 254.
The absolute count rises while the fraction of all trees falls over the latter part of that range. This is an observation over a short finite range, not an asymptotic claim.

### Questions worth attacking
1. Which structural operations preserve alpha-labelability?
2. Can non-alpha trees be decomposed into a small set of obstructions under a useful operation?
3. Are the solver-hard graceful trees disproportionately non-alpha?
4. Does conditioning on diameter, leaves, automorphism group or centroid structure explain the observed fraction?
5. Can a large graceful family outside alpha-labelable trees be proved by a reusable transformation?

These have a publication ladder: reproducible classification -> falsifiable structural conjecture -> new infinite family/preservation lemma -> theorem.

## GT-002
The next census instrument exhaustively enumerates a modest small-tree range, finds a graceful labeling, independently verifies the witness, and records structural features and runtime. Its purpose is to generate our own dataset for hypothesis generation, not to improve the known finite frontier.
