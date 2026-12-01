#!/bin/bash
# D4 rev 2.2 wrapper (contract bs_optimizer/active/inbox/2026-11-30_1810_active-admin_D4-5W-gain-on-SOAP-rev2.2.md, md5 2c432af8...;
# CONSOLIDATED ALL_FOUR_PASS; code_r22: cam fix 1, onestep needs the replay's 'D4 repro wrapper complete' line).  Built on run_a1late.sh (scoped provenance: SCOPE = bs_optimizer/bench + the pinned contract).
# One stage per call; the lane (node/login_run.sh style) runs check_repro first, then runq with the lane's lock:
#   GATE=D4 RUNQ_LOCK=<lane lock> REPRO_LOG=<this lane's check_repro log> ./runq.sh d4_repro_ce   <RUN line command>
#   GATE=D4 ... ./runq.sh d4_onestep_ce <RUN line command>      (only after d4_repro_ce printed "D4 REPRO OK" and exit 0)
#   YD4STAGE=repro   YOUT=<new dir> YCONMD5=2c432af8d49ce54734ca6cff09a93d19 ./run_d4.sh
#   YD4STAGE=onestep YD4IN=<the repro dir> YOUT=<new dir> YCONMD5=... [YD4A3=coupled] ./run_d4.sh
# The python output goes to $YOUT.log (one level under bso_D4/, where debt_check.py scans) and to stdout (node/<label>.log).
# Order: required env; refusals (smoke-only variables, contract md5, existing YOUT); provenance START; runq check; clean tree;
# repro_ok.sh; contract committed and md5; pinned inputs; (onestep) the replay's D4 REPRO OK; d4_onestep.py; import subset
# check; END block, PROVENANCE UNCHANGED.  Every output: 1 seed, CE only, single-problem, preliminary.  Results go to the
# inboxes (coordinator), never from here.
set -u
: "${YOUT:?YOUT must be set}" "${YCONMD5:?YCONMD5 (contract md5) must be set}" "${YD4STAGE:?YD4STAGE (repro|onestep) must be set}"
CONMD5=2c432af8d49ce54734ca6cff09a93d19
CONTRACT=bs_optimizer/active/inbox/2026-11-30_1810_active-admin_D4-5W-gain-on-SOAP-rev2.2.md
[ "$YCONMD5" = "$CONMD5" ] || { echo "ABORT: YCONMD5 is not the signed contract md5 $CONMD5"; exit 3; }
for v_ in YD4SMOKE YD4STATES YD4NB YD4BSZ YD4ND YD4NA YD4LSIT YD4NRHO YD4DENSE YD4FORCE YD4HOOKCHECK YD4FORCENANRHO; do
  [ -z "${!v_:-}" ] || { echo "ABORT: $v_ is a smoke-only variable (set to '${!v_}'); a gated run uses the contract's constants"; exit 3; }
done
case "$YD4STAGE" in
  repro) TMIN=15; ARGS="replay $YOUT";;
  onestep) TMIN=60; : "${YD4IN:?YD4IN (the d4_repro_ce output directory) must be set for onestep}"; ARGS="onestep $YD4IN $YOUT";;
  *) echo "ABORT: YD4STAGE must be repro or onestep"; exit 2;;
