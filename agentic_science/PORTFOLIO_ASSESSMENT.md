# Portfolio assessment — reconnaissance 0

Date: 2026-09-26

This is a dated reconnaissance record, not a novelty claim. Current-status claims must be rechecked against primary literature before publication.

## Priority order

1. **Graph reconstruction** — highest initial allocation. Crisp finite objects, exact isomorphism tests, certificates, structural reductions, and independent implementations are practical.
2. **Graceful trees** — excellent solver/certificate fit. Important distinction: recent n=36 work located in reconnaissance is a structured non-exhaustive corpus, not an exhaustive closure of order 36. The public literature contains historical reports beyond the reproducible published frontier; these must not be conflated.
3. **Chemical reaction networks** — highest science/application upside. Small-network classifications provide reproducible baselines; topology-to-multistationarity remains incomplete in general.
4. **Hadwiger–Nelson** — exact finite witnesses make certification attractive, but a major bound improvement is likely computationally difficult.
5. **Three-body dynamics** — scientifically rich but numerical discoveries require unusually strong controls against integration artifacts and prior statistical theory.

## Gate 0: verified unresolved remainder

### Graph reconstruction
Target: determine whether every finite simple graph with at least three vertices is determined up to isomorphism by its vertex-deleted deck. A 2026 reduction paper still treats the general conjecture as unresolved. Initial route: reproduce small-order deck uniqueness, then mine near-collisions/hard families rather than merely extend brute force.

### Graceful trees
Target: every tree admits a graceful labeling. Recent public records still treat the universal conjecture as open. Initial route: build two independent exact solvers, reproduce small orders, measure hard-instance structure, and search for labeling-preserving transformations.

### Reaction networks
Target: structural criteria for capacity for multiple positive steady states under mass-action kinetics, initially on tightly bounded network classes. Published work completely classifies selected small classes, while no complete general characterization is known. Initial route: reproduce a published small-class classification before enumerating the next bounded class.

### Three-body dynamics
Target: not a deterministic closed-form “solution,” but testable structure in chaotic non-hierarchical encounters. Stone & Leigh (2019) give statistical outcome distributions under an ergodic treatment with agreement restricted to resonant encounters. Initial route: reproduce a narrow published distribution, then study structured residuals and failure regions.

### Hadwiger–Nelson
Target: exact chromatic number of the plane. Current checked status is 5 <= chi(R^2) <= 7. Initial route: reproduce exact coloring/non-coloring certificates on known finite unit-distance subgraphs, then mutate constructions with exact-coordinate validation.

## Allocation for epoch 1

- Graph reconstruction: 30%
- Graceful trees: 25%
- Reaction networks: 20%
- Hadwiger–Nelson: 15%
- Three-body: 10%

Allocation changes only from recorded evidence: reproduction success, falsifiable conjectures generated, certificate quality, and plausible publication-sized intermediate results.

## Immediate experiments

- GR-001: canonical vertex-deck implementation + independent verifier; enumerate small graphs and confirm no deck collision in covered range.
- GT-001: CP-SAT graceful-label solver + independent SAT/backtracking verifier; benchmark all nonisomorphic trees through a tractable baseline.
- CRN-001: encode fully open one-nonflow-reaction class and reproduce the published arithmetic multistationarity characterization on bounded stoichiometries.
- HN-001: exact/rational-algebraic representation and k-colorability certificate pipeline on known small unit-distance graphs.
- TB-001: reproducible three-body integration harness with energy/angular-momentum error budgets and cross-integrator checks before any discovery search.

## Publication discipline

No result enters a paper as novel until (1) adversarial search, (2) independent implementation, (3) second terminology-expanded prior-art search, and (4) a certificate/proof or explicitly stated numerical scope are complete.
