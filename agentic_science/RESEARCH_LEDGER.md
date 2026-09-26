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
