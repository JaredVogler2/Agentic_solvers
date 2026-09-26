"""GT-001: exact graceful-labeling solver for a tree.

Backtracking with all-different vertex labels and all-different induced edge
differences. Intended as a transparent baseline, not a frontier solver.
"""
def graceful_labeling(edges):
    vertices=sorted({x for e in edges for x in e})
    n=len(vertices); m=len(edges)
    if m != n-1: raise ValueError("expected a tree")
    adj={v:[] for v in vertices}
    for a,b in edges: adj[a].append(b); adj[b].append(a)
    order=sorted(vertices,key=lambda v:-len(adj[v]))
    lab={}; used=set(); diffs=set()
    def rec(i):
        if i==n: return dict(lab) if diffs==set(range(1,m+1)) else None
        v=order[i]
        for x in range(m+1):
            if x in used: continue
            new=[]; ok=True
            for w in adj[v]:
                if w in lab:
                    d=abs(x-lab[w])
                    if d==0 or d in diffs or d in new: ok=False; break
                    new.append(d)
            if not ok: continue
            lab[v]=x; used.add(x); diffs.update(new)
            ans=rec(i+1)
            if ans is not None:return ans
            for d in new: diffs.remove(d)
            used.remove(x); del lab[v]
        return None
    return rec(0)

def verify(edges,lab):
    n=len(lab)
    return set(lab.values())==set(range(n)) and {abs(lab[a]-lab[b]) for a,b in edges}==set(range(1,n))

if __name__=="__main__":
    # representative path, star, and asymmetric tree
    tests=[
      [(0,1),(1,2),(2,3),(3,4),(4,5)],
      [(0,1),(0,2),(0,3),(0,4),(0,5)],
      [(0,1),(1,2),(1,3),(3,4),(3,5),(5,6)]
    ]
    for e in tests:
        sol=graceful_labeling(e); print(sol); assert sol and verify(e,sol)
