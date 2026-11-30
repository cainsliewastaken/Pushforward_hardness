#!/bin/bash
# P6: published Muon (SingleDeviceMuonWithAuxAdam, unmodified) rate sweep, auxiliary-rate check and equal-flop runs, with full
# provenance and the deterministic replay of any diverged run (contract: active/inbox/2026-11-30_P6-muon-rev6.1.md, md5 eb7b0b3a…).
# Copied from sweepA3.sh (md5 f3d358da67938a136d7592381b814792, the version current when the contract was signed; AF3 ran 92f808d8…):
# same harness (bso.py), seeds 5 6 7, pool, held-out set, end/floor, repro gate, clean-tree check, per-process timeout and
# partial-run guard.  Differences: Muon arms; one loss per invocation (one lane per loss); the edge rule and the aux-rate check are
# decided by sweepM_summary.py (an md5-pinned script); saved states; the replays run inside the provenance blocks.
# AUXGRID mode added for P6 rev 7.1 (contract active/inbox/2026-11-30_P6-muon-rev7.1.md, md5 d4ff631f…; Decision: reuse rule,
# reproduction check, step A); the modes sweep, auxcheck and eqflop are unchanged.
# LRGRID and SETTLE modes added for P6 rev 7.1 steps B and C (same contract; Decision: steps B, C, Best, MF2 rule); the modes
# sweep, auxcheck, eqflop and auxgrid are unchanged.
# Usage: sweepM.sh MODE LOSS    MODE = sweep | auxcheck | eqflop | auxgrid | lrgrid | settle    LOSS = ce | mse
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
#   auxgrid  : K = 600, the aux Adam rate swept at the FIXED lr_M = M_LRM (required), 3 seeds, one process per (aux, seed) with one
#              arm (as auxcheck).  M_A (required): the NEW aux rates (space-separated; normalised with %g).  M_REUSE: the cited
#              cells, "DIR@MD5 ..." with MD5 = the md5 of DIR/summary.txt (default for the loss: the contract's reuse list,
#              bso_P6_muon/sweep_<L>@<md5> and bso_P6_muon/auxcheck_<L>@<md5>).  sweepM_summary.py reuse verifies every cited
#              directory (summary.txt md5 = the stated one; every result json's md5 = the one its own provenance.txt recorded) and
#              lists the cited cells (loss, lr_M = M_LRM, aux, seed, K = 600) in OUT/reuse.txt; a cited cell is never rerun
#              (an M_A rate already cited aborts).  Then the new rates run, and the edge rule over the aux rates (cited + new):
#              while the best mean is at an end, one more rate (x2 at the top, x1/2 at the bottom) at all 3 seeds, at most M_MAXEXT
#              (3) per side, else "BEST AUX RATE NOT LOCATED" (stop: no step B, no MF2).  Needs a passed reproduction check for the
#              loss (M_REPRO_OUT, default bso_P6_muon/auxgrid_repro_<L>; its completion.txt starts "REPRODUCTION PASS").
#              Default M_OUT bso_P6_muon/auxgrid_<L>.
#     M_REPRO=1 : the reproduction check of the AUXGRID path (contract: CE lr_M 0.02 aux 0.08 seed 5 -> 1.2187; MSE lr_M 0.02
#              aux 0.04 seed 5 -> 3.5741).  M_LRM and M_A must be that cell; it is rerun once (seed 5, K = 600) through the
#              same runset as the grid and must equal, at 4 decimals, both the cited cell and the contract's value; else
#              "REPRODUCTION FAILED" and exit 9 (the task stops: code fault, R-H7).  Default M_OUT bso_P6_muon/auxgrid_repro_<L>.
#     SMOKE=1 with auxgrid: the arm (M_LRM, first M_A rate), as the other modes' smoke; the reuse list is verified as well.
#              Default M_OUT bso_P6_muon/auxgrid_smoke_<L>.
#   lrgrid   : step B.  K = 600, lr_M over the contract's grid {0.005 0.01 0.02 0.04 0.08} (fixed; M_R refused) at the FIXED aux
#              rate M_AUX (required: step A's best aux rate), 3 seeds, one process per (lr_M, seed) with one arm.  M_STEPA
#              (required): step A's directory as DIR@MD5 (MD5 = md5 of DIR/summary.txt); it must be an auxgrid run of this loss
#              whose completion.txt starts "BEST AUX RATE <M_AUX> INSIDE the range".  Cited cells = M_REUSE (default: the
#              contract's reuse list, as auxgrid) plus M_STEPA, verified by sweepM_summary.py reuseaux (as reuse, on the aux
#              axis; a partly cited rate fails) and listed in OUT/reuse.txt.  A grid rate cited at all 3 seeds is reused, not
#              rerun (the contract: "lr_M 0.02 reused from A"); the others run.  Then the edge rule over lr_M (cited + new), as
#              rev 6.1: while the best mean is at an end, one more rate (x2 / x1/2) at 3 seeds, at most M_MAXEXT (3) per side,
#              else "BEST LR_M NOT LOCATED" (stop: no step C, no MF2).  Default M_OUT bso_P6_muon/lrgrid_<L>.
#   settle   : step C.  K = 600 at the pair (M_LRM = step B's best lr_M, M_AUX = step A's aux rate): aux x0.5 and x2 at lr_M =
#              M_LRM, 3 seeds; a cell cited at all 3 seeds is reused, not rerun; the base cell (M_LRM, M_AUX) must be cited.
#              M_STEPA, M_STEPB (required, DIR@MD5): step A's and step B's directories (B: an lrgrid run of this loss whose
#              completion.txt starts "BEST LR_M <M_LRM> INSIDE the range (aux <M_AUX>)").  Cited cells = M_REUSE (default as
#              auxgrid) plus M_STEPA and M_STEPB, verified by sweepM_summary.py reuse at lr_M = M_LRM.  Decision: sweepM_summary.py
#              aux (the auxcheck rule): settled iff neither is lower by more than 2 paired SE.  M_ROUND (required, 1 or 2):
#              round 1 cites no settle run; not settled -> "repeat A-C once from the new pair".  Round 2 (the one repeat) cites
#              exactly one settle run of this loss whose completion.txt starts "PAIR NOT SETTLED (round 1"; not settled ->
#              "RATES INTERACT; PAIR NOT SETTLED" (stop: no MF2; summary.txt carries the full grids).  Default M_OUT
#              bso_P6_muon/settle_<L>.
#     lrgrid and settle need the passed reproduction check of auxgrid made by this code (as step A; M_REPRO_OUT), except with
#              SMOKE=1 (the arm (first lr_M, M_AUX), as the other smokes; default M_OUT bso_P6_muon/<mode>_smoke_<L>).
#              The repeat of step A in round 2 is auxgrid with M_LRM = the new pair's lr_M, M_REUSE = every earlier P6 grid
#              directory, and a new M_OUT.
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
case "$MODE" in sweep|auxcheck|eqflop|auxgrid|lrgrid|settle) ;; *) echo "usage: sweepM.sh sweep|auxcheck|eqflop|auxgrid|lrgrid|settle ce|mse"; exit 2;; esac
case "$L" in ce|mse) ;; *) echo "usage: sweepM.sh sweep|auxcheck|eqflop|auxgrid|lrgrid|settle ce|mse"; exit 2;; esac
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
  auxgrid)  LRM=${M_LRM:?auxgrid needs M_LRM (the fixed lr_M)}; [ -n "${M_A:-}" ] || { echo "ABORT: auxgrid needs M_A (the new aux rates)"; exit 2; }
            [ -z "${M_AUX:-}" ] || { echo "ABORT: auxgrid takes M_A (the swept aux rates), not M_AUX"; exit 2; }
            [ -n "${SMOKE:-}" ] && [ -n "${M_REPRO:-}" ] && { echo "ABORT: SMOKE and M_REPRO together"; exit 2; }
            [ -n "${M_REPRO_OUT:-}" ] && [ -z "${M_DEBUG:-}" ] && { echo "ABORT: M_REPRO_OUT only with M_DEBUG"; exit 2; }
            A=$(shifter --image=$IMG python -c "
import sys
v = [float(x) for x in sys.argv[1:]]
assert v and all(x > 0 for x in v) and len(set(v)) == len(v), v
print(' '.join('%g' % x for x in v))" $M_A 2>/dev/null) || { echo "ABORT: M_A '$M_A' is not a list of distinct positive rates"; exit 2; }
            case "$LRM" in ''|*[!0-9.e-]*) echo "ABORT: M_LRM '$LRM' is not a rate"; exit 2;; esac
            R=$LRM; AUX=${A%% *}; K=600
            if [ $L = ce ]; then REUSE=${M_REUSE:-"$SCRATCH/hn_logs/bso_P6_muon/sweep_ce@b8b07ff239c398fff6d252e13386bd5b $SCRATCH/hn_logs/bso_P6_muon/auxcheck_ce@2dc728de497ff6fdcdea72022861e024"}
                            PIN_REPRO="0.02 0.08 5 1.2187"        # contract rev 7.1, Decision "Reproduction check" (RUNS.md P6_aux_ce, seed 5)
            else            REUSE=${M_REUSE:-"$SCRATCH/hn_logs/bso_P6_muon/sweep_mse@a3efecfaa2c936dba1b0a8aefc53404e $SCRATCH/hn_logs/bso_P6_muon/auxcheck_mse@90e7228070fea2e2679206a69a8ecddc"}
                            PIN_REPRO="0.02 0.04 5 3.5741"; fi    # contract rev 7.1, Decision "Reproduction check" (RUNS.md P6_aux_mse, seed 5)
            DIRS=$(for e in $REUSE; do printf '%s:' "${e%@*}"; done); DIRS=${DIRS%:}
            REPRO_OUT=${M_REPRO_OUT:-$SCRATCH/hn_logs/bso_P6_muon/auxgrid_repro_$L} ;;
  lrgrid|settle)   # steps B and C (contract rev 7.1, Decision): rates normalised with %g as auxgrid's M_A
            normr() { shifter --image=$IMG python -c "
import sys
v = [float(x) for x in sys.argv[1:]]
assert v and all(x > 0 for x in v) and len(set(v)) == len(v), v
print(' '.join('%g' % x for x in v))" "$@" 2>/dev/null; }
            [ -z "${M_A:-}${M_R:-}" ] || { echo "ABORT: $MODE takes neither M_A nor M_R (the grid is the contract's)"; exit 2; }
            [ -z "${M_REPRO:-}" ] || { echo "ABORT: M_REPRO is auxgrid's reproduction check, not $MODE's"; exit 2; }
            [ -n "${M_REPRO_OUT:-}" ] && [ -z "${M_DEBUG:-}" ] && { echo "ABORT: M_REPRO_OUT only with M_DEBUG"; exit 2; }
            [ -n "${M_AUX:-}" ] || { echo "ABORT: $MODE needs M_AUX (step A's best aux rate)"; exit 2; }
            AUX=$(normr $M_AUX) && [ "${AUX% *}" = "$AUX" ] || { echo "ABORT: M_AUX '$M_AUX' is not one positive rate"; exit 2; }
            STEPA=${M_STEPA:-}; STEPB=${M_STEPB:-}
            case "$STEPA" in *@[0-9a-f]*) ;; *) echo "ABORT: $MODE needs M_STEPA=<step A's directory>@<md5 of its summary.txt>"; exit 2;; esac
            if [ $MODE = lrgrid ]; then
              [ -z "${M_LRM:-}${M_STEPB:-}${M_ROUND:-}" ] || { echo "ABORT: lrgrid takes M_AUX, M_STEPA, M_REUSE (no M_LRM, M_STEPB, M_ROUND)"; exit 2; }
              R=$(normr 0.005 0.01 0.02 0.04 0.08); STEPS=$STEPA         # the contract's lr_M grid (rev 7.1 step B)
            else
              [ -n "${M_LRM:-}" ] || { echo "ABORT: settle needs M_LRM (step B's best lr_M)"; exit 2; }
              LRM=$(normr $M_LRM) && [ "${LRM% *}" = "$LRM" ] || { echo "ABORT: M_LRM '$M_LRM' is not one positive rate"; exit 2; }
              case "$STEPB" in *@[0-9a-f]*) ;; *) echo "ABORT: settle needs M_STEPB=<step B's directory>@<md5 of its summary.txt>"; exit 2;; esac
              case "${M_ROUND:-}" in 1|2) ROUND=$M_ROUND ;; *) echo "ABORT: settle needs M_ROUND=1 or 2 (2 = the one repeat of A-C)"; exit 2;; esac
              R=$LRM; STEPS="$STEPA $STEPB"
            fi
            if [ $L = ce ]; then BREUSE=${M_REUSE:-"$SCRATCH/hn_logs/bso_P6_muon/sweep_ce@b8b07ff239c398fff6d252e13386bd5b $SCRATCH/hn_logs/bso_P6_muon/auxcheck_ce@2dc728de497ff6fdcdea72022861e024"}
            else            BREUSE=${M_REUSE:-"$SCRATCH/hn_logs/bso_P6_muon/sweep_mse@a3efecfaa2c936dba1b0a8aefc53404e $SCRATCH/hn_logs/bso_P6_muon/auxcheck_mse@90e7228070fea2e2679206a69a8ecddc"}; fi
            for e in $STEPS; do case " $BREUSE " in *" ${e%@*}@"*) echo "ABORT: ${e%@*} is both in M_REUSE and a step directory (list it once)"; exit 2;; esac; done
            [ "${STEPA%@*}" != "${STEPB%@*}" ] || { echo "ABORT: M_STEPA and M_STEPB name the same directory"; exit 2; }
            REUSE="$BREUSE $STEPS"
            DIRS=$(for e in $REUSE; do printf '%s:' "${e%@*}"; done); DIRS=${DIRS%:}
            REPRO_OUT=${M_REPRO_OUT:-$SCRATCH/hn_logs/bso_P6_muon/auxgrid_repro_$L}; K=600 ;;
