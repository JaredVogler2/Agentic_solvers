"""TLE second application: exact displayed bivariate core from Pantea et al. Example 1."""
import sympy as sp
from scipy.optimize import minimize_scalar
import numpy as np
x=sp.symbols("x", positive=True)
K00,K10,K01,K20,d,K02,K12=map(sp.Rational,[88,48,60,2,10,8,4])
A=K00/x+K10+K20*x
B=K01/x
C=K02/x+K12
R=sp.diff(A,x)*C+A*sp.diff(C,x)
P=sp.factor(A*C*sp.diff(B,x)**2-R**2)
cleared=sp.factor(sp.together(P*x**6))
expected=-64*(x+2)**2*(x**4-4*x**3-172*x**2-98*x-2156)
assert sp.expand(cleared-expected)==0
r=minimize_scalar(lambda t: float(B.subs(x,np.exp(t))+2*sp.sqrt(A*C).subs(x,np.exp(t))),
                  bounds=(-20,20),method="bounded")
xx=np.exp(r.x)
print({"x_star":xx,"threshold":r.fun,"negative_magnitude":float(d),
       "margin":r.fun-float(d)})
assert r.fun>float(d)
