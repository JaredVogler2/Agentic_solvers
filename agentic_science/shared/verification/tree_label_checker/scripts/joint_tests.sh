#!/usr/bin/env bash
# Joint (multi-chunk) tests of tree_label_checker on a complete multi-chunk n.
# Usage: joint_tests.sh CHECKER RUNDIR/<prop>/n<N> PROP N WORKDIR
# Asserts: all chunks -> PASS (file mode and stdin pipe, same SHA-256 as sha256sum);
# reordered chunks -> PASS; a missing chunk, a repeated chunk, a truncated .zst,
# a foreign chunk of another n, a nonexistent file, and the wrong property -> FAIL.
set -uo pipefail
CHK=$1; DIR=$2; PROP=$3; N=$4; WORK=$5
mkdir -p "$WORK"
mapfile -t CH < <(ls "$DIR"/c*_*.zst | sort -V)
K=${#CH[@]}
other=$([ "$PROP" = sem ] && echo odd || echo sem)
fails=0
field() { python3 -c "import json,sys; d=json.loads(sys.stdin.read().strip().splitlines()[-1]); print(d['$1'])"; }
expect() { # name expected_verdict json
  local v; v=$(printf '%s' "$3" | field verdict)
  if [ "$v" = "$2" ]; then echo "ok   $1 -> $v"; else echo "BAD  $1 -> $v (expected $2)"; fails=$((fails+1)); fi
}
out=$(nice -n 10 "$CHK" "$PROP" "$N" "${CH[@]}"); expect all_chunks_file_mode PASS "$out"
sha_file=$(printf '%s' "$out" | field sha256)
out=$(zstd -dc "${CH[@]}" | nice -n 10 "$CHK" "$PROP" "$N"); expect all_chunks_stdin_pipe PASS "$out"
sha_pipe=$(printf '%s' "$out" | field sha256)
sha_ref=$(zstd -dc "${CH[@]}" | sha256sum | cut -d' ' -f1)
if [ "$sha_file" = "$sha_ref" ] && [ "$sha_pipe" = "$sha_ref" ]; then echo "ok   sha256 equals sha256sum ($sha_ref)"; else echo "BAD  sha256 mismatch"; fails=$((fails+1)); fi
rev=(); for ((i=K-1; i>=0; i--)); do rev+=("${CH[$i]}"); done
out=$(nice -n 10 "$CHK" "$PROP" "$N" "${rev[@]}"); expect reversed_chunk_order PASS "$out"
out=$(nice -n 10 "$CHK" "$PROP" "$N" "${CH[@]:1}"); expect missing_first_chunk FAIL "$out"
out=$(nice -n 10 "$CHK" "$PROP" "$N" "${CH[@]}" "${CH[0]}"); expect repeated_chunk FAIL "$out"
head -c $(( $(stat -c %s "${CH[0]}") / 2 )) "${CH[0]}" > "$WORK/truncated.zst"
out=$(nice -n 10 "$CHK" "$PROP" "$N" "$WORK/truncated.zst" "${CH[@]:1}" 2>/dev/null); expect truncated_zst_chunk FAIL "$out"
out=$(nice -n 10 "$CHK" "$PROP" "$N" "${CH[@]}" "$WORK/does_not_exist.zst" 2>/dev/null); expect nonexistent_file FAIL "$out"
prev=$(dirname "$DIR")/n$((N-1)); pc=$(ls "$prev"/c*_*.zst | head -1)
out=$(nice -n 10 "$CHK" "$PROP" "$N" "${CH[@]}" "$pc"); expect foreign_chunk_of_n_minus_1 FAIL "$out"
out=$(nice -n 10 "$CHK" "$other" "$N" "${CH[@]}"); expect wrong_property FAIL "$out"
echo "joint tests: $fails failure(s)"
exit $fails
