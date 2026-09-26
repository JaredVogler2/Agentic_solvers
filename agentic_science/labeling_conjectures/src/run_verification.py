#!/usr/bin/env python3
"""Run the labeler over every tree with n vertices, split into gentreeg residue classes.

Each chunk runs
    nauty-gentreeg -q -p N RES/MOD | labeler MODE CAP SEED | tee >(sha256) | zstd
and writes, under OUTDIR/MODE/nN/:
    cRES_MOD.zst    certificate stream (one line per tree, see ../PROBLEM.md)
    cRES_MOD.log    labeler statistics (stderr)
    cRES_MOD.json   summary: counts, fails, time, SHA-256 of the uncompressed stream
The json file is written last, so a chunk is complete iff its json exists; the
driver skips complete chunks, which makes it resumable.

Usage: run_verification.py OUTDIR MODE:N[:MOD] [MODE:N[:MOD] ...] [--jobs 4] [--cap C]
"""
import argparse
import concurrent.futures as cf
import json
import os
import re
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
LABELER = os.path.join(HERE, "labeler")


def run_chunk(outdir, mode, n, res, mod, cap):
    d = os.path.join(outdir, mode, "n%d" % n)
    os.makedirs(d, exist_ok=True)
    base = os.path.join(d, "c%d_%d" % (res, mod))
    if os.path.exists(base + ".json"):
        return json.load(open(base + ".json"))
    seed = n * 100003 + res * 7 + mod
    cmd = (
        "set -o pipefail; nauty-gentreeg -q -p {n} {res}/{mod} | {lab} {mode} {cap} {seed} 2>{base}.log"
        " | tee >(sha256sum | cut -d' ' -f1 > {base}.sha) | zstd -q -3 -f -o {base}.zst"
    ).format(n=n, res=res, mod=mod, lab=LABELER, mode=mode, cap=cap, seed=seed, base=base)
    t0 = time.time()
    subprocess.run(["bash", "-c", cmd], check=True)
    wall = time.time() - t0
    for _ in range(50):  # the process substitution may finish slightly later
        if os.path.exists(base + ".sha") and os.path.getsize(base + ".sha") > 0:
            break
        time.sleep(0.1)
    log = open(base + ".log").read()
    m = re.search(r"graphs=(\d+) labelled=(\d+) fail=(\d+) none=(\d+) time=([\d.]+)s mean_bt=([\d.]+) "
                  r"max_bt=(\d+) constructed=(\d+) hardest=\[(.*?)\]", log)
    if not m:
        raise RuntimeError("cannot parse log %s: %s" % (base, log))
    summary = dict(mode=mode, n=n, res=res, mod=mod, seed=seed, cap=cap,
                   graphs=int(m[1]), labelled=int(m[2]), fail=int(m[3]), none=int(m[4]),
                   cpu_seconds=float(m[5]), wall_seconds=round(wall, 2), mean_bt=float(m[6]),
                   max_bt=int(m[7]), constructed=int(m[8]), hardest=m[9],
                   sha256=open(base + ".sha").read().strip())
    with open(base + ".json.tmp", "w") as f:
        json.dump(summary, f)
    os.replace(base + ".json.tmp", base + ".json")
    return summary


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("outdir")
    ap.add_argument("tasks", nargs="+", help="MODE:N[:MOD]")
    ap.add_argument("--jobs", type=int, default=4)
    ap.add_argument("--cap", type=int, default=2_000_000_000)
    a = ap.parse_args()
    chunks = []
    for t in a.tasks:
        parts = t.split(":")
        mode, n = parts[0], int(parts[1])
        mod = int(parts[2]) if len(parts) > 2 else 1
        chunks += [(mode, n, r, mod) for r in range(mod)]
    totals = {}
    with cf.ThreadPoolExecutor(a.jobs) as ex:
        futs = {ex.submit(run_chunk, a.outdir, *c, a.cap): c for c in chunks}
        for f in cf.as_completed(futs):
            s = f.result()
            k = (s["mode"], s["n"])
            t = totals.setdefault(k, dict(graphs=0, fail=0, none=0, cpu=0.0, chunks=0))
            t["graphs"] += s["graphs"]; t["fail"] += s["fail"]; t["none"] += s["none"]
            t["cpu"] += s["cpu_seconds"]; t["chunks"] += 1
            print("%s n=%d chunk %d/%d: %d graphs, fail=%d none=%d, %.1fs" % (
                s["mode"], s["n"], s["res"], s["mod"], s["graphs"], s["fail"], s["none"], s["cpu_seconds"]),
                flush=True)
    for (mode, n), t in sorted(totals.items()):
        print("TOTAL %s n=%d graphs=%d fail=%d none=%d cpu=%.1fs chunks=%d" % (
            mode, n, t["graphs"], t["fail"], t["none"], t["cpu"], t["chunks"]), flush=True)


if __name__ == "__main__":
    sys.exit(main())
