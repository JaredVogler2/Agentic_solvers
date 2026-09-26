# CURRENT STATE — publication program

Last checkpoint: 2026-09-26
Recovery rule: read this file first after any timeout.

## Strongest surviving thesis
Three-Level Elimination (TLE): identify sparse one-negative-term signomial/polynomial supports for which one coordinate can be eliminated analytically, reducing dimension before generic AGE/SONC/relative-entropy optimization. Establish support-detection, algebraic-degree/complexity bounds, useful iterated-reduction subclasses, and applications.

Dual phosphorylation is the primary worked application, not currently safe as the sole novelty claim.

## Formally verified
Lean 4.24 + Mathlib CI run 36251813245 passed and was merged to main at a8dcb7c521dbe3b39eca60532c0246c61081dac5:
- A/y+C*y >= 2 sqrt(A*C) for A,C,y>0;
- equality at y=sqrt(A/C).

## Certified / strongly validated
- exact rational retained DP witness root-isolation/sign-filter/margin certificate in dp_009_exact_witness.py;
- 80-digit independent numerical reconstruction;
- 3000 random coefficient adversarial comparisons vs independent 2-D minimization;
- 30,000 case-4 kinetic benchmark: exact 29,603; union pure covers 29,574; exact-only 29; pure false positives 0.

## Unsafe / killed novelty claims
- NOT first complete classification of dual phosphorylation: Feliu et al. already completely determine kinetic multistationarity region.
- NOT novel merely to reduce DP boundary to one variable: Feliu Theorem 4.4 already eliminates x3 and parameterizes by s=x1.
- NOT novel merely to optimize weighted SONC covers: optimal SONC convex-duality algorithms exist (Papp).
- NOT sufficient merely to prove one-negative-term SONC exactness: established SAGE/SONC literature.

## Active theorem program
TLE_PUBLICATION_PROGRAM.md:
- TLE-1 exact partial elimination (core verified);
- TLE-2 support-level detection algorithm;
- TLE-3 algebraic stationary-degree bound;
- TLE-4 nontrivial iterated-elimination sufficient class;
- TLE-5 quantify reduction vs generic AGE/SONC and apply beyond DP.

Reference detector: experiments/tle_001_detect.py.

## Highest-priority open tasks
1. Finish exact Feliu phi/psi formula comparison; determine whether DP scalar threshold is algebraically just Theorem 4.4 in alternate notation.
2. Deep literature audit for partial minimization / variable elimination in signomial & geometric programming and lattice-width support methods.
3. Prove TLE-2 support detection beyond bounded brute force; formulate lattice/linear algebra criterion.
4. Derive TLE-3 general degree bound and verify DP degree 12 as specialization.
5. Find a nontrivial TLE-4 iterability class.
6. Find second scientific/math application not already solved by equivalent prior art.
7. Expand Lean from elementary y lemma to global equivalence theorem.
8. Consolidate benchmark runner/data and reproduce Cai sampling protocol exactly.
9. Rewrite manuscript only after 1–6 establish the defensible novelty thesis.

## Publication kill rule
If TLE reduces to standard known partial minimization with no new support theorem, complexity result, iterability result, or application, do not submit the current paper. Redirect to another research branch.
