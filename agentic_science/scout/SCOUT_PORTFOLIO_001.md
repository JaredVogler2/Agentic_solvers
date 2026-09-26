# Scout portfolio — additional computationally attackable problems

Updated 2026-09-26.

These are candidates, not replacements for the five active lanes.

## S01 — Barnette's conjecture
Statement: every 3-connected, cubic, planar bipartite graph is Hamiltonian.

Why agent-friendly:
- finite graph objects;
- exact planarity/bipartiteness/connectivity checks;
- Hamiltonian cycles are explicit certificates;
- counterexamples, if found, are finite and independently checkable;
- structural reductions and restricted-family theorems are publishable intermediate targets.

Initial experiment:
Generate nonisomorphic cubic planar bipartite 3-connected graphs in a bounded order; solve Hamiltonicity with two independent methods; profile hard instances; mine separators/faces/symmetries. Literature-audit every proposed reduction before novelty claims.

Historical open-problem source:
https://archive.dimacs.rutgers.edu/OPU/graphtheory/graphtheory.html

## S02 — Rational 3D Euclidean distance graph coloring
For d>0, G(Q^3,d) joins rational points exactly Euclidean distance d apart. Benda–Perles asks whether some d has chromatic number 3. Published computational work finds 4-chromatic finite subgraphs for many cases, while unresolved distances have chromatic number in {3,4}.

Why agent-friendly:
- finite 4-chromatic witnesses can be exact and certificate-checked;
- coordinate arithmetic can be rational/exact;
- SAT coloring and graph search are mature;
- the 2023 paper explicitly documents search algorithms and open cases.

Primary modern reference:
Jonathan Joe and Matt Noble, Discrete Applied Mathematics 339 (2023), 216–226.
Preprint: https://arxiv.org/abs/2303.09513

Initial experiment:
Reproduce one published 4-chromatic witness exactly, then target one unresolved distance with independent graph-generation + SAT search. Any new witness must include exact coordinates and an independently checked non-3-colorability certificate.

## S03 — Dual-phosphorylation monostationarity region
A 2024 study states that identifying which rate constants yield mono- versus multistationarity remains open and improves sufficient conditions via nonnegative circuit-polynomial decompositions.

Why agent-friendly:
- symbolic polynomial target;
- numerical counterexample search can falsify candidate inequalities;
- SOS/SONC-style decomposition search has exact algebraic follow-up;
- direct systems-biology relevance.

Reference:
Journal of Mathematical Chemistry (2024), "Empirically exploring the space of monostationarity in dual phosphorylation".

Initial experiment:
Reproduce the published sufficient region, search parameter boundary for systematic gaps, then use symbolic regression only to propose candidate inequalities; prove/certify them separately.

## Scout ranking
S01 Barnette: HIGH — cheapest exact verification and strongest counterexample certificate.
S02 rational-distance coloring: HIGH — computational search is already scientifically accepted in this niche.
S03 phosphorylation region: HIGH — application value and symbolic/numeric hybrid path.

Promotion requires reproduction of a published benchmark first.
