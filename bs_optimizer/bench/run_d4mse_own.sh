#!/bin/bash
# run_d4mse_own.sh -- D4MSE.m1 wrapper (contract bs_optimizer/active/inbox/2026-12-14_D4MSE.m1.md, md5
# 9ad6de850aa8ac8ae1698893185e4ff1): d4_ownscale.py on D4MSE's saved states and arm records (input md5s pinned).  Built on
# wrap_common.sh: every refusal runs before any directory is created or any file written.  RUN spec (contract), label
# d4mse_own_s5:
#   env YDEV=cuda YLOSS=mse YOUT=$SCRATCH/hn_logs/bso_D4/own_mse_r1 YCONMD5=<contract md5> ./run_d4mse_own.sh
# Pass line: "D4OWN OK", printed last, only after d4_ownscale.py exit 0, the import subset check 0 and PROVENANCE UNCHANGED.
# CPU smoke: ./smoke_d4mse_own.sh (D4OWN_WRAP_SMOKE=1, tiny model; inputs YOWNREP, YOWNOS and YOUT under
# $SCRATCH/hn_logs/held/D4MSE.m1/).
# Exit codes: 2 usage, or d4_ownscale.py stopped (INVESTIGATE / pool md5 / NONFINITE: nothing read); 3 refusal/abort;
#   5 provenance changed; 6 d4_ownscale.py failed otherwise, or GPU busy (before any write).
set -u
. "$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd -P)/wrap_common.sh"
wc_init D4OWN
: "${YOUT:?YOUT must be set}" "${YCONMD5:?YCONMD5 (contract md5) must be set}"
CONMD5=9ad6de850aa8ac8ae1698893185e4ff1
CONTRACT=bs_optimizer/active/inbox/2026-12-14_D4MSE.m1.md
GPU_MIB=6144                                             # contract Cost
TMIN=20                                                  # contract Cost: timeout 20 min
[ "$YCONMD5" = "$CONMD5" ] || wc_refuse "YCONMD5 is not the signed contract md5 $CONMD5"
wc_refuse_on_gate YD4SMOKE YD4STATES YD4NB YD4BSZ YD4ND YD4NA YD4LSIT YD4NRHO YD4DENSE YD4FORCE YD4HOOKCHECK YD4FORCENANRHO YD4FORCEXNOISE YD4DUMP YD4M1 YD4M1REF YD4ROWS YD4A3 YOWNREP YOWNOS
[ "$WC_SMOKE" = 1 ] || [ "$YDEV" = cuda ] || wc_refuse "a gated run needs YDEV=cuda"
[ "${YLOSS:-mse}" = mse ] || wc_refuse "D4MSE.m1 is squared error: YLOSS must be mse"
if [ "$WC_SMOKE" = 1 ]; then
  ROOT=$SCRATCH/hn_logs/held/D4MSE.m1/
  REP=${YOWNREP:?smoke: YOWNREP must be set}; OS=${YOWNOS:?smoke: YOWNOS must be set}
  case "$REP" in "$ROOT"*) ;; *) wc_refuse "YOWNREP must be under $ROOT";; esac
  case "$OS" in "$ROOT"*) ;; *) wc_refuse "YOWNOS must be under $ROOT";; esac
else
  ROOT=$SCRATCH/hn_logs/bso_D4/
  REP=$SCRATCH/hn_logs/bso_D4/repro_mse_r1; OS=$SCRATCH/hn_logs/bso_D4/onestep_mse_r1
