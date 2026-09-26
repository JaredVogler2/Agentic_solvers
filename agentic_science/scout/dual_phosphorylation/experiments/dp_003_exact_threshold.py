"""Exact-structure numerical threshold for the dual-phosphorylation hexagon.

For fixed positive coefficients c1..c10 and negative magnitude d, nonnegativity
is equivalent to d <= min_x B(x)+2*sqrt(A(x)C(x)).
"""
import math
import numpy as np
from scipy.optimize import minimize_scalar

def ABC(x,c):
    c=np.asarray(c,float)
    A=c[0]/x**2+c[1]/x+c[2]
    B=c[3]*x**2+c[7]/x**2+c[8]*x+c[9]/x
    C=c[4]*x**2+c[5]*x+c[6]
    return A,B,C

def q_log(s,c):
    x=math.exp(s)
    A,B,C=ABC(x,c)
    return B+2*math.sqrt(A*C)

def threshold(c, bracket=(-30,30)):
    # bounded log-coordinate search; expand bracket and verify minimizer is interior
    lo,hi=bracket
    r=minimize_scalar(lambda s:q_log(s,c),bounds=(lo,hi),method="bounded",
                      options={"xatol":1e-13,"maxiter":2000})
    if not (lo+1e-6 < r.x < hi-1e-6):
        raise RuntimeError("minimum hit search boundary; expand bracket")
    x=math.exp(r.x)
    A,B,C=ABC(x,c)
    y=math.sqrt(A/C)
    return {"threshold":r.fun,"x":x,"y":y,"logx":r.x,"success":r.success}

def certifies(c,d):
    r=threshold(c)
    r["d"]=d
    r["margin"]=r["threshold"]-d
    r["certified_numerically"]=r["margin"]>=0
    return r
