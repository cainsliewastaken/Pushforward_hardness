#!/bin/bash
# A1 stage 1b reduced wrapper (contract active/inbox/2026-11-29_1900_main_A1-stage1b-reduced-contract-v3.md, "Cost and compute",
# "Provenance").  Built on run_a1s1a.sh.  Runs outside the image.  One login node, under the project's run lock:
#   ./check_repro.sh   (once, this node, after the last bs_optimizer/bench commit)
#   YOUT=... YIN=$SCRATCH/hn_logs/bso_A1s1a_pilot YCONMD5=<contract md5> [YN=64 for the smoke | YSMOKE=<smoke dir>] \
#     ./runq.sh a1s1b_red ./run_a1s1b_red.sh
# Order: required env; never mix runs; runq check; provenance START; aborts (clean tree, repro, pins, smoke gate);
# timeout 2h a1s1b_red.py > run.log; import subset check; END block, PROVENANCE UNCHANGED, A1S1B_RED OK.
set -u
cd ~/Pushforward_hardness/bs_optimizer/bench || exit 1
: "${YOUT:?YOUT must be set}" "${YIN:?YIN (the 1a run) must be set}" "${YCONMD5:?YCONMD5 (contract md5) must be set}"
RESMD5=b4d0304246309797baa13dc571fe59bc                          # the 1a results.json (contract "Provenance")
export YRESMD5=$RESMD5
if [ -e "$YOUT/results.json" ] || [ -n "$(ls -A "$YOUT/tensors" 2>/dev/null)" ]; then
  echo "ABORT: $YOUT already holds outputs of an earlier run; use a new YOUT"; exit 3; fi
mkdir -p "$YOUT"
P="$YOUT/provenance.txt"
GITDIR=~/Pushforward_hardness
IMG=nersc/pytorch:26.01.01
CONTRACT=bs_optimizer/active/inbox/2026-11-29_1900_main_A1-stage1b-reduced-contract-v3.md
REPRO_LOG=${REPRO_LOG:-$(ls -t $SCRATCH/hn_logs/check_repro_*_$(hostname).log 2>/dev/null | head -1)}
SMOKE=0; [ "${YN:-1024}" -le 64 ] && SMOKE=1
FILES="run_a1s1b_red.sh a1s1b_red.py rootR.py series.py stepgap.py bso.py diag.py yardstick_seq.py"
INPUTS="$YIN/results.json $YIN/tensors/theta_150.pt $YIN/tensors/d_soap.pt $YIN/tensors/start_zero.pt $YIN/tensors/start_d_soap.pt
        $YIN/tensors/start_lbmin.pt $YIN/tensors/start_pcg2.pt"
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
  echo "pinned / inputs (not imported):"; md5sum $GITDIR/$CONTRACT $INPUTS
}
START=$(prov)
{ echo "host $(hostname) pid $$ start $(date -Is)"
  echo "gpu $(nvidia-smi --query-gpu=name,uuid,driver_version --format=csv,noheader 2>/dev/null)"
  echo "image $(shifterimg lookup $IMG 2>/dev/null) ($IMG)"
  echo "env Y*: $(env | grep '^Y' | sort | tr '\n' ' ')"
  echo "dtypes float64 / complex128; data seeds D 31001 F 31002; smoke $SMOKE; hard stop timeout 2h"
  echo "check_repro log: ${REPRO_LOG:-none found on $(hostname)}; its ARM line: $(grep -h '^ARM' "${REPRO_LOG:-/dev/null}" 2>/dev/null | tail -1)"
  echo "== START"; echo "$START"; } > "$P"
abort() { echo "ABORT: $*" | tee -a "$P"; exit 3; }
# one login node: this wrapper must be the child recorded in the run lock (runq.sh writes it just after the launch)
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
[ "$(md5sum < $YIN/results.json | cut -c1-32)" = "$RESMD5" ] || abort "1a results.json md5 is not $RESMD5"
if [ $SMOKE = 0 ]; then                                          # the smoke projection gates the run (contract "Cost and compute")
  : "${YSMOKE:?YSMOKE (the smoke run directory) must be set for the full run}"
  PROJ=$(grep -o '"full_run_s": [0-9.eE+-]*' "$YSMOKE/results.json" 2>/dev/null | head -1 | awk '{print $2}')
  [ -n "$PROJ" ] || abort "no full_run_s projection in $YSMOKE/results.json"
  awk -v p="$PROJ" 'BEGIN{exit !(p <= 7200)}' || abort "smoke projection $PROJ s exceeds 7200 s: goes to the owner"
  echo "smoke projection $PROJ s (limit 7200 s); smoke results md5 $(md5sum < $YSMOKE/results.json | cut -c1-32)" | tee -a "$P"
fi

timeout --signal=TERM --kill-after=120 2h shifter --image=$IMG python -u a1s1b_red.py > "$YOUT/run.log" 2>&1
RC1=$?
echo "a1s1b_red.py exit $RC1$([ $RC1 -eq 124 ] && echo ' (timeout 2h: partial results per start in results.json)')" | tee -a "$P"

RC3=0                                                            # import subset check (run_a1s1a.sh)
LIST=$(md5sum $(for f in $FILES; do readlink -f $f; done))
for f in $(grep -h 'import md5 ' "$YOUT/run.log" 2>/dev/null | sed 's/.*import md5 \([0-9a-f]*\)  \(.*\)$/\1:\2/' | sort -u); do
  h=${f%%:*}; path=$(readlink -f "${f#*:}")
  want=$(echo "$LIST" | awk -v p="$path" '$2==p {print $1}')
  if [ "$h" != "$want" ]; then echo "IMPORT NOT IN LIST OR MD5 DIFFERS: $path ($h vs ${want:-absent})" | tee -a "$P"; RC3=4; fi
done
echo "import subset check exit $RC3" | tee -a "$P"

END=$(prov)
{ echo "== END $(date -Is)"; echo "$END"; } >> "$P"
provcmp | tee -a "$P"; [ ${PIPESTATUS[0]} -eq 0 ] || exit 5
[ $RC1 -eq 0 ] && [ $RC3 -eq 0 ] || exit 6
echo "A1S1B_RED OK" | tee -a "$P"
