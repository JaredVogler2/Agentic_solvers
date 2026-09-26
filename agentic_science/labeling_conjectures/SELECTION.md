# Why this branch was chosen (26 Sep 2026)

This records how the tree-labeling branch was selected by the session that runs it. The program-wide portfolio is `../PORTFOLIO_ASSESSMENT.md` on `main`, maintained separately.

## How the reconnaissance was done

The first attempt was a 22-agent workflow: two literature sweeps per program, then vetting and ranking. It failed. On this 4-core machine only two agents run at once, and those two used up the account's usage allowance in about 35 minutes; every later agent failed on start. No results were produced.

The second attempt was lean:
- targeted searches by the coordinating agent;
- the full text of Gallian's *Dynamic Survey of Graph Labeling*, 28th ed. (30 Oct 2025);
- one capped prior-art audit agent (≤ 15 web calls), whose result is in `PRIOR_ART.md`.

Frontier facts below were retrieved in this session unless marked UNVERIFIED.

## Frontier by program

| Program | Strongest established result (KNOWN) | Why we are not attacking the parent problem now |
|---|---|---|
| 1. Graph reconstruction | All graphs ≤ 13 vertices reconstructible; also tournaments ≤ 13, digraphs ≤ 9, posets ≤ 13 (McKay, *Australas. J. Combin.* 83 (2022), arXiv:2102.01942). | The next size, 14 vertices, has ≈ 2.9 × 10¹⁹ graphs versus 5.05 × 10¹³ at 13 (our count). Exhaustive extension is out of reach; only restricted classes remain. |
| 2. Graceful trees | All trees ≤ 35 vertices graceful (Fang, arXiv:1003.3045); unpublished claim to 39. Ringel's (weaker) conjecture proved for large n (Montgomery–Pokrovskiy–Sudakov, arXiv:2001.02665). | Trees on 36 vertices: ≈ 6.2 × 10¹². Beyond one machine. |
| 3. Reaction networks | Smallest bimolecular mass-action networks with Andronov–Hopf bifurcation need ≥ 3 species and ≥ 4 irreversible reactions; 86 minimal networks (Banaji & Boros, *Nonlinearity* 36 (2023)). | Small-network enumeration is well covered. Certified NO labels need real quantifier elimination; we have no Maple/Mathematica. |
| 4. Three-body | Statistical theories: Stone & Leigh (*Nature* 2019), flux-based (Kol, *CMDA* 2021), Lévy-flight lifetimes (Manwadkar–Trani–Leigh, *MNRAS* 497, 2020). | Empirical and compute-heavy. Results are distributional, and a publishable result needs large ensembles across integrators. |
| 5. Hadwiger–Nelson | 5 ≤ χ ≤ 7. Smallest known 5-chromatic unit-distance graph: 509 vertices (Parts 2020). Moser-spindle-free 5-chromatic graph on 2131 vertices (arXiv:2608.04542, Aug 2026). Density of unit-distance-avoiding sets < 1/4 (Ambrus et al., *Math. Programming* 2024). | Record-breaking constructions are heavily contested; the probability of beating 509 in a session is low. |

## Chosen branch: tree-labeling conjectures (a fork of program 2)

Gallian's survey shows three conjectures, close relatives of the graceful tree conjecture, whose verification bounds are far below what this machine can reach:

| Conjecture | Verified to (KNOWN) | Reachable here (estimate) |
|---|---|---|
| Every tree is super edge-magic (Enomoto et al. 1998) | 17 vertices (Lee & Shan, 2002 talk) | 23–24 vertices |
| Every tree is odd-graceful (Gnanajothi 1991) | 12 vertices (Barrientos) | 25–26 vertices |
| Every unicyclic graph except C_n, n ≡ 1, 2 (mod 4), is graceful (Truszczyński 1984) | no bound reported | 17–18 vertices |

Why this branch ranks first:
- **Probability of a correct result is high.** The searches already exceed both published bounds (see `../RESEARCH_LEDGER.md`).
- **Every claim is certifiable.** Each labeling is a certificate. An independent checker re-verifies it and recomputes the tree count from Otter's formula.
- **Novelty risk is low.** Both bounds were verified current: Gallian, Oct 2025, plus the prior-art audit, which found no later extension. One caveat is recorded in `PRIOR_ART.md`: Brinkmann et al.'s α-deficit data already imply both conjectures for all but about 1.5 × 10⁵ trees up to 26 vertices, but nobody has stated that, and it is not a certificate.
- **Counterexample upside.** A tree with no labeling would refute a published conjecture.
- **Minimal publishable unit.** A certified computational-verification paper for two or three conjectures with public certificates and checker (Paper type C in `Prompt-0` §XIV).

## Stop conditions for this branch

- Stop extending n when a size needs more than about 3 days on 4 cores.
- Stop the branch if the independent checker disagrees with any certificate until the cause is found.
- Stop if the prior-art audit is contradicted by a newer source.

## Suggested next steps for this session (after this branch)

1. Certified verification for bounded-degree trees at larger n. Brinkmann et al. leave at most 8 max-degree-3 trees ≤ 36 vertices open for super edge-magic.
2. The Hadwiger–Nelson small-graph questions, where SAT with DRAT proofs gives clean certificates.
3. Three-body, only if a specific regime with a clear gap in the statistical theories is identified.
