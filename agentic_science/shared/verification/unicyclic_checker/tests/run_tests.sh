#!/usr/bin/env bash
# Full validation of unicyclic_checker (single core).
#   tests/run_tests.sh            # default: n = 3..10 positive runs, faults for n = 6,7,8
#   NMAX=11 tests/run_tests.sh    # larger positive range
set -u
HERE="$(cd "$(dirname "$0")/.." && pwd)"
cd "$HERE"
NMAX="${NMAX:-10}"
BIN="$HERE/target/release/unicyclic_checker"
PY="python3 $HERE/py/reference.py"
WORK="${WORK:-$(mktemp -d)}"
mkdir -p "$WORK"
FAILS=0
ok()  { echo "  ok   $*"; }
bad() { echo "  FAIL $*"; FAILS=$((FAILS+1)); }

echo "== build + unit tests (cargo, -j1)"
cargo build --release -j1 -q || { echo "build failed"; exit 1; }
if cargo test --release -j1 -q > "$WORK/cargo_test.log" 2>&1; then ok "cargo unit tests"; else bad "cargo unit tests"; fi

echo "== U(n): checker (Burnside) vs nauty-geng -u, n = 3..16"
for n in $(seq 3 16); do
  a=$($BIN count --n $n | cut -f2)
  b=$(nauty-geng -u -c $n $n:$n 2>&1 | sed -n 's/^>Z \([0-9]*\) graphs.*/\1/p')
  [ "$a" = "$b" ] && ok "U($n) = $a" || bad "U($n): checker $a, geng $b"
done

echo "== U(n): checker vs Python brute force over labeled edge sets, n = 3..6"
for n in 3 4 5 6; do
  a=$($BIN count --n $n | cut -f2); b=$($PY brute-count $n)
  [ "$a" = "$b" ] && ok "U($n) = $a (brute force)" || bad "U($n): checker $a, brute $b"
done

echo "== canonical form at scale: all geng graphs n=16 + nauty-ranlabg relabeled copies"
nauty-geng -q -c 16 16:16 > "$WORK/g16.g6"; nauty-ranlabg -q "$WORK/g16.g6" > "$WORK/g16r.g6"
got=$(cat "$WORK/g16.g6" "$WORK/g16r.g6" | awk '{print "NONE\t"$0}' | $BIN --n 16 --max-examples 0 \
  | python3 -c 'import json,sys; r=json.load(sys.stdin); print(r["distinct_graphs"], r["errors"].get("duplicate_graph",0))')
[ "$got" = "311465 311465" ] && ok "n=16: 311465 geng graphs all distinct, every relabeled copy detected as duplicate" || bad "canon at scale: $got"

echo "== graph6 decoder vs nauty-showg (all unicyclic graphs, n = 10)"
nauty-geng -q -c 10 10:10 > "$WORK/g10.g6"
$BIN dump-edges "$WORK/g10.g6" > "$WORK/rust_edges.txt"
nauty-showg -e "$WORK/g10.g6" 2>/dev/null | python3 -c '
import sys,re
blocks=sys.stdin.read().strip().split("\n\n")
for b in blocks:
    ls=b.strip().split("\n")
    n,m=ls[1].split()
    nums=list(map(int," ".join(ls[2:]).split()))
    es=sorted((min(a,b),max(a,b)) for a,b in zip(nums[::2],nums[1::2]))
    print(n,m," ","  ".join("%d %d"%e for e in es))' > "$WORK/showg_edges.txt"
if diff -q <(tr -s ' ' < "$WORK/rust_edges.txt") <(tr -s ' ' < "$WORK/showg_edges.txt") >/dev/null; then
  ok "$(wc -l < "$WORK/rust_edges.txt") graphs decoded identically"; else bad "graph6 decode mismatch"; fi

echo "== graceful predicate: Rust vs Python on EVERY injective map V->{0..n}, n = 3..7"
for n in 3 4 5 6 7; do
  $PY labelings $n "$WORK/lab$n.txt"
  $BIN check-labelings "$WORK/lab$n.txt" > "$WORK/lab$n.rust"
  tot=$(wc -l < "$WORK/lab$n.txt"); pos=$(grep -c '^1$' "$WORK/lab$n.txt.expected")
  if cmp -s "$WORK/lab$n.rust" "$WORK/lab$n.txt.expected"; then ok "n=$n: $tot labelings agree ($pos graceful)"; else bad "n=$n predicate mismatch"; fi
