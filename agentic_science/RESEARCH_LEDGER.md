# Research ledger

The central record of every significant finding. Entries are appended, never deleted; a falsified finding stays here with its status changed.

## How to read an entry

Each finding is described on three separate axes (this replaces the single-label scheme in `Prompt-0` §XII, which mixed them):

| Axis | Values |
|---|---|
| **Provenance** | KNOWN (published) · REPRODUCED (published, and we reproduced it) · OURS (not found in the literature so far) |
| **Evidence** | OBSERVED · CONJECTURED · SUPPORTED (survived adversarial search; coverage stated) · INDEPENDENTLY REPLICATED · PROVED · CERTIFIED (machine-checkable certificate checked) · FORMALLY VERIFIED |
| **Novelty** (after audit) | A apparently novel · B known result, new proof · C known, stronger verification · D rediscovery · E unclear · — not yet audited |

**Confidence** is a probability that the claim as stated is correct, with a one-line reason.

A claim can only be promoted by an agent other than the one that made it.

## Entry template

```
### F-<project>-<nnn>: <one-line claim>
- Date:
- Project:
- Claim (precise):
- Provenance / Evidence / Novelty:
- Evidence: <experiment IDs, certificates, commits>
- Counterexample attempts: <what was searched, with coverage>
- Independent verification: <implementation, language, agreement>
- Prior-art status: <sources checked, with URLs>
- Formal-proof status:
- Confidence: <p> — <reason>
- Next experiment:
```

## Findings

### F-GR-001: Exact small-order deck baseline has no collisions
- Date: 2026-09-26
- Project: Graph Reconstruction
- Claim (precise): Among all 1,249 unlabeled simple graphs of orders 3 through 7 in the NetworkX graph atlas, exact brute-force canonical vertex-deck signatures produced no pair of distinct atlas graphs with the same deck.
- Provenance / Evidence / Novelty: REPRODUCED / OBSERVED / D (expected known baseline; no novelty claimed)
- Evidence: `graph_reconstruction/experiments/gr_001_atlas.py`; coverage counts n=3:4, n=4:11, n=5:34, n=6:156, n=7:1044.
- Counterexample attempts: Exhaustive within the stated atlas coverage; zero deck collisions.
- Independent verification: Pending GR-002 using a separately written nauty/Traces-based implementation.
- Prior-art status: Reconstruction conjecture is known far beyond this toy range; this experiment is solely a pipeline sanity check.
- Formal-proof status: None required for this baseline.
- Confidence: 0.999 — exact finite enumeration with brute-force permutation canonicalization; remaining concern is implementation error, addressed by GR-002.
- Next experiment: GR-002 independent canonical-deck implementation; then scale and quantify near-collision structure.


### F-PORT-001: Published computational frontiers constrain the first search epoch
- Date: 2026-09-26
- Project: Portfolio
- Claim (precise): Published sources located in reconnaissance report graph reconstruction verified for all graphs through 13 vertices (McKay 2021), Graceful Tree verified for all trees through 35 vertices (Fang 2010), and a complete arithmetic characterization of fully open one-nonflow-reaction CRNs (Joshi 2013).
- Provenance / Evidence / Novelty: KNOWN / SUPPORTED / —
- Evidence: `graph_reconstruction/PRIOR_ART.md`, `graceful_trees/PRIOR_ART.md`, `reaction_networks/PRIOR_ART.md`.
- Counterexample attempts: Cross-checked current summaries against primary/preprint records.
- Independent verification: Computational reproduction remains pending beyond GR-001.
- Prior-art status: Primary sources recorded with DOI/arXiv links.
- Formal-proof status: Not applicable; literature reconnaissance.
- Confidence: 0.99 — direct published/preprint sources located.
- Next experiment: Avoid spending discovery compute inside these known regions; use them as reproduction gates.

