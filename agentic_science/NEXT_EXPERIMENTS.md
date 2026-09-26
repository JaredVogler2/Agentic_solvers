# Next experiment queue

This file is the executable handoff point for subsequent coding agents.

## P0 — Graceful-tree census and hardness mining
1. Generate all unlabeled trees through n=12 with nauty `gentreeg`.
2. Confirm counts against A000055.
3. Solve each with the baseline exact solver.
4. Verify every witness with `shared/verification/validate_graceful.py`.
5. Record nodes/backtracks/runtime; rank hardest trees.
6. Compute structural features and test whether hardness clusters into recognizable families.
7. Do **not** call correlations discoveries; use them to propose preservation/decomposition conjectures.

## P0 — Graph reconstruction structural mining
1. Use nauty canonicalization independently of GR-001.
2. Reconfirm small census.
3. Build "deck ambiguity" features: number of repeated cards, card automorphism sizes, shared-card similarity between distinct graphs, reconstructible invariant vectors.
4. Mine extremal graphs and families.
5. Search literature again for every structural pattern before theorem work.
6. Avoid generic exhaustive n<=13 work: McKay already covers it.

## P1 — CRN one-reaction oracle
1. Encode Joshi 2013's theorem exactly from the paper, not from memory.
2. Enumerate bounded stoichiometries.
3. Independently derive mass-action steady-state polynomial and compare theorem classification.
4. Only after zero discrepancies, extend to the smallest richer class not already decided by inheritance results.

## P1 — Hadwiger–Nelson certificate pipeline
1. Import a small exact unit-distance benchmark.
2. Store coordinates algebraically/rationally where possible.
3. Generate graph solely from exact squared-distance equality.
4. SAT encode k-colorability.
5. Independently check SAT assignment or UNSAT proof.
6. Mutation search begins only after certificate round-trip passes.

## P2 — Three-body harness
1. Reproduce a narrowly specified Stone–Leigh distribution.
2. Fix and record initial-condition measure.
3. Run IAS15 plus an independent integrator/precision check.
4. Log relative energy/angular-momentum errors.
5. Separate resonant/non-resonant encounters before fitting.
6. Search residual structure only after reproduction succeeds.

## Escalation
Any surprising output automatically spawns:
- RED_TEAM.md with the shortest falsification routes;
- NOVELTY_AUDIT.md with terminology-expanded searches;
- an independent implementation;
- a frozen certificate/data artifact with checksum.