done

echo "== positive runs: valid certificates (chunked .zst + fallbacks), n = 3..$NMAX"
for n in $(seq 3 $NMAX); do
  $PY gen-certs $n "$WORK/certs" > /dev/null || { bad "gen-certs $n"; continue; }
  st=$(ls "$WORK"/certs/n${n}_c*.zst | paste -sd,)
  $BIN --n $n --streams "$st" --fallbacks "$WORK/certs/n$n.fallback" > "$WORK/rep$n.json"; rc=$?
  summary=$(python3 -c 'import json,sys; r=json.load(open(sys.argv[1])); print(r["verdict"], "distinct=%s U=%s none/fail=%s resolved=%s cycle=%s" % (r["distinct_graphs"], r["expected_count_U_n"], r["fail_none_lines"], r["resolved_by_fallback"], r["cycle_status"].split(" ")[0]))' "$WORK/rep$n.json")
  [ $rc = 0 ] && [ "${summary%% *}" = PASS ] && ok "n=$n $summary" || bad "n=$n rc=$rc $summary"
  if [ $n -le 8 ]; then
    r=$($PY check $n --streams "$st" --fallbacks "$WORK/certs/n$n.fallback")
    echo "$r" | grep -q '"verdict": "PASS"' && ok "n=$n python reference checker agrees (PASS)" || bad "python ref n=$n: $r"
  fi
done
# stdin / plain text input
zstd -dc "$WORK"/certs/n7_c*.zst | $BIN --n 7 --fallbacks "$WORK/certs/n7.fallback" > /dev/null \
  && ok "stdin plain-text input" || bad "stdin input"

echo "== fault injection (must be rejected with the named error category)"
for n in 6 7 8; do
  rm -rf "$WORK/faults$n"
  python3 "$HERE/py/faults.py" $n "$WORK/certs" "$WORK/faults$n" > /dev/null
  for d in "$WORK/faults$n"/*/; do
    name=$(basename "$d"); expect=$(cat "$d/expect"); args=$(cat "$d/args")
    $BIN $args --streams "$d/stream.txt" --fallbacks "$d/fallback.txt" > "$d/report.json"; rc=$?
    got=$(python3 -c 'import json,sys; r=json.load(open(sys.argv[1])); print(r["verdict"], ",".join(sorted(r["errors"])))' "$d/report.json")
    if [ "$expect" = PASS ]; then
      [ $rc = 0 ] && [ "$got" = "PASS " ] && ok "n=$n $name -> PASS" || bad "n=$n $name expected PASS got rc=$rc $got"
    else
      cat=${expect#FAIL:}
      if [ $rc = 1 ] && [[ "$got" == FAIL* ]] && [[ ",${got#FAIL }," == *",$cat,"* ]]; then ok "n=$n $name -> rejected [$got]"
      else bad "n=$n $name expected $expect got rc=$rc $got"; fi
    fi
  done
done
# truncated zstd stream
head -c 40 "$(ls "$WORK"/certs/n8_c*.zst | head -1)" > "$WORK/trunc.zst"
$BIN --n 8 --streams "$WORK/trunc.zst" > "$WORK/trunc.json"; rc=$?
grep -q '"io_error"' "$WORK/trunc.json" && [ $rc = 1 ] && ok "truncated .zst -> rejected (io_error)" || bad "truncated zst not rejected"
$BIN --n 8 --streams "$WORK/does_not_exist.zst" > "$WORK/nx.json"; rc=$?
grep -q '"io_error"' "$WORK/nx.json" && [ $rc = 1 ] && ok "missing file -> rejected (io_error)" || bad "missing file not rejected"

echo
if [ $FAILS = 0 ]; then echo "ALL TESTS PASSED (work dir: $WORK)"; else echo "$FAILS TEST(S) FAILED (work dir: $WORK)"; fi
exit $FAILS
