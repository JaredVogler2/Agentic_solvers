# DP code audit — CRNHexagon.jl

Date: 2026-09-26.

The authors' released code was inspected directly. Important collision:

- `createθcircuit_montecarlo(...)` already evaluates weighted circuit configurations for supplied weights.
- `createθcircuits_weighted(...; discretization=25)` already explores mixtures of three configurations on a discretized simplex and supports heat-map comparisons.
- The implementation uses Float64 linear algebra for barycentric coefficients in these routines.

Source repository: https://github.com/matthiashimmelmann/CRNHexagon.jl
Inspected file: `src/auxiliary_functions.jl`.

## Consequence
"Numerically try weighted covers" is NOT a novel contribution.

The research target is upgraded to one or more of:
1. deterministic continuous optimization over the admissible weight polytope rather than coarse discretization / Monte Carlo;
2. exact-rational or interval-certified barycentric/circuit calculations;
3. proof of concavity/convexity or other structure enabling global optimization;
4. active-set theorem reducing the number of covers/circuits needed;
5. a strictly stronger certified parameter region than the released implementation/paper obtains.

## Numerical-risk note
Because the released weighted routines use Float64 inverses/determinants, any boundary improvement found numerically should be recomputed with exact rational arithmetic where inputs permit, or interval arithmetic otherwise.
