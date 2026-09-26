#!/usr/bin/env python3
"""Canonical-key invariance on real data.

For every tree in a certificate chunk, produce a random renumbering of its
vertices with a random new root (Python), compute canonical keys of the
original and of the renumbered parent arrays with `tree_label_checker canon n`,
and require: key(original) == key(renumbered) on every line, and the number of
distinct keys equals the number of lines (the chunk holds distinct trees).

Usage: invariance_test.py --checker BIN --n N --input FILE.zst [--copies K] [--seed S]
"""
import argparse
import json
import random
import subprocess
import sys


def relabel(parents, rng):
    n = len(parents)
    perm = list(range(1, n + 1))
    rng.shuffle(perm)
    adj = {v: [] for v in range(1, n + 1)}
    for i, p in enumerate(parents):
        if p:
            a, b = perm[i], perm[p - 1]
            adj[a].append(b)
            adj[b].append(a)
    root = rng.randint(1, n)
    newpar = [None] * (n + 1)
    newpar[root] = 0
    queue = [root]
    for v in queue:
        for u in adj[v]:
            if newpar[u] is None:
                newpar[u] = v
                queue.append(u)
    return newpar[1:]


def canon(checker, n, arrays):
    text = ("\n".join(" ".join(map(str, p)) for p in arrays) + "\n").encode()
    out = subprocess.run(["nice", "-n", "10", checker, "canon", str(n)], input=text,
                         stdout=subprocess.PIPE, check=True).stdout.decode().splitlines()
    return [line.split("\t")[0] for line in out]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--checker", required=True)
    ap.add_argument("--n", type=int, required=True)
    ap.add_argument("--input", required=True)
    ap.add_argument("--copies", type=int, default=1)
    ap.add_argument("--seed", type=int, default=5)
    args = ap.parse_args()
    rng = random.Random(args.seed)
    raw = subprocess.run(["zstd", "-dc", args.input], stdout=subprocess.PIPE, check=True).stdout.decode()
    parents = [[int(x) for x in line.split("\t")[0].split(" ")] for line in raw.splitlines()]
    base = canon(args.checker, args.n, parents)
    ok = "ERROR" not in base and len(set(base)) == len(base)
    mismatches = 0
    for c in range(args.copies):
        moved = [relabel(p, rng) for p in parents]
        keys = canon(args.checker, args.n, moved)
        mismatches += sum(1 for a, b in zip(base, keys) if a != b) + abs(len(base) - len(keys))
    res = {"n": args.n, "trees": len(parents), "distinct_keys": len(set(base)), "renumbered_copies": args.copies,
           "key_mismatches": mismatches, "ok": ok and mismatches == 0}
    print(json.dumps(res))
    sys.exit(0 if res["ok"] else 1)


if __name__ == "__main__":
    main()