### F-GT-001: Exact graceful-label baseline implementation established
- Date: 2026-09-26
- Project: Graceful Trees
- Claim (precise): A transparent exact backtracking implementation and independent labeling predicate have been added for baseline graceful-tree experiments.
- Provenance / Evidence / Novelty: OURS (implementation) / OBSERVED / —
- Evidence: `graceful_trees/experiments/gt_001_solver.py`.
- Counterexample attempts: Script includes path, star and asymmetric-tree smoke tests; exhaustive census pending.
- Independent verification: Pending separate census/checker implementation.
- Prior-art status: Algorithmic infrastructure only; no mathematical novelty claimed.
- Formal-proof status: None.
- Confidence: 0.95 — simple exact constraints, but broad census validation remains pending.
- Next experiment: Exhaust all nonisomorphic trees through a tractable order, verify tree counts and every witness independently.


### F-SCOUT-002: Dual-phosphorylation problem has a sharply bounded unresolved face
- Date: 2026-09-26
- Project: Scout / CRN
- Claim: Cai–Himmelmann–Ostermann identify a remaining hexagonal face H for which the monostationarity/nonnegativity parameter region is not fully classified; they enumerate 16 pure circuit covers and improve sufficient conditions.
- Provenance / Evidence / Novelty: KNOWN / SUPPORTED / —
- Evidence: Journal of Mathematical Chemistry 63 (2025), 666–692; DOI 10.1007/s10910-024-01687-5.
- Counterexample attempts: Not applicable; literature claim.
- Independent verification: Pending exact reconstruction of p_(eta,H) and all 16 covers.
- Prior-art status: Primary open-access article checked.
- Confidence: 0.99.
- Next experiment: DP-001 exact symbolic reproduction of the polynomial, Newton polytope and 16 pure covers; then quantify the sufficient-condition gap.

### F-SCOUT-003: Rational Q^3 distance coloring retains exact finite-witness opportunities
- Date: 2026-09-26
- Project: Scout / Rational distance coloring
- Claim: Joe–Noble report that unresolved distances have chromatic number in {3,4} and demonstrate computational discovery of finite 4-chromatic rational-distance subgraphs.
- Provenance / Evidence / Novelty: KNOWN / SUPPORTED / —
- Evidence: Discrete Applied Mathematics 339 (2023), 216–226; arXiv:2303.09513.
- Independent verification: Pending reproduction of one published witness.
- Confidence: 0.99.
- Next experiment: RD-001 exact-coordinate witness reproduction and independent 3-color UNSAT check.

### F-SCOUT-004: Barnette lane has active 2026 prior-art collision
- Date: 2026-09-26
- Project: Scout / Barnette
- Claim: A live 2026 ProofAtlas collaboration reports substantial retained investigation and specific remaining obligations; our branch must audit it before selecting a structural subproblem.
- Provenance / Evidence / Novelty: KNOWN / SUPPORTED / —
- Evidence: ProofAtlas Barnette collaboration page, checked 2026-09-26.
- Independent verification: Not yet performed.
- Confidence: 0.9 because the source is a live research collaboration rather than a conventional peer-reviewed publication.
- Next experiment: Extract exact proved/conditional statements and choose a non-colliding bounded target.


### F-DP-003: Complete hexagon threshold reduces exactly to one dimension
- Date: 2026-09-26
- Project: Dual phosphorylation / CRN
- Claim: Writing the positive hexagon polynomial divided by x^2 y as A(x)/y+B(x)+C(x)y gives the exact nonnegativity threshold T=min_{x>0}[B+2 sqrt(AC)]. The stationary candidates satisfy a degree-at-most-12 univariate polynomial after clearing denominators.
- Provenance / Evidence / Novelty: OURS derivation / SUPPORTED computationally / novelty UNCERTAIN.
- Cross-check: complete 21-circuit allocation optimization and direct two-variable log-convex minimization agree to floating-point precision on the retained witness.
- Prior-art status: Generic optimal SONC convex/conic optimization is known (Papp 2023 and earlier SONC/SAGE work). Targeted searches have not yet located this support-specific one-dimensional reduction in the dual-phosphorylation literature. Full audit pending.
- Confidence: 0.97 mathematical reduction; 0.35 novelty.
- Next: formal proof write-up, high-precision interval certificate, exhaustive literature audit, compare against Feliu et al. formulations.

