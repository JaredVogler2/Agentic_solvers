#!/usr/bin/env python3
"""Run tree_label_checker on every fully completed (property, n) of a run tree.

Layout: RUNS/<prop>/n<N>/c<res>_<mod>.{zst,json}. A chunk is complete iff its
.json exists. A (prop, n) is checked only if the .json files name a single
`mod` and all residues 0..mod-1 are complete; its chunks are then checked
JOINTLY (one checker process reads them in residue order as one stream).

For each checked (prop, n) the report records the checker verdict and cross-
checks the checker's per-chunk SHA-256 of the uncompressed stream against the
`sha256` in each chunk .json, and the line count against the sum of `graphs`.

Usage: check_runs.py --checker BIN --runs DIR --out DIR [--props odd,sem] [--force] [--max-n N]
Results: OUT/results.jsonl (one line per (prop, n)), OUT/<prop>_n<N>.json (raw report).
The checker runs under `nice -n 10`, single-threaded.
"""
import argparse
import glob
import json
import os
import re
import subprocess
import sys
import time


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--checker", required=True)
    ap.add_argument("--runs", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--props", default="odd,sem")
    ap.add_argument("--force", action="store_true", help="re-check even if an identical result is cached")
    ap.add_argument("--max-n", type=int, default=64)
    args = ap.parse_args()
    os.makedirs(args.out, exist_ok=True)
    results_path = os.path.join(args.out, "results.jsonl")
    cached = {}
    if os.path.exists(results_path):
        for line in open(results_path):
            r = json.loads(line)
            cached[(r["property"], r["n"])] = r
    final = dict(cached)

    for prop in args.props.split(","):
        dirs = glob.glob(os.path.join(args.runs, prop, "n*"))
        for d in sorted(dirs, key=lambda x: int(re.sub(r"\D", "", os.path.basename(x)) or 0)):
            m = re.fullmatch(r"n(\d+)", os.path.basename(d))
            if not m:
                continue
            n = int(m.group(1))
            if n > args.max_n:
                continue
            metas = {}
            problems = []
            for jpath in glob.glob(os.path.join(d, "c*_*.json")):
                try:
                    meta = json.load(open(jpath))
                except Exception as e:  # half-written json
                    problems.append(f"{jpath}: unreadable ({e})")
                    continue
                fm = re.fullmatch(r"c(\d+)_(\d+)\.json", os.path.basename(jpath))
                if not fm or int(fm.group(1)) != meta.get("res") or int(fm.group(2)) != meta.get("mod"):
                    problems.append(f"{jpath}: file name does not match res/mod")
                if meta.get("n") != n or meta.get("mode") != prop:
                    problems.append(f"{jpath}: n/mode mismatch")
                metas[meta.get("res")] = meta
            zst_mods = {int(x.group(1)) for x in
                        (re.fullmatch(r"c\d+_(\d+)\.zst", os.path.basename(p)) for p in glob.glob(os.path.join(d, "c*_*.zst")))
                        if x}
            mods = {mt["mod"] for mt in metas.values()} | zst_mods
            status = None
            if not metas:
                status = "skipped: no completed chunk"
            elif len(mods) != 1:
                status = f"skipped: inconsistent mod values {sorted(mods)}"
            else:
                mod = mods.pop()
                missing = [r for r in range(mod) if r not in metas]
                if missing:
                    status = f"skipped: {mod - len(missing)}/{mod} chunks complete"
                elif problems:
                    status = "skipped: " + "; ".join(problems)
            if status:
                print(json.dumps({"property": prop, "n": n, "status": status}), flush=True)
                continue
            files = [os.path.join(d, f"c{r}_{mod}.zst") for r in range(mod)]
            chunk_sha = [metas[r].get("sha256") for r in range(mod)]
            key = (prop, n)
            if not args.force and key in cached and cached[key].get("chunk_sha256_from_json") == chunk_sha \
                    and cached[key].get("status") == "checked":
                print(json.dumps({"property": prop, "n": n, "status": "cached", "verdict": cached[key]["verdict"]}), flush=True)
                continue
            t0 = time.time()
            cp = subprocess.run(["nice", "-n", "10", args.checker, prop, str(n), "--examples", "10"] + files,
                                stdout=subprocess.PIPE, stderr=subprocess.PIPE)
            wall = time.time() - t0
            try:
                rep = json.loads(cp.stdout.decode().strip().splitlines()[-1])
            except Exception:
                rep = None
            with open(os.path.join(args.out, f"{prop}_n{n}.json"), "w") as fh:
                fh.write(cp.stdout.decode())
            if rep is None:
                res = {"property": prop, "n": n, "status": "checker_error", "exit": cp.returncode,
                       "stderr": cp.stderr.decode()[-2000:]}
            else:
                got_sha = [x["sha256"] for x in rep.get("inputs", [])]
                graphs = sum(metas[r].get("graphs", 0) for r in range(mod))
                fails = sum(metas[r].get("fail", 0) + metas[r].get("none", 0) for r in range(mod))
                res = {
                    "property": prop, "n": n, "status": "checked", "chunks": mod,
                    "verdict": rep["verdict"], "exit": cp.returncode,
                    "lines": rep["lines"], "expected": rep["expected"],
                    "valid": rep["valid"], "invalid": rep["invalid"],
                    "invalid_by_category": rep["invalid_by_category"],
                    "invalid_examples": rep["invalid_examples"][:3],
                    "duplicates": rep["duplicates"], "distinct_valid_trees": rep["distinct_valid_trees"],
                    "complete": rep["complete"], "all_valid": rep["all_valid"], "all_distinct": rep["all_distinct"],
                    "input_errors": rep["input_errors"],
                    "chunk_sha256_match_json": got_sha == chunk_sha,
                    "chunk_sha256_from_json": chunk_sha,
                    "chunk_sha256_checker": got_sha,
                    "generator_graphs_sum": graphs, "generator_fail_none_sum": fails,
                    "stream_sha256": rep["sha256"], "bytes": rep["bytes"],
                    "checker_seconds": rep["total_seconds"], "wall_seconds": round(wall, 2),
                    "lines_per_second": rep["lines_per_second"], "peak_rss_bytes": rep.get("peak_rss_bytes"),
                }
            final[key] = res
            print(json.dumps({k: res.get(k) for k in ["property", "n", "status", "verdict", "lines", "expected",
                                                      "invalid", "duplicates", "complete", "chunk_sha256_match_json",
                                                      "wall_seconds"]}), flush=True)
            # rewrite results file after every check (safe to interrupt)
            with open(results_path + ".tmp", "w") as fh:
                for k in sorted(final):
                    fh.write(json.dumps(final[k]) + "\n")
            os.replace(results_path + ".tmp", results_path)


if __name__ == "__main__":
    sys.exit(main())
