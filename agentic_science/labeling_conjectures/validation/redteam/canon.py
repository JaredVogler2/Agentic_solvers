import sys
def parse_parent(line):
    p = list(map(int, line.split()))
    n = len(p); adj = [[] for _ in range(n)]; m = 0
    for i, q in enumerate(p):
        if q == 0: continue
        a, b = i, q - 1
        assert 0 <= b < n and a != b
        adj[a].append(b); adj[b].append(a); m += 1
    return n, adj, m
def centers(n, adj):
    deg = [len(a) for a in adj]; leaves = [v for v in range(n) if deg[v] <= 1]; rem = n
    while rem > 2:
        rem -= len(leaves); nl = []
        for v in leaves:
            for w in adj[v]:
                deg[w] -= 1
                if deg[w] == 1: nl.append(w)
            deg[v] = 0
        leaves = nl
    return leaves
def enc(v, par, adj):
    return "(" + "".join(sorted(enc(w, v, adj) for w in adj[v] if w != par)) + ")"
def canon(n, adj):
    return min(enc(c, -1, adj) for c in centers(n, adj))
def is_tree(n, adj, m):
    if m != n - 1: return False
    seen = {0}; st = [0]
    while st:
        v = st.pop()
        for w in adj[v]:
            if w not in seen: seen.add(w); st.append(w)
    return len(seen) == n