fi
case "$YOUT" in "$ROOT"*) ;; *) wc_refuse "YOUT must be under $ROOT";; esac
LOG=$YOUT.log
IMG=nersc/pytorch:26.01.01
SOAPPY=$SCRATCH/swin_long24/code/optimizer/bench/third_party/soap/soap.py; SOAPMD5=d90c23e2042f506e7f6919e286a5982f
PINPAIRS="$SOAPPY:$SOAPMD5"
if [ "$WC_SMOKE" != 1 ]; then
  PINPAIRS="$PINPAIRS $OS/results.json:c0e3bd460338d0a559290c92407219ec $REP/results.json:d00d80d25609a9d3185c5ec5877a8306 \
$REP/states/state_k150.pt:84a9479ea9ce2c3c12d398d2d7dcd080 $REP/states/state_k300.pt:2a8e146a30041dc12aa4b593c6a43d1b \
$REP/states/state_k500.pt:6359129f184a9d62a9db66fa9a577009 $REP/states/state_k550.pt:db44e5ce4d586ca931746b5caddd40d2"
fi
WC_FILES="run_d4mse_own.sh smoke_d4mse_own.sh wrap_common.sh d4_ownscale.py d4_onestep.py repro_ok.sh gate_check.py check_repro.sh runq.sh yardstick_seq.py series.py rootR.py stepgap.py bso.py diag.py"
WC_SCOPE="bs_optimizer/bench $CONTRACT"
# ---- refusals: nothing is created or written before wc_begin ----
wc_check_absent "$YOUT" "$LOG"
wc_check_clean
wc_check_repro
wc_check_contract "$CONTRACT" "$CONMD5"
for pair in $PINPAIRS; do wc_check_pin "${pair%%:*}" "${pair##*:}"; done
wc_say "PINS OK (soap.py $SOAPMD5$([ "$WC_SMOKE" = 1 ] || echo ", D4MSE's replay and one-step results.json and the four states"))"
[ -f "$REP/results.json" ] && [ -f "$OS/results.json" ] || wc_refuse "an input results.json is missing"
wc_check_gpu_mem "$GPU_MIB"
REPRO_LOG=${REPRO_LOG:-}
WC_INPUTS="$(for p_ in $PINPAIRS; do echo -n "${p_%%:*} "; done) $REPRO_LOG"
[ "$WC_SMOKE" = 1 ] && WC_INPUTS="$WC_INPUTS $REP/results.json $OS/results.json"
# ---- all checks passed: create, then write ----
wc_begin "$YOUT/provenance.txt" "$YOUT"
wc_log "D4MSE.m1: D4MSE's A2, A3 at c* and at their own batch line scales s_b, loss on set A; 1 seed, squared error, single problem, preliminary"
wc_log "image $(shifterimg lookup $IMG 2>/dev/null) ($IMG)"
wc_log "check_repro log: ${REPRO_LOG:-none (smoke: stubbed)}"
export YLOSS=mse YSEED=5 YDEV
if [ "$WC_SMOKE" = 1 ]; then export OMP_NUM_THREADS=${OMP_NUM_THREADS:-4} MKL_NUM_THREADS=${MKL_NUM_THREADS:-4}; wc_log "WRAPPER SMOKE: tiny model, GATE unset, YDEV=cpu (not a gated run)"; fi
set -o pipefail
timeout --signal=TERM --kill-after=60 ${TMIN}m shifter --image=$IMG python -u d4_ownscale.py "$REP" "$OS" "$YOUT" 2>&1 | tee "$LOG"
RC=${PIPESTATUS[0]}
set +o pipefail
wc_log "d4_ownscale.py exit $RC$([ $RC -eq 124 ] && echo " (timeout ${TMIN}m)")"
RC3=0                                                            # import subset check (run_a1late.sh)
LIST=$(md5sum $(for f in $WC_FILES; do readlink -f $f; done) $(readlink -f $SOAPPY))
for f in $(grep -h 'import md5 ' "$LOG" 2>/dev/null | sed 's/.*import md5 \([0-9a-f]*\)  \(.*\)$/\1:\2/' | sort -u); do
  h=${f%%:*}; path=$(readlink -f "${f#*:}")
  want=$(echo "$LIST" | awk -v p="$path" '$2==p {print $1}')
  if [ "$h" != "$want" ]; then wc_log "IMPORT NOT IN LIST OR MD5 DIFFERS: $path ($h vs ${want:-absent})"; RC3=4; fi
done
wc_log "import subset check exit $RC3"
wc_end || exit 5
[ $RC -eq 2 ] && exit 2
[ $RC -eq 0 ] && [ $RC3 -eq 0 ] || exit 6
wc_log "D4MSE.m1 wrapper complete ($LOG)"
wc_log "D4OWN OK"
exit 0
