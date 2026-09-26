# Expert review packet — Three-Level Elimination manuscript candidate

Date: 2026-09-26
Status: PRELIMINARY packet. Autonomous work continues until checklist gates are closed.

## One-sentence candidate contribution
A support-guided preprocessing/certification method for sparse one-negative-term signomials whose translated exponent support lies on three centered rational/lattice layers: detect the layer direction exactly, eliminate one variable analytically, bound the algebraic degree of the remaining one-variable stationarity problem, and recover exact/nonnegativity certificates; demonstrated on CRN polynomials with Lean and CI verification.

## Theorems experts should check
### T1 — exact elimination
For A,C>0:
inf_{y>0} A/y+B+Cy-d = B+2sqrt(AC)-d,
attained uniquely at y=sqrt(A/C).
Lean-verified.

### T2 — global threshold equivalence
For fixed retained variables u:
forall y>0 F(u,y)>=0 iff eliminated threshold >=0.
Lean-verified.

### T3 — finite support detection
For translated rational support differences spanning rank r, every centered three-layer covector up to scale is recovered by choosing an r-element support basis, assigning values in {-1,0,1}, solving the functional, and filtering the full support. At most C(m,r)3^r systems before filtering for fixed r.
Human proof: TLE_SUPPORT_DETECTION_THEOREM.md.
Exact implementation: tle_007_rank_aware_detect.py.

### T4 — one-dimensional algebraic degree bound
For Laurent A:[aA,bA], B:[aB,bB], C:[aC,bC], stationary candidates of Q=B+2sqrt(AC) lie among roots of a denominator-cleared polynomial with exponent interval [L,U], where
L=min(aA+aC+2aB-2, 2(aA+aC-1)),
U=max(bA+bC+2bB-2, 2(bA+bC-1)),
so degree <=U-L.
DP specializes sharply to degree 12.

### T5 — iterated sufficient class
If at an elimination step A*C=D^2 within the retained finite Laurent/signomial class, the reduced objective is B+2D-d and another compatible three-layer coordinate may be eliminated. Iterate inductively.

## Prior-art collisions already found
1. Feliu et al. already completely classify dual-phosphorylation kinetic multistationarity and Theorem 4.4 already eliminates one state variable. No first-classification or first-1D-DP claim.
2. AGE/SAGE/one-negative-term exactness is prior art.
3. Optimal SONC optimization is prior art (Papp et al.).
4. Partial minimization itself is standard convex analysis.
5. Later SAGE work explicitly treats the Pantea-Koeppl-Craciun chemical-dynamics problem. That application is only a worked explicit specialization.

## Candidate novelty requiring expert judgment
- Is T3 + exact TLE preprocessing as a support-detectable algorithm already explicit in geometric-programming/SAGE presolve or Newton-polytope/lattice-width literature?
- Is T4's support-only algebraic degree/certificate bound a meaningful new result or a routine sparse-elimination corollary?
- Is the integrated T1–T5 pipeline publishably new even if each elementary ingredient has ancestors?
- Is the exact algebraic AGE certificate recovery from a degree-bounded isolated root worth stating as a theorem?
- Is the projective common-rate scaling observation for the Cai sampling design new/useful enough for a proposition?

## Reproducibility evidence
GitHub Actions on main:
- Lean 4.24 + Mathlib generalized theorem: green.
- Python/SymPy/SciPy/sageopt workflow: repeatedly green before latest detector extension.
- clean 100-instance SAGE/ECOS comparison: max relative error 5.85e-08; ~8.98x wall-time ratio.
- clean 1000-instance direct comparison: max relative error 3.99e-15; ~14.91x ratio.
- exact weighted-cover Example 3.3 bridge and Pantea symbolic factorization reproduced in CI.
- exact rational DP root-isolation certificate is committed.

## Known limitations
- ECOS is not the preferred SAGE backend; no universal speed claim.
- Feliu formula-level identity comparison is not fully symbolicized in repo.
- T5 is a sufficient closure class, not a characterization.
- current literature audit is extensive but cannot prove absence of prior art.
- second CRN is not independent evidence of broad signomial novelty because conditional SAGE has treated that problem family.

## Requested expert roles
### SAGE/SONC/signomial optimization expert
Check novelty of T3/T4 and whether exact elimination is already standard presolve; check AGE-certificate framing.

### CRNT expert
Check correctness/usefulness of DP and Pantea mappings, and whether scaling proposition/application claims are meaningful.

### computational algebra / sparse polynomial expert
Check T4 degree theorem, root-isolation pipeline, and relation to sparse resultants/A-discriminants.

### Lean reviewer
Optional: inspect theorem scope versus manuscript mathematical statements; current Lean proves T1/T2, not all of T3–T5.

## Repro commands
GitHub Actions workflows:
- .github/workflows/lean-dp.yml
- .github/workflows/dp-tle-repro.yml
Local Python entry points are under agentic_science/scout/dual_phosphorylation/experiments/.

## Submission recommendation at this checkpoint
Do not submit yet. Once the repaired rank-aware CI is green, manuscript theorem statements/bibliography are finalized, and the remaining literature audit is incorporated, the package should be suitable for expert human novelty review. Submission should follow only if experts judge T3/T4/integrated pipeline materially new.
