# Publication plan — dual-phosphorylation hexagon

Working title:
**An Exact One-Dimensional Criterion for the Unresolved Hexagonal Face in Dual Phosphorylation**

## Minimum publishable package
1. Exact reduction theorem and rigorous proof.
2. Exact/interval-certified implementation.
3. Reproduce all 16 pure-cover criteria from Cai–Himmelmann–Ostermann.
4. Reproduce their weighted examples/homotopies.
5. Large deterministic benchmark over kinetic parameter samples comparing:
   - Feliu et al. criterion;
   - best pure cover;
   - published weighted homotopies;
   - exact one-dimensional threshold.
6. Retain explicit parameter witnesses newly certified by the exact criterion.
7. Runtime comparison versus 15-dimensional weight search.
8. Complete prior-art audit.
9. Independent implementation and adversarial test suite.
10. Manuscript + archived code/data/certificates.

## Claims hierarchy
Safe target claim:
- exact necessary-and-sufficient criterion for nonnegativity of the hexagonal face polynomial.

Derived CRN claim:
- improved sufficient monostationarity region, provided the established face-nonnegativity implication is applied correctly.

Forbidden without further proof:
- complete classification of mono- vs multistationarity of the entire dual-phosphorylation CRN.

## Falsification tests
- compare 1-D threshold with direct 2-D minimization for >=100k random positive coefficient vectors;
- compare with complete 21-circuit conic/allocation optimum for >=10k vectors;
- high-precision checks near threshold;
- interval enclosure of minimizer/value for manuscript examples;
- exact stationary-polynomial root isolation on selected examples;
- search literature for equivalent partial minimization / signomial reduction.
