# Primal minimizer to AGE certificate map

Status: DERIVED but GENERIC FORM IS PRIOR ART / standard AGE-relative-entropy duality.
Purpose: make the TLE acceleration mechanism explicit without claiming generic duality as new.

Consider
f(z)=sum_i c_i exp(<a_i,z>)-d,
with c_i>0 and the negative exponent translated to 0. Suppose the positive part has an attained minimizer z* and let
S=sum_i c_i exp(<a_i,z*>).

Stationarity gives
sum_i c_i exp(<a_i,z*>) a_i = 0.

Define
lambda_i = c_i exp(<a_i,z*>)/S.
Then:
- lambda_i>0;
- sum_i lambda_i=1;
- sum_i lambda_i a_i=0.

Thus lambda is a barycentric/AGE witness for the negative exponent. Moreover
c_i/lambda_i = S exp(-<a_i,z*>),
so
product_i (c_i/lambda_i)^(lambda_i)
= S * exp(-<sum_i lambda_i a_i,z*>)
= S.

Therefore the sharp AGE threshold equals the primal minimum S and the optimizer recovers an exact optimal AGE witness.

## TLE relevance
Generic existence/equivalence is established prior art. TLE contributes only if it computes z* / S / lambda more explicitly or with lower algebraic/optimization complexity than the generic relative-entropy program.

For a centered three-level direction, one coordinate of z* is explicit:
t*(u)=0.5 log(A(u)/C(u)).
Hence all optimal lambda_i can be written using only the surviving minimizer u*. In the two-variable Laurent case, u* is algebraic after the degree-bounded stationary equation and sign filtering. This yields an algebraic AGE certificate recovery pipeline from a univariate root certificate.

## Research target
Formalize the following algorithmic statement:
centered-three-level support + coercivity
=> eliminate one primal coordinate analytically
=> isolate surviving algebraic minimizer
=> recover optimal AGE witness lambda algebraically
=> optionally decompose lambda into circuit witnesses using support combinatorics.

Novelty must be sought in this structured reduction/certificate complexity, not in the lambda formula itself.
