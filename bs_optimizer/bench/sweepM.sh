#!/bin/bash
# P6: published Muon (SingleDeviceMuonWithAuxAdam, unmodified) rate sweep, auxiliary-rate check and equal-flop runs, with full
# provenance and the deterministic replay of any diverged run (contract: active/inbox/2026-11-30_P6-muon-rev6.1.md, md5 eb7b0b3a…).
# Copied from sweepA3.sh (md5 f3d358da67938a136d7592381b814792, the version current when the contract was signed; AF3 ran 92f808d8…):
# same harness (bso.py), seeds 5 6 7, pool, held-out set, end/floor, repro gate, clean-tree check, per-process timeout and
# partial-run guard.  Differences: Muon arms; one loss per invocation (one lane per loss); the edge rule and the aux-rate check are
# decided by sweepM_summary.py (an md5-pinned script); saved states; the replays run inside the provenance blocks.
# Usage: sweepM.sh MODE LOSS    MODE = sweep | auxcheck | eqflop    LOSS = ce | mse
#   sweep    : K = 600, lr_M over M_R (default the contract's grid 0.005 0.01 0.02 0.04 0.08) at the aux rate M_AUX (default CE 0.02,
#              MSE 0.01: AF3's tuned Adam rates, a disclosed choice), 3 seeds; then the edge rule: while the best mean is at an end,
#              one more rate (x1/2 or x2) on that side at all 3 seeds, at most M_MAXEXT (3) per side, else "BEST RATE NOT LOCATED".
#              Also the lr_M re-sweep after a moved aux rate: M_R = the three rates around the best, M_AUX = the new aux rate.
#   auxcheck : K = 600 at lr_M = M_LRM (required: the best lr_M of the sweep): aux x0.5 and x2 against M_AUX; the base point
#              (M_LRM, M_AUX) is read from M_BASE (required: the sweep's output directory).  If either is lower by more than
#              2 paired SE the aux rate moves there and the check is repeated once at the new rate; a second move stops and
#              reports "AUX RATE NOT SETTLED".  After a move, completion.txt names the re-sweep to run (sweep mode).
#   eqflop   : K_M steps, K_M = round(F1c SOAP's logged 600-step flops / Muon's step flops) (= 723 on the bench; checked),
#              lr_M over M_R (required: the tuned rate and both neighbours), aux M_AUX.
#   M_OUT: output directory (default $SCRATCH/hn_logs/bso_P6_muon/<MODE>_<LOSS>); must be new or empty (never rerun into).
#   M_TMAX: timeout of each python process in minutes (15); M_TALL: the whole sweep's timeout in minutes (60);
#   M_RTALL: the replay phase's own timeout in minutes (30; each replay gets what is left of it).
#   M_REPLAY_DIR: replay logs (default $SCRATCH/hn_logs/bso_P6_muon/replay/<run>.log and .json; never overwritten).
#   SMOKE=1: one arm (seed 5, the first rate), M_K steps (default 20), run twice; both ends must agree at 4 decimals.
#   M_DEBUG=1: only with M_OUT under $SCRATCH/hn_logs/dbg_p6_*; skips the clean-tree abort and the check_repro gate, allows
#     M_BENCH (a staged bench directory), M_K (steps, any mode) and M_KM, and marks the run "DEBUG RUN, NOT ADMISSIBLE".  Never for results.
# Launched by runq/the runner from bench as   ./sweepM.sh MODE LOSS   (gate v5.1 RUN-line form), after check_repro.sh on this node and the
# last bench commit; REPRO is verified by ./repro_ok.sh.  YDEV defaults to cuda (runner lanes); M_DEBUG requires it (CPU: YDEV=cpu).
set -u
MODE=${1:-}; L=${2:-}
case "$MODE" in sweep|auxcheck|eqflop) ;; *) echo "usage: sweepM.sh sweep|auxcheck|eqflop ce|mse"; exit 2;; esac
case "$L" in ce|mse) ;; *) echo "usage: sweepM.sh sweep|auxcheck|eqflop ce|mse"; exit 2;; esac
BENCH=~/Pushforward_hardness/bs_optimizer/bench
if [ -n "${M_BENCH:-}" ]; then
  [ -n "${M_DEBUG:-}" ] || { echo "ABORT: M_BENCH only with M_DEBUG"; exit 2; }
  BENCH=$M_BENCH