esac
case "$YOUT" in "$SCRATCH"/hn_logs/bso_D4/*) ;; *) echo "ABORT: YOUT must be under \$SCRATCH/hn_logs/bso_D4/"; exit 3;; esac
LOG=$YOUT.log
if [ -e "$YOUT" ] || [ -e "$LOG" ]; then echo "ABORT: $YOUT or $LOG exists; use a new YOUT"; exit 3; fi
cd ~/Pushforward_hardness/bs_optimizer/bench || exit 1
mkdir -p "$YOUT"
P="$YOUT/provenance.txt"
GITDIR=~/Pushforward_hardness
IMG=nersc/pytorch:26.01.01
SOAPPY=$SCRATCH/swin_long24/code/optimizer/bench/third_party/soap/soap.py; SOAPMD5=d90c23e2042f506e7f6919e286a5982f
REPRO_LOG=${REPRO_LOG:-$(ls -t $SCRATCH/hn_logs/check_repro_*_$(hostname).log 2>/dev/null | head -1)}
T150=$SCRATCH/hn_logs/bso_A1s1a_pilot/tensors;     S500=$SCRATCH/hn_logs/bso_A1s3_r1/state500/tensors
F1CJ=$SCRATCH/hn_logs/bso_A1_sweep0b/ce_s5.json;   OHD=$SCRATCH/hn_logs/bso_OH1_v4_ce
PINPAIRS="$T150/theta_150.pt:9fd7c9601cce8b81fea396943c7a8da1 $T150/d_soap.pt:6c6fbf1ac84672432e815d5111702b1c \
$S500/theta_500.pt:abecb63c0f48c130eec4fb0405605ad8 $S500/d_soap.pt:76869d38a2a48430850006cc36e6c4e8 \
$F1CJ:a9cde7cfa7983fead9a44a5b06d18384 $OHD/ce_s5_a1.json:9827064c9ab612698a0f51db3d497da9 \
$OHD/ce_s6_a1.json:63248db7891f5c748cdc7e492d1c0af6 $OHD/ce_s7_a1.json:b9d3ca82f34649a7934c9342bc95c226 $SOAPPY:$SOAPMD5"
FILES="run_d4.sh d4_onestep.py repro_ok.sh gate_check.py check_repro.sh runq.sh yardstick_seq.py series.py rootR.py stepgap.py bso.py diag.py"
INPUTS="$(for p_ in $PINPAIRS; do echo -n "${p_%%:*} "; done) ${REPRO_LOG:-}"
[ "$YD4STAGE" = onestep ] && INPUTS="$INPUTS $YD4IN/results.json $YD4IN/provenance.txt $YD4IN.log"
SCOPE="bs_optimizer/bench $CONTRACT"
provcmp() {
  local sh eh sb eb n
  read -r _ sh _ sb <<< "$(echo "$START" | head -1)"; read -r _ eh _ eb <<< "$(echo "$END" | head -1)"
  n=$(git -C $GITDIR rev-list --count $sh..$eh -- $SCOPE 2>/dev/null || echo ERR)
  echo "HEAD start $sh end $eh; branch start $sb end $eb"
  if [ "${START#*$'\n'}" != "${END#*$'\n'}" ] || [ "$sb" != "$eb" ] || [ "$n" != 0 ] || ! git -C $GITDIR diff --quiet $sh $eh -- $SCOPE; then
    echo "PROVENANCE CHANGED (bench/pinned commits since start: $n)"; return 1; fi
  if [ "$sh" = "$eh" ]; then echo "PROVENANCE UNCHANGED"
  else echo "PROVENANCE UNCHANGED (doc-only commits since start: $(git -C $GITDIR rev-list --count $sh..$eh))"; fi
}
prov() {
  echo "git $(git -C $GITDIR rev-parse HEAD) branch $(git -C $GITDIR branch --show-current)"
  echo "git status of bs_optimizer/bench + the pinned contract (must be empty):"; git -C $GITDIR status --porcelain -- $SCOPE
  md5sum $FILES
  echo "pinned / inputs (not in bench):"; md5sum $GITDIR/$CONTRACT $INPUTS
}
START=$(prov)
{ echo "host $(hostname) pid $$ start $(date -Is) CUDA_VISIBLE_DEVICES=${CUDA_VISIBLE_DEVICES:-unset} GATE=${GATE:-unset} RUNQ_LOCK=${RUNQ_LOCK:-unset}"
  echo "gpu $(nvidia-smi --query-gpu=name,uuid,driver_version,memory.used,memory.total --format=csv,noheader 2>/dev/null | tr '\n' ' ')"
  echo "image $(shifterimg lookup $IMG 2>/dev/null) ($IMG)"
  echo "env Y*: $(env | grep '^Y' | sort | tr '\n' ' ')"
  echo "D4 $YD4STAGE: published SOAP CE seed 5, lr 0.025, K 600 (replay at the image's TF32 default, F20's path); sets D 31001, A 31021, batches 41000-41063 drawn TF32 off; label: 1 seed, CE only, single-problem, preliminary"
  echo "check_repro log: ${REPRO_LOG:-none found on $(hostname)}; its ARM line: $(grep -h '^ARM' "${REPRO_LOG:-/dev/null}" 2>/dev/null | tail -1)"
  echo "== START"; echo "$START"; } > "$P"
abort() { echo "ABORT: $*" | tee -a "$P"; exit 3; }
OWN=""; for i in 1 2 3 4 5 6 7 8 9 10; do OWN=$(cat ${RUNQ_LOCK:-$SCRATCH/hn_logs/bso_runlock}/owner 2>/dev/null)
  read -r H_ _ _ _ C_ <<< "$OWN"; [ "${H_:-}" = "$(hostname)" ] && [ "${C_:-}" = "$$" ] && break; OWN=""; sleep 1; done
[ -n "$OWN" ] || abort "not launched by runq.sh on this node (lock owner: $(cat ${RUNQ_LOCK:-$SCRATCH/hn_logs/bso_runlock}/owner 2>/dev/null))"
echo "RUNQ OK ($OWN)" | tee -a "$P"
[ -z "$(git -C $GITDIR status --porcelain -- $SCOPE)" ] || abort "bs_optimizer/bench or the pinned contract has uncommitted changes"
RO=$(./repro_ok.sh "${REPRO_LOG:-}") || abort "${RO#REPRO NOT OK: }"
echo "$RO" | tee -a "$P"
git -C $GITDIR ls-files --error-unmatch "$CONTRACT" >/dev/null 2>&1 || abort "$CONTRACT not committed"
git -C $GITDIR diff --quiet HEAD -- "$CONTRACT" || abort "$CONTRACT differs from HEAD"
[ "$(md5sum < $GITDIR/$CONTRACT | cut -c1-32)" = "$CONMD5" ] || abort "contract md5 is not $CONMD5"
for pair in $PINPAIRS; do
  [ "$(md5sum < ${pair%%:*} | cut -c1-32)" = "${pair##*:}" ] || abort "${pair%%:*} md5 is not ${pair##*:}"
done
echo "PINS OK (theta_150, d_SOAP_150, theta_500, d_SOAP_500, F1c ce_s5.json, OH1 v4 CE arm-1 s5/s6/s7, soap.py $SOAPMD5)" | tee -a "$P"
if [ "$YD4STAGE" = onestep ]; then
  case "$YD4IN" in "$SCRATCH"/hn_logs/bso_D4/*) ;; *) abort "YD4IN must be under \$SCRATCH/hn_logs/bso_D4/";; esac
  grep -qx 'D4 REPRO OK' "$YD4IN.log" 2>/dev/null || abort "the replay log $YD4IN.log has no 'D4 REPRO OK' line"
  grep -q '^PROVENANCE UNCHANGED' "$YD4IN/provenance.txt" 2>/dev/null || abort "the replay $YD4IN did not end PROVENANCE UNCHANGED"
  # cam fix 1: provcmp prints PROVENANCE UNCHANGED before the exit check; only this line (printed after RC = 0, the import
  # subset check RC3 = 0 and PROVENANCE UNCHANGED) shows the replay's wrapper completed
  grep -qxF "D4 repro wrapper complete ($YD4IN.log)" "$YD4IN/provenance.txt" 2>/dev/null || abort "the replay $YD4IN has no 'D4 repro wrapper complete' line (exit 0, import subset check 0, PROVENANCE UNCHANGED)"
  grep -qx 'd4_onestep.py repro exit 0' "$YD4IN/provenance.txt" || abort "the replay $YD4IN did not exit 0"
  grep -qx 'import subset check exit 0' "$YD4IN/provenance.txt" || abort "the replay $YD4IN failed its import subset check"
  grep -q "YCONMD5=$CONMD5" "$YD4IN/provenance.txt" || abort "the replay $YD4IN was not run under contract $CONMD5"
  echo "REPLAY INPUT OK ($YD4IN; results.json $(md5sum < $YD4IN/results.json | cut -c1-32))" | tee -a "$P"
fi
export YLOSS=ce YSEED=5 YDEV=cuda          # d4_onestep.py exits if the device differs (SWARM_SETUP §2c)
echo "YDEV $YDEV ; YD4A3 ${YD4A3:-coupled (default)} ; YD4ROWS ${YD4ROWS:-8 (default)}" | tee -a "$P"
set -o pipefail
timeout --signal=TERM --kill-after=60 ${TMIN}m shifter --image=$IMG python -u d4_onestep.py $ARGS 2>&1 | tee "$LOG"
RC=${PIPESTATUS[0]}
set +o pipefail
echo "d4_onestep.py $YD4STAGE exit $RC$([ $RC -eq 124 ] && echo " (timeout ${TMIN}m)")" | tee -a "$P"
RC3=0                                                            # import subset check (run_a1late.sh)
LIST=$(md5sum $(for f in $FILES; do readlink -f $f; done) $(readlink -f $SOAPPY))
for f in $(grep -h 'import md5 ' "$LOG" 2>/dev/null | sed 's/.*import md5 \([0-9a-f]*\)  \(.*\)$/\1:\2/' | sort -u); do
  h=${f%%:*}; path=$(readlink -f "${f#*:}")
  want=$(echo "$LIST" | awk -v p="$path" '$2==p {print $1}')
  if [ "$h" != "$want" ]; then echo "IMPORT NOT IN LIST OR MD5 DIFFERS: $path ($h vs ${want:-absent})" | tee -a "$P"; RC3=4; fi
done
echo "import subset check exit $RC3" | tee -a "$P"
END=$(prov)
{ echo "== END $(date -Is)"; echo "$END"; } >> "$P"
provcmp | tee -a "$P"; [ ${PIPESTATUS[0]} -eq 0 ] || exit 5
[ $RC -eq 0 ] && [ $RC3 -eq 0 ] || exit 6
echo "D4 $YD4STAGE wrapper complete ($LOG)" | tee -a "$P"
