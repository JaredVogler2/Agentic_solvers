# Claims register — corrected after deep Feliu audit

## C1 — exact face reduction
For positive coefficients on the ten noncentral support points and negative central coefficient -d at m=(2,1), nonnegativity of the hexagon polynomial is equivalent to
d <= min_{x>0} B(x)+2 sqrt(A(x)C(x)).
Status: human proof complete; adversarial numerical validation complete; Lean in progress.

## C2 — unique minimizer
The normalized positive signomial is strictly convex/coercive in log coordinates, hence has a unique minimizer.
Status: human proof draft; formalization pending.

## C3 — degree-12 decision
Stationary candidates satisfy a degree-at-most-12 polynomial after squaring, with the unsquared sign condition filtering extraneous roots.
Status: symbolic derivation; exact-rational retained example.

## C4 — dual-phosphorylation consequence
For a>0,b<0, prior work gives monostationarity iff p_(eta,H) is nonnegative. C1 therefore supplies an exact one-variable test for that face/network case.
Status: source-grounded consequence.

## PRIOR-ART CORRECTION — no new complete classification claim
Feliu et al. (2020/2022) already state that they completely determine the kinetic parameter set enabling multistationarity. Their Section 4 gives a parametrization of the boundary and a means to decide whether a given eta enables multistationarity. Therefore this project MUST NOT claim to newly complete the dual-phosphorylation classification.

Cai et al. (2024/2025) revisit the same difficult face from the symbolic SONC-cover perspective and describe unrestricted non-equal weighted-cover optimization as infeasible. Their work motivates comparison, but does not erase the earlier exact boundary parametrization.

## Potentially novel claim
A support-specific analytical reduction converts the difficult bivariate hexagonal face nonnegativity test to a unique one-dimensional minimization and degree-12 algebraic root-isolation problem. This may provide a substantially simpler exact decision method / alternative representation of the Feliu boundary and explains the optimum sought by weighted SONC covers.

Novelty status: UNCERTAIN pending explicit comparison with Feliu Section 4 parametrization and citation-chain audit.

## Not claimed
- first complete classification of dual phosphorylation;
- first exact decision procedure for the kinetic region;
- novelty of generic convex SONC optimization;
- a closed-form radical expression for the minimizer;
- Lean verification before CI passes.
