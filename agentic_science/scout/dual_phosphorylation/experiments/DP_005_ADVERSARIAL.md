# DP-005 adversarial validation

Date: 2026-09-26.

## Random coefficient stress test
3,000 independent positive coefficient vectors c1,...,c10 were sampled log-uniformly with log(c_i) in [-6,6], spanning roughly twelve orders of magnitude between extreme coefficients.

For each vector:
1. Compute the proposed threshold using the one-dimensional Q(x)=B+2sqrt(AC) reduction.
2. Independently minimize the original positive normalized polynomial in the two log variables (s,t) using bounded L-BFGS-B.
3. Compare global objective values.

Result:
- discrepancies > 1e-7 relative: 0 / 3000
- maximum relative discrepancy: 4.503939211747781e-12

The 2-D optimizer was initialized using the analytically eliminated t-coordinate only to improve numerical stability; it still optimized both variables independently.

An earlier unbounded BFGS stress implementation overflowed on exponential line-search excursions. That harness was rejected and replaced by bounded log-space optimization; the failure is retained conceptually as a numerical-robustness lesson rather than hidden.

## Interpretation
This is strong adversarial numerical support for the reduction, but the reduction already has an elementary analytic proof. The value of this test is implementation validation.

## Remaining manuscript validation
- >=100k coefficient vectors with a numerically stable vectorized/parallel harness;
- arbitrary-precision checks on extreme vectors;
- interval/root-isolation certificate on retained CRN parameter examples;
- compare against complete SONC conic solver;
- exact reproduction of published weighted homotopies.
