# Scope correction after full Feliu audit

Date: 2026-09-26

The initial audit correctly established that, for a(eta)>=0, monostationarity is equivalent to nonnegativity of the hexagonal face polynomial. However, a deeper read of Feliu et al. (2020/2022) shows that they already go further than the SONC sufficient condition:

- they state that they completely determine the kinetic parameter set enabling multistationarity;
- Section 4 gives an explicit parametrization of the boundary between mono- and multistationarity;
- their method provides a way to decide whether a given eta enables multistationarity.

Therefore DP-003 is NOT a first exact classification.

Cai–Himmelmann–Ostermann (2024/2025) subsequently focus on symbolic SONC circuit-cover conditions. They classify pure covers and state that unrestricted non-equal symbolic weighted-cover optimization is computationally infeasible in their approach. Their paper can reasonably describe the symbolic cover/inequality problem as incompletely classified even though Feliu provides a different exact boundary-parametrization decision framework.

## Correct research question
Does DP-003 provide a novel and publishably useful:
1. analytical simplification of the Feliu exact boundary;
2. one-dimensional exact decision algorithm with lower computational/symbolic complexity;
3. closed/implicit representation of the optimal weighted-SONC threshold sought by Cai et al.;
4. general theorem for three-level supports that applies beyond this CRN?

These must be demonstrated explicitly.

## Immediate comparison requirement
Reconstruct Feliu Section 4 / Theorem 4.4 boundary parametrization and algebraically map its boundary variable(s) to the DP minimizer x*. If the formulas are trivially equivalent after substitution, publication value drops sharply unless the SONC connection/generalization adds new content.

Sources:
- Feliu et al., arXiv:2001.08285 / J. Dyn. Diff. Eq. 34 (2022), 825–852.
- Cai et al., DOI 10.1007/s10910-024-01687-5.
