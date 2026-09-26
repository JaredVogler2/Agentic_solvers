"""Exact-rational root isolation scaffold for the retained DP witness.

All decimal kappa inputs are parsed as exact rationals. SymPy constructs the
degree-12 squared stationary polynomial over Q and isolates its real roots.
The unsquared equation must then filter roots introduced by squaring.

This script intentionally separates:
(1) exact polynomial/root isolation, and
(2) interval certification of the radical sign/value.
"""
import sympy as sp

KAPPA_STR=[
"0.4566349601899569","0.23816654463123968","32.94619028803702",
"76.93793953352375","21.818077135079932","0.0993958132753757",
"0.9310309888761248","0.026510491086231932","6.42241294893851",
"19.60004312346495","9.995833281527828","0.024451923305994744"]

def build():
    k=list(map(sp.Rational,KAPPA_STR))
    K=[(k[1]+k[2])/k[0],(k[4]+k[5])/k[3],
       (k[7]+k[8])/k[6],(k[10]+k[11])/k[9]]
    a=k[2]*k[11]-k[5]*k[8]
    b=(K[1]+K[2])*k[2]*k[11]-(K[0]+K[3])*k[5]*k[8]
    c=[
      K[0]**3*K[2]**2*k[5]**3*k[11]**2,
      K[0]**2*K[1]*K[2]**2*k[2]*k[5]**2*k[11]**2,
      K[0]**2*K[1]*K[2]*K[3]*k[2]*k[5]**2*k[8]*k[11],
      K[0]*K[1]**2*K[3]*k[2]**2*k[5]*k[8]**2,
      K[1]**2*K[3]*k[2]**2*k[8]*a,
      K[1]**2*K[2]*k[2]**2*k[11]*a,
      K[0]*K[1]*K[2]*k[2]*k[5]*k[11]*a,
      K[0]**2*K[2]**2*k[5]**3*k[11]**2,
      2*K[0]*K[1]*K[2]*K[3]*k[2]**2*k[5]*k[8]*k[11],
      2*K[0]**2*K[1]*K[2]*k[2]*k[5]**2*k[11]**2]
    d=-K[0]*K[1]*K[2]*k[2]*k[5]*k[11]*b
    x=sp.symbols("x",positive=True)
    A=c[0]/x**2+c[1]/x+c[2]
    B=c[3]*x**2+c[7]/x**2+c[8]*x+c[9]/x
    C=c[4]*x**2+c[5]*x+c[6]
    R=sp.diff(A,x)*C+A*sp.diff(C,x)
    squared=sp.together(sp.diff(B,x)**2*A*C-R**2)
    P=sp.Poly(sp.fraction(squared)[0],x,domain=sp.QQ)
    return x,A,B,C,d,P

if __name__=="__main__":
    x,A,B,C,d,P=build()
    print("degree",P.degree(),"terms",len(P.terms()))
    roots=sp.polys.polytools.intervals(P,eps=sp.Rational(1,10)**30)
    positive=[(iv,m) for iv,m in roots if iv[1]>0]
    print("positive squared-equation root intervals:")
    for iv,m in positive:
        print(iv,m,sp.N((iv[0]+iv[1])/2,30))
    print("WARNING: squared roots are candidates only; apply unsquared sign filter.")
