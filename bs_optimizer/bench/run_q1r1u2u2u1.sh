#!/bin/bash
# q1.r1.u2.u2.u1 wrapper (contract bs_optimizer/theory/inbox/q1.r1.u2.u2.u1.md), on bench/wrap_common.sh.  Started by
# node/swarm/run_task.py (field gate, lane lock, check_repro) in bs_optimizer/bench with GATE=q1.r1.u2.u2.u1 and, for the GPU
# run, REPRO_LOG.
#   YDEV=cpu CUDA_VISIBLE_DEVICES= YLOSS=mse YSEED=7 bash run_q1r1u2u2u1.sh smoke
#   YDEV=cuda YLOSS=mse YSEED=7 bash run_q1r1u2u2u1.sh run
# Outputs: $SCRATCH/hn_logs/bso_q1r1u2u2u1/{smoke,s7}/ (never written into if not empty): provenance.txt, run.log, out/.
# The run needs the smoke's 'Q1R1U2U2U1 SMOKE OK' from the same q1r1u2u2u1_mem.py.  Hard limit: smoke 10 min, run 20 min.
# Exit: 0 ; 2 usage ; 3 refused ; 5 provenance changed ; 6 GPU busy or the python step failed (crash or timeout) ;
#       8 INVESTIGATE (a check failed or a non-finite value).
set -u
. "$(dirname "${BASH_SOURCE[0]}")/wrap_common.sh"
MODE=${1:-}
case "$MODE" in smoke|run) ;; *) echo "usage: run_q1r1u2u2u1.sh smoke|run"; exit 2;; esac
wc_init Q1R1U2U2U1
[ "${GATE:-}" = q1.r1.u2.u2.u1 ] || wc_refuse "GATE is '${GATE:-unset}', not q1.r1.u2.u2.u1 (runs start only through run_task.py)"
[ "${YLOSS:-}" = mse ] || wc_refuse "YLOSS must be mse"
[ "${YSEED:-}" = 7 ] || wc_refuse "YSEED must be 7"
wc_refuse_on_gate YBENCH
IMG=nersc/pytorch:26.01.01
F1C=$SCRATCH/hn_logs/bso_A1_sweep0b/mse_s7.json
Q1R1=$SCRATCH/hn_logs/bso_q1r1/s7/results.json
S6=$SCRATCH/hn_logs/bso_q1r1u3/s6/results.json
SOAP=$SCRATCH/swin_long24/code/optimizer/bench/third_party/soap/soap.py
ROOT=$SCRATCH/hn_logs/bso_q1r1u2u2u1
WC_SCOPE="bs_optimizer/bench"
WC_FILES="run_q1r1u2u2u1.sh q1r1u2u2u1_mem.py wrap_common.sh q1r1_parts.py stepgap.py diag.py bso.py series.py yardstick_seq.py repro_ok.sh"
WC_INPUTS="$F1C $Q1R1 $S6 $SOAP"
WC_CONTRACT=bs_optimizer/theory/inbox/q1.r1.u2.u2.u1.md
if [ "$MODE" = smoke ]; then
  [ "$YDEV" = cpu ] || wc_refuse "smoke needs YDEV=cpu"
  export CUDA_VISIBLE_DEVICES=
  OUT=$ROOT/smoke; TLIM=10m; THREADS=4; ARGS="--smoke"; OKLINE="Q1R1U2U2U1 SMOKE OK"
else
  [ "$YDEV" = cuda ] || wc_refuse "run needs YDEV=cuda"
  OUT=$ROOT/s7; TLIM=20m; THREADS=4; ARGS=""; OKLINE="Q1R1U2U2U1 OK"
fi
wc_check_absent_or_empty "$OUT"
wc_check_clean
wc_check_pin "$F1C" 70bcfd390e445f7d4005707c4acf4dac "the seed-7 F1c reference"
wc_check_pin "$Q1R1" c74f48027befe037991ec04fc72d8f62 "q1.r1's seed-7 results.json"
wc_check_pin "$S6" f5f1cd9db3b4a52e11b5c5a75b3ba2a9 "q1.r1.u3's seed-6 results.json"
wc_check_pin "$SOAP" d90c23e2042f506e7f6919e286a5982f "published soap.py"
wc_check_pin q1r1_parts.py 08d00e330905c9ba1e2d3db11f290a84
if [ "$MODE" = run ]; then
  SELF=$(md5sum < q1r1u2u2u1_mem.py | cut -c1-32)
  wc_check_grep "$ROOT/smoke/provenance.txt" "^Q1R1U2U2U1 SMOKE OK\$" "the smoke has not passed ($ROOT/smoke/provenance.txt)"
  wc_check_grep "$ROOT/smoke/provenance.txt" "^$SELF  q1r1u2u2u1_mem\\.py\$" "the smoke was not run with this q1r1u2u2u1_mem.py ($SELF)"
  wc_check_repro
  wc_check_gpu_mem 4000
fi
wc_begin "$OUT/provenance.txt" "$OUT"
wc_log "q1.r1.u2.u2.u1 $MODE seed 7 MSE: 1 seed, rates 0.02 and 0.025, preliminary"
T=$(date +%s)
YOUT=$OUT OMP_NUM_THREADS=$THREADS MKL_NUM_THREADS=$THREADS timeout --signal=TERM --kill-after=30 $TLIM \
  shifter --image=$IMG python -u q1r1u2u2u1_mem.py $ARGS --out "$OUT/out" 2>&1 | tee "$OUT/run.log"
RC=${PIPESTATUS[0]}
wc_log "q1r1u2u2u1_mem.py $MODE exit $RC wall $(( $(date +%s) - T )) s$([ $RC -eq 124 ] && echo ' (timeout: partial results in out/results.json)')"
wc_end || exit 5
[ $RC -eq 9 ] && { wc_log "INVESTIGATE: a check failed or a non-finite value (code or arithmetic fault; nothing is read)"; exit 8; }
[ $RC -eq 0 ] || exit 6
wc_log "$OKLINE"
