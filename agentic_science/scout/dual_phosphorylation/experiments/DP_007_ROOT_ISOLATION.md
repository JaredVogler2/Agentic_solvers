# DP-007 exact rational stationary-root isolation

The retained finite-decimal kappa vector was parsed as exact rational data.
The resulting squared stationary polynomial lies in Q[x], has degree 12 and all 13 coefficients nonzero.

Exact rational root isolation finds two positive roots of the squared equation:
- approximately 0.034066182253482714...
- approximately 0.063555098573042386...

The first is extraneous from squaring. Evaluation of the original unsquared stationary expression there is approximately -2.1889e6, nowhere near zero.

The second satisfies the unsquared equation and is the unique minimizer:
x*=0.063555098573042386...
Q(x*)=482.53528672453108778...

This demonstrates that a correct exact algorithm must:
1. isolate roots of the degree-12 rational polynomial;
2. retain only roots satisfying the original unsquared radical equation/sign condition;
3. use strict log-convexity to identify the unique minimizer.

Next: replace approximate radical sign/value checks by rational interval inequalities, yielding a fully exact certificate.
