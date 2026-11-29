#!/bin/bash
# A1 stage 3 wrapper (contract active/inbox/2026-11-29_1434_active-admin_P2-stage3-decomposition.md rev 5.2, "Compute", "Order").
# Built on run_a1s2_ladder.sh (scoped provenance: SCOPE = bs_optimizer/bench + the pinned contract).  Runs outside the image:
#   ./check_repro.sh   (once, this node, after the last bs_optimizer/bench commit; must print REPRO OK)
#   YOUT=<new dir> YCONMD5=<contract md5> [YN=64 for the smoke | YSMOKE=<smoke dir>] RUNQ_LOCK=... ./runq.sh a1s3 ./run_a1s3.sh
# Order: required env; never mix runs; runq check; provenance START; aborts; a1late_state.py (theta_500, F1c bit-exact) ->
# $YOUT/state500; a1s3_split.py at theta_150 -> $YOUT/s150, at theta_500 -> $YOUT/s500; combine -> $YOUT/combined.json;
# import subset check; END block, PROVENANCE UNCHANGED, A1S3 OK.  Hard limits: 5m + 20m + 20m (45 min overall).
# Every output: 1 seed, 2 states, CE only, preliminary.  Results go to active/inbox/ (main agent), never from here.
set -u
cd ~/Pushforward_hardness/bs_optimizer/bench || exit 1
: "${YOUT:?YOUT must be set}" "${YCONMD5:?YCONMD5 (contract md5) must be set}"
RESMD5=b4d0304246309797baa13dc571fe59bc                          # the 1a results.json (theta_150, d_SOAP)
F18=$SCRATCH/hn_logs/bso_A1s1b_rt/results.json;      F18MD5=bf58409fcc9263e3613557a8d301bd2b
F19=$SCRATCH/hn_logs/bso_A1s2_full_r6/results.json;  F19MD5=552b11314c8d87d7bd951d4c51668687
YIN150=$SCRATCH/hn_logs/bso_A1s1a_pilot
if [ -e "$YOUT" ]; then echo "ABORT: $YOUT exists; use a new YOUT"; exit 3; fi
mkdir -p "$YOUT"
P="$YOUT/provenance.txt"
GITDIR=~/Pushforward_hardness
IMG=nersc/pytorch:26.01.01
CONTRACT=bs_optimizer/active/inbox/2026-11-29_1434_active-admin_P2-stage3-decomposition.md
SOAPPY=$SCRATCH/swin_long24/code/optimizer/bench/third_party/soap/soap.py
REPRO_LOG=${REPRO_LOG:-$(ls -t $SCRATCH/hn_logs/check_repro_*_$(hostname).log 2>/dev/null | head -1)}
case "$(basename "${REPRO_LOG:-none}")" in check_repro_*_"$(hostname)".log) ;; *) echo "ABORT: check_repro log ${REPRO_LOG:-none} is not from $(hostname)"; exit 3;; esac
SMOKE=0; [ "${YN:-1024}" -le 64 ] && SMOKE=1
FILES="run_a1s3.sh a1s3_split.py a1late_state.py a1s1b_red.py rootR.py series.py stepgap.py bso.py diag.py yardstick_seq.py"
INPUTS="$YIN150/results.json $YIN150/tensors/theta_150.pt $YIN150/tensors/d_soap.pt $F18 $F19 $SOAPPY"
SCOPE="bs_optimizer/bench $CONTRACT"   # what a run uses: the bench code and its pinned files (owner rule, charter appendix)
provcmp() {   # owner rule: only bs_optimizer/bench and the pinned files count; doc-only commits never fail a run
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
  echo "git status of bs_optimizer/bench + pinned files (must be empty):"; git -C $GITDIR status --porcelain -- $SCOPE
  md5sum $FILES
  echo "pinned / inputs (not in bench):"; md5sum $GITDIR/$CONTRACT $INPUTS
}
START=$(prov)
{ echo "host $(hostname) pid $$ start $(date -Is) CUDA_VISIBLE_DEVICES=${CUDA_VISIBLE_DEVICES:-unset}"
  echo "gpu $(nvidia-smi --query-gpu=name,uuid,driver_version,memory.used,memory.total --format=csv,noheader 2>/dev/null | tr '\n' ' ')"
  echo "image $(shifterimg lookup $IMG 2>/dev/null) ($IMG)"
  echo "env Y*: $(env | grep '^Y' | sort | tr '\n' ' ')"
  echo "SOAP CE seed 5, lr 0.025, K 600; states 150, 500; data seeds D 31001 F 31002 A 31021; smoke $SMOKE; label: 1 seed, 2 states, CE only, preliminary"
  echo "check_repro log: ${REPRO_LOG:-none found on $(hostname)}; its ARM line: $(grep -h '^ARM' "${REPRO_LOG:-/dev/null}" 2>/dev/null | tail -1)"
  echo "== START"; echo "$START"; } > "$P"