fi
cd "$BENCH" || exit 1
IMG=nersc/pytorch:26.01.01
REF=$SCRATCH/hn_logs/bso_A1_sweep0b                    # F1c (published SOAP, 600 steps)
AF4=$SCRATCH/hn_logs/bso_A3_eqflop_r2                  # AF4 (published Adam at equal flops, K_A = 828)
MUONPY=$SCRATCH/swin_long24/code/optimizer/bench/third_party/muon/muon.py
MUON_MD5=94073fa1508c12445c0ffe369281d84b
ROOTR_MD5=2b5086e0a504c7bd8a74cac2f2752c78
if [ $L = ce ]; then AUX=${M_AUX:-0.02}; else AUX=${M_AUX:-0.01}; fi
MAXEXT=${M_MAXEXT:-3}
case "$MODE" in
  sweep)    R=${M_R:-"0.005 0.01 0.02 0.04 0.08"}; K=600 ;;
  auxcheck) LRM=${M_LRM:?auxcheck needs M_LRM (the best lr_M of the sweep)}; BASE=${M_BASE:?auxcheck needs M_BASE (the sweep directory)}
            R=$LRM; K=600 ;;
  eqflop)   R=${M_R:?eqflop needs M_R (tuned lr_M and both neighbours)}
            K=$(shifter --image=$IMG python -c "
import json, os
D, NB, T, V, B = (int(os.environ.get(k, d)) for k, d in (('YD', 48), ('YNB', 2), ('YT', 32), ('YV', 256), ('YB', 32)))
O = V if '$L' == 'ce' else int(os.environ.get('YO', 256))
ns = lambda m, n: 5 * (4 * m * m * n + 2 * m ** 3)      # bso.ns_flops, m <= n
NS = NB * (4 * ns(D, D) + 2 * ns(D, 4 * D))
F = (NB * (24 * D * D + 4 * T * D) + 2 * D * O) * B * T # bso.F_FWD
r = json.load(open('$REF/ce_s5.json'))
assert r['F'] == F, (r['F'], F)
print(round(r['res'][0]['hl'][-1][1] / (3 * F + NS)))" 2>/dev/null)
            if [ -n "${M_DEBUG:-}" ] && [ -n "${M_KM:-}" ]; then K=$M_KM; fi
            if [ -z "${M_DEBUG:-}" ] && [ "$K" != 723 ]; then echo "ABORT: K_M computed '$K', the contract's computation gives 723"; exit 2; fi ;;
esac
[ -n "${SMOKE:-}" ] && K=${M_K:-20}
if [ -n "${M_DEBUG:-}" ] && [ -n "${M_K:-}" ]; then K=$M_K; fi     # debug only (a CPU smoke of the wrapper)
case "$K" in ''|*[!0-9]*) echo "ABORT: K not computed ('$K')"; exit 2;; esac
OUT=${M_OUT:-$SCRATCH/hn_logs/bso_P6_muon/${MODE}_$L}
RDIR=${M_REPLAY_DIR:-$SCRATCH/hn_logs/bso_P6_muon/replay}
if [ -n "${M_DEBUG:-}" ]; then
  case "$OUT" in $SCRATCH/hn_logs/dbg_p6_*) ;; *) echo "ABORT: M_DEBUG needs M_OUT under \$SCRATCH/hn_logs/dbg_p6_*"; exit 2;; esac
  case "$RDIR" in $SCRATCH/hn_logs/dbg_p6_*) ;; *) echo "ABORT: M_DEBUG needs M_REPLAY_DIR under \$SCRATCH/hn_logs/dbg_p6_*"; exit 2;; esac
fi
if [ -e "$OUT" ] && [ -n "$(ls -A "$OUT" 2>/dev/null)" ]; then
  echo "ABORT: $OUT is not empty (a finished or partial run); nothing is overwritten; use a new M_OUT"; exit 2
