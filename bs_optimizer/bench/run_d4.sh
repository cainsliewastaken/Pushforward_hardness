#!/bin/bash
# D4 rev 2.8 wrapper, code_r26b (contract bs_optimizer/active/inbox/2026-12-01_1430_active-admin-am4_D4-5W-gain-on-SOAP-rev2.7.md,
# md5 c1c77993d0fbb6e14c9ea96851dbfaef; the file name keeps 'rev2.7').  Built on wrap_common.sh: every refusal runs BEFORE any
# directory is created or any file written (args, smoke switch, smoke-only variables, contract md5, YOUT and its log new, clean
# tree, repro_ok, contract committed, pinned inputs, the replay's checks, GPU free memory), so a refused run leaves nothing and
# the same run can be retried.  The onestep stage runs on repro_r22's saved states; the repro stage is kept (same code path as
# rev 2.2) and is used by the CPU smoke to make tiny-model states.
# A gated run is launched by node/swarm/run_task.py D4 <label>, which holds the lane lock, runs check_repro.sh and sets GATE
# and REPRO_LOG (contract Run specs); this wrapper no longer requires a runq lock owner.  RUN spec d4_onestep_ce_r26:
#   env YDEV=cuda YD4STAGE=onestep YD4IN=$SCRATCH/hn_logs/bso_D4/repro_r22 YOUT=$SCRATCH/hn_logs/bso_D4/onestep_r26 YCONMD5=<contract md5> YD4A3=coupled ./run_d4.sh
# The python output goes to $YOUT.log and to stdout (node/<label>.log).  Pass line: "D4 OK", printed last, only after
# d4_onestep.py exit 0, the import subset check 0 and PROVENANCE UNCHANGED.
# CPU smoke (RUN PLAN 1, ./smoke_d4.sh): D4_WRAP_SMOKE=1 CUDA_VISIBLE_DEVICES= YDEV=cpu + d4_onestep.py's smoke variables
#   (YD4SMOKE=1 and the tiny model); repro_ok is stubbed with a printed line by wrap_common (GPU-only); YOUT and YD4IN then
#   live under $SCRATCH/hn_logs/held/D4/ (never under bso_D4/, which holds gated outputs); the pinned repro_r22 results.json
#   md5 is not required (smoke states).
# Exit codes: 2 usage, 3 refusal/abort, 5 provenance changed, 6 d4_onestep.py failed (its exit 2 = INVESTIGATE and exit 3 =
#   NONFINITE appear as 6) or GPU busy (wc_check_gpu_mem, before any write: 'ABORT: GPU ... busy').
# M2 marker (contract RUN PLAN 2a): a state whose noise-corrected M is not positive definite prints a column-0
#   'INVESTIGATE k=..' line and d4_onestep.py goes on (exit 0); this wrapper then prints 'D4 OK' and exits 0.  run_task.py
#   scans no log for stop words; node/debt_check.py still asks for an INVESTIGATED line for bso_D4/*.log.
set -u
. "$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd -P)/wrap_common.sh"
wc_init D4
: "${YOUT:?YOUT must be set}" "${YCONMD5:?YCONMD5 (contract md5) must be set}" "${YD4STAGE:?YD4STAGE (repro|onestep) must be set}"
CONMD5=c1c77993d0fbb6e14c9ea96851dbfaef
CONTRACT=bs_optimizer/active/inbox/2026-12-01_1430_active-admin-am4_D4-5W-gain-on-SOAP-rev2.7.md
REPLAY_CONMD5=2c432af8d49ce54734ca6cff09a93d19          # rev 2.2: the signed contract repro_r22 ran under (rev 2.5 reuses its states)
REPLAY_RJMD5=4b6c066e28b0db71ebe3a80eddea4504           # repro_r22/results.json (the state manifest; contract rev 2.5 L13)
GPU_MIB=6144                                             # wrapper bound: about 2x the estimated peak (~3 GB at YD4ROWS=8 with 74 tangents)
[ "$YCONMD5" = "$CONMD5" ] || wc_refuse "YCONMD5 is not the signed contract md5 $CONMD5"
wc_refuse_on_gate YD4SMOKE YD4STATES YD4NB YD4BSZ YD4ND YD4NA YD4LSIT YD4NRHO YD4DENSE YD4FORCE YD4HOOKCHECK YD4FORCENANRHO YD4FORCEXNOISE
[ "$WC_SMOKE" = 1 ] || [ "$YDEV" = cuda ] || wc_refuse "a gated run needs YDEV=cuda"
case "$YD4STAGE" in
  repro) TMIN=15; ARGS=(replay "$YOUT");;
  onestep) TMIN=60; [ -n "${YD4IN:-}" ] || { echo "ABORT: YD4IN (the replay output directory) must be set for onestep"; exit 2; }
           ARGS=(onestep "$YD4IN" "$YOUT");;
  *) echo "ABORT: YD4STAGE must be repro or onestep"; exit 2;;
