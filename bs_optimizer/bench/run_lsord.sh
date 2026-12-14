#!/bin/bash
# LSORD wrapper (contract theory/inbox/LSORD.u3.md, md5 f561ea5731eee103e3a480cedb91d636; it keeps the CE leg of the parent
# contract active/inbox/2026-12-13_2359_propose-next_active.md unchanged apart from the CE U-check level).
# Every refusal (args, clean tree, repro_ok, contract, pins, GPU memory, output dirs) runs BEFORE any mkdir or write (wrap_common).
# Every label is launched by node/swarm/run_task.py <task> <label> (LSORD.u3 for lsord_ce_r2), which holds the lane lock, runs check_repro.sh and sets
# GATE (every label, the smoke included) and REPRO_LOG; this wrapper takes no runq lock.
#   lsord_smoke (login CPU):  env CUDA_VISIBLE_DEVICES= YDEV=cpu OMP_NUM_THREADS=8 bash run_lsord.sh smoke
#   lsord_mse / lsord_ce (login GPU, lane 0, <= 6000 MiB):  bash run_lsord.sh mse | ce      (YDEV defaults to cuda)
# Outputs: $SCRATCH/hn_logs/bso_LSORD/<mode>/ (new; never overwritten), provenance and log in bso_LSORD/<mode>_wrap/.
#   mode ce writes bso_LSORD/ce_r2/ and ce_r2_wrap/ (ce_wrap holds the stopped run lsord_ce and is never overwritten).
# Exit: 0 LSORD RUN OK ; 2 bad args ; 3 refused ; 5 provenance changed ; 6 python failed or GPU busy ; 8 INVESTIGATE.
set -u
. "$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd -P)/wrap_common.sh"
MODE=${1:-}
case "$MODE" in
  smoke) LOSSW=mse;;
  mse|ce) LOSSW=$MODE; : "${YDEV:=cuda}"; export YDEV;;
  *) echo "usage: run_lsord.sh smoke|mse|ce"; exit 2;;
esac
[ $# -eq 1 ] || { echo "usage: run_lsord.sh smoke|mse|ce"; exit 2; }
wc_init LSORD
[ "${YSEED:-5}" = 5 ] || { echo "YSEED must be 5"; exit 2; }
CONMD5=f561ea5731eee103e3a480cedb91d636
CONTRACT=bs_optimizer/theory/inbox/LSORD.u3.md
IMG=nersc/pytorch:26.01.01
SOAPPY=$SCRATCH/swin_long24/code/optimizer/bench/third_party/soap/soap.py
H=$SCRATCH/hn_logs
SMS=$H/bso_MSEgap_B/mse_s5_gapB_states
SCE=$H/bso_BESTGAIN/states_ce
RUNDIR=$MODE; [ "$MODE" != ce ] || RUNDIR=ce_r2
OUT=$H/bso_LSORD/$RUNDIR; WD=$H/bso_LSORD/${RUNDIR}_wrap
WC_FILES="run_lsord.sh wrap_common.sh lsord_onestep.py oh1.py bso.py yardstick_seq.py series.py rootR.py repro_ok.sh gate_check.py check_repro.sh runq.sh"
# Provenance scope (contract rev 3): the contract and the files this run lists and executes, not all of bs_optimizer/bench,
# so that an install of another task's file during the run does not give exit 5. A commit to one of these still does.
WC_SCOPE=$CONTRACT
for f in $WC_FILES; do WC_SCOPE="$WC_SCOPE bs_optimizer/bench/$f"; done
# ---- refusals: nothing is created or written before wc_begin ----
if [ "$MODE" = smoke ]; then
  [ "$YDEV" = cpu ] || wc_refuse "smoke is a login-CPU run (YDEV=cpu)"
  [ -z "${CUDA_VISIBLE_DEVICES-x}" ] || wc_refuse "smoke needs CUDA_VISIBLE_DEVICES= (empty)"
else
  [ "$YDEV" = cuda ] || wc_refuse "a gated label needs YDEV=cuda"
  wc_refuse_on_gate LSORD_SMOKE
fi
wc_check_absent "$OUT" "$WD"
wc_check_clean
if [ "$MODE" != smoke ]; then wc_check_repro; fi
wc_check_contract "$CONTRACT" "$CONMD5"
wc_check_pin "$SOAPPY" d90c23e2042f506e7f6919e286a5982f "soap.py"
if [ "$LOSSW" = mse ]; then
  SD=$SMS
  wc_check_pin "$SMS/pools.pt" bc874b96d9c141e80e01ecc69f82f5af
  wc_check_pin "$SMS/state_k60.pt" 8ae2825567f750ae401b8d3492f888cf
  wc_check_pin "$SMS/state_k100.pt" 6526b2ff0f785b2b022440d697135d8b
  wc_check_pin "$SMS/state_k300.pt" e6b5a96980dbfe507fcc93c31325683b
  wc_check_pin "$SMS/state_k500.pt" e67f6e939d5ab54951d0649c3c65d9ff
  INP="$SMS/pools.pt $SMS/state_k60.pt $SMS/state_k100.pt $SMS/state_k300.pt $SMS/state_k500.pt"
else
  SD=$SCE
  wc_check_pin "$SCE/a2/state_k60.pt" c8c9f7ab9951922186bd94518a6b80ce
  wc_check_pin "$SCE/a2/state_k100.pt" 23636c3f2788f5d5cef367d36bfaff24
  wc_check_pin "$SCE/a1/state_k300.pt" a0c09d810c13beae23e1c70cf1abaaab
  INP="$SCE/a2/state_k60.pt $SCE/a2/state_k100.pt $SCE/a1/state_k300.pt"
fi
wc_say "PINS OK (contract $CONMD5, soap.py d90c23e2, states)"
if [ "$MODE" != smoke ]; then wc_check_gpu_mem 6000; fi
WC_INPUTS="$SOAPPY $INP ${REPRO_LOG:-}"
# ---- all checks passed: create, then write ----
wc_begin "$WD/provenance.txt" "$WD"
wc_log "LSORD $MODE: seed 5, $LOSSW; label: 1 seed, preliminary; caps are root-test ESTIMATES, never R"
wc_log "image $(shifterimg lookup $IMG 2>/dev/null) ($IMG) ; check_repro log: ${REPRO_LOG:-none (smoke)}"
export YDEV YLOSS=$LOSSW YSEED=5
if [ "$MODE" = smoke ]; then export LSORD_SMOKE=1 OMP_NUM_THREADS=${OMP_NUM_THREADS:-8}; export MKL_NUM_THREADS=$OMP_NUM_THREADS
else unset LSORD_SMOKE; fi
timeout --signal=TERM --kill-after=30 55m shifter --image=$IMG python -u lsord_onestep.py "$SD" "$OUT" > "$WD/run.log" 2>&1
RC=$?
wc_log "lsord_onestep.py exit $RC ($WD/run.log)"
grep -E '^(PROVENANCE|CONFIG|STATE|POOL|SETS|E1|E2|  C|    |  state|VERDICT|CAPFRAC|D k=|NRAISE|SAVE|LSORD|INVESTIGATE)' "$WD/run.log" | tee -a "$WC_P"
wc_end || exit 5
if grep -qs '^INVESTIGATE' "$WD/run.log"; then wc_log "INVESTIGATE line in the run log: exit 8"; exit 8; fi
{ [ $RC -eq 0 ] && grep -q '^LSORD OK' "$WD/run.log"; } || exit 6
wc_log "LSORD RUN OK"
exit 0
