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

_None yet._
