# Agentic Science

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
