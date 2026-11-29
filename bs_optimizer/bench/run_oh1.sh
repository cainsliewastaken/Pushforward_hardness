#!/bin/bash -l
# run_oh1.sh -- OH1 revive v1 (contract active/inbox/2026-11-29_worker_OH1-revive-v1.md): published SOAP at the tuned rate and the
# derived design arms on top of it, CE, seed 5, K steps.  Order: check_repro.sh, then a smoke run (SMOKE steps), then the full run;
# the runs go through runq.sh.  Provenance as sweep0b.sh: clean bs_optimizer tree, check_repro log, md5 of every file the result
# depends on, recorded at start and end and compared.
# Usage: run_oh1.sh [K]   (K=600)   env: ARMSET=v1|v2|v3, SMOKE=n (only the smoke run, n steps), YSEEDS (default "5"), OUT (default below),
#   YLOSS=ce|mse, ARMI=i (v3: only arm i of the set -- one queue line per arm and seed, each under its own lane lock RUNQ_LOCK),
#   YCONMD5 (v3: md5 of the pinned, committed contract; required)
set -u
CODE=$(cd "$(dirname "$0")" && pwd)                     # where oh1.py lives (held/oh1 now; bench/ once committed)
BENCH=~/Pushforward_hardness/bs_optimizer/bench
GITDIR=~/Pushforward_hardness
export PYTHONPATH=$CODE:$BENCH
K=${1:-600}
OUT=${OUT:-$SCRATCH/hn_logs/bso_OH1_v1${SMOKE:+_smoke}}; mkdir -p $OUT
SOAPPY=$SCRATCH/swin_long24/code/optimizer/bench/third_party/soap/soap.py
LOSS=${YLOSS:-ce}   # ce | mse (2026-11-29); tuned SOAP rate per loss: STATUS.json baseline.tuned_rate
case "$LOSS" in ce|mse) ;; *) echo "YLOSS must be ce or mse"; exit 2;; esac
SOAPLR=$([ "$LOSS" = mse ] && echo 0.015 || echo 0.025)
ARMS='[{"opt":"soap","lr0":0.025},
 {"basis":"samp","prec":"gn","gain":"pi1","trans":"gnd","eta":"line"},
 {"basis":"samp","prec":"gn","gain":"pi1","lamavg":"ema","trans":"gnd","eta":"line"},
 {"basis":"samp","prec":"gn","gain":"const","trans":"gnd","eta":"line"},
 {"basis":"samp","prec":"gn","gain":"pool","trans":"gnd","eta":"line"},
 {"basis":"samp","prec":"gn","gain":"pi1","trans":"exact","eta":"line"},
 {"basis":"samp","prec":"gn","gain":"pi1","trans":"gnd","eta":"jvp","c":1}]'
NARMS=7
if [ "${ARMSET:-v1}" = v2 ]; then   # OH1 v2 (contract held/oh1/2026-11-29_worker_OH1-revive-v2.md), provisional list
  C='"basis":"samp","prec":"gn","trans":"gnd","gne":2,"rint":10,"gain":"const"'
  ARMS="[{\"opt\":\"soap\",\"lr0\":$SOAPLR},{$C,\"eta\":\"jvp\",\"xfit\":1},{$C,\"eta\":\"jvp\",\"xfit\":1,\"beyond\":\"real\"},{$C,\"eta\":\"line\",\"k\":2,\"xfit\":1},{$C,\"eta\":\"jvp\",\"xfit\":1,\"decay\":1}]"
  NARMS=5
  OUT=${OUT_V2:-$OUT}
