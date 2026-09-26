#!/usr/bin/env python3
"""Regenerate EXP-001 certificate streams from the repository alone and re-check them.

Closes blocking item 1 of ../PUBLICATION_GATE_2026-09-26.md: the streams are too large for
git, so instead they are regenerated deterministically (same gentreeg split, same seed rule,
same labeler source) and each regenerated chunk's SHA-256 and counts are compared with the
committed record in ../experiments/EXP-001/chunks/. Every completed (property, n) is then
checked jointly by the independent Rust checker (shared/verification/tree_label_checker).

Usage: regenerate_exp001.py RUNS_DIR [--props odd,sem] [--max-n N] [--jobs 4] [--delete-streams]
Writes RUNS_DIR/regen_manifest.json and prints one line per (property, n).
Resumable: run_verification.py skips completed chunks, check_runs.py caches verdicts.
"""
import argparse
import glob
import json
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
CHUNKS = os.path.join(HERE, "..", "experiments", "EXP-001", "chunks")
CHECKER_DIR = os.path.join(HERE, "..", "..", "shared", "verification", "tree_label_checker")


def committed():
    """{(prop, n): [chunk json, ...]} from the committed EXP-001 record."""
    out = {}
    for p in glob.glob(os.path.join(CHUNKS, "*.json")):
        d = json.load(open(p))
        out.setdefault((d["mode"], d["n"]), []).append(d)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("runs")
    ap.add_argument("--props", default="odd,sem")
    ap.add_argument("--max-n", type=int, default=99)
    ap.add_argument("--jobs", type=int, default=4)
    ap.add_argument("--delete-streams", action="store_true",
                    help="delete a (prop, n)'s .zst files once it has been compared and checked")
    a = ap.parse_args()
    runs = os.path.abspath(a.runs)
    os.makedirs(runs, exist_ok=True)
    subprocess.run(["make", "-C", HERE, "-s", "labeler"], check=True)
    subprocess.run(["cargo", "build", "--release", "-q", "--manifest-path",
                    os.path.join(CHECKER_DIR, "Cargo.toml")], check=True)
    checker = os.path.join(CHECKER_DIR, "target", "release", "tree_label_checker")
    rec = committed()
    props = a.props.split(",")
    todo = sorted((k for k in rec if k[0] in props and k[1] <= a.max_n), key=lambda k: (k[1], k[0]))
    manifest_path = os.path.join(runs, "regen_manifest.json")
    manifest = json.load(open(manifest_path)) if os.path.exists(manifest_path) else {}
    for prop, n in todo:
        key = "%s_n%d" % (prop, n)
        if manifest.get(key, {}).get("status") == "PASS":
            continue
        chunks = sorted(rec[(prop, n)], key=lambda d: d["res"])
        mod = chunks[0]["mod"]
        assert [c["res"] for c in chunks] == list(range(mod)), key
        subprocess.run([sys.executable, os.path.join(HERE, "run_verification.py"), runs,
                        "%s:%d:%d" % (prop, n, mod), "--jobs", str(a.jobs)], check=True)
        mism = []
        for c in chunks:
            g = json.load(open(os.path.join(runs, prop, "n%d" % n, "c%d_%d.json" % (c["res"], mod))))
            for f in ("sha256", "graphs", "labelled", "fail", "none", "seed"):
                if g[f] != c[f]:
                    mism.append(dict(res=c["res"], field=f, committed=c[f], regenerated=g[f]))
        subprocess.run([sys.executable, os.path.join(CHECKER_DIR, "scripts", "check_runs.py"),
                        "--checker", checker, "--runs", runs, "--out", os.path.join(runs, "checker_reports"),
                        "--props", prop, "--max-n", str(n)], check=True, stdout=subprocess.DEVNULL)
        rep = json.load(open(os.path.join(runs, "checker_reports", "%s_n%d.json" % (prop, n))))
        ok = not mism and rep["verdict"] == "PASS"
        manifest[key] = dict(property=prop, n=n, mod=mod, trees=rep["lines"], expected_t_n=rep["expected"],
                             chunk_sha256=[c["sha256"] for c in chunks], sha_mismatches=mism,
                             checker_verdict=rep["verdict"], status="PASS" if ok else "FAIL")
        with open(manifest_path + ".tmp", "w") as f:
            json.dump(manifest, f, indent=1, sort_keys=True)
        os.replace(manifest_path + ".tmp", manifest_path)
        print(key, manifest[key]["status"], rep["lines"], "sha_mismatches=%d" % len(mism), flush=True)
        if a.delete_streams and ok:
            for z in glob.glob(os.path.join(runs, prop, "n%d" % n, "*.zst")):
                os.remove(z)
        if not ok:
            sys.exit(1)


if __name__ == "__main__":
    main()
