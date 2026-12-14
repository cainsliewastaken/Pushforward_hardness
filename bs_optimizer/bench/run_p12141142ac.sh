#!/bin/bash
# P12141142ac wrapper (contract bs_optimizer/active/inbox/2026-12-14_1133_propose-next_active.md), on bench/wrap_common.sh.
# Started by node/swarm/run_task.py (field gate, lane lock, check_repro) in bs_optimizer/bench with GATE=P12141142ac and,
# for the GPU run, REPRO_LOG.
#   YDEV=cpu CUDA_VISIBLE_DEVICES= YLOSS=mse YSEED=6 bash run_p12141142ac.sh smoke
#   YDEV=cuda YLOSS=mse YSEED=6 bash run_p12141142ac.sh run
# Outputs: $SCRATCH/hn_logs/bso_p12141142ac/{smoke,s6}/ (never written into if not empty).  The run needs the smoke's
# 'P12141142AC SMOKE OK' from the same p12141142ac_top.py.  Hard limit: smoke 10 min, run 20 min.
# Exit: 0 ; 2 usage ; 3 refused ; 5 provenance changed ; 6 GPU busy or the python step failed (crash or timeout) ;
#       8 INVESTIGATE (a check failed or a non-finite value).
set -u
. "$(dirname "${BASH_SOURCE[0]}")/wrap_common.sh"
MODE=${1:-}
case "$MODE" in smoke|run) ;; *) echo "usage: run_p12141142ac.sh smoke|run"; exit 2;; esac
wc_init P12141142AC
[ "${GATE:-}" = P12141142ac ] || wc_refuse "GATE is '${GATE:-unset}', not P12141142ac (runs start only through run_task.py)"
[ "${YLOSS:-}" = mse ] || wc_refuse "YLOSS must be mse"
[ "${YSEED:-}" = 6 ] || wc_refuse "YSEED must be 6"
wc_refuse_on_gate YIN YSTATES YBENCH
IMG=nersc/pytorch:26.01.01
IN=$SCRATCH/hn_logs/bso_q1r1u2/s6
STATES=$SCRATCH/hn_logs/bso_q1r1/s6/states
ROOT=$SCRATCH/hn_logs/bso_p12141142ac
WC_SCOPE="bs_optimizer/bench"
WC_FILES="run_p12141142ac.sh p12141142ac_top.py wrap_common.sh stepgap.py diag.py bso.py series.py yardstick_seq.py repro_ok.sh"
WC_INPUTS="$IN/results.json"
for s in r0.025_k22 r0.025_k52 r0.025_k97 r0.03_k22 r0.03_k52 r0.03_k97; do WC_INPUTS="$WC_INPUTS $STATES/s6_$s.pt"; done
WC_CONTRACT=bs_optimizer/active/inbox/2026-12-14_1133_propose-next_active.md
if [ "$MODE" = smoke ]; then
  [ "$YDEV" = cpu ] || wc_refuse "smoke needs YDEV=cpu"
  export CUDA_VISIBLE_DEVICES=
  OUT=$ROOT/smoke; TLIM=10m; THREADS=4
else
  [ "$YDEV" = cuda ] || wc_refuse "run needs YDEV=cuda"
  OUT=$ROOT/s6; TLIM=20m; THREADS=4
fi
wc_check_absent_or_empty "$OUT"
wc_check_clean
wc_check_pin "$IN/results.json" 9d69a6b9d1ea4b6f232466de145a8757 "q1.r1.u2's seed-6 results.json"
if [ "$MODE" = run ]; then
  SELF=$(md5sum < p12141142ac_top.py | cut -c1-32)
  wc_check_grep "$ROOT/smoke/provenance.txt" "^P12141142AC SMOKE OK\$" "the smoke has not passed ($ROOT/smoke/provenance.txt)"
  wc_check_grep "$ROOT/smoke/provenance.txt" "^$SELF  p12141142ac_top\\.py\$" "the smoke was not run with this p12141142ac_top.py ($SELF)"
  wc_check_repro
  wc_check_gpu_mem 2000
fi
wc_begin "$OUT/provenance.txt" "$OUT"
wc_log "P12141142ac $MODE seed 6 MSE: 1 seed, 6 states, preliminary"
T=$(date +%s)
YOUT=$OUT YIN=$IN YSTATES=$STATES OMP_NUM_THREADS=$THREADS MKL_NUM_THREADS=$THREADS timeout --signal=TERM --kill-after=30 $TLIM \
  shifter --image=$IMG python -u p12141142ac_top.py "$MODE" 2>&1 | tee "$OUT/run.log"
RC=${PIPESTATUS[0]}
wc_log "p12141142ac_top.py $MODE exit $RC wall $(( $(date +%s) - T )) s$([ $RC -eq 124 ] && echo ' (timeout: partial results in results.json)')"
wc_end || exit 5
[ $RC -eq 8 ] && { wc_log "INVESTIGATE: a check failed or a non-finite value (code or arithmetic fault; nothing is read)"; exit 8; }
[ $RC -eq 0 ] || exit 6
wc_log "P12141142AC$([ "$MODE" = smoke ] && echo ' SMOKE') OK"
