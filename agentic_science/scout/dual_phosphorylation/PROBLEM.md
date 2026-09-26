# S03 — Dual-phosphorylation monostationarity

Cai, Himmelmann & Ostermann (2024/2025) state that determining exactly which rate constants yield mono- versus multistationarity remains open. Their analysis reduces the unresolved portion to nonnegativity of a polynomial on the positive orthant and improves sufficient conditions using SONC decompositions.

Primary: https://doi.org/10.1007/s10910-024-01687-5

## Sharpened target
The paper says most of the monostationarity region is characterized, with a remaining hexagonal face H not fully classified. This is a much better target than generic CRN enumeration.

1. Reconstruct the polynomial p_(eta,H) from the paper exactly.
2. Reproduce all 16 pure covers in Theorem 3.1.
3. Reproduce Theorem 3.2 sufficient region numerically/symbolically.
4. Search the gap between certified sufficient conditions and sampled true nonnegativity.
5. Generate candidate weighted covers or inequalities.
6. Adversarially search for positive-orthant counterexamples.
7. Promote only exact symbolic/certified improvements.

This lane is promoted because it has a precise unresolved parameter-space boundary and direct biological meaning.
