#!/usr/bin/env python3
"""Negative (and positive-control) tests for tree_label_checker on real data.

Takes a real certificate chunk (a complete single-chunk n), corrupts it in many
ways, runs the checker on every variant and asserts the precise outcome.

Expected outcomes are decided here independently of the checker:
  * labelings are judged by a naive, literal Python implementation of the two
    definitions;
  * tree isomorphism is judged by a different canonical form from the one the
    checker uses: the minimum, over ALL choices of root, of the rooted AHU
    string (the checker roots at the centre and encodes bits).

Usage:
  negative_tests.py --checker BIN --prop sem|odd --n N --input FILE.zst --workdir DIR [--seed S]
Prints one JSON object per test and a final summary line; exit 0 iff all pass.
"""
import argparse
import hashlib
import json
import os
import random
import subprocess
import sys


# ----------------------------------------------------------------- parsing

def parse(line):
    a, b = line.split("\t")
    return [int(x) for x in a.split(" ")], [int(x) for x in b.split(" ")]


def fmt(parents, labels):
    return " ".join(map(str, parents)) + "\t" + " ".join(map(str, labels))


def edges_of(parents):
    return [(i + 1, p) for i, p in enumerate(parents) if p != 0]


def is_tree(parents):
    n = len(parents)
    if sum(1 for p in parents if p == 0) != 1:
        return False
    if any(p < 0 or p > n or p == i + 1 for i, p in enumerate(parents)):
        return False
    adj = {v: [] for v in range(1, n + 1)}
    for a, b in edges_of(parents):
        adj[a].append(b)
        adj[b].append(a)
    seen = {1}
    stack = [1]
    while stack:
        v = stack.pop()
        for u in adj[v]:
            if u not in seen:
                seen.add(u)
                stack.append(u)
    return len(seen) == n


# ----------------------------------------------------------------- definitions

def naive_valid(prop, parents, labels):
    n = len(parents)
    m = n - 1
    if len(labels) != n or not is_tree(parents):
        return False
    e = edges_of(parents)
    f = lambda v: labels[v - 1]
    if prop == "sem":
        if sorted(labels) != list(range(1, n + 1)):
            return False
        sums = sorted(f(a) + f(b) for a, b in e)
        return all(sums[i] == sums[0] + i for i in range(m))
    else:
        if any(x < 0 or x > 2 * m - 1 for x in labels) or len(set(labels)) != n:
            return False
        return {abs(f(a) - f(b)) for a, b in e} == set(range(1, 2 * m, 2))


# ----------------------------------------------------------------- isomorphism

def min_over_roots_form(parents):
    """Canonical string: min over every root r of the rooted AHU string."""
    n = len(parents)
    adj = {v: [] for v in range(1, n + 1)}
    for a, b in edges_of(parents):
        adj[a].append(b)
        adj[b].append(a)

    def rooted(v, par):
        return "(" + "".join(sorted(rooted(u, v) for u in adj[v] if u != par)) + ")"

    return min(rooted(r, 0) for r in range(1, n + 1))


def relabel(parents, labels, rng):
    """Random vertex renumbering and random new root; labels move with vertices."""
    n = len(parents)
    perm = list(range(1, n + 1))
    rng.shuffle(perm)  # old v -> new perm[v-1]
    adj = {v: [] for v in range(1, n + 1)}
    for a, b in edges_of(parents):
        x, y = perm[a - 1], perm[b - 1]
        adj[x].append(y)
        adj[y].append(x)
    root = rng.randint(1, n)
    newpar = [None] * (n + 1)
    newpar[root] = 0
    queue = [root]
    for v in queue:
        for u in adj[v]:
            if newpar[u] is None:
                newpar[u] = v
                queue.append(u)
    newlab = [None] * n
    for v in range(1, n + 1):
        newlab[perm[v - 1] - 1] = labels[v - 1]
    return newpar[1:], newlab


# ----------------------------------------------------------------- runner

