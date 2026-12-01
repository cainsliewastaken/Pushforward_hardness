#!/bin/bash -l
# run_d3.sh -- D3 rev 3.6 (contract active/inbox/2026-11-30_1810_active-admin_D3-o4-scale-on-soap-rev3.6.md, md5 93809a46...,
# CONSOLIDATED ALL_FOUR_PASS): O4's order-1 scale along published SOAP's own step at saved/replayed CE states, one step.
# One login-GPU lane on the swarm's single current login node (CHARTER appendix "One login node for the whole swarm",
# "Login-node GPUs", "Login-GPU runs as a class": signed runs <= ~1 h start after the coordinator's one-line notice to the owner).
# Usage: run_d3.sh repro|states|onestep     env: YCONMD5 (the contract md5; required), REPRO_LOG (inside an outer runq lock)
#   repro    the lane's check_repro (REPRO OK), then d3_scale.py repro: F20 corner a at theta_150 to 1e-6 rel, TF32 off  -> D3 REPRO OK
#   states   d3_scale.py states: one replay on F1c's trajectory, pins at 150/500, saves theta_105/305/545/585 -> STATE <k> OK (x4)
#   onestep  d3_scale.py onestep on the six states (pins: bso_A1s1a_pilot, bso_A1s3_r1/state500, and d3_states' output)
#            -> the table per state (E12 via measerr.py: single point for eta*_B, band rule for eta*_m, eta*_D; R, SE_R readout),
#            the branch and its step, D3 ONESTEP OK
# Each step writes to its own new folder OUT=$SCRATCH/hn_logs/bso_D3/<label> (refused if it exists and is not empty).
# Plan order (contract rev 3.6 L38; code rule, no mid-plan decisions): d3_smoke_cpu (login CPU, SMOKE-CPU) -> d3_repro -> d3_states ->
# d3_onestep; each step needs the previous step's pass marker AND its provenance.txt line 'd3_scale.py <prev> exit 0' AND a last
# line 'PROVENANCE UNCHANGED' (cam D3_code.md F1; checked here for states and onestep).
# Provenance as run_oh1.sh: clean tree of bs_optimizer/bench + the pinned contract, check_repro log, md5 of every file used, at
# start and end, PROVENANCE UNCHANGED; output md5s at the end.
set -u
STEP=${1:-}
case "$STEP" in repro|states|onestep) ;; *) echo "usage: run_d3.sh repro|states|onestep"; exit 2;; esac
CODE=$(cd "$(dirname "$0")" && pwd)
BENCH=$CODE                                              # r35 (wrapper-smoke defect 1): the installed bench is the script's own folder
GITDIR=$(git -C "$CODE" rev-parse --show-toplevel 2>/dev/null) || { echo "ABORT: $CODE is not inside a git work tree"; exit 3; }
export PYTHONPATH=$CODE:$BENCH
CONTRACT=bs_optimizer/active/inbox/2026-11-30_1810_active-admin_D3-o4-scale-on-soap-rev3.6.md   # pinned (F2)
: "${YCONMD5:?YCONMD5 (contract md5) must be set}"
# cam r33 S2: smoke-only variables never reach a gated run.  D3_WRAP_SMOKE=1 (end-to-end wrapper smoke on login CPU; coordinator rule
# 2026-11-30) is honoured only with GATE unset and YDEV=cpu; it keeps YSMOKE/YRCAP/YREF20 and the tiny-model variables for d3_scale.py.
WSMOKE=0
if [ "${D3_WRAP_SMOKE:-0}" = 1 ]; then
  { [ -z "${GATE:-}" ] && [ "${YDEV:-}" = cpu ]; } || { echo "ABORT: D3_WRAP_SMOKE=1 needs GATE unset and YDEV=cpu"; exit 3; }
  WSMOKE=1
else
  for v in YD3ROOT YSMOKE YRCAP YPMTOL YREF20 YSTATES YLATE YREPRO YND YNA YNF YB YT YD YV YHO YEVAL; do
    [ -n "${!v:-}" ] && { echo "ABORT: $v is set (smoke-only variable; refused in a gated run, cam D3_code.md S2)"; exit 3; }
  done
