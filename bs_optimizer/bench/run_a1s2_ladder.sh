#!/bin/bash
# A1 stage 2 ladder wrapper (contract active/inbox/2026-11-29_1400_main_A1-stage2-ladder-contract-v4.md (delta on v3; YNOREF=1 for the reference-free run), "Cost and compute",
# "Provenance").  Built on run_a1s1b_red.sh.  Runs outside the image, under the project's run lock (RUNQ_LOCK lanes):
#   ./check_repro.sh   (once, this node, after the last bs_optimizer/bench commit)
#   YOUT=... YIN=$SCRATCH/hn_logs/bso_A1s1a_pilot YIN1B=<1b run dir>/results.json YIN1BMD5=<its md5> YCONMD5=<contract md5> \
#     [YN=64 for the smoke | YSMOKE=<smoke dir>] [YORDERS="1 2 3"] [YITERS=100] [YSTARTB=0] ./runq.sh a1s2_ladder ./run_a1s2_ladder.sh
# Full run: the 1b run must be complete, end with A1S1B_RED OK and have a verdict that is not INCONCLUSIVE (contract
# "Dependency"); d_lo = its lowest start's end point, md5 from its manifest.  The smoke may take a 1b smoke as YIN1B.
# Order: required env; never mix runs; runq check; provenance START; aborts; timeout 135m a1s2_ladder.py > run.log;
# import subset check; END block, PROVENANCE UNCHANGED, A1S2_LADDER OK.
set -u
cd ~/Pushforward_hardness/bs_optimizer/bench || exit 1
: "${YOUT:?YOUT must be set}" "${YIN:?YIN (the 1a run) must be set}" "${YCONMD5:?YCONMD5 (contract md5) must be set}"
: "${YIN1B:?YIN1B (the 1b results.json) must be set}" "${YIN1BMD5:?YIN1BMD5 must be set}"
RESMD5=b4d0304246309797baa13dc571fe59bc                          # the 1a results.json
export YRESMD5=$RESMD5
if [ -e "$YOUT/results.json" ] || [ -n "$(ls -A "$YOUT/tensors" 2>/dev/null)" ]; then
  echo "ABORT: $YOUT already holds outputs of an earlier run; use a new YOUT"; exit 3; fi
mkdir -p "$YOUT"
P="$YOUT/provenance.txt"
GITDIR=~/Pushforward_hardness
IMG=nersc/pytorch:26.01.01
CONTRACT=bs_optimizer/active/inbox/2026-11-29_1400_main_A1-stage2-ladder-contract-v4.md
REPRO_LOG=${REPRO_LOG:-$(ls -t $SCRATCH/hn_logs/check_repro_*_$(hostname).log 2>/dev/null | head -1)}
SMOKE=0; [ "${YN:-1024}" -le 64 ] && SMOKE=1
B1=$(dirname "$YIN1B")
LOW=$(grep -o '"lowest_start": "[a-z_0-9]*"' "$YIN1B" 2>/dev/null | head -1 | sed 's/.*: "\(.*\)"/\1/')
export YDLO="$B1/tensors/end_$LOW.pt"
export YDLOMD5=$(grep -o "\"tensors/end_$LOW.pt\": \"[0-9a-f]*\"" "$YIN1B" 2>/dev/null | head -1 | sed 's/.*: "\(.*\)"/\1/')
FILES="run_a1s2_ladder.sh a1s2_ladder.py a1s1b_red.py rootR.py series.py stepgap.py bso.py diag.py yardstick_seq.py"
INPUTS="$YIN/results.json $YIN/tensors/theta_150.pt $YIN/tensors/d_soap.pt $YIN1B $YDLO"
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
  echo "dtype float64; data seeds D 31001 F 31002; smoke $SMOKE; d_lo = $YDLO (1b lowest start '$LOW'); hard stop timeout 135m"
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
[ "$(md5sum < $YIN/results.json | cut -c1-32)" = "$RESMD5" ] || abort "1a results.json md5 is not $RESMD5"
# the 1b run (knowledge note 2): pinned results.json; d_lo from its manifest
[ "$(md5sum < "$YIN1B" | cut -c1-32)" = "$YIN1BMD5" ] || abort "1b results.json md5 is not YIN1BMD5 $YIN1BMD5"
[ -n "$LOW" ] && [ -n "$YDLOMD5" ] && [ -f "$YDLO" ] || abort "no lowest start / d_lo tensor / manifest md5 in $YIN1B"
[ "$(md5sum < "$YDLO" | cut -c1-32)" = "$YDLOMD5" ] || abort "d_lo $YDLO does not match the 1b manifest"
if [ $SMOKE = 0 ]; then
  grep -q '"complete": true' "$YIN1B" || abort "1b run not complete"
  grep -q 'A1S1B_RED OK' "$B1/provenance.txt" 2>/dev/null || abort "1b provenance does not end with A1S1B_RED OK"
  VER=$(grep -o '"verdict": "\(STOP CONDITION MET\|INCONCLUSIVE\)[^"]*"' "$YIN1B" | tail -1)     # result.verdict, not the per-start checks
  if [ "${YNOREF:-0}" = 1 ]; then                                  # owner option 2, 2026-11-29 (contract v4)
    case "$VER" in "") abort "1b verdict missing";; esac
    echo "YNOREF=1: 1b verdict accepted as reference-free run ($VER)" | tee -a "$P"
  else
    case "$VER" in *'"INCONCLUSIVE'*|"") abort "1b verdict is inconclusive or missing ($VER): the contract returns to the main agent";; esac
  fi
  : "${YSMOKE:?YSMOKE (the stage 2 smoke run directory) must be set for the full run}"
  PROJ=$(grep -o '"worst_s": [0-9.eE+-]*' "$YSMOKE/results.json" 2>/dev/null | head -1 | awk '{print $2}')
  [ -n "$PROJ" ] || abort "no worst_s projection in $YSMOKE/results.json"
  awk -v p="$PROJ" 'BEGIN{exit !(p <= 8100)}' || abort "smoke projection $PROJ s exceeds 8100 s (2h15m): goes to the owner"
  echo "smoke projection $PROJ s (limit 8100 s); smoke results md5 $(md5sum < $YSMOKE/results.json | cut -c1-32)" | tee -a "$P"
fi
echo "1B OK: $YIN1B ($YIN1BMD5); d_lo $YDLO ($YDLOMD5)" | tee -a "$P"

timeout --signal=TERM --kill-after=120 135m shifter --image=$IMG python -u a1s2_ladder.py > "$YOUT/run.log" 2>&1
RC1=$?
echo "a1s2_ladder.py exit $RC1$([ $RC1 -eq 124 ] && echo ' (timeout 135m: partial results per order in results.json)')" | tee -a "$P"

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
echo "A1S2_LADDER OK" | tee -a "$P"