### F-DP-004: Retained parameter witness lies outside every pure cover but inside complete optimum
- Date: 2026-09-26
- Project: Dual phosphorylation / CRN
- Claim: At the retained kappa vector in DP_003_CANDIDATE.md, best pure cover CC(10) has threshold ratio 0.9889358637<1 while complete optimum/direct positivity threshold has ratio 1.0273141794>1.
- Provenance / Evidence / Novelty: OURS / INDEPENDENTLY REPLICATED numerically by allocation and direct minimization / novelty UNCERTAIN.
- Robustness: ten random allocation starts agree to ~1e-15 in threshold ratio; direct minimization agrees to floating precision; margin is +12.8296 versus pure-cover margin -5.1969.
- Caveat: Weighted-cover improvement over pure covers is already known in Cai et al.; this witness is valuable primarily as a regression/certificate case for the unrestricted optimum.
- Next: interval/rational certificate and comparison with the paper's restricted equal-weight homotopies.


### F-DP-005: Prior-art correction — Feliu already gives complete kinetic classification
- Date: 2026-09-26
- Project: Dual phosphorylation
- Claim: Feliu et al. (2020/2022) already completely determine the kinetic multistationarity set and provide a boundary parametrization / decision method. DP-003 must not be framed as the first complete classification.
- Provenance / Evidence / Novelty: KNOWN / source-verified / N/A.
- Consequence: manuscript thesis narrowed to exact one-dimensional reduction, simplification, weighted-SONC interpretation, and possible generalization.
- Confidence: 0.999.
- Next: algebraically compare DP-003 minimizer representation with Feliu Section 4 boundary parametrization.

### F-DP-006: Exact rational retained-witness certificate
- Date: 2026-09-26
- Project: Dual phosphorylation
- Claim: exact rational root isolation of the degree-12 squared stationarity polynomial yields two positive candidates; exact sign filtering rejects the first and retains the second. A rational lower bound on Q-d over the surviving isolating interval is strictly positive (~12.8296).
- Provenance / Evidence / Novelty: OURS / CERTIFIED computationally with rational arithmetic / no standalone novelty claim.
- Confidence: 0.999999.
- Next: independent CAS implementation and archive certificate output/checksum.

### F-DP-007: 30k case-4 benchmark
- Date: 2026-09-26
- Project: Dual phosphorylation
- Claim: on 30,000 seeded Uniform(0,1)^12 kappa samples conditioned on a>0,b<0, exact criterion classified 29,603 monostationary versus 29,574 by union of all 16 pure covers; 29 exact-only; zero pure false positives.
- Provenance / Evidence / Novelty: OURS / OBSERVED / D.
- Caveat: sampling-distribution-specific; reproduce Cai protocol before direct percentage comparison.
- Next: full runner/data CSV and larger replicated seeds.


### F-DP-008: Lean formal verification of y-elimination core
- Date: 2026-09-26
- Project: Dual phosphorylation / general three-level elimination
- Claim: For A,C,y>0, Lean proves 2*sqrt(A*C) <= A/y+C*y and equality at y=sqrt(A/C).
- Provenance / Evidence / Novelty: OURS formalization / FORMALLY VERIFIED / no standalone novelty.
- Verification: Lean 4.24 + Mathlib GitHub Actions run 36251813245 concluded success; PR #2 squash-merged to main at a8dcb7c521dbe3b39eca60532c0246c61081dac5.
- Scope: does not yet formalize coercivity/unique global minimizer or the CRN coefficient map.
- Next: formalize pointwise-to-global infimum equivalence and, if worthwhile, strict-convex uniqueness.

