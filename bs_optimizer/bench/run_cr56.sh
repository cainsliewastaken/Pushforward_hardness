#!/bin/bash
# run_cr56.sh -- CR56.r1 wrapper (contract bs_optimizer/active/inbox/2026-12-14_CR56.r1.md, md5 edba63386f5ca58a88d85969624fccb4),
# on wrap_common.sh with run_bgprior.sh's refusals.  Every refusal runs before any write.
#   ./run_cr56.sh trace <OUT>     cr56_trace.py a1 and a2 -> <OUT>/trace_ce/{a1,a2}/trace.pt
#   ./run_cr56.sh read  <OUT>     cr56_read.py -> <OUT>/read/summary.json   (needs the trace step's "CR56 OK")
# Run by node/swarm/run_task.py: GATE=CR56.r1, YDEV=cuda.  CPU smoke: BG_SMOKE=1 (or CR56_WRAP_SMOKE=1), GATE unset, YDEV=cpu,
# CUDA_VISIBLE_DEVICES empty.  The wrapper's own files go to <OUT>/<mode>_wrap/.
# Exit: 0 CR56 OK ; 2 bad args ; 3 refused ; 5 provenance changed ; 6 a python step did not finish or GPU busy ; 8 INVESTIGATE.
set -u
. "$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd -P)/wrap_common.sh"
[ "${BG_SMOKE:-0}" = 1 ] && CR56_WRAP_SMOKE=1
wc_init CR56
usage() { echo "usage: run_cr56.sh trace|read <OUT>"; exit 2; }
[ $# -eq 2 ] || usage
MODE=$1; OUT=${2%/}
case "$MODE" in trace) NEWD="$OUT/trace_ce"; TMIN=22;; read) NEWD="$OUT/read"; TMIN=30;; *) usage;; esac
WD="$OUT/${MODE}_wrap"
[ "${YLOSS:-ce}" = ce ] || { echo "YLOSS must be ce"; exit 2; }
[ "${YSEED:-5}" = 5 ] || { echo "YSEED must be 5"; exit 2; }
CONMD5=edba63386f5ca58a88d85969624fccb4
CONTRACT=bs_optimizer/active/inbox/2026-12-14_CR56.r1.md
IMG=nersc/pytorch:26.01.01
SOAPPY=$SCRATCH/swin_long24/code/optimizer/bench/third_party/soap/soap.py
H=$SCRATCH/hn_logs
ST=$H/bso_BESTGAIN/states_ce
REFS="$H/bso_OH1_v4_ce/ce_s5_a1.json:9827064c9ab612698a0f51db3d497da9 $H/bso_OH1_v4_ce/ce_s5_a2.json:2f8618a891582a1c0181b7f4e6efee4e"
STATES="$ST/a1/state_k60.pt:68035a056ae92f34cad4a7cdae2b02a1 $ST/a1/state_k100.pt:d6130093471b1bd96ba3f732da5674d7 \
$ST/a1/state_k300.pt:a0c09d810c13beae23e1c70cf1abaaab $ST/a2/state_k60.pt:c8c9f7ab9951922186bd94518a6b80ce \
$ST/a2/state_k100.pt:23636c3f2788f5d5cef367d36bfaff24"
case "$MODE" in trace) PINS="$REFS";; read) PINS="$STATES";; esac
WC_FILES="run_cr56.sh wrap_common.sh cr56_trace.py cr56_read.py bgprior_align.py signfit.py bestgain_grid.py oh1.py bso.py yardstick_seq.py series.py rootR.py repro_ok.sh check_repro.sh"
WC_SCOPE="bs_optimizer/bench $CONTRACT"

# ---- refusals: nothing is created or written before wc_begin ----
if [ "$WC_SMOKE" != 1 ]; then
  [ "$YDEV" = cuda ] || wc_refuse "a gated label needs YDEV=cuda"
  [ "${GATE:-}" = CR56.r1 ] || wc_refuse "a GPU label runs under GATE=CR56.r1 (node/swarm/run_task.py)"
