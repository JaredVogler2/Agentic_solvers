#!/usr/bin/env bash
# Regenerate every EXP-001 certificate stream from scratch and compare with the recorded SHA-256s.
# Usage: src/regenerate_exp001.sh WORKDIR [JOBS]
# Needs nauty-gentreeg (nauty 2.8.8), gcc 13.3, zstd, python3, cargo. About 3.6 labeler-hours in total.
set -euo pipefail
W=$(realpath -m "$1"); J=${2:-4}
HERE=$(cd "$(dirname "$0")" && pwd); ROOT=$(git -C "$HERE" rev-parse --show-toplevel)
mkdir -p "$W"
cp "$HERE/run_verification.py" "$HERE/tree_counts.py" "$W/"
git -C "$ROOT" show 5311a0a:agentic_science/labeling_conjectures/src/labeler.c > "$W/labeler.c"
gcc -O3 -march=native -Wall -Wextra -o "$W/labeler" "$W/labeler.c"
echo "labeler sha256: $(sha256sum "$W/labeler" | cut -d' ' -f1) (phase-1 binary: bf200a4a...dcfb)"
T=""
for n in $(seq 2 20); do T="$T odd:$n"; done; T="$T odd:21:4 odd:22:8 odd:23:16"
for n in $(seq 2 19); do T="$T sem:$n"; done; T="$T sem:20:4 sem:21:8 sem:22:16"
python3 "$W/run_verification.py" "$W/runs" $T --jobs "$J"
python3 - "$W/runs" "$HERE/../experiments/EXP-001/chunks" <<'PY'
import glob, json, sys
runs, chunks = sys.argv[1], sys.argv[2]
bad = 0
files = sorted(glob.glob(chunks + "/*.json"))
for f in files:
    d = json.load(open(f))
    e = json.load(open("%s/%s/n%d/c%d_%d.json" % (runs, d["mode"], d["n"], d["res"], d["mod"])))
    if e["sha256"] != d["sha256"] or e["graphs"] != d["graphs"] or e["fail"] or e["none"]:
        bad += 1
        print("MISMATCH", f)
print("%d/%d chunks reproduce their EXP-001 SHA-256" % (len(files) - bad, len(files)))
sys.exit(1 if bad else 0)
PY
C="$ROOT/agentic_science/shared/verification/tree_label_checker"
(cd "$C" && cargo build --release -q)
python3 "$C/scripts/check_runs.py" --checker "$C/target/release/tree_label_checker" --runs "$W/runs" --out "$W/checker" --max-n 23
