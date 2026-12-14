#!/bin/bash
# Tb.u1 wrapper (contract theory/inbox/Tb.u1.md, md5 7a66ed13181818599b51f2cba8f4d6b9).
# Every refusal (args, clean tree, repro_ok, contract, pins, output dirs, GPU memory) runs BEFORE any mkdir or write (wrap_common).
# Launched by node/swarm/run_task.py Tb.u1 <label>, which holds the lane lock, runs check_repro.sh and sets GATE and REPRO_LOG;
# this wrapper takes no runq lock.  Command of each label (bench as cwd):
#   tbu1_mse  YLOSS=mse YIN=$SCRATCH/hn_logs/bso_Tb/smoke_mse/replay YOUT=$SCRATCH/hn_logs/bso_Tb/u1_mse ./run_tbu1.sh
#   tbu1_ce   YLOSS=ce  YIN=$SCRATCH/hn_logs/bso_Tb/smoke_ce/replay  YOUT=$SCRATCH/hn_logs/bso_Tb/u1_ce  ./run_tbu1.sh
# The two replay directories are Tb's smoke-time replays (full 600 steps, checked against MF3; usable True); they are pinned here.
# Outputs: $YOUT (new; never overwritten), provenance and log in ${YOUT}_wrap/.
# Exit: 0 TBU1 RUN OK ; 2 bad args ; 3 refused ; 5 provenance changed ; 6 python failed or GPU busy ; 8 INVESTIGATE.
set -u
. "$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd -P)/wrap_common.sh"
: "${YDEV:=cuda}"; export YDEV
[ $# -eq 0 ] || { echo "usage: YLOSS=mse|ce YIN=<replay dir> YOUT=<new dir> ./run_tbu1.sh"; exit 2; }
for v in YLOSS YIN YOUT; do [ -n "${!v:-}" ] || { echo "usage: $v must be set"; exit 2; }; done
case "$YLOSS" in
  mse) RESMD5=9e87595fd3b14da50fba4a5d739c02d8;;
  ce)  RESMD5=8e64ebbcf47c9873323653e925ee56e5;;
  *) echo "usage: YLOSS must be mse or ce"; exit 2;;
esac
[ "${YSEED:-5}" = 5 ] || { echo "YSEED must be 5"; exit 2; }
wc_init TBU1
CONMD5=7a66ed13181818599b51f2cba8f4d6b9
CONTRACT=bs_optimizer/theory/inbox/Tb.u1.md
IMG=nersc/pytorch:26.01.01
WD=${YOUT}_wrap
WC_FILES="run_tbu1.sh wrap_common.sh tb_why.py tb_split.py a1s1b_red.py rootR.py series.py stepgap.py diag.py bso.py yardstick_seq.py repro_ok.sh gate_check.py check_repro.sh runq.sh"
WC_SCOPE="bs_optimizer/bench $CONTRACT"
# ---- refusals: nothing is created or written before wc_begin ----
[ "$YDEV" = cuda ] || wc_refuse "a gated label needs YDEV=cuda"
wc_refuse_on_gate YN YNF YNA YSTATES YBENCH YEVALMAX
wc_check_absent "$YOUT" "$WD"
wc_check_clean
wc_check_repro
wc_check_contract "$CONTRACT" "$CONMD5"
wc_check_pin "$YIN/results.json" "$RESMD5" "Tb replay $YIN/results.json"
wc_say "PINS OK (contract $CONMD5, replay results.json $RESMD5; tensors are checked against its manifest by tb_why.py)"
wc_check_gpu_mem 4096
WC_INPUTS="$YIN/results.json ${REPRO_LOG:-}"
# ---- all checks passed: create, then write ----
wc_begin "$WD/provenance.txt" "$WD"
wc_log "Tb.u1 $YLOSS: states 150 500 of $YIN; sets D 31001 F 31002 A 31021, TF32 off, float64; label: 1 seed, 2 states per loss, preliminary"
wc_log "image $(shifterimg lookup $IMG 2>/dev/null) ($IMG) ; check_repro log: ${REPRO_LOG:-none}"
export YLOSS YSEED=5 YIN YOUT YRESMD5=$RESMD5
unset YSTATE YTB_SMOKE
timeout --signal=TERM --kill-after=30 8m shifter --image=$IMG python -u tb_why.py > "$WD/run.log" 2>&1
RC=$?
wc_log "tb_why.py exit $RC$([ $RC -eq 124 ] && echo ' (timeout 8m: partial results in results.json)') ($WD/run.log)"
grep -E '^\[.*\] (STATE|CHECK|AUX|LINE|TABLE|TWO|RATE|TB S_LINE|CODECHECKS|SIGNS|GAIN|OUTCOME|COST|INVESTIGATE|DONE)|^(s1gn_|gain2_)|^ABORT' "$WD/run.log" | tee -a "$WC_P"
wc_end || exit 5
if [ $RC -eq 8 ] || grep -Eqs '^\[.*\] INVESTIGATE' "$WD/run.log"; then wc_log "INVESTIGATE: see $WD/run.log"; exit 8; fi
{ [ $RC -eq 0 ] && grep -q 'TBU1 PY OK' "$WD/run.log"; } || exit 6
wc_log "TBU1 RUN OK"
exit 0