fi
mkdir -p $OUT $RDIR
GITDIR=~/Pushforward_hardness
if [ -n "${M_DEBUG:-}" ]; then export YDEV=${YDEV:?M_DEBUG needs YDEV (cpu for a CPU smoke: env CUDA_VISIBLE_DEVICES= YDEV=cpu)}
else export YDEV=${YDEV:-cuda}; fi          # device pinning: bso.py/muon_replay.py exit if YDEV differs from the device in use
TMAX=$(( ${M_TMAX:-15} * 60 )); DEADLINE=$(( $(date +%s) + ${M_TALL:-60} * 60 ))
REPRO_LOG=${REPRO_LOG:-$(ls -t $SCRATCH/hn_logs/check_repro_*_$(hostname).log 2>/dev/null | head -1)}
SCOPE="bs_optimizer/bench"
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
prov() {  # commit, uncommitted changes (must be none), md5 of every file the results and the replays depend on, the references
  echo "git $(git -C $GITDIR rev-parse HEAD) branch $(git -C $GITDIR branch --show-current)"
  echo "git status of bs_optimizer/bench + pinned files (must be empty):"; git -C $GITDIR status --porcelain -- $SCOPE
  echo "bench dir $(pwd)"
  md5sum sweepM.sh sweepM_summary.py bso.py series.py yardstick_seq.py muon_replay.py rootR.py $( [ -e repro_ok.sh ] && echo repro_ok.sh)
  echo "muon.py $(md5sum $MUONPY | cut -d' ' -f1) (pinned $MUON_MD5)"
  echo "torch $(shifter --image=$IMG python -c 'import torch; print(torch.__version__)' 2>/dev/null)"
  md5sum $REF/*.json $REF/summary.txt $AF4/*.json $AF4/summary.txt
}
START=$(prov)
{ echo "host $(hostname) pid $$ start $(date -Is) mode $MODE loss $L K $K"
  [ -n "${M_DEBUG:-}" ] && echo "DEBUG RUN, NOT ADMISSIBLE (clean-tree check and check_repro gate skipped)"
  echo "gpu $(nvidia-smi --query-gpu=name,uuid,driver_version --format=csv,noheader 2>/dev/null)"
  echo "image $(shifterimg lookup $IMG 2>/dev/null) ($IMG)"
  echo "env Y*: $(env | grep '^Y' | tr '\n' ' ') (YDEV=$YDEV)"
  echo "env M_*: $(env | grep '^M_' | tr '\n' ' ')"
  echo "rates lr_M: $R ; aux Adam rate: $AUX (aux Adam rate as stated) ; edge extensions per side at most $MAXEXT"
  echo "check_repro log: ${REPRO_LOG:-none found on $(hostname)}; its ARM line: $(grep -h '^ARM' "${REPRO_LOG:-/dev/null}" 2>/dev/null | tail -1)"
  echo "wrapper copied from sweepA3.sh md5 f3d358da67938a136d7592381b814792 (now: $(md5sum $GITDIR/bs_optimizer/bench/sweepA3.sh | cut -d' ' -f1))"
  echo "timeouts: per process ${TMAX}s; whole sweep ${M_TALL:-60} min; replay phase ${M_RTALL:-30} min"
  echo "== START"; echo "$START"; } > $OUT/provenance.txt
if [ "$(md5sum $MUONPY | cut -d' ' -f1)" != $MUON_MD5 ] || [ "$(md5sum rootR.py | cut -d' ' -f1)" != $ROOTR_MD5 ]; then
  echo "ABORT: muon.py or rootR.py is not the pinned file" | tee -a $OUT/provenance.txt; exit 3
fi
if [ -z "${M_DEBUG:-}" ] && [ -n "$(git -C $GITDIR status --porcelain -- $SCOPE)" ]; then
  echo "ABORT: bs_optimizer/bench or a pinned file has uncommitted changes (see $OUT/provenance.txt)"; exit 3
fi
RO=""
if [ -z "${M_DEBUG:-}" ]; then   # check_repro gate: v5.1 (G1), the one verifier repro_ok.sh, as G1's sweepA3.sh
  RO=$(./repro_ok.sh "${REPRO_LOG:-}") || { echo "ABORT: $RO" | tee -a $OUT/provenance.txt; exit 3; }
  echo "$RO" | tee -a $OUT/provenance.txt
else
  echo "check_repro gate skipped (DEBUG RUN)" >> $OUT/provenance.txt
fi
left() { echo $(( DEADLINE - $(date +%s) )); }
runpy() {  # runpy LOG ARGS... : one bounded python process; a timeout or crash aborts the sweep
  local log=$1; shift; local t=$TMAX; local l; l=$(left)
  [ $l -le 0 ] && { echo "ABORT: whole-sweep timeout (${M_TALL:-60} min)" | tee -a $OUT/provenance.txt; exit 7; }
  [ $l -lt $t ] && t=$l
  timeout ${t}s shifter --image=$IMG python -u bso.py "$@" > $log 2>&1; local rc=$?
  if [ $rc -ne 0 ]; then echo "ABORT: process rc=$rc ($( [ $rc -eq 124 ] && echo "timeout ${t}s" || echo failed)); see $log" | tee -a $OUT/provenance.txt; exit 7; fi
}
arms() { local A="["; for LR in $1; do A="$A{\"opt\":\"muon\",\"lr0\":$LR,\"lr_aux\":$2},"; done; echo "${A%,}]"; }
summ() { shifter --image=$IMG python sweepM_summary.py "$@"; }
runset() {  # runset "RATES" AUX TAG : the rates at this aux rate, seeds 5 6 7 (one process per seed), completion-checked
  local S n; n=$(echo $1 | wc -w)
  for S in 5 6 7; do
    YSEED=$S YLOSS=$L YARMS="$(arms "$1" $2)" YOUT=$OUT/${L}_s${S}_$3.json YSTATE=$OUT/states/${L}_s${S}_$3 runpy $OUT/${L}_s${S}_$3.log $K
    summ check $OUT/${L}_s${S}_$3.json $n >> $OUT/completion_checks.txt || { echo "COMPLETION FAILED ($OUT/${L}_s${S}_$3.json)" | tee $OUT/completion.txt; exit 5; }
  done
  echo "$(date -Is) ran lr_M {$1} aux $2 tag $3" >> $OUT/decisions.txt
}
STATUS=""
if [ -n "${SMOKE:-}" ]; then
  R1=$(echo $R | cut -d' ' -f1)
  for i in 1 2; do
    YSEED=5 YLOSS=$L YARMS="$(arms $R1 $AUX)" YOUT=$OUT/${L}_s5_smoke$i.json YSTATE=$OUT/states/smoke$i runpy $OUT/smoke$i.log $K
  done
  E1=$(grep '^ARM' $OUT/smoke1.log | sed -n 's/.*end\/floor \([0-9.a-z]*\).*/\1/p')
  E2=$(grep '^ARM' $OUT/smoke2.log | sed -n 's/.*end\/floor \([0-9.a-z]*\).*/\1/p')
  if [ -n "$E1" ] && [ "$E1" != nan ] && [ "$E1" = "$E2" ]; then STATUS="SMOKE DETERMINISTIC $E1 = $E2"
  else echo "SMOKE FAILED: '$E1' vs '$E2'" | tee $OUT/completion.txt; exit 5; fi
elif [ $MODE = sweep ]; then
  echo "$R" > $OUT/grid_$L.txt
  runset "$R" $AUX g0
  for it in $(seq 1 $(( 2 * MAXEXT + 1 ))); do
    DEC=$(summ edge $OUT $L $AUX "$R" $MAXEXT); echo "$(date -Is) edge: $DEC" >> $OUT/decisions.txt
    case "$DEC" in
      INSIDE*)       STATUS="BEST LR_M ${DEC#INSIDE } INSIDE the range (aux $AUX)"; break ;;
      NOT_LOCATED*)  STATUS="BEST RATE NOT LOCATED (${DEC#NOT_LOCATED }; aux $AUX): stop and report"; break ;;
      EXTEND*)       read -r _ SIDE NEWR <<< "$DEC"; runset "$NEWR" $AUX x$it ;;
      *)             echo "ABORT: edge decision '$DEC'" | tee -a $OUT/provenance.txt; exit 5 ;;
    esac
  done
  [ -n "$STATUS" ] || { echo "ABORT: edge rule did not terminate" | tee -a $OUT/provenance.txt; exit 5; }
