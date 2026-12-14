#!/bin/bash
# E6S wrapper (contract active/inbox/2026-12-14_E6S.md rev 2, md5 ed29e98c258df0f1132a7683829880f4): r and s' at saved states, one
# readout per loss, no training step.  Every refusal (args, smoke switch, output dirs new or empty, runq owner, clean tree,
# repro_ok, contract, soap.py pin, GPU free memory) runs before any mkdir or write (wrap_common.sh).  The seven state md5s are
# checked by e6s.py ('STATE MD5 MISMATCH').
#   gated login GPU (check_repro first):
#     GATE=E6S RUNQ_LOCK=<lane lock> YDEV=cuda YLOSS=ce  YSEED=5 ./runq.sh e6s_ce  ./run_e6s.sh ce  <OUT dir>
#     GATE=E6S RUNQ_LOCK=<lane lock> YDEV=cuda YLOSS=mse YSEED=5 ./runq.sh e6s_mse ./run_e6s.sh mse <OUT dir>
#   OUT dir = $SCRATCH/hn_logs/bso_E6S/{ce,mse}; the wrapper's own files go to <OUT dir>_wrap/.
#   CPU wrapper smoke (GATE unset; 1 state, 2 batches of 8, pools of 32, G set of 16; no nu check):
#     E6S_WRAP_SMOKE=1 YDEV=cpu CUDA_VISIBLE_DEVICES= ./run_e6s.sh ce|mse <OUT dir>
# Pass: 'E6S OK' (smoke: 'E6S SMOKE OK').  Exit: 0 ; 2 bad args ; 3 refused ; 5 provenance changed ; 6 e6s.py did not finish or
# GPU busy ; 8 INVESTIGATE (state md5, nu check, shared sequences, non-finite value).
set -u
. "$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd -P)/wrap_common.sh"
wc_init E6S
MODE=${1:-}; OUTD=${2:-}
case "$MODE" in ce|mse) ;; *) echo "usage: run_e6s.sh ce|mse <OUT dir>"; exit 2;; esac
[ -n "$OUTD" ] || { echo "usage: run_e6s.sh $MODE <OUT dir>"; exit 2; }
[ "${YLOSS:-$MODE}" = "$MODE" ] || { echo "YLOSS must be $MODE"; exit 2; }
[ "${YSEED:-5}" = 5 ] || { echo "YSEED must be 5 (the states' seed)"; exit 2; }
OUTD=${OUTD%/}; WD="${OUTD}_wrap"
CONMD5=ed29e98c258df0f1132a7683829880f4
CONTRACT=bs_optimizer/active/inbox/2026-12-14_E6S.md
IMG=nersc/pytorch:26.01.01
SOAPPY=$SCRATCH/swin_long24/code/optimizer/bench/third_party/soap/soap.py
SROOT=$SCRATCH/hn_logs/bso_BESTGAIN
if [ "$MODE" = ce ]; then
  SFILES="$SROOT/states_ce/a1/state_k60.pt $SROOT/states_ce/a1/state_k100.pt $SROOT/states_ce/a1/state_k300.pt $SROOT/states_ce/a2/state_k60.pt $SROOT/states_ce/a2/state_k100.pt"
else SFILES="$SROOT/states_mse/state_k100.pt $SROOT/states_mse/state_k300.pt"; fi
WC_FILES="run_e6s.sh wrap_common.sh e6s.py repro_ok.sh gate_check.py check_repro.sh oh1.py bso.py yardstick_seq.py series.py rootR.py runq.sh"
WC_SCOPE="bs_optimizer/bench $CONTRACT"
# ---- refusals: nothing is created or written before wc_begin ----
[ "$WC_SMOKE" = 1 ] || [ "$YDEV" = cuda ] || wc_refuse "a gated E6S label needs YDEV=cuda"
wc_refuse_on_gate E6S_SMOKE
wc_check_absent_or_empty "$WD" "$OUTD"
wc_check_runq
wc_check_clean
wc_check_repro
wc_check_contract "$CONTRACT" "$CONMD5"
wc_check_pin "$SOAPPY" d90c23e2042f506e7f6919e286a5982f "soap.py"
for f in $SFILES; do [ -f "$f" ] || wc_refuse "state $f is missing"; done
wc_say "PINS OK (contract $CONMD5, soap.py d90c23e2)"
wc_check_gpu_mem 4096                                          # skipped on CPU; the lane's GPU (exit 6)
WC_INPUTS="$SOAPPY $SFILES ${REPRO_LOG:-}"
# ---- all checks passed: create, then write ----
wc_begin "$WD/provenance_$MODE.txt" "$WD"
wc_log "E6S $MODE: seed 5; label: 1 seed, one synthetic problem, preliminary; states on OH1 v4 design trajectories"
wc_log "image $(shifterimg lookup $IMG 2>/dev/null) ($IMG) ; check_repro log: ${REPRO_LOG:-none (smoke)}"
export YDEV YLOSS=$MODE YSEED=5
if [ "$WC_SMOKE" = 1 ]; then export E6S_SMOKE=1 OMP_NUM_THREADS=${OMP_NUM_THREADS:-4} MKL_NUM_THREADS=${MKL_NUM_THREADS:-4}
  wc_log "WRAPPER SMOKE (E6S_SMOKE=1, cut sizes; not a gated run)"
else unset E6S_SMOKE; fi
RC=0
timeout --signal=TERM --kill-after=30 55m shifter --image=$IMG python -u e6s.py "$MODE" "$SROOT" "$OUTD" > "$WD/e6s.log" 2> "$WD/e6s.err" || RC=1
cat "$WD/e6s.log" | tee -a "$WC_P"
wc_log "e6s.py $MODE rc $RC ($WD/e6s.log, stderr $WD/e6s.err)"
[ $RC -eq 0 ] || tail -n 20 "$WD/e6s.err" | tee -a "$WC_P"
grep -q '^E6S DONE' "$WD/e6s.log" || RC=1
wc_end || exit 5
if grep -qsE '^(INVESTIGATE|NONFINITE [1-9])' "$WD/e6s.log"; then wc_log "INVESTIGATE or NONFINITE line in e6s.log (see above): exit 8"; exit 8; fi
[ $RC -eq 0 ] || exit 6
if [ "$WC_SMOKE" = 1 ]; then wc_log "E6S SMOKE OK"; else wc_log "E6S OK"; fi
exit 0
