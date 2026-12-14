#!/bin/bash
# Tb.u6 wrapper (contract theory/inbox/Tb.u6.md, md5 369c2e2e74316696e7f53b7ee01cf914), on bench/wrap_common.sh.
# Run spec (contract record), label tbu6_ce, started by node/swarm/run_task.py Tb.u6 tbu6_ce, which runs the field gate, holds
# the lane lock, runs check_repro.sh and sets GATE and REPRO_LOG.  runq.sh is not used (its gate_check.py refuses a task id
# with a dot), as in run_tbu2.sh:
#   YLOSS=ce YIN=$SCRATCH/hn_logs/bso_Tb/smoke_ce/replay YOUT=$SCRATCH/hn_logs/bso_Tb/u6_ce ./run_tbu6.sh
# The replay directory is Tb's CE smoke-time replay (full 600 steps, usable True), pinned here.
# Outputs: $YOUT (new; never overwritten), provenance and log in ${YOUT}_wrap/.
# Every refusal (args, gate, outputs, clean tree, repro_ok, contract, pins, GPU memory) runs BEFORE any mkdir or write.
# Code smoke: the Python file directly (YTBU6_SMOKE=1 YDEV=cpu CUDA_VISIBLE_DEVICES=); this wrapper has no smoke mode.
# Exit: 0 TBU6 RUN OK ; 2 bad args ; 3 refused ; 5 provenance changed ; 6 python failed or GPU busy ; 8 INVESTIGATE.
set -u
. "$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd -P)/wrap_common.sh"
: "${YDEV:=cuda}"; export YDEV
[ $# -eq 0 ] || { echo "usage: YLOSS=ce YIN=<replay dir> YOUT=<new dir> ./run_tbu6.sh"; exit 2; }
for v in YLOSS YIN YOUT; do [ -n "${!v:-}" ] || { echo "usage: $v must be set"; exit 2; }; done
[ "$YLOSS" = ce ] || { echo "usage: YLOSS must be ce"; exit 2; }
[ "${YSEED:-5}" = 5 ] || { echo "YSEED must be 5"; exit 2; }
wc_init TBU6
CONMD5=369c2e2e74316696e7f53b7ee01cf914
CONTRACT=bs_optimizer/theory/inbox/Tb.u6.md
RESMD5=8e64ebbcf47c9873323653e925ee56e5
IMG=nersc/pytorch:26.01.01
WD=${YOUT}_wrap
WC_FILES="run_tbu6.sh wrap_common.sh tb_u6.py tb_split.py a1s1b_red.py rootR.py series.py stepgap.py diag.py bso.py yardstick_seq.py repro_ok.sh gate_check.py check_repro.sh runq.sh"
WC_SCOPE="bs_optimizer/bench $CONTRACT"
# ---- refusals: nothing is created or written before wc_begin ----
[ "$WC_SMOKE" = 0 ] || wc_refuse "run_tbu6.sh has no wrapper smoke"
[ "${GATE:-}" = Tb.u6 ] || wc_refuse "GATE is '${GATE:-unset}', not Tb.u6 (start the run with node/swarm/run_task.py)"
[ "$YDEV" = cuda ] || wc_refuse "a gated label needs YDEV=cuda"
wc_refuse_on_gate YN YNF YNBATCH YNBOOT YTBU6_SMOKE YTB_SMOKE YSTATE YBENCH
wc_check_absent "$YOUT" "$WD"
wc_check_clean
wc_check_repro
wc_check_contract "$CONTRACT" "$CONMD5"
wc_check_pin "$YIN/results.json" "$RESMD5" "Tb CE replay $YIN/results.json"
wc_say "PINS OK (contract $CONMD5, replay results.json $RESMD5; tensors are checked against its manifest by tb_u6.py)"
wc_check_gpu_mem 4096
WC_INPUTS="$YIN/results.json ${REPRO_LOG:-}"
# ---- all checks passed: create, then write ----
wc_begin "$WD/provenance.txt" "$WD"
wc_log "Tb.u6 ce: states 150 500, pool batch + 64 fresh batches (seed 31111), F 31002; 1 seed, 2 states, one step, preliminary"
wc_log "image $(shifterimg lookup $IMG 2>/dev/null) ($IMG) ; check_repro log: ${REPRO_LOG:-none}"
export YLOSS YSEED=5 YIN YOUT YRESMD5=$RESMD5
timeout --signal=TERM --kill-after=30 6m shifter --image=$IMG python -u tb_u6.py > "$WD/run.log" 2>&1
RC=$?
wc_log "tb_u6.py exit $RC$([ $RC -eq 124 ] && echo ' (timeout 6m: partial results in results.json)') ($WD/run.log)"
grep -E '^\[.*\] (REPLAY|CHECK|CALLS|CODECHECKS|STATE|OUTCOME|COST|INVESTIGATE|DONE)|^auxs1_|^ABORT|^tb_u6.py:' "$WD/run.log" | tee -a "$WC_P"
wc_end || exit 5
if [ $RC -eq 8 ] || grep -Eqs '^\[.*\] INVESTIGATE' "$WD/run.log"; then wc_log "INVESTIGATE: see $WD/run.log"; exit 8; fi
{ [ $RC -eq 0 ] && grep -q 'TBU6 PY OK' "$WD/run.log"; } || exit 6
wc_log "TBU6 RUN OK"
exit 0
