#!/bin/bash
# usage: cmp_counts.sh mode n [FREEWIN]
mode=$1; n=$2
nauty-gentreeg -q -p $n | COUNT=1 nice -n 10 ./lab_count $mode 1000000000000 1 2>/dev/null > cnt_${mode}_$n.txt
cut -f1-3 cnt_${mode}_$n.txt | nice -n 10 ./bf $mode > bf_${mode}_$n.txt
paste cnt_${mode}_$n.txt bf_${mode}_$n.txt | awk -F'\t' -v mode=$mode -v n=$n '
{ lc=$4; split($7,a,/[= ]/); tot=a[2]; con=a[4];
  if (lc != con) { bad++; print "MISMATCH", $1, "labeler=" lc, "bf_constrained=" con, "bf_total=" tot }
  if ((tot>0) != (con>0)) { sym++; print "SYMMETRY LOSS", $1, tot, con }
  if (tot==0) zero++; trees++ }
END { printf "%s n=%d trees=%d count_mismatch=%d symmetry_loss=%d no_labeling=%d\n", mode, n, trees, bad+0, sym+0, zero+0 }'
