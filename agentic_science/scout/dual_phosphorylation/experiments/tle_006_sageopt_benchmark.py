"""TLE-006: comparison against sageopt's proof-based SAGE relaxation.

Optional dependency: pip install sageopt
Runs a small number by default because generic conic model construction dominates
the tiny two-variable examples.
"""
import time
import numpy as np
from scipy.optimize import minimize_scalar
import sageopt as so

E=np.array([(-2,-1),(-1,-1),(0,-1),(2,0),(2,1),(1,1),(0,1),(-2,0),(1,0),(-1,0)],float)
lev=E[:,1]

def tle(c):
    def q(t):
        vals=c*np.exp(E[:,0]*t)
        return vals[lev==0].sum()+2*np.sqrt(vals[lev==-1].sum()*vals[lev==1].sum())
    return minimize_scalar(q,bounds=(-25,25),method="bounded",options={"xatol":1e-11}).fun

def sage(c):
    f=so.Signomial(E,c)
    p=so.sig_relaxation(f,form="primal",ell=0)
    p.solve(solver="ECOS",verbose=False)
    return float(p.value)

def run(n=100,seed=260928):
    rng=np.random.default_rng(seed)
    cs=np.exp(rng.uniform(-5,5,(n,len(E))))
    t=time.perf_counter(); tv=np.array([tle(c) for c in cs]); tt=time.perf_counter()-t
    t=time.perf_counter(); sv=np.array([sage(c) for c in cs]); ts=time.perf_counter()-t
    rel=np.max(np.abs(tv-sv)/np.maximum(1,np.abs(tv)))
    print({"n":n,"max_relative_error":float(rel),"tle_seconds":tt,
           "sage_seconds":ts,"sage_over_tle":ts/tt})
    assert rel < 1e-5

if __name__=="__main__": run()
