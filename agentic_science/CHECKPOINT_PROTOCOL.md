# Checkpoint-first execution protocol

Effective: 2026-09-26

Long research turns have experienced runtime/time-out interruptions. From this checkpoint onward:

1. Commit every material finding to main before starting the next expensive computation.
2. Commit negative results and prior-art collisions, not only successes.
3. Every long experiment must have:
   - hypothesis / question,
   - executable script or exact protocol,
   - deterministic seed where applicable,
   - checkpoint/result file,
   - interpretation and claim status.
4. Update RESEARCH_LEDGER.md immediately after a claim changes status.
5. Maintain CURRENT_STATE.md as a recovery pointer containing:
   - strongest surviving publication thesis,
   - verified results,
   - killed/unsafe claims,
   - current experiment,
   - exact next actions.
6. Formal verification lives in CI; successful proof changes are merged to main immediately.
7. Never wait until the end of a long research turn to preserve work.
8. If interrupted, resume from CURRENT_STATE.md and git history rather than reconstructing from chat.

This protocol is specifically intended to make the project resilient to agent/tool execution timeouts.
