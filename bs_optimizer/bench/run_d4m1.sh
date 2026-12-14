#!/bin/bash
# run_d4m1.sh -- task D4.m1 (contract bs_optimizer/theory/inbox/D4.m1.md): the replay of d4_onestep_ce_r26 with YD4M1=1 (arms
# A4, A5, A6, A6s, A2s, A3s beside A0-A3; d4_onestep.py + d4_m1.py) on repro_r22's saved states.  Built as run_d4.sh on
# wrap_common.sh (every refusal runs before any write).  A gated run is launched by node/swarm/run_task.py D4.m1 <label>:
#   env YDEV=cuda YD4STAGE=onestep YD4IN=$SCRATCH/hn_logs/bso_D4/repro_r22 YOUT=$SCRATCH/hn_logs/bso_D4/onestep_m1 YCONMD5=<contract md5> YD4A3=coupled ./run_d4m1.sh
# The python output goes to $YOUT.log and to stdout.  Pass line: "D4M1 OK", printed last, only after d4_onestep.py exit 0, the
# import subset check 0 and PROVENANCE UNCHANGED.  CPU smoke: ./smoke_d4m1.sh (D4M1_WRAP_SMOKE=1; YOUT and YD4IN under
# $SCRATCH/hn_logs/held/D4.m1/ and held/; the pinned replay and reference md5s are not required).
# Exit codes: as run_d4.sh (2 usage, 3 refusal/abort, 5 provenance changed, 6 d4_onestep.py failed or GPU busy).  A column-0
# 'INVESTIGATE k=..' line (M not positive definite, a non-positive scale) does not stop the run; a failed check (i)-(iii) does.
set -u
. "$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd -P)/wrap_common.sh"
wc_init D4M1
: "${YOUT:?YOUT must be set}" "${YCONMD5:?YCONMD5 (contract md5) must be set}" "${YD4STAGE:?YD4STAGE (onestep) must be set}"
CONMD5=c6c495a22dec0d24545bc8d2bfc0839c
CONTRACT=bs_optimizer/theory/inbox/D4.m1.md
D4_CONMD5=c1c77993d0fbb6e14c9ea96851dbfaef         # D4 rev 2.8
REPLAY_CONMD5=2c432af8d49ce54734ca6cff09a93d19          # rev 2.2: the signed contract repro_r22 ran under (rev 2.5 reuses its states)
REPLAY_RJMD5=4b6c066e28b0db71ebe3a80eddea4504           # repro_r22/results.json (the state manifest; contract rev 2.5 L13)
REF=$SCRATCH/hn_logs/bso_D4/onestep_r26/results.json; REFMD5=2429893ce8b0cead83fe5961e2de1065   # check (i)
GPU_MIB=6144                                             # contract Run and cost 2 (d4_onestep_ce_r26 peaked at 3163 MiB)
[ "$YCONMD5" = "$CONMD5" ] || wc_refuse "YCONMD5 is not the signed contract md5 $CONMD5"
wc_refuse_on_gate YD4SMOKE YD4STATES YD4NB YD4BSZ YD4ND YD4NA YD4LSIT YD4NRHO YD4DENSE YD4FORCE YD4HOOKCHECK YD4FORCENANRHO YD4FORCEXNOISE YD4M1REF
[ "$WC_SMOKE" = 1 ] || [ "$YDEV" = cuda ] || wc_refuse "a gated run needs YDEV=cuda"
[ "$YD4STAGE" = onestep ] || { echo "ABORT: YD4STAGE must be onestep (D4.m1 reuses repro_r22's states)"; exit 2; }
[ -n "${YD4IN:-}" ] || { echo "ABORT: YD4IN (the replay output directory) must be set for onestep"; exit 2; }
[ "${YD4A3:-coupled}" = coupled ] || wc_refuse "D4.m1 needs YD4A3=coupled"
TMIN=40; ARGS=(onestep "$YD4IN" "$YOUT")
if [ "$WC_SMOKE" = 1 ]; then ROOT=$SCRATCH/hn_logs/held/D4.m1/; INROOT=$SCRATCH/hn_logs/held/; else ROOT=$SCRATCH/hn_logs/bso_D4/; INROOT=$ROOT; fi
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
WC_FILES="run_d4m1.sh smoke_d4m1.sh wrap_common.sh d4_onestep.py d4_m1.py repro_ok.sh gate_check.py check_repro.sh runq.sh yardstick_seq.py series.py rootR.py stepgap.py bso.py diag.py"
WC_SCOPE="bs_optimizer/bench $CONTRACT"
# ---- refusals: nothing is created or written before wc_begin ----
wc_check_absent "$YOUT" "$LOG"
wc_check_clean
wc_check_repro
wc_check_contract "$CONTRACT" "$CONMD5"
for pair in $PINPAIRS; do wc_check_pin "${pair%%:*}" "${pair##*:}"; done
[ "$WC_SMOKE" = 1 ] || wc_check_pin "$REF" "$REFMD5" "check (i)'s reference (d4_onestep_ce_r26 results.json)"
wc_say "PINS OK (theta_150, d_SOAP_150, theta_500, d_SOAP_500, F1c ce_s5.json, OH1 v4 CE arm-1 s5/s6/s7, soap.py $SOAPMD5)"
case "$YD4IN" in "$INROOT"*) ;; *) wc_refuse "YD4IN must be under $INROOT";; esac
wc_check_grep "$YD4IN.log" '^D4 REPRO OK$|^\[ *[0-9.]+s\] D4 REPLAY SMOKE DONE' "the replay log $YD4IN.log has no 'D4 REPRO OK' line (smoke: no 'D4 REPLAY SMOKE DONE')"
wc_check_grep "$YD4IN/provenance.txt" '^PROVENANCE UNCHANGED' "the replay $YD4IN did not end PROVENANCE UNCHANGED"
# cam r22 fix 1: only this line (printed after exit 0, the import subset check 0 and PROVENANCE UNCHANGED) shows the replay's
# wrapper completed
grep -qxF "D4 repro wrapper complete ($YD4IN.log)" "$YD4IN/provenance.txt" 2>/dev/null || wc_refuse "the replay $YD4IN has no 'D4 repro wrapper complete' line (exit 0, import subset check 0, PROVENANCE UNCHANGED)"
wc_check_grep "$YD4IN/provenance.txt" '^d4_onestep.py repro exit 0$' "the replay $YD4IN did not exit 0"
wc_check_grep "$YD4IN/provenance.txt" '^import subset check exit 0$' "the replay $YD4IN failed its import subset check"
wc_check_grep "$YD4IN/provenance.txt" "YCONMD5=($REPLAY_CONMD5|$D4_CONMD5)" "the replay $YD4IN was not run under contract $REPLAY_CONMD5 (rev 2.2) or $D4_CONMD5"
if [ "$WC_SMOKE" = 1 ]; then wc_say "REPLAY RESULTS PIN not required (smoke states)"
else wc_check_pin "$YD4IN/results.json" "$REPLAY_RJMD5" "the replay's results.json (repro_r22 manifest)"; fi
wc_say "REPLAY INPUT OK ($YD4IN; results.json $(md5sum < "$YD4IN/results.json" | cut -c1-32))"
wc_check_gpu_mem "$GPU_MIB"
REPRO_LOG=${REPRO_LOG:-}
WC_INPUTS="$(for p_ in $PINPAIRS; do echo -n "${p_%%:*} "; done) $REPRO_LOG"
WC_INPUTS="$WC_INPUTS $YD4IN/results.json $YD4IN/provenance.txt $YD4IN.log"
[ "$WC_SMOKE" = 1 ] || WC_INPUTS="$WC_INPUTS $REF"
# ---- all checks passed: create, then write ----
wc_begin "$YOUT/provenance.txt" "$YOUT"
wc_log "D4.m1 onestep: published SOAP CE seed 5, lr 0.025, K 600; sets D 31001, A 31021, batches 41000-41063 drawn TF32 off (as d4_onestep_ce_r26); arms A0-A3, A4, A5, A6, A6s, A2s, A3s; label: 1 seed, CE only, single-problem, preliminary"
wc_log "image $(shifterimg lookup $IMG 2>/dev/null) ($IMG)"
wc_log "check_repro log: ${REPRO_LOG:-none (smoke: stubbed)}"
export YLOSS=ce YSEED=5 YDEV YD4M1=1
if [ "$WC_SMOKE" = 1 ]; then export OMP_NUM_THREADS=${OMP_NUM_THREADS:-4} MKL_NUM_THREADS=${MKL_NUM_THREADS:-4}; wc_log "WRAPPER SMOKE: tiny model, GATE unset, YDEV=cpu (not a gated run)"; fi
wc_log "YDEV $YDEV ; YD4A3 ${YD4A3:-coupled (default)} ; YD4ROWS ${YD4ROWS:-8 (default)}"
set -o pipefail
timeout --signal=TERM --kill-after=60 ${TMIN}m shifter --image=$IMG python -u d4_onestep.py "${ARGS[@]}" 2>&1 | tee "$LOG"
RC=${PIPESTATUS[0]}
set +o pipefail
wc_log "d4_onestep.py $YD4STAGE (YD4M1=1) exit $RC$([ $RC -eq 124 ] && echo " (timeout ${TMIN}m)")"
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
wc_log "D4.m1 onestep wrapper complete ($LOG)"
wc_log "D4M1 OK"
exit 0