esac
[ -n "${SMOKE:-}" ] && K=${M_K:-20}
if [ -n "${M_DEBUG:-}" ] && [ -n "${M_K:-}" ]; then K=$M_K; fi     # debug only (a CPU smoke of the wrapper)
case "$K" in ''|*[!0-9]*) echo "ABORT: K not computed ('$K')"; exit 2;; esac
if [ $MODE = auxgrid ] && [ -z "${SMOKE:-}" ] && [ "$K" != 600 ]; then   # cited cells are K = 600: mixed cells must be too
  echo "ABORT: auxgrid grid and reproduction cells run K = 600 (the cited cells' K); got K = $K"; exit 2; fi
if { [ $MODE = lrgrid ] || [ $MODE = settle ]; } && [ -z "${SMOKE:-}" ] && [ "$K" != 600 ]; then   # mixed with cited K = 600 cells
  echo "ABORT: $MODE cells run K = 600 (the cited cells' K); got K = $K"; exit 2; fi
DEFTAG=${MODE}_$L
if [ $MODE = auxgrid ]; then
  if [ -n "${SMOKE:-}" ]; then DEFTAG=auxgrid_smoke_$L; elif [ -n "${M_REPRO:-}" ]; then DEFTAG=auxgrid_repro_$L; fi
fi
if { [ $MODE = lrgrid ] || [ $MODE = settle ]; } && [ -n "${SMOKE:-}" ]; then DEFTAG=${MODE}_smoke_$L; fi
OUT=${M_OUT:-$SCRATCH/hn_logs/bso_P6_muon/$DEFTAG}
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
  [ $MODE = auxgrid ] && echo "auxgrid: lr_M fixed at $LRM; new aux rates {$A}$( [ -n "${SMOKE:-}" ] && echo " (smoke: first only)"); cited cells (verified below, reuse.txt): $REUSE; reproduction cell (lr_M aux seed value): $PIN_REPRO$( [ -n "${M_REPRO:-}" ] && echo " (THIS RUN is the reproduction check)" || echo "; passed check required from $REPRO_OUT (grid only)"); edge rule over aux: x2 high / x1/2 low, at most $MAXEXT per side"
  [ $MODE = lrgrid ] && echo "lrgrid (step B): lr_M grid {$R} at the fixed aux $AUX$( [ -n "${SMOKE:-}" ] && echo " (smoke: first only)"); step A: $STEPA; cited cells (verified below, reuse.txt): $REUSE; passed reproduction check required from $REPRO_OUT (not for SMOKE); edge rule over lr_M: x2 high / x1/2 low, at most $MAXEXT per side"
  [ $MODE = settle ] && echo "settle (step C, round $ROUND): aux x0.5 and x2 at the pair (lr_M $LRM, aux $AUX)$( [ -n "${SMOKE:-}" ] && echo " (smoke: the pair only)"); step A: $STEPA; step B: $STEPB; cited cells (verified below, reuse.txt): $REUSE; passed reproduction check required from $REPRO_OUT (not for SMOKE); settled iff neither is lower by more than 2 paired SE (sweepM_summary.py aux)"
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
if [ $MODE = auxgrid ]; then    # cited cells: verified by md5 and listed, never rerun (contract rev 7.1, Decision "Reuse rule")
  shifter --image=$IMG python sweepM_summary.py reuse $L $LRM 600 $REUSE > $OUT/reuse.txt 2>&1 || {
    echo "ABORT: the reuse list did not verify (see $OUT/reuse.txt)" | tee -a $OUT/provenance.txt; cat $OUT/reuse.txt >> $OUT/provenance.txt; exit 3; }
  { echo "== REUSE (cited cells, sweepM_summary.py reuse)"; cat $OUT/reuse.txt; } >> $OUT/provenance.txt
  CITED=$(sed -n 's/^CITED_AUX //p' $OUT/reuse.txt)
  for a in $A; do
    if shifter --image=$IMG python sweepM_summary.py has "$DIRS" $L $LRM $a; then
      if [ -z "${M_REPRO:-}" ]; then echo "ABORT: aux $a at lr_M $LRM is a cited cell (never rerun; reuse rule)" | tee -a $OUT/provenance.txt; exit 3; fi
    elif [ -n "${M_REPRO:-}" ]; then echo "ABORT: the reproduction cell (lr_M $LRM, aux $a) is not among the cited cells" | tee -a $OUT/provenance.txt; exit 3
    fi
  done
  if [ -n "${M_REPRO:-}" ]; then
    read -r PLRM PAUX PSEED PVAL <<< "$PIN_REPRO"
    shifter --image=$IMG python -c "import sys; a = sys.argv[1:]; sys.exit(0 if (float(a[0]), a[1]) == (float(a[2]), a[3]) else 1)" $LRM "$A" $PLRM $PAUX \
      || { echo "ABORT: M_REPRO needs M_LRM=$PLRM M_A=$PAUX (the contract's reproduction cell for $L); got M_LRM=$LRM M_A='$A'" | tee -a $OUT/provenance.txt; exit 3; }
  elif [ -z "${SMOKE:-}" ]; then
    RP=$(head -1 "$REPRO_OUT/completion.txt" 2>/dev/null)
    case "$RP" in "REPRODUCTION PASS"*) echo "reproduction check: $RP ($REPRO_OUT/completion.txt md5 $(md5sum < $REPRO_OUT/completion.txt | cut -d' ' -f1))" >> $OUT/provenance.txt ;;
      *) echo "ABORT: no passed reproduction check for $L in $REPRO_OUT (got '$RP'); run M_REPRO=1 first (contract: scored before step A)" | tee -a $OUT/provenance.txt; exit 3 ;; esac
    for f in sweepM.sh sweepM_summary.py bso.py; do    # the check must have run this code (its START block's md5s)
      W=$(md5sum $f | cut -d' ' -f1); G=$(grep -m1 "^[0-9a-f]\{32\}  $f\$" $REPRO_OUT/provenance.txt | cut -d' ' -f1)
      [ "$W" = "$G" ] || { echo "ABORT: the reproduction check in $REPRO_OUT ran $f $G, this run has $W" | tee -a $OUT/provenance.txt; exit 3; }
    done
  fi
