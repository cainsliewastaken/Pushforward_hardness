#!/bin/bash
# run_d4mse.sh -- D4MSE wrapper (contract bs_optimizer/active/inbox/2026-12-14_D4MSE.md, md5 a49ddb9326dabfade86f373b081deca4):
# run_d4.sh's stages with d4_onestep.py on squared error (YLOSS=mse).  Built on wrap_common.sh: every refusal runs before any
# directory is created or any file written.  A gated run is launched by node/swarm/run_task.py D4MSE <label> (lane lock,
# check_repro.sh, GATE, REPRO_LOG).  RUN specs (contract):
#   d4mse_repro_s5    env YDEV=cuda YLOSS=mse YD4STAGE=repro YOUT=$SCRATCH/hn_logs/bso_D4/repro_mse_r1 YCONMD5=<md5> ./run_d4mse.sh
#   d4mse_onestep_s5  env YDEV=cuda YLOSS=mse YD4STAGE=onestep YD4IN=$SCRATCH/hn_logs/bso_D4/repro_mse_r1 \
#                       YOUT=$SCRATCH/hn_logs/bso_D4/onestep_mse_r1 YCONMD5=<md5> YD4A3=coupled YD4DUMP=1 ./run_d4mse.sh
# Pass lines: "D4 REPRO OK" (printed by d4_onestep.py); "D4 OK" (onestep), printed last, only after d4_onestep.py exit 0, the
# import subset check 0 and PROVENANCE UNCHANGED.
# Pool identity (Method 7): a gated repro that finds an earlier passing replay (bso_D4/repro_mse*/results.json with
# repro_ok) asserts its two pool md5s (YD4POOLREF, set here; 'POOL MD5 MISMATCH' otherwise); the first one records them.
# CPU smoke: ./smoke_d4mse.sh (D4MSE_WRAP_SMOKE=1, tiny model; YOUT and YD4IN under $SCRATCH/hn_logs/held/D4MSE/).
# Exit codes: 2 usage, 3 refusal/abort, 5 provenance changed, 6 d4_onestep.py failed (its exit 1 = replay not reproduced or
#   pool md5 differs, 2 = INVESTIGATE, 3 = NONFINITE appear as 6) or GPU busy (before any write).
# M2 marker: a state whose noise-corrected M is not positive definite prints a column-0 'INVESTIGATE k=..' line and
#   d4_onestep.py goes on (exit 0).  A threshold hit at k = 150 prints 'THRESHOLD FLAG' and does not stop (Method 5).
set -u
. "$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd -P)/wrap_common.sh"
wc_init D4MSE
: "${YOUT:?YOUT must be set}" "${YCONMD5:?YCONMD5 (contract md5) must be set}" "${YD4STAGE:?YD4STAGE (repro|onestep) must be set}"
CONMD5=a49ddb9326dabfade86f373b081deca4
CONTRACT=bs_optimizer/active/inbox/2026-12-14_D4MSE.md
GPU_MIB=6144                                             # contract Cost: peak 3-3.5 GB, wrapper needs >= 6144 MiB free
[ "$YCONMD5" = "$CONMD5" ] || wc_refuse "YCONMD5 is not the signed contract md5 $CONMD5"
wc_refuse_on_gate YD4SMOKE YD4STATES YD4NB YD4BSZ YD4ND YD4NA YD4LSIT YD4NRHO YD4DENSE YD4FORCE YD4HOOKCHECK YD4FORCENANRHO YD4FORCEXNOISE YD4POOLREF YD4M1 YD4M1REF
[ "$WC_SMOKE" = 1 ] || [ "$YDEV" = cuda ] || wc_refuse "a gated run needs YDEV=cuda"
[ "${YLOSS:-mse}" = mse ] || wc_refuse "D4MSE is squared error: YLOSS must be mse"
[ "$WC_SMOKE" = 1 ] || [ "${YD4A3:-coupled}" = coupled ] || wc_refuse "a gated run needs YD4A3=coupled (contract Method: A3 coupled)"
[ "$WC_SMOKE" = 1 ] || [ "$YD4STAGE" != onestep ] || [ "${YD4DUMP:-0}" = 1 ] || wc_refuse "a gated onestep needs YD4DUMP=1 (contract Method 10)"
case "$YD4STAGE" in
  repro) TMIN=15; ARGS=(replay "$YOUT");;
  onestep) TMIN=60; [ -n "${YD4IN:-}" ] || { echo "ABORT: YD4IN (the replay output directory) must be set for onestep"; exit 2; }
           ARGS=(onestep "$YD4IN" "$YOUT");;
  *) echo "ABORT: YD4STAGE must be repro or onestep"; exit 2;;
