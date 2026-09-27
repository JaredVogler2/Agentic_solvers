#!/usr/bin/env python3
"""Python reference implementation / test-data generator for unicyclic_checker.

Written independently of the Rust checker (and of the search code it checks).
Uses only brute force, suitable for small n.

Subcommands
  geng N                  list connected unicyclic graphs on N vertices (nauty-geng)
  brute-count N           count iso classes of labeled connected unicyclic graphs by
                          brute force over edge sets + brute-force canonical form
  gen-certs N OUTDIR      write a valid certificate set: OUTDIR/n{N}_c{k}.zst chunks
                          and OUTDIR/n{N}.fallback (random vertex relabelings, some
                          graphs routed through NONE/FAIL + fallback)
  labelings N OUT         write every injective map V->{0..N} for every graph
                          (lines '<g6> TAB <labels>') and OUT.expected (1/0 verdicts)
  check N --streams .. --fallbacks ..
                          independent reference checker (brute-force canonical form,
                          count compared against nauty-geng); prints PASS/FAIL
"""
import itertools
import json
import random
import subprocess
import sys
from collections import deque


# ----------------------------------------------------------------- graph6
def g6_decode(s):
    b = s.encode()
    if not b or any(c < 63 or c > 126 for c in b):
        raise ValueError("bad graph6 bytes")
    if b[0] != 126:
        n, pos = b[0] - 63, 1
    elif len(b) > 1 and b[1] != 126:
        n = ((b[1] - 63) << 12) | ((b[2] - 63) << 6) | (b[3] - 63)
        pos = 4
    else:
        n = 0
        for k in range(2, 8):
            n = (n << 6) | (b[k] - 63)
        pos = 8
    nbits = n * (n - 1) // 2
    nbytes = (nbits + 5) // 6
    if len(b) != pos + nbytes:
        raise ValueError("bad graph6 length")
    bits = []
    for c in b[pos:]:
        v = c - 63
        bits.extend((v >> (5 - i)) & 1 for i in range(6))
    if any(bits[nbits:]):
        raise ValueError("nonzero padding")
    edges = []
    k = 0
    for j in range(1, n):
        for i in range(j):
            if bits[k]:
                edges.append((i, j))
            k += 1
    return n, edges


def g6_encode(n, edges):
    assert n < 63
    es = {(min(a, b), max(a, b)) for a, b in edges}
    bits = [1 if (i, j) in es else 0 for j in range(1, n) for i in range(j)]
    while len(bits) % 6:
        bits.append(0)
    out = [chr(n + 63)]
    for k in range(0, len(bits), 6):
        v = 0
        for x in bits[k:k + 6]:
            v = (v << 1) | x
        out.append(chr(v + 63))
    return "".join(out)


# ----------------------------------------------------------------- basics
def connected(n, edges):
    adj = [[] for _ in range(n)]
    for a, b in edges:
        adj[a].append(b)
        adj[b].append(a)
    seen = {0}
    q = deque([0])
    while q:
        v = q.popleft()
        for w in adj[v]:
            if w not in seen:
                seen.add(w)
                q.append(w)
    return len(seen) == n


def is_cycle(n, edges):
    deg = [0] * n
    for a, b in edges:
        deg[a] += 1
        deg[b] += 1
    return n >= 3 and all(d == 2 for d in deg) and connected(n, edges)


def is_graceful(n, edges, f):
    m = len(edges)
    if len(f) != n or len(set(f)) != n or any(x < 0 or x > m for x in f):
        return False
    return sorted(abs(f[a] - f[b]) for a, b in edges) == list(range(1, m + 1))


def brute_canon(n, edges):
    best = None
    for p in itertools.permutations(range(n)):
        key = tuple(sorted((min(p[a], p[b]), max(p[a], p[b])) for a, b in edges))
        if best is None or key < best:
            best = key
    return best


