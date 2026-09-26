#!/usr/bin/env bash
# Wait for the phase-1 driver to finish, switch to the reviewed labeler build, run phase 2,
# then check every completed (property, n) with the independent checker.
# Usage: phase2.sh RUNS_DIR   (logs to RUNS_DIR/phase2.out)
set -euo pipefail
RUNS=${1:-/home/user/lc_runs}
SRC=$(cd "$(dirname "$0")" && pwd)
CHK=$SRC/../../shared/verification/tree_label_checker
REPORTS=$RUNS/checker_reports
mkdir -p "$REPORTS"
exec >>"$RUNS/phase2.out" 2>&1

echo "$(date -u +%FT%TZ) waiting for phase 1"
while pgrep -f "run_verification.py $RUNS" >/dev/null; do sleep 60; done
echo "$(date -u +%FT%TZ) phase 1 finished"

# The reviewed build must reproduce the phase-1 binary's output before it replaces it.
cd "$SRC"
cc -O3 -march=native -Wall -Wextra -o labeler_next labeler.c
for mode in sem odd; do
  for n in 14 16; do
    a=$(nauty-gentreeg -q -p $n | ./labeler_next $mode 100000000 1 2>/dev/null | sha256sum)
    b=$(nauty-gentreeg -q -p $n | ./labeler $mode 100000000 1 2>/dev/null | sha256sum)
    [ "$a" = "$b" ] || { echo "output differs for $mode n=$n; not switching"; exit 1; }
  done
done
cp labeler labeler_phase1 && mv labeler_next labeler
cp labeler labeler2
echo "$(date -u +%FT%TZ) labeler switched: $(sha256sum labeler | cut -c1-16)"

python3 "$CHK/scripts/check_runs.py" --checker "$CHK/target/release/tree_label_checker" --runs "$RUNS" --out "$REPORTS" || true
python3 run_verification.py "$RUNS" sem:24:128 odd:26:128 --jobs 4 || echo "phase-2 driver reported a problem"
python3 "$CHK/scripts/check_runs.py" --checker "$CHK/target/release/tree_label_checker" --runs "$RUNS" --out "$REPORTS" || true
python3 run_unicyclic.py "$RUNS" 18:16 --jobs 4
echo "$(date -u +%FT%TZ) phase 2 done"
