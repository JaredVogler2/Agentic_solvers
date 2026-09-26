#!/usr/bin/env python3
"""Summarize verification runs: per (property, n) totals from the chunk JSONs, joined with
the independent checker's verdicts. Writes a CSV and prints a markdown table.

Usage: summarize_runs.py RUNS_DIR CHECKER_REPORTS_DIR OUT_CSV
"""
import csv
import glob
import json
import os
import sys

from tree_counts import tree_counts


def main(runs, reports, out_csv):
    tc = tree_counts(40)
    rows = []
    for prop in ("sem", "odd"):
        for d in sorted(glob.glob(os.path.join(runs, prop, "n*")), key=lambda p: int(p.rsplit("n", 1)[1])):
            n = int(d.rsplit("n", 1)[1])
            js = [json.load(open(f)) for f in glob.glob(os.path.join(d, "c*_*.json"))]
            if not js:
                continue
            mod = js[0]["mod"]
            done = len(js) == mod
            graphs = sum(j["graphs"] for j in js)
            wall = sum(j.get("labeler_wall_seconds", j.get("cpu_seconds", 0.0)) for j in js)
            rep = os.path.join(reports, "%s_n%d.json" % (prop, n))
            verdict = json.load(open(rep)).get("verdict", "") if os.path.exists(rep) else ""
            rows.append(dict(property=prop, n=n, chunks="%d/%d" % (len(js), mod), trees=graphs,
                             t_n=tc[n], fail=sum(j["fail"] for j in js), none=sum(j["none"] for j in js),
                             constructed=sum(j.get("constructed", 0) for j in js),
                             max_bt=max(j["max_bt"] for j in js), labeler_wall_s=round(wall, 1),
                             complete=done and graphs == tc[n], checker=verdict or "not run"))
    with open(out_csv, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)
    print("| property | n | trees | = t(n) | FAIL/NONE | caterpillars built | labeler wall (s) | independent checker |")
    print("|---|---|---|---|---|---|---|---|")
    for r in rows:
        print("| %s | %d | %s | %s | %d | %d | %.0f | %s |" % (
            r["property"], r["n"], "{:,}".format(r["trees"]), "yes" if r["complete"] else "partial %s" % r["chunks"],
            r["fail"] + r["none"], r["constructed"], r["labeler_wall_s"], r["checker"]))


if __name__ == "__main__":
    sys.exit(main(*sys.argv[1:4]))
