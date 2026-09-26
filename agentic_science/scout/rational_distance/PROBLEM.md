# S02 — Rational 3D distance coloring

For d>0, G(Q^3,d) joins rational points exactly distance d apart. The Benda–Perles question asks whether any d has chromatic number 3. Joe–Noble (2023) state that every unresolved distance is known to have chromatic number in {3,4} and describe computational searches for finite 4-chromatic witnesses.

Primary: https://arxiv.org/abs/2303.09513

## Target
Reproduce one published exact 4-chromatic witness, then target an unresolved distance. Search finite rational-coordinate subsets, generate edges with exact squared-distance arithmetic, and SAT-test 3-colorability.

## Acceptance
A 4-chromatic result requires exact coordinates, exact edge generation, an independently checked UNSAT/non-3-colorability certificate, and a prior-art audit for that distance/witness.