fi
ROOT=$SCRATCH/hn_logs/bso_D3                             # r35 (defect 2): a wrapper smoke writes under YD3ROOT, never the real run's folders
if [ $WSMOKE = 1 ]; then [ -n "${YD3ROOT:-}" ] || { echo "ABORT: D3_WRAP_SMOKE=1 needs YD3ROOT (a throwaway output root)"; exit 3; }; ROOT=$YD3ROOT; fi
OUT=$ROOT/d3_$STEP
SOAPPY=$SCRATCH/swin_long24/code/optimizer/bench/third_party/soap/soap.py
PINS="$SCRATCH/hn_logs/bso_A1s1a_pilot/results.json $SCRATCH/hn_logs/bso_A1s1a_pilot/tensors/theta_150.pt $SCRATCH/hn_logs/bso_A1s1a_pilot/tensors/d_soap.pt
 $SCRATCH/hn_logs/bso_A1s3_r1/state500/results.json $SCRATCH/hn_logs/bso_A1s3_r1/state500/tensors/theta_500.pt $SCRATCH/hn_logs/bso_A1s3_r1/state500/tensors/d_soap.pt
 $SCRATCH/hn_logs/bso_A1_sweep0b/ce_s5.json $SCRATCH/hn_logs/bso_A1s3_r1/s150/results.json"
TMO=$(case $STEP in repro) echo 20m;; states) echo 20m;; onestep) echo 45m;; esac)
SCOPE="bs_optimizer/bench $CONTRACT"
provcmp() {   # owner rule: only bs_optimizer/bench and the pinned contract count; doc-only commits never fail a run (run_oh1.sh)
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
  echo "git status of bs_optimizer/bench + pinned contract (must be empty):"; git -C $GITDIR status --porcelain -- $SCOPE
  md5sum $CODE/run_d3.sh $CODE/d3_scale.py $CODE/measerr.py $BENCH/yardstick_seq.py $BENCH/series.py $BENCH/stepgap.py $BENCH/bso.py $BENCH/rootR.py \
         $BENCH/diag.py $BENCH/runq.sh $BENCH/check_repro.sh $BENCH/repro_ok.sh $SOAPPY
  echo "pinned contract:"; md5sum $GITDIR/$CONTRACT 2>&1
  echo "pinned inputs (read only):"; md5sum $PINS 2>&1
}
# nested-lock guard (run_oh1.sh): inside an outer runq lock run directly and use the lane's REPRO_LOG
LOCKDIR=${RUNQ_LOCK:-$SCRATCH/hn_logs/bso_runlock}
INSIDE=0
OWNPID=$(awk '{print $2}' "$LOCKDIR/owner" 2>/dev/null)
if [ -n "$OWNPID" ] && [ "$(awk '{print $1}' "$LOCKDIR/owner" 2>/dev/null)" = "$(hostname)" ]; then
  P=$$; while [ -n "$P" ] && [ "$P" -gt 1 ]; do [ "$P" = "$OWNPID" ] && { INSIDE=1; break; }; P=$(awk '{print $4}' /proc/$P/stat 2>/dev/null); done
fi
RQ() { if [ $INSIDE = 1 ]; then shift; "$@"; else $BENCH/runq.sh "$@"; fi; }
repro() {   # every path goes through repro_ok.sh (v5.1); inside the lock the lane's REPRO_LOG is required
  local L="${REPRO_LOG:-}"
  if [ -z "$L" ] && [ $INSIDE = 0 ]; then L=$($BENCH/check_repro.sh | sed -n 's/^REPRO OK (.*; log \(.*\))$/\1/p'); fi
  $BENCH/repro_ok.sh "$L" || true
}
git -C $GITDIR ls-files --error-unmatch "$CONTRACT" >/dev/null 2>&1 || { echo "ABORT: contract $CONTRACT not committed"; exit 3; }
[ "$(md5sum < $GITDIR/$CONTRACT | cut -c1-32)" = "$YCONMD5" ] || { echo "ABORT: contract md5 is not YCONMD5 $YCONMD5"; exit 3; }
if [ -e "$OUT" ] && [ -n "$(ls -A "$OUT")" ]; then echo "STOP: $OUT exists and is not empty (each run's output goes to its own new folder)"; exit 2; fi
if [ -n "$(git -C $GITDIR status --porcelain -- $SCOPE)" ]; then echo "ABORT: bs_optimizer/bench or the pinned contract has uncommitted changes"; exit 3; fi
# the previous plan step's pass marker (code rule; the plan never advances on a signed value)
need() { grep -q "$2" "$1" 2>/dev/null || { echo "STOP: $1 does not hold '$2' (run the previous plan step first)"; exit 2; }; }
needok() {   # cam F1: the previous step ended exit 0 with PROVENANCE UNCHANGED (a pass marker printed before a late failure is not enough)
  local P=$ROOT/d3_$1/provenance.txt
  grep -q "^d3_scale.py $1 exit 0 " "$P" 2>/dev/null && [ "$(tail -1 "$P" 2>/dev/null | cut -c1-20)" = "PROVENANCE UNCHANGED" ] \
    || { echo "STOP: $P does not show 'd3_scale.py $1 exit 0' and a last line 'PROVENANCE UNCHANGED' (previous plan step not passed)"; exit 2; }
}
case $STEP in
  states)  need $ROOT/d3_repro/d3.log "D3 REPRO OK"; needok repro;;
  onestep) need $ROOT/d3_repro/d3.log "D3 REPRO OK"; needok repro
           for k in $([ $WSMOKE = 1 ] && echo "${YSTATES:-15 25 35}" || echo "105 305 545 585"); do need $ROOT/d3_states/d3.log "STATE $k OK"; done; needok states;;
