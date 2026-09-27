#!/usr/bin/env python3
"""Compare regenerated EXP-001 chunk records (SHA-256 of the uncompressed stream, tree counts, no FAIL/NONE)
with the committed ones.  Usage: compare_regenerated.py COMMITTED_CHUNK_DIR REGEN_RUN_DIR"""
import glob, json, os, sys
committed = sys.argv[1]; regen = sys.argv[2]
rows = []; bad = 0
for f in sorted(glob.glob(os.path.join(committed, "*.json"))):
    c = json.load(open(f))
    r_path = os.path.join(regen, c["mode"], "n%d" % c["n"], "c%d_%d.json" % (c["res"], c["mod"]))
    if not os.path.exists(r_path):
        rows.append((c["mode"], c["n"], c["res"], c["mod"], "MISSING")); bad += 1; continue
    r = json.load(open(r_path))
    ok = r["sha256"] == c["sha256"] and r["graphs"] == c["graphs"] and r["fail"] == c["fail"] == 0 and r["none"] == c["none"] == 0
    bad += not ok
    rows.append((c["mode"], c["n"], c["res"], c["mod"], "MATCH" if ok else "DIFF %s vs %s" % (r["sha256"][:12], c["sha256"][:12])))
for row in rows: print(*row, sep="\t")
print("chunks=%d mismatches=%d" % (len(rows), bad))
sys.exit(1 if bad else 0)
