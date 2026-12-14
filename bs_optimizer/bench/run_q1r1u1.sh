#!/bin/bash
# q1.r1.u1 wrapper (contract theory/inbox/q1.r1.u1.md).  Started by node/swarm/run_task.py (field gate, lane lock,
# check_repro) in bs_optimizer/bench with GATE=q1.r1.u1 and, for GPU runs, REPRO_LOG.
#   YDEV=cpu CUDA_VISIBLE_DEVICES= YLOSS=mse YSEED=6 bash run_q1r1u1.sh smoke
#   YDEV=cuda YLOSS=mse YSEED=<6|7|5> bash run_q1r1u1.sh run
# Outputs: $SCRATCH/hn_logs/bso_q1r1u1/{smoke,s5,s6,s7}/ (never written into if not empty); $SCRATCH/hn_logs/bso_q1r1/ is read
# only.  The seed gate (contract Protocol 3) runs before any write.  A run needs the smoke's 'Q1R1U1 SMOKE OK' from the same
# q1r1u1_split.py.  Hard limit: smoke 15 min, run 30 min.
# Exit 3 refusal, 5 provenance changed, 6 the python step did not end with 0 (7 = a check failed: INVESTIGATE line).
set -u
. "$(dirname "${BASH_SOURCE[0]}")/wrap_common.sh"
MODE=${1:-}
case "$MODE" in smoke|run) ;; *) echo "usage: run_q1r1u1.sh smoke|run"; exit 2;; esac
wc_init Q1R1U1
[ "${GATE:-}" = q1.r1.u1 ] || wc_refuse "GATE is '${GATE:-unset}', not q1.r1.u1 (runs start only through run_task.py)"
[ "${YLOSS:-}" = mse ] || wc_refuse "YLOSS must be mse"
case "${YSEED:-}" in 5|6|7) ;; *) wc_refuse "YSEED must be 5, 6 or 7";; esac
IMG=nersc/pytorch:26.01.01
SOAPPY=$SCRATCH/swin_long24/code/optimizer/bench/third_party/soap/soap.py
ROOT=$SCRATCH/hn_logs/bso_q1r1u1
WC_SCOPE="bs_optimizer/bench"
WC_FILES="run_q1r1u1.sh q1r1u1_split.py q1r1_parts.py wrap_common.sh bso.py yardstick_seq.py series.py rootR.py stepgap.py diag.py repro_ok.sh"
WC_INPUTS="$SOAPPY"
WC_CONTRACT=bs_optimizer/theory/inbox/q1.r1.u1.md
if [ "$MODE" = smoke ]; then
  [ "$YDEV" = cpu ] || wc_refuse "smoke needs YDEV=cpu"
  [ "$YSEED" = 6 ] || wc_refuse "the smoke is seed 6"
  export CUDA_VISIBLE_DEVICES=
  OUT=$ROOT/smoke; TLIM=15m; THREADS=4
else
  [ "$YDEV" = cuda ] || wc_refuse "run needs YDEV=cuda"
  OUT=$ROOT/s$YSEED; TLIM=30m; THREADS=4
fi
wc_check_absent_or_empty "$OUT"
wc_check_clean
wc_check_pin "$SOAPPY" d90c23e2042f506e7f6919e286a5982f "published soap.py"
wc_check_pin q1r1_parts.py 08d00e330905c9ba1e2d3db11f290a84
GATEOUT=$(YSEED=$YSEED python3 -I q1r1u1_split.py gate) || wc_refuse "${GATEOUT#ABORT: }"
wc_say "$GATEOUT"
if [ "$MODE" = run ]; then
  SELF=$(md5sum < q1r1u1_split.py | cut -c1-32)
  wc_check_grep "$ROOT/smoke/provenance.txt" "^Q1R1U1 SMOKE OK\$" "the smoke has not passed ($ROOT/smoke/provenance.txt)"
  wc_check_grep "$ROOT/smoke/provenance.txt" "^$SELF  q1r1u1_split\\.py\$" "the smoke was not run with this q1r1u1_split.py ($SELF)"
  wc_check_repro
  wc_check_gpu_mem 12000
fi
wc_begin "$OUT/provenance.txt" "$OUT"
wc_log "q1.r1.u1 $MODE seed $YSEED: preliminary, per step only, single problem"
T=$(date +%s)
YOUT=$OUT OMP_NUM_THREADS=$THREADS MKL_NUM_THREADS=$THREADS timeout --signal=TERM --kill-after=30 $TLIM \
  shifter --image=$IMG python -u q1r1u1_split.py "$MODE" 2>&1 | tee "$OUT/run.log"
RC=${PIPESTATUS[0]}
wc_log "q1r1u1_split.py $MODE seed $YSEED exit $RC wall $(( $(date +%s) - T )) s$([ $RC -eq 124 ] && echo ' (timeout: partial results in split.json)')"
wc_end || exit 5
[ $RC -eq 0 ] || exit 6
wc_log "Q1R1U1$([ "$MODE" = smoke ] && echo ' SMOKE') OK"
