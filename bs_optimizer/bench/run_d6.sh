#!/bin/bash
# D6 wrapper (contract active/inbox/2026-11-30_1744_active-admin_D6-GN-diag-transport-rev4.6.md, md5 0f3c239537c687e4583c94e75363c623).
# cam must-fix 1 (D6_code.md): built on run_tb.sh (scoped provenance: SCOPE = bs_optimizer/bench + the pinned contract).
#   ./check_repro.sh            (once, this node, after the last bs_optimizer/bench commit; must print REPRO OK)
#   GATE=D6 RUNQ_LOCK=<lane lock> YDEV=cuda YLOSS=ce YSEED=5 YLR=0.025 YK=600 ./runq.sh d6_replay_ce_s5  ./run_d6.sh replay  <STATES dir> 150,500
#   GATE=D6 RUNQ_LOCK=<lane lock> YDEV=cuda YLOSS=ce YSEED=5 YLR=0.025 YK=600 ./runq.sh d6_onestep_ce_s5 ./run_d6.sh onestep <STATES dir> <OUT dir>
# Order: args; never mix runs; runq check; provenance START; clean tree; repro_ok.sh; pinned contract; (onestep: the replay
# directory ends with D6 OK and its provenance shows the same d6_onestep.py md5); d6_onestep.py; END block; PROVENANCE
# UNCHANGED; D6 OK.  CE only (MSE held for MSEgap).  Outputs: 1 seed (5), 2 states, preliminary.
set -u
cd ~/Pushforward_hardness/bs_optimizer/bench || exit 1
MODE=${1:?mode replay|onestep}; shift
case "$MODE" in replay) SD=${1:?STATES dir}; KS=${2:-150,500}; OUTD=$SD;;
                onestep) SD=${1:?STATES dir}; OUTD=${2:?OUT dir};;
                *) echo "mode must be replay or onestep"; exit 2;; esac
[ "${YLOSS:-}" = ce ] || { echo "YLOSS must be ce (MSE held)"; exit 2; }
CONMD5=0f3c239537c687e4583c94e75363c623
if [ -e "$OUTD" ] && [ -n "$(ls -A "$OUTD" 2>/dev/null)" ]; then echo "ABORT: $OUTD exists and is not empty; use a new directory"; exit 3; fi
mkdir -p "$OUTD"
P="$OUTD/provenance_$MODE.txt"
GITDIR=~/Pushforward_hardness
IMG=nersc/pytorch:26.01.01
CONTRACT=bs_optimizer/active/inbox/2026-11-30_1744_active-admin_D6-GN-diag-transport-rev4.6.md
SOAPPY=$SCRATCH/swin_long24/code/optimizer/bench/third_party/soap/soap.py
REPRO_LOG=${REPRO_LOG:-$(ls -t $SCRATCH/hn_logs/check_repro_*_$(hostname).log 2>/dev/null | head -1)}
FILES="run_d6.sh d6_onestep.py repro_ok.sh gate_check.py check_repro.sh oh1.py bso.py yardstick_seq.py series.py rootR.py runq.sh"
INPUTS="$SOAPPY ${REPRO_LOG:-}"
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
  echo "git status of bs_optimizer/bench + pinned files (must be empty):"; git -C $GITDIR status --porcelain -- $SCOPE
  md5sum $FILES
  echo "pinned / inputs (not in bench):"; md5sum $GITDIR/$CONTRACT $INPUTS
}
START=$(prov)
{ echo "host $(hostname) pid $$ start $(date -Is) CUDA_VISIBLE_DEVICES=${CUDA_VISIBLE_DEVICES:-unset} GATE=${GATE:-unset}"
  echo "gpu $(nvidia-smi --query-gpu=name,uuid,driver_version,memory.used,memory.total --format=csv,noheader 2>/dev/null | tr '\n' ' ')"
  echo "image $(shifterimg lookup $IMG 2>/dev/null) ($IMG)"
  echo "env Y*: $(env | grep '^Y' | sort | tr '\n' ' ')"
  echo "D6 $MODE: CE seed 5, rate 0.025, K 600; label: 1 seed, 2 states, preliminary; steps at 0.999*rho^_24 are cap-set (may have left R)"
  echo "check_repro log: ${REPRO_LOG:-none found on $(hostname)}"
  echo "== START"; echo "$START"; } > "$P"
