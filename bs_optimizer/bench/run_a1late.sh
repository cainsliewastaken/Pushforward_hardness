#!/bin/bash
# P7 wrapper (contract active/inbox/2026-11-30_P7-late-phase-rev3.md, md5 ecec34f6...; errata 2026-11-30_P7-ERRATA.md).
# Built on run_a1s3.sh (scoped provenance: SCOPE = bs_optimizer/bench + the pinned contract and errata).  One item per call:
#   ./check_repro.sh                         (once, this node, after the last bs_optimizer/bench commit; must print REPRO OK)
#   GATE=P7 RUNQ_LOCK=<lane lock> YITEM=1 YOUT=<new dir> YCONMD5=ecec34f603af61446a84ef417b4a3f8d [YN=64 smoke | YSMOKE=<smoke dir>] \
#       ./runq.sh p7_item1 ./run_a1late.sh                                   (lane 1, parallel with item 3)
#   ... YITEM=3 ...                                                          (lane 2)
#   ... YITEM=2 YK3JSON=<item-3 dir>/out/results.json ...                    (after item 3 ends with A1LATE OK)
# Hard limits (contract: ~55 min, timeout 90 min overall): item 1 30m, item 3 30m (parallel), item 2 45m -> 75 min worst case.
# Rev 5.1 (contract 2026-11-30_P7-late-phase-rev5.1.md, md5 eb711c53...): YITEM=2 now runs rev 5.1 only (Y2REV=5.1 is forced;
# rev 3's item 2 is spent).  It needs YK3JSON (item 3's results, the K of (m-K)) and YI2JSON (item 2's rev-3 results, the
# replay check); for the full run both are pinned by md5.  Timeout 60 min (contract).  Items 1 and 3 are unchanged (rev 3).
# Order: required env; never mix runs; runq check; provenance START; aborts; a1late.py; import subset check; END block,
# PROVENANCE UNCHANGED, A1LATE OK.  Every output: 1 seed, CE only, preliminary and interim.  Results go to the inboxes
# (main agent), never from here.
set -u
cd ~/Pushforward_hardness/bs_optimizer/bench || exit 1
: "${YOUT:?YOUT must be set}" "${YCONMD5:?YCONMD5 (contract md5) must be set}" "${YITEM:?YITEM (1|2|3) must be set}"
case "$YITEM" in 1) TMIN=30;; 3) TMIN=30;; 2) TMIN=60; : "${YK3JSON:?YK3JSON (item 3 results.json) must be set for item 2}" "${YI2JSON:?YI2JSON (item 2 rev-3 results.json, replay check) must be set for item 2}"
  [ -z "${Y2REV:-}" ] || [ "$Y2REV" = 5.1 ] || { echo "ABORT: item 2 runs rev 5.1 only (Y2REV=$Y2REV)"; exit 3; };; *) echo "YITEM must be 1, 2 or 3"; exit 2;; esac
CONMD5=ecec34f603af61446a84ef417b4a3f8d; ERRMD5=d94292499c86f2f11e8ac0753d93ba5f
CONTRACT=bs_optimizer/active/inbox/2026-11-30_P7-late-phase-rev3.md; TAG="P7 item $YITEM:"
if [ "$YITEM" = 2 ]; then CONMD5=eb711c5321869b3ab7f76327a2af0af6; CONTRACT=bs_optimizer/active/inbox/2026-11-30_P7-late-phase-rev5.1.md
  TAG="P7 item 2 (rev 5.1):"; K3MD5=c34ff5b53204abf645236a63cc4ec135; I2MD5=3c2cd0b7536d76dcc74e6ca4fa82f8d4; fi
