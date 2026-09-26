# Graph Reconstruction Conjecture

## Target
For finite simple graphs G with |V(G)| >= 3, determine whether the multiset of vertex-deleted cards {G-v : v in V(G)} determines G up to isomorphism.

## Computational representation
Use canonical labels of each card and sort the labels to obtain a canonical deck signature. Hashes are accelerators only; any collision must be resolved by exact canonical/isomorphism checks.

## First milestone
GR-001: reproduce deck uniqueness over a fully enumerated small-graph range using one implementation, then independently reproduce with a separately written implementation.

## Discovery surfaces
Near-collision deck signatures; reconstructible invariants; automorphism-heavy families; degree-equivalent families; complement pairing; minimal-counterexample constraints; hard canonicalization instances.

## Acceptance
A counterexample requires two explicit nonisomorphic graphs with exactly equal decks and independent verification. A structural theorem requires proof; finite verification requires exact coverage and reproducible code/certificates.
