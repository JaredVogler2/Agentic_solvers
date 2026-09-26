"""Exact symbolic checks for TLE / weighted-cover Example 3.3 bridge."""
import sympy as sp
z=sp.symbols("z", positive=True)
p=z**4-z-1
# TLE threshold at stationary point uses sqrt(z+1)=z^2:
T_tle=1/z+2*z**2
# Weighted optimum w=z^-3; w^(1/3)=z^-1 and sqrt(1-w)=z^-2 on p=0.
T_weight=3/z+2/z**2
num=sp.together(T_tle-T_weight).as_numer_denom()[0]
assert sp.rem(sp.Poly(num,z),sp.Poly(p,z))==0
roots=[r for r in sp.nroots(p, n=50,maxsteps=200) if abs(sp.im(r))<sp.Float("1e-40") and sp.re(r)>0]
assert len(roots)==1
zr=sp.re(roots[0])
wr=zr**-3
cr=1/zr+2*zr**2
print("z*",sp.N(zr,30))
print("w*",sp.N(wr,30))
print("c*",sp.N(cr,30))
