"""Core numerical implementation for DP hexagon publication experiments."""
import numpy as np
from scipy.optimize import minimize_scalar

POINTS=np.array([(0,0),(1,0),(2,0),(4,1),(4,2),(3,2),(2,2),(0,1),(3,1),(1,1)],float)
M=np.array([2.,1.])
COVERS=[
[[2,7,9],[3,6,10],[1,5],[4,8]],[[3,6,10],[2,4,7],[1,5],[8,9]],
[[1,3,6],[2,5,7],[9,10],[4,8]],[[1,3,6],[2,5,7],[8,9],[4,10]],
[[3,6,8],[2,7,9],[4,10],[1,5]],[[2,4,7],[3,6,8],[1,5],[9,10]],
[[1,4,6],[2,5,8],[3,7],[9,10]],[[1,7,9],[3,5,10],[2,6],[4,8]],
[[3,5,8],[1,4,7],[9,10],[2,6]],[[1,7,9],[3,5,8],[2,6],[4,10]],
[[1,6,9],[2,5,8],[3,7],[4,10]],[[1,4,7],[3,5,10],[8,9],[2,6]],
[[2,5,10],[1,4,6],[3,7],[8,9]],[[1,6,9],[2,5,10],[3,7],[4,8]],
[[1,5],[7,3],[8,9],[6,2],[4,10]],[[1,5],[7,3],[9,10],[6,2],[8,4]]]

def bary(ids):
    X=POINTS[np.array(ids)-1].T
    if len(ids)==3:
        return np.linalg.solve(np.vstack([X,np.ones(3)]),np.r_[M,1.])
    return np.linalg.lstsq(np.vstack([X,np.ones(2)]),np.r_[M,1.],rcond=None)[0]
LAMBDAS=[[bary(ids) for ids in cover] for cover in COVERS]

def from_kappa(k):
    k=np.asarray(k,float)
    K=np.array([(k[1]+k[2])/k[0],(k[4]+k[5])/k[3],
                (k[7]+k[8])/k[6],(k[10]+k[11])/k[9]])
    a=k[2]*k[11]-k[5]*k[8]
    b=(K[1]+K[2])*k[2]*k[11]-(K[0]+K[3])*k[5]*k[8]
    c=np.array([
      K[0]**3*K[2]**2*k[5]**3*k[11]**2,
      K[0]**2*K[1]*K[2]**2*k[2]*k[5]**2*k[11]**2,
      K[0]**2*K[1]*K[2]*K[3]*k[2]*k[5]**2*k[8]*k[11],
      K[0]*K[1]**2*K[3]*k[2]**2*k[5]*k[8]**2,
      K[1]**2*K[3]*k[2]**2*k[8]*a,
      K[1]**2*K[2]*k[2]**2*k[11]*a,
      K[0]*K[1]*K[2]*k[2]*k[5]*k[11]*a,
      K[0]**2*K[2]**2*k[5]**3*k[11]**2,
      2*K[0]*K[1]*K[2]*K[3]*k[2]**2*k[5]*k[8]*k[11],
      2*K[0]**2*K[1]*K[2]*k[2]*k[5]**2*k[11]**2])
    d=-K[0]*K[1]*K[2]*k[2]*k[5]*k[11]*b
    return K,a,b,c,d

def q_log(s,c):
    x=np.exp(s)
    A=c[0]/x**2+c[1]/x+c[2]
    B=c[3]*x**2+c[7]/x**2+c[8]*x+c[9]/x
    C=c[4]*x**2+c[5]*x+c[6]
    return B+2*np.sqrt(A*C)

def exact_threshold(c):
    r=minimize_scalar(lambda s:q_log(s,c),bounds=(-40,40),method="bounded",
                      options={"xatol":1e-12,"maxiter":1000})
    if abs(r.x)>=39.9: raise RuntimeError("search boundary hit")
    return r.fun,np.exp(r.x)

def circuit_sum(c,cover,lams):
    out=0.
    for ids,lam in zip(cover,lams):
        vals=c[np.array(ids)-1]
        out+=np.prod((vals/lam)**lam)
    return out

def pure_thresholds(c):
    return np.array([circuit_sum(c,cov,lam) for cov,lam in zip(COVERS,LAMBDAS)])

def classify(k):
    K,a,b,c,d=from_kappa(k)
    if not (a>0 and b<0):
        return {"case4":False,"a":a,"b":b}
    T,x=exact_threshold(c)
    pure=pure_thresholds(c)
    return {"case4":True,"a":a,"b":b,"d":d,"T":T,"x":x,
            "exact_mono":bool(T>=d),"best_pure":float(pure.max()),
            "best_pure_index":int(pure.argmax()+1),
            "pure_mono":bool(pure.max()>=d)}
