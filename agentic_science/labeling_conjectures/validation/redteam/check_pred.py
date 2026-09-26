import sys
sys.setrecursionlimit(10000)
from canon import parse_parent, enc
bad = 0; total_pairs = 0; missed_pairs = 0; ntrees = 0
for line in sys.stdin:
    tree, root, preds = line.rstrip("\n").split("\t")
    root = int(root); pred = list(map(int, preds.split(",")))
    n, adj, m = parse_parent(tree); ntrees += 1
    # root must have max degree
    if len(adj[root]) != max(len(a) for a in adj): bad += 1; print("root not max degree", tree)
    par = [-1] * n; order = [root]; seen = {root}
    for v in order:
        for w in adj[v]:
            if w not in seen: seen.add(w); par[w] = v; order.append(w)
    code = {}
    for v in reversed(order):
        code[v] = "(" + "".join(sorted(code[w] for w in adj[v] if w != par[v])) + ")"
    for w in range(n):
        p = pred[w]
        if p < 0: continue
        total_pairs += 1
        if par[p] != par[w] or par[w] < 0 or code[p] != code[w]:
            bad += 1; print("BAD PRED", tree, w, p)
    # every isomorphism class of siblings forms exactly one chain (not needed for soundness)
    for v in range(n):
        kids = [w for w in adj[v] if w != par[v]]
        byc = {}
        for w in kids: byc.setdefault(code[w], []).append(w)
        for cls in byc.values():
            heads = [w for w in cls if pred[w] < 0]
            if len(heads) != 1: missed_pairs += 1
print("trees=%d pred_pairs=%d bad=%d classes_not_single_chain=%d" % (ntrees, total_pairs, bad, missed_pairs))
