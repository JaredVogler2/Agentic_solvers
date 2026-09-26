# GT-002 results — exact small-tree census

Date: 2026-09-26.

Independent local execution of the transparent DFS graceful-label solver over NetworkX nonisomorphic trees produced:

| n | trees | max DFS states | mean DFS states |
|---:|---:|---:|---:|
|2|1|3|3.0|
|3|1|4|4.0|
|4|2|7|6.0|
|5|3|16|11.0|
|6|6|44|26.3|
|7|11|163|70.3|
|8|23|875|263.3|
|9|47|5,098|894.1|
|10|106|34,331|3,813.0|
|11|235|274,795|16,689.5|

The per-order counts sum to 435 nonisomorphic trees. All 435 returned a graceful labeling and passed the exact witness predicate.

Every enumerated tree returned a graceful labeling and passed the exact witness predicate. This is reproduction only; the literature frontier is much higher.

The hardest n=11 instance in NetworkX enumeration had degree sequence:
`[8,2,2,1,1,1,1,1,1,1,1]`
and required 274,795 DFS states under this specific ordering heuristic.

An attempted full n=12 pass exceeded the 45-second execution budget of the current local run. This is a solver-performance result, not evidence about gracefulness.

## Interpretation
The baseline is intentionally weak enough that runtime/backtrack structure is visible. Hardness grows rapidly and is not obviously explained by automorphism/symmetry alone. Next run must store graph6 certificates for the hardest instances and compare against alpha-labelability, diameter, leaves and automorphism count.

## Status
REPRODUCED / OBSERVED / no novelty claim.