[ "$YCONMD5" = "$CONMD5" ] || { echo "ABORT: YCONMD5 is not the signed contract md5 $CONMD5"; exit 3; }
YIN150=$SCRATCH/hn_logs/bso_A1s1a_pilot;          RESMD5=b4d0304246309797baa13dc571fe59bc
T150=9fd7c9601cce8b81fea396943c7a8da1;            D150=6c6fbf1ac84672432e815d5111702b1c
S500=$SCRATCH/hn_logs/bso_A1s3_r1/state500
T500=abecb63c0f48c130eec4fb0405605ad8;            D500=76869d38a2a48430850006cc36e6c4e8
F20C=$SCRATCH/hn_logs/bso_A1s3_r1/combined.json;   F20CMD5=f70a8d3e012b7a1f4aa044e0ed154ef1
F20S=$SCRATCH/hn_logs/bso_A1s3_r1/s500/results.json; F20SMD5=10aea5cc60b734d3b6d39f8bf08d1c86
if [ -e "$YOUT" ]; then echo "ABORT: $YOUT exists; use a new YOUT"; exit 3; fi
mkdir -p "$YOUT"
P="$YOUT/provenance.txt"
GITDIR=~/Pushforward_hardness
IMG=nersc/pytorch:26.01.01
ERRATA=bs_optimizer/active/inbox/2026-11-30_P7-ERRATA.md
SOAPPY=$SCRATCH/swin_long24/code/optimizer/bench/third_party/soap/soap.py
REPRO_LOG=${REPRO_LOG:-$(ls -t $SCRATCH/hn_logs/check_repro_*_$(hostname).log 2>/dev/null | head -1)}
SMOKE=0; [ "${YN:-1024}" -le 64 ] && SMOKE=1
FILES="run_a1late.sh repro_ok.sh gate_check.py check_repro.sh a1late.py a1s3_split.py a1late_state.py a1s1b_red.py rootR.py series.py stepgap.py diag.py bso.py yardstick_seq.py runq.sh"
INPUTS="$YIN150/results.json $YIN150/tensors/theta_150.pt $YIN150/tensors/d_soap.pt $S500/tensors/theta_500.pt $S500/tensors/d_soap.pt $F20C $F20S $SOAPPY $REPRO_LOG"
[ "$YITEM" = 2 ] && INPUTS="$INPUTS $YK3JSON $YI2JSON"
SCOPE="bs_optimizer/bench $CONTRACT $ERRATA"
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
  echo "git status of bs_optimizer/bench + pinned files (must be empty):"; git -C $GITDIR status --porcelain -- $SCOPE
  md5sum $FILES
  echo "pinned / inputs (not in bench):"; md5sum $GITDIR/$CONTRACT $GITDIR/$ERRATA $INPUTS
}
START=$(prov)
{ echo "host $(hostname) pid $$ start $(date -Is) CUDA_VISIBLE_DEVICES=${CUDA_VISIBLE_DEVICES:-unset} GATE=${GATE:-unset}"
  echo "gpu $(nvidia-smi --query-gpu=name,uuid,driver_version,memory.used,memory.total --format=csv,noheader 2>/dev/null | tr '\n' ' ')"
  echo "image $(shifterimg lookup $IMG 2>/dev/null) ($IMG)"
  echo "env Y*: $(env | grep '^Y' | sort | tr '\n' ' ')"
  echo "$TAG SOAP CE seed 5, lr 0.025, K 600 (replay TF32 at the image default); sets D 31001 F 31002 A 31021 D2 31003 S4096 31041 drawn TF32 off; smoke $SMOKE; label: 1 seed, CE only, preliminary and interim"
  echo "check_repro log: ${REPRO_LOG:-none found on $(hostname)}; its ARM line: $(grep -h '^ARM' "${REPRO_LOG:-/dev/null}" 2>/dev/null | tail -1)"
  echo "== START"; echo "$START"; } > "$P"
abort() { echo "ABORT: $*" | tee -a "$P"; exit 3; }
OWN=""; for i in 1 2 3 4 5 6 7 8 9 10; do OWN=$(cat ${RUNQ_LOCK:-$SCRATCH/hn_logs/bso_runlock}/owner 2>/dev/null)
  read -r H_ _ _ _ C_ <<< "$OWN"; [ "${H_:-}" = "$(hostname)" ] && [ "${C_:-}" = "$$" ] && break; OWN=""; sleep 1; done
[ -n "$OWN" ] || abort "not launched by runq.sh on this node (lock owner: $(cat ${RUNQ_LOCK:-$SCRATCH/hn_logs/bso_runlock}/owner 2>/dev/null))"
echo "RUNQ OK ($OWN)" | tee -a "$P"
[ -z "$(git -C $GITDIR status --porcelain -- $SCOPE)" ] || abort "bs_optimizer/bench or a pinned file has uncommitted changes"
RO=$(./repro_ok.sh "${REPRO_LOG:-}") || abort "${RO#REPRO NOT OK: }"  # v5.1 (G1): one verifier, repro_ok.sh
echo "$RO" | tee -a "$P"
for f_ in "$CONTRACT" "$ERRATA"; do
  git -C $GITDIR ls-files --error-unmatch "$f_" >/dev/null 2>&1 || abort "$f_ not committed"
  git -C $GITDIR diff --quiet HEAD -- "$f_" || abort "$f_ differs from HEAD"
