# Cross-repository publication triage pointer — 2026-09-26

The authoritative cross-repository triage is maintained in:
JaredVogler2/Agentic_maths: research/CROSS_REPO_PUBLICATION_TRIAGE_2026-09-26.md

Agentic_solvers decisions:
- MAYBE: general TLE support-guided preprocessing/certification pipeline.
- EXPERT_REVIEW_READY (2026-09-27): certified super-edge-magic (n<=22) / odd-graceful (n<=23) tree verification; all chunks regenerated and re-checked; see labeling_conjectures/PUBLICATION_GATE_2026-09-27_UPDATE.md. Remaining: MathSciNet/zbMATH audit and expert review. (Unicyclic part not included.)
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


## Update 2026-10-02 (later scheduled run)
- Agentic_maths PR #116 settles both open entries of the P05 least-length table, using a parity cut. In an IRDCS
  of [1, n], the number of classes with an odd number of points is ≡ n (mod 2). Together with weak LP duality this
  gives exact certificates that exclude n = 122 for M = 32 and n = 153 for M = 40. So **L(32) = 123** (cover from
  Agentic_maths PR #113) and **L(40) = 154** (new cover, found by the parity-leaf branch and bound in 22 s).
  - The table is exact for every 10 ≤ M ≤ 70 (merged to Agentic_maths `main` as PR #116). 4M − L(M) rises from 3 to
    10, and L(70)/70 = 3.857, consistent with the conjectured limit 3.8717.
  - Every integrality gap found so far, (M, n) = (17, 64), (32, 122), (40, 153), (64, 246), is closed by the
    parity cut. This gives a new conjecture: L(M) equals the threshold of the parity-strengthened LP.
  - Independent checks: two exact certificate checkers; the Python, C and Rust cover verifiers.
  - Write-up: Agentic_maths `research/P05_PARITY_CUT_2026-10-02.md`. The side package stays
    `EXPERT_REVIEW_READY`; for the expert, the table is now complete up to M = 40.
- Agentic_maths PR #113 (another session's M = 32 / M = 40 work) is merged into `main` through PR #116. Its DRAT attempt at (40, 153) is no
  longer needed for the table.
- Agentic_solvers packages: no change this run. The tree-labelling package is still `EXPERT_REVIEW_READY`, and
  expert question 4 (the 2020 AKCE survey full text) is still open.

## Update 2026-10-02 (scheduled run)
- The Agentic_maths P05 least-length side package now has an exact table for every 10 ≤ M ≤ 65.
  - PR #116 (merged) introduced a parity cut: the number of odd-size classes of an IRDCS of [1, n] is ≡ n mod 2. It
    closes every integrality gap seen so far: (M, n) = (17, 64), (32, 122), (40, 153) and (64, 246). Together with
    the PR #113 covers (lengths 123 and 124 at M = 32; length 154 at M = 40, found by HiGHS), this gives L(32) = 123
    and L(40) = 154.
  - PR #117 adds L(58) = 223, L(59) = 227, L(60) = 231 and L(65) = 250. Each cover is accepted by three verifiers,
    and the lower bounds are exact parity certificates that are independently re-checked.
  - In every case L(M) equals the parity threshold (Conjecture D′).
  - See Agentic_maths `research/P05_PARITY_CUT_2026-10-02.md`.
- Agentic_solvers packages are unchanged this run. The tree-labelling package is still `EXPERT_REVIEW_READY`, and its
  open gate (expert question 4, the 2020 AKCE survey) still needs a human with journal access.

## Update 2026-10-02 (consolidating scheduled run)
- Three parallel sessions had left open PRs in each repo. This run merged them.
  - **Agentic_maths:** PR #121 merges #118, #119 and #120.
  - **Agentic_solvers:** this PR records #28, #29 and #31 as superseded. Their notes were partly stale: "exact to 70" before that was true, and "M = 41..52 open" after it had been closed. This section replaces them.
- The P05 least-length table is exact for every **10 ≤ M ≤ 70**:
  - new values L(68) = 262, L(69) = 266, L(70) = 270, each equal to the parity threshold (Conjecture D′ holds throughout);
  - 4M − L(M) = 10 for 65 ≤ M ≤ 70;
  - L(70)/70 = 3.857, still below the conjectured limit (6 + 3√10)/4 ≈ 3.8717.
- **Second, independent certification of the integrality gaps.** LP-probing proofs that do not use the parity lemma exclude (n, M) = (64, 17), (122, 32) and (153, 40). Each proof is accepted by a Python checker and a C + GMP checker.
- **Re-checked from scratch in this run:**
  - 158 covers: repo verifiers plus a new definition checker;
  - the 3 probing proofs (Python checker);
  - the M = 68..70 lower bounds (exact LP duality).
- The side package stays `EXPERT_REVIEW_READY`. Nothing in it changes what the expert is asked to review, except that the table now reaches M = 70.
- Agentic_solvers packages: no change. The tree-labelling package is still `EXPERT_REVIEW_READY`. Expert question 4 (the 2020 AKCE survey full text) still needs a human with journal access.

## Update 2026-10-02 (afternoon scheduled run)
- **Agentic_maths:**
  - re-verified and merged PR #121 (the consolidation) and closed #118, #119 and #120 as superseded;
  - merged #122 (docs only): LP probing does **not** close the fourth gap (64, 246), so L(64) rests on the parity certificate alone (two checkers). An independent second proof of that gap is still wanted;
  - opened PR #123.
- **PR #123: the P05 least-length table is exact for every 10 ≤ M ≤ 77.**
  - L(71..77) = 273, 277, 281, 285, 289, 293, 297. This is 4M − 11 throughout, each value at the parity threshold, and there are no new gaps.
  - The covers are accepted by the Python, C and Rust verifiers and by a from-scratch checker.
  - The lower bounds were independently re-checked by exact LP duality (51 instances).
- The side package stays `EXPERT_REVIEW_READY`; only the table length changes.
- Agentic_solvers packages: no change. The tree-labelling package is still `EXPERT_REVIEW_READY`, and expert question 4 still needs journal access.

## Update 2026-10-02 (evening scheduled run)
- **Agentic_maths PR #124: the P05 least-length table is exact for every 10 ≤ M ≤ 85.**
  - L(78..85) = 301, 305, 308, 312, 316, 320, 324, 328, each at the parity threshold. The offset 4M − L(M) rises to 12 for 80 ≤ M ≤ 85.
  - **A fifth integrality gap at (79, 304):** the plain LP is feasible there, and only the parity cut excludes it. It is the first gap since M = 64. Like (64, 246), it rests on the parity certificate alone (two independent checkers). LP probing did not finish within about 95 CPU-minutes.
  - The covers are accepted by the Python, C and Rust verifiers and a from-scratch checker. The lower bounds were re-checked by exact LP duality (60 instances).
- The side package stays `EXPERT_REVIEW_READY`. The expert questions are unchanged, apart from the extra gap and the longer table.
- Agentic_solvers packages: no change. The tree-labelling package is still `EXPERT_REVIEW_READY`, and expert question 4 still needs journal access.

## Update 2026-10-02 (night scheduled run)
- **Agentic_maths PR #125 (merged): the P05 least-length table is exact for every 10 ≤ M ≤ 89.**
  - L(86..89) = 332, 335, 339, 343, each at the parity threshold. There are no new integrality gaps.
  - 4M − L(M) is 12 at M = 86 and 13 for 87 ≤ M ≤ 89.
  - The covers are accepted by the Python, C and Rust verifiers and a from-scratch checker.
  - The lower bounds were re-checked by exact LP duality (29 instances).
- The side package stays `EXPERT_REVIEW_READY`; only the table length changes.
- Agentic_solvers packages: no change. The tree-labelling package is still `EXPERT_REVIEW_READY`.
  - Expert question 4 is still blocked.
  - OpenAlex and Semantic Scholar list the 2020 AKCE survey as gold OA (CC BY), but the publisher PDF and HTML both return HTTP 403 from this environment, and no repository copy was found (DOAJ lists only metadata).
  - A human can likely open https://doi.org/10.1080/09728600.2020.1832853 directly in a browser.

## Update 2026-10-02 (late scheduled run)
- **Agentic_maths PR #126: the P05 least-length table is exact for every 10 ≤ M ≤ 95.**
  - L(90..95) = 347, 351, 355, 359, 363, 366, each at the parity threshold. The offset 4M − L(M) is 13 for 87 ≤ M ≤ 94 and 14 at M = 95.
  - **A sixth integrality gap at (94, 362):** the parity bounds force S = 27 (odd) while n is even. Two independent checkers accept it. The gaps are at M = 17, 32, 40, 64, 79, 94. A side observation: 64, 79, 94 are 15 apart, so M = 109 is a cheap test.
  - This run also reproduced L(86..89) independently of PR #125, with identical covers.
- The side package stays `EXPERT_REVIEW_READY`. The expert questions are unchanged, apart from the extra gap and the longer table.
- Agentic_solvers packages: no change.

## Update 2026-10-02 (scheduled run, about 17:20 UTC)
- Agentic_maths PR #126 (L(90..95), sixth parity gap (94, 362)) was merged by its own session.
- Agentic_maths PR #127 adds exploratory work, with nothing claimed, on MPS open problem (1): can the minimum modulus
  of an IRDCS be arbitrarily large?
  - Bounded class size is enough.
  - No IRDCS of length 4 ≤ n ≤ 160 consists only of residue-0 or residue-(n+1) classes (CP-SAT).
  - Proposed proof route: an explicit skeleton plus a rainbow perfect matching (Erdős–Spencer, lopsided LLL).
  - See Agentic_maths `research/P05_MPS1_EXPLORATION_2026-10-02.md`. Labels are `EXPERIMENTAL` and `PROPOSAL`.
    This does not change any review package.
- Agentic_solvers packages: no change this run.

## Update 2026-10-02 (evening scheduled run)
- Agentic_maths (branch `claude/admiring-einstein-655x4p`): further exploratory work on MPS open problem (1), with
  nothing claimed.
  - An IRDCS whose classes all have 2 or 3 points has minimum modulus ≥ (n + 1)/4. Such covers exist for every
    65 ≤ n ≤ 202 (explicit, verified covers) and for no n ≤ 64 with n ≡ 0 (mod 4) (CP-SAT, plus an exhaustive C
    search for n ≤ 35).
  - Conjecture C23: they exist for every n ≥ 65. This would answer MPS (1) positively at the near-optimal rate
    (n + 1)/4; Theorem LB caps the rate at 31/120.
  - Elementary Lemma P: no IRDCS consists only of 2-point classes.
  - Searches for an explicit linear family were negative. See Agentic_maths
    `research/P05_MPS1_EXPLORATION_2026-10-02.md` §5. Labels: `EXPERIMENTAL`, `CONJECTURE`.
- No review package changes in either repository. Agentic_solvers packages: no change this run.

## Update 2026-10-02 (late-night scheduled run; P03)
- **Agentic_maths P03 (Earth–Moon, n = 19 programme): leaf 16 has no counterexample.** This is conditional on the
  reduction chain: the unrefereed n ≤ 18 claim, the t = 12/15 `PROOF_DRAFT`s, and Szeider's α ≤ 2 result.
  - A five-line lemma gives α(J) ≤ 3.
  - Every J − T is then one of 1,522 + 42 explicit 15-vertex bases. Neither the 1,522 nor the 42 can be extended
    back to J: exact attachment SAT finds 0 solutions.
  - The 42 come from 500,000 12-vertex cores R. SMS and geng plus a C filter (5.4 × 10^9 graphs) give the same set of
    cores.
  - An independent referee re-implemented every finite step and found no blocking issue.
  - **Leaf 11 (K6 ∨ C5) is the only open leaf before N10 ≥ 20**, which would be a new lower bound on the order of a
    10-chromatic biplanar graph. Not yet expert-review ready, because leaf 11 is open.
  - See Agentic_maths `research/P03_LEAF16_ALPHA3_2026-10-02.md` and `research/P03_LEAF16_REFEREE_2026-10-02.md`.
- **Decision:** P03 moves from MAYBE to **active, high priority**. The next run should attack leaf 11 with the
  exact-clause method that closed leaf 16; the plan is at the end of the leaf-16 note.
- **Tree labelling (expert question 4):** a fourth retrieval attempt failed (`labeling_conjectures/PRIOR_ART.md`).
  Semantic Scholar marks the 2020 AKCE survey as Gold open access (CC BY), but every route from this container is
  blocked by Cloudflare. A human with a browser can download it directly.
- **Process:** Agentic_maths `main` now has the daily discovery program brief (#129) and the per-opportunity folder
  convention (#130). This run did not do the bootstrap, so as not to collide with a session that may be running it.
  The P03 work stays in `research/` and `results/P03/`, and the bootstrap should register a P03 opportunity folder
  that points there.

## Update 2026-10-02 (late scheduled run, session_01QqUN5gzN9GHQqX4A4FHaJ3)
- **Agentic_maths PR #131: candidate answer to MPS open problem (1).**
  - Theorem M: for every t ≥ 5 with gcd(t, 6) = 1 there is an explicit IRDCS of [1, 45t]. Its classes have 2 or 3
    points and its moduli are exactly [12t − h, 31t + h], where h = (t − 1)/2. So the minimum modulus of an IRDCS can be
    arbitrarily large (n/min < 3.913; the proven limit is ≈ 3.871).
  - Labels: `PROOF_DRAFT` + `VERIFIED_FINITE_RESULT`. It was checked for every admissible t ≤ 999, three verifiers
    accept 76 certificates, and an agent red-team found no error.
  - Next: a novelty citation search, Lean, and expert review. The hub opportunity folder is `PS-L055`.
- Agentic_solvers packages: no change. The tree-labelling package is still `EXPERT_REVIEW_READY`; expert question 4
  still needs journal access (the AKCE survey returns 403).

## Update 2026-10-02 (late scheduled run, session 01Eohwq9)
- **Agentic_maths Theorem M (MPS open problem (1)) was re-checked by a third literal checker** (`results/P05/large_minmod/blowup/indep_check_theorem_M.py`). It covers all 134 admissible t ≤ 399 and t = 1001, 2003, with moduli exactly [12t − h, 31t + h]. It checks the generator's output, not the proof. Status unchanged: candidate, waiting on human expert review and the novelty audit.
- This session independently tried the same blow-up route with a different gadget library and no run absorber. The design LP is feasible from T = 72, but no integral design was found, so that attempt is superseded by Theorem M. It is recorded in Agentic_maths `research/P05_MPS_Q1_BLOWUP_2026-10-02.md`.
