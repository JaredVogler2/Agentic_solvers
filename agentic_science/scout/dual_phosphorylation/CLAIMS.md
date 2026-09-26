# Claims register

## C1 — exact face reduction
For positive coefficients on the ten noncentral support points and negative central coefficient -d at m=(2,1), nonnegativity of the hexagon polynomial on R^2_{>0} is equivalent to
d <= min_{x>0} B(x)+2 sqrt(A(x)C(x)).
Status: human proof complete; numerical adversarial validation complete; Lean partial/in progress.

## C2 — unique minimizer
The normalized positive signomial is strictly convex and coercive in log coordinates, hence has a unique minimizer.
Status: human proof draft; formalization pending.

## C3 — degree-12 exact decision
The unique minimizer is among roots of a degree-at-most-12 rational/algebraic stationary polynomial after squaring, with the unsquared equation required to remove extraneous roots.
Status: symbolic derivation + retained exact-rational example.

## C4 — dual-phosphorylation consequence
In case a(eta)>0,b(eta)<0, Feliu Proposition 2.11 / Cai §2.3 gives monostationarity iff p_(eta,H) is nonnegative. Therefore C1 gives a necessary-and-sufficient one-variable decision criterion for the previously incompletely classified case.
Status: source-grounded logical consequence; novelty audit pending.

## C5 — completion language
Potential statement: combining prior classifications of cases 1–3 with C4 yields an exact algorithmic classification for case 4 and hence all sign cases.
Status: CANDIDATE CLAIM. Do not call novel/first until full prior-art audit and external expert review.

## Not claimed
- closed-form radicals for the minimizer;
- a simple quantifier-free inequality solely in eta;
- novelty of convex SONC optimization;
- novelty of the existing Feliu equivalence;
- that Lean has verified the whole result.
