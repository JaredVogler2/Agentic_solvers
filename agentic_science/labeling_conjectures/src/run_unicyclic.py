#!/usr/bin/env python3
"""Truszczynski's conjecture: graceful labelings of every unicyclic graph on n vertices.

Each chunk runs
    nauty-geng -q -c N N:N RES/MOD | SKIPCYCLE=1 labeler2 grac CAP SEED | tee >(sha256) | zstd
then sends every FAIL/NONE graph to the independent CP-SAT model (cpsat_graceful.py).
Cycles are skipped (Rosa: C_n is graceful iff n = 0, 3 mod 4; the conjecture excludes the
others) and listed as CYCLE lines. Outputs, under OUTDIR/uni/nN/:
    cRES_MOD.zst       labeler certificate stream (graph6 TAB labels, CYCLE/FAIL/NONE lines)
    cRES_MOD.fallback  CP-SAT results for the FAIL/NONE graphs
    cRES_MOD.log       labeler statistics
    cRES_MOD.json      summary, written last (a chunk is complete iff it exists)

Usage: run_unicyclic.py OUTDIR N[:MOD] [N[:MOD] ...] [--jobs 4] [--cap C] [--cpsat-timeout S]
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
LABELER = os.path.join(HERE, "labeler2")
CPSAT = os.path.join(HERE, "cpsat_graceful.py")


def run_chunk(outdir, n, res, mod, cap, cpsat_timeout):
    d = os.path.join(outdir, "uni", "n%d" % n)
    os.makedirs(d, exist_ok=True)
    base = os.path.join(d, "c%d_%d" % (res, mod))
    if os.path.exists(base + ".json"):
        return json.load(open(base + ".json"))
    seed = n * 100003 + res * 7 + mod
    cmd = (
        "set -o pipefail; nauty-geng -q -c {n} {n}:{n} {res}/{mod} | SKIPCYCLE=1 {lab} grac {cap} {seed}"
        " 2>{base}.log | tee >(sha256sum | cut -d' ' -f1 > {base}.sha) | zstd -q -3 -f -o {base}.zst"
    ).format(n=n, res=res, mod=mod, lab=LABELER, cap=cap, seed=seed, base=base)
    t0 = time.time()
    subprocess.run(["bash", "-c", cmd], check=True)
    for _ in range(50):
        if os.path.exists(base + ".sha") and os.path.getsize(base + ".sha") > 0:
            break
        time.sleep(0.1)
    log = open(base + ".log").read()
    m = re.search(r"graphs=(\d+) labelled=(\d+) fail=(\d+) none=(\d+) time=([\d.]+)s mean_bt=([\d.]+) "
                  r"max_bt=(\d+) constructed=(\d+) cycles_skipped=(\d+)", log)
    if not m:
        raise RuntimeError("cannot parse log %s: %s" % (base, log))
    # independent fallback for every graph the search did not label
    unresolved = subprocess.run(
        ["bash", "-c", "zstd -dc %s.zst | grep -P '^(FAIL|NONE)\\t' | cut -f2" % base],
        capture_output=True, text=True, check=True).stdout
    fb = {"found": 0, "none": 0, "unknown": 0}
    with open(base + ".fallback.tmp", "w") as out:
        if unresolved.strip():
            r = subprocess.run(["python3", CPSAT, str(cpsat_timeout)], input=unresolved,
                               capture_output=True, text=True, check=True).stdout
            out.write(r)
            for line in r.splitlines():
                tag = line.split("\t", 1)[0]
                fb["none" if tag == "NONE" else "unknown" if tag == "UNKNOWN" else "found"] += 1
    os.replace(base + ".fallback.tmp", base + ".fallback")
    summary = dict(family="unicyclic", property="graceful", n=n, res=res, mod=mod, seed=seed, cap=cap,
                   graphs_searched=int(m[1]), labelled=int(m[2]), fail=int(m[3]), none=int(m[4]),
                   cycles_skipped=int(m[9]), cpu_seconds=float(m[5]), wall_seconds=round(time.time() - t0, 2),
                   mean_bt=float(m[6]), max_bt=int(m[7]), fallback=fb,
                   sha256=open(base + ".sha").read().strip())
    with open(base + ".json.tmp", "w") as f:
        json.dump(summary, f)
    os.replace(base + ".json.tmp", base + ".json")
    return summary


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("outdir")
    ap.add_argument("tasks", nargs="+", help="N[:MOD]")
    ap.add_argument("--jobs", type=int, default=1)
    ap.add_argument("--cap", type=int, default=2_000_000)
    ap.add_argument("--cpsat-timeout", type=float, default=600)
    a = ap.parse_args()
    chunks = []
    for t in a.tasks:
        parts = t.split(":")
        n = int(parts[0]); mod = int(parts[1]) if len(parts) > 1 else 1
        chunks += [(n, r, mod) for r in range(mod)]
    with cf.ThreadPoolExecutor(a.jobs) as ex:
        futs = [ex.submit(run_chunk, a.outdir, *c, a.cap, a.cpsat_timeout) for c in chunks]
        for f in cf.as_completed(futs):
            s = f.result()
            print("uni n=%d chunk %d/%d: searched=%d labelled=%d fail=%d none=%d cycles=%d fallback=%s %.1fs" % (
                s["n"], s["res"], s["mod"], s["graphs_searched"], s["labelled"], s["fail"], s["none"],
                s["cycles_skipped"], s["fallback"], s["cpu_seconds"]), flush=True)


if __name__ == "__main__":
    sys.exit(main())
