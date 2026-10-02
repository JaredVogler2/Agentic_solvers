# Cross-repository publication triage pointer — 2026-09-26

The authoritative cross-repository triage is maintained in:
JaredVogler2/Agentic_maths: research/CROSS_REPO_PUBLICATION_TRIAGE_2026-09-26.md

Agentic_solvers decisions:
- MAYBE: general TLE support-guided preprocessing/certification pipeline.
- MAYBE: certified super-edge-magic / odd-graceful / unicyclic labeling verification, pending completed archived bounds and final prior-art audit.
- MAYBE: rational-distance coloring, but insufficient investigation so far for a claim.
- NO as current routes: DP-only dimensional-reduction manuscript; generic graph-reconstruction enumeration; generic graceful-tree enumeration; generic small-CRN enumeration; broad three-body numerical search; generic Hadwiger-Nelson record attack; generic Barnette search.
- Highest overall priority across both repositories is Agentic_maths P05, which currently has the shortest path to expert-review-ready publication.

## Update 2026-09-27 (scheduled run)
- Agentic_maths PR #106 (merged) adds a new P05 side package, in the opposite direction to the P05 theorem. It is
  expert-review ready:
  - every IRDCS of length n has minimum modulus ≤ ((2√10−4)/9)(n+1) + 2.16, so the least length L(M) is > 3.87·M;
  - exact least lengths for 10 ≤ M ≤ 25 show that L(M) drops below 4M − 3 from M = 18;
  - Emanuel's Conjecture 5.1 was checked for 10 ≤ M ≤ 44.
  See Agentic_maths `research/P05_MINMOD_LOWER_BOUND_2026-09-27.md`.
- Agentic_solvers packages were reviewed this run and are unchanged. The tree-labelling package (C1 ≤ 23, C2 ≤ 24,
  Truszczyński ≤ 18) remains `EXPERT_REVIEW_READY`. Its open gate is still expert question 4 in
  `labeling_conjectures/EXPERT_REVIEW_PACKET.md`: whether the 2020 AKCE survey (doi 10.1080/09728600.2020.1832853)
  reports a computer bound. This run found the survey (Pambe Biatch, Bagga, Arumugam) but could not open it:
  tandfonline, ResearchGate and Scribd all refused access (HTTP 403 or empty page).

## Update 2026-09-27 (evening scheduled run)
- Agentic_maths PR #110 (merged) extends the P05 least-length side results:
  - L(27) = 103 = 4M − 5, equal to the LP threshold;
  - L(26) ∈ {99, 100}, with a new cover of length 100.
  So L(M) equals the LP threshold for 18 ≤ M ≤ 25 and 27 ≤ M ≤ 31; M = 26 is the only open case up to 31. See
  Agentic_maths `research/P05_MINMOD_LOWER_BOUND_2026-09-27.md` §B.
- Agentic_solvers PR #18 (tree-labelling regeneration) is still open. It is superseded by what is now on `main`:
  - EXP-003 and its addendum (#19, #20) already regenerate every EXP-001 chunk twice, byte-identically;
  - `main` has since extended C1 to n = 23 and C2 to n = 24;
  - the PR's `PAPER_DRAFT.md` and status line still state the older bounds (C1 ≤ 22, C2 ≤ 23), and the PR conflicts
    with `main` in `EXP-001-sem-odd-verification.md`.
  It was not merged. Recommendation: close it, or keep only its regeneration manifest as a third independent
  regeneration record.

## Update 2026-09-27 (night scheduled run)
- Agentic_maths PR #111 (L(26) = 99, L(27) = 103, L(M) = 4M − 6 for M = 33, 35, 37, 38, 39) had merge conflicts
  after #110. It is merged through this run's branch, together with two new values, **L(34) = 130 and
  L(36) = 138**. Both equal the LP threshold (covers by `bb_progress.py`). This run also added an independent exact
  LP re-check of every lower-bound step for M = 26..40 (`audit/lp_recheck_independent.py`, 1,385 instances). The
  table is now exact for 10 ≤ M ≤ 39 except M = 32. The side package stays `EXPERT_REVIEW_READY`.
- Agentic_solvers PR #21 (evening triage note) is merged through this branch; its content duplicated the section
  above. PR #18 is unchanged and still needs the owner's decision.

## Update 2026-10-02 (scheduled run)
- Agentic_maths PR #114 adds a Lean 4 + Mathlib proof of the rational form of P05 Theorem LB:
  - statement: every IRDCS of [1, n] has a modulus m with 120m ≤ 31(n + 1) + 260, so L(M) > 3.87·M − 9.4;
  - kernel-checked, standard axioms only;
  - details in Agentic_maths `research/P05_LB_LEAN_FORMALISATION_2026-10-02.md`.
  The side package stays `EXPERT_REVIEW_READY`, with less proof left for a human to check. Agentic_maths PR #113
  (another session) is extending the least-length table: L(32) ∈ {122, 123}.
- Tree-labelling package: expert question 4 (the 2020 AKCE survey) is still open. The full text is still blocked
  (HTTP 403). The survey's reference list contains no computer-verification source (see `PRIOR_ART.md`). No other
  change.


## Update 2026-10-02 (second scheduled run)
- Agentic_maths `main` (PR #116, parity cut) settles **L(32) = 123** and **L(40) = 154**, and makes the P05
  least-length table exact for 10 ≤ M ≤ 64 (with M = 26 from the earlier run). Details are in Agentic_maths
  `research/P05_PARITY_CUT_2026-10-02.md`.
- This run (Agentic_maths PR #120) adds a **second exact certification by a different method** for the integrality
  gaps (n, M) = (122, 32), (153, 40) and (64, 17). These are LP-probing proofs, a chain of exact LP-dual class
  eliminations that does not use the parity lemma. Each proof is accepted by two independent exact checkers, one in
  Python and one in C + GMP; the C checker was written from the format specification alone.
- So every gap entry of the table now rests on two independent certificate types. The P05 side package (Theorem LB
  plus the least-length table) stays `EXPERT_REVIEW_READY`. What remains is for a human: review of the parity lemma,
  Lemma 1, and the encoding of the IRDCS definition.
- Tree-labelling package: no change. Expert question 4 (the 2020 AKCE survey) is still open.
