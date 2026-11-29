#!/bin/bash
# A3 stage 1: published torch.optim.Adam rate sweep with full provenance (contract: active/inbox/2026-11-29_worker_A3-contract-v2.md).
# Copied from sweep0b.sh (A1 stage 0b); same harness (bso.py), seeds, protocol and provenance, with Adam's rate lists.
# Usage: sweepA3.sh MODE   MODE = sweep (600 steps, the rate lists below) | eqflop (K_A steps, the rates in A3_CE_R / A3_MSE_R)
#   K_A = floor(SOAP's logged 600-step flops in F1c (bso_A1_sweep0b/ce_s5.json) / (3 F_FWD)), computed here.
#   A3_CE_R, A3_MSE_R: override the rate lists (grid extensions; the three eqflop rates per loss).
#   A3_OUT: output directory (default $SCRATCH/hn_logs/bso_A3_<MODE>).
#   SMOKE=1: one arm (CE, seed 5, the first CE rate), A3_K steps (default 600), run twice; both ends must agree at 4 decimals.
#   A3_DEBUG=1: allowed only with A3_OUT under $SCRATCH/hn_logs/dbg_a3_*; skips the clean-tree abort and marks the run
#     "DEBUG RUN, NOT ADMISSIBLE" in provenance.txt.  Never for results.  It also skips the check_repro gate.
#   A3_TMAX: timeout of each python process (default 15m); a timed-out process aborts the sweep.
# Launch through runq.sh, after check_repro.sh on this node and after the last bs_optimizer/bench commit (gate copied from run_a1s1b_red.sh: the
# newest check_repro_*_$(hostname).log must show ARM end/floor 1.3642 and be newer than the last bench commit; REPRO_LOG overrides the choice).
# A3_OUT must be new or empty: a folder holding a finished OR partial run is never rerun into (use a new A3_OUT).
set -u
cd ~/Pushforward_hardness/bs_optimizer/bench || exit 1
MODE=${1:-sweep}
IMG=nersc/pytorch:26.01.01
REF=$SCRATCH/hn_logs/bso_A1_sweep0b                    # F1c (published SOAP, 600 steps): the SOAP side of every comparison
case "$MODE" in
  sweep)  CE_R=${A3_CE_R:-"0.001 0.002 0.003 0.005 0.007 0.01 0.015 0.02"}
          MSE_R=${A3_MSE_R:-"0.0005 0.001 0.002 0.003 0.005 0.007 0.01 0.015 0.02 0.03"}
          K=600 ;;
  eqflop) CE_R=${A3_CE_R:?eqflop needs A3_CE_R (tuned rate and both neighbours)}
          MSE_R=${A3_MSE_R:?eqflop needs A3_MSE_R}
          K=$(shifter --image=$IMG python -c "
import json, math
r = json.load(open('$REF/ce_s5.json'))
print(math.floor(r['res'][0]['hl'][-1][1] / (3 * r['F'])))" 2>/dev/null) ;;
  *) echo "usage: sweepA3.sh sweep|eqflop"; exit 2 ;;
esac
[ -n "${SMOKE:-}" ] && K=${A3_K:-600}
case "$K" in ''|*[!0-9]*) echo "ABORT: K not computed ('$K')"; exit 2;; esac
OUT=${A3_OUT:-$SCRATCH/hn_logs/bso_A3_$MODE}
if [ -n "${A3_DEBUG:-}" ]; then
  case "$OUT" in $SCRATCH/hn_logs/dbg_a3_*) ;; *) echo "ABORT: A3_DEBUG needs A3_OUT under \$SCRATCH/hn_logs/dbg_a3_*"; exit 2;; esac
fi
if [ -e "$OUT" ] && [ -n "$(ls -A "$OUT" 2>/dev/null)" ]; then
  echo "ABORT: $OUT is not empty (a finished or partial run); nothing is overwritten; use a new A3_OUT"; exit 2
