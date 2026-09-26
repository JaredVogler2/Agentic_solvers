"""TLE-002: benchmark direct 2D log-signomial minimization vs exact TLE reduction.

This is a reference benchmark, NOT a comparison against a mature AGE/REP solver.
It tests arbitrary positive coefficient vectors on the fixed DP shifted support.
"""
import time
import numpy as np
from scipy.optimize import minimize, minimize_scalar

E=np.array([(-2,-1),(-1,-1),(0,-1),(2,0),(2,1),(1,1),(0,1),(-2,0),(1,0),(-1,0)],float)

def direct(c):
    def f(z): return np.dot(c,np.exp(E@z))
    r=minimize(f,[0.,0.],method="BFGS",options={"gtol":1e-10,"maxiter":1000})
    if not r.success:
        # Independent derivative-free fallback for precision-loss cases.
        r2=minimize(f,r.x,method="Nelder-Mead",options={"xatol":1e-11,"fatol":1e-11,"maxiter":5000})
        return min(float(r.fun),float(r2.fun))
    return float(r.fun)

def tle(c):
    lev=E[:,1]
    def q(t):
        vals=c*np.exp(E[:,0]*t)
        A=vals[lev==-1].sum(); B=vals[lev==0].sum(); C=vals[lev==1].sum()
        return B+2*np.sqrt(A*C)
    r=minimize_scalar(q,bounds=(-20,20),method="bounded",options={"xatol":1e-10})
    return r.fun

def run(n=1000,seed=260926):
    rng=np.random.default_rng(seed)
    coeffs=np.exp(rng.uniform(-5,5,size=(n,len(E))))
    t=time.perf_counter(); a=np.array([direct(c) for c in coeffs]); td=time.perf_counter()-t
    t=time.perf_counter(); b=np.array([tle(c) for c in coeffs]); tr=time.perf_counter()-t
    err=np.max(np.abs(a-b)/np.maximum(1,b))
    print({"n":n,"seed":seed,"max_relative_error":float(err),
           "direct_seconds":td,"tle_seconds":tr,"speedup":td/tr})
    return a,b

if __name__=="__main__": run()
