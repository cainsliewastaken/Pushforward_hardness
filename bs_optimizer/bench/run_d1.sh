#!/bin/bash
# D1 wrapper (contract active/inbox/2026-11-30_1810_active-admin_D1-o4-scale-on-muon-rev2.6.md, md5 62a588cb2c9641e18a9623e25661e0c6).
# cam fix 3 (D1_code.md), built on run_d6.sh (3ff2f334): scoped provenance (SCOPE = bs_optimizer/bench + the pinned contract).
#   ./check_repro.sh   (once, this node, after the last bs_optimizer/bench commit; must print REPRO OK)
#   GATE=D1 RUNQ_LOCK=<lane lock> ./runq.sh d1_repro  env YLOSS=ce YSEED=5 YDEV=cuda YMODE=repro YOUT=$SCRATCH/hn_logs/bso_D1/d1_repro ./run_d1.sh
# Order: provenance START; clean scoped tree; repro_ok.sh on REPRO_LOG; pinned contract; runq lock owner; (scale/ehat: the repro
# provenance ends with D1 OK and names the same d1_scale.py md5); d1_scale.py; END block; PROVENANCE UNCHANGED; D1 OK.
# Exit codes: 2 usage, 3 abort before the run, 5 provenance changed, 6 d1_scale.py exit != 0 (its stop markers give 9).
set -u
HERE=$(cd "$(dirname "$0")" && pwd)
cd "$HERE" || exit 1
GITDIR=$(git -C "$HERE" rev-parse --show-toplevel) || exit 1
MODE=${YMODE:?YMODE must be repro, scale or ehat}
case "$MODE" in repro|scale|ehat) ;; *) echo "YMODE must be repro, scale or ehat (smoke is login CPU, not a RUN line)"; exit 2;; esac
[ "${YLOSS:-}" = ce ] && [ "${YSEED:-}" = 5 ] || { echo "YLOSS=ce and YSEED=5 are required"; exit 2; }
OUTD=${YOUT:?YOUT (new directory) required}
[ -e "$OUTD" ] && { echo "ABORT: $OUTD exists (never overwritten)"; exit 3; }
P="${OUTD}_provenance.txt"
[ -e "$P" ] && { echo "ABORT: $P exists"; exit 3; }
mkdir -p "$(dirname "$OUTD")" || { echo "ABORT: cannot create $(dirname "$OUTD")"; exit 3; }   # r26c: parent of YOUT, the provenance file and the log
CONMD5=62a588cb2c9641e18a9623e25661e0c6
CONTRACT=bs_optimizer/active/inbox/2026-11-30_1810_active-admin_D1-o4-scale-on-muon-rev2.6.md
IMG=nersc/pytorch:26.01.01
MUONPY=$SCRATCH/swin_long24/code/optimizer/bench/third_party/muon/muon.py
REPRO_LOG=${REPRO_LOG:-$(ls -t $SCRATCH/hn_logs/check_repro_*_$(hostname).log 2>/dev/null | head -1)}
REPRO_DIR=${YD1REPRO:-$SCRATCH/hn_logs/bso_D1/d1_repro}
FILES="run_d1.sh d1_scale.py repro_ok.sh gate_check.py check_repro.sh bso.py yardstick_seq.py stepgap.py series.py rootR.py runq.sh"
INPUTS="$MUONPY ${REPRO_LOG:-}"
SCOPE="bs_optimizer/bench $CONTRACT"
provcmp() {
  local sh eh sb eb n
  read -r _ sh _ sb <<< "$(echo "$START" | head -1)"; read -r _ eh _ eb <<< "$(echo "$END" | head -1)"
  n=$(git -C "$GITDIR" rev-list --count $sh..$eh -- $SCOPE 2>/dev/null || echo ERR)
  echo "HEAD start $sh end $eh; branch start $sb end $eb"
  if [ "${START#*$'\n'}" != "${END#*$'\n'}" ] || [ "$sb" != "$eb" ] || [ "$n" != 0 ] || ! git -C "$GITDIR" diff --quiet $sh $eh -- $SCOPE; then
    echo "PROVENANCE CHANGED (bench/pinned commits since start: $n)"; return 1; fi
  if [ "$sh" = "$eh" ]; then echo "PROVENANCE UNCHANGED"
  else echo "PROVENANCE UNCHANGED (doc-only commits since start: $(git -C "$GITDIR" rev-list --count $sh..$eh))"; fi
}
prov() {
  echo "git $(git -C "$GITDIR" rev-parse HEAD) branch $(git -C "$GITDIR" branch --show-current)"
  echo "git status of bs_optimizer/bench + pinned files (must be empty):"; git -C "$GITDIR" status --porcelain -- $SCOPE
  md5sum $FILES 2>&1
  echo "pinned / inputs (not in bench):"; md5sum "$GITDIR/$CONTRACT" $INPUTS 2>&1
}
START=$(prov)
{ echo "host $(hostname) pid $$ start $(date -Is) CUDA_VISIBLE_DEVICES=${CUDA_VISIBLE_DEVICES:-unset} GATE=${GATE:-unset}"
  echo "gpu $(nvidia-smi --query-gpu=name,uuid,driver_version,memory.used,memory.total --format=csv,noheader 2>/dev/null | tr '\n' ' ')"
  echo "image $(shifterimg lookup $IMG 2>/dev/null) ($IMG)"
  echo "env Y*: $(env | grep '^Y' | sort | tr '\n' ' ')"
  echo "D1 $MODE: CE seed 5, Muon states lr_M 0.04 aux 0.16; label: 1 seed, single problem, one step, preliminary; steps at 0.999*rho^_32 are cap-set (may have left R)"
  echo "check_repro log: ${REPRO_LOG:-none found on $(hostname)}"
  echo "== START"; echo "$START"; } > "$P"
