# Rational Q^3 distance coloring — exact target policy

Joe–Noble (2023) state that for every distance not yet pinned down, chi(Q^3,d) is known to lie in {3,4}; their paper finds finite 4-chromatic witnesses computationally.

Primary: https://arxiv.org/abs/2303.09513
DOI: 10.1016/j.dam.2023.06.027

## Deep-search protocol
1. Extract the paper's exact unresolved-distance list and any coordinate-generation parametrizations.
2. Reproduce one published 4-chromatic witness from exact rational coordinates.
3. Generate its graph solely by exact squared-distance equality.
4. Verify 4-colorability by explicit coloring.
5. Verify non-3-colorability with two independent solvers; preserve an UNSAT certificate where solver supports it.
6. Only then search an unresolved d.

## Search diversification
- orbit closure under rational rotations/reflections used by the paper;
- incremental point addition guided by 3-coloring conflicts;
- SAT-core-guided coordinate retention;
- genetic mutation of rational seed sets;
- minimize any discovered witness while preserving non-3-colorability.

Floating-point geometry is forbidden for final evidence.
