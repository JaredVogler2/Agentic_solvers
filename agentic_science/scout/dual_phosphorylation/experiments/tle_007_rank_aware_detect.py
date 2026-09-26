"""Exact centered-three-layer detector operating in the rational span of support differences.

Unlike tle_002_exact_detect.py this version supports rank-deficient ambient
supports. It returns functionals by their values in an exact row-space basis;
when full ambient rank is present it also returns a primitive integer covector.

Completeness follows from basis enumeration: every admissible functional is
determined by its {-1,0,1} values on some basis selected from the support.
"""
from itertools import combinations, product
import sympy as sp
from math import gcd
from functools import reduce

def primitive_int(v):
    rats=[sp.Rational(q) for q in v]
    L=sp.ilcm(*[q.q for q in rats])
    z=[int(q*L) for q in rats]
    g=reduce(gcd,(abs(a) for a in z if a),0)
    z=[a//g for a in z]
    for a in z:
        if a:
            if a<0:z=[-b for b in z]
            break
    return tuple(z)

def detect(support,beta):
    n=len(beta)
    D=[sp.Matrix([[sp.Rational(a[j])-sp.Rational(beta[j]) for j in range(n)]])
       for a in support if tuple(a)!=tuple(beta)]
    M=sp.Matrix.vstack(*D)
    r=M.rank()
    if r==0:return []
    # Column basis U for V=span rows(D), represented as row vectors.
    basis_rows=sp.Matrix(M.T).columnspace()
    U=sp.Matrix.vstack(*[b.T for b in basis_rows])  # r x n
    # Coordinates of each d in row basis U: solve U.T*q=d.T.
    coords=[]
    for d in D:
        q=sp.linsolve((U.T,d.T))
        tup=next(iter(q))
        coords.append(sp.Matrix([list(tup)]))
    found={}
    for inds in combinations(range(len(coords)),r):
        B=sp.Matrix.vstack(*[coords[i] for i in inds])
        if B.det()==0:continue
        for sig in product((-1,0,1),repeat=r):
            if not any(sig):continue
            # coordinate covector w satisfies B*w=sigma
            w=B.inv()*sp.Matrix(sig)
            vals=[int((q*w)[0]) if (q*w)[0] in (-1,0,1) else 99 for q in coords]
            if set(vals).issubset({-1,0,1}) and -1 in vals and 1 in vals:
                # Lift span-coordinate functional w to an ambient covector v by
                # solving U*v=w. U.T*w is WRONG unless U is orthonormal.
                solset=sp.linsolve((U,w))
                sol=next(iter(solset))
                free=set().union(*[q.free_symbols for q in sol])
                sub={z:sp.Rational(0) for z in free}
                v=sp.Matrix([sp.simplify(q.subs(sub)) for q in sol])
                key=primitive_int(list(v))
                found[key]=tuple(vals)
    return sorted(found.items())

if __name__=="__main__":
    dp=[(0,0),(1,0),(2,0),(4,1),(4,2),(3,2),(2,2),(0,1),(3,1),(1,1),(2,1)]
    ans=detect(dp,(2,1));print("DP",ans);assert ans[0][0]==(0,1)
    # Rank-deficient support embedded in R^3: all points z=0.
    emb=[(a,b,0) for a,b in dp]
    ans2=detect(emb,(2,1,0));print("embedded",ans2);assert ans2[0][0]==(0,1,0)
    # beta need not occur among positive-support terms.
    no_beta=[a for a in dp if a!=(2,1)]
    ans3=detect(no_beta,(2,1));print("beta_absent",ans3);assert ans3[0][0]==(0,1)
