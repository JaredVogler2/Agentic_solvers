#!/usr/bin/env python3
"""Independent checker for the unicyclic-graceful (Truszczynski) certificate streams.

Written from the definitions only. It shares no code with labeler.c, cpsat_graceful.py,
nauty or networkx: graph6 decoding, the isomorphism invariant and the census count are
all implemented here.

For every n it accepts "every unicyclic graph on n vertices other than C_n is graceful" iff
  1. every stream line decodes to a connected graph on n vertices with exactly n edges;
  2. every labelled line (and every fallback line used to resolve a FAIL/NONE line) is a
     graceful labelling: an injection f: V -> {0..m} whose m edge differences are {1..m};
  3. every FAIL/NONE line is resolved by a fallback line for the same graph6 string;
  4. the only CYCLE line is the cycle C_n;
  5. the graphs are pairwise non-isomorphic (a complete invariant: cycle plus AHU codes of
     the hanging rooted trees, minimised over the dihedral group);
  6. the number of lines equals U(n), the number of unlabelled connected unicyclic graphs
     (OEIS A001429), computed here by Polya counting from the rooted-tree series;
  7. each chunk's stream hashes to the SHA-256 recorded in its JSON summary.
Criteria 5 and 6 together show the list is every unicyclic graph, without trusting geng.

Usage: unicyclic_checker.py RUNS_DIR N [N ...]   (RUNS_DIR/uni/nN/c*_*.{zst,fallback,json})
"""
import glob
import hashlib
import json
import os
import subprocess
import sys
from fractions import Fraction


# ---------------------------------------------------------------- counting (A000081, A001429)

def rooted_trees(N):
    """r[k] = number of rooted unlabelled trees on k vertices (A000081), k = 0..N."""
    r = [0] * (N + 1)
    if N >= 1:
        r[1] = 1
    for n in range(1, N):
        s = 0
        for k in range(1, n + 1):
            s += sum(d * r[d] for d in range(1, k + 1) if k % d == 0) * r[n - k + 1]
        r[n + 1] = s // n
    return r


def series_mul(a, b, N):
    c = [0] * (N + 1)
    for i, x in enumerate(a):
        if x:
            for j in range(0, N + 1 - i):
                if b[j]:
                    c[i + j] += x * b[j]
    return c


def series_pow(a, e, N):
    out = [0] * (N + 1)
    out[0] = 1
    for _ in range(e):
        out = series_mul(out, a, N)
    return out


def subst(a, d, N):
    """a(x^d)."""
    out = [0] * (N + 1)
    for i, x in enumerate(a):
        if i * d <= N:
            out[i * d] += x
    return out


def phi(n):
    return sum(1 for k in range(1, n + 1) if gcd(k, n) == 1)


def gcd(a, b):
    while b:
        a, b = b, a % b
    return a


