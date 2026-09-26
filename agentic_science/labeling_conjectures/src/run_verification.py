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
import hashlib
import json
import os
import re
import subprocess
import sys
import time

from tree_counts import tree_counts

HERE = os.path.dirname(os.path.abspath(__file__))
LABELER = os.path.join(HERE, "labeler")


def provenance():
    """Identify exactly what produced a chunk: labeler binary, source commit, nauty version."""
    h = hashlib.sha256(open(LABELER, "rb").read()).hexdigest()
    try:
        commit = subprocess.run(["git", "-C", HERE, "log", "-1", "--format=%H", "--", "labeler.c"],
                                capture_output=True, text=True).stdout.strip()
    except OSError:
        commit = ""
    nauty = subprocess.run(["bash", "-c", "dpkg-query -W -f='${Version}' nauty 2>/dev/null"],
                           capture_output=True, text=True).stdout.strip()
    return dict(labeler_sha256=h, labeler_source_commit=commit, nauty_version=nauty)


def parse_stats(log):
    """Parse the labeler's key=value summary line (tolerant of added fields)."""
    line = next((l for l in log.splitlines() if l.startswith("mode=")), None)
    if line is None:
        raise RuntimeError("no summary line in log: %r" % log)
    head, _, hardest = line.partition(" hardest=[")
    kv = dict(tok.split("=", 1) for tok in head.split() if "=" in tok)
    kv["hardest"] = hardest.rsplit("]", 1)[0]
    return kv


def run_chunk(outdir, mode, n, res, mod, cap):
    d = os.path.join(outdir, mode, "n%d" % n)
    os.makedirs(d, exist_ok=True)
    base = os.path.join(d, "c%d_%d" % (res, mod))
    if os.path.exists(base + ".json"):
        return json.load(open(base + ".json"))
    lock = base + ".lock"
    try:
        fd = os.open(lock, os.O_CREAT | os.O_EXCL | os.O_WRONLY)
        os.close(fd)
    except FileExistsError:
        raise RuntimeError("chunk %s is locked (another run, or a stale lock after a crash)" % base)
    seed = n * 100003 + res * 7 + mod
    cmd = (
        "set -o pipefail; nauty-gentreeg -q -p {n} {res}/{mod} | {lab} {mode} {cap} {seed} 2>{base}.log"
        " | tee >(sha256sum | cut -d' ' -f1 > {base}.sha) | zstd -q -3 -f -o {base}.zst"
    ).format(n=n, res=res, mod=mod, lab=LABELER, mode=mode, cap=cap, seed=seed, base=base)
    t0 = time.time()
    try:
        subprocess.run(["bash", "-c", cmd], check=True)
    finally:
        os.remove(lock)
    wall = time.time() - t0
    for _ in range(50):  # the process substitution may finish slightly later
        if os.path.exists(base + ".sha") and os.path.getsize(base + ".sha") > 0:
            break
        time.sleep(0.1)
    sha = open(base + ".sha").read().strip() if os.path.exists(base + ".sha") else ""
    if not re.fullmatch(r"[0-9a-f]{64}", sha):
        raise RuntimeError("missing or malformed SHA-256 for %s: %r" % (base, sha))
    kv = parse_stats(open(base + ".log").read())
    graphs, labelled, fail, none = (int(kv[k]) for k in ("graphs", "labelled", "fail", "none"))
    if labelled + fail + none != graphs:
        raise RuntimeError("inconsistent counts in %s.log: %r" % (base, kv))
    summary = dict(mode=mode, n=n, res=res, mod=mod, seed=seed, cap=cap, command=cmd,
                   graphs=graphs, labelled=labelled, fail=fail, none=none,
                   labeler_wall_seconds=float(kv["time"].rstrip("s")), driver_wall_seconds=round(wall, 2),
                   mean_bt=float(kv["mean_bt"]), max_bt=int(kv["max_bt"]),
                   constructed=int(kv.get("constructed", 0)), hardest=kv["hardest"],
                   sha256=sha, **provenance())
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
    chunks = list(dict.fromkeys(chunks))  # drop repeated tasks
    for mode, n in {(c[0], c[1]) for c in chunks}:
        mods = {c[3] for c in chunks if c[:2] == (mode, n)}
        d = os.path.join(a.outdir, mode, "n%d" % n)
        if os.path.isdir(d):
            mods |= {int(f.split("_")[1].split(".")[0]) for f in os.listdir(d) if f.endswith(".json")}
        if len(mods) > 1:
            sys.exit("refusing to mix chunkings %s for %s n=%d" % (sorted(mods), mode, n))
    totals = {}
    with cf.ThreadPoolExecutor(a.jobs) as ex:
        futs = {ex.submit(run_chunk, a.outdir, *c, a.cap): c for c in chunks}
        for f in cf.as_completed(futs):
            s = f.result()
            k = (s["mode"], s["n"])
            t = totals.setdefault(k, dict(graphs=0, fail=0, none=0, cpu=0.0, chunks=0))
            t["graphs"] += s["graphs"]; t["fail"] += s["fail"]; t["none"] += s["none"]
            t["cpu"] += s.get("labeler_wall_seconds", s.get("cpu_seconds", 0.0)); t["chunks"] += 1
            print("%s n=%d chunk %d/%d: %d graphs, fail=%d none=%d, %.1fs" % (
                s["mode"], s["n"], s["res"], s["mod"], s["graphs"], s["fail"], s["none"],
                s.get("labeler_wall_seconds", s.get("cpu_seconds", 0.0))),
                flush=True)
    tc = tree_counts(max([n for _, n in totals] + [1]))
    bad = False
    for (mode, n), t in sorted(totals.items()):
        mod = next(c[3] for c in chunks if c[:2] == (mode, n))
        whole = t["chunks"] == mod
        ok = (not whole) or t["graphs"] == tc[n]
        bad |= not ok
        print("TOTAL %s n=%d graphs=%d%s fail=%d none=%d wall=%.1fs chunks=%d/%d%s" % (
            mode, n, t["graphs"], " (t(n)=%d)" % tc[n] if whole else "", t["fail"], t["none"],
            t["cpu"], t["chunks"], mod, "" if ok else "  COUNT MISMATCH"), flush=True)
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