fi
mkdir -p $OUT
GITDIR=~/Pushforward_hardness
TMAX=${A3_TMAX:-15m}
REPRO_LOG=${REPRO_LOG:-$(ls -t $SCRATCH/hn_logs/check_repro_*_$(hostname).log 2>/dev/null | head -1)}
ADAMPY=$(shifter --image=$IMG python -c "import torch.optim.adam as a; print(a.__file__)" 2>/dev/null)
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
prov() {  # commit, uncommitted changes (must be none), md5 of every file the result depends on, and of the F1c reference
  echo "git $(git -C $GITDIR rev-parse HEAD) branch $(git -C $GITDIR branch --show-current)"
  echo "git status of bs_optimizer/bench + pinned files (must be empty):"; git -C $GITDIR status --porcelain -- $SCOPE
  md5sum sweepA3.sh a3_summary.py bso.py series.py yardstick_seq.py
  echo "torch $(shifter --image=$IMG python -c 'import torch; print(torch.__version__)' 2>/dev/null)"
  echo "adam.py $(shifter --image=$IMG md5sum $ADAMPY 2>/dev/null)"
  md5sum $REF/*.json $REF/summary.txt
}
START=$(prov)
{ echo "host $(hostname) pid $$ start $(date -Is) mode $MODE K $K"
  [ -n "${A3_DEBUG:-}" ] && echo "DEBUG RUN, NOT ADMISSIBLE (clean-tree check skipped)"
  echo "gpu $(nvidia-smi --query-gpu=name,uuid,driver_version --format=csv,noheader 2>/dev/null)"
  echo "image $(shifterimg lookup $IMG 2>/dev/null) ($IMG)"
  echo "env Y*: $(env | grep '^Y' | tr '\n' ' ')"
  echo "env A3_*: $(env | grep '^A3_' | tr '\n' ' ')"
  echo "rates ce: $CE_R ; mse: $MSE_R"
  echo "check_repro log: ${REPRO_LOG:-none found on $(hostname)}; its ARM line: $(grep -h '^ARM' "${REPRO_LOG:-/dev/null}" 2>/dev/null | tail -1)"
  echo "timeout per process: $TMAX"
  echo "== START"; echo "$START"; } > $OUT/provenance.txt
if [ -z "${A3_DEBUG:-}" ] && [ -n "$(git -C $GITDIR status --porcelain -- $SCOPE)" ]; then
  echo "ABORT: bs_optimizer/bench or a pinned file has uncommitted changes (see $OUT/provenance.txt)"; exit 3
fi
if [ -z "${A3_DEBUG:-}" ]; then   # check_repro gate (run_a1s1b_red.sh l.21, 47-51)
  REPRO_GOT=$(grep '^ARM' "${REPRO_LOG:-/dev/null}" 2>/dev/null | sed -n 's/.*end\/floor \([0-9.]*\).*/\1/p')
  if [ "$REPRO_GOT" != "1.3642" ]; then
    echo "ABORT: the check_repro log of this node (${REPRO_LOG:-none}) does not show end/floor 1.3642 (got '$REPRO_GOT')" | tee -a $OUT/provenance.txt; exit 3
  fi
  HEAD_T=$(git -C $GITDIR log -1 --format=%ct -- bs_optimizer/bench)
  if [ "$(stat -c %Y "$REPRO_LOG")" -le "$HEAD_T" ]; then
    echo "ABORT: check_repro log $REPRO_LOG is older than the last bs_optimizer/bench commit" | tee -a $OUT/provenance.txt; exit 3
  fi
  echo "REPRO OK ($REPRO_GOT on $(hostname); log $REPRO_LOG, newer than the last bench commit)" | tee -a $OUT/provenance.txt
else
  echo "check_repro gate skipped (DEBUG RUN)" >> $OUT/provenance.txt
fi
runpy() {  # runpy LOG ARGS... : one bounded python process; a timeout or crash aborts the sweep
  local log=$1; shift
  timeout $TMAX shifter --image=$IMG python -u bso.py "$@" > $log 2>&1; local rc=$?
  if [ $rc -ne 0 ]; then echo "ABORT: process rc=$rc ($( [ $rc -eq 124 ] && echo "timeout $TMAX" || echo failed)); see $log" | tee -a $OUT/provenance.txt; exit 7; fi
}
arms() { local A="["; for LR in $1; do A="$A{\"opt\":\"adam\",\"lr0\":$LR},"; done; echo "${A%,}]"; }
if [ -n "${SMOKE:-}" ]; then
  R1=$(echo $CE_R | cut -d' ' -f1)
  for i in 1 2; do
    YSEED=5 YLOSS=ce YARMS="$(arms $R1)" YOUT=$OUT/smoke$i.json runpy $OUT/smoke$i.log $K
  done
  E1=$(grep '^ARM' $OUT/smoke1.log | sed -n 's/.*end\/floor \([0-9.a-z]*\).*/\1/p')
  E2=$(grep '^ARM' $OUT/smoke2.log | sed -n 's/.*end\/floor \([0-9.a-z]*\).*/\1/p')
  if [ -n "$E1" ] && [ "$E1" != nan ] && [ "$E1" = "$E2" ]; then echo "SMOKE DETERMINISTIC $E1 = $E2" | tee $OUT/completion.txt
  else echo "SMOKE FAILED: '$E1' vs '$E2'" | tee $OUT/completion.txt; exit 5; fi
else
  for S in 5 6 7; do
    for L in ce mse; do
      if [ $L = ce ]; then R=$CE_R; else R=$MSE_R; fi
      YSEED=$S YLOSS=$L YARMS="$(arms "$R")" YOUT=$OUT/${L}_s$S.json runpy $OUT/${L}_s$S.log $K
    done
  done
  NCE=$(echo $CE_R | wc -w); NMSE=$(echo $MSE_R | wc -w)
  shifter --image=$IMG python - "$OUT" $NCE $NMSE $K <<'EOF'
import json, os, sys
out, nce, nmse, K = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
bad = []
for s in (5, 6, 7):
    for L, n in (("ce", nce), ("mse", nmse)):
        f = os.path.join(out, "%s_s%d.json" % (L, s))
        try:
            r = json.load(open(f))["res"]
            if len(r) != n:
                bad.append("%s: %d of %d arms" % (f, len(r), n))
            if any(a["arm"].get("opt") != "adam" for a in r):
                bad.append("%s: an arm is not adam" % f)
        except Exception as e:
            bad.append("%s: %s" % (f, e))
print("FAILED: " + "; ".join(bad) if bad else "ALLDONE")
sys.exit(1 if bad else 0)
EOF
  if [ $? -ne 0 ]; then echo "COMPLETION FAILED (see above)" | tee $OUT/completion.txt; exit 5; fi
  echo "ALLDONE" > $OUT/completion.txt
  if [ $MODE = sweep ]; then shifter --image=$IMG python a3_summary.py sweep $OUT > $OUT/summary.txt 2>&1
  else shifter --image=$IMG python a3_summary.py eqflop $OUT > $OUT/summary.txt 2>&1; fi
fi
END=$(prov)
{ echo "== END $(date -Is)"; echo "$END"; } >> $OUT/provenance.txt
provcmp >> $OUT/provenance.txt || { echo "PROVENANCE CHANGED during the run: the results are not traceable (see $OUT/provenance.txt)" | tee -a $OUT/provenance.txt; exit 4; }
if [ -z "${SMOKE:-}" ] && grep -q "REFERENCE MD5 MISMATCH" $OUT/summary.txt; then echo "F1c reference changed: stop and explain"; exit 6; fi
echo "SWEEPA3 OK ($MODE, K=$K)"
exit 0
