#!/bin/bash
# D6 wrapper (contract active/inbox/2026-11-30_1744_active-admin_D6-GN-diag-transport-rev4.6.md, md5 0f3c239537c687e4583c94e75363c623).
# cam must-fix 1 (D6_code.md): built on run_tb.sh (scoped provenance: SCOPE = bs_optimizer/bench + the pinned contract).
#   ./check_repro.sh            (once, this node, after the last bs_optimizer/bench commit; must print REPRO OK)
#   GATE=D6 RUNQ_LOCK=<lane lock> YDEV=cuda YLOSS=ce YSEED=5 YLR=0.025 YK=600 ./runq.sh d6_replay_ce_s5  ./run_d6.sh replay  <STATES dir> 150,500
#   GATE=D6 RUNQ_LOCK=<lane lock> YDEV=cuda YLOSS=ce YSEED=5 YLR=0.025 YK=600 ./runq.sh d6_onestep_ce_s5 ./run_d6.sh onestep <STATES dir> <OUT dir>
# r46c (D6 replay exit 6, 2026-11-30): in replay mode the wrapper's own files (provenance_replay.txt, refcheck.log, replay.log)
#   go to the sibling <STATES dir>_wrap/, so d6_onestep.py's never-overwrite check on <STATES dir> keeps its meaning;
#   onestep reads the replay provenance there. Wrapper smoke only (D6_WRAP_SMOKE=1, GATE unset, YDEV=cpu): SMOKE=1 is kept.
# r46d (cam FAIL on r46c, D6_code.md e2bcb49): EVERY refusal check (args, never mix runs, runq, clean tree, repro_ok.sh,
#   pinned contract and soap.py, onestep's replay check, smoke switch) runs BEFORE any mkdir or provenance write, so a refused
#   attempt leaves nothing behind and a retry on the same signed path works. Paths resolve from the script's own location.
# Order: all refusal checks; mkdir; provenance START (with the check lines); d6_onestep.py; END block; PROVENANCE
# UNCHANGED; D6 OK.  CE only (MSE held for MSEgap).  Outputs: 1 seed (5), 2 states, preliminary.
set -u
BENCH=$(cd "$(dirname "$0")" && pwd) || exit 1
cd "$BENCH" || exit 1
GITDIR=$(git -C "$BENCH" rev-parse --show-toplevel) || exit 1
MODE=${1:?mode replay|onestep}; shift
case "$MODE" in replay) SD=${1:?STATES dir}; KS=${2:-150,500}; OUTD="${SD%/}_wrap";;
                onestep) SD=${1:?STATES dir}; OUTD=${2:?OUT dir};;
                *) echo "mode must be replay or onestep"; exit 2;; esac
[ "${YLOSS:-}" = ce ] || { echo "YLOSS must be ce (MSE held)"; exit 2; }
CONMD5=0f3c239537c687e4583c94e75363c623
if [ -e "$OUTD" ] && [ -n "$(ls -A "$OUTD" 2>/dev/null)" ]; then echo "ABORT: $OUTD exists and is not empty; use a new directory"; exit 3; fi
if [ "$MODE" = replay ] && [ -e "$SD" ] && [ -n "$(ls -A "$SD" 2>/dev/null)" ]; then echo "ABORT: $SD exists and is not empty; use a new directory"; exit 3; fi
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
CHK=""
abort() { echo "ABORT: $*"; exit 3; }                                  # before mkdir: nothing is written
note() { echo "$*"; CHK="$CHK$*"$'\n'; }
OWN=""; for i in 1 2 3 4 5 6 7 8 9 10; do OWN=$(cat ${RUNQ_LOCK:-$SCRATCH/hn_logs/bso_runlock}/owner 2>/dev/null)
  read -r H_ _ _ _ C_ <<< "$OWN"; [ "${H_:-}" = "$(hostname)" ] && [ "${C_:-}" = "$$" ] && break; OWN=""; sleep 1; done