### F-DP-009: Feliu Theorem 4.4 already uses one-variable boundary parametrization
- Date: 2026-09-26
- Project: Dual phosphorylation
- Claim: Feliu Theorem 4.4 already minimizes the face boundary over x1,x3, eliminates x3 analytically, and parametrizes the remaining boundary by s=x1. Therefore a DP-only claim of novel 2D-to-1D reduction is unsafe.
- Provenance / Evidence / Novelty: KNOWN / source-verified / prior-art collision.
- Confidence: 0.999.
- Next: exact formula identity test against phi/psi; pivot publication thesis to general support theorem / optimal SONC relation / algorithmic advantage / new applications if equivalent.


### F-TLE-001: Unique centered three-level direction for DP support
- Date: 2026-09-26
- Claim: after translating beta=(2,1), the only primitive centered three-level integer direction is +/- (0,1).
- Evidence: finite-support proof using shifted points (-2,0),(-1,0),(1,0),(2,0); bounded computational cross-check through infinity norm 8.
- Provenance / Evidence / Novelty: OURS / PROVED / novelty uncertain.
- Next: lattice-width prior-art audit and general detection theorem.

### F-TLE-002: Support-only stationary degree bound
- Date: 2026-09-26
- Claim: for Laurent ranges A:[aA,bA], B:[aB,bB], C:[aC,bC], the squared stationary Laurent polynomial lies in an explicit [L,U], giving ordinary degree <=U-L after clearing denominators. DP specializes to degree <=12, attained generically.
- Provenance / Evidence / Novelty: OURS / PROVED / novelty uncertain.
- Next: sparse resultant/discriminant literature audit.

### F-TLE-003: Reference speed benchmark
- Date: 2026-09-26
- Claim: arbitrary positive coefficients on DP support: TLE and direct 2-D minimization agree to ~1e-14 or better; 1000-instance speedup 8.67x and independent 5000-instance speedup 8.05x in SciPy reference implementations.
- Provenance / Evidence / Novelty: OURS / REPRODUCED / D.
- Caveat: not yet compared to mature AGE/REP/SONC solver.

### F-DP-010: Common-rate scaling invariance
- Date: 2026-09-26
- Claim: kappa->lambda*kappa leaves K_i invariant, scales a,b by lambda^2 and all face coefficient magnitudes by lambda^5. Case-4 membership, exact face classification, and pure/weighted cover classifications are invariant. Uniform [0,N]^12 conditioned experiments therefore have identical theoretical classification probabilities for all N>0.
- Provenance / Evidence / Novelty: OURS / PROVED + numerical regression / novelty uncertain.
- Prior-art note: Cai et al. explicitly use N=0.1,1,10,100 to compare near/far behavior and report similar behavior, but targeted text search did not reveal this homogeneity explanation.
- Next: broader CRN scaling literature audit.

### F-TLE-004: Exact weighted-cover bridge for Cai Example 3.3
- Date: 2026-09-26
- Claim: TLE gives z*=positive root of z^4-z-1=0 and c*=3.799604753596...; Cai's weighted-cover optimum satisfies w*=z*^-3=0.549700477902..., giving the same algebraic equation and threshold.
- Provenance / Evidence / Novelty: OURS derivation / PROVED for example / general duality prior art.
- Next: formulate support-structured primal-dual certificate-recovery theorem; novelty must exceed generic AGE duality.


### F-TLE-005: Lean formal verification of global eliminated-variable iff
- Date: 2026-09-26
- Claim: for A,C>0, global nonnegativity of A/y+B+Cy-d for every y>0 is equivalent to nonnegativity of B+2*sqrt(A*C)-d.
- Provenance / Evidence / Novelty: OURS formalization / FORMALLY VERIFIED / elementary theorem, no standalone novelty.
- Verification: Lean 4.24 + Mathlib GitHub Actions run 36254355722 success; PR #3 merged as b6eba8721a1c64c070fe0a9f92d2283e32ef6e5a.
- Next: formalize support-to-A/B/C construction only if it materially improves submission.


