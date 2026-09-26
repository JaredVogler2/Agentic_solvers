"""HN-001: exact graph k-colorability CNF generator/checker.

Geometry is deliberately separate: only an exactly-certified unit-distance
edge list may enter this stage.
"""
def coloring_cnf(n, edges, k):
    clauses=[]
    var=lambda v,c: v*k+c+1
    for v in range(n):
        clauses.append([var(v,c) for c in range(k)])
        for a in range(k):
            for b in range(a+1,k): clauses.append([-var(v,a),-var(v,b)])
    for u,v in edges:
        for c in range(k): clauses.append([-var(u,c),-var(v,c)])
    return clauses

def verify_coloring(n,edges,k,colors):
    return len(colors)==n and all(0<=c<k for c in colors) and all(colors[u]!=colors[v] for u,v in edges)

def dimacs(n,edges,k):
    cs=coloring_cnf(n,edges,k); nv=n*k
    return "p cnf %d %d\n%s\n"%(nv,len(cs),"\n".join(" ".join(map(str,c))+" 0" for c in cs))