[ -n "$OWN" ] || abort "not launched by runq.sh on this node (lock owner: $(cat ${RUNQ_LOCK:-$SCRATCH/hn_logs/bso_runlock}/owner 2>/dev/null))"
note "RUNQ OK ($OWN)"
[ -z "$(git -C $GITDIR status --porcelain -- $SCOPE)" ] || abort "bs_optimizer/bench or a pinned file has uncommitted changes"
RO=$(./repro_ok.sh "${REPRO_LOG:-}") || abort "${RO#REPRO NOT OK: }"
note "$RO"
git -C $GITDIR ls-files --error-unmatch "$CONTRACT" >/dev/null 2>&1 || abort "$CONTRACT not committed"
git -C $GITDIR diff --quiet HEAD -- "$CONTRACT" || abort "$CONTRACT differs from HEAD"
[ "$(md5sum < $GITDIR/$CONTRACT | cut -c1-32)" = "$CONMD5" ] || abort "contract md5 is not $CONMD5"
[ "$(md5sum < $SOAPPY | cut -c1-32)" = d90c23e2042f506e7f6919e286a5982f ] || abort "soap.py is not the pinned published file"
note "PINS OK (contract $CONMD5, soap.py d90c23e2)"
if [ "$MODE" = onestep ]; then
  RP="${SD%/}_wrap/provenance_replay.txt"
  grep -q '^D6 OK' "$RP" 2>/dev/null || abort "replay $SD does not end with D6 OK"
  SELF=$(md5sum < d6_onestep.py | cut -c1-32)
  grep -q "$SELF  d6_onestep.py" "$RP" || abort "replay $SD was not written by d6_onestep.py $SELF"
  note "REPLAY OK ($SD, same d6_onestep.py $SELF)"
fi
YDEV=${YDEV:-cuda}
if [ "${D6_WRAP_SMOKE:-}" = 1 ] && [ -z "${GATE:-}" ] && [ "$YDEV" = cpu ]; then WSMOKE=1
else [ "${D6_WRAP_SMOKE:-}" != 1 ] || abort "D6_WRAP_SMOKE=1 needs GATE unset and YDEV=cpu"; WSMOKE=0; fi
# ---- all refusal checks passed: only now create the output directory and write provenance
mkdir -p "$OUTD" || { echo "ABORT: cannot create $OUTD"; exit 3; }
P="$OUTD/provenance_$MODE.txt"
abort() { echo "ABORT: $*" | tee -a "$P"; exit 3; }
START=$(prov)
{ echo "host $(hostname) pid $$ start $(date -Is) CUDA_VISIBLE_DEVICES=${CUDA_VISIBLE_DEVICES:-unset} GATE=${GATE:-unset}"
  echo "gpu $(nvidia-smi --query-gpu=name,uuid,driver_version,memory.used,memory.total --format=csv,noheader 2>/dev/null | tr '\n' ' ')"
  echo "image $(shifterimg lookup $IMG 2>/dev/null) ($IMG)"
  echo "env Y*: $(env | grep '^Y' | sort | tr '\n' ' ')"
  echo "D6 $MODE: CE seed 5, rate 0.025, K 600; label: 1 seed, 2 states, preliminary; steps at 0.999*rho^_24 are cap-set (may have left R)"
  echo "check_repro log: ${REPRO_LOG:-none found on $(hostname)}"
  echo "== START"; echo "$START"; printf "%s" "$CHK"; } > "$P"
export YDEV YLOSS YSEED=${YSEED:-5} YLR=${YLR:-0.025} YK=${YK:-600}
if [ $WSMOKE = 1 ]; then
  export SMOKE=1; unset D6_SMOKE_FORCE_RHO D6_SMOKE_THETA_MD5; echo "WRAPPER SMOKE (SMOKE=1, cut sizes; not a gated run)" | tee -a "$P"
else
  unset SMOKE D6_SMOKE_FORCE_RHO D6_SMOKE_THETA_MD5                # no smoke switches on a gated run
fi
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