abort() { echo "ABORT: $*" | tee -a "$P"; exit 3; }
[ -z "$(git -C "$GITDIR" status --porcelain -- $SCOPE)" ] || abort "bs_optimizer/bench or a pinned file has uncommitted changes"
echo "TREE CLEAN" | tee -a "$P"
RO=$(./repro_ok.sh "${REPRO_LOG:-}") || abort "${RO#REPRO NOT OK: }"
echo "$RO" | tee -a "$P"
git -C "$GITDIR" ls-files --error-unmatch "$CONTRACT" >/dev/null 2>&1 || abort "$CONTRACT not committed"
git -C "$GITDIR" diff --quiet HEAD -- "$CONTRACT" || abort "$CONTRACT differs from HEAD"
[ "$(md5sum < "$GITDIR/$CONTRACT" | cut -c1-32)" = "$CONMD5" ] || abort "contract md5 is not $CONMD5"
[ "$(md5sum < "$MUONPY" | cut -c1-32)" = 94073fa1508c12445c0ffe369281d84b ] || abort "muon.py is not the pinned published file"
echo "PINS OK (contract $CONMD5, muon.py 94073fa1)" | tee -a "$P"
OWN=""; for i in 1 2 3 4 5 6 7 8 9 10; do OWN=$(cat ${RUNQ_LOCK:-$SCRATCH/hn_logs/bso_runlock}/owner 2>/dev/null)
  read -r H_ _ _ _ C_ <<< "$OWN"; [ "${H_:-}" = "$(hostname)" ] && [ "${C_:-}" = "$$" ] && break; OWN=""; sleep 1; done
[ -n "$OWN" ] || abort "not launched by runq.sh on this node (lock owner: $(cat ${RUNQ_LOCK:-$SCRATCH/hn_logs/bso_runlock}/owner 2>/dev/null))"
echo "RUNQ OK ($OWN)" | tee -a "$P"
if [ "$MODE" != repro ]; then
  grep -q '^D1 OK' "${REPRO_DIR}_provenance.txt" 2>/dev/null || abort "repro ${REPRO_DIR} does not end with D1 OK"
  SELF=$(md5sum < d1_scale.py | cut -c1-32)
  grep -q "$SELF  d1_scale.py" "${REPRO_DIR}_provenance.txt" || abort "repro was not run by d1_scale.py $SELF"
  echo "REPRO RUN OK (${REPRO_DIR}, same d1_scale.py $SELF)" | tee -a "$P"
fi
export YDEV=${YDEV:-cuda} YLOSS YSEED YMODE YOUT
unset YFORCE_NAN_RHO YN YNF YNA YCGIT YSNAPS PYTHONPATH          # no smoke switches or size overrides on a gated run
timeout --signal=TERM --kill-after=30 50m shifter --image=$IMG python -u d1_scale.py > "${OUTD}.log" 2>&1
RC=$?; echo "d1_scale.py $MODE exit $RC" | tee -a "$P"
grep -E '(D1 (REPRO|SCALE|EHAT) OK|STOP|RULE|REPLAY|PROVENANCE|GPU max memory)' "${OUTD}.log" | tee -a "$P"
END=$(prov)
{ echo "== END $(date -Is)"; echo "$END"; } >> "$P"
provcmp | tee -a "$P"; [ ${PIPESTATUS[0]} -eq 0 ] || exit 5
[ $RC -eq 0 ] || exit 6
echo "D1 OK" | tee -a "$P"