elif [ $MODE = auxcheck ]; then
  CUR=$AUX; MOVES=0
  for rep in 0 1; do
    for F in 0.5 2; do
      A2=$(shifter --image=$IMG python -c "print('%g' % ($CUR * $F))")
      summ has "$OUT:$BASE" $L $LRM $A2 || runset "$LRM" $A2 a${rep}_$F     # after a move one of the two already exists
    done
    DEC=$(summ aux "$OUT:$BASE" $L $LRM $CUR 2>>$OUT/decisions.txt); echo "$(date -Is) aux check $rep at aux $CUR: $DEC" >> $OUT/decisions.txt
    case "$DEC" in
      AUX_KEEP)   if [ $MOVES = 0 ]; then STATUS="AUX RATE KEPT at $CUR (lr_M $LRM)"
                  else STATUS="AUX RATE MOVED to $CUR (lr_M $LRM): run the lr_M re-sweep (sweepM.sh sweep $L, M_AUX=$CUR, M_R = the three rates around $LRM)"; fi
                  break ;;
      AUX_MOVE*)  MOVES=$(( MOVES + 1 )); CUR=${DEC#AUX_MOVE }
                  if [ $rep = 1 ]; then STATUS="AUX RATE NOT SETTLED after one repeat (would move again to $CUR): stop and report"; break; fi ;;
      *)          echo "ABORT: aux decision '$DEC'" | tee -a $OUT/provenance.txt; exit 5 ;;
    esac
  done