fi
if [ $MODE = lrgrid ] || [ $MODE = settle ]; then   # steps B, C: cited cells verified by md5 and listed (never rerun); step records checked
  abort3() { echo "ABORT: $*" | tee -a $OUT/provenance.txt; exit 3; }
  if [ $MODE = lrgrid ]; then shifter --image=$IMG python sweepM_summary.py reuseaux $L $AUX 600 $REUSE > $OUT/reuse.txt 2>&1
  else shifter --image=$IMG python sweepM_summary.py reuse $L $LRM 600 $REUSE > $OUT/reuse.txt 2>&1; fi || {
    echo "ABORT: the reuse list did not verify (see $OUT/reuse.txt)" | tee -a $OUT/provenance.txt; cat $OUT/reuse.txt >> $OUT/provenance.txt; exit 3; }
  { echo "== REUSE (cited cells, sweepM_summary.py $( [ $MODE = lrgrid ] && echo reuseaux || echo reuse))"; cat $OUT/reuse.txt; } >> $OUT/provenance.txt
  ncited() {  # ncited LRM AUX: the number of seeds (0-3) at which the cell is cited; a lookup error (a cell found twice) aborts
    local n; n=$(summ nseeds "$DIRS" $L $1 $2 2>&1) && { echo "$n"; return 0; }
    echo "ABORT: cited-cell lookup (lr_M $1, aux $2): $n" | tee -a $OUT/provenance.txt >&2; return 1; }
  stepok() {  # stepok DIR MODE PREFIX: DIR is a finished MODE run of this loss (not DEBUG, unless this run is) whose completion starts PREFIX
    local p c; p=$(head -1 "$1/provenance.txt" 2>/dev/null); c=$(head -1 "$1/completion.txt" 2>/dev/null)
    case "$p" in *" mode $2 loss $L "*) ;; *) echo "$1 is not a $2 run of $L (provenance: '$p')"; return 1;; esac
    if [ -z "${M_DEBUG:-}" ] && grep -q '^DEBUG RUN' "$1/provenance.txt"; then echo "$1 is a DEBUG run (not admissible)"; return 1; fi
    case "$c" in "$3"*) echo "$2 record $1: $c (completion.txt md5 $(md5sum < "$1/completion.txt" | cut -d' ' -f1))";;
      *) echo "$1/completion.txt does not start with '$3' (got '$c')"; return 1;; esac
  }
  G=$(stepok "${STEPA%@*}" auxgrid "BEST AUX RATE $AUX INSIDE the range (lr_M ") || abort3 "step A: $G"
  echo "step A: $G" >> $OUT/provenance.txt
  if [ $MODE = settle ]; then
    G=$(stepok "${STEPB%@*}" lrgrid "BEST LR_M $LRM INSIDE the range (aux $AUX)") || abort3 "step B: $G"
    echo "step B: $G" >> $OUT/provenance.txt
    NS=0; SR=""     # earlier settle runs among the cited directories: none in round 1; exactly one, not settled, in round 2
    for e in $BREUSE; do case "$(head -1 "${e%@*}/provenance.txt" 2>/dev/null)" in
      *" mode settle loss $L "*) NS=$(( NS + 1 )); SR="${e%@*}: $(head -1 "${e%@*}/completion.txt" 2>/dev/null)";; esac; done
    if [ $ROUND = 1 ]; then [ $NS = 0 ] || abort3 "M_ROUND=1 but a settle run is cited ($SR)"
    else [ $NS = 1 ] && case "${SR#*: }" in "PAIR NOT SETTLED (round 1"*) true;; *) false;; esac \
      || abort3 "M_ROUND=2 needs exactly one cited settle run whose completion starts 'PAIR NOT SETTLED (round 1' (found $NS: '$SR')"
      echo "round 2 (the one repeat of A-C) after: $SR" >> $OUT/provenance.txt; fi
  fi
  if [ -z "${SMOKE:-}" ]; then    # the passed reproduction check of auxgrid, made by this code (as step A)
    RP=$(head -1 "$REPRO_OUT/completion.txt" 2>/dev/null)
    case "$RP" in "REPRODUCTION PASS"*) echo "reproduction check: $RP ($REPRO_OUT/completion.txt md5 $(md5sum < $REPRO_OUT/completion.txt | cut -d' ' -f1))" >> $OUT/provenance.txt ;;
      *) abort3 "no passed reproduction check for $L in $REPRO_OUT (got '$RP'); run auxgrid with M_REPRO=1 on this code first" ;; esac
    for f in sweepM.sh sweepM_summary.py bso.py; do
      W=$(md5sum $f | cut -d' ' -f1); G=$(grep -m1 "^[0-9a-f]\{32\}  $f\$" $REPRO_OUT/provenance.txt | cut -d' ' -f1)
      [ "$W" = "$G" ] || abort3 "the reproduction check in $REPRO_OUT ran $f $G, this run has $W"
    done
  fi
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
runset() {  # runset "RATES" AUX TAG [SEEDS] : the rates at this aux rate, seeds 5 6 7 (one process per seed), completion-checked
  local S n; n=$(echo $1 | wc -w)                                    # SEEDS: only the auxgrid reproduction check passes "5"
  for S in ${4:-5 6 7}; do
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
elif [ $MODE = auxgrid ] && [ -n "${M_REPRO:-}" ]; then     # the reproduction check: one cell, seed 5, the grid's own runset
  runset "$LRM" $A repro 5
  echo "$(date -Is) reproduction check: rerun of the cited cell (lr_M $LRM, aux $A, seed 5, K $K)" >> $OUT/decisions.txt
  shifter --image=$IMG python sweepM_summary.py repro $OUT/${L}_s5_repro.json "$DIRS" $L $LRM $A 5 $PVAL > $OUT/repro_check.txt 2>&1; RPC=$?
  STATUS=$(grep -m1 '^REPRODUCTION ' $OUT/repro_check.txt); [ -n "$STATUS" ] || STATUS="REPRODUCTION FAILED (no verdict; rc $RPC; see repro_check.txt)"
  [ $RPC -eq 0 ] && [ "${STATUS#REPRODUCTION PASS}" != "$STATUS" ] || REPFAIL=1
  echo "$(date -Is) $STATUS" >> $OUT/decisions.txt
elif [ $MODE = auxgrid ]; then     # step A: the new aux rates at the fixed lr_M, then the edge rule over cited + new aux rates
  echo "$A" > $OUT/grid_aux_$L.txt
  for a in $A; do runset "$LRM" $a a$a; done
  GRID="$CITED $A"
  for it in $(seq 1 $(( 2 * MAXEXT + 1 ))); do
    DEC=$(summ auxedge "$OUT:$DIRS" $L $LRM "$GRID" $MAXEXT); echo "$(date -Is) aux edge (lr_M $LRM, first grid {$GRID}): $DEC" >> $OUT/decisions.txt
    case "$DEC" in
      INSIDE*)       STATUS="BEST AUX RATE ${DEC#INSIDE } INSIDE the range (lr_M $LRM): next is step B, the lr_M re-sweep at aux ${DEC#INSIDE }"; break ;;
      NOT_LOCATED*)  STATUS="BEST AUX RATE NOT LOCATED (${DEC#NOT_LOCATED }; lr_M $LRM): stop and report (no step B, no MF2)"; break ;;
      EXTEND*)       read -r _ SIDE NEWA <<< "$DEC"
                     if summ has "$DIRS" $L $LRM $NEWA; then echo "ABORT: extension aux $NEWA is a cited cell" | tee -a $OUT/provenance.txt; exit 5; fi
                     runset "$LRM" $NEWA x$it ;;
      *)             echo "ABORT: aux edge decision '$DEC'" | tee -a $OUT/provenance.txt; exit 5 ;;
    esac
  done
  [ -n "$STATUS" ] || { echo "ABORT: aux edge rule did not terminate" | tee -a $OUT/provenance.txt; exit 5; }
