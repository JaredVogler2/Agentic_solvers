#!/usr/bin/env bash
# Regenerate the EXP-004 unicyclic (Truszczynski) certificate streams and check them independently.
# Usage: src/regenerate_exp004.sh WORKDIR [MAXN] [JOBS]
# Needs nauty-geng (nauty 2.8.8), gcc 13.3, zstd, python3 with ortools + networkx (CP-SAT fallback only).
# The labeler streams are deterministic and must reproduce the SHA-256s in experiments/EXP-004/chunks/.
# The CP-SAT fallback labellings are committed in experiments/EXP-004/fallback/; a re-run may find
# different (equally valid) labellings, and the checker re-validates whichever set is present.
set -euo pipefail
W=$(realpath -m "$1"); MAXN=${2:-17}; J=${3:-2}
HERE=$(cd "$(dirname "$0")" && pwd); ROOT=$(git -C "$HERE" rev-parse --show-toplevel)
E="$HERE/../experiments/EXP-004"
mkdir -p "$W"
cp "$HERE/run_unicyclic.py" "$HERE/cpsat_graceful.py" "$W/"
mkdir -p "$W/src"  # compile as labeler.c: gcc embeds the source file name in the binary
git -C "$ROOT" show 376cd58:agentic_science/labeling_conjectures/src/labeler.c > "$W/src/labeler.c"
(cd "$W/src" && gcc -O3 -march=native -Wall -Wextra -o "$W/labeler2" labeler.c)
echo "labeler2 sha256: $(sha256sum "$W/labeler2" | cut -d' ' -f1) (EXP-004: $(cat "$E/labeler2.sha256"))"
T=""
for f in "$E"/chunks/uni_n*_c0_*.json; do
  b=$(basename "$f" .json); n=${b#uni_n}; n=${n%%_*}; mod=${b##*_}
  [ "$n" -le "$MAXN" ] && T="$T $n:$mod"
done
python3 "$W/run_unicyclic.py" "$W/runs" $T --jobs "$J"
python3 - "$W/runs" "$E/chunks" "$MAXN" <<'PY'
import glob, json, os, sys
runs, chunks, maxn = sys.argv[1], sys.argv[2], int(sys.argv[3])
bad = total = 0
for f in sorted(glob.glob(chunks + "/uni_n*.json")):
    d = json.load(open(f))
    if d["n"] > maxn:
        continue
    total += 1
    e = json.load(open("%s/uni/n%d/c%d_%d.json" % (runs, d["n"], d["res"], d["mod"])))
    if e["sha256"] != d["sha256"] or e["graphs_searched"] != d["graphs_searched"]:
        bad += 1
        print("MISMATCH", f)
print("%d/%d chunks reproduce their EXP-004 SHA-256" % (total - bad, total))
sys.exit(1 if bad else 0)
PY
python3 "$ROOT/agentic_science/shared/verification/unicyclic_checker.py" "$W/runs" $(seq 3 "$MAXN")
