#!/bin/bash
# RUN.u1 wrapper (contract theory/inbox/RUN.u1.md, md5 241859ed648fc78f09791ac84d4971cd).
# Every refusal (args, clean tree, repro_ok, contract, pins, GPU memory, output dirs) runs BEFORE any mkdir or write (wrap_common).
# Every label is launched by node/swarm/run_task.py RUN.u1 <label>, which holds the lane lock, runs check_repro.sh and sets
# GATE (every label, the smoke included) and REPRO_LOG; this wrapper takes no runq lock.
#   runu1_smoke (login CPU):  env CUDA_VISIBLE_DEVICES= YDEV=cpu OMP_NUM_THREADS=8 bash run_runu1.sh smoke
#   runu1 (login GPU, lane 0, <= 6000 MiB):  bash run_runu1.sh mse      (YDEV defaults to cuda)
# Outputs: $SCRATCH/hn_logs/bso_RUNU1/<mode>/ (new; never overwritten), provenance and log in bso_RUNU1/<mode>_wrap/.
# Exit: 0 RUNU1 RUN OK ; 2 bad args ; 3 refused ; 5 provenance changed ; 6 python failed or GPU busy ; 8 INVESTIGATE.
set -u
. "$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd -P)/wrap_common.sh"
MODE=${1:-}
case "$MODE" in
  smoke) ;;
  mse) : "${YDEV:=cuda}"; export YDEV;;
  *) echo "usage: run_runu1.sh smoke|mse"; exit 2;;
esac
[ $# -eq 1 ] || { echo "usage: run_runu1.sh smoke|mse"; exit 2; }
wc_init RUNU1
[ "${YSEED:-5}" = 5 ] || { echo "YSEED must be 5"; exit 2; }
CONMD5=241859ed648fc78f09791ac84d4971cd
CONTRACT=bs_optimizer/theory/inbox/RUN.u1.md
IMG=nersc/pytorch:26.01.01
SOAPPY=$SCRATCH/swin_long24/code/optimizer/bench/third_party/soap/soap.py
H=$SCRATCH/hn_logs
SMS=$H/bso_MSEgap_B/mse_s5_gapB_states
PARENT=$H/bso_LSORD/mse/lsord_mse.pt
OUT=$H/bso_RUNU1/$MODE; WD=$H/bso_RUNU1/${MODE}_wrap
WC_FILES="run_runu1.sh wrap_common.sh runu1_coeffs.py lsord_onestep.py oh1.py bso.py yardstick_seq.py series.py rootR.py repro_ok.sh gate_check.py check_repro.sh runq.sh"
WC_SCOPE="bs_optimizer/bench $CONTRACT"
# ---- refusals: nothing is created or written before wc_begin ----
if [ "$MODE" = smoke ]; then
  [ "$YDEV" = cpu ] || wc_refuse "smoke is a login-CPU run (YDEV=cpu)"
  [ -z "${CUDA_VISIBLE_DEVICES-x}" ] || wc_refuse "smoke needs CUDA_VISIBLE_DEVICES= (empty)"
else
  [ "$YDEV" = cuda ] || wc_refuse "a gated label needs YDEV=cuda"
  wc_refuse_on_gate RUNU1_SMOKE LSORD_SMOKE
fi
wc_check_absent "$OUT" "$WD"
wc_check_clean
if [ "$MODE" != smoke ]; then wc_check_repro; fi
wc_check_contract "$CONTRACT" "$CONMD5"
wc_check_pin "$SOAPPY" d90c23e2042f506e7f6919e286a5982f "soap.py"
wc_check_pin "$PARENT" be6b7aff1df042f01b402faa5153959a "lsord_mse.pt"
wc_check_pin "$SMS/state_k60.pt" 8ae2825567f750ae401b8d3492f888cf
wc_check_pin "$SMS/state_k100.pt" 6526b2ff0f785b2b022440d697135d8b
wc_check_pin "$SMS/state_k300.pt" e6b5a96980dbfe507fcc93c31325683b
wc_check_pin "$SMS/state_k500.pt" e67f6e939d5ab54951d0649c3c65d9ff
wc_say "PINS OK (contract $CONMD5, soap.py d90c23e2, lsord_mse.pt be6b7aff, states)"
if [ "$MODE" != smoke ]; then wc_check_gpu_mem 6000; fi
WC_INPUTS="$SOAPPY $PARENT $SMS/state_k60.pt $SMS/state_k100.pt $SMS/state_k300.pt $SMS/state_k500.pt ${REPRO_LOG:-}"
# ---- all checks passed: create, then write ----
wc_begin "$WD/provenance.txt" "$WD"
wc_log "RUN.u1 $MODE: seed 5, mse; label: 1 seed, preliminary; caps are root-test ESTIMATES, never R"
wc_log "image $(shifterimg lookup $IMG 2>/dev/null) ($IMG) ; check_repro log: ${REPRO_LOG:-none (smoke)}"
export YDEV YLOSS=mse YSEED=5
unset LSORD_SMOKE
if [ "$MODE" = smoke ]; then export RUNU1_SMOKE=1 OMP_NUM_THREADS=${OMP_NUM_THREADS:-8}; export MKL_NUM_THREADS=$OMP_NUM_THREADS
else unset RUNU1_SMOKE; fi
timeout --signal=TERM --kill-after=30 20m shifter --image=$IMG python -u runu1_coeffs.py "$SMS" "$PARENT" "$OUT" > "$WD/run.log" 2>&1
RC=$?
wc_log "runu1_coeffs.py exit $RC ($WD/run.log)"
grep -E '^(PROVENANCE|CONFIG|STATE|C[123] |  |T1FRAC|T3SHARE|AGREE|READING|SAVE|RUNU1|INVESTIGATE)' "$WD/run.log" | tee -a "$WC_P"
wc_end || exit 5
if grep -qs '^INVESTIGATE' "$WD/run.log"; then wc_log "INVESTIGATE line in the run log: exit 8"; exit 8; fi
{ [ $RC -eq 0 ] && grep -q '^RUNU1 OK' "$WD/run.log"; } || exit 6
wc_log "RUNU1 RUN OK"
exit 0
