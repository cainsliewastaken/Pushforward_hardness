#!/bin/bash
# A1 stage 1a wrapper (contract active/inbox/2026-11-28_2200_worker_A1-stage1a-contract-v5.md, "Outputs and provenance").
# Runs outside the image (git, shifter, nvidia-smi available).  Launch through runq.sh after check_repro.sh, with the Y* env set.
# Order: abort checks; provenance START; a1s1a.py > run.log; validate_rootR.py > validate.log; import subset check; END block.
set -u
cd ~/Pushforward_hardness/bs_optimizer/bench || exit 1
: "${YOUT:?YOUT must be set}" "${YLR:?YLR must be set}" "${YK:?YK must be set}"
if [ -e "$YOUT/results.json" ] || [ -n "$(ls -A "$YOUT/coeffs" "$YOUT/tensors" 2>/dev/null)" ]; then   # m1: never mix runs
  echo "ABORT: $YOUT already holds outputs of an earlier run; use a new YOUT"; exit 3; fi
mkdir -p "$YOUT"
P="$YOUT/provenance.txt"
# B3: the check_repro.sh log of this node (the newest), and its verdict
REPRO_LOG=${REPRO_LOG:-$(ls -t $SCRATCH/hn_logs/check_repro_*_$(hostname).log 2>/dev/null | head -1)}
GITDIR=~/Pushforward_hardness
IMG=nersc/pytorch:26.01.01
SOAPPY=$SCRATCH/swin_long24/code/optimizer/bench/third_party/soap/soap.py
TFC=$GITDIR/best_step/verification/tf_check.py
TFC_MD5=e6ac4df67602e01651ee5bd404af6394          # the audited copy (best_step/ is untracked in git)
FILES="run_a1s1a.sh a1s1a.py rootR.py validate_rootR.py series.py stepgap.py diag.py bso.py yardstick_seq.py $SOAPPY $TFC"
SCOPE="bs_optimizer/bench"   # what a run uses: the bench code and its pinned files (owner rule, charter appendix)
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
  echo "gpu $(nvidia-smi --query-gpu=name,uuid,driver_version --format=csv,noheader 2>/dev/null)"
  echo "image $(shifterimg lookup $IMG 2>/dev/null) ($IMG)"
  echo "env Y*: $(env | grep '^Y' | sort | tr '\n' ' ')"
  echo "data seeds D 31001 F 31002; ceiling torch.manual_seed 31003 (Adam rates 1e-3,3e-3,1e-2 x YCEIL iterations; minibatch 256 of D;"
  echo "  edge check on D[:256] every 10 iterations, projected to 0.999; final rescale and rate choice on all of D); pcg2 seeds 31337/31004"
  echo "check_repro log: ${REPRO_LOG:-none found on $(hostname)}; its ARM line: $(grep -h '^ARM' "${REPRO_LOG:-/dev/null}" 2>/dev/null | tail -1)"
  echo "== START"; echo "$START"; } > "$P"
if [ -n "$(git -C $GITDIR status --porcelain -- $SCOPE)" ]; then echo "ABORT: bs_optimizer/bench or a pinned file has uncommitted changes" | tee -a "$P"; exit 3; fi
if [ "$(md5sum < $TFC | cut -c1-32)" != "$TFC_MD5" ]; then echo "ABORT: tf_check.py md5 is not the audited $TFC_MD5" | tee -a "$P"; exit 3; fi
REPRO_GOT=$(grep '^ARM' "${REPRO_LOG:-/dev/null}" 2>/dev/null | sed -n 's/.*end\/floor \([0-9.]*\).*/\1/p')
if [ "$REPRO_GOT" != "1.3642" ]; then echo "ABORT: the check_repro log of this node (${REPRO_LOG:-none}) does not show end/floor 1.3642 (got '$REPRO_GOT')" | tee -a "$P"; exit 3; fi

shifter --image=$IMG python -u a1s1a.py > "$YOUT/run.log" 2>&1
RC1=$?
echo "a1s1a.py exit $RC1" | tee -a "$P"
RC2=99
if [ $RC1 -eq 0 ]; then
  shifter --image=$IMG python -u validate_rootR.py "$YOUT" > "$YOUT/validate.log" 2>&1
  RC2=$?
fi
echo "validate_rootR.py exit $RC2" | tee -a "$P"

# import subset check: every file imported by either program is in FILES, with the same md5
RC3=0
LIST=$(md5sum $(for f in $FILES; do readlink -f $f; done))     # m9: absolute paths
for f in $(grep -h 'import md5 ' "$YOUT/run.log" "$YOUT/validate.log" 2>/dev/null | sed 's/.*import md5 \([0-9a-f]*\)  \(.*\)$/\1:\2/' | sort -u); do
  h=${f%%:*}; path=$(readlink -f "${f#*:}")
  want=$(echo "$LIST" | awk -v p="$path" '$2==p {print $1}')
  if [ "$h" != "$want" ]; then echo "IMPORT NOT IN LIST OR MD5 DIFFERS: $path ($h vs ${want:-absent})" | tee -a "$P"; RC3=4; fi
done
echo "import subset check exit $RC3" | tee -a "$P"

END=$(prov)
{ echo "== END $(date -Is)"; echo "$END"; } >> "$P"
provcmp | tee -a "$P"; [ ${PIPESTATUS[0]} -eq 0 ] || exit 5
[ $RC1 -eq 0 ] && [ $RC2 -eq 0 ] && [ $RC3 -eq 0 ] || exit 6
echo "A1S1A OK" | tee -a "$P"
