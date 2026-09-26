# DP-001 — weighted-cover reproduction and search protocol

Date: 2026-09-26.

The Cai–Himmelmann–Ostermann paper explicitly states that pure covers do not capture the full nonnegativity region and that finding an optimal weighted cover completely determining the monostationarity region was computationally infeasible. Their future-work recommendation is an in-depth investigation of weighted covers.

Primary source: https://doi.org/10.1007/s10910-024-01687-5
Released code cited by the paper: https://github.com/matthiashimmelmann/CRNHexagon

## Gate A — exact reproduction
1. Obtain Eq. (8) and support coordinates directly from the paper/source package.
2. Reconstruct the hexagonal support H and negative interior point m.
3. Enumerate every simplex containing m in relative interior using exact rational arithmetic.
4. Enumerate set partitions of H\{m} into valid simplices.
5. Assert exactly 16 pure covers, matching Theorem 3.1 up to relabeling.
6. Reproduce the reported dominance behavior of CC(10), CC(12), CC(15), and the published sufficient conditions before searching anything new.

## Gate B — weighted-cover optimization
Represent each admissible circuit j with coefficient-allocation variables w_(alpha,j)>=0 satisfying, for each positive support point alpha,
sum_j w_(alpha,j)=1 over circuits using alpha.
The weighted circuit-number objective/certificate is then evaluated exactly or with certified interval bounds.

Search methods:
- convex/geometric programming where the fixed-eta problem permits it;
- global optimization over weights for sampled eta;
- identify recurring active-set patterns;
- cluster optimal weight supports into symbolic candidate families;
- derive exact inequalities for those families.

## Gate C — adversarial validation
For every candidate improvement:
- compare against union of all 16 pure covers;
- optimize from many starts;
- interval-check positivity/nonnegativity;
- search positive-orthant counterexamples;
- verify with an implementation that does not share the optimizer;
- literature-search the resulting inequality/decomposition.

## Desired publishable result
A strictly larger certified monostationarity region, a provably optimal weighted-cover family on a nontrivial parameter subregion, or a structural theorem reducing weighted-cover optimization.
