# Barnette 2026 collision audit

Checked 2026-09-26.

ProofAtlas currently records:
- conjecture remains open;
- published/source-reported exhaustive verification through at least 90 vertices;
- an active revision-40 route with bounded releases through b=8 plus selected b=9 states;
- explicit remaining tasks including a geometry-filtered b=9 orbit list and unbounded b>=10 descent;
- ProofAtlas itself states current work attachments have not been independently reproduced by it.

Source: https://www.proofatlas.ai/collaboration/barnette-conjecture/

## Decision
Do not spend compute on generic <=90-vertex Hamiltonicity verification.
Do not claim novelty for square/domino/cap/clean-ladder structures without checking this live record.

Potential contribution path:
independently reproduce one source-reported bounded frontier/certificate, then attack a specifically listed open obligation with a second implementation. This is lower priority than DP-002 because the live collaboration is already dense.