esac
if [ "$WC_SMOKE" = 1 ]; then ROOT=$SCRATCH/hn_logs/held/D4MSE/; else ROOT=$SCRATCH/hn_logs/bso_D4/; fi
case "$YOUT" in "$ROOT"*) ;; *) wc_refuse "YOUT must be under $ROOT";; esac
LOG=$YOUT.log
IMG=nersc/pytorch:26.01.01
SOAPPY=$SCRATCH/swin_long24/code/optimizer/bench/third_party/soap/soap.py; SOAPMD5=d90c23e2042f506e7f6919e286a5982f
F1CJ=$SCRATCH/hn_logs/bso_A1_sweep0b/mse_s5.json
PINPAIRS="$F1CJ:a9c0fb6cf1e25e3021ed3687fa3335ba $SOAPPY:$SOAPMD5"
WC_FILES="run_d4mse.sh smoke_d4mse.sh wrap_common.sh d4_onestep.py repro_ok.sh gate_check.py check_repro.sh runq.sh yardstick_seq.py series.py rootR.py stepgap.py bso.py diag.py"
WC_SCOPE="bs_optimizer/bench $CONTRACT"
# ---- refusals: nothing is created or written before wc_begin ----
wc_check_absent "$YOUT" "$LOG"
wc_check_clean
wc_check_repro
wc_check_contract "$CONTRACT" "$CONMD5"
for pair in $PINPAIRS; do wc_check_pin "${pair%%:*}" "${pair##*:}"; done
wc_say "PINS OK (F1c mse_s5.json, soap.py $SOAPMD5)"
if [ "$YD4STAGE" = onestep ]; then
  case "$YD4IN" in "$ROOT"*) ;; *) wc_refuse "YD4IN must be under $ROOT";; esac
  wc_check_grep "$YD4IN.log" '^D4 REPRO OK$|^\[ *[0-9.]+s\] D4 REPLAY SMOKE DONE' "the replay log $YD4IN.log has no 'D4 REPRO OK' line (smoke: no 'D4 REPLAY SMOKE DONE')"
  wc_check_grep "$YD4IN/provenance.txt" '^PROVENANCE UNCHANGED' "the replay $YD4IN did not end PROVENANCE UNCHANGED"
  # cam r22 fix 1: only this line (printed after exit 0, the import subset check 0 and PROVENANCE UNCHANGED) shows the replay's
  # wrapper completed
  grep -qxF "D4MSE repro wrapper complete ($YD4IN.log)" "$YD4IN/provenance.txt" 2>/dev/null || wc_refuse "the replay $YD4IN has no 'D4MSE repro wrapper complete' line (exit 0, import subset check 0, PROVENANCE UNCHANGED)"
  wc_check_grep "$YD4IN/provenance.txt" '^d4_onestep.py repro exit 0$' "the replay $YD4IN did not exit 0"
  wc_check_grep "$YD4IN/provenance.txt" '^import subset check exit 0$' "the replay $YD4IN failed its import subset check"
  wc_check_grep "$YD4IN/provenance.txt" "YCONMD5=$CONMD5" "the replay $YD4IN was not run under contract $CONMD5"
  [ -f "$YD4IN/results.json" ] || wc_refuse "the replay $YD4IN has no results.json"
  wc_say "REPLAY INPUT OK ($YD4IN; results.json $(md5sum < "$YD4IN/results.json" | cut -c1-32))"