abort() { echo "ABORT: $*" | tee -a "$P"; exit 3; }
OWN=""; for i in 1 2 3 4 5 6 7 8 9 10; do OWN=$(cat ${RUNQ_LOCK:-$SCRATCH/hn_logs/bso_runlock}/owner 2>/dev/null)
  read -r H_ _ _ _ C_ <<< "$OWN"; [ "${H_:-}" = "$(hostname)" ] && [ "${C_:-}" = "$$" ] && break; OWN=""; sleep 1; done
[ -n "$OWN" ] || abort "not launched by runq.sh on this node (lock owner: $(cat ${RUNQ_LOCK:-$SCRATCH/hn_logs/bso_runlock}/owner 2>/dev/null))"
echo "RUNQ OK ($OWN)" | tee -a "$P"
[ -z "$(git -C $GITDIR status --porcelain -- $SCOPE)" ] || abort "bs_optimizer/bench or a pinned file has uncommitted changes"
REPRO_GOT=$(grep '^ARM' "${REPRO_LOG:-/dev/null}" 2>/dev/null | sed -n 's/.*end\/floor \([0-9.]*\).*/\1/p')
[ "$REPRO_GOT" = "1.3642" ] || abort "the check_repro log of this node (${REPRO_LOG:-none}) does not show end/floor 1.3642 (got '$REPRO_GOT')"
HEAD_T=$(git -C $GITDIR log -1 --format=%ct -- bs_optimizer/bench)
[ "$(stat -c %Y "$REPRO_LOG")" -gt "$HEAD_T" ] || abort "check_repro log $REPRO_LOG is older than the last bs_optimizer/bench commit"
echo "REPRO OK ($REPRO_GOT on $(hostname); log $REPRO_LOG, newer than the last bench commit)" | tee -a "$P"
git -C $GITDIR ls-files --error-unmatch "$CONTRACT" >/dev/null 2>&1 || abort "contract $CONTRACT not committed"
git -C $GITDIR diff --quiet HEAD -- "$CONTRACT" || abort "contract $CONTRACT differs from HEAD"
[ "$(md5sum < $GITDIR/$CONTRACT | cut -c1-32)" = "$YCONMD5" ] || abort "contract md5 is not YCONMD5 $YCONMD5"
[ "$(md5sum < $YIN150/results.json | cut -c1-32)" = "$RESMD5" ] || abort "1a results.json md5 is not $RESMD5"
[ "$(md5sum < $F18 | cut -c1-32)" = "$F18MD5" ] || abort "F18 results.json md5 is not $F18MD5"
[ "$(md5sum < $F19 | cut -c1-32)" = "$F19MD5" ] || abort "F19 results.json md5 is not $F19MD5"
if [ $SMOKE = 0 ]; then
  : "${YSMOKE:?YSMOKE (the smoke run directory) must be set for the full run}"
  grep -q 'A1S3 OK' "$YSMOKE/provenance.txt" 2>/dev/null || abort "smoke $YSMOKE does not end with A1S3 OK"
  read -r PS RT PK <<< "$(python3 -c "import json,sys; r=[json.load(open('$YSMOKE/s%d/results.json'%s))['projection'] for s in (150,500)]; print(max(x['per_state_s'] for x in r), max(x['root_test_1024_s'] for x in r), max(x['peak_GB_full_chunks'] or 0 for x in r))" 2>/dev/null)"
  [ -n "${PS:-}" ] || abort "no projection in $YSMOKE/s150 or s500 results.json"
  awk -v p="$PS" -v r="$RT" 'BEGIN{exit !(2*p <= 2700 && r <= 60)}' || abort "smoke projection $PS s per state or root test $RT s exceeds the limits (2 states <= 2700 s, root test <= 60 s)"
  FREE=$(nvidia-smi --query-gpu=memory.free --format=csv,noheader,nounits -i ${CUDA_VISIBLE_DEVICES:-0} 2>/dev/null | head -1)
  awk -v f="${FREE:-0}" -v p="$PK" 'BEGIN{exit !(f/1024 >= p + 2)}' || abort "GPU free memory ${FREE:-?} MiB < smoke peak $PK GB + 2 GB: wait"
  echo "SMOKE OK: projection $PS s per state, root test $RT s, peak $PK GB, free ${FREE} MiB; smoke $YSMOKE" | tee -a "$P"
