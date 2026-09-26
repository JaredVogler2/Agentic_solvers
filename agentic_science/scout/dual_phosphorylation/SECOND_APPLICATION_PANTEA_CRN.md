# Second application: Pantea-Koeppl-Craciun injectivity core

Date: 2026-09-26
Status: new application derived; novelty relative to later SAGE literature pending.

Pantea, Koeppl and Craciun (2012) study a six-species uni/bi-molecular CRN. Their Jacobian determinant has 91 positive and 2 negative terms; both negative terms share the species monomial x2*x3. Collecting x2,x3 terms gives their Eq. (23):

P(x,y)=K00+K10*x+K01*y+K20*x^2+K11*x*y+K02*y^2+K12*x*y^2
       + additional positive terms involving other species.

When K11<0 let d=-K11>0. Divide the displayed bivariate core by x*y:

core/(xy)
 = (K00/x+K10+K20*x)/y
 + K01/x
 + (K02/x+K12)*y
 - d.

Thus it is exactly centered three-level in y with
A(x)=K00/x+K10+K20*x,
B(x)=K01/x,
C(x)=K02/x+K12.

TLE gives the SHARP nonnegativity threshold for the entire displayed bivariate core:
d <= T := min_{x>0} [K01/x + 2 sqrt((K00/x+K10+K20*x)(K02/x+K12))].

Because all omitted determinant terms are positive, this is a sufficient condition for positivity of the full determinant and hence injectivity/no multiple equilibria under the hypotheses of the original paper.

## Relation to the 2012 paper
The paper constructs several separate AM-GM inequalities dominating the negative x2*x3 monomial and explicitly states that simply adding overlapping inequalities is invalid; it identifies 'optimal methods of combining such inequalities' as future work.

The TLE threshold optimally combines ALL seven displayed x2,x3 monomials at once for this bivariate core. Later AGE/SAGE theory gives generic convex machinery, so novelty must be assessed against that later literature, not only the 2012 open direction.

## Algebraic complexity
Exponent ranges:
A:[-1,1], B:[-1,-1], C:[-1,0].
The TLE stationary degree bound gives L=-6,U=0, hence degree <=6 after clearing denominators.

## Published Example 1
For k5=10 and all other listed k_i=1, the paper gives
K00=88,K10=48,K01=60,K20=2,K11=-10,K02=8,K12=4.

TLE numerical minimization gives
x*=15.8136917...,
T=42.9792113...,
while d=10.
Thus the complete displayed bivariate core dominates the negative coefficient with a large margin.

The correctly squared stationary polynomial factors as
-64 (x+2)^2 (x^4-4x^3-172x^2-98x-2156),
so the valid positive stationary root is algebraic of degree at most four in this example (the general support bound is six).

## Publication value
This is a genuine second scientific application of the support-guided elimination rule. Before claiming a new injectivity criterion, compare the resulting threshold to:
- the full AGE/relative-entropy optimum for the bivariate core;
- later SAGE treatments of this exact CRN;
- whether later papers already optimize the same seven-term core jointly.


## Later-literature collision audit — 2026-09-26
A targeted audit found that later signomial/SAGE literature explicitly returns to the Pantea-Koeppl-Craciun chemical-dynamics problem:
- Riley Murray's thesis, *Applications of convex analysis to signomial and polynomial optimization*, Section 4.3, applies conditional SAGE to a CRN problem described by Pantea, Koeppl and Craciun and frames Jacobian-determinant injectivity in signomial variables.
- Murray/Chandrasekaran/Wierman-related SAGE literature identifies the monomial-dominating posynomials of Pantea et al. as close predecessors of AGE/SAGE methods.

Therefore:
- DO NOT claim that TLE is the first modern signomial/convex treatment of the Pantea CRN;
- DO NOT use this application alone as evidence of methodological novelty;
- retain only the narrower potentially new statement: the specific seven-term bivariate core admits the explicit exact scalar threshold written above, with a degree-6 general stationary bound and quartic specialization for Example 1.
- before calling even that formula new, search Murray's thesis/papers and supplements for an equivalent closed-form elimination of this exact core.

Publication role: supporting worked example / algebraic specialization unless the narrower formula survives expert prior-art review.
