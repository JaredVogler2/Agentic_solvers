# CURRENT STATE — publication program

> Superseded 2026-10-02 for scheduled runs. The governing brief is `prompts/DAILY_DISCOVERY_PROGRAM.md` in
> JaredVogler2/Agentic_maths; resume from `publication_scout/MASTER_STATUS.md` there. New work on these projects goes
> to `publication_scout/opportunities/<PS-Lnnn>_<slug>/` (brief §15.1). Material here is referenced in place through
> `canonical_paths` and is never moved when CI or Lean builds depend on it. This file is not a resume point.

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


## Checkpoint 2026-09-26 — TLE theorem expansion
Committed before further expensive work:
- SONC_PRIOR_ART_CORRECTION.md: generic optimal SONC and one-negative-term exactness are prior art; cannot be novelty thesis.
- TLE_002_SUPPORT_DETECTION.md + tle_002_exact_detect.py: centered three-level condition and finite exact basis enumeration; O(C(m,n)3^n) candidates for fixed full dimension.
- TLE_003_DEGREE_BOUND.md: general Laurent exponent-range stationary degree bound; DP specialization gives sharp degree <=12.
- TLE_004_ITERATED_CLASS.md: rigorous sufficient closure class when A*C is a square finite Laurent/signomial; induction permits repeated elimination.
- lean/TLEGlobal.lean: generalized forall-y nonnegativity iff eliminated threshold theorem; CI triggered at commit 1e16a68b.
Current highest novelty risk: literature collision for lattice-width/partial minimization theorem and whether TLE-2/TLE-3 combination is known.


## Rebaseline after full repository review — 2026-09-26 13:xx EDT
Repository inventory: 125 tree entries. New work since prior checkpoint was reviewed rather than assumed.

Verified from GitHub Actions:
- generalized Lean TLE iff theorem is green on main (runs 36256424772, 36256429757, 36256437154);
- DP-TLE reproducibility workflow is green repeatedly, including run 36256470057;
- clean-run 100-instance sageopt/ECOS comparison: max rel error 5.85e-08, ~8.98x wall-time ratio;
- same clean runner reproduced support direction, scaling regression, weighted bridge, direct benchmark, and Pantea application.

New substantive repo components reviewed:
- TLE_AGE_CERTIFICATE_MAP.md: primal minimizer -> sharp AGE barycentric certificate; generic duality prior art, structured algebraic recovery is target.
- TLE_WEIGHTED_SONC_BRIDGE.md: Cai Example 3.3 exact polynomial identity z^4-z-1 and w=z^-3.
- DP_SCALING_INVARIANCE.md: common-rate projective invariance; potential experimental-design contribution, novelty open.
- SECOND_APPLICATION_PANTEA_CRN.md: seven-term bivariate injectivity core admits TLE, degree <=6, Example 1 quartic factor.
- TLE-2 exact finite direction enumeration and TLE-3 sharp degree bound.
- TLE-4 sufficient iterated class under AC=D^2.

Current target for 'expert-review-ready':
1. freeze a single main theorem package with explicit assumptions/proofs;
2. finish literature collision audit specifically for centered lattice-width-two support preprocessing and variable projection in GP/SAGE;
3. audit Pantea application against post-2012 SAGE/CRNT literature;
4. strengthen support detector proof for rank-deficient affine spans and unimodular completion;
5. convert iterated observation into theorem + example;
6. create frozen machine-readable benchmark/certificate outputs and release manifest;
7. rewrite paper from draft to submission-style manuscript with complete bibliography and limitations;
8. create EXPERT_REVIEW_PACKET.md listing only questions that require domain-human judgment.

Do not claim publication-ready until items 1-7 are complete.
