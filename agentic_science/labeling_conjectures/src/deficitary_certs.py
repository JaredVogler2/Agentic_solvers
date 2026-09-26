#!/usr/bin/env python3
"""Extract certificates for the trees with nonzero alpha-deficit (no alpha-labeling).

Every alpha-labeled tree is odd-graceful and super edge-magic, so the deficitary trees are
exactly the trees that the alpha-deficit data of Brinkmann et al. (DMTCS 14:1, 2012) leave
open for C1 and C2. This script pairs, line by line, the output of

    nauty-gentreeg -q -p N | labeler alpha CAP SEED      (NONE lines = deficitary trees)

with the sem and odd certificate streams for the same N (same generator order, one line per
tree). It re-checks every labeling from the definitions in ../PROBLEM.md, independently of
labeler.c and the Rust checker, and writes one TSV line per deficitary tree:

    n <TAB> parent array <TAB> odd-graceful labels <TAB> super edge-magic labels (or '-')

Usage: deficitary_certs.py --n N --alpha ALPHA.out [--odd ODD.zst] [--sem SEM.zst] --out OUT.tsv
Streams may be split into chunks; pass them in residue order separated by commas.
"""
import argparse
import io
import subprocess
import sys


def read_stream(paths):
    for p in paths.split(","):
        if p.endswith(".zst"):
            out = subprocess.run(["zstd", "-dc", p], check=True, capture_output=True).stdout
            yield from io.StringIO(out.decode())
        else:
            yield from open(p)


def edges(parents):
    return [(i + 1, p) for i, p in enumerate(parents) if p]


def is_tree(parents):
    n = len(parents)
    if sum(1 for p in parents if p == 0) != 1 or any(not 0 <= p <= n for p in parents):
        return False
    adj = {v: [] for v in range(1, n + 1)}
    for a, b in edges(parents):
        adj[a].append(b)
        adj[b].append(a)
    seen, stack = {1}, [1]
    while stack:
        for u in adj[stack.pop()]:
            if u not in seen:
                seen.add(u)
                stack.append(u)
    return len(seen) == n and len(edges(parents)) == n - 1


def odd_ok(parents, f):
    n = len(parents)
    m = n - 1
    if len(f) != n or len(set(f)) != n or any(not 0 <= x <= 2 * m - 1 for x in f):
        return False
    diffs = sorted(abs(f[a - 1] - f[b - 1]) for a, b in edges(parents))
    return diffs == list(range(1, 2 * m, 2))


def sem_ok(parents, f):
    n = len(parents)
    m = n - 1
    if sorted(f) != list(range(1, n + 1)):
        return False
    sums = sorted(f[a - 1] + f[b - 1] for a, b in edges(parents))
    return sums == list(range(sums[0], sums[0] + m))


def parse(line):
    head, _, tail = line.rstrip("\n").partition("\t")
    if head in ("NONE", "FAIL"):
        return head, [int(x) for x in tail.split()], None
    return "OK", [int(x) for x in head.split()], [int(x) for x in tail.split()]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--n", type=int, required=True)
    ap.add_argument("--alpha", required=True)
    ap.add_argument("--odd")
    ap.add_argument("--sem")
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    streams = {k: read_stream(v) if v else None for k, v in (("odd", a.odd), ("sem", a.sem))}
    rows, total = [], 0
    for line in read_stream(a.alpha):
        total += 1
        st, par, _ = parse(line)
        got = {}
        for k, s in streams.items():
            if s is None:
                continue
            st2, par2, f = parse(next(s))
            if par2 != par:
                sys.exit("line %d: tree mismatch between alpha and %s streams" % (total, k))
            got[k] = (st2, f)
        if st == "FAIL":
            sys.exit("line %d: alpha search hit its cap; deficit unknown" % total)
        if st != "NONE":
            continue
        assert len(par) == a.n and is_tree(par), par
        cols = []
        for k, ok in (("odd", odd_ok), ("sem", sem_ok)):
            if k not in got:
                cols.append("-")
                continue
            st2, f = got[k]
            if st2 != "OK" or not ok(par, f):
                sys.exit("deficitary tree %s has no valid %s certificate" % (par, k))
            cols.append(" ".join(map(str, f)))
        rows.append("%d\t%s\t%s\t%s" % (a.n, " ".join(map(str, par)), cols[0], cols[1]))
    for k, s in streams.items():
        if s is not None and next(s, None) is not None:
            sys.exit("%s stream has more lines than the alpha output" % k)
    with open(a.out, "w") as f:
        f.write("\n".join(rows) + ("\n" if rows else ""))
    print("n=%d trees=%d deficitary=%d, all certified: odd=%s sem=%s" % (
        a.n, total, len(rows), "odd" in got, "sem" in got))


if __name__ == "__main__":
    main()
