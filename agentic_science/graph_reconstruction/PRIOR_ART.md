# Prior art — Graph Reconstruction

Last checked: 2026-09-26.

## Computational frontier

Brendan McKay, *Reconstruction of small graphs and digraphs* (arXiv:2102.01942), reports computer searches proving the graph reconstruction conjecture for all graphs with at most 13 vertices, plus selected larger classes. This supersedes the historical 9-vertex computation in McKay (1977).

Primary source: https://arxiv.org/abs/2102.01942

### Consequence for this project
Extending the generic all-graph census below order 14 is reproduction only. Publication-oriented effort should instead target:
- certified order-14 slices not already covered;
- structural reductions that eliminate large order-14 families;
- reconstructible invariants/classes;
- efficient certificate/checker architecture;
- near-collision structure that suggests a theorem.

A third-party 2026 agentic project reports one n=14 degree-sequence slice (4^11 6^3), but not a full order-14 result. Treat it as prior computational work requiring independent verification, not as a peer-reviewed frontier.

Secondary record: https://github.com/wustep/maths/blob/main/problems/graph-reconstruction-next-order/PROBLEM.md
