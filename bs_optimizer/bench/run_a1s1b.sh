#!/bin/bash
# A1 stage 1b wrapper (contract active/inbox/2026-11-28_2430_worker_A1-stage1b-contract-v3.md section 10; v3.1 adds only the
# "Needed?" block).  Built on run_a1s1a.sh item by item (its line numbers in brackets).  Runs outside the image (git, shifter,
# nvidia-smi available).  Launch through runq.sh after check_repro.sh, with the Y* env set.
# Order: required env; never mix runs [8-9]; provenance START [11-33]; aborts [34-37 + new pins]; a1s1b.py > run.log [39-41];
# validate_srcR.py > validate.log [42-47]; import subset check [49-57]; END block, PROVENANCE UNCHANGED, A1S1B OK [59-64].
set -u
cd ~/Pushforward_hardness/bs_optimizer/bench || exit 1
: "${YOUT:?YOUT must be set}" "${YPHASE:?YPHASE must be set (A, B or AB)}" "${YIN:?YIN (the 1a run) must be set}"
: "${YRESMD5:?YRESMD5 must be set}" "${YPREDMD5:?YPREDMD5 must be set}" "${YH1MD5:?YH1MD5 must be set}"
if [ -e "$YOUT/results.json" ] || [ -n "$(ls -A "$YOUT/tensors" "$YOUT/src" "$YOUT/coeffs" 2>/dev/null)" ]; then   # [8-9]
  echo "ABORT: $YOUT already holds outputs of an earlier run; use a new YOUT"; exit 3; fi
mkdir -p "$YOUT"
P="$YOUT/provenance.txt"
REPRO_LOG=${REPRO_LOG:-$(ls -t $SCRATCH/hn_logs/check_repro_*_$(hostname).log 2>/dev/null | head -1)}
GITDIR=~/Pushforward_hardness
BSO=$GITDIR/bs_optimizer
IMG=nersc/pytorch:26.01.01
SOAPPY=$SCRATCH/swin_long24/code/optimizer/bench/third_party/soap/soap.py
PRED=${YPREDPATH:-bs_optimizer/active/inbox/2026-11-28_2430_worker_A1-stage1b-predictions-v3.md}
H1=bs_optimizer/theory/H1_removable_sources.md
CONTRACT=$BSO/active/inbox/2026-11-28_2430_worker_A1-stage1b-contract-v3.md
CONTRACT31=$BSO/active/inbox/2026-11-28_2500_worker_A1-stage1b-contract-v3.1.md
ADAPTED="$GITDIR/best_step/verification/l2bar.py $GITDIR/best_step/verification/l2fast.py $GITDIR/best_step/BEST_STEP.md"
FILES="run_a1s1b.sh a1s1b.py srcR.py validate_srcR.py series.py rootR.py stepgap.py bso.py diag.py yardstick_seq.py $SOAPPY"
case "$YPHASE" in
  A) TCAP=${YTMAX:-2400};;
  B) TCAP=${YTMAX:-18000};;
  AB) TCAP=${YTMAX:-1200};;
  *) echo "ABORT: YPHASE must be A, B or AB"; exit 3;;
esac
SCOPE="bs_optimizer/bench $PRED $H1 $CONTRACT $CONTRACT31"   # what a run uses: the bench code and its pinned files (owner rule, charter appendix)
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
  echo "pinned / recorded (not imported):"; md5sum $GITDIR/$PRED $GITDIR/$H1 $CONTRACT $CONTRACT31 $ADAPTED "$YIN/results.json"
  if [ "$YPHASE" = B ]; then md5sum "${YINA:-/dev/null}/results.json" "${YINA:-/dev/null}/validate.json"; fi
}
START=$(prov)
{ echo "host $(hostname) pid $$ start $(date -Is)"
  echo "gpu $(nvidia-smi --query-gpu=name,uuid,driver_version --format=csv,noheader 2>/dev/null)"
  echo "image $(shifterimg lookup $IMG 2>/dev/null) ($IMG)"
  echo "env Y*: $(env | grep '^Y' | sort | tr '\n' ' ')"
  echo "dtypes: float64 (real), complex128 (complex tau); data seeds D 31001 F 31002; phase $YPHASE; wall-clock cap $TCAP s"
  echo "derivatives: Newton central difference; count acceptance forward difference along the tangent (theory note n2)"
  echo "check_repro log: ${REPRO_LOG:-none found on $(hostname)}; its ARM line: $(grep -h '^ARM' "${REPRO_LOG:-/dev/null}" 2>/dev/null | tail -1)"
  echo "== START"; echo "$START"; } > "$P"