### F-LC-001: Every tree with 2..24 vertices is odd-graceful
- Date: 2026-09-26
- Project: Labeling conjectures (fork of Graceful Trees)
- Claim (precise): every tree T with 2 <= |V(T)| <= 24 has an injection f: V -> {0,...,2m-1} (m = |E|) whose edge differences are exactly {1,3,...,2m-1}. This is Gnanajothi's conjecture (1991), previously verified to 12 vertices (Barrientos; Gallian DS6 28th ed. 2025, section 3.6).
- Provenance / Evidence / Novelty: OURS / CERTIFIED / C (known conjecture, stronger verification; prior-art audit found no extension beyond 12).
- Evidence: `labeling_conjectures/experiments/EXP-001-sem-odd-verification.md`; 23,942,358 certificates in total for n = 2..23 (14,828,074 at n = 23); chunk SHA-256s in `EXP-001/chunks/`.
- Counterexample attempts: exhaustive over all trees in range; no FAIL/NONE.
- Independent verification: the Rust checker (`shared/verification/tree_label_checker`, written from PROBLEM.md alone) passes for every n; each labeling is valid, trees are pairwise non-isomorphic by a lossless canonical key, and the count equals Otter t(n). Red-team review found no blocking issue.
- Prior-art status: `labeling_conjectures/PRIOR_ART.md`. Caveat: Brinkmann et al. (DMTCS 2012) alpha-deficit data plus "alpha implies odd-graceful" already implied the claim for all but ~1.5e5 trees in this range; unstated in the literature and not a certificate.
- Formal-proof status: none (computational certificate).
- Confidence: 0.999 - certificate-checked by independent code; remaining risk is a shared misreading of the definition (checked against Gallian and Barrientos).
- Reproducibility (2026-09-26, EXP-003): all chunks regenerated from scratch with SHA-256 match; checker PASS. The 2,910 alpha-deficitary trees with 13 <= n <= 18 (the trees not covered by the published bound or Brinkmann's data) have explicit certificates.
- n = 24 (2026-09-27): 39,299,897 certificates, 32 chunks, same phase-1 binary; Rust checker PASS (count = t(24)). Chunk JSONs in `EXP-001/chunks/odd_n24_*`, report `EXP-001/checker_reports/odd_n24.json`.
- Next experiment: n = 25 (about 2.7x the n = 24 cost), 26 (phase 2).

### F-LC-002: Every tree with 2..23 vertices is super edge-magic
- Date: 2026-09-26
- Project: Labeling conjectures
- Claim (precise): every tree T with 2 <= |V(T)| <= 23 has a bijection f: V -> {1,...,n} whose m edge sums are m consecutive integers. By Figueroa-Centeno-Ichishima-Muntaner-Batle (Discrete Math. 231, 2001, Lemma 1) this is super edge-magic. The conjecture is Enomoto-Llado-Nakamigawa-Ringel (1998), previously verified to 17 vertices (Lee-Shan 2002 talk; Gallian 2025 section 5.2; arXiv:2211.04029).
- Provenance / Evidence / Novelty: OURS / CERTIFIED / C.
- Evidence: EXP-001; 23,942,358 certificates for n = 2..23 (14,828,074 at n = 23).
- Counterexample attempts: exhaustive over all trees in range; no FAIL/NONE.
- Independent verification: as F-LC-001.
- Prior-art status: as F-LC-001 (Brinkmann alpha-deficit caveat applies via "alpha implies super edge-magic" for trees).
- Formal-proof status: none.
- Confidence: 0.999.
- Reproducibility (2026-09-26, EXP-003): all chunks regenerated from scratch with SHA-256 match; checker PASS. The 1,251 alpha-deficitary trees at n = 18 (the only trees at n = 18 not covered by Lee-Shan or Brinkmann's data) have explicit certificates.
- n = 23 (2026-09-27): 14,828,074 certificates, 32 chunks, same phase-1 binary bf200a4a...; Rust checker PASS (count = t(23)). Chunk JSONs `EXP-001/chunks/sem_n23_*`, report `EXP-001/checker_reports/sem_n23.json`.
- Next experiment: n = 24 (about 2.6x the n = 23 cost, ~24 CPU-hours).

### F-LC-003: Every unicyclic graph with <= 18 vertices other than a cycle is graceful (Truszczynski's conjecture to n = 18)
- Date: 2026-09-26 (observed); certified 2026-09-27 (EXP-004 to n = 17; EXP-005 to n = 18; cross-check at n = 18 at merge).
- Project: Labeling conjectures
- Claim (precise): every connected unicyclic graph G with 3 <= |V(G)| <= 18 and G not a cycle has a graceful labeling. With Rosa's theorem (C_n graceful iff n = 0, 3 mod 4), Truszczynski's conjecture (1984) holds for n <= 18. That is 3,861,222 graphs (U(18) = 2,497,405).
- Provenance / Evidence / Novelty: OURS / CERTIFIED / B-C. The prior exhaustive bound is n <= 9 (Doma, McMaster M.S. thesis 1991, via Arumugam-Bagga 2011; found in the 2026-09-27 merge run, which corrects the earlier 'no bound' statement). OEIS A308549 implies n <= 10. The 2020 AKCE survey is UNVERIFIED.
- Evidence: two pipelines, run independently by two parallel sessions.
  - EXP-004: `labeling_conjectures/experiments/EXP-004-unicyclic-truszczynski.md`, n <= 18. Fallback labelings are in `EXP-004/fallback/`. The Python checker `shared/verification/unicyclic_checker.py` (complete dihedral/AHU invariant, U(n) by Polya counting) passes.
  - EXP-005: `labeling_conjectures/experiments/EXP-005-unicyclic.md`, n <= 18. The Rust checker `shared/verification/unicyclic_checker/` (canonical form, U(n) by Burnside) passes.
  - The two checkers share no code. At n = 18 (merge run, 2026-09-27), the EXP-004 streams (8,776 CP-SAT fallbacks) pass both the Python and the Rust checker (`EXP-004/rust_cross_check/`).
- Reproducibility: `labeling_conjectures/src/regenerate_exp004.sh`. The stream hashes reproduced on a re-run.
- Confidence: 0.999.
- Next experiment: n = 19 (7,093,751 graphs, about 10 core-hours). Also a MathSciNet/zbMATH check of the 2020 survey.
- Extension (2026-09-27, scheduled run): n = 19 certified. EXP-005 covers 7,093,751 graphs = U(19), with 72,561 CP-SAT fallbacks. The Rust and Python checkers both PASS (`EXP-005/checker_reports/n19.json`, `n19_python.json`). The claim now reads n <= 19.
- Reproduction (2026-09-27, second scheduled run in a separate container, binary 5739c6b7 = the n <= 18 build): all 64 n = 19 stream SHA-256s and fail counts equal the committed ones. CP-SAT fallbacks were recomputed independently, and the Rust and Python checkers both pass on them (see EXP-005 doc).
- Third run (2026-09-27, later scheduled run; EXP-004 driver, 96 chunks, same labeler binary 5739c6b7): 7,093,751 graphs = U(19), 72,425 DFS give-ups all labelled by CP-SAT. The Python and Rust checkers both PASS (`EXP-004/checker_results.jsonl`, `EXP-004/rust_cross_check/n19_exp004_streams.json`). Prior-art: the 2020 AKCE survey is Zbl 1477.05159. Its zbMATH review and its OpenAlex abstract mention no computer verification, and a zbMATH search for 'graceful unicyclic' (71 records) found no exhaustive bound. The full text is still UNVERIFIED (see PRIOR_ART.md).

### 2026-09-27 scheduled run: alpha-deficitary trees at n = 19 (two independent runs)
- There are 2,080 trees with no alpha-labeling at n = 19, which matches Brinkmann et al. 2012.
- Two runs with different seeds found the same set of 2,080 trees (EXP-003 on main; EXP-006, from PR #11).
- Each tree has an odd-graceful and a super edge-magic labeling in both certificate files, `EXP-003/deficitary/n19.tsv` and `n19_run2.tsv`. Both files were re-validated at merge: 0 bad.
- A paper draft and an expert-review packet are written. Gate decision: EXPERT_REVIEW_READY for the computational claims.
