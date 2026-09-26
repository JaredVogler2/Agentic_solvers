# TLE adversarial theorem audit

Date: 2026-09-26
Role: red-team theorems before expert handoff.

## T1/T2 exact elimination
Assumptions A>0,C>0,y>0 are essential.
- If A=0 or C=0, the infimum may occur only at y->0 or infinity and the stated unique optimizer fails.
- If coefficients can make A or C negative, sqrt(AC) and convexity arguments fail.
- Global equivalence over retained variables additionally requires pointwise positivity A(u),C(u) throughout their positive domain.
These assumptions are explicit in the theorem/Lean statements.

## T3 support detector
Potential failure modes tested conceptually:
1. ambient rank deficiency — fixed by working in V=span_Q(D);
2. non-orthonormal span basis — CI caught and repaired an incorrect coordinate lift;
3. admissible functional vanishes on selected basis assignment — not possible for every support basis because nonzero ell on spanning V has a nonzero coordinate on any basis representation; enumeration includes zero entries but excludes all-zero assignment;
4. unequal layer spacing — not TLE class as stated. A three-valued functional with levels {-h,0,+h} is required, not arbitrary three parallel layers;
5. rational vs irrational covectors — for rational support and prescribed rational levels, solving a rational basis system returns a rational functional, so denominator clearing is valid;
6. duplicate sign direction — canonical primitive normalization identifies ell and -ell; swapping layers leaves elimination invariant.

Remaining proof obligation: if beta is not itself listed among positive support, D is still defined relative to beta and the algorithm is unchanged. Implementation API should accept beta independently; current DP regression includes beta in support but filters it. Add a regression with beta absent.

## T4 degree bound
The support arithmetic is an upper bound only.
Risks:
- derivative of a constant endpoint can remove the endpoint, so ranges may shrink; this cannot violate upper bound.
- squaring creates extraneous roots; unsquared sign equation must filter.
- roots at x=0 after denominator clearing are outside x>0 and must be ignored.
- stationary candidates do not cover unattained boundary infima. Coercivity or explicit endpoint limits are required.
- algebraic coefficients must be represented exactly for exact root certificates.

## T5 iterated class
AC=D^2 with D positive on the positive orthant is sufficient.
Risks:
- an algebraic square D^2 does not imply a chosen polynomial square root D has positive coefficients. The theorem must require a positive finite Laurent/signomial D explicitly.
- after elimination the unique negative term can collide with positive support and combine coefficients; canonicalization is required before next support test.
- optimizer back-substitution is sequential: later optimal retained coordinates must be substituted before earlier y_j*=sqrt(A_j/C_j) values are evaluated.

## Counterexample search priorities
- T3 beta-absent regression.
- T3 random unimodular coordinate transformations: detected direction should transform covariantly.
- T4 random sparse Laurent A,B,C: compare all positive stationary roots of unsquared equation against roots of cleared squared polynomial.
- T5 construct two-step factorized examples and compare nested analytic threshold against direct numerical minimization.

## Verdict
No mathematical counterexample found in this audit. One real implementation error was found by CI and repaired. T3/T4/T5 should still receive independent human proof review; only T1/T2 are currently Lean-formalized.
