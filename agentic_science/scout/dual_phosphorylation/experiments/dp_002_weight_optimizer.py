"""DP-002: generic deterministic weighted-circuit optimizer scaffold.

This does NOT encode the paper's coefficients yet. It isolates the mathematical
optimization layer so published CRNHexagon data can be inserted without
silently changing the model.

For circuits j with barycentric lambdas lambda[j][i], allocated positive
coefficients a[j][i] >= 0, the circuit contribution is
prod_i (a[j][i]/lambda[j][i])**lambda[j][i].
Allocations sharing an original monomial must sum to its coefficient.

The log of each individual circuit contribution is concave in positive
allocations. The sum of such geometric means is concave as well; maximizing a
concave objective over linear allocation constraints is a convex-optimization
formulation (equivalently minimize its negative), subject to correct model
mapping.
"""
import numpy as np
from scipy.optimize import minimize

def circuit_value(a,lam):
    a=np.asarray(a,float); lam=np.asarray(lam,float)
    if np.any(a<0): return -np.inf
    mask=lam>0
    if np.any(a[mask]<=0): return 0.0
    return float(np.exp(np.sum(lam[mask]*(np.log(a[mask])-np.log(lam[mask])))))

def optimize(incidence,lambdas,coefficients,x0=None):
    # incidence[j] = list of original coefficient indices used by circuit j
    slots=[(j,t,idx) for j,ids in enumerate(incidence) for t,idx in enumerate(ids)]
    if x0 is None:
        counts=np.bincount([idx for _,_,idx in slots],minlength=len(coefficients))
        x0=np.array([coefficients[idx]/counts[idx] for _,_,idx in slots],float)
    constraints=[]
    for idx,c in enumerate(coefficients):
        pos=[q for q,(_,_,ii) in enumerate(slots) if ii==idx]
        constraints.append({"type":"eq","fun":lambda x,pos=pos,c=c: np.sum(x[pos])-c})
    def objective(x):
        total=0.; q=0
        for j,ids in enumerate(incidence):
            vals=x[q:q+len(ids)];q+=len(ids)
            total+=circuit_value(vals,lambdas[j])
        return -total
    res=minimize(objective,x0,method="SLSQP",bounds=[(0,None)]*len(slots),constraints=constraints,
                 options={"ftol":1e-12,"maxiter":5000})
    return res
