"""CRN-001: small exact mass-action steady-state constructor.

Reactions are (reactant_tuple, product_tuple, rate_symbol).
This module builds symbolic ODEs/Jacobian and positive steady-state equations;
classification logic must be taken verbatim from a cited theorem before use as
an oracle.
"""
import sympy as sp

def mass_action_system(species,reactions):
    x=sp.symbols("x0:"+str(len(species)), positive=True)
    f=[sp.Integer(0) for _ in species]
    for react,prod,k in reactions:
        rate=k
        for xi,a in zip(x,react): rate*=xi**a
        for i,(a,b) in enumerate(zip(react,prod)): f[i]+=(b-a)*rate
    return x,tuple(sp.expand(z) for z in f)

def jacobian(x,f):
    return sp.Matrix(f).jacobian(x)

def steady_polynomials(species,reactions):
    x,f=mass_action_system(species,reactions)
    return x,f,jacobian(x,f)
