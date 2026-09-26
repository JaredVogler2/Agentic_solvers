"""Independent small-graph deck equality checker.

This verifier intentionally uses NetworkX isomorphism rather than the
lexicographic canonicalizer used by GR-001.
"""
import networkx as nx

def same_deck(g,h):
    if g.number_of_nodes()!=h.number_of_nodes():
        return False
    gc=[g.subgraph([u for u in g if u!=v]).copy() for v in g]
    hc=[h.subgraph([u for u in h if u!=v]).copy() for v in h]
    used=[False]*len(hc)
    def match(i):
        if i==len(gc): return True
        for j,b in enumerate(hc):
            if not used[j] and nx.is_isomorphic(gc[i],b):
                used[j]=True
                if match(i+1): return True
                used[j]=False
        return False
    return match(0)
