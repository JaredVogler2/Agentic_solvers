"""RD-001: exact rational-coordinate distance graph constructor.

Coordinates use fractions.Fraction. Edges are created iff squared distance is
exactly d^2; no floating tolerance is allowed.
"""
from fractions import Fraction as F

def Q(x):
    return tuple(F(z) for z in x)

def dist2(a,b):
    return sum((x-y)*(x-y) for x,y in zip(a,b))

def distance_graph(points,d2):
    pts=[Q(p) for p in points]; target=F(d2)
    edges=[]
    for i in range(len(pts)):
        for j in range(i+1,len(pts)):
            if dist2(pts[i],pts[j])==target: edges.append((i,j))
    return pts,edges

def verify_edges(points,edges,d2):
    target=F(d2)
    return all(dist2(points[i],points[j])==target for i,j in edges)