def find_graceful(n, edges, seed=0):
    """Backtracking over vertices in BFS order with randomized value order and
    restarts under a growing node budget; returns a labeling or None (only for
    ungraceful graphs, where the final unbounded attempt exhausts the search)."""
    m = len(edges)
    adj = [[] for _ in range(n)]
    for a, b in edges:
        adj[a].append(b)
        adj[b].append(a)
    rng = random.Random(seed)

    def attempt(budget):
        root = rng.randrange(n)
        order, seen = [], {root}
        q = deque([root])
        while q:
            v = q.popleft()
            order.append(v)
            nb = list(adj[v])
            rng.shuffle(nb)
            for w in nb:
                if w not in seen:
                    seen.add(w)
                    q.append(w)
        pos = {v: i for i, v in enumerate(order)}
        f = [-1] * n
        used = [False] * (m + 1)
        dused = [False] * (m + 1)
        vals = list(range(m + 1))
        rng.shuffle(vals)
        nodes = [0]

        def rec(k):
            if k == n:
                return True
            nodes[0] += 1
            if budget is not None and nodes[0] > budget:
                raise TimeoutError
            v = order[k]
            for x in vals:
                if used[x]:
                    continue
                ds = [abs(x - f[w]) for w in adj[v] if pos[w] < k]
                if any(d == 0 or dused[d] for d in ds) or len(set(ds)) != len(ds):
                    continue
                used[x] = True
                f[v] = x
                for d in ds:
                    dused[d] = True
                if rec(k + 1):
                    return True
                for d in ds:
                    dused[d] = False
                used[x] = False
                f[v] = -1
            return False

        return list(f) if rec(0) else None

    budget = 2000
    for _ in range(40):
        try:
            return attempt(budget)
        except TimeoutError:
            budget = int(budget * 1.5)
    return attempt(None)


def geng(n):
    out = subprocess.run(["nauty-geng", "-q", "-c", str(n), "%d:%d" % (n, n)],
                         check=True, capture_output=True, text=True).stdout
    return [l for l in out.split("\n") if l]


def relabel(n, edges, rng):
    p = list(range(n))
    rng.shuffle(p)
    return [(p[a], p[b]) for a, b in edges], p


# ----------------------------------------------------------------- commands
def cmd_brute_count(n):
    pairs = [(i, j) for j in range(n) for i in range(j)]
    classes = set()
    for es in itertools.combinations(pairs, n):
        if connected(n, es):
            classes.add(brute_canon(n, es))
    print(len(classes))


def cmd_gen_certs(n, outdir, chunks=3, seed=1, frac=0.2):
    import os
    rng = random.Random(seed * 1000 + n)
    os.makedirs(outdir, exist_ok=True)
    lines, fb = [], []
    for g6 in geng(n):
        gn, edges = g6_decode(g6)
        es, _ = relabel(n, edges, rng)
        h6 = g6_encode(n, es)
        if is_cycle(n, es):
            lines.append("CYCLE\t" + h6)
            continue
        f = find_graceful(n, es)
        assert f is not None, "no graceful labeling found for " + h6
        assert is_graceful(n, es, f)
        if rng.random() < frac:
            lines.append(rng.choice(["NONE", "FAIL"]) + "\t" + h6)
            es2, _ = relabel(n, es, rng)          # isomorphic copy, other graph6
            f2 = find_graceful(n, es2)
            fb.append(g6_encode(n, es2) + "\t" + " ".join(map(str, f2)))
        else:
            lines.append(h6 + "\t" + " ".join(map(str, f)))
    rng.shuffle(lines)
    some = next((l.split("\t")[0] for l in lines if not l.startswith(("CYCLE", "NONE", "FAIL"))), None)
    if some:
        fb.append("UNKNOWN\t" + some)   # unresolved fallback entry (harmless)
    paths = []
    for c in range(chunks):
        part = lines[c::chunks]
        p = "%s/n%d_c%d.zst" % (outdir, n, c)
        subprocess.run(["zstd", "-q", "-f", "-o", p], input="".join(l + "\n" for l in part),
                       text=True, check=True)
        paths.append(p)
    fp = "%s/n%d.fallback" % (outdir, n)
    with open(fp, "w") as fh:
        fh.write("".join(l + "\n" for l in fb if l))
    print(json.dumps({"n": n, "streams": paths, "fallback": fp, "lines": len(lines),
                      "fallback_lines": len(fb)}))