abort() { echo "ABORT: $*" | tee -a "$P"; exit 3; }
OWN=""; for i in 1 2 3 4 5 6 7 8 9 10; do OWN=$(cat ${RUNQ_LOCK:-$SCRATCH/hn_logs/bso_runlock}/owner 2>/dev/null)
  read -r H_ _ _ _ C_ <<< "$OWN"; [ "${H_:-}" = "$(hostname)" ] && [ "${C_:-}" = "$$" ] && break; OWN=""; sleep 1; done
[ -n "$OWN" ] || abort "not launched by runq.sh on this node (lock owner: $(cat ${RUNQ_LOCK:-$SCRATCH/hn_logs/bso_runlock}/owner 2>/dev/null))"
echo "RUNQ OK ($OWN)" | tee -a "$P"
[ -z "$(git -C $GITDIR status --porcelain -- $SCOPE)" ] || abort "bs_optimizer/bench or a pinned file has uncommitted changes"
RO=$(./repro_ok.sh "${REPRO_LOG:-}") || abort "${RO#REPRO NOT OK: }"
echo "$RO" | tee -a "$P"
git -C $GITDIR ls-files --error-unmatch "$CONTRACT" >/dev/null 2>&1 || abort "$CONTRACT not committed"
git -C $GITDIR diff --quiet HEAD -- "$CONTRACT" || abort "$CONTRACT differs from HEAD"
[ "$(md5sum < $GITDIR/$CONTRACT | cut -c1-32)" = "$CONMD5" ] || abort "contract md5 is not $CONMD5"
[ "$(md5sum < $SOAPPY | cut -c1-32)" = d90c23e2042f506e7f6919e286a5982f ] || abort "soap.py is not the pinned published file"
echo "PINS OK (contract $CONMD5, soap.py d90c23e2)" | tee -a "$P"
if [ "$MODE" = onestep ]; then
  grep -q '^D6 OK' "$SD/provenance_replay.txt" 2>/dev/null || abort "replay $SD does not end with D6 OK"
  SELF=$(md5sum < d6_onestep.py | cut -c1-32)
  grep -q "$SELF  d6_onestep.py" "$SD/provenance_replay.txt" || abort "replay $SD was not written by d6_onestep.py $SELF"
  echo "REPLAY OK ($SD, same d6_onestep.py $SELF)" | tee -a "$P"
fi
export YDEV=${YDEV:-cuda} YLOSS YSEED=${YSEED:-5} YLR=${YLR:-0.025} YK=${YK:-600}
unset SMOKE D6_SMOKE_FORCE_RHO D6_SMOKE_THETA_MD5                # no smoke switches on a gated run
if [ "$MODE" = replay ]; then
  timeout --signal=TERM --kill-after=30 30m shifter --image=$IMG python -u d6_onestep.py refcheck > "$OUTD/refcheck.log" 2>&1
  R0=$?; echo "d6_onestep.py refcheck exit $R0" | tee -a "$P"; grep -E '^(REFERENCE MD5 OK|REPLAY MISMATCH)' "$OUTD/refcheck.log" | tee -a "$P"
  [ $R0 -eq 0 ] || exit 6
  timeout --signal=TERM --kill-after=30 30m shifter --image=$IMG python -u d6_onestep.py replay "$SD" "$KS" > "$OUTD/replay.log" 2>&1
  RC=$?; echo "d6_onestep.py replay exit $RC" | tee -a "$P"
  grep -E '^(REPLAY OK|STATE MATCHES|STATE SAVED|REPLAY MISMATCH|INVESTIGATE|ALLDONE)' "$OUTD/replay.log" | tee -a "$P"
else
  timeout --signal=TERM --kill-after=30 30m shifter --image=$IMG python -u d6_onestep.py onestep "$SD" "$OUTD/out" > "$OUTD/onestep.log" 2>&1
  RC=$?; echo "d6_onestep.py onestep exit $RC" | tee -a "$P"
  grep -E '^(STATE|PERSEQ|ONESTEP|ZTEST|GUARD|BRANCH|INVESTIGATE|OVERLAP|ALLDONE)' "$OUTD/onestep.log" | tee -a "$P"
fi
END=$(prov)
{ echo "== END $(date -Is)"; echo "$END"; } >> "$P"
provcmp | tee -a "$P"; [ ${PIPESTATUS[0]} -eq 0 ] || exit 5
[ $RC -eq 0 ] || exit 6
echo "D6 OK" | tee -a "$P"
