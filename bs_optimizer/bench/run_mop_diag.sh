#!/bin/bash
# A1.u2 wrapper (contract bs_optimizer/theory/inbox/A1.u2.md, md5 1ef52b25e772daa76cf6324838f5a631): the diagonal and Kronecker
# operators with statistics from 32 and from 1024 sequences at the four saved SOAP states, no training step.  Launched by
# node/swarm/run_task.py, which holds the lane lock and runs check_repro (REPRO_LOG); no runq lock is checked here.  Every
# refusal (args, device, output dir, clean tree, repro_ok, contract, mop.py / soap.py / parent-result / state pins, GPU free
# memory) runs before any mkdir or write (wrap_common.sh).
#   YDEV=cuda bash run_mop_diag.sh smoke                        (label mop_diag_smoke; 1 state, cut sizes)
#   YDEV=cpu CUDA_VISIBLE_DEVICES= bash run_mop_diag.sh smoke   (the same on the CPU)
#   YDEV=cuda bash run_mop_diag.sh ce                           (label mop_diag_ce; after REPRO OK)
# Output: $SCRATCH/hn_logs/bso_MopD/{smoke,ce}[_r2.._r9] (the first that is absent or empty; nothing is overwritten).
# MOPD_OUTROOT replaces the output root only when GATE is unset (tests).
# Pass: 'MOPD OK' (smoke: 'MOPD SMOKE OK').  Exit: 0 ; 2 bad args ; 3 refused ; 5 provenance changed ; 6 mop_diag.py did not
# finish or GPU busy ; 8 INVESTIGATE / NONFINITE.
set -u
. "$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd -P)/wrap_common.sh"
wc_init MOPD
MODE=${1:-}
case "$MODE" in
  smoke) [ "$YDEV" = cuda ] || [ -z "${CUDA_VISIBLE_DEVICES-x}" ] || { echo "ABORT: a cpu smoke needs CUDA_VISIBLE_DEVICES="; exit 3; }
         SUB=smoke; PYMODE=smoke; TMO=14m;;
  ce)    [ "$YDEV" = cuda ] || { echo "ABORT: ce needs YDEV=cuda"; exit 3; }
         SUB=ce; PYMODE=run; TMO=25m;;
  *) echo "usage: run_mop_diag.sh smoke|ce"; exit 2;;
esac
[ "${YLOSS:-ce}" = ce ] || { echo "ABORT: YLOSS must be ce"; exit 3; }
[ "${YSEED:-5}" = 5 ] || { echo "ABORT: YSEED must be 5 (the states' seed)"; exit 3; }
CONMD5=1ef52b25e772daa76cf6324838f5a631
CONTRACT=bs_optimizer/theory/inbox/A1.u2.md
IMG=nersc/pytorch:26.01.01
SOAPPY=$SCRATCH/swin_long24/code/optimizer/bench/third_party/soap/soap.py
SROOT=$SCRATCH/hn_logs/bso_S5C/s5c_ce_s5/states
PARENT=$SCRATCH/hn_logs/bso_Mop/ce/out/results.json
ROOT=$SCRATCH/hn_logs/bso_MopD
[ -z "${GATE:-}" ] && ROOT=${MOPD_OUTROOT:-$ROOT}
OUTD=""
for c in "$SUB" "$SUB"_r{2..9}; do
  if [ ! -e "$ROOT/$c" ] || { [ -d "$ROOT/$c" ] && [ -z "$(ls -A "$ROOT/$c" 2>/dev/null)" ]; }; then OUTD=$ROOT/$c; break; fi
done
[ -n "$OUTD" ] || wc_refuse "no free output directory under $ROOT ($SUB, ${SUB}_r2.._r9)"
WC_FILES="run_mop_diag.sh wrap_common.sh mop_diag.py mop.py stepgap.py diag.py bso.py yardstick_seq.py series.py rootR.py repro_ok.sh gate_check.py check_repro.sh runq.sh"
WC_SCOPE="bs_optimizer/bench $CONTRACT"
# ---- refusals: nothing is created or written before wc_begin ----
wc_check_clean
[ "$MODE" = ce ] && wc_check_repro
wc_check_contract "$CONTRACT" "$CONMD5"
wc_check_pin mop.py 6677345579743e9d581f0153073b33a5 "mop.py"
wc_check_pin "$SOAPPY" d90c23e2042f506e7f6919e286a5982f "soap.py"
wc_check_pin "$PARENT" 5c681eea010ed3906d0bfeffd50eda0c "mop_ce results.json"
for p in 150:5cdec3c8e22cdb2cd93a933d38d86dd5 300:ce8098602bb46a914919a7dd4d81d90f 500:e5fc3049803e01c81a104c6176cd5674 550:2458422d398713503f5bdca2caeb74a1; do
  [ -f "$SROOT/state_k${p%%:*}.pt" ] || wc_refuse "STATE MD5 MISMATCH: state_k${p%%:*}.pt is missing"
  [ "$(md5sum < "$SROOT/state_k${p%%:*}.pt" | cut -c1-32)" = "${p#*:}" ] || wc_refuse "STATE MD5 MISMATCH: state_k${p%%:*}.pt is not ${p#*:}"
done
wc_say "PINS OK (contract $CONMD5, mop.py 66773455, soap.py d90c23e2, mop_ce results 5c681eea, four states)"
wc_check_gpu_mem 8000                     # skipped on YDEV=cpu
WC_INPUTS="$SOAPPY $PARENT $SROOT/state_k150.pt $SROOT/state_k300.pt $SROOT/state_k500.pt $SROOT/state_k550.pt ${REPRO_LOG:-}"
# ---- all checks passed: create, then write ----
wc_begin "$OUTD/provenance_$MODE.txt" "$OUTD"
wc_log "A1.u2 mop_diag $MODE: CE seed 5; label: 1 seed, 4 states, one-step, preliminary; output $OUTD"
wc_log "image $(shifterimg lookup $IMG 2>/dev/null) ($IMG) ; check_repro log: ${REPRO_LOG:-none (smoke)}"
export YDEV YLOSS=ce YSEED=5
if [ "$MODE" = smoke ]; then export OMP_NUM_THREADS=${OMP_NUM_THREADS:-8} MKL_NUM_THREADS=${MKL_NUM_THREADS:-8}; fi
timeout --signal=TERM --kill-after=30 $TMO shifter --image=$IMG python -u mop_diag.py "$PYMODE" "$OUTD/out" 2>&1 | tee "$OUTD/mop_diag.log"
RC=${PIPESTATUS[0]}
wc_log "mop_diag.py $PYMODE exit $RC ($OUTD/mop_diag.log)"
grep -E '^(\[ *[0-9.]+s\] TEST:|ARM |CLASS |  flags |MOPD_|REPRO against|MOPD DONE|STATE MD5 MISMATCH|OVERLAP|INVESTIGATE|NONFINITE)' "$OUTD/mop_diag.log" >> "$WC_P"
wc_end || exit 5
if [ $RC -eq 8 ] || grep -qE '^(INVESTIGATE|NONFINITE)' "$OUTD/mop_diag.log"; then wc_log "stopped by mop_diag.py (see the line above in mop_diag.log): exit 8"; exit 8; fi
[ $RC -eq 0 ] && grep -q '^MOPD DONE' "$OUTD/mop_diag.log" || exit 6
if [ "$MODE" = smoke ]; then wc_log "MOPD SMOKE OK"; else wc_log "MOPD OK"; fi
exit 0
