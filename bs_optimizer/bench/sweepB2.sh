#!/bin/bash
# sweepB2.sh PROBLEM MODE -- BENCH2 deliverables 1 (iii) and 2 (contract active/inbox/2026-11-30_1614_active-admin_BENCH2-multi-
# problem-rev2.md, signed 638d3571, CARRY 518fcac2; spec 57a2c52c section 4; rulings rev 2 c86f462b).  Pattern of sweepM.sh:
# provenance START/END blocks, clean-tree check, check_repro gate (repro_ok.sh), per-process and whole-run timeouts, outputs never
# rerun into.  PROBLEM = cls | lm | dyn.
#   MODE 1|2|3|4 : one LANE of the problem's tuning sweep (one GPU each; all four share the pool
#                  $SCRATCH/hn_logs/bso_B2_<problem>/sweep).  The lane first runs the problem's reproduction check
#                  (check_repro_b2.sh) on its own GPU and stops unless it passes; then sweepB2_pool.py lane: SOAP and Adam
#                  5 rates x 3 seeds with the edge rule, Muon steps A -> B -> C, all as code rules on the finished cells
#                  (CHARTER L404).  Pass marker (fixed line): "B2 SWEEP DONE <problem> L<lane>".  Outcome lines:
#                  "B2 TUNED <opt> rate=..." / "B2 EDGE-LIMIT <opt> ..." / "B2 TUNED muon lr_M=... aux=..." /
#                  "B2 MUON NOT TUNED: ...".  Stop markers (the gate's): FAIL, NONFINITE 1, REPRO NOT OK; a STOP file halts
#                  every lane of the problem.  summary.txt and completion.txt (ALLDONE + outcomes) are written by the last lane.
#   MODE timing  : 50 steps per optimizer (SOAP 3e-3, Adam 2e-3, Muon lr_M 0.02 aux 1.6e-2; seed 5): prints
#                  "B2 TIMING <problem> <opt> s/step=... F/step=..." and the per-line wall estimate; pass marker
#                  "B2 TIMING DONE <problem>".  Output $SCRATCH/hn_logs/bso_B2_<problem>/timing_<date>_<host>_<pid>.
# Env: B2_OUT (pool / output directory; default as above), B2_TMAX (minutes per cell, 15), B2_TALL (minutes per lane, 110),
#   YDEV (default cuda: runner lanes), B2_CLASSMAP (name | family: the repro device-class map, check_repro_b2.sh; set by the
#   active admin; default name).  A lane refuses (REPRO NOT OK) when its GPU class has no pin: pins come only from the pin step
#   "check_repro_b2.sh <problem> pin" (its own RUN line).  Every child (repro run, pool, cells, timing lines) runs in its own process
#   group (setsid); a TERM/INT to this script (runq stopping the lane) is forwarded to that group, so no work is left running.
#   B2_DEBUG=1 (smoke only; refused under GATE/RUNQ_LOCK): B2_OUT under $SCRATCH/hn_logs/dbg_b2_* or held/BENCH2/,
#   B2_BENCH may name a staged bench directory, YK/YEVAL/YB/YHO/YT pass to the cells, no clean-tree or check_repro gate;
#   marked "DEBUG RUN, NOT ADMISSIBLE".  Never for results.
set -u
# The swarm runner (node/swarm/run_task.py) stops a run with SIGKILL (its time limit; its own TERM/HUP), which runs no trap.
# So the kernel is asked to TERM this script when its parent dies, and every setsid child when this script dies.
if [ "${B2_PDEATH:-}" != "$$" ]; then export B2_PDEATH=$$; exec setpriv --pdeathsig TERM -- "$BASH" "$0" "$@"; fi
P=${1:-}; MODE=${2:-}
case "$P" in cls|lm|dyn) ;; *) echo "usage: sweepB2.sh cls|lm|dyn 1|2|3|4|timing"; exit 2;; esac
case "$MODE" in 1|2|3|4|timing) ;; *) echo "usage: sweepB2.sh cls|lm|dyn 1|2|3|4|timing"; exit 2;; esac
BENCH=~/Pushforward_hardness/bs_optimizer/bench
GITDIR=~/Pushforward_hardness
IMG=nersc/pytorch:26.01.01
SOAPPY=$SCRATCH/swin_long24/code/optimizer/bench/third_party/soap/soap.py; SOAP_MD5=d90c23e2042f506e7f6919e286a5982f
MUONPY=$SCRATCH/swin_long24/code/optimizer/bench/third_party/muon/muon.py; MUON_MD5=94073fa1508c12445c0ffe369281d84b
if [ -n "${B2_DEBUG:-}" ]; then
  [ -z "${GATE:-}${RUNQ_LOCK:-}" ] || { echo "ABORT: B2_DEBUG under GATE/RUNQ_LOCK (a gated run is never a debug run)"; exit 2; }
  case "${B2_OUT:-}" in $SCRATCH/hn_logs/dbg_b2_*|$SCRATCH/hn_logs/held/BENCH2/*) ;; *) echo "ABORT: B2_DEBUG needs B2_OUT under \$SCRATCH/hn_logs/dbg_b2_* or held/BENCH2/"; exit 2;; esac
  [ -n "${B2_BENCH:-}" ] && BENCH=$B2_BENCH
  export YDEV=${YDEV:?B2_DEBUG needs YDEV (cpu for a CPU smoke: env CUDA_VISIBLE_DEVICES= YDEV=cpu)}
else
  [ -z "${B2_BENCH:-}" ] || { echo "ABORT: B2_BENCH only with B2_DEBUG"; exit 2; }
  for v in YK YEVAL YB YHO YT YSAVE; do [ -z "${!v:-}" ] || { echo "ABORT: $v is set (standard settings only outside B2_DEBUG)"; exit 2; }; done
  export YDEV=${YDEV:-cuda}
fi
cd "$BENCH" || { echo "ABORT: no bench directory $BENCH"; exit 2; }
if [ "$MODE" = timing ]; then OUT=${B2_OUT:-$SCRATCH/hn_logs/bso_B2_$P/timing_$(date +%F_%H%M%S)_$(hostname)_$$}; TAG=timing
else OUT=${B2_OUT:-$SCRATCH/hn_logs/bso_B2_$P/sweep}; TAG=L$MODE; fi
TALL=${B2_TALL:-110}
SCOPE=bs_optimizer/bench
REPRO_LOG=${REPRO_LOG:-$(ls -t $SCRATCH/hn_logs/check_repro_*_$(hostname).log 2>/dev/null | head -1)}
mkdir -p "$OUT" "$OUT/lanes"
if [ "$MODE" = timing ]; then
  [ -z "$(ls -A "$OUT" | grep -v '^lanes$')" ] || { echo "ABORT: $OUT is not empty (never rerun into; use a new B2_OUT)"; exit 2; }
else
  [ ! -e "$OUT/STOP" ] || { echo "ABORT: $OUT has a STOP file ($(cat "$OUT/STOP")); a new pool needs a new B2_OUT"; exit 2; }
  [ ! -e "$OUT/completion.txt" ] || { echo "ABORT: $OUT is a finished pool (completion.txt); never rerun into"; exit 2; }
  ( set -C; echo "host $(hostname) pid $$ start $(date -Is)" > "$OUT/lanes/$TAG.txt" ) 2>/dev/null \
    || { echo "ABORT: lane $MODE already ran in $OUT ($(cat "$OUT/lanes/$TAG.txt")); a new pool needs a new B2_OUT"; exit 2; }
fi
PROV=$OUT/provenance_$TAG.txt
prov() {  # commit, uncommitted changes in bench (must be none), md5 of every file the results depend on, data files
  echo "git $(git -C $GITDIR rev-parse HEAD) branch $(git -C $GITDIR branch --show-current)"
  echo "git status of $SCOPE (must be empty):"; git -C $GITDIR status --porcelain -- $SCOPE
  echo "bench dir $(pwd)"
  md5sum bench2.py sweepB2.sh sweepB2_pool.py check_repro_b2.sh $( [ -e repro_ok.sh ] && echo repro_ok.sh)
  echo "soap.py $(md5sum < $SOAPPY | cut -c1-32) (pinned $SOAP_MD5)"
  echo "muon.py $(md5sum < $MUONPY | cut -c1-32) (pinned $MUON_MD5)"
  echo "torch adam.py $(shifter --image=$IMG python -c 'import hashlib, torch.optim.adam as a; print(hashlib.md5(open(a.__file__, "rb").read()).hexdigest(), a.__file__)' 2>/dev/null)"
  case $P in
    cls) md5sum $SCRATCH/training_data/cifar100/cifar-100-python/{train,test,meta} ;;
    lm)  md5sum $SCRATCH/training_data/fineweb_edu/gpt2/{test.bin,meta.json}
         echo "train.bin $(stat -c 'size=%s mtime=%Y' $SCRATCH/training_data/fineweb_edu/gpt2/train.bin)" ;;
    dyn) md5sum $SCRATCH/training_data/1d_KS_var/KS_var_1024.h5 ;;
  esac
}
provcmp() {
  local sh eh sb eb n
  read -r _ sh _ sb <<< "$(echo "$START" | head -1)"; read -r _ eh _ eb <<< "$(echo "$END" | head -1)"
  n=$(git -C $GITDIR rev-list --count $sh..$eh -- $SCOPE 2>/dev/null || echo ERR)
  echo "HEAD start $sh end $eh; branch start $sb end $eb"
  if [ "${START#*$'\n'}" != "${END#*$'\n'}" ] || [ "$sb" != "$eb" ] || [ "$n" != 0 ] || ! git -C $GITDIR diff --quiet $sh $eh -- $SCOPE; then
    echo "PROVENANCE CHANGED (bench commits since start: $n)"; return 1; fi
  if [ "$sh" = "$eh" ]; then echo "PROVENANCE UNCHANGED"
  else echo "PROVENANCE UNCHANGED (doc-only commits since start: $(git -C $GITDIR rev-list --count $sh..$eh))"; fi
}
START=$(prov)
{ echo "host $(hostname) pid $$ start $(date -Is) problem $P mode $MODE"
  [ -n "${B2_DEBUG:-}" ] && echo "DEBUG RUN, NOT ADMISSIBLE (clean-tree check and check_repro gate skipped)"
  echo "gpu $(nvidia-smi ${CUDA_VISIBLE_DEVICES:+-i $CUDA_VISIBLE_DEVICES} --query-gpu=name,uuid,driver_version --format=csv,noheader 2>/dev/null)"
  echo "image $(shifterimg lookup $IMG 2>/dev/null) ($IMG)"
  echo "env Y*: $(env | grep '^Y' | tr '\n' ' ') ; env B2_*: $(env | grep '^B2_' | tr '\n' ' ')"
  echo "check_repro log: ${REPRO_LOG:-none on $(hostname)}"
  echo "timeouts: per cell ${B2_TMAX:-15} min; whole lane $TALL min"
  echo "== START"; echo "$START"; } > $PROV
if [ "$(md5sum < $SOAPPY | cut -c1-32)" != $SOAP_MD5 ] || [ "$(md5sum < $MUONPY | cut -c1-32)" != $MUON_MD5 ]; then
  echo "B2 FAIL: soap.py or muon.py is not the pinned published file" | tee -a $PROV; exit 3
fi
if [ -z "${B2_DEBUG:-}" ]; then
  [ -z "$(git -C $GITDIR status --porcelain -- $SCOPE)" ] || { echo "B2 FAIL: $SCOPE has uncommitted changes (see $PROV)" | tee -a $PROV; exit 3; }
  RO=$(./repro_ok.sh "${REPRO_LOG:-}") || { echo "B2 FAIL: check_repro gate: $RO" | tee -a $PROV; exit 3; }
  echo "$RO" >> $PROV
fi
CHILD=""
on_signal() {  # runq (or anyone) stopped this lane: stop the running child's whole process group (pool, cells, repro run), then exit
  if [ -n "$CHILD" ]; then
    kill -TERM -- -"$CHILD" 2>/dev/null
    for _ in 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15; do kill -0 -- -"$CHILD" 2>/dev/null || break; sleep 1; done
    kill -KILL -- -"$CHILD" 2>/dev/null
  fi
  echo "B2 FAIL: sweepB2.sh $P $MODE stopped by a signal; process group ${CHILD:-none} sent TERM (no work left running)" | tee -a $PROV
  exit 143
}
trap on_signal TERM INT
grun() {  # grun CMD...: CMD in its own session and process group (setsid), waited for; a TERM/INT here reaches all of it
  setsid setpriv --pdeathsig TERM -- "$@" &
  CHILD=$!; echo "$(date -Is) process group $CHILD: $*" >> $PROV
  wait $CHILD; local rc=$?; CHILD=""; return $rc
}
RC=0
if [ "$MODE" = timing ]; then
  for spec in "soap 0.003 -" "adam 0.002 -" "muon 0.02 0.016"; do
    read -r O R A <<< "$spec"
    grun env -u YK -u YEVAL -u M_AUX YPROB=$P YOPT=$O YLR=$R $( [ $A != - ] && echo M_AUX=$A ) YSEED=5 YK=50 YEVAL=50 YOUT=$OUT/$O.json \
      timeout 1800 shifter --image=$IMG python -u bench2.py > $OUT/$O.log 2>&1; rc=$?
    L=$(grep '^END ' $OUT/$O.log)
    if [ $rc -ne 0 ] || [ -z "$L" ]; then echo "B2 FAIL timing $P $O rc=$rc (see $OUT/$O.log)" | tee -a $PROV; RC=5; break; fi
    SPS=$(sed -n 's/.* s\/step=\([0-9.]*\).*/\1/p' <<< "$L"); FPS=$(sed -n 's/.* F\/step=\([0-9.]*\).*/\1/p' <<< "$L")
    SPE=$(sed -n 's/.* s\/eval=\([0-9.]*\).*/\1/p' <<< "$L"); SET=$(sed -n 's/.* setup=\([0-9.]*\)s.*/\1/p' <<< "$L")
    echo "B2 TIMING $P $O s/step=$SPS F/step=$FPS s/eval=$SPE setup=${SET}s ; one line of K=1000 with 21 evaluations ~ $(awk -v s=$SPS -v e=$SPE -v u=$SET 'BEGIN{printf "%.0f", u + 1000*s + 21*e}') s (estimate)$( [ $O = soap ] && echo " [flops as bso.py: SOAP factor-update flops not counted, +$(sed -n 's/.*(SOAP factor update not counted, as bso.py: +\([^)]*\)).*/\1/p' <<< "$L")]")" | tee -a $PROV
  done
  STATUS="B2 TIMING DONE $P"
