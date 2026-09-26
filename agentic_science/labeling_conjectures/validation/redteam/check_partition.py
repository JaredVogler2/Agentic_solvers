import subprocess, sys
sys.setrecursionlimit(10000)
from canon import *
import networkx as nx
n = int(sys.argv[1]); mods = [int(x) for x in sys.argv[2:]]
full = subprocess.run(["nauty-gentreeg", "-q", "-p", str(n)], capture_output=True, text=True, check=True).stdout.splitlines()
cf = []
for l in full:
    nn, adj, m = parse_parent(l); assert nn == n and is_tree(nn, adj, m); cf.append(canon(nn, adj))
assert len(set(cf)) == len(cf), "duplicate in full list"
# compare with sparse6 output of gentreeg (independent format)
s6 = subprocess.run(["nauty-gentreeg", "-q", str(n)], capture_output=True, text=True, check=True).stdout.splitlines()
cs = []
for s in s6:
    G = nx.from_sparse6_bytes(s.encode()); adj = [list(G.neighbors(v)) for v in range(n)]
    cs.append(canon(n, adj))
print("n=%d full=%d distinct=%d  sparse6 same set: %s" % (n, len(full), len(set(cf)), set(cs) == set(cf)))
for mod in mods:
    allc = []
    sizes = []
    for r in range(mod):
        out = subprocess.run(["nauty-gentreeg", "-q", "-p", str(n), "%d/%d" % (r, mod)], capture_output=True, text=True, check=True).stdout.splitlines()
        sizes.append(len(out))
        for l in out:
            nn, adj, m = parse_parent(l); allc.append(canon(nn, adj))
    print("  mod=%d: total=%d distinct=%d equal_to_full=%s min/max chunk=%d/%d empty_chunks=%d" % (
        mod, len(allc), len(set(allc)), set(allc) == set(cf) and len(allc) == len(cf), min(sizes), max(sizes), sizes.count(0)))
