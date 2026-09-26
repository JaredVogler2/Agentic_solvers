# Reproduction log

## GT-001a — transparent exact-solver smoke test

Date: 2026-09-26.

A dependency-light exact backtracking solver was added in `experiments/gt_001_solver.py`. It enforces injective vertex labels and unique nonzero edge differences and includes an independent result verifier.

Initial benchmark families in the script: path, star, and an asymmetric 7-vertex tree. This is infrastructure only and does not approach Fang's published exhaustive frontier of 35 vertices.

### Next validation gate
Generate all nonisomorphic trees through a modest order with `nauty-gentreeg`; solve every instance; independently verify every returned labeling with a separate checker. Record exact tree counts against OEIS A000055. Only then profile hard-instance features.
