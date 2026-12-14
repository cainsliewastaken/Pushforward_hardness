#!/bin/bash
# smoke_tbm1.sh -- Tb.m1 CPU smoke (contract bs_optimizer/active/inbox/2026-12-14_Tb.m1.md, RUN PLAN tbm1_smoke_cpu).  A shared
# git clone of ~/Pushforward_hardness at HEAD; tb_m1.py, run_tbm1.sh and this script (the installed ones when run from
# bs_optimizer/bench) are copied into it and committed there if they differ.  The saved states, N = 64, CG 20, CPU only; outputs
# only under $SCRATCH/hn_logs/held/Tb.m1/smoke/.  Every output is "SMOKE: not usable".
#  (1) the wrapper at states 150 and 500: h(s)X against the recursion (1e-10, both shapes), gates 1, 3, 6, 7, the Proposition
#      5.3 identity (1e-8); gates 2, 4, 5 printed, not gated (the CPU draws differ from the GPU's, so gate 3 here compares the
#      linear form with the published functions on the same CPU batch).  (2) a flipped v stops at gate 7 with exit 8.
#  (3) wrapper refusals.  Pass line: SMOKE OK.  Nothing printed here carries a gate stop word from the forced run.
# Usage: ./smoke_tbm1.sh
set -u
STAGE=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd -P)
REPO=$HOME/Pushforward_hardness
OUT=$SCRATCH/hn_logs/held/Tb.m1/smoke/run_$(date +%Y%m%d_%H%M%S)_$$
CL=$OUT/clone
mkdir -p "$OUT" || exit 2
echo "host $(hostname) pid $$ start $(date -Is) repo HEAD $(git -C $REPO rev-parse --short HEAD) out $OUT" | tee "$OUT/provenance.txt"
git clone -q --shared "$REPO" "$CL" || exit 2
F3="bs_optimizer/bench/tb_m1.py bs_optimizer/bench/run_tbm1.sh bs_optimizer/bench/smoke_tbm1.sh"
cp -p "$STAGE/tb_m1.py" "$STAGE/run_tbm1.sh" "$STAGE/smoke_tbm1.sh" "$CL/bs_optimizer/bench/" || exit 2
if [ -n "$(git -C "$CL" status --porcelain -- $F3)" ]; then
  git -C "$CL" add -- $F3 && git -C "$CL" -c user.name=smoke -c user.email=smoke@localhost commit -q -m "smoke: Tb.m1 files" -- $F3 || exit 2
  echo "the Tb.m1 files differ from HEAD: committed in the clone only" | tee -a "$OUT/provenance.txt"
else echo "the Tb.m1 files are HEAD's" | tee -a "$OUT/provenance.txt"; fi
B=$CL/bs_optimizer/bench
md5sum "$STAGE/tb_m1.py" "$STAGE/run_tbm1.sh" "$B/wrap_common.sh" "$B/tb_split.py" "$0" | tee -a "$OUT/provenance.txt"
export CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=4 MKL_NUM_THREADS=4 PYTHONDONTWRITEBYTECODE=1
unset GATE RUNQ_LOCK REPRO_LOG
CM=f4ba905c08e56598f72c38cc76924e19
WS="env Tbm1_WRAP_SMOKE=1 YDEV=cpu YLOSS=mse YCONMD5=$CM YN=64 YNA=64 YNF=128 YCGIT=20 YSNAPS=8,20 YNBOOT=200"
rc=0
need() { if eval "$2"; then echo "  ok: $1"; else echo "  NOT MET: $1"; rc=1; fi; }

echo "== (1) the wrapper at states 150 and 500"
$WS YOUT=$OUT/w bash $B/run_tbm1.sh > $OUT/w.out 2>&1; r=$?
grep -E 'H CHECK|PUB CHECK|GATE|^\[.*\] PI |SOLVE|KEPT|P53|^ROW|exit|PROVENANCE|WRAP SMOKE' $OUT/w.out | cut -c1-260
need "wrapper exit 0 and 'TBM1 WRAP SMOKE OK', never 'TBM1 OK'" "[ $r = 0 ] && grep -qx 'TBM1 WRAP SMOKE OK' $OUT/w.out && ! grep -qx 'TBM1 OK' $OUT/w.out"
for n in 1 3 6 7; do need "gate $n OK at both states" "[ \$(grep -c '\] GATE $n OK' $OUT/w.out) = 2 ]"; done
need "gates 2, 4, 5 printed, not gated, at both states" "[ \$(grep -c 'GATE [245] printed, not gated' $OUT/w.out) = 6 ]"
need "two ROW lines per state, each marked SMOKE" "[ \$(grep -c '^ROW .*SMOKE: not usable' $OUT/w.out) = 4 ]"
need "pub equals the published class's step at both states" "[ \$(grep -c '\] PUB CHECK ' $OUT/w.out) = 2 ]"
need "no prediction key is printed by a smoke" "! grep -Eq 'K(10|01)_(mu|a)_500' $OUT/w.out"

echo "== (2) a flipped v is stopped by gate 7"
$WS YTBM1_FORCE=7 YTBM1_STATES=150 YOUT=$OUT/force bash $B/run_tbm1.sh > $OUT/force.out 2>&1; r=$?
need "exit 8, a column-0 stop line naming gate 7, no ROW line" \
  "[ $r = 8 ] && grep -q '^INVESTIGATE: Tb.m1 gate 7 ' $OUT/force.out && ! grep -q '^ROW ' $OUT/force.out"

echo "== (3) wrapper refusals: each exits before any write"
G=$SCRATCH/hn_logs/bso_Tbm1/smoke_refusal_$$                          # a gated YOUT that must never appear
w6() { local tag=$1 want=$2 code=$3 yout=$4; shift 4; local o r; o=$(env -u Tbm1_WRAP_SMOKE "$@" YOUT=$yout bash $B/run_tbm1.sh 2>&1); r=$?
  need "refused: $tag (exit $code), nothing written" "[ $r = $code ] && echo \"\$o\" | grep -q \"$want\" && [ ! -e $yout ]"; }
GW="env GATE=Tb.m1 REPRO_LOG=/nonexistent YDEV=cuda YLOSS=mse YCONMD5=$CM"
w6 "gated: GATE unset" "not Tb.m1" 3 $G $GW GATE=
w6 "gated: wrong contract md5" "is not the signed contract md5" 3 $G $GW YCONMD5=abc
w6 "gated: a smoke variable (YN)" "YN is a smoke/size variable" 3 $G $GW YN=64
w6 "gated: YDEV=cpu" "a gated run needs YDEV=cuda" 3 $G $GW YDEV=cpu
w6 "gated: YLOSS=ce" "YLOSS must be mse" 3 $G $GW YLOSS=ce
w6 "smoke: YOUT outside held/Tb.m1" "YOUT must be under" 3 $SCRATCH/hn_logs/bso_Tbm1/smoke_refusal2_$$ $WS

echo "== cleanup: the clone"
rm -rf "$CL"
echo "end $(date -Is) rc=$rc" | tee -a "$OUT/provenance.txt"
[ $rc = 0 ] && echo "SMOKE OK ($OUT)" || echo "SMOKE NOT MET ($OUT)"
exit $rc
