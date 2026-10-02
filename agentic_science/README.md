# Agentic Science

> Superseded 2026-10-02 for scheduled runs. The governing brief is `prompts/DAILY_DISCOVERY_PROGRAM.md` in
> JaredVogler2/Agentic_maths; resume from `publication_scout/MASTER_STATUS.md` there. New work on these projects goes
> to `publication_scout/opportunities/<PS-Lnnn>_<slug>/` (brief §15.1). Material here is referenced in place through
> `canonical_paths` and is never moved when CI or Lean builds depend on it. This file is not a resume point.

An autonomous computational-mathematics research program, run from the brief in [`../Prompt-0`](../Prompt-0).

The aim is correct, independently verifiable, publishable results — restricted theorems, new families, record constructions, certified classifications — not claims to have solved the famous parent problems.

## Layout

| Path | Contents |
|---|---|
| `RESEARCH_LEDGER.md` | Every significant finding, its evidence and status. The source of truth. |
| `PORTFOLIO_ASSESSMENT.md` | Reconnaissance across the five programs and the ranking of targets. |
| `ENVIRONMENT.md` | Hardware and pinned tool versions. |
| `shared/utilities/setup_env.sh` | Rebuilds the toolchain. |
| `shared/verification/` | Independent checkers shared across projects. |
| `<project>/` | `PROBLEM.md`, `PRIOR_ART.md`, `REPRODUCTION.md`, `CONJECTURES.md`, `experiments/`, `proofs/`. |

## Rules that apply everywhere

- Literature claims carry a URL retrieved during the work; anything recalled from memory is marked **UNVERIFIED**.
- Numerical evidence is never reported as proof. Findings record provenance, evidence level and novelty separately (see the ledger).
- Every computational claim has a second implementation written without reading the first, and a certificate where one exists.
- Failed experiments are kept.


## Current status — 2026-09-26

Reconnaissance and research infrastructure are complete for all five initial programs.

- Graph Reconstruction: prior-art frontier recorded; GR-001 exact atlas baseline completed; independent deck predicate added. Discovery effort redirected away from already-covered n<=13 census toward structural ambiguity and reductions.
- Graceful Trees: published n<=35 frontier recorded; exact baseline solver and independent certificate predicate added. Next: census/hardness mining.
- Reaction Networks: small-network and one-nonflow-reaction prior art recorded. Next: theorem-as-oracle reproduction followed by the minimally richer undecided class.
- Three Body: Stone–Leigh statistical baseline recorded. Next: controlled reproduction and residual/failure-region analysis.
- Hadwiger–Nelson: exact-certificate requirements and lower-bound prior art recorded. Next: SAT/certificate round trip on benchmark unit-distance graphs.

See `NEXT_EXPERIMENTS.md` for the precise continuation queue and `RESEARCH_LEDGER.md` for claims/evidence.

**No novel theorem or scientific law is claimed at this checkpoint.** The project is now past problem selection and into reproducible experiment execution.
