"""Symbolic stationary polynomial for Q(x)=B+2 sqrt(A*C)."""
import sympy as sp
x=sp.symbols("x", positive=True)
c=sp.symbols("c1:11", positive=True)
A=c[0]/x**2+c[1]/x+c[2]
B=c[3]*x**2+c[7]/x**2+c[8]*x+c[9]/x
C=c[4]*x**2+c[5]*x+c[6]
raw=sp.together(sp.diff(B,x)**2*A*C-(sp.diff(A,x)*C+A*sp.diff(C,x))**2)
P=sp.Poly(sp.factor(sp.fraction(raw)[0]),x)
print("degree",P.degree())
print("terms",len(P.terms()))
print(P.as_expr())
