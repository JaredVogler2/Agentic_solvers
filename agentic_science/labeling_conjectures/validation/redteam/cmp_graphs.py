import subprocess, sys
import networkx as nx
mode, n = sys.argv[1], int(sys.argv[2])
env_extra = sys.argv[3] if len(sys.argv) > 3 else ""
g6s = subprocess.run(["nauty-geng", "-q", "-c", str(n)], capture_output=True, text=True, check=True).stdout.split()
inp = "\n".join(g6s) + "\n"
import os
env = dict(os.environ)
if env_extra: env[env_extra] = "1"
lab = subprocess.run(["nice", "-n", "10", "./b5311/labeler", mode, "200000000", "3"], input=inp, capture_output=True, text=True, env=env, check=True).stdout.splitlines()
bf = subprocess.run(["nice", "-n", "10", "./bf", mode], input=inp, capture_output=True, text=True, check=True).stdout.splitlines()
assert len(lab) == len(g6s) == len(bf), (len(lab), len(g6s), len(bf))
def valid(g6, labels):
    G = nx.from_graph6_bytes(g6.encode()); nn, mm = G.number_of_nodes(), G.number_of_edges()
    f = labels
    if len(f) != nn or len(set(f)) != nn: return False
    if mode == "sem":
        if any(x < 1 or x > nn for x in f): return False
        s = sorted(f[u] + f[v] for u, v in G.edges())
        return s == list(range(s[0], s[0] + mm))
    if mode == "odd":
        if any(x < 0 or x > 2 * mm - 1 for x in f): return False
        return sorted(abs(f[u] - f[v]) for u, v in G.edges()) == list(range(1, 2 * mm, 2))
    if mode == "grac":
        if any(x < 0 or x > mm for x in f): return False
        return sorted(abs(f[u] - f[v]) for u, v in G.edges()) == list(range(1, mm + 1))
stats = dict(found=0, none=0, fail=0, bad=0, unsound=0, missed=0)
for g6, l, b in zip(g6s, lab, bf):
    tot = int(b.split("total=")[1].split()[0])
    if l.startswith("NONE\t"):
        stats["none"] += 1
        if tot > 0: stats["unsound"] += 1; print("UNSOUND NONE", g6, tot)
    elif l.startswith("FAIL\t"):
        stats["fail"] += 1
    else:
        g, labs = l.split("\t"); assert g == g6
        stats["found"] += 1
        if not valid(g6, list(map(int, labs.split()))): stats["bad"] += 1; print("INVALID", l)
        if tot == 0: stats["missed"] += 1; print("BF SAYS NONE BUT FOUND", l)
print(mode, "n=%d" % n, env_extra, stats, "graphs=%d" % len(g6s))
