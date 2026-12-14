#!/bin/bash
# A1 wrapper (contract active/inbox/2026-12-14_A1.md rev 2, md5 d6f66d6b3c855a67262750e2ee13a0d4): the operator readout at the
# four saved SOAP states, no training step, no replay, no reference solve.  Launched by node/swarm/run_task.py, which holds the
# lane lock and runs check_repro (REPRO_LOG); no runq lock is checked here.  Every refusal (args, device, output dir, clean
# tree, repro_ok, contract, soap.py and state pins, GPU free memory) runs before any mkdir or write (wrap_common.sh).
#   YDEV=cpu CUDA_VISIBLE_DEVICES= bash run_mop.sh smoke     (label mop_smoke_cpu; 1 state, cut sizes)
#   YDEV=cuda bash run_mop.sh run                            (label mop_ce; after REPRO OK)
# Output: $SCRATCH/hn_logs/bso_Mop/{smoke,ce}[_r2.._r9] (the first that is absent or empty; nothing is overwritten).
# MOP_OUTROOT replaces the output root only when GATE is unset (tests).
# Pass: 'MOP OK' (smoke: 'MOP SMOKE OK').  Exit: 0 ; 2 bad args ; 3 refused ; 5 provenance changed ; 6 mop.py did not finish or
# GPU busy ; 8 INVESTIGATE / NONFINITE.
set -u
. "$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd -P)/wrap_common.sh"
wc_init MOP
MODE=${1:-}
case "$MODE" in
  smoke) [ "$YDEV" = cpu ] && [ -z "${CUDA_VISIBLE_DEVICES-x}" ] || { echo "ABORT: smoke needs YDEV=cpu CUDA_VISIBLE_DEVICES="; exit 3; }
         SUB=smoke; PYMODE=smoke; TMO=14m;;
  run)   [ "$YDEV" = cuda ] || { echo "ABORT: run needs YDEV=cuda"; exit 3; }
         SUB=ce; PYMODE=run; TMO=40m;;
  *) echo "usage: run_mop.sh smoke|run"; exit 2;;
esac
[ "${YLOSS:-ce}" = ce ] || { echo "ABORT: YLOSS must be ce"; exit 3; }
[ "${YSEED:-5}" = 5 ] || { echo "ABORT: YSEED must be 5 (the states' seed)"; exit 3; }
CONMD5=d6f66d6b3c855a67262750e2ee13a0d4
CONTRACT=bs_optimizer/active/inbox/2026-12-14_A1.md
IMG=nersc/pytorch:26.01.01
SOAPPY=$SCRATCH/swin_long24/code/optimizer/bench/third_party/soap/soap.py
SROOT=$SCRATCH/hn_logs/bso_S5C/s5c_ce_s5/states
ROOT=$SCRATCH/hn_logs/bso_Mop
[ -z "${GATE:-}" ] && ROOT=${MOP_OUTROOT:-$ROOT}
OUTD=""
for c in "$SUB" "$SUB"_r{2..9}; do
  if [ ! -e "$ROOT/$c" ] || { [ -d "$ROOT/$c" ] && [ -z "$(ls -A "$ROOT/$c" 2>/dev/null)" ]; }; then OUTD=$ROOT/$c; break; fi
done
[ -n "$OUTD" ] || wc_refuse "no free output directory under $ROOT ($SUB, ${SUB}_r2.._r9)"
WC_FILES="run_mop.sh wrap_common.sh mop.py stepgap.py diag.py bso.py yardstick_seq.py series.py rootR.py repro_ok.sh gate_check.py check_repro.sh runq.sh"
WC_SCOPE="bs_optimizer/bench $CONTRACT"
# ---- refusals: nothing is created or written before wc_begin ----
wc_check_clean
[ "$MODE" = run ] && wc_check_repro
wc_check_contract "$CONTRACT" "$CONMD5"
wc_check_pin "$SOAPPY" d90c23e2042f506e7f6919e286a5982f "soap.py"
for p in 150:5cdec3c8e22cdb2cd93a933d38d86dd5 300:ce8098602bb46a914919a7dd4d81d90f 500:e5fc3049803e01c81a104c6176cd5674 550:2458422d398713503f5bdca2caeb74a1; do
  [ -f "$SROOT/state_k${p%%:*}.pt" ] || wc_refuse "STATE MD5 MISMATCH: state_k${p%%:*}.pt is missing"
  [ "$(md5sum < "$SROOT/state_k${p%%:*}.pt" | cut -c1-32)" = "${p#*:}" ] || wc_refuse "STATE MD5 MISMATCH: state_k${p%%:*}.pt is not ${p#*:}"
done
wc_say "PINS OK (contract $CONMD5, soap.py d90c23e2, four states)"
[ "$MODE" = run ] && wc_check_gpu_mem 8000
WC_INPUTS="$SOAPPY $SROOT/state_k150.pt $SROOT/state_k300.pt $SROOT/state_k500.pt $SROOT/state_k550.pt ${REPRO_LOG:-}"
# ---- all checks passed: create, then write ----
wc_begin "$OUTD/provenance_$MODE.txt" "$OUTD"
wc_log "A1 mop $MODE: CE seed 5; label: 1 seed, 4 states, one-step, preliminary; output $OUTD"
wc_log "image $(shifterimg lookup $IMG 2>/dev/null) ($IMG) ; check_repro log: ${REPRO_LOG:-none (smoke: CPU)}"
export YDEV YLOSS=ce YSEED=5
if [ "$MODE" = smoke ]; then export OMP_NUM_THREADS=${OMP_NUM_THREADS:-8} MKL_NUM_THREADS=${MKL_NUM_THREADS:-8}; fi
timeout --signal=TERM --kill-after=30 $TMO shifter --image=$IMG python -u mop.py "$PYMODE" "$OUTD/out" 2>&1 | tee "$OUTD/mop.log"
RC=${PIPESTATUS[0]}
wc_log "mop.py $PYMODE exit $RC ($OUTD/mop.log)"
grep -E '^(COSTS|TEST:|SOAP arm|CLASS |OUTCOME|MOP_|MOP DONE|STATE MD5 MISMATCH|OVERLAP|INVESTIGATE|NONFINITE)' "$OUTD/mop.log" >> "$WC_P"
wc_end || exit 5
if [ $RC -eq 8 ] || grep -qE '^(INVESTIGATE|NONFINITE)' "$OUTD/mop.log"; then wc_log "stopped by mop.py (see the line above in mop.log): exit 8"; exit 8; fi
[ $RC -eq 0 ] && grep -q '^MOP DONE' "$OUTD/mop.log" || exit 6
if [ "$MODE" = smoke ]; then wc_log "MOP SMOKE OK"; else wc_log "MOP OK"; fi
exit 0