elif [ $MODE = lrgrid ]; then     # step B: lr_M over the contract's grid at the fixed aux rate; cited cells reused, then the edge rule
  echo "$R" > $OUT/grid_lr_$L.txt
  for r in $R; do
    n=$(ncited $r $AUX) || exit 5
    case "$n" in
      3) echo "$(date -Is) lr_M $r aux $AUX: cited at 3 seeds, reused (not rerun; reuse rule)" >> $OUT/decisions.txt ;;
      0) runset "$r" $AUX l$r ;;
      *) echo "ABORT: lr_M $r aux $AUX is cited at $n of 3 seeds (a partly cited cell is neither reused nor rerun)" | tee -a $OUT/provenance.txt; exit 5 ;;
    esac
  done
  GRID=$R; for c in $(sed -n 's/^CITED_LR //p' $OUT/reuse.txt); do case " $GRID " in *" $c "*) ;; *) GRID="$GRID $c" ;; esac; done   # first grid: contract grid + cited
  for it in $(seq 1 $(( 2 * MAXEXT + 1 ))); do
    DEC=$(summ lredge "$OUT:$DIRS" $L $AUX "$GRID" $MAXEXT); echo "$(date -Is) lr_M edge (aux $AUX, first grid {$GRID}): $DEC" >> $OUT/decisions.txt
    case "$DEC" in
      INSIDE*)       STATUS="BEST LR_M ${DEC#INSIDE } INSIDE the range (aux $AUX): next is step C, the check at the pair (lr_M ${DEC#INSIDE }, aux $AUX)"; break ;;
      NOT_LOCATED*)  STATUS="BEST LR_M NOT LOCATED (${DEC#NOT_LOCATED }; aux $AUX): stop and report (no step C, no MF2)"; break ;;
      EXTEND*)       read -r _ SIDE NEWR <<< "$DEC"
                     n=$(ncited $NEWR $AUX) || exit 5
                     [ "$n" = 0 ] || { echo "ABORT: extension lr_M $NEWR is a cited cell ($n seeds)" | tee -a $OUT/provenance.txt; exit 5; }
                     runset "$NEWR" $AUX x$it ;;
      *)             echo "ABORT: lr_M edge decision '$DEC'" | tee -a $OUT/provenance.txt; exit 5 ;;
    esac
  done
  [ -n "$STATUS" ] || { echo "ABORT: lr_M edge rule did not terminate" | tee -a $OUT/provenance.txt; exit 5; }