else
  runset "$R" $AUX eq
  STATUS="EQFLOP DONE (K_M $K)"
fi
# ---- replays (inside the provenance blocks, before the end block; their own timeout)
RDEAD=$(( $(date +%s) + ${M_RTALL:-30} * 60 )); NREP=0; NREPOK=0
while read -r RJ SD KD NAME; do
  [ -n "${RJ:-}" ] || continue
  NREP=$(( NREP + 1 ))
  if [ -e "$RDIR/$NAME.json" ] || [ -e "$RDIR/$NAME.log" ]; then
    echo "REPLAY SKIPPED $NAME: $RDIR/$NAME.* exists (never overwritten)" | tee -a $OUT/provenance.txt; continue; fi
  RL=$(( RDEAD - $(date +%s) ))
  if [ $RL -le 0 ]; then echo "REPLAY NOT RUN $NAME: replay-phase timeout" | tee -a $OUT/provenance.txt; continue; fi
  timeout ${RL}s shifter --image=$IMG python -u muon_replay.py "$RJ" "$SD" "$KD" "$RDIR/$NAME.json" > "$RDIR/$NAME.log" 2>&1; RC=$?
  if [ $RC -eq 0 ]; then NREPOK=$(( NREPOK + 1 )); echo "REPLAY $NAME: $(grep '^CLASS' $RDIR/$NAME.log)" | tee -a $OUT/provenance.txt
  else echo "REPLAY FAILED $NAME rc=$RC$( [ $RC -eq 124 ] && echo ' (replay-phase timeout)'); see $RDIR/$NAME.log" | tee -a $OUT/provenance.txt; fi
done <<< "$(summ diverged $OUT)"
echo "replays: $NREPOK of $NREP diverged runs replayed" | tee -a $OUT/provenance.txt
[ -z "${SMOKE:-}" ] && M_REPLAY_DIR=$RDIR summ report $([ $MODE = eqflop ] && echo eqflop || echo sweep) $OUT $REF $AF4 > $OUT/summary.txt 2>&1
{ echo "$STATUS"; echo "replays: $NREPOK of $NREP"; } > $OUT/completion.txt
END=$(prov)
{ echo "== END $(date -Is) (after the replays)"; echo "$END"
  if [ -z "${M_DEBUG:-}" ]; then echo "$RO [repro_ok.sh at start, restated after the replays; no bench commit since: see provcmp]"
  else echo "check_repro gate skipped (DEBUG RUN)"; fi; } >> $OUT/provenance.txt
{ echo "== RESULTS md5 (result jsons and logs of this invocation, its replays, the check_repro log; saved states: md5s in each run json)"
  md5sum $OUT/*.json $OUT/*.log $OUT/summary.txt $OUT/completion.txt 2>/dev/null
  NAMES=$(summ diverged $OUT | awk '{print $4}')
  for N in $NAMES; do md5sum $RDIR/$N.json $RDIR/$N.log 2>/dev/null; done
  [ -n "${REPRO_LOG:-}" ] && md5sum "$REPRO_LOG"; } >> $OUT/provenance.txt
provcmp >> $OUT/provenance.txt || { echo "PROVENANCE CHANGED during the run: the results are not traceable (see $OUT/provenance.txt)" | tee -a $OUT/provenance.txt; exit 4; }
if [ -z "${SMOKE:-}" ] && grep -q "REFERENCE MD5 MISMATCH" $OUT/summary.txt; then echo "F1c/AF4 reference changed: stop and explain"; exit 6; fi
[ $NREPOK -eq $NREP ] || { echo "SWEEPM: $(( NREP - NREPOK )) replay(s) did not complete; see provenance.txt"; exit 8; }
echo "SWEEPM OK ($MODE $L, K=$K): $STATUS"
exit 0