abort() { echo "ABORT: $*" | tee -a "$P"; exit 3; }
[ -z "$(git -C $GITDIR status --porcelain -- $SCOPE)" ] || abort "bs_optimizer/bench or a pinned file has uncommitted changes"           # [34]
REPRO_GOT=$(grep '^ARM' "${REPRO_LOG:-/dev/null}" 2>/dev/null | sed -n 's/.*end\/floor \([0-9.]*\).*/\1/p')          # [36-37]
[ "$REPRO_GOT" = "1.3642" ] || abort "the check_repro log of this node (${REPRO_LOG:-none}) does not show end/floor 1.3642 (got '$REPRO_GOT')"
echo "REPRO OK ($REPRO_GOT on $(hostname); log $REPRO_LOG)" | tee -a "$P"
# predictions pinned: committed at HEAD, unchanged, md5 (R-H12a)
git -C $GITDIR ls-files --error-unmatch "$PRED" >/dev/null 2>&1 || abort "predictions $PRED not committed"
git -C $GITDIR diff --quiet HEAD -- "$PRED" || abort "predictions $PRED differ from HEAD"
[ "$(md5sum < $GITDIR/$PRED | cut -c1-32)" = "$YPREDMD5" ] || abort "predictions md5 is not YPREDMD5 $YPREDMD5"
# H1 merged into theory/ at HEAD (theory R-H7)
git -C $GITDIR ls-files --error-unmatch "$H1" >/dev/null 2>&1 || abort "$H1 not committed (H1 v3 must be merged first)"
git -C $GITDIR diff --quiet HEAD -- "$H1" || abort "$H1 differs from HEAD"
[ "$(md5sum < $GITDIR/$H1 | cut -c1-32)" = "$YH1MD5" ] || abort "$H1 md5 is not YH1MD5 $YH1MD5"
# the 1a results.json (R-H12b); tensors and coeffs are checked against its manifest inside a1s1b.py
[ "$(md5sum < $YIN/results.json | cut -c1-32)" = "$YRESMD5" ] || abort "1a results.json md5 is not YRESMD5 $YRESMD5"
# smoke projection gates (contract section 9): Phase A <= 2400 s, Phase B <= 10800 s
if [ "$YPHASE" != AB ]; then
  : "${YSMOKE:?YSMOKE (the smoke run directory) must be set for Phase A or B}"
  KEY=phaseA_s; LIM=2400; [ "$YPHASE" = B ] && { KEY=phaseB_s; LIM=10800; }
  PROJ=$(grep -o "\"$KEY\": [0-9.eE+-]*" "$YSMOKE/results.json" 2>/dev/null | head -1 | awk '{print $2}')
  [ -n "$PROJ" ] || abort "no $KEY projection in $YSMOKE/results.json"
  awk -v p="$PROJ" -v l="$LIM" 'BEGIN{exit !(p <= l)}' || abort "smoke projection $KEY=$PROJ s exceeds $LIM s: goes to the owner"
  echo "smoke projection $KEY=$PROJ s (limit $LIM s); smoke results md5 $(md5sum < $YSMOKE/results.json | cut -c1-32)" | tee -a "$P"
fi
# Phase B: the Phase A chain (R-H12c)
if [ "$YPHASE" = B ]; then
  : "${YINA:?YINA must be set for Phase B}" "${YAMD5:?YAMD5 must be set for Phase B}"
  [ "$(md5sum < $YINA/results.json | cut -c1-32)" = "$YAMD5" ] || abort "Phase A results.json md5 is not YAMD5 $YAMD5"
  grep -q '"verdict": "EXACT CHECKS PASSED"' "$YINA/results.json" || abort "Phase A verdict is not EXACT CHECKS PASSED"
  grep -q '"pass": true' "$YINA/validate.json" 2>/dev/null || abort "Phase A validation did not pass"
fi

timeout --signal=TERM $((${TCAP%.*} + 600)) shifter --image=$IMG python -u a1s1b.py > "$YOUT/run.log" 2>&1   # [39]; hard cap
RC1=$?
echo "a1s1b.py exit $RC1" | tee -a "$P"
RC2=99
if [ $RC1 -eq 0 ]; then                                                                                         # [42-47]
  shifter --image=$IMG python -u validate_srcR.py "$YOUT" > "$YOUT/validate.log" 2>&1
  RC2=$?
fi
echo "validate_srcR.py exit $RC2" | tee -a "$P"

RC3=0                                                                                                           # [49-57]
LIST=$(md5sum $(for f in $FILES; do readlink -f $f; done))
for f in $(grep -h 'import md5 ' "$YOUT/run.log" "$YOUT/validate.log" 2>/dev/null | sed 's/.*import md5 \([0-9a-f]*\)  \(.*\)$/\1:\2/' | sort -u); do
  h=${f%%:*}; path=$(readlink -f "${f#*:}")
  want=$(echo "$LIST" | awk -v p="$path" '$2==p {print $1}')
  if [ "$h" != "$want" ]; then echo "IMPORT NOT IN LIST OR MD5 DIFFERS: $path ($h vs ${want:-absent})" | tee -a "$P"; RC3=4; fi
done
echo "import subset check exit $RC3" | tee -a "$P"

END=$(prov)                                                                                                     # [59-64]
{ echo "== END $(date -Is)"; echo "$END"; } >> "$P"
provcmp | tee -a "$P"; [ ${PIPESTATUS[0]} -eq 0 ] || exit 5
[ $RC1 -eq 0 ] && [ $RC2 -eq 0 ] && [ $RC3 -eq 0 ] || exit 6
echo "A1S1B OK" | tee -a "$P"
