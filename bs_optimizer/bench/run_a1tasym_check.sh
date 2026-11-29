#!/bin/bash
# A1-T-asym check wrapper (contract v2 active/inbox/2026-11-28_2100_worker_A1-T-asym-contract-v2.md, section 3 "Protocol and
# provenance", fix A; consolidated audit calib/asym_v2_consolidated.md note 7).  Modelled on run_a1s1a.sh (md5 68bfb046...).
# Runs outside the image (git, shifter available).  Launch through runq.sh with YOUT YIN YPRED YRESMD5 set (YC4 optional, default 1).
# Order: abort checks; provenance START; a1tasym_check.py > check.log; import subset check; END block.
# Numpy check only (CPU): check_repro is recorded (REPRO OK/FAIL), not required (charter section 9: before the first GPU run).
set -u
cd ~/Pushforward_hardness/bs_optimizer/bench || exit 1
: "${YOUT:?YOUT must be set}" "${YIN:?YIN must be set}" "${YPRED:?YPRED must be set}" "${YRESMD5:?YRESMD5 must be set}"
YC4=${YC4:-1}; export YC4
if [ -e "$YOUT" ] && [ -n "$(ls -A "$YOUT" 2>/dev/null)" ]; then
  echo "ABORT: $YOUT already holds outputs; use a new YOUT"; exit 3; fi
mkdir -p "$YOUT"
P="$YOUT/provenance.txt"
GITDIR=~/Pushforward_hardness
IMG=nersc/pytorch:26.01.01
PRED_ABS=$(readlink -f "$YPRED")
REPRO_LOG=$(ls -t $SCRATCH/hn_logs/check_repro_*_$(hostname).log 2>/dev/null | head -1)
REPRO_GOT=$(grep '^ARM' "${REPRO_LOG:-/dev/null}" 2>/dev/null | sed -n 's/.*end\/floor \([0-9.]*\).*/\1/p' | tail -1)
if [ "$REPRO_GOT" = "1.3642" ]; then REPRO="REPRO OK"; else REPRO="REPRO FAIL (log ${REPRO_LOG:-none}, got '$REPRO_GOT')"; fi
FILES="run_a1tasym_check.sh a1tasym_check.py rootR.py $PRED_ABS $YIN/results.json"
SCOPE="bs_optimizer/bench $PRED_ABS"   # what a run uses: the bench code and its pinned files (owner rule, charter appendix)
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
}
START=$(prov)
{ echo "host $(hostname) pid $$ start $(date -Is)"
  echo "image $(shifterimg lookup $IMG 2>/dev/null) ($IMG)"
  echo "env Y*: $(env | grep '^Y' | sort | tr '\n' ' ')"
  echo "check_repro: $REPRO (recorded; not required for this CPU-only check)"
  echo "predictions file: $PRED_ABS"
  echo "== START"; echo "$START"; } > "$P"
if [ -n "$(git -C $GITDIR status --porcelain -- $SCOPE)" ]; then echo "ABORT: bs_optimizer/bench or a pinned file has uncommitted changes" | tee -a "$P"; exit 3; fi
PRED_MD5=7a0a52be881942fafb7315f76df3bf0c   # frozen at commit 4d7c950 (code audit m3)
if [ "$(md5sum < "$PRED_ABS" | cut -c1-32)" != "$PRED_MD5" ]; then echo "ABORT: predictions file md5 is not the frozen $PRED_MD5" | tee -a "$P"; exit 3; fi
if ! git -C $GITDIR ls-files --error-unmatch "$PRED_ABS" >/dev/null 2>&1; then echo "ABORT: predictions file not tracked by git" | tee -a "$P"; exit 3; fi
if ! git -C $GITDIR diff --quiet HEAD -- "$PRED_ABS"; then echo "ABORT: predictions file differs from HEAD" | tee -a "$P"; exit 3; fi
GOT=$(md5sum < "$YIN/results.json" | cut -c1-32)
HDR=$(sed -n 's/^RESULTS_JSON_MD5: *\([0-9a-f]\{32\}\).*/\1/p' "$PRED_ABS" | head -1)
if [ "$GOT" != "$YRESMD5" ] || [ "$HDR" != "$YRESMD5" ]; then
  echo "ABORT: pilot results.json md5 $GOT, pinned $YRESMD5, predictions header $HDR" | tee -a "$P"; exit 3; fi
echo "pilot results.json md5 $GOT = pinned = predictions header" | tee -a "$P"

shifter --image=$IMG python -u a1tasym_check.py > "$YOUT/check.log" 2>&1
RC1=$?
echo "a1tasym_check.py exit $RC1" | tee -a "$P"

# import subset check: every bench file imported by the program is in FILES, with the same md5 (as run_a1s1a.sh)
RC3=0
LIST=$(md5sum $(for f in $FILES; do readlink -f $f; done))
for f in $(grep -h 'import md5 ' "$YOUT/check.log" 2>/dev/null | sed 's/.*import md5 \([0-9a-f]*\)  \(.*\)$/\1:\2/' | sort -u); do
  h=${f%%:*}; path=$(readlink -f "${f#*:}")
  want=$(echo "$LIST" | awk -v p="$path" '$2==p {print $1}')
  if [ "$h" != "$want" ]; then echo "IMPORT NOT IN LIST OR MD5 DIFFERS: $path ($h vs ${want:-absent})" | tee -a "$P"; RC3=4; fi
done
echo "import subset check exit $RC3" | tee -a "$P"
echo "$REPRO" | tee -a "$P"

END=$(prov)
{ echo "== END $(date -Is)"; echo "$END"; } >> "$P"
provcmp | tee -a "$P"; [ ${PIPESTATUS[0]} -eq 0 ] || exit 5
[ $RC1 -eq 0 ] && [ $RC3 -eq 0 ] || exit 6
echo "A1TASYM CHECK OK" | tee -a "$P"