esac
if [ "$WC_SMOKE" = 1 ]; then ROOT=$SCRATCH/hn_logs/held/D4/; else ROOT=$SCRATCH/hn_logs/bso_D4/; fi
case "$YOUT" in "$ROOT"*) ;; *) wc_refuse "YOUT must be under $ROOT";; esac
LOG=$YOUT.log
IMG=nersc/pytorch:26.01.01
SOAPPY=$SCRATCH/swin_long24/code/optimizer/bench/third_party/soap/soap.py; SOAPMD5=d90c23e2042f506e7f6919e286a5982f
T150=$SCRATCH/hn_logs/bso_A1s1a_pilot/tensors;     S500=$SCRATCH/hn_logs/bso_A1s3_r1/state500/tensors
F1CJ=$SCRATCH/hn_logs/bso_A1_sweep0b/ce_s5.json;   OHD=$SCRATCH/hn_logs/bso_OH1_v4_ce
PINPAIRS="$T150/theta_150.pt:9fd7c9601cce8b81fea396943c7a8da1 $T150/d_soap.pt:6c6fbf1ac84672432e815d5111702b1c \
$S500/theta_500.pt:abecb63c0f48c130eec4fb0405605ad8 $S500/d_soap.pt:76869d38a2a48430850006cc36e6c4e8 \
$F1CJ:a9cde7cfa7983fead9a44a5b06d18384 $OHD/ce_s5_a1.json:9827064c9ab612698a0f51db3d497da9 \
$OHD/ce_s6_a1.json:63248db7891f5c748cdc7e492d1c0af6 $OHD/ce_s7_a1.json:b9d3ca82f34649a7934c9342bc95c226 $SOAPPY:$SOAPMD5"
WC_FILES="run_d4.sh smoke_d4.sh wrap_common.sh d4_onestep.py repro_ok.sh gate_check.py check_repro.sh runq.sh yardstick_seq.py series.py rootR.py stepgap.py bso.py diag.py"
WC_SCOPE="bs_optimizer/bench $CONTRACT"
# ---- refusals: nothing is created or written before wc_begin ----
wc_check_absent "$YOUT" "$LOG"
wc_check_clean
wc_check_repro
wc_check_contract "$CONTRACT" "$CONMD5"
for pair in $PINPAIRS; do wc_check_pin "${pair%%:*}" "${pair##*:}"; done
wc_say "PINS OK (theta_150, d_SOAP_150, theta_500, d_SOAP_500, F1c ce_s5.json, OH1 v4 CE arm-1 s5/s6/s7, soap.py $SOAPMD5)"
if [ "$YD4STAGE" = onestep ]; then
  case "$YD4IN" in "$ROOT"*) ;; *) wc_refuse "YD4IN must be under $ROOT";; esac
  wc_check_grep "$YD4IN.log" '^D4 REPRO OK$|^\[ *[0-9.]+s\] D4 REPLAY SMOKE DONE' "the replay log $YD4IN.log has no 'D4 REPRO OK' line (smoke: no 'D4 REPLAY SMOKE DONE')"
  wc_check_grep "$YD4IN/provenance.txt" '^PROVENANCE UNCHANGED' "the replay $YD4IN did not end PROVENANCE UNCHANGED"
  # cam r22 fix 1: only this line (printed after exit 0, the import subset check 0 and PROVENANCE UNCHANGED) shows the replay's
  # wrapper completed
  grep -qxF "D4 repro wrapper complete ($YD4IN.log)" "$YD4IN/provenance.txt" 2>/dev/null || wc_refuse "the replay $YD4IN has no 'D4 repro wrapper complete' line (exit 0, import subset check 0, PROVENANCE UNCHANGED)"
  wc_check_grep "$YD4IN/provenance.txt" '^d4_onestep.py repro exit 0$' "the replay $YD4IN did not exit 0"
  wc_check_grep "$YD4IN/provenance.txt" '^import subset check exit 0$' "the replay $YD4IN failed its import subset check"
  wc_check_grep "$YD4IN/provenance.txt" "YCONMD5=($REPLAY_CONMD5|$CONMD5)" "the replay $YD4IN was not run under contract $REPLAY_CONMD5 (rev 2.2) or $CONMD5"
  if [ "$WC_SMOKE" = 1 ]; then wc_say "REPLAY RESULTS PIN not required (smoke states)"
  else wc_check_pin "$YD4IN/results.json" "$REPLAY_RJMD5" "the replay's results.json (repro_r22 manifest)"; fi
  wc_say "REPLAY INPUT OK ($YD4IN; results.json $(md5sum < "$YD4IN/results.json" | cut -c1-32))"
fi
wc_check_gpu_mem "$GPU_MIB"
REPRO_LOG=${REPRO_LOG:-}
WC_INPUTS="$(for p_ in $PINPAIRS; do echo -n "${p_%%:*} "; done) $REPRO_LOG"
[ "$YD4STAGE" = onestep ] && WC_INPUTS="$WC_INPUTS $YD4IN/results.json $YD4IN/provenance.txt $YD4IN.log"
# ---- all checks passed: create, then write ----
wc_begin "$YOUT/provenance.txt" "$YOUT"
wc_log "D4 $YD4STAGE (rev 2.8 code_r26b): published SOAP CE seed 5, lr 0.025, K 600; sets D 31001 (8 groups of 128), A 31021, batches 41000-41063 drawn TF32 off; label: 1 seed, CE only, single-problem, preliminary; stage 2 held for BESTGAIN"
wc_log "image $(shifterimg lookup $IMG 2>/dev/null) ($IMG)"
wc_log "check_repro log: ${REPRO_LOG:-none (smoke: stubbed)}"
export YLOSS=ce YSEED=5 YDEV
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
wc_log "D4 $YD4STAGE wrapper complete ($LOG)"
[ "$YD4STAGE" = onestep ] && wc_log "D4 OK"
exit 0
