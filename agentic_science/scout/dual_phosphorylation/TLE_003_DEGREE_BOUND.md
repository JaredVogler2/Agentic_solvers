# TLE-3 — algebraic stationary-degree bound

Date: 2026-09-26
Status: general bound derived; sharpened sparse bound still desirable.

After eliminating y, define
Q(x)=B(x)+2 sqrt(A(x)C(x)),
with positive Laurent polynomials A,B,C.

A stationary point satisfies
B'(x) sqrt(A C) + A'C + AC' = 0
(up to the harmless factor convention from differentiating 2sqrt(AC)).

Squaring gives
P(x)=B'(x)^2 A(x)C(x) - (A'(x)C(x)+A(x)C'(x))^2 = 0.

Let exponent intervals be:
A: [aA,bA], B:[aB,bB], C:[aC,bC].

For a Laurent polynomial L with exponent interval [a,b], L' has interval [a-1,b-1] after allowing zero coefficients conservatively.

Hence both terms of P lie inside exponent interval

lower = min( 2(aB-1)+aA+aC,
             2*min((aA-1)+aC, aA+(aC-1)) )

upper = max( 2(bB-1)+bA+bC,
             2*max((bA-1)+bC, bA+(bC-1)) ).

Since the two inner minima are both aA+aC-1 and maxima bA+bC-1, this simplifies to

lower = min(2aB+aA+aC-2, 2aA+2aC-2)
upper = max(2bB+bA+bC-2, 2bA+2bC-2).

After multiplying by x^{-lower} when lower<0 (or otherwise normalizing the minimum exponent), the denominator-cleared polynomial degree is at most upper-lower.

This is a coarse support-range bound. Cancellations and absent derivative endpoint terms can lower the actual degree.

## DP specialization
DP has:
A exponents {-2,-1,0}: [aA,bA]=[-2,0]
B exponents {-2,-1,1,2}: [-2,2]
C exponents {0,1,2}: [0,2].

Then:
lower=min(-4-2+0-2, -4+0-2) = min(-8,-6)=-8
upper=max(4+0+2-2,0+4-2)=max(4,2)=4.
Therefore degree <= 4-(-8)=12.

The exact symbolic computation attains degree 12 generically, so the bound is sharp for the DP support.

## Publication significance
This turns TLE from only a numerical dimension reduction into a finite algebraic decision procedure in the one-surviving-variable case:
1. form P;
2. isolate positive real roots exactly;
3. filter roots using the unsquared stationarity sign/equality;
4. include boundary/coercivity analysis;
5. evaluate Q with algebraic/interval arithmetic.

For rational input coefficients, this produces a certified decision algorithm with degree controlled directly by support exponent ranges.