done
[ "$(md5sum < $GITDIR/$CONTRACT | cut -c1-32)" = "$CONMD5" ] || abort "contract md5 is not $CONMD5"
[ "$(md5sum < $GITDIR/$ERRATA | cut -c1-32)" = "$ERRMD5" ] || abort "errata md5 is not $ERRMD5"
for pair in "$YIN150/results.json:$RESMD5" "$YIN150/tensors/theta_150.pt:$T150" "$YIN150/tensors/d_soap.pt:$D150" \
            "$S500/tensors/theta_500.pt:$T500" "$S500/tensors/d_soap.pt:$D500" "$F20C:$F20CMD5" "$F20S:$F20SMD5"; do
  [ "$(md5sum < ${pair%%:*} | cut -c1-32)" = "${pair##*:}" ] || abort "${pair%%:*} md5 is not ${pair##*:}"
done
echo "PINS OK (theta_150 $T150, d_SOAP_150 $D150, theta_500 $T500, d_SOAP_500 $D500, F20 combined $F20CMD5, s500 $F20SMD5)" | tee -a "$P"
if [ $SMOKE = 0 ]; then
  : "${YSMOKE:?YSMOKE (the smoke run directory of this item) must be set for the full run}"
  grep -q 'A1LATE OK' "$YSMOKE/provenance.txt" 2>/dev/null || abort "smoke $YSMOKE does not end with A1LATE OK"
  grep -q "^$TAG" "$YSMOKE/provenance.txt" || abort "smoke $YSMOKE is not item $YITEM ($TAG)"
  if [ "$YITEM" = 2 ]; then
    grep -q "YCONMD5=$CONMD5" "$YSMOKE/provenance.txt" || abort "smoke $YSMOKE was not run under contract $CONMD5"
    [ "$(md5sum < $YK3JSON | cut -c1-32)" = "$K3MD5" ] || abort "YK3JSON md5 is not item 3's $K3MD5"
    [ "$(md5sum < $YI2JSON | cut -c1-32)" = "$I2MD5" ] || abort "YI2JSON md5 is not item 2's $I2MD5"
    echo "ITEM INPUTS OK (item 3 $K3MD5, item 2 rev 3 $I2MD5)" | tee -a "$P"
  fi
  echo "SMOKE OK ($YSMOKE)" | tee -a "$P"
fi
[ "$YITEM" = 2 ] && export Y2REV=5.1
export YLOSS=ce YSEED=5
if [ $SMOKE = 0 ]; then export YDEV=cuda; else export YDEV=${YDEV:-cuda}; fi   # a1late.py exits if the device differs (code audit P7)
echo "YDEV $YDEV" | tee -a "$P"
YOUT=$YOUT/out YIN=$YIN150 YRESMD5=$RESMD5 YPIN150=$YIN150 YPIN500=$S500 \
  timeout --signal=TERM --kill-after=60 ${TMIN}m shifter --image=$IMG python -u a1late.py > "$YOUT/item$YITEM.log" 2>&1
RC=$?; echo "a1late.py item $YITEM exit $RC$([ $RC -eq 124 ] && echo " (timeout ${TMIN}m: partial results in out/results.json)")$([ $RC -eq 8 ] && echo ' (F20 CHECK FAILED: stop)')" | tee -a "$P"

RC3=0                                                            # import subset check (run_a1s3.sh)
LIST=$(md5sum $(for f in $FILES; do readlink -f $f; done))
for f in $(grep -h 'import md5 ' "$YOUT"/item*.log 2>/dev/null | sed 's/.*import md5 \([0-9a-f]*\)  \(.*\)$/\1:\2/' | sort -u); do
  h=${f%%:*}; path=$(readlink -f "${f#*:}")
  want=$(echo "$LIST" | awk -v p="$path" '$2==p {print $1}')
  if [ "$h" != "$want" ]; then echo "IMPORT NOT IN LIST OR MD5 DIFFERS: $path ($h vs ${want:-absent})" | tee -a "$P"; RC3=4; fi
done
echo "import subset check exit $RC3" | tee -a "$P"
python3 -c "import json; r=json.load(open('$YOUT/out/results.json')); print('NONFINITE', len(r.get('nonfinite_paths', ['missing']))); print('FLAGS', r.get('flags'))" 2>&1 | tee -a "$P"

END=$(prov)
{ echo "== END $(date -Is)"; echo "$END"; } >> "$P"
provcmp | tee -a "$P"; [ ${PIPESTATUS[0]} -eq 0 ] || exit 5
[ $RC -eq 0 ] && [ $RC3 -eq 0 ] || exit 6
echo "A1LATE OK" | tee -a "$P"
