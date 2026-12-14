#!/bin/bash
# q1.r1 v4 reading of v handling (contract active/inbox/2026-12-13_q1.r1.md).  Started by node/swarm/run_task.py (field gate,
# lane lock, check_repro) in bs_optimizer/bench with GATE=q1.r1.  CPU only; reads saved files.
#   YDEV=cpu CUDA_VISIBLE_DEVICES= bash run_q1r1_vh.sh smoke|run
# Outputs: $SCRATCH/hn_logs/bso_q1r1_vh/{smoke,run}/ (never written into if not empty).  bso_q1r1/ and bso_q1r1u1/ are read
# only.  'run' needs the smoke's 'Q1R1VH SMOKE OK' from the same q1r1_vh.py, and the seed 7 and seed 5 q1.r1 runs ended.
# Exit 3 refusal, 5 provenance changed, 6 the python step did not end with 0 (7 = a check failed: INVESTIGATE line).
set -u
. "$(dirname "${BASH_SOURCE[0]}")/wrap_common.sh"
MODE=${1:-}
case "$MODE" in smoke|run) ;; *) echo "usage: run_q1r1_vh.sh smoke|run"; exit 2;; esac
wc_init Q1R1VH
[ "${GATE:-}" = q1.r1 ] || wc_refuse "GATE is '${GATE:-unset}', not q1.r1 (runs start only through run_task.py)"
[ "$YDEV" = cpu ] || wc_refuse "YDEV must be cpu"
export CUDA_VISIBLE_DEVICES=
IMG=nersc/pytorch:26.01.01
ROOT=$SCRATCH/hn_logs/bso_q1r1_vh
NODE=$SCRATCH/hn_logs/node
WC_SCOPE="bs_optimizer/bench"
WC_FILES="run_q1r1_vh.sh q1r1_vh.py q1r1u1_split.py q1r1_parts.py wrap_common.sh repro_ok.sh"
WC_CONTRACT=bs_optimizer/active/inbox/2026-12-13_q1.r1.md
OUT=$ROOT/$MODE
wc_check_absent_or_empty "$OUT"
wc_check_clean
wc_check_pin q1r1_parts.py 08d00e330905c9ba1e2d3db11f290a84
if [ "$MODE" = run ]; then
  SELF=$(md5sum < q1r1_vh.py | cut -c1-32)
  wc_check_grep "$ROOT/smoke/provenance.txt" "^Q1R1VH SMOKE OK\$" "the smoke has not passed ($ROOT/smoke/provenance.txt)"
  wc_check_grep "$ROOT/smoke/provenance.txt" "^$SELF  q1r1_vh\\.py\$" "the smoke was not run with this q1r1_vh.py ($SELF)"
  for s in 7 5; do
    [ -e "$NODE/q1r1_s${s}_gpu.done" ] || wc_refuse "q1r1_s${s}_gpu has not ended (no $NODE/q1r1_s${s}_gpu.done)"
  done
fi
wc_begin "$OUT/provenance.txt" "$OUT"
wc_log "q1.r1 v handling $MODE: preliminary, per step only, single problem"
T=$(date +%s)
YOUT=$OUT OMP_NUM_THREADS=4 MKL_NUM_THREADS=4 timeout --signal=TERM --kill-after=30 10m \
  shifter --image=$IMG python -u q1r1_vh.py "$MODE" 2>&1 | tee "$OUT/run.log"
RC=${PIPESTATUS[0]}
wc_log "q1r1_vh.py $MODE exit $RC wall $(( $(date +%s) - T )) s"
wc_end || exit 5
[ $RC -eq 0 ] || exit 6
wc_log "Q1R1VH$([ "$MODE" = smoke ] && echo ' SMOKE') OK"
