#!/bin/bash
# smoke_tbm1u1.sh -- Tb.m1.u1 CPU smoke (contract bs_optimizer/theory/inbox/Tb.m1.u1.md, RUN PLAN tbm1u1_smoke_cpu).  A shared
# git clone of ~/Pushforward_hardness at HEAD; tb_m1u1.py, run_tbm1u1.sh and this script (the installed ones when run from
# bs_optimizer/bench) are copied into it and committed there if they differ.  Saved state, N = 64, 3 fresh batches per draw,
# CG 20, CPU only; outputs only under $SCRATCH/hn_logs/held/Tb.m1.u1/smoke/.  Every output is "SMOKE: not usable".
#  (1) the wrapper: gates 1, 2, 4, 5; gate 3 printed, not gated (D, F, A are the CPU's draws at smoke sizes).
#  (2) wrapper refusals.  Pass line: SMOKE OK.
# Usage: ./smoke_tbm1u1.sh
set -u
STAGE=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd -P)
REPO=$HOME/Pushforward_hardness
OUT=$SCRATCH/hn_logs/held/Tb.m1.u1/smoke/run_$(date +%Y%m%d_%H%M%S)_$$
CL=$OUT/clone
mkdir -p "$OUT" || exit 2
echo "host $(hostname) pid $$ start $(date -Is) repo HEAD $(git -C $REPO rev-parse --short HEAD) out $OUT" | tee "$OUT/provenance.txt"
git clone -q --shared "$REPO" "$CL" || exit 2
F3="bs_optimizer/bench/tb_m1u1.py bs_optimizer/bench/run_tbm1u1.sh bs_optimizer/bench/smoke_tbm1u1.sh"
cp -p "$STAGE/tb_m1u1.py" "$STAGE/run_tbm1u1.sh" "$STAGE/smoke_tbm1u1.sh" "$CL/bs_optimizer/bench/" || exit 2
if [ -n "$(git -C "$CL" status --porcelain -- $F3)" ]; then
  git -C "$CL" add -- $F3 && git -C "$CL" -c user.name=smoke -c user.email=smoke@localhost commit -q -m "smoke: Tb.m1.u1 files" -- $F3 || exit 2
  echo "the Tb.m1.u1 files differ from HEAD: committed in the clone only" | tee -a "$OUT/provenance.txt"
else echo "the Tb.m1.u1 files are HEAD's" | tee -a "$OUT/provenance.txt"; fi
B=$CL/bs_optimizer/bench
md5sum "$STAGE/tb_m1u1.py" "$STAGE/run_tbm1u1.sh" "$B/wrap_common.sh" "$B/tb_m1.py" "$B/tb_split.py" "$0" | tee -a "$OUT/provenance.txt"
export CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=4 MKL_NUM_THREADS=4 PYTHONDONTWRITEBYTECODE=1
unset GATE RUNQ_LOCK REPRO_LOG
CM=6345020dc0b1449579a67a897125df6c
WS="env Tbm1u1_WRAP_SMOKE=1 YDEV=cpu YLOSS=mse YCONMD5=$CM YN=64 YNA=64 YNF=128 YCGIT=20 YSNAPS=8,20 YNBOOT=200 YTBM1U1_NB=3"
rc=0
need() { if eval "$2"; then echo "  ok: $1"; else echo "  NOT MET: $1"; rc=1; fi; }

echo "== (1) the wrapper at state 500"
$WS YOUT=$OUT/w bash $B/run_tbm1u1.sh > $OUT/w.out 2>&1; r=$?
grep -E 'GATE|DRAWCHECK|^\[.*\] (PI|PAIR|SOLVE|CORNER|NL|NOTE) |^ROW|^INVESTIGATE|exit|PROVENANCE|Error|ABORT' $OUT/w.out | cut -c1-260
need "wrapper exit 0 with its wrapper-smoke pass line, never the gated pass line" "[ $r = 0 ] && grep -qx 'TBM1U1 WRAP SMOKE OK' $OUT/w.out && ! grep -qx 'TBM1U1 OK' $OUT/w.out"
for n in 1 2 4 5; do need "gate $n OK" "[ \$(grep -c '\] GATE $n OK' $OUT/w.out) = 1 ]"; done
need "gate 3 printed, not gated" "[ \$(grep -c 'GATE 3 printed, not gated' $OUT/w.out) = 1 ]"
need "two ROW lines, each marked SMOKE" "[ \$(grep -c '^ROW a .*SMOKE: not usable' $OUT/w.out) = 2 ]"
need "twelve corner lines printed" "[ \$(grep -c '\] CORNER ' $OUT/w.out) = 12 ]"
need "no prediction key is printed by a smoke" "! grep -Eq '(Kf_diag|Kf_block|KgB_diag)_a_500' $OUT/w.out"

echo "== (2) wrapper refusals: each exits before any write"
G=$SCRATCH/hn_logs/bso_Tbm1.u1/smoke_refusal_$$                       # a gated YOUT that must never appear
w6() { local tag=$1 want=$2 code=$3 yout=$4; shift 4; local o r; o=$(env -u Tbm1u1_WRAP_SMOKE "$@" YOUT=$yout bash $B/run_tbm1u1.sh 2>&1); r=$?
  need "refused: $tag (exit $code), nothing written" "[ $r = $code ] && echo \"\$o\" | grep -q \"$want\" && [ ! -e $yout ]"; }
GW="env GATE=Tb.m1.u1 REPRO_LOG=/nonexistent YDEV=cuda YLOSS=mse YCONMD5=$CM"
w6 "gated: GATE unset" "not Tb.m1.u1" 3 $G $GW GATE=
w6 "gated: wrong contract md5" "is not the signed contract md5" 3 $G $GW YCONMD5=abc
w6 "gated: a smoke variable (YN)" "YN is a smoke/size variable" 3 $G $GW YN=64
w6 "gated: YDEV=cpu" "a gated run needs YDEV=cuda" 3 $G $GW YDEV=cpu
w6 "gated: YLOSS=ce" "YLOSS must be mse" 3 $G $GW YLOSS=ce
w6 "smoke: YOUT outside held/Tb.m1.u1" "YOUT must be under" 3 $SCRATCH/hn_logs/bso_Tbm1.u1/smoke_refusal2_$$ $WS

echo "== cleanup: the clone"
rm -rf "$CL"
echo "end $(date -Is) rc=$rc" | tee -a "$OUT/provenance.txt"
[ $rc = 0 ] && echo "SMOKE OK ($OUT)" || echo "SMOKE NOT MET ($OUT)"
exit $rc
