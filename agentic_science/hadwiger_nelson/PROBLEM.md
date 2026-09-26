# Hadwiger–Nelson Problem

## Target
Determine the chromatic number of the Euclidean plane; current reconnaissance treats the unresolved range as 5 through 7.

## First milestone
HN-001: construct a certificate pipeline that exactly validates unit-distance graph geometry and independently verifies k-colorability/non-k-colorability on known benchmark graphs.

## Discovery strategy
Mutate known constructions while preserving exact/algebraic coordinates; use SAT/CP-SAT/local search for discovery but require checkable witnesses. Solver difficulty can guide search but is not evidence of chromatic number.

## Acceptance
Any lower-bound improvement requires an explicit finite unit-distance graph, rigorous coordinates/edge validation, and an independently checked non-k-colorability certificate.
