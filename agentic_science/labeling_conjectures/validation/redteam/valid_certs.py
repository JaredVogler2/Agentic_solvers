import sys
from canon import parse_parent, canon, is_tree
sys.setrecursionlimit(10000)
mode, n = sys.argv[1], int(sys.argv[2])
seen = set(); lines = bad = 0
for line in sys.stdin:
    line = line.rstrip("\n")
    lines += 1
    tree, labs = line.split("\t")
    if tree in ("FAIL", "NONE"): bad += 1; continue
    nn, adj, m = parse_parent(tree)
    f = list(map(int, labs.split()))
    ok = nn == n and is_tree(nn, adj, m) and len(f) == n and len(set(f)) == n
    edges = [(i, j) for i in range(n) for j in adj[i] if i < j]
    if ok and mode == "sem":
        ok = all(1 <= x <= n for x in f) and sorted(f[u] + f[v] for u, v in edges) == list(range(min(f[u] + f[v] for u, v in edges), min(f[u] + f[v] for u, v in edges) + m))
    elif ok and mode == "odd":
        ok = all(0 <= x <= 2 * m - 1 for x in f) and sorted(abs(f[u] - f[v]) for u, v in edges) == list(range(1, 2 * m, 2))
    if not ok: bad += 1; print("INVALID", line)
    seen.add(canon(nn, adj))
print(mode, "n=%d lines=%d invalid=%d distinct=%d" % (n, lines, bad, len(seen)))
