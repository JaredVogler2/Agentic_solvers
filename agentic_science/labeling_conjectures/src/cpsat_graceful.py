#!/usr/bin/env python3
"""Decide gracefulness of graphs (graph6 on stdin) with OR-Tools CP-SAT.

Independent of labeler.c: a plain constraint model
    f(v) in [0, m], AllDifferent(f); d(e) = |f(u) - f(v)| in [1, m], AllDifferent(d).
Prints  <graph6> TAB <labels>   when a labeling is found,
        NONE TAB <graph6>       when CP-SAT proves infeasibility,
        UNKNOWN TAB <graph6>    on timeout.
"""
import sys
import networkx as nx
from ortools.sat.python import cp_model


def solve(g6, timeout):
    G = nx.from_graph6_bytes(g6.encode())
    n, m = G.number_of_nodes(), G.number_of_edges()
    M = cp_model.CpModel()
    f = [M.NewIntVar(0, m, "f%d" % v) for v in range(n)]
    M.AddAllDifferent(f)
    ds = []
    for u, v in G.edges():
        d = M.NewIntVar(1, m, "d%d_%d" % (u, v))
        M.AddAbsEquality(d, f[u] - f[v])
        ds.append(d)
    M.AddAllDifferent(ds)
    S = cp_model.CpSolver()
    S.parameters.max_time_in_seconds = timeout
    S.parameters.num_workers = 1
    r = S.Solve(M)
    if r in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        return "%s\t%s" % (g6, " ".join(str(S.Value(x)) for x in f))
    if r == cp_model.INFEASIBLE:
        return "NONE\t%s" % g6
    return "UNKNOWN\t%s" % g6


if __name__ == "__main__":
    timeout = float(sys.argv[1]) if len(sys.argv) > 1 else 60
    for line in sys.stdin:
        line = line.strip()
        if line:
            print(solve(line, timeout), flush=True)
