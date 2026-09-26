# Expert-review-ready target package

Date: 2026-09-26
Purpose: define the exact stopping condition for autonomous work.

The project is ready to hand to expert human reviewers only when every item below is either PASS or explicitly documented as requiring domain judgment rather than more agentic computation.

## A. Mathematical package
- [x] Exact one-coordinate elimination theorem.
- [x] Lean verification of lower bound, attainment, and fixed-u global nonnegativity iff.
- [x] Complete finite support-direction detection theorem in the rational affine span.
- [x] Fixed-rank enumeration complexity bound.
- [x] One-surviving-variable stationary polynomial degree bound.
- [x] DP degree-12 specialization and exact rational root certificate.
- [x] Sufficient iterated-elimination closure theorem AC=D^2.
- [ ] Independent proof review of TLE-2/TLE-3/TLE-4 with explicit counterexample search for missing assumptions.
- [ ] Decide whether TLE-4 is substantial enough for main theorem or appendix.

## B. Novelty package
- [x] Feliu collision documented: no first DP classification / no first DP 1-D boundary claim.
- [x] generic AGE/SONC exactness collision documented.
- [x] optimal SONC optimization collision documented.
- [ ] centered-width-two support preprocessing literature audit sufficiently exhaustive for expert handoff.
- [ ] Pantea application audit against later SAGE/CRNT papers.
- [ ] scaling-invariance prior-art audit.
- [ ] final claim-by-claim novelty table with closest citation and delta.

## C. Computational/certification package
- [x] clean GitHub Actions reproducibility workflow.
- [x] exact rational DP witness certificate.
- [x] direct 2-D vs TLE adversarial benchmarks.
- [x] SAGE/ECOS 100-instance comparison.
- [x] exact weighted-cover Example 3.3 identity.
- [x] second CRN symbolic regression.
- [x] rank-aware detector CI green (repair commit 92c7859c; subsequent main workflows green).
- [ ] freeze representative outputs as machine-readable JSON/CSV.
- [ ] dependency lock / environment manifest and release checksum.

## D. Manuscript
- [x] methods-first draft exists.
- [ ] replace stale statements with verified current state.
- [ ] integrate TLE-2/TLE-3/TLE-4 as formal numbered propositions/theorems.
- [ ] complete second-application section after novelty audit.
- [ ] complete bibliography with DOIs/arXiv/version dates.
- [ ] add reproducibility table and limitations.
- [ ] produce final abstract with no unresolved novelty assertions.
- [ ] add appendix describing exact certificate verification.

## E. Human-only review packet
When A-D are complete, create EXPERT_REVIEW_PACKET.md containing:
1. theorem statements to check;
2. novelty claims and closest prior art;
3. exact questions for a SONC/SAGE expert;
4. exact questions for a CRNT expert;
5. reproducibility commands;
6. known limitations;
7. suggested journal targets.
At that point the autonomous research phase stops. Human experts decide novelty, exposition quality, and submission suitability.


## Adversarial implementation note
CI run 36258109991 caught an error in the first rank-aware detector implementation: the span-coordinate functional was lifted to ambient coordinates with U.T*w, which is invalid for a non-orthonormal basis and returned (3,2) instead of the known DP direction (0,1). The theorem was unaffected. Commit 92c7859c replaces the lift by the exact rational solve U*v=w. This incident is retained as evidence of adversarial CI value; the gate remains OPEN until the repaired workflow is green.
