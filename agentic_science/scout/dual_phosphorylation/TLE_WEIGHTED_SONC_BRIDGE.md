# TLE-004: exact bridge to Cai weighted-cover Example 3.3

Date: 2026-09-26
Status: PROVED for the example; generalization open.

Cai et al. consider
g(x,y)=x^4 y^2+x^2+y+1-c x^2 y
and optimize its only weighted cover. They report w*=~0.5497 and c*=~3.7996.

## TLE solution
Divide by x^2 y:
g/(x^2 y) = (1+x^-2)/y + x^-2 + x^2 y - c.

Thus A=1+x^-2, B=x^-2, C=x^2 and
Q(x)=x^-2+2 sqrt(x^2+1).

Set z=x^2>0:
Q(z)=1/z+2 sqrt(z+1).

Stationarity gives
-1/z^2 + 1/sqrt(z+1)=0,
so sqrt(z+1)=z^2 and therefore
z^4-z-1=0.

This polynomial has a unique positive root
z*=1.2207440846057476...
and
c*=Q(z*)=1/z*+2 z*^2=3.799604753596... .

## Weighted-cover solution
The published circuit-number objective simplifies to
Theta(w)=3 w^(1/3)+2 sqrt(1-w), 0<w<1.
Its stationary equation is
w^(-2/3)=(1-w)^(-1/2),
equivalently
1-w=w^(4/3).

Let r=w^(1/3). Then
r^4+r^3-1=0.
Putting z=1/r transforms this exactly into
z^4-z-1=0.

Hence
w*=z*^-3=0.549700501207...,
and the two optimal thresholds are identical.

## Significance
This is an explicit algebraic map between:
- the positive-variable minimizer of the one-negative-term signomial; and
- the optimal coefficient-allocation weight in a SONC decomposition.

It explains the numerical optimum in Example 3.3 without discretization or generic convex optimization.

## General theorem target
For a one-negative-term AGE with a centered three-level direction, derive the primal/dual KKT map from the eliminated state variable y*(u) (and surviving minimizer u*) to optimal AGE/SONC barycentric/allocation variables. Determine when this yields closed algebraic formulas and whether the support-only TLE degree bound transfers to the dual allocation problem.

Prior-art warning: AGE/relative-entropy duality is established. Novelty would require a new explicit support-structured primal-dual map/elimination theorem, not generic duality.