elif [ $MODE = settle ]; then     # step C: aux x0.5 and x2 at the pair; cited cells reused; the decision is the auxcheck rule
  n=$(ncited $LRM $AUX) || exit 5
  [ "$n" = 3 ] || { echo "ABORT: the pair's cell (lr_M $LRM, aux $AUX) is cited at $n of 3 seeds; it must be (step B's)" | tee -a $OUT/provenance.txt; exit 5; }
  for F in 0.5 2; do
    A2=$(shifter --image=$IMG python -c "print('%g' % ($AUX * $F))")
    n=$(ncited $LRM $A2) || exit 5
    case "$n" in
      3) echo "$(date -Is) lr_M $LRM aux $A2 (x$F): cited at 3 seeds, reused (not rerun; reuse rule)" >> $OUT/decisions.txt ;;
      0) runset "$LRM" $A2 c$F ;;
      *) echo "ABORT: lr_M $LRM aux $A2 is cited at $n of 3 seeds (a partly cited cell is neither reused nor rerun)" | tee -a $OUT/provenance.txt; exit 5 ;;
    esac
  done
  for F in 0.5 1 2; do    # after the runs: each of the three cells exactly once, at 3 seeds, among new + cited
    A2=$(shifter --image=$IMG python -c "print('%g' % ($AUX * $F))")
    n=$(summ nseeds "$OUT:$DIRS" $L $LRM $A2 2>&1)
    [ "$n" = 3 ] || { echo "ABORT: cell (lr_M $LRM, aux $A2) after the runs: '$n'" | tee -a $OUT/provenance.txt; exit 5; }
  done
  DEC=$(summ aux "$OUT:$DIRS" $L $LRM $AUX 2>>$OUT/decisions.txt); echo "$(date -Is) settle check round $ROUND at (lr_M $LRM, aux $AUX): $DEC" >> $OUT/decisions.txt
  case "$DEC" in
    AUX_KEEP)   STATUS="PAIR SETTLED (lr_M $LRM, aux $AUX; round $ROUND): neither aux x0.5 nor x2 is lower by more than 2 paired SE; MF2 at this pair needs its own eqflop RUN lines" ;;
    AUX_MOVE*)  if [ $ROUND = 1 ]; then STATUS="PAIR NOT SETTLED (round 1; aux ${DEC#AUX_MOVE } is lower by more than 2 paired SE at lr_M $LRM): repeat A-C once from the pair (lr_M $LRM, aux ${DEC#AUX_MOVE })"
                else STATUS="RATES INTERACT; PAIR NOT SETTLED (round 2; aux ${DEC#AUX_MOVE } is lower by more than 2 paired SE at lr_M $LRM): stop and report with the full grids (no MF2)"; fi ;;
    *)          echo "ABORT: settle decision '$DEC'" | tee -a $OUT/provenance.txt; exit 5 ;;
  esac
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
if [ $MODE = lrgrid ] && [ -z "${SMOKE:-}" ]; then M_REPLAY_DIR=$RDIR summ lrreport "$OUT:$DIRS" $OUT $L $AUX $REF > $OUT/summary.txt 2>&1
elif [ $MODE = settle ] && [ -z "${SMOKE:-}" ]; then
  { M_REPLAY_DIR=$RDIR summ setreport "$OUT:$DIRS" $OUT $L $LRM $AUX $REF; echo "== decision (sweepM_summary.py aux, round $ROUND): $DEC"
    grep '^# aux ' $OUT/decisions.txt; echo "$STATUS"; } > $OUT/summary.txt 2>&1