esac
GPUIDX=${CUDA_VISIBLE_DEVICES:-0}; GPUIDX=${GPUIDX%%,*}   # r35 (defect 4): the lane's own GPU (runq keeps CUDA_VISIBLE_DEVICES), not always GPU 0
if [ $WSMOKE = 1 ]; then FREE=skipped-cpu-smoke                  # CPU smoke: no GPU is used, so no GPU-memory check
else
FREE=$(nvidia-smi -i "$GPUIDX" --query-gpu=memory.free --format=csv,noheader,nounits 2>/dev/null | head -1)   # cam S1 / r33 fix 2: >= 4 GB free,
if ! [ "${FREE:-0}" -ge 4096 ] 2>/dev/null; then                                                # checked BEFORE any folder or file is made,
  echo "STOP: GPU $GPUIDX free memory ${FREE:-unknown} MiB < 4096 (cam S1; F20 peak 3.04 GB); nothing written, retry the same RUN line"; exit 6; fi
fi
mkdir -p $OUT
START=$(prov)
R=$(repro); echo "$R"
case "$R" in "REPRO OK"*) ;; *) echo "STOP: reproduction check failed"; exit 1;; esac
REPRO_LOG=$(echo "$R" | sed -n 's/.*log \(.*\))$/\1/p')
{ echo "host $(hostname) pid $$ start $(date -Is) step $STEP"
  echo "gpu $(nvidia-smi --query-gpu=name,uuid,driver_version,memory.used --format=csv,noheader 2>/dev/null | paste -sd' ')"
  echo "image $(shifterimg lookup nersc/pytorch:26.01.01 2>/dev/null) (nersc/pytorch:26.01.01)"
  echo "check_repro log: $REPRO_LOG ; inside an outer lock: $INSIDE ($LOCKDIR)"
  echo "== START"; echo "$START"; } > $OUT/provenance.txt
echo "gpu $GPUIDX free $FREE MiB before the run (checked before mkdir)" >> $OUT/provenance.txt
[ $WSMOKE = 1 ] && { DEVV=cpu; KV=${YK:-40}; echo "smoke: D3_WRAP_SMOKE=1, YDEV=cpu, tiny model, YK=$KV" >> $OUT/provenance.txt; } || { DEVV=cuda; KV=600; }
RQ D3_$STEP env YDEV=$DEVV YSEED=5 YLOSS=ce YLR=0.025 YK=$KV YOUT=$OUT/res $([ $STEP = onestep ] && echo YSTATEDIR=$ROOT/d3_states/res) \
  timeout $TMO shifter --image=nersc/pytorch:26.01.01 python -u $CODE/d3_scale.py $STEP > $OUT/d3.log 2>&1
RC=$?
echo "d3_scale.py $STEP exit $RC (timeout $TMO)" >> $OUT/provenance.txt
grep -v -i -e pynvml -e FutureWarning $OUT/d3.log | grep -e 'REPRO' -e 'STATE ' -e 'PIN ' -e 'F1c check' -e '  eta\*_' -e 'dL_F(1)' \
  -e TABLE -e '^\[.*\]   ' -e COUNTS -e BRANCH -e INVESTIGATE -e 'CLASS' -e 'TF32' -e FLOPS -e 'D3 ' | cut -c1-300
END=$(prov)
{ echo "== END $(date -Is)"; echo "$END"; echo "outputs:"; (cd $OUT && find . -type f ! -name provenance.txt -exec md5sum {} + | sort -k2); } >> $OUT/provenance.txt
provcmp >> $OUT/provenance.txt || { echo "PROVENANCE CHANGED during the run (see $OUT/provenance.txt)"; exit 4; }
tail -1 $OUT/provenance.txt
[ $RC = 0 ] || { echo "STOP: d3_scale.py $STEP exit $RC (5 reproduction/replay mismatch, 7 imports changed, 8 INVESTIGATE, 9 class (i))"; exit $RC; }
echo "D3 $STEP wrapper OK"
