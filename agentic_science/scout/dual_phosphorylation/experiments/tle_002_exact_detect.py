"""TLE-002 exact finite candidate enumeration for full-rank integer supports.

Publication reference implementation. It enumerates independent rank bases,
assigns their normalized levels in {-1,0,+1}, solves exactly over Q, then
checks all support differences. This is complete for full-rank D because any
admissible v/h is determined by its values on any basis of span(D).

For fixed dimension n the candidate count is O(C(m,n)*3^n).
"""
from itertools import combinations, product
from fractions import Fraction
from math import gcd, lcm
from functools import reduce
import sympy as sp

def primitive_integer(qs):
    den=reduce(lcm,(q.denominator for q in qs),1)
    z=[q.numerator*(den//q.denominator) for q in qs]
    g=reduce(gcd,(abs(x) for x in z if x),0)
    z=[x//g for x in z]
    for x in z:
        if x:
            if x<0: z=[-q for q in z]
            break
    return tuple(z)

def tle_directions_exact(support,beta):
    D=[tuple(a[i]-beta[i] for i in range(len(beta)))
       for a in support if tuple(a)!=tuple(beta)]
    n=len(beta); M=sp.Matrix(D); r=M.rank()
    if r!=n:
        raise NotImplementedError("work in affine-span quotient for rank-deficient supports")
    found=set()
    for inds in combinations(range(len(D)),n):
        B=sp.Matrix([D[i] for i in inds])
        if B.det()==0: continue
        for sig in product((-1,0,1),repeat=n):
            if not any(sig): continue
            sol=B.inv()*sp.Matrix(sig)
            vals=[]
            ok=True
            for d in D:
                q=sum(sp.Rational(d[i])*sol[i] for i in range(n))
                if q not in (-1,0,1):
                    ok=False;break
                vals.append(int(q))
            if ok and -1 in vals and 1 in vals:
                qs=[Fraction(int(q.p),int(q.q)) for q in sol]
                found.add(primitive_integer(qs))
    return sorted(found)

if __name__=="__main__":
    support=[(0,0),(1,0),(2,0),(4,1),(4,2),(3,2),(2,2),(0,1),(3,1),(1,1),(2,1)]
    beta=(2,1)
    ans=tle_directions_exact(support,beta)
    print(ans)
    assert (0,1) in ans