fi
if [ "${ARMSET:-v1}" = v3 ]; then   # OH1-r3 (contract rev 6): decision arms 1, 6, 2 (M3 gain pi1, no cap, scale on separate sequences, xsep);
  # controls 3 (gain=const, [OH2] pairing), 4 (edge=ratio, disclosed etol/nback), 5 (ashr=2).  Orders fixed at 1 and recorded (F5).
  # Arms 7, 8 = arms 1, 2 with lean=0 (exact up to float rounding): with arms 1, 2 they measure the run noise sigma_r (step 1).
  C='"basis":"samp","prec":"gn","trans":"gnd","eta":"jvp","xfit":1,"xsep":1,"ktr":1,"gdeg":1,"kedge":1,"lean":1'
  ARMS="[{\"opt\":\"soap\",\"lr0\":$SOAPLR},
 {$C,\"gain\":\"pi1\",\"gne\":2,\"edge\":\"none\"},
 {$C,\"gain\":\"pi1\",\"gne\":4,\"edge\":\"none\",\"jsub\":8},
 {$C,\"gain\":\"const\",\"gne\":4,\"edge\":\"none\",\"jsub\":8},
 {$C,\"gain\":\"pi1\",\"gne\":4,\"edge\":\"ratio\",\"etol\":0.25,\"nback\":4,\"jsub\":8},
 {$C,\"gain\":\"pi1\",\"gne\":4,\"edge\":\"none\",\"jsub\":8,\"ashr\":2},
 {$C,\"gain\":\"pi1\",\"gne\":2,\"edge\":\"none\",\"jsub\":8},
 {${C%,\"lean\":1},\"lean\":0,\"gain\":\"pi1\",\"gne\":2,\"edge\":\"none\"},
 {${C%,\"lean\":1},\"lean\":0,\"gain\":\"pi1\",\"gne\":4,\"edge\":\"none\",\"jsub\":8},
 {$C,\"gain\":\"pool\",\"gne\":2,\"edge\":\"none\"},
 {${C/,\"xsep\":1/,\"xsep\":0},\"gain\":\"pi1\",\"gne\":2,\"edge\":\"none\"}]"
  NARMS=11; NSUM=9   # diagnostics: arm 9 = arm 1 with gain=pool, arm 10 = arm 1 with xsep=0; per-seed summaries stay on arms 0-8
  OUT=${OUT_V3:-$SCRATCH/hn_logs/bso_OH1_v3_${LOSS}${SMOKE:+_smoke}}; mkdir -p $OUT
  CONTRACT=bs_optimizer/active/inbox/2026-11-29_worker_OH1-r3-contract-rev6.md   # pinned (F2), as run_a2_steps.sh
  : "${YCONMD5:?YCONMD5 (contract md5) must be set for ARMSET=v3}"
fi
CONTRACT=${CONTRACT:-}
# ARMI (v3): run only arm ARMI; every per-run file gets the tag _a<i>_s<seeds> so parallel queue lines do not collide
TAG=""
if [ -n "${ARMI:-}" ]; then
  case "$ARMI" in *[!0-9]*|"") echo "ARMI must be an arm index"; exit 2;; esac
  [ "$ARMI" -lt "$NARMS" ] || { echo "ARMI=$ARMI: the set has $NARMS arms"; exit 2; }
  TAG=_a${ARMI}_s$(echo ${YSEEDS:-5} | tr ' ' '-')
fi
SCOPE="bs_optimizer/bench${CONTRACT:+ $CONTRACT}"   # what a run uses: the bench code and its pinned files (owner rule, charter appendix)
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
  md5sum $CODE/run_oh1.sh $CODE/oh1.py $CODE/test_oh1.py $BENCH/bso.py $BENCH/series.py $BENCH/rootR.py $BENCH/yardstick_seq.py \
         $BENCH/runq.sh $BENCH/check_repro.sh $SOAPPY
  [ -n "$CONTRACT" ] && { echo "pinned contract:"; md5sum $GITDIR/$CONTRACT 2>&1; }
}
# Nested-lock guard (fix 2026-11-29: the node ran this script under runq.sh, and the inner runq calls waited for the lock their
# own parent held).  If the lock in use (RUNQ_LOCK or the global one) is owned by an ancestor of this shell, we are already
# inside it: run commands directly and honour REPRO_LOG (the lane's completed check_repro log) instead of calling check_repro.sh.
LOCKDIR=${RUNQ_LOCK:-$SCRATCH/hn_logs/bso_runlock}
INSIDE=0
OWNPID=$(awk '{print $2}' "$LOCKDIR/owner" 2>/dev/null)
if [ -n "$OWNPID" ] && [ "$(awk '{print $1}' "$LOCKDIR/owner" 2>/dev/null)" = "$(hostname)" ]; then
  P=$$; while [ -n "$P" ] && [ "$P" -gt 1 ]; do [ "$P" = "$OWNPID" ] && { INSIDE=1; break; }; P=$(awk '{print $4}' /proc/$P/stat 2>/dev/null); done
fi
RQ() { if [ $INSIDE = 1 ]; then shift; "$@"; else $BENCH/runq.sh "$@"; fi; }
repro() {
  if [ -n "${REPRO_LOG:-}" ] && [ -f "$REPRO_LOG" ]; then
    G=$(grep '^ARM' "$REPRO_LOG" | sed -n 's/.*end\/floor \([0-9.]*\).*/\1/p')
    [ "$G" = "1.3642" ] && echo "REPRO OK ($G from the lane's log; log $REPRO_LOG)" || echo "REPRO FAIL: REPRO_LOG $REPRO_LOG gives '$G'"
  elif [ $INSIDE = 1 ]; then      # check_repro.sh's own check, run directly (we already hold the lock)
    L=$OUT/check_repro_inline.log
    env YSEED=5 YLOSS=ce YARMS='[{"opt":"soap","lr0":0.02}]' shifter --image=nersc/pytorch:26.01.01 python -u $BENCH/bso.py 600 > $L 2>&1
    G=$(grep '^ARM' "$L" | sed -n 's/.*end\/floor \([0-9.]*\).*/\1/p')
    [ "$G" = "1.3642" ] && echo "REPRO OK ($G inline under the held lock; log $L)" || echo "REPRO FAIL: expected 1.3642, got '$G' (log $L)"
  else $BENCH/check_repro.sh; fi
}
if [ -n "$CONTRACT" ]; then   # F2: the contract is committed and is the audited one
  git -C $GITDIR ls-files --error-unmatch "$CONTRACT" >/dev/null 2>&1 || { echo "ABORT: contract $CONTRACT not committed"; exit 3; }
  [ "$(md5sum < $GITDIR/$CONTRACT | cut -c1-32)" = "$YCONMD5" ] || { echo "ABORT: contract md5 is not YCONMD5 $YCONMD5"; exit 3; }
fi
START=$(prov)
if [ -n "$(git -C $GITDIR status --porcelain -- $SCOPE)" ]; then echo "ABORT: bs_optimizer/bench or a pinned file has uncommitted changes"; exit 3; fi
if [ -n "${SMOKE:-}" ] && [ -n "${SKIP_REPRO:-}" ]; then R="REPRO OK (skipped: debug smoke; log none)"; else R=$(repro); fi; echo "$R"
case "$R" in "REPRO OK"*) ;; *) echo "STOP: reproduction check failed"; exit 1;; esac
REPRO_LOG=$(echo "$R" | sed -n 's/.*log \(.*\))$/\1/p')
{ echo "host $(hostname) pid $$ start $(date -Is)"
  echo "gpu $(nvidia-smi --query-gpu=name,uuid,driver_version --format=csv,noheader 2>/dev/null)"
  echo "image $(shifterimg lookup nersc/pytorch:26.01.01 2>/dev/null) (nersc/pytorch:26.01.01)"
  echo "check_repro log: $REPRO_LOG ; inside an outer lock: $INSIDE ($LOCKDIR)"
  echo "arms: $ARMS"
  echo "arm index (ARMI): ${ARMI:-all}"
  echo "== START"; echo "$START"; } > $OUT/provenance$TAG.txt
run() {   # run LABEL STEPS SEED FILE ARMJSON   (one process per arm: each well under 10 min at K=600)
  RQ $1 env YSEED=$3 YLOSS=$LOSS YARMS="$5" YOUT=$OUT/$4.json \
    timeout 15m shifter --image=nersc/pytorch:26.01.01 python -u $CODE/oh1.py $2 > $OUT/$4.log 2>&1
}
arm() { shifter --image=nersc/pytorch:26.01.01 python -c "import json,sys; print(json.dumps([json.loads(sys.argv[1])[int(sys.argv[2])]]))" "$ARMS" $1 2>/dev/null; }
if [ -n "${ARMI:-}" ]; then ARMLIST=$ARMI; SARMS=$(arm $ARMI); SN=1; else ARMLIST=$(seq 0 $((NARMS - 1))); SARMS=$ARMS; SN=$NARMS; fi
[ -n "$SARMS" ] || { echo "STOP: arm ${ARMI:-} could not be read from the set"; exit 2; }
if [ -z "${SMOKE:-}" ]; then   # F8: refuse stale arm files in OUT (a rerun must go to a new folder)
  for S in ${YSEEDS:-5}; do for i in $ARMLIST; do
    [ -e $OUT/${LOSS}_s${S}_a$i.json ] && { echo "STOP: $OUT already has ${LOSS}_s${S}_a$i.json (use a new OUT)"; exit 2; }
  done; done
fi
run OH1_v1_smoke$TAG ${SMOKE:-20} 5 smoke$TAG "$SARMS" || { echo "STOP: smoke run failed (see $OUT/smoke$TAG.log)"; exit 1; }
if [ -n "${SMOKE:-}" ]; then FILES=smoke$TAG; NPER=$SN
else
  FILES=""; NPER=1
  for S in ${YSEEDS:-5}; do for i in $ARMLIST; do
    run OH1_v1_s${S}_a$i $K $S ${LOSS}_s${S}_a$i "$(arm $i)" || echo "seed $S arm $i exit $?"
    FILES="$FILES ${LOSS}_s${S}_a$i"
  done; done
fi
# completion: every arm present
shifter --image=nersc/pytorch:26.01.01 python - $OUT $NPER $FILES <<'EOF'
import json, os, sys
out, n, files = sys.argv[1], int(sys.argv[2]), sys.argv[3:]
bad = []
for f in files:
    try:
        r = json.load(open(os.path.join(out, f + ".json")))["res"]
        if len(r) != n:
            bad.append("%s: %d of %d arms" % (f, len(r), n))
    except Exception as e:
        bad.append("%s: %s" % (f, e))
print("FAILED: " + "; ".join(bad) if bad else "ALLDONE")
sys.exit(1 if bad else 0)
EOF
[ $? -ne 0 ] && { echo "COMPLETION FAILED" | tee $OUT/completion$TAG.txt; exit 5; }
echo ALLDONE > $OUT/completion$TAG.txt
if [ -z "${SMOKE:-}" ] && [ "${ARMSET:-v1}" != v3 ]; then   # v1/v2: the bench behaviour, unchanged
  shifter --image=nersc/pytorch:26.01.01 python $CODE/test_oh1.py summary $(for f in $FILES; do echo $OUT/$f.json; done) > $OUT/summary.txt 2>&1
elif [ -z "${SMOKE:-}" ]; then
  # per-seed completion: which arms of each seed are present in OUT so far (other queue lines may still be running)
  for S in ${YSEEDS:-5}; do
    have=""; for i in $(seq 0 $((NARMS - 1))); do [ -f $OUT/${LOSS}_s${S}_a$i.json ] && have="$have $i"; done
    echo "seed $S: arms present:$have (of 0-$((NARMS - 1)))" | tee -a $OUT/completion$TAG.txt
  done
  # one summary per seed (test_oh1.py takes the seed's opt=soap arm as the reference), written once all NARMS arms are present,
  # atomically (F8: tmp + mv; with ARMI, by whichever queue line finishes last)
  for S in ${YSEEDS:-5}; do
    fs=$(for i in $(seq 0 $((${NSUM:-$NARMS} - 1))); do [ -f $OUT/${LOSS}_s${S}_a$i.json ] && echo $OUT/${LOSS}_s${S}_a$i.json; done)
    [ $(echo $fs | wc -w) -eq ${NSUM:-$NARMS} ] || continue
    { echo "== seed $S"; echo "LABEL: conditional on SOAP's memory constants (b2=0.95, pf=10, zero-reading GG decay; underived; DESIGN §1 item 3 open); arm 4 also on etol=0.25, nback=4; interim, not a finalized statement about the design"; shifter --image=nersc/pytorch:26.01.01 python $CODE/test_oh1.py summary $fs 2>&1 | grep -v -e pynvml -e FutureWarning; } \
      > $OUT/summary_s$S.txt.tmp.$$ && mv $OUT/summary_s$S.txt.tmp.$$ $OUT/summary_s$S.txt
  done
fi
END=$(prov)
{ echo "== END $(date -Is)"; echo "$END"; } >> $OUT/provenance$TAG.txt
provcmp >> $OUT/provenance$TAG.txt || { echo "PROVENANCE CHANGED during the run (see $OUT/provenance$TAG.txt)"; exit 4; }
echo "OH1_v1 OK"
