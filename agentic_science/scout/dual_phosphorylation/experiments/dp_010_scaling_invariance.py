"""DP scale-invariance regression test."""
import numpy as np
from dp_core import from_kappa

def check(n=1000,seed=77):
    rng=np.random.default_rng(seed); worst=0.
    for _ in range(n):
        k=rng.random(12)+0.1
        K,a,b,c,d=from_kappa(k)
        for lam in (0.1,10.,100.):
            K2,a2,b2,c2,d2=from_kappa(lam*k)
            errs=[
              np.max(np.abs(K2-K)/np.maximum(1,np.abs(K))),
              abs(a2-lam**2*a)/max(1,abs(lam**2*a)),
              abs(b2-lam**2*b)/max(1,abs(lam**2*b)),
              np.max(np.abs(c2-lam**5*c)/np.maximum(1,np.abs(lam**5*c))),
              abs(d2-lam**5*d)/max(1,abs(lam**5*d))]
            worst=max(worst,max(errs))
    print({"n":n,"scales":[0.1,10,100],"worst_float_relative_error":worst})
    assert worst < 1e-8

if __name__=="__main__": check()