def cmd_labelings(n, out):
    with open(out, "w") as fh, open(out + ".expected", "w") as ex:
        for g6 in geng(n):
            _, edges = g6_decode(g6)
            for f in itertools.permutations(range(n + 1), n):
                fh.write(g6 + "\t" + " ".join(map(str, f)) + "\n")
                ex.write("1\n" if is_graceful(n, edges, f) else "0\n")
            # a few malformed ones: wrong count, out of range, repeated label
            for f in ([0] * n, list(range(n - 1)), list(range(1, n + 1))[:-1] + [n + 1]):
                fh.write(g6 + "\t" + " ".join(map(str, f)) + "\n")
                ex.write("0\n")


def read_lines(p):
    if p.endswith(".zst"):
        data = subprocess.run(["zstd", "-dc", p], check=True, capture_output=True, text=True).stdout
    else:
        data = open(p).read()
    return [l for l in data.split("\n") if l]


def cmd_check(n, streams, fallbacks):
    errors = []
    ok_fb = set()
    for p in fallbacks:
        for l in read_lines(p):
            tag, rest = l.split("\t", 1)
            if tag in ("NONE", "UNKNOWN", "FAIL"):
                continue
            gn, es = g6_decode(tag)
            if gn != n or len(es) != n or not connected(n, es):
                errors.append("bad fallback graph " + tag)
                continue
            f = list(map(int, rest.split()))
            if is_graceful(n, es, f):
                ok_fb.add(brute_canon(n, es))
            else:
                errors.append("bad fallback labeling " + tag)
    seen = set()
    for p in streams:
        for l in read_lines(p):
            a, b = l.split("\t", 1)
            g6 = b if a in ("CYCLE", "NONE", "FAIL") else a
            try:
                gn, es = g6_decode(g6)
            except Exception as e:  # noqa
                errors.append("parse " + g6)
                continue
            if gn != n or len(es) != n or not connected(n, es):
                errors.append("not unicyclic on n vertices: " + g6)
                continue
            k = brute_canon(n, es)
            if k in seen:
                errors.append("duplicate " + g6)
                continue
            seen.add(k)
            if a == "CYCLE" or (a in ("NONE", "FAIL") and is_cycle(n, es) and k not in ok_fb):
                if not is_cycle(n, es):
                    errors.append("CYCLE line not a cycle " + g6)
                elif n % 4 in (0, 3):
                    # independent construction: brute-force search on the cycle
                    f = find_graceful(n, es)
                    if f is None or not is_graceful(n, es, f):
                        errors.append("no graceful labeling of C_n found")
            elif a in ("NONE", "FAIL"):
                if k not in ok_fb:
                    errors.append("unresolved " + g6)
            else:
                if not is_graceful(n, es, list(map(int, b.split()))):
                    errors.append("bad labeling " + g6)
    expected = len(geng(n))
    if len(seen) != expected:
        errors.append("count %d != geng %d" % (len(seen), expected))
    print(json.dumps({"n": n, "verdict": "PASS" if not errors else "FAIL",
                      "distinct": len(seen), "expected_geng": expected, "errors": errors[:10]}))
    return 0 if not errors else 1


def main(argv):
    cmd = argv[0]
    if cmd == "geng":
        print("\n".join(geng(int(argv[1]))))
    elif cmd == "brute-count":
        cmd_brute_count(int(argv[1]))
    elif cmd == "gen-certs":
        cmd_gen_certs(int(argv[1]), argv[2])
    elif cmd == "labelings":
        cmd_labelings(int(argv[1]), argv[2])
    elif cmd == "check":
        n = int(argv[1])
        st, fb = [], []
        i = 2
        while i < len(argv):
            if argv[i] == "--streams":
                st += [x for x in argv[i + 1].split(",") if x]
            elif argv[i] == "--fallbacks":
                fb += [x for x in argv[i + 1].split(",") if x]
            i += 2
        return cmd_check(n, st, fb)
    else:
        print(__doc__)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
