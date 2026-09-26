# Scope upgrade — exact remaining-case criterion

Date: 2026-09-26
Status: source-grounded consequence of DP-003; novelty audit still required.

Cai–Himmelmann–Ostermann (2024/2025), summarizing Feliu et al. Proposition 2.11, explicitly state:

- if a(eta)>=0, the dual-phosphorylation system is monostationary **if and only if** the polynomial supported on the hexagonal face H is nonnegative on the positive orthant;
- homogeneity permits setting x2=1, yielding their bivariate Eq. (8);
- case 4, a(eta)>0 and b(eta)<0, is the remaining incompletely classified hexagonal case;
- their SONC covers provide sufficient certificates because a chosen cover need not capture the whole nonnegativity region.

Source: https://doi.org/10.1007/s10910-024-01687-5, especially §2.3 and Eq. (8).

DP-003 gives an exact equivalence for Eq. (8):
p_(eta,H)(x,z)>=0 for all x,z>0
iff
d <= min_{x>0} [B(x)+2 sqrt(A(x)C(x))].

Therefore, conditional only on the correctness of the elementary DP-003 derivation and the cited Feliu/Cai equivalence, DP-003 supplies a necessary-and-sufficient criterion for monostationarity in the previously unresolved case a>0,b<0.

Combined with the already classified sign cases:
1. a>=0,b>=0: monostationary;
2. a<0: multistationarity enabled;
3. a=0,b<0: existing necessary-and-sufficient condition;
4. a>0,b<0: DP-003 exact one-variable criterion.

This potentially closes the remaining classification at the level of an exact algorithmic/implicit criterion. It is not yet an explicit quantifier-free inequality solely in eta.

## Claim discipline
Until full prior-art audit and formal verification:
- say "candidate exact criterion completing the remaining case";
- do not say "first complete solution" or "novel" as fact;
- distinguish an exact decision criterion involving a unique positive minimizer/root from a closed-form semialgebraic formula.

## Paper significance
The central comparison is no longer merely "larger sufficient monostationarity region than pure covers." It is:
- 2024: selected symbolic SONC covers, sufficient conditions, unrestricted symbolic weighted optimization described as infeasible;
- DP-003: direct support-specific elimination gives exact nonnegativity, hence exact monostationarity decision in case 4, through a unique one-variable minimization / degree-12 stationary equation.
