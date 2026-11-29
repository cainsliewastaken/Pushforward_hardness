#!/bin/bash
# A5 stage 1 wrapper (contract active/inbox/2026-11-29_1800_worker_A5-contract-v2.md, "Done means").
# Runs outside the image (git, shifter, nvidia-smi available).  Launch through the project lock after check_repro.sh, e.g.
#   cd ~/Pushforward_hardness/bs_optimizer/bench && YOUT=$SCRATCH/hn_logs/bso_A5_line ./runq.sh a5_line ./run_a5_line.sh
# Order: abort checks; provenance START; a5_line.py for seeds 5, 6, 7 (each under timeout 15m); import check; END block.
set -u
cd ~/Pushforward_hardness/bs_optimizer/bench || exit 1
: "${YOUT:?YOUT must be set}"
YLR=${YLR:-0.025}; K=${YK:-600}; SEEDS=${YSEEDS:-"5 6 7"}
if [ -n "$(ls -A "$YOUT" 2>/dev/null)" ]; then echo "ABORT: $YOUT is not empty; use a new YOUT"; exit 3; fi
mkdir -p "$YOUT"
P="$YOUT/provenance.txt"
REPRO_LOG=${REPRO_LOG:-$(ls -t $SCRATCH/hn_logs/check_repro_*_$(hostname).log 2>/dev/null | head -1)}
GITDIR=~/Pushforward_hardness
IMG=nersc/pytorch:26.01.01
SOAPPY=$SCRATCH/swin_long24/code/optimizer/bench/third_party/soap/soap.py
REFDIR=$SCRATCH/hn_logs/bso_A1_sweep0b
FILES="run_a5_line.sh a5_line.py series.py yardstick_seq.py $SOAPPY $REFDIR/ce_s5.json $REFDIR/ce_s6.json $REFDIR/ce_s7.json"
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
  echo "settings: loss ce, rate $YLR, K $K, seeds $SEEDS; fresh sets A/B generators 41000+seed / 42000+seed, 1024 each"
  echo "check_repro log: ${REPRO_LOG:-none found on $(hostname)}; its ARM line: $(grep -h '^ARM' "${REPRO_LOG:-/dev/null}" 2>/dev/null | tail -1)"
  echo "== START"; echo "$START"; } > "$P"
if [ -n "$(git -C $GITDIR status --porcelain -- $SCOPE)" ]; then echo "ABORT: bs_optimizer/bench or a pinned file has uncommitted changes" | tee -a "$P"; exit 3; fi
REPRO_GOT=$(grep '^ARM' "${REPRO_LOG:-/dev/null}" 2>/dev/null | sed -n 's/.*end\/floor \([0-9.]*\).*/\1/p')
if [ "$REPRO_GOT" != "1.3642" ]; then echo "ABORT: the check_repro log of this node (${REPRO_LOG:-none}) does not show 1.3642 (got '$REPRO_GOT')" | tee -a "$P"; exit 3; fi
[ "$(stat -c %Y "$REPRO_LOG")" -gt "$(git -C $GITDIR log -1 --format=%ct -- bs_optimizer/bench)" ] || { echo "ABORT: check_repro log $REPRO_LOG is older than the last bs_optimizer/bench commit" | tee -a "$P"; exit 3; }

RC=0
for S in $SEEDS; do
  timeout 15m shifter --image=$IMG env YLOSS=ce YSEED=$S YLR=$YLR YOUT=$YOUT/ce_s$S.json YREF=$REFDIR/ce_s$S.json \
      python -u a5_line.py $K > "$YOUT/ce_s$S.log" 2>&1
  R=$?; echo "seed $S a5_line.py exit $R" | tee -a "$P"; [ $R -ne 0 ] && RC=$R
done

RC3=0   # every imported file is in FILES with the same md5
LIST=$(md5sum $(for f in $FILES; do readlink -f $f; done))
for f in $(grep -h 'import md5 ' "$YOUT"/ce_s*.log 2>/dev/null | sed 's/.*import md5 \([0-9a-f]*\)  *\(.*\)$/\1:\2/' | sort -u); do
  h=${f%%:*}; path=$(readlink -f "${f#*:}")
  want=$(echo "$LIST" | awk -v p="$path" '$2==p {print $1}')
  if [ "$h" != "$want" ]; then echo "IMPORT NOT IN LIST OR MD5 DIFFERS: $path ($h vs ${want:-absent})" | tee -a "$P"; RC3=4; fi
done
echo "import check exit $RC3" | tee -a "$P"
END=$(prov)
{ echo "== END $(date -Is)"; echo "$END"; } >> "$P"
provcmp | tee -a "$P"; [ ${PIPESTATUS[0]} -eq 0 ] || RC=6
[ $RC -eq 0 ] && [ $RC3 -eq 0 ] && echo "A5 STAGE1 OK" | tee -a "$P"
exit $(( RC != 0 ? RC : RC3 ))
