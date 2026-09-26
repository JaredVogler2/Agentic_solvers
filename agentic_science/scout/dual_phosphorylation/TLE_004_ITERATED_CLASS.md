# TLE-4 — iterated elimination: a rigorous sufficient class

Date: 2026-09-26
Status: sufficient theorem derived; novelty audit required.

## Obstruction
One TLE step sends
A(u)/y+B(u)+C(u)y-d
to
B(u)+2 sqrt(A(u)C(u))-d.
For generic Laurent polynomials A,C, sqrt(A C) is not a Laurent polynomial/signomial with finite support. Therefore TLE is not generically closed under iteration.

## Perfect-product sufficient condition
If there exists a positive Laurent polynomial/signomial D(u) such that
A(u)C(u)=D(u)^2
on the positive orthant, then the reduced expression is exactly
B(u)+2D(u)-d,
which remains a finite Laurent polynomial/signomial.

Hence any next coordinate whose exponent levels in supp(B+2D) are centered three-level admits another exact TLE step.

### Theorem (iterated TLE, sufficient form)
Let F_0 be a one-negative-term Laurent polynomial on R_{>0}^n. Suppose there is an ordering of coordinates y_n,...,y_{k+1} such that at step j:
1. F_j=A_j(u)/y_j+B_j(u)+C_j(u)y_j-d;
2. A_j,C_j>0;
3. A_j C_j=D_j^2 for a positive finite Laurent polynomial D_j;
4. F_{j-1}:=B_j+2D_j-d again satisfies the next step.

Then
inf F_0 = inf F_k,
and global nonnegativity of F_0 is equivalent to global nonnegativity of F_k. Each eliminated coordinate has optimizer y_j*=sqrt(A_j/C_j).

Proof: induction using TLE-1 at each step.

## Nontrivial factorized subclass
A simple constructive family is
A_j=R_j S_j^2, C_j=R_j T_j^2
with positive finite Laurent polynomials R_j,S_j,T_j.
Then A_j C_j=(R_j S_j T_j)^2 and D_j=R_j S_j T_j.

This permits rich multi-term A,C rather than only monomials.

## Support-level caution
The perfect-square condition depends on coefficients/factorization, not support alone. A support may be geometrically three-level yet fail closure after elimination.

## Research questions
- characterize when a positive Laurent product AC is a square in the Laurent polynomial ring;
- find coefficient-independent support patterns forcing square structure under natural parametrizations;
- detect factorized TLE chains symbolically;
- find CRN examples with such chains.

## Publication value
This is a real closure theorem, but likely not sufficient alone unless:
- the class is shown to occur naturally;
- detection/factorization is algorithmized;
- at least one nontrivial application benefits;
- prior-art search finds no equivalent variable-elimination theorem in geometric programming/signomial optimization.