fi
if [ "$YD4STAGE" = repro ] && [ "$WC_SMOKE" != 1 ]; then
  for f_ in "$SCRATCH"/hn_logs/bso_D4/repro_mse*/results.json; do
    if grep -q '"repro_ok": true' "$f_" 2>/dev/null; then export YD4POOLREF=$f_; break; fi
  done
  wc_say "POOL REFERENCE ${YD4POOLREF:-none (first replay: the md5s are recorded)}"
fi
wc_check_gpu_mem "$GPU_MIB"
REPRO_LOG=${REPRO_LOG:-}
WC_INPUTS="$(for p_ in $PINPAIRS; do echo -n "${p_%%:*} "; done) $REPRO_LOG"
[ "$YD4STAGE" = onestep ] && WC_INPUTS="$WC_INPUTS $YD4IN/results.json $YD4IN/provenance.txt $YD4IN.log"
[ -n "${YD4POOLREF:-}" ] && WC_INPUTS="$WC_INPUTS $YD4POOLREF"
# ---- all checks passed: create, then write ----
wc_begin "$YOUT/provenance.txt" "$YOUT"
wc_log "D4MSE $YD4STAGE: published SOAP MSE seed 5, lr 0.015, K 600; sets D 31001 (8 groups of 128), A 31021, batches 41000-41063 drawn TF32 off; label: 1 seed, squared error, single problem, preliminary"
wc_log "image $(shifterimg lookup $IMG 2>/dev/null) ($IMG)"
wc_log "check_repro log: ${REPRO_LOG:-none (smoke: stubbed)}"
export YLOSS=mse YSEED=5 YDEV
if [ "$WC_SMOKE" = 1 ]; then export OMP_NUM_THREADS=${OMP_NUM_THREADS:-4} MKL_NUM_THREADS=${MKL_NUM_THREADS:-4}; wc_log "WRAPPER SMOKE: tiny model, GATE unset, YDEV=cpu (not a gated run)"; fi
wc_log "YDEV $YDEV ; YD4A3 ${YD4A3:-coupled (default)} ; YD4ROWS ${YD4ROWS:-8 (default)}"
set -o pipefail
timeout --signal=TERM --kill-after=60 ${TMIN}m shifter --image=$IMG python -u d4_onestep.py "${ARGS[@]}" 2>&1 | tee "$LOG"
RC=${PIPESTATUS[0]}
set +o pipefail
wc_log "d4_onestep.py $YD4STAGE exit $RC$([ $RC -eq 124 ] && echo " (timeout ${TMIN}m)")"
RC3=0                                                            # import subset check (run_a1late.sh)
LIST=$(md5sum $(for f in $WC_FILES; do readlink -f $f; done) $(readlink -f $SOAPPY))
for f in $(grep -h 'import md5 ' "$LOG" 2>/dev/null | sed 's/.*import md5 \([0-9a-f]*\)  \(.*\)$/\1:\2/' | sort -u); do
  h=${f%%:*}; path=$(readlink -f "${f#*:}")
  want=$(echo "$LIST" | awk -v p="$path" '$2==p {print $1}')
  if [ "$h" != "$want" ]; then wc_log "IMPORT NOT IN LIST OR MD5 DIFFERS: $path ($h vs ${want:-absent})"; RC3=4; fi
done
wc_log "import subset check exit $RC3"
wc_end || exit 5
[ $RC -eq 0 ] && [ $RC3 -eq 0 ] || exit 6
wc_log "D4MSE $YD4STAGE wrapper complete ($LOG)"
[ "$YD4STAGE" = onestep ] && wc_log "D4 OK"
exit 0