else
  if [ -n "${B2_DEBUG:-}" ]; then grun env B2_OUT=$OUT ./check_repro_b2.sh $P > $OUT/lanes/repro_$TAG.out 2>&1; rr=$?
  else grun env -u B2_OUT ./check_repro_b2.sh $P > $OUT/lanes/repro_$TAG.out 2>&1; rr=$?; fi     # check mode: no pin -> REPRO NOT OK
  cat $OUT/lanes/repro_$TAG.out | grep -v pynvml | tee -a $PROV
  if [ $rr -ne 0 ]; then echo "B2 FAIL: lane $MODE reproduction check did not pass (see $OUT/lanes/repro_$TAG.out)" | tee -a $PROV; RC=3
  else
    grun timeout $(( TALL * 60 + 600 )) shifter --image=$IMG python -u sweepB2_pool.py lane $P $MODE $OUT; RC=$?
    [ $RC -eq 124 ] && echo "B2 FAIL: lane $MODE outer timeout" | tee -a $PROV
  fi
  STATUS="B2 SWEEP DONE $P L$MODE"
fi
END=$(prov)
{ echo "== END $(date -Is) rc=$RC"; echo "$END"
  echo "== RESULTS md5"; md5sum $OUT/*.json $OUT/*.log $OUT/summary.txt $OUT/completion.txt $OUT/cells/*.json 2>/dev/null; } >> $PROV
provcmp >> $PROV || { echo "B2 FAIL: PROVENANCE CHANGED during the run (see $PROV)"; exit 4; }
[ $RC -eq 0 ] || exit $RC
echo "$STATUS"
exit 0
