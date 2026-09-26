"""TLE-001: detect centered three-level integer directions from exponent support.

For integer exponent vectors alpha and distinguished negative exponent beta,
translate beta to 0. Search primitive integer directions v with bounded
coordinates and report those for which dot(alpha-beta,v) is contained in
{-h,0,+h} for some integer h>0.

This is a discovery/reference implementation, not yet the final lattice
algorithm or complexity result.
"""
from itertools import product
from math import gcd
from functools import reduce

def primitive(v):
    g=reduce(gcd,(abs(x) for x in v if x),0)
    return g==1

def canonical_sign(v):
    for x in v:
        if x:
            return x>0
    return False

def centered_three_level_directions(support,beta,bound=4):
    d=len(beta)
    shifted=[tuple(a[i]-beta[i] for i in range(d)) for a in support if tuple(a)!=tuple(beta)]
    out=[]
    for v in product(range(-bound,bound+1),repeat=d):
        if not any(v) or not primitive(v) or not canonical_sign(v):
            continue
        levels=sorted(set(sum(a[i]*v[i] for i in range(d)) for a in shifted))
        nz=sorted(abs(q) for q in levels if q)
        if not nz: continue
        h=nz[0]
        if set(levels).issubset({-h,0,h}) and -h in levels and h in levels:
            out.append((v,h,tuple(levels)))
    return out

if __name__=="__main__":
    # DP hexagon support from Cai et al.; negative exponent m=(2,1).
    support=[(0,0),(1,0),(2,0),(4,1),(4,2),(3,2),(2,2),(0,1),(3,1),(1,1),(2,1)]
    beta=(2,1)
    ans=centered_three_level_directions(support,beta,4)
    print(ans)
    assert any(v==(0,1) and h==1 for v,h,_ in ans)
