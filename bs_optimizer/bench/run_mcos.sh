#!/bin/bash
# MCOS wrapper (contract active/inbox/2026-12-13_2354_propose-next_active.md, md5 c93864b76ea171639b2dd23ba42f8197).
# Every refusal (args, clean tree, repro_ok, contract, pins, GPU memory, output dirs) runs BEFORE any mkdir or write (wrap_common).
# Every label is launched by node/swarm/run_task.py MCOS <label>, which holds the lane lock, runs check_repro.sh and sets
# GATE (every label, the smoke included) and REPRO_LOG; this wrapper takes no runq lock.
#   mcos_smoke (login CPU):  bash run_mcos.sh smoke   (the wrapper sets YDEV=cpu and an empty CUDA_VISIBLE_DEVICES)
#   mcos_ce    (login GPU, lane 0, <= 6000 MiB):  bash run_mcos.sh ce      (YDEV defaults to cuda)
# Outputs: $SCRATCH/hn_logs/bso_MCOS/<mode>/ (new; never overwritten), provenance and log in bso_MCOS/<mode>_wrap/.
# Exit: 0 MCOS RUN OK ; 2 bad args ; 3 refused ; 5 provenance changed ; 6 python failed or GPU busy ; 8 INVESTIGATE.
set -u
. "$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd -P)/wrap_common.sh"
MODE=${1:-}
case "$MODE" in
  smoke) export YDEV=cpu CUDA_VISIBLE_DEVICES=;;   # run_task.py passes CUDA_VISIBLE_DEVICES=0 and no YDEV
  ce) : "${YDEV:=cuda}"; export YDEV;;
  *) echo "usage: run_mcos.sh smoke|ce"; exit 2;;
esac
[ $# -eq 1 ] || { echo "usage: run_mcos.sh smoke|ce"; exit 2; }
wc_init MCOS
[ "${YSEED:-5}" = 5 ] || { echo "YSEED must be 5"; exit 2; }
CONMD5=c93864b76ea171639b2dd23ba42f8197
CONTRACT=bs_optimizer/active/inbox/2026-12-13_2354_propose-next_active.md
IMG=nersc/pytorch:26.01.01
SOAPPY=$SCRATCH/swin_long24/code/optimizer/bench/third_party/soap/soap.py
H=$SCRATCH/hn_logs
OUT=$H/bso_MCOS/$MODE; WD=$H/bso_MCOS/${MODE}_wrap
WC_FILES="run_mcos.sh wrap_common.sh mcos.py stepgap.py diag.py series.py bso.py yardstick_seq.py repro_ok.sh gate_check.py check_repro.sh runq.sh"
WC_SCOPE="bs_optimizer/bench $CONTRACT"
# ---- refusals: nothing is created or written before wc_begin ----
if [ "$MODE" != smoke ]; then
  [ "$YDEV" = cuda ] || wc_refuse "a gated label needs YDEV=cuda"
  wc_refuse_on_gate MCOS_SMOKE YB YT YD YV YNB YHO YEVAL YTEMP YK YLR
fi
wc_check_absent "$OUT" "$WD"
wc_check_clean
if [ "$MODE" != smoke ]; then wc_check_repro; fi
wc_check_contract "$CONTRACT" "$CONMD5"
wc_check_pin "$SOAPPY" d90c23e2042f506e7f6919e286a5982f "soap.py"
INP=""
if [ "$MODE" != smoke ]; then
  S22=$H/bso_D4/repro_r22/states; X26=$H/bso_D4/onestep_r26; F1C=$H/bso_A1_sweep0b/ce_s5.json
  wc_check_pin "$F1C" a9cde7cfa7983fead9a44a5b06d18384
  wc_check_pin "$S22/state_k150.pt" fcae3116e772a67c7e8d130ba9830d76
  wc_check_pin "$S22/state_k500.pt" 366d11c86e94ecb6b1be96ed4a571e8b
  wc_check_pin "$X26/x_groups_k150.pt" 7262183ee3a8a4cc641c490c42b3a945
  wc_check_pin "$X26/x_groups_k500.pt" c28f7f31bbaf962c0ae452f7e4c45235
  INP="$F1C $S22/state_k150.pt $S22/state_k500.pt $X26/x_groups_k150.pt $X26/x_groups_k500.pt"
fi
wc_say "PINS OK (contract $CONMD5, soap.py d90c23e2)"
if [ "$MODE" != smoke ]; then wc_check_gpu_mem 6000; fi
WC_INPUTS="$SOAPPY $INP ${REPRO_LOG:-}"
# ---- all checks passed: create, then write ----
wc_begin "$WD/provenance.txt" "$WD"
wc_log "MCOS $MODE: seed 5, CE, published SOAP's trajectory; label: 1 seed, preliminary"
wc_log "image $(shifterimg lookup $IMG 2>/dev/null) ($IMG) ; check_repro log: ${REPRO_LOG:-none (smoke)}"
export YDEV YLOSS=ce YSEED=5 YLR=0.025 YOUT=$OUT
if [ "$MODE" = smoke ]; then
  export MCOS_SMOKE=1 YK=40 YB=4 YT=8 YD=16 YV=32 YHO=16 OMP_NUM_THREADS=${OMP_NUM_THREADS:-8}; export MKL_NUM_THREADS=$OMP_NUM_THREADS
else unset MCOS_SMOKE; export YK=600; fi
timeout --signal=TERM --kill-after=30 30m shifter --image=$IMG python -u mcos.py > "$WD/run.log" 2>&1 < /dev/null
RC=$?
wc_log "mcos.py exit $RC ($WD/run.log)"
grep -E '^(SELFTEST|F1c|REPLAY|NORMS|RECORD|cos_|EST|GDNOISE|rho|STATE|TABLE|READING|MCOS|INVESTIGATE|IMPORTS|ABORT)' "$WD/run.log" | tee -a "$WC_P"
wc_end || exit 5
if grep -qs '^INVESTIGATE' "$WD/run.log"; then wc_log "INVESTIGATE line in the run log: exit 8"; exit 8; fi
{ [ $RC -eq 0 ] && grep -q '^MCOS OK' "$WD/run.log"; } || exit 6
wc_log "MCOS RUN OK"
exit 0