fi
export YLOSS=ce YSEED=5
YLR=0.025 YK=600 YSTATE=500 YN=1024 YOUT=$YOUT/state500 timeout 5m shifter --image=$IMG python -u a1late_state.py > "$YOUT/state500.log" 2>&1
RC0=$?; echo "a1late_state.py exit $RC0" | tee -a "$P"
[ $RC0 -eq 0 ] || abort "a1late_state.py exit $RC0"
grep -q "rel diff 0.00e+00" "$YOUT/state500.log" || abort "theta_500 does not match F1c bit-exactly"
T500=abecb63c0f48c130eec4fb0405605ad8; D500=76869d38a2a48430850006cc36e6c4e8   # held/late_state/test_state500 manifest
[ "$(md5sum < $YOUT/state500/tensors/theta_500.pt | cut -c1-32)" = "$T500" ] && [ "$(md5sum < $YOUT/state500/tensors/d_soap.pt | cut -c1-32)" = "$D500" ] || abort "theta_500 / d_soap md5 differ from the late-state manifest"
echo "theta_500 $T500 and d_soap $D500 match the late-state pins" | tee -a "$P"
echo "theta_500 manifest: $(python3 -c "import json; print(json.load(open('$YOUT/state500/results.json'))['manifest'])")" | tee -a "$P"
RC=0
for S in 150 500; do
  if [ $S = 150 ]; then YI=$YIN150; YR=$RESMD5; else YI=$YOUT/state500; YR=$(md5sum < $YI/results.json | cut -c1-32); fi
  YSTATE=$S YIN=$YI YRESMD5=$YR YOUT=$YOUT/s$S YF18=$F18 YF18MD5=$F18MD5 YF19=$F19 YF19MD5=$F19MD5 \
    timeout --signal=TERM --kill-after=60 20m shifter --image=$IMG python -u a1s3_split.py > "$YOUT/s$S.log" 2>&1
  R=$?; echo "a1s3_split.py state $S exit $R$([ $R -eq 124 ] && echo ' (timeout 20m: partial results in results.json)')" | tee -a "$P"
  [ $R -eq 0 ] || { RC=$R; break; }
done
if [ $RC -eq 0 ]; then
  shifter --image=$IMG python -u a1s3_split.py combine $YOUT/s150/results.json $YOUT/s500/results.json $YOUT/combined.json > "$YOUT/combine.log" 2>&1
  RC=$?; echo "combine exit $RC" | tee -a "$P"
fi

RC3=0                                                            # import subset check (run_a1s1a.sh)
LIST=$(md5sum $(for f in $FILES; do readlink -f $f; done))
for f in $(grep -h 'import md5 ' "$YOUT"/s*.log 2>/dev/null | sed 's/.*import md5 \([0-9a-f]*\)  \(.*\)$/\1:\2/' | sort -u); do
  h=${f%%:*}; path=$(readlink -f "${f#*:}")
  want=$(echo "$LIST" | awk -v p="$path" '$2==p {print $1}')
  if [ "$h" != "$want" ]; then echo "IMPORT NOT IN LIST OR MD5 DIFFERS: $path ($h vs ${want:-absent})" | tee -a "$P"; RC3=4; fi
done
echo "import subset check exit $RC3" | tee -a "$P"

END=$(prov)
{ echo "== END $(date -Is)"; echo "$END"; } >> "$P"
provcmp | tee -a "$P"; [ ${PIPESTATUS[0]} -eq 0 ] || exit 5
[ $RC0 -eq 0 ] && [ $RC -eq 0 ] && [ $RC3 -eq 0 ] || exit 6
echo "A1S3 OK" | tee -a "$P"
