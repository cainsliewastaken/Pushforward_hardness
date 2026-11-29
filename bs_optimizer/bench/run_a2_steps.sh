#!/bin/bash
# A2 wrapper (contract active/inbox/2026-11-29_worker_A2-contract-v3.md, sections 4 and 7).  Built on run_a1s1b_red.sh.
# Runs outside the image, under the project's run lock, on one login node:
#   ./check_repro.sh   (once, this node, after the last bs_optimizer/bench commit)
#   YOUT=$SCRATCH/hn_logs/bso_A2_steps[_smoke] YCONMD5=<contract md5> [YSTEPS=5 for the smoke | YSMOKE=<smoke dir>] \
#     ./runq.sh a2_steps ./run_a2_steps.sh
# Debug (no measurement kept; outputs only in $SCRATCH/hn_logs/dbg_a2_*): YDEBUG=1 skips the clean-tree, repro, contract and
# smoke gates and allows YMSTUB=1 / YNOGATE=1; everything it writes is labelled DEBUG.
# One process per seed (yardstick_seq fixes teacher and held-out set from YSEED at import).  Hard stop: 1 h for all seeds.
set -u
cd ~/Pushforward_hardness/bs_optimizer/bench || exit 1
: "${YOUT:?YOUT must be set}"
DEBUG=${YDEBUG:-0}
if [ "$DEBUG" = 1 ]; then
  case "$YOUT" in "$SCRATCH"/hn_logs/dbg_a2_*) ;; *) echo "ABORT: debug outputs must go to \$SCRATCH/hn_logs/dbg_a2_*"; exit 3;; esac
else
  : "${YCONMD5:?YCONMD5 (contract md5) must be set}"
  [ "${YMSTUB:-0}" = 0 ] && [ "${YNOGATE:-0}" = 0 ] || { echo "ABORT: YMSTUB / YNOGATE are debug only"; exit 3; }
fi
if [ -n "$(ls "$YOUT"/results_s*.json 2>/dev/null)" ]; then echo "ABORT: $YOUT already holds results; use a new YOUT"; exit 3; fi
mkdir -p "$YOUT"
P="$YOUT/provenance.txt"
GITDIR=~/Pushforward_hardness
IMG=nersc/pytorch:26.01.01
CONTRACT=bs_optimizer/active/inbox/2026-11-29_worker_A2-contract-v3.md
REF=$SCRATCH/hn_logs/bso_A1_sweep0b
REPRO_LOG=${REPRO_LOG:-$(ls -t $SCRATCH/hn_logs/check_repro_*_$(hostname).log 2>/dev/null | head -1)}
STEPS=${YSTEPS:-150}
SMOKE=0; [ "$STEPS" -le 5 ] && SMOKE=1
SEEDS=${YSEEDS:-"5 6 7"}
rates() { case $1 in 5) echo "0.02,0.025,0.04,0.05";; 6) echo "0.025,0.03";; 7) echo "0.02,0.025";; *) echo "";; esac; }
FILES="run_a2_steps.sh a2_steps.py rootR.py series.py bso.py yardstick_seq.py $SCRATCH/swin_long24/code/optimizer/bench/third_party/soap/soap.py"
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
  echo "git status of bs_optimizer/bench + pinned files (must be empty unless DEBUG):"; git -C $GITDIR status --porcelain -- $SCOPE
  md5sum $FILES
  echo "pinned / inputs (not imported):"; md5sum $REF/mse_s5.json $REF/mse_s6.json $REF/mse_s7.json $GITDIR/$CONTRACT 2>&1
}
START=$(prov)
{ echo "host $(hostname) pid $$ start $(date -Is)$([ "$DEBUG" = 1 ] && echo '  DEBUG RUN: nothing measured is kept')"
  echo "gpu $(nvidia-smi --query-gpu=name,uuid,driver_version --format=csv,noheader 2>/dev/null)"
  echo "image $(shifterimg lookup $IMG 2>/dev/null) ($IMG)"
  echo "env Y*: $(env | grep '^Y' | sort | tr '\n' ' ')"
  echo "seeds $SEEDS; steps $STEPS of K 600; smoke $SMOKE; hard stop 1h for all seeds"
  echo "check_repro log: ${REPRO_LOG:-none found on $(hostname)}; its ARM line: $(grep -h '^ARM' "${REPRO_LOG:-/dev/null}" 2>/dev/null | tail -1)"
  echo "== START"; echo "$START"; } > "$P"
abort() { echo "ABORT: $*" | tee -a "$P"; exit 3; }
OWN=""; for i in 1 2 3 4 5 6 7 8 9 10; do OWN=$(cat ${RUNQ_LOCK:-$SCRATCH/hn_logs/bso_runlock}/owner 2>/dev/null)
  read -r H_ _ _ _ C_ <<< "$OWN"; [ "${H_:-}" = "$(hostname)" ] && [ "${C_:-}" = "$$" ] && break; OWN=""; sleep 1; done