fi
wc_refuse_on_gate BG_SMOKE BG_SMOKE_K BG_POOLN BG_TRAINCHECK BG_WIN BG_T1_NBOOT
wc_check_clean
wc_check_contract "$CONTRACT" "$CONMD5"
wc_check_absent_or_empty "$WD" "$NEWD"
if [ "$MODE" = read ]; then
  [ "$(tail -n 1 "$OUT/trace_wrap/provenance_trace.txt" 2>/dev/null)" = "CR56 OK" ] \
    || wc_refuse "the trace step's provenance does not end with CR56 OK: the plan is halted"
  wc_say "CHAIN OK ($OUT/trace_wrap)"
fi
wc_check_repro
wc_check_pin "$SOAPPY" d90c23e2042f506e7f6919e286a5982f "soap.py"
WC_INPUTS="$SOAPPY"
if [ "$WC_SMOKE" != 1 ]; then                 # the smoke reads the trace's own records, not the saved states
  for pair in $PINS; do wc_check_pin "${pair%%:*}" "${pair##*:}"; WC_INPUTS="$WC_INPUTS ${pair%%:*}"; done
fi
wc_say "PINS OK (contract $CONMD5, soap.py d90c23e2, mode inputs)"
wc_check_gpu_mem 4096
WC_INPUTS="$WC_INPUTS ${REPRO_LOG:-}"
# ---- all checks passed: create, then write ----
wc_begin "$WD/provenance_$MODE.txt" "$WD"
wc_log "CR56.r1 $MODE: seed 5, ce; label: 1 seed, preliminary"
wc_log "image $(shifterimg lookup $IMG 2>/dev/null) ($IMG) ; check_repro log: ${REPRO_LOG:-none (smoke)}"
export YDEV YLOSS=ce YSEED=5
if [ "$WC_SMOKE" = 1 ]; then
  export BG_SMOKE=1 BG_SMOKE_K=${BG_SMOKE_K:-8} OMP_NUM_THREADS=${OMP_NUM_THREADS:-4} MKL_NUM_THREADS=${MKL_NUM_THREADS:-4}
  wc_log "WRAPPER SMOKE (BG_SMOKE=1, cut sizes; not a gated run)"
else unset BG_SMOKE BG_SMOKE_K BG_POOLN BG_TRAINCHECK BG_WIN BG_T1_NBOOT; fi
TO="timeout --signal=TERM --kill-after=30 ${TMIN}m shifter --image=$IMG python -u"
RC=0
KEYS='^(PROVENANCE|ARM|RUN |TRACE|CR56_|SAVE|SETS|CHECK|STATE|  data|  full|  included|  both|  VERDICT|uphill|alpha |wall|READ OK|INVESTIGATE|NONFINITE)'
step() {      # <log> <pass marker> <script> args...: the output goes to the run log in full (predict_score reads its keys)
  local log=$1 mark=$2; shift 2
  $TO "$@" 2>&1 | tee "$log"
  local r=${PIPESTATUS[0]}
  grep -E "$KEYS" "$log" >> "$WC_P"
  wc_log "$* exit $r"
  [ "$r" = 0 ] && grep -qx "$mark" "$log" || RC=1
}
case "$MODE" in
  trace)
    step "$WD/trace_a1.log" "TRACE OK" cr56_trace.py a1 "$OUT/trace_ce/a1"
    [ $RC -eq 0 ] && step "$WD/trace_a2.log" "TRACE OK" cr56_trace.py a2 "$OUT/trace_ce/a2";;
  read) step "$WD/read.log" "READ OK" cr56_read.py "$OUT";;
esac
wc_end || exit 5
if grep -qs '^INVESTIGATE' "$WD"/*.log; then wc_log "INVESTIGATE line(s) in a step log (see above): exit 8"; exit 8; fi
if grep -qsE '^NONFINITE [1-9]' "$WD"/*.log; then wc_log "NONFINITE: NaN-type value(s) printed in a step log (see above): exit 8"; exit 8; fi
[ $RC -eq 0 ] || exit 6
wc_log "CR56 OK"
exit 0
