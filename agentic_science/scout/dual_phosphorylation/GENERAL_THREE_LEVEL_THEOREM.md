# General three-level elimination theorem

Status: theorem candidate; elementary proof; novelty audit required.

## Theorem
Let u denote arbitrary positive variables and y>0. Suppose a signomial/polynomial after division by a positive monomial can be written

F(u,y)=A(u)/y + B(u) + C(u)y - d,

where A(u)>0 and C(u)>0 on the domain and d is constant with respect to y.

Then
inf_{y>0} F(u,y)=B(u)+2 sqrt(A(u)C(u))-d,
with the unique minimizing y*(u)=sqrt(A(u)/C(u)).

Consequently
F(u,y)>=0 for every (u,y)>0
iff
d <= inf_{u>0} [B(u)+2 sqrt(A(u)C(u))].

## Support interpretation
This form arises whenever, relative to the negative exponent m, every positive support exponent differs in a selected coordinate by only -1, 0, or +1. Terms on the three levels collect into A/y, B, Cy after division by x^m.

Thus an n-variable one-negative-term nonnegativity problem with three adjacent levels in one coordinate reduces exactly to an (n-1)-variable problem.

## Iterated reduction question
If the reduced support again has a compatible three-level structure, elimination may be iterated. Determine combinatorial support conditions under which repeated exact AM-GM elimination reduces a multivariate signomial to one dimension or a closed algebraic criterion.

## Dual-phosphorylation specialization
For m=(2,1) and the ten positive projected support points, selecting the second coordinate gives exactly three levels 0,1,2, hence the A/y+B+Cy form. The remaining x problem is strictly convex in log x and has a degree-at-most-12 squared stationary equation.

## Publication value
The theorem itself is elementary. Publication value requires at least one of:
- a nontrivial support-class characterization for iterated elimination;
- complexity/certification advantage over existing SONC/SAGE methods;
- new exact results for additional CRNs/polynomial families;
- a novel bridge giving explicit optimal SONC weights from the reduced minimizer.

Do not oversell the elementary AM-GM step in isolation.