[ -n "$OWN" ] || abort "not launched by runq.sh on this node (lock owner: $(cat ${RUNQ_LOCK:-$SCRATCH/hn_logs/bso_runlock}/owner 2>/dev/null))"
echo "RUNQ OK ($OWN)" | tee -a "$P"
for s in 5 6 7; do
  want=$(case $s in 5) echo a9c0fb6cf1e25e3021ed3687fa3335ba;; 6) echo f255250964aaf4cf1ff6ee0b38ca76f1;; 7) echo 70bcfd390e445f7d4005707c4acf4dac;; esac)
  [ "$(md5sum < $REF/mse_s$s.json | cut -c1-32)" = "$want" ] || abort "F1c json mse_s$s.json md5 is not $want"
done
echo "F1C JSON OK" | tee -a "$P"
if [ "$DEBUG" != 1 ]; then
  [ -z "$(git -C $GITDIR status --porcelain -- $SCOPE)" ] || abort "bs_optimizer/bench or a pinned file has uncommitted changes"
  REPRO_GOT=$(grep '^ARM' "${REPRO_LOG:-/dev/null}" 2>/dev/null | sed -n 's/.*end\/floor \([0-9.]*\).*/\1/p')
  [ "$REPRO_GOT" = "1.3642" ] || abort "the check_repro log of this node (${REPRO_LOG:-none}) does not show 1.3642 (got '$REPRO_GOT')"
  [ "$(stat -c %Y "$REPRO_LOG")" -gt "$(git -C $GITDIR log -1 --format=%ct -- bs_optimizer/bench)" ] || abort "check_repro log is older than the last bs_optimizer/bench commit"
  echo "REPRO OK ($REPRO_GOT; $REPRO_LOG)" | tee -a "$P"
  git -C $GITDIR ls-files --error-unmatch "$CONTRACT" >/dev/null 2>&1 || abort "contract $CONTRACT not committed"
  [ "$(md5sum < $GITDIR/$CONTRACT | cut -c1-32)" = "$YCONMD5" ] || abort "contract md5 is not YCONMD5 $YCONMD5"
  if [ $SMOKE = 0 ]; then
    : "${YSMOKE:?YSMOKE (the smoke run directory) must be set for the full run}"
    PROJ=$(grep -ho '"full_run_s": [0-9.eE+-]*' "$YSMOKE"/results_s*.json 2>/dev/null | awk '{s+=$2; n++} END{if(n) print s/n}')
    [ -n "$PROJ" ] || abort "no full_run_s projection in $YSMOKE"
    awk -v p="$PROJ" 'BEGIN{exit !(p <= 3600)}' || abort "smoke projection $PROJ s exceeds 3600 s: goes to the owner"
    echo "smoke projection $PROJ s (limit 3600 s)" | tee -a "$P"
  fi
fi
END_T=$(( $(date +%s) + 3600 ))
RC1=0
for s in $SEEDS; do
  R=${YRATES_OVERRIDE:-$(rates $s)}
  [ -n "$R" ] || abort "no rates for seed $s"
  LEFT=$(( END_T - $(date +%s) ))
  [ $LEFT -gt 30 ] || { echo "hard stop reached before seed $s" | tee -a "$P"; RC1=124; break; }
  YLOSS=mse YSEED=$s YRATES=$R YSTEPS=$STEPS YTMAX=$(( LEFT - 60 )) \
    timeout --signal=TERM --kill-after=60 ${LEFT}s shifter --image=$IMG python -u a2_steps.py > "$YOUT/run_s$s.log" 2>&1
  rc=$?
  echo "a2_steps.py seed $s rates $R exit $rc$([ $rc -eq 124 ] && echo ' (hard stop: partial results in results_s'$s'.json)')" | tee -a "$P"
  [ $rc -eq 0 ] || RC1=$rc
done
RC3=0                                                            # import subset check (as run_a1s1b_red.sh)
LIST=$(md5sum $(for f in $FILES; do readlink -f $f; done))
for f in $(grep -h 'import md5 ' "$YOUT"/run_s*.log 2>/dev/null | sed 's/.*import md5 \([0-9a-f]*\)  \(.*\)$/\1:\2/' | sort -u); do
  h=${f%%:*}; path=$(readlink -f "${f#*:}")
  want=$(echo "$LIST" | awk -v p="$path" '$2==p {print $1}')
  if [ "$h" != "$want" ]; then echo "IMPORT NOT IN LIST OR MD5 DIFFERS: $path ($h vs ${want:-absent})" | tee -a "$P"; RC3=4; fi
done
echo "import subset check exit $RC3" | tee -a "$P"
END=$(prov)
{ echo "== END $(date -Is)"; echo "$END"; } >> "$P"
provcmp | tee -a "$P"; [ ${PIPESTATUS[0]} -eq 0 ] || exit 5
[ $RC1 -eq 0 ] && [ $RC3 -eq 0 ] || exit 6
echo "A2_STEPS OK$([ "$DEBUG" = 1 ] && echo ' (DEBUG)')" | tee -a "$P"
