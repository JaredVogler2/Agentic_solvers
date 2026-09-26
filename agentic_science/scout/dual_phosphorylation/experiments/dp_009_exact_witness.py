"""DP-009: exact rational certificate for the retained monostationary witness.

Uses only exact Rational polynomial/root isolation and integer square root for
the final strict inequality. Decimal kappa strings are exact rationals.

Certificate logic:
- isolate positive roots of squared stationary polynomial P;
- prove B' and R=A'C+AC' have no zero in each isolating interval;
- midpoint exact signs filter squared roots: unsquared equality requires
  sign(B')=-sign(R);
- on the surviving interval compute monotone rational lower bounds for
  A,B,C; choose rational s with s^2<=A_lo*C_lo using integer isqrt;
- assert B_lo+2s-d>0 exactly.
"""
import math
import sympy as sp
from dp_007_exact_root_certificate import build

x,A,B,C,d,P=build()
intervals=sp.polys.polytools.intervals(P,eps=sp.Rational(1,10)**30)
positive=[iv for iv,m in intervals if iv[1]>0]
Bp=sp.together(sp.diff(B,x))
R=sp.together(sp.diff(A,x)*C+A*sp.diff(C,x))
BpN=sp.Poly(sp.fraction(Bp)[0],x,domain=sp.QQ)
RN=sp.Poly(sp.fraction(R)[0],x,domain=sp.QQ)

valid=[]
for lo,hi in positive:
    mid=(lo+hi)/2
    assert BpN.count_roots(lo,hi)==0
    assert RN.count_roots(lo,hi)==0
    sb=sp.sign(BpN.eval(mid)); sr=sp.sign(RN.eval(mid))
    print("candidate",sp.N(mid,30),"signs",sb,sr)
    if sb==-sr:
        valid.append((lo,hi))
assert len(valid)==1
lo,hi=valid[0]

# Extract coefficient symbols indirectly by evaluating terms from A,B,C.
# Every coefficient is positive in the retained case.
# Lower bounds use monotonicity term-by-term on x in [lo,hi].
A_lo=sp.limit(A*x**2,x,0) / hi**2  # c1/hi^2
# Robustly obtain Laurent coefficients.
def lc(expr,p): return sp.expand(expr).coeff(x,p)
A_lo=lc(A,-2)/hi**2+lc(A,-1)/hi+lc(A,0)
C_lo=lc(C,2)*lo**2+lc(C,1)*lo+lc(C,0)
B_lo=lc(B,2)*lo**2+lc(B,-2)/hi**2+lc(B,1)*lo+lc(B,-1)/hi

prod=A_lo*C_lo
DEN=10**50
sqrt_lo=sp.Rational(math.isqrt(int(sp.floor(prod*DEN*DEN))),DEN)
assert sqrt_lo**2 <= prod
margin_lo=sp.factor(B_lo+2*sqrt_lo-d)
assert margin_lo>0

print("valid root interval:",lo,hi)
print("exact rational margin lower bound is positive")
print("margin lower bound decimal:",sp.N(margin_lo,50))
