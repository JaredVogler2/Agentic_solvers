"""GT-002: exhaustive small-tree census using NetworkX nonisomorphic_trees.
Reproduction/hardness instrument, not a frontier computation.
"""
import argparse,csv,time,networkx as nx
from gt_001_solver import graceful_labeling

def verify(edges,lab):
    n=len(lab)
    return sorted(lab.values())==list(range(n)) and sorted(abs(lab[a]-lab[b]) for a,b in edges)==list(range(1,n))

def features(g):
    deg=sorted((d for _,d in g.degree()),reverse=True)
    autos=sum(1 for _ in nx.algorithms.isomorphism.GraphMatcher(g,g).isomorphisms_iter())
    return {"diameter":nx.diameter(g),"leaves":sum(d==1 for _,d in g.degree()),"max_degree":max(deg),
            "degree_sequence":".".join(map(str,deg)),"automorphisms":autos}

def main(max_n,out):
    rows=[]
    for n in range(2,max_n+1):
        solved=0
        for i,g in enumerate(nx.nonisomorphic_trees(n)):
            edges=list(g.edges()); t=time.perf_counter(); lab=graceful_labeling(edges); dt=time.perf_counter()-t
            if lab is None or not verify(edges,lab): raise RuntimeError(f"unsolved/invalid n={n} i={i}")
            solved+=1; rows.append({"n":n,"index":i,"seconds":dt,**features(g)})
        print(n,solved)
    with open(out,"w",newline="") as f:
        w=csv.DictWriter(f,fieldnames=rows[0].keys());w.writeheader();w.writerows(rows)
if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--max-n",type=int,default=12);p.add_argument("--csv",default="gt_002_results.csv")
    a=p.parse_args();main(a.max_n,a.csv)
