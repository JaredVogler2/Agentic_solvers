"""TLE-008: adversarial stationary-polynomial containment test.

Random positive-coefficient Laurent A,B,C. Construct the squared stationary
Laurent polynomial exactly with SymPy. Numerically find stationary points of
Q(exp(t)) and verify every detected point is a root of the squared equation
and satisfies the unsquared equation. This tests implementation/algebra, not
the theorem by finite sampling.
"""
import numpy as np
import sympy as sp
from scipy.optimize import brentq

x=sp.symbols("x", positive=True)

def trial(rng):
    ea=sorted(rng.choice(np.arange(-3,4),3,replace=False))
    eb=sorted(rng.choice(np.arange(-3,4),3,replace=False))
    ec=sorted(rng.choice(np.arange(-3,4),3,replace=False))
    ca=np.exp(rng.uniform(-2,2,3)); cb=np.exp(rng.uniform(-2,2,3)); cc=np.exp(rng.uniform(-2,2,3))
    A=sum(sp.Float(c,40)*x**int(e) for c,e in zip(ca,ea))
    B=sum(sp.Float(c,40)*x**int(e) for c,e in zip(cb,eb))
    C=sum(sp.Float(c,40)*x**int(e) for c,e in zip(cc,ec))
    Ap,Bp,Cp=map(lambda z:sp.diff(z,x),(A,B,C))
    R=Ap*C+A*Cp
    P=sp.expand(A*C*Bp**2-R**2)
    fu=sp.lambdify(x,Bp*sp.sqrt(A*C)+R,"numpy")
    fp=sp.lambdify(x,P,"numpy")
    grid=np.linspace(-12,12,1201); vals=[]
    for t in grid:
        try: vals.append(float(fu(np.exp(t))))
        except: vals.append(np.nan)
    roots=[]
    for i in range(len(grid)-1):
        a,b=vals[i],vals[i+1]
        if np.isfinite(a) and np.isfinite(b) and a*b<0:
            rt=brentq(lambda t:fu(np.exp(t)),grid[i],grid[i+1])
            roots.append(np.exp(rt))
    worst=0.
    for z in roots:
        # normalize residual by rough term magnitudes to avoid scale artifacts.
        pv=abs(float(fp(z)))
        scale=1+abs(float(sp.N((A*C*Bp**2).subs(x,z),20)))+abs(float(sp.N((R**2).subs(x,z),20)))
        worst=max(worst,pv/scale)
        assert abs(float(fu(z))) < 1e-5*(1+abs(float(Bp.subs(x,z)*sp.sqrt((A*C).subs(x,z)))))
    return worst,len(roots)

def run(n=200,seed=260926):
    rng=np.random.default_rng(seed); worst=0.; nr=0
    for _ in range(n):
        w,k=trial(rng);worst=max(worst,w);nr+=k
    print({"trials":n,"stationary_roots_checked":nr,"worst_normalized_squared_residual":worst})
    assert worst < 1e-8

if __name__=="__main__":run()
