# TLE-002 benchmark result

Date: 2026-09-26
Status: REPRODUCED reference benchmark; not yet publication-grade solver comparison.

Configuration:
- support: DP hexagon shifted by beta=(2,1), ten positive terms;
- N=1000 independent coefficient vectors;
- seed=260926;
- each coefficient sampled log-uniformly as exp(U[-5,5]);
- direct baseline: SciPy BFGS in both log variables;
- TLE: analytic elimination of second variable followed by bounded 1-D minimization.

Observed:
- maximum relative threshold disagreement: 5.483765249978364e-15;
- direct 2-D time: 3.5680 s;
- TLE time: 0.4116 s;
- reference speedup: 8.67x.

Interpretation:
The agreement is an independent numerical check of the elimination on arbitrary support coefficients, not only kinetically realizable coefficients. The timing shows a real benefit from dimension reduction in this simple baseline.

Limitations:
- BFGS is not a mature AGE/relative-entropy/SONC solver;
- timings depend on hardware/software;
- the 1-D bounds [-20,20] should be replaced by coercivity-based adaptive bracketing;
- publication comparison must include a generic conic/relative-entropy implementation and Feliu-specific boundary evaluation.
