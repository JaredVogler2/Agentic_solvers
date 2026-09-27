#!/usr/bin/env bash
# Regenerate every EXP-001 certificate stream from scratch and check it against the
# committed chunk records (experiments/EXP-001/chunks/*.json) and the independent checker.
#
#   bash src/regenerate_exp001.sh OUTDIR [JOBS]
#
# Needs: nauty 2.8.8 (nauty-gentreeg), zstd, gcc, python3, cargo.
# Cost: about 4.5 CPU-hours (sem n <= 22, odd n <= 23); about 1.3 GB of zstd streams.
# The labeler is built from the frozen source of commit 5311a0a (the binary that made the
# committed chunks); the stream SHA-256 of every chunk must equal the committed record.
set -euo pipefail
OUT=${1:?usage: regenerate_exp001.sh OUTDIR [JOBS]}
JOBS=${2:-4}
HERE=$(cd "$(dirname "$0")" && pwd)
LC=$(dirname "$HERE")
REPO=$(git -C "$HERE" rev-parse --show-toplevel)
WORK="$OUT/work"
mkdir -p "$WORK"
git -C "$REPO" show 5311a0a:agentic_science/labeling_conjectures/src/labeler.c > "$WORK/labeler.c"
gcc -O3 -march=native -Wall -Wextra -o "$WORK/labeler" "$WORK/labeler.c"
cp "$HERE/run_verification.py" "$HERE/tree_counts.py" "$WORK/"
tasks=(sem:22:16 odd:23:16 sem:21:8 odd:22:8 sem:20:4 odd:21:4)
for n in $(seq 19 -1 2); do tasks+=("sem:$n"); done
for n in $(seq 20 -1 2); do tasks+=("odd:$n"); done
python3 "$WORK/run_verification.py" "$OUT/runs" "${tasks[@]}" --jobs "$JOBS"
python3 "$HERE/compare_regenerated.py" "$LC/experiments/EXP-001/chunks" "$OUT/runs"
CHK="$REPO/agentic_science/shared/verification/tree_label_checker"
cargo build --release --manifest-path "$CHK/Cargo.toml"
python3 "$CHK/scripts/check_runs.py" --checker "$CHK/target/release/tree_label_checker" \
  --runs "$OUT/runs" --out "$OUT/checker_reports"
python3 - "$OUT/checker_reports/results.jsonl" <<'PY'
import json, sys
rows = [json.loads(l) for l in open(sys.argv[1])]
bad = [r for r in rows if r.get("verdict") != "PASS" or not r.get("chunk_sha256_match_json")]
print("checker: %d (property, n) checked, %d not PASS" % (len(rows), len(bad)))
assert len(rows) == 21 + 22 and not bad, bad
PY
echo "EXP001_REGENERATION_PASS"