def unicyclic_counts(N):
    """U[n] for n = 0..N: sum over cycle lengths k >= 3 of the dihedral cycle index Z(D_k)
    evaluated at the rooted-tree series r(x)."""
    r = rooted_trees(N)
    U = [Fraction(0)] * (N + 1)
    for k in range(3, N + 1):
        tot = [Fraction(0)] * (N + 1)
        for d in range(1, k + 1):
            if k % d == 0:
                t = series_pow(subst(r, d, N), k // d, N)
                for i in range(N + 1):
                    tot[i] += Fraction(phi(d) * t[i], 2 * k)
        r2 = subst(r, 2, N)
        if k % 2:
            t = series_mul(r, series_pow(r2, (k - 1) // 2, N), N)
            for i in range(N + 1):
                tot[i] += Fraction(t[i], 2)
        else:
            t1 = series_mul(series_pow(r, 2, N), series_pow(r2, (k - 2) // 2, N), N)
            t2 = series_pow(r2, k // 2, N)
            for i in range(N + 1):
                tot[i] += Fraction(t1[i] + t2[i], 4)
        for i in range(N + 1):
            U[i] += tot[i]
    assert all(u.denominator == 1 for u in U)
    return [int(u) for u in U]


# ---------------------------------------------------------------- graphs

def decode_graph6(s):
    b = [c - 63 for c in s.encode()]
    if not b or any(x < 0 or x > 63 for x in b):
        raise ValueError("bad graph6")
    if b[0] < 63:
        n, b = b[0], b[1:]
    else:
        raise ValueError("n >= 63 not supported")
    bits = []
    for x in b:
        bits.extend((x >> (5 - i)) & 1 for i in range(6))
    need = n * (n - 1) // 2
    if len(bits) < need or len(b) != (need + 5) // 6 or any(bits[need:]):
        raise ValueError("bad graph6 length/padding")
    edges, k = [], 0
    for j in range(1, n):
        for i in range(j):
            if bits[k]:
                edges.append((i, j))
            k += 1
    return n, edges


def is_graceful(n, edges, labels):
    m = len(edges)
    if len(labels) != n or len(set(labels)) != n or any(not (0 <= x <= m) for x in labels):
        return False
    diffs = {abs(labels[u] - labels[v]) for u, v in edges}
    return len(diffs) == m and diffs == set(range(1, m + 1))


CODES = {}


def canon(n, edges):
    """Complete isomorphism invariant of a connected unicyclic graph. Raises if not unicyclic."""
    if len(edges) != n:
        raise ValueError("edge count %d != n" % len(edges))
    adj = [[] for _ in range(n)]
    for u, v in edges:
        if u == v:
            raise ValueError("loop")
        adj[u].append(v)
        adj[v].append(u)
    seen, stack = {0}, [0]
    while stack:
        for w in adj[stack.pop()]:
            if w not in seen:
                seen.add(w)
                stack.append(w)
    if len(seen) != n:
        raise ValueError("disconnected")
    # peel leaves: what remains is the unique cycle
    deg = [len(a) for a in adj]
    removed = [False] * n
    leaves = [v for v in range(n) if deg[v] == 1]
    order, pos = [], {}
    while leaves:
        v = leaves.pop()
        removed[v] = True
        pos[v] = len(order)
        order.append(v)
        for w in adj[v]:
            if not removed[w]:
                deg[w] -= 1
                if deg[w] == 1:
                    leaves.append(w)
    cyc = [v for v in range(n) if not removed[v]]
    if len(cyc) < 3 or any(deg[v] != 2 for v in cyc):
        raise ValueError("core is not a cycle")
    # AHU codes: process peeled vertices in peel order (children before parents)
    code = [None] * n
    kids = [[] for _ in range(n)]
    for v in order:
        key = tuple(sorted(kids[v]))
        code[v] = CODES.setdefault(key, len(CODES))
        # the parent is the unique neighbour peeled later, or on the cycle
        parents = [w for w in adj[v] if pos.get(w, n) > pos[v]]
        if len(parents) != 1:
            raise ValueError("peel structure")
        parent = parents[0]
        kids[parent].append(code[v])
    # walk the cycle
    start = cyc[0]
    walk, prev, cur = [start], None, start
    while True:
        nxt = [w for w in adj[cur] if not removed[w] and w != prev]
        w = nxt[0]
        if w == start:
            break
        walk.append(w)
        prev, cur = cur, w
        if len(walk) > len(cyc):
            raise ValueError("cycle walk failed")
    if len(walk) != len(cyc):
        raise ValueError("more than one cycle")
    seq = [CODES.setdefault(tuple(sorted(kids[v])), len(CODES)) for v in walk]
    k = len(seq)
    best = None
    for s in (seq, seq[::-1]):
        for i in range(k):
            t = tuple(s[i:] + s[:i])
            if best is None or t < best:
                best = t
    return best


# ---------------------------------------------------------------- driver

def check_n(runs, n, U):
    d = os.path.join(runs, "uni", "n%d" % n)
    jsons = sorted(glob.glob(os.path.join(d, "c*_*.json")))
    if not jsons:
        return dict(n=n, verdict="MISSING")
    mods = {json.load(open(j))["mod"] for j in jsons}
    mod = mods.pop()
    if mods or len(jsons) != mod:
        return dict(n=n, verdict="FAIL", reason="incomplete chunk set")
    seen = set()
    lines = labelled = resolved = cycles = 0
    errors = []
    for j in jsons:
        meta = json.load(open(j))
        base = j[:-5]
        fb = {}
        if os.path.exists(base + ".fallback"):
            for line in open(base + ".fallback"):
                line = line.rstrip("\n")
                if not line:
                    continue
                a, b = line.split("\t", 1)
                if a in ("NONE", "UNKNOWN"):
                    fb[b] = a
                else:
                    fb[a] = [int(x) for x in b.split()]
        raw = subprocess.run(["zstd", "-dc", base + ".zst"], capture_output=True, check=True).stdout
        if hashlib.sha256(raw).hexdigest() != meta["sha256"]:
            errors.append("sha mismatch %s" % base)
        for line in raw.decode().splitlines():
            lines += 1
            a, b = line.split("\t", 1)
            if a in ("FAIL", "NONE"):
                g6 = b
                labels = fb.get(g6)
                if not isinstance(labels, list):
                    errors.append("unresolved %s %s (fallback: %s)" % (a, g6, labels))
                    continue
                resolved += 1
            elif a == "CYCLE":
                g6, labels = b, None
            else:
                g6, labels = a, [int(x) for x in b.split()]
            try:
                gn, edges = decode_graph6(g6)
                if gn != n:
                    raise ValueError("wrong order")
                c = canon(gn, edges)
            except ValueError as e:
                errors.append("%s: %s" % (e, g6))
                continue
            if c in seen:
                errors.append("duplicate isomorphism class %s" % g6)
            seen.add(c)
            if labels is None:
                if len(c) != n:
                    errors.append("CYCLE line is not C_n: %s" % g6)
                cycles += 1
            elif not is_graceful(gn, edges, labels):
                errors.append("invalid labelling %s" % g6)
            else:
                labelled += 1
    ok = not errors and lines == U[n] and cycles == 1
    return dict(n=n, verdict="PASS" if ok else "FAIL", lines=lines, expected=U[n], graceful=labelled,
                via_fallback=resolved, cycle_lines=cycles, errors=errors[:20])


def main():
    runs = sys.argv[1]
    ns = [int(x) for x in sys.argv[2:]]
    U = unicyclic_counts(max(ns))
    bad = 0
    for n in ns:
        r = check_n(runs, n, U)
        print(json.dumps(r), flush=True)
        bad += r["verdict"] != "PASS"
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