elif [ $MODE = lrgrid ] || [ $MODE = settle ]; then :
elif [ $MODE != auxgrid ]; then
[ -z "${SMOKE:-}" ] && M_REPLAY_DIR=$RDIR summ report $([ $MODE = eqflop ] && echo eqflop || echo sweep) $OUT $REF $AF4 > $OUT/summary.txt 2>&1
elif [ -n "${M_REPRO:-}" ]; then cp $OUT/repro_check.txt $OUT/summary.txt
elif [ -z "${SMOKE:-}" ]; then M_REPLAY_DIR=$RDIR summ agreport "$OUT:$DIRS" $OUT $L $LRM $REF > $OUT/summary.txt 2>&1; fi
{ echo "$STATUS"; echo "replays: $NREPOK of $NREP"; } > $OUT/completion.txt
END=$(prov)
{ echo "== END $(date -Is) (after the replays)"; echo "$END"
  if [ -z "${M_DEBUG:-}" ]; then echo "$RO [repro_ok.sh at start, restated after the replays; no bench commit since: see provcmp]"
  else echo "check_repro gate skipped (DEBUG RUN)"; fi; } >> $OUT/provenance.txt
{ echo "== RESULTS md5 (result jsons and logs of this invocation, its replays, the check_repro log; saved states: md5s in each run json)"
  md5sum $OUT/*.json $OUT/*.log $OUT/summary.txt $OUT/completion.txt 2>/dev/null
  [ $MODE = auxgrid ] && md5sum $OUT/reuse.txt $OUT/repro_check.txt 2>/dev/null
  { [ $MODE = lrgrid ] || [ $MODE = settle ]; } && md5sum $OUT/reuse.txt 2>/dev/null
  NAMES=$(summ diverged $OUT | awk '{print $4}')
  for N in $NAMES; do md5sum $RDIR/$N.json $RDIR/$N.log 2>/dev/null; done
  [ -n "${REPRO_LOG:-}" ] && md5sum "$REPRO_LOG"; } >> $OUT/provenance.txt
provcmp >> $OUT/provenance.txt || { echo "PROVENANCE CHANGED during the run: the results are not traceable (see $OUT/provenance.txt)" | tee -a $OUT/provenance.txt; exit 4; }
if [ -z "${SMOKE:-}" ] && grep -q "REFERENCE MD5 MISMATCH" $OUT/summary.txt; then echo "F1c/AF4 reference changed: stop and explain"; exit 6; fi
[ $NREPOK -eq $NREP ] || { echo "SWEEPM: $(( NREP - NREPOK )) replay(s) did not complete; see provenance.txt"; exit 8; }
[ -n "${REPFAIL:-}" ] && { echo "SWEEPM: $STATUS: the task stops (code fault, R-H7; contract rev 7.1)"; exit 9; }
echo "SWEEPM OK ($MODE $L, K=$K): $STATUS"
exit 0
