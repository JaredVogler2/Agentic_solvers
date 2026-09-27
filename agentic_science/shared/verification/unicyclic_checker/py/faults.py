#!/usr/bin/env python3
"""Build fault-injection (and extra positive) test cases from a valid certificate set.

usage: faults.py N STREAM_DIR OUTDIR
Reads STREAM_DIR/n{N}_c*.zst and STREAM_DIR/n{N}.fallback (from reference.py gen-certs),
writes OUTDIR/<case>/{stream.txt,fallback.txt,args,expect} where `expect` is either
PASS or FAIL:<error category the Rust checker must report>.
"""
import glob
import os
import random
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reference import (g6_decode, g6_encode, is_graceful, is_cycle, relabel,  # noqa: E402
                       find_graceful, read_lines)


def main(n, sdir, out):
    rng = random.Random(99)
    stream = []
    for p in sorted(glob.glob("%s/n%d_c*.zst" % (sdir, n))):
        stream += read_lines(p)
    fb = read_lines("%s/n%d.fallback" % (sdir, n))
    labeled = [i for i, l in enumerate(stream) if not l.startswith(("CYCLE", "NONE", "FAIL"))]
    nones = [i for i, l in enumerate(stream) if l.startswith(("NONE", "FAIL"))]
    cyc = [i for i, l in enumerate(stream) if l.startswith("CYCLE")][0]
    cases = {}

    def case(name, s, f=None, expect="PASS", args=""):
        cases[name] = (s, fb if f is None else f, expect, args)

    def lab(i):
        g6, ls = stream[i].split("\t")
        return g6, list(map(int, ls.split()))

    def with_line(i, new):
        s = list(stream)
        s[i] = new
        return s

    i0 = labeled[0]
    g6, f = lab(i0)
    _, es = g6_decode(g6)
    case("baseline", stream)
    # (b) corrupted labels
    bad = list(f)
    bad[1] = bad[0]
    case("corrupt_label_duplicate_value", with_line(i0, g6 + "\t" + " ".join(map(str, bad))),
         expect="FAIL:invalid_labeling")
    while True:
        p = list(f)
        rng.shuffle(p)
        if not is_graceful(n, es, p):
            break
    case("corrupt_label_permuted", with_line(i0, g6 + "\t" + " ".join(map(str, p))),
         expect="FAIL:invalid_labeling")
    bad = list(f)
    bad[bad.index(max(bad))] = n + 1
    case("label_out_of_range", with_line(i0, g6 + "\t" + " ".join(map(str, bad))),
         expect="FAIL:invalid_labeling")
    case("too_few_labels", with_line(i0, g6 + "\t" + " ".join(map(str, f[:-1]))),
         expect="FAIL:invalid_labeling")
    case("non_numeric_label", with_line(i0, g6 + "\t" + " ".join(map(str, f[:-1])) + " x"),
         expect="FAIL:invalid_labeling")
    # (e) duplicates
    es2, perm = relabel(n, es, rng)
    f2 = [0] * n
    for v in range(n):
        f2[perm[v]] = f[v]
    assert is_graceful(n, es2, f2)
    case("duplicate_isomorphic_copy",
         stream + [g6_encode(n, es2) + "\t" + " ".join(map(str, f2))],
         expect="FAIL:duplicate_graph")
    case("duplicate_exact_line", stream + [stream[i0]], expect="FAIL:duplicate_graph")
    # (f) missing graph
    case("missing_graph", stream[:i0] + stream[i0 + 1:], expect="FAIL:count_mismatch")
    case("missing_cycle", stream[:cyc] + stream[cyc + 1:], expect="FAIL:cycle_missing")
    # (a) wrong n / non-connected / tree / garbage
    case("wrong_n_cli", stream, expect="FAIL:wrong_vertex_count", args="--n %d" % (n + 1))
    big_es = [(i, (i + 1) % (n + 1)) for i in range(n + 1)]
    case("wrong_n_line", with_line(i0, "CYCLE\t" + g6_encode(n + 1, big_es)),
         expect="FAIL:wrong_vertex_count")
    # disconnected with n edges: C_a + C_b
    a = 3 if n >= 6 else None
    if a:
        b = n - a
        des = [(i, (i + 1) % a) for i in range(a)] + [(a + i, a + (i + 1) % b) for i in range(b)]
        case("disconnected_n_edges",
             with_line(i0, g6_encode(n, des) + "\t" + " ".join(map(str, range(n)))),
             expect="FAIL:disconnected")
    path = [(i, i + 1) for i in range(n - 1)]
    pf = find_graceful(n, path)  # graceful tree labeling (m = n-1)
    case("tree_instead_of_unicyclic", with_line(i0, g6_encode(n, path) + "\t" + " ".join(map(str, pf))),
         expect="FAIL:wrong_edge_count")
    case("garbage_graph6", with_line(i0, "F@@@@\t" + " ".join(map(str, f))),
         expect="FAIL:parse_error")
    case("no_tab", with_line(i0, g6 + " " + " ".join(map(str, f))), expect="FAIL:parse_error")
    # (c) CYCLE line on a non-cycle
    case("cycle_line_on_non_cycle", with_line(i0, "CYCLE\t" + g6), expect="FAIL:cycle_line_not_cycle")
    # (d) NONE without fallback; fallback for a different graph; invalid fallback
    case("none_without_fallback", with_line(i0, "NONE\t" + g6), expect="FAIL:unresolved_fail_none")
    case("fail_without_fallback", with_line(i0, "FAIL\t" + g6), expect="FAIL:unresolved_fail_none")
    if nones:
        j = nones[0]
        ng6 = stream[j].split("\t")[1]
        from reference import brute_canon
        _, nes = g6_decode(ng6)
        key = brute_canon(n, nes)
        keep = [l for l in fb if l.startswith(("UNKNOWN", "NONE"))
                or brute_canon(n, g6_decode(l.split("\t")[0])[1]) != key]
        case("fallback_removed", stream, f=keep, expect="FAIL:unresolved_fail_none")
        other = keep + [stream[i0]]      # a valid labeling of a DIFFERENT graph
        case("fallback_for_different_graph", stream, f=other, expect="FAIL:unresolved_fail_none")
        badfb = []
        for l in fb:
            if not l.startswith(("UNKNOWN", "NONE")) and brute_canon(n, g6_decode(l.split("\t")[0])[1]) == key:
                h6, ls = l.split("\t")
                v = list(map(int, ls.split()))
                v[0], v[1] = v[1], v[0]
                _, hes = g6_decode(h6)
                if is_graceful(n, hes, v):
                    v[0] = v[1]
                l = h6 + "\t" + " ".join(map(str, v))
            badfb.append(l)
        case("fallback_invalid_labeling", stream, f=badfb, expect="FAIL:fallback_invalid_labeling")
        case("fallback_marked_none_only", stream,
             f=keep + ["NONE\t" + ng6], expect="FAIL:unresolved_fail_none")
    # cycle handling
    cg6 = stream[cyc].split("\t")[1]
    _, ces = g6_decode(cg6)
    case("none_on_cycle", with_line(cyc, "NONE\t" + cg6))   # exception or constructed => PASS
    if n % 4 in (1, 2):
        case("labeled_exceptional_cycle", with_line(cyc, cg6 + "\t" + " ".join(map(str, range(n)))),
             expect="FAIL:invalid_labeling")
    else:
        cf = find_graceful(n, ces)
        case("labeled_cycle_in_stream", with_line(cyc, cg6 + "\t" + " ".join(map(str, cf))))
    # write
    for name, (s, f, expect, args) in cases.items():
        d = os.path.join(out, name)
        os.makedirs(d, exist_ok=True)
        open(os.path.join(d, "stream.txt"), "w").write("".join(l + "\n" for l in s))
        open(os.path.join(d, "fallback.txt"), "w").write("".join(l + "\n" for l in f))
        open(os.path.join(d, "expect"), "w").write(expect + "\n")
        open(os.path.join(d, "args"), "w").write((args or "--n %d" % n) + "\n")
    print(len(cases))


if __name__ == "__main__":
    main(int(sys.argv[1]), sys.argv[2], sys.argv[3])