class Runner:
    def __init__(self, checker, prop, n, workdir):
        self.checker, self.prop, self.n, self.workdir = checker, prop, n, workdir
        self.results = []

    def run_checker(self, text, prop=None, n=None):
        path = os.path.join(self.workdir, "variant.txt")
        with open(path, "wb") as fh:
            fh.write(text)
        with open(path, "rb") as fh:
            cp = subprocess.run(
                ["nice", "-n", "10", self.checker, prop or self.prop, str(n or self.n)],
                stdin=fh, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
            )
        rep = json.loads(cp.stdout.decode().strip().splitlines()[-1])
        return cp.returncode, rep

    def expect(self, name, text, conditions, prop=None, n=None, note=""):
        code, rep = self.run_checker(text, prop, n)
        failed = []
        for key, want in conditions.items():
            if key == "exit":
                got = code
            elif key.startswith("cat:"):
                got = rep["invalid_by_category"][key[4:]]
            else:
                got = rep[key]
            if callable(want):
                ok = want(got)
            else:
                ok = got == want
            if not ok:
                failed.append(f"{key}: got {got!r}")
        res = {
            "test": name,
            "property": prop or self.prop,
            "n": n or self.n,
            "ok": not failed,
            "verdict": rep["verdict"],
            "exit": code,
            "lines": rep["lines"],
            "invalid": rep["invalid"],
            "duplicates": rep["duplicates"],
            "complete": rep["complete"],
            "first_reason": rep["invalid_examples"][0]["reason"] if rep["invalid_examples"] else None,
            "note": note,
        }
        if failed:
            res["mismatch"] = failed
        self.results.append(res)
        print(json.dumps(res), flush=True)
        return rep


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--checker", required=True)
    ap.add_argument("--prop", required=True, choices=["sem", "odd"])
    ap.add_argument("--n", type=int, required=True)
    ap.add_argument("--input", required=True)
    ap.add_argument("--workdir", required=True)
    ap.add_argument("--seed", type=int, default=1)
    args = ap.parse_args()
    os.makedirs(args.workdir, exist_ok=True)
    rng = random.Random(args.seed)
    prop, n = args.prop, args.n
    m = n - 1

    raw = subprocess.run(["zstd", "-dc", args.input], stdout=subprocess.PIPE, check=True).stdout
    lines = raw.decode().split("\n")
    assert lines[-1] == "", "input must end with a newline"
    lines = lines[:-1]
    t = len(lines)
    recs = [parse(l) for l in lines]
    enc = lambda ls: ("\n".join(ls) + "\n").encode()

    # --- independent sanity of the base file (Python only)
    assert all(naive_valid(prop, p, f) for p, f in recs), "base file has an invalid line (naive check)"
    forms = [min_over_roots_form(p) for p, _ in recs]
    assert len(set(forms)) == t, "base file has isomorphic duplicates (min-over-roots form)"
    form_index = {fm: i for i, fm in enumerate(forms)}

    R = Runner(args.checker, prop, n, args.workdir)
    PASS = {"exit": 0, "verdict": "PASS"}
    FAIL = {"exit": 1, "verdict": "FAIL"}

    # 0. positive controls
    R.expect("base_file_passes", raw, dict(PASS, lines=t, expected=t, sha256=hashlib.sha256(raw).hexdigest()),
             note="unmodified chunk; checker sha256 must equal hashlib")
    shuffled = lines[:]
    rng.shuffle(shuffled)
    R.expect("control_shuffled_order", enc(shuffled), PASS, note="line order is irrelevant")
    i = rng.randrange(t)
    p2, f2 = relabel(*recs[i], rng)
    assert naive_valid(prop, p2, f2)
    v = lines[:]
    v[i] = fmt(p2, f2)
    R.expect("control_relabel_same_tree", enc(v), PASS,
             note=f"line {i+1} replaced by a random renumbering/re-rooting of itself")
    R.expect("control_no_final_newline", raw[:-1], dict(PASS, unterminated_final_line=True))

    # 1. swap two labels so that the labeling breaks
    for trial in range(3):
        i = rng.randrange(t)
        p, f = recs[i]
        pairs = [(a, b) for a in range(n) for b in range(a + 1, n)]
        rng.shuffle(pairs)
        for a, b in pairs:
            g = f[:]
            g[a], g[b] = g[b], g[a]
            if not naive_valid(prop, p, g):
                break
        else:
            continue
        v = lines[:]
        v[i] = fmt(p, g)
        R.expect(f"swap_two_labels_{trial}", enc(v),
                 dict(FAIL, invalid=1, **{"cat:bad_labeling": 1}, complete=True, duplicates=0),
                 note=f"line {i+1}: labels of vertices {a+1},{b+1} swapped")

    # 2a. change a parent so the parent pointers form a cycle
    i = rng.randrange(t)
    p, f = recs[i]
    q = p[:]
    # find a vertex v with a child c; make v's parent c  (v != root)
    cands = [(v, c) for c in range(1, n + 1) for v in [p[c - 1]] if v != 0 and p[v - 1] != 0]
    v0, c0 = rng.choice(cands)
    q[v0 - 1] = c0
    assert not is_tree(q)
    w = lines[:]
    w[i] = fmt(q, f)
    R.expect("change_parent_makes_cycle", enc(w), dict(FAIL, invalid=1, **{"cat:not_a_tree": 1}),
             note=f"line {i+1}: parent of {v0} set to its child {c0}")

    # 2b/2c. move a leaf to another vertex (still a tree). Outcome predicted by
    # the naive labeling check and the min-over-roots isomorphism form.
    done_b = done_c = done_d = False
    for attempt in range(20000):
        if done_b and done_c and done_d:
            break
        i = rng.randrange(t)
        p, f = recs[i]
        children = {v: 0 for v in range(1, n + 1)}
        for x in p:
            if x:
                children[x] += 1
        leaves = [v for v in range(1, n + 1) if children[v] == 0 and p[v - 1] != 0]
        v0 = rng.choice(leaves)
        w0 = rng.randint(1, n)
        if w0 in (v0, p[v0 - 1]):
            continue
        q = p[:]
        q[v0 - 1] = w0
        assert is_tree(q)
        still_valid = naive_valid(prop, q, f)
        new_form = min_over_roots_form(q)
        same_as_original = new_form == forms[i]
        vv = lines[:]
        vv[i] = fmt(q, f)
        if not still_valid and not done_b:
            done_b = True
            R.expect("change_parent_move_leaf_labels_break", enc(vv),
                     dict(FAIL, invalid=1, **{"cat:bad_labeling": 1}),
                     note=f"line {i+1}: leaf {v0} re-attached to {w0}; labeling no longer valid")
        elif still_valid and not same_as_original and not done_c:
            done_c = True
            j = form_index[new_form]
            R.expect("change_parent_move_leaf_still_valid_duplicate", enc(vv),
                     dict(FAIL, invalid=0, duplicates=1, complete=True, all_distinct=False),
                     note=f"line {i+1}: leaf {v0} re-attached to {w0}; labeling still valid, tree now isomorphic to line {j+1}")
        elif still_valid and same_as_original and not done_d:
            done_d = True
            R.expect("control_move_leaf_same_tree", enc(vv), PASS,
                     note=f"line {i+1}: leaf {v0} re-attached to {w0}; still a valid certificate of the same tree")

    # 3. duplicate a line / 4. drop a line
    i = rng.randrange(t)
    v = lines[:i + 1] + [lines[i]] + lines[i + 1:]
    R.expect("duplicate_line", enc(v), dict(FAIL, lines=t + 1, duplicates=1, complete=False, invalid=0),
             note=f"line {i+1} repeated")
    i = rng.randrange(t)
    v = lines[:i] + lines[i + 1:]
    R.expect("drop_line", enc(v), dict(FAIL, lines=t - 1, duplicates=0, complete=False, invalid=0),
             note=f"line {i+1} removed")

    # 5. FAIL / NONE lines
    i = rng.randrange(t)
    pa = lines[i].split("\t")[0]
    R.expect("add_fail_line", enc(lines + ["FAIL\t" + pa]),
             dict(FAIL, lines=t + 1, invalid=1, **{"cat:fail_or_none": 1}))
    v = lines[:]
    v[i] = "FAIL\t" + pa
    R.expect("replace_line_by_fail", enc(v), dict(FAIL, lines=t, invalid=1, **{"cat:fail_or_none": 1}, complete=True))
    v[i] = "NONE\t" + pa
    R.expect("replace_line_by_none", enc(v), dict(FAIL, lines=t, invalid=1, **{"cat:fail_or_none": 1}))

    # 6. isomorphic duplicate: line j replaced by a renumbered copy of line i
    i, j = rng.sample(range(t), 2)
    while True:
        p2, f2 = relabel(*recs[i], rng)
        if fmt(p2, f2) != lines[i]:
            break
    assert naive_valid(prop, p2, f2) and min_over_roots_form(p2) == forms[i]
    v = lines[:]
    v[j] = fmt(p2, f2)
    R.expect("isomorphic_duplicate_replaces_other_tree", enc(v),
             dict(FAIL, lines=t, invalid=0, duplicates=1, complete=True, all_distinct=False),
             note=f"line {j+1} replaced by renumbered copy of line {i+1}: count right, all valid, one tree missing")

    # 7. out of range / non-injective labels
    i = rng.randrange(t)
    p, f = recs[i]
    g = f[:]
    g[rng.randrange(n)] = (n + 1) if prop == "sem" else 2 * m
    v = lines[:]
    v[i] = fmt(p, g)
    R.expect("label_out_of_range", enc(v), dict(FAIL, invalid=1, **{"cat:bad_labeling": 1}))
    if prop == "sem":
        g = f[:]
        g[g.index(1)] = 0  # 0 is not a sem label (range 1..n)
        v[i] = fmt(p, g)
        R.expect("sem_label_zero", enc(v), dict(FAIL, invalid=1, **{"cat:bad_labeling": 1}))
    g = f[:]
    a, b = rng.sample(range(n), 2)
    g[a] = g[b]
    v[i] = fmt(p, g)
    R.expect("labels_not_injective", enc(v), dict(FAIL, invalid=1, **{"cat:bad_labeling": 1}))
    # labels of another tree
    i, j = rng.sample(range(t), 2)
    g = recs[j][1]
    if not naive_valid(prop, recs[i][0], g):
        v = lines[:]
        v[i] = fmt(recs[i][0], g)
        R.expect("labels_from_other_line", enc(v), dict(FAIL, invalid=1, **{"cat:bad_labeling": 1}))

    # 8. structural / tree errors
    i = rng.randrange(t)
    p, f = recs[i]
    q = p[:]
    q[q.index(0)] = 1 if q.index(0) != 0 else 2  # remove the root -> no zero entry
    if not is_tree(q):
        v = lines[:]
        v[i] = fmt(q, f)
        R.expect("no_root", enc(v), dict(FAIL, invalid=1, **{"cat:not_a_tree": 1}))
    q = p[:]
    k = next(x for x in range(n) if q[x] != 0)
    q[k] = 0
    v = lines[:]
    v[i] = fmt(q, f)
    R.expect("two_roots", enc(v), dict(FAIL, invalid=1, **{"cat:not_a_tree": 1}))
    q = p[:]
    q[k] = n + 1
    v[i] = fmt(q, f)
    R.expect("parent_out_of_range", enc(v), dict(FAIL, invalid=1, **{"cat:not_a_tree": 1}))

    # 9. formatting errors
    i = rng.randrange(t)
    base = lines[i]
    for name, bad in [
        ("trailing_space", base + " "),
        ("carriage_return", base + "\r"),
        ("double_space", base.replace(" ", "  ", 1)),
        ("leading_zero", base.replace("\t", "\t0", 1) if not base.split("\t")[1].startswith("0") else base.replace("\t0", "\t00", 1)),
        ("missing_tab", base.replace("\t", " ")),
        ("extra_tab", base + "\t"),
        ("one_label_missing", base.rsplit(" ", 1)[0]),
        ("one_parent_missing", base.split(" ", 1)[1]),
        ("blank_line", ""),
    ]:
        v = lines[:]
        v[i] = bad
        R.expect("format_" + name, enc(v), dict(FAIL, invalid=1, **{"cat:malformed": 1}))
    # a valid-looking line for n+1 vertices appended
    R.expect("line_with_n_plus_1_vertices", enc(lines + [" ".join(["0"] + [str(x) for x in range(1, n + 1)]) + "\t" +
                                                         " ".join(str(x) for x in range(1, n + 2))]),
             dict(FAIL, lines=t + 1, invalid=1, **{"cat:malformed": 1}))
    # stream truncated in the middle of the last line
    cut = raw[:-1].rsplit(b" ", 2)[0]
    R.expect("truncated_stream", cut, dict(FAIL, invalid=1, **{"cat:malformed": 1}))
    # two chunks glued without a newline
    R.expect("concatenation_missing_newline", raw[:-1] + raw, dict(FAIL, lines=2 * t - 1, **{"cat:malformed": 1}))
    # empty input
    R.expect("empty_input", b"", dict(FAIL, lines=0, complete=False))

    # 10. wrong claims about the whole file
    R.expect("wrong_n_argument", raw, dict(FAIL, invalid=t, **{"cat:malformed": t}), n=n + 1)
    other = "odd" if prop == "sem" else "sem"
    R.expect("wrong_property_argument", raw, dict(FAIL, invalid=lambda x: x > 0), prop=other)

    ok = all(r["ok"] for r in R.results)
    print(json.dumps({"summary": True, "property": prop, "n": n, "tests": len(R.results),
                      "passed": sum(r["ok"] for r in R.results), "all_ok": ok}))
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
