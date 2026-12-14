#!/bin/bash
# check_repro_b2.sh PROBLEM [pin] -- BENCH2 reproduction check per problem (contract rev 2 L28 (ii); rulings rev 2 #9; active W3,
# am2 N2; code audit BENCH2_code.md fix 1).  The repro line: published SOAP at rate 3e-3, seed 5, 30 steps (bench2.py, YK=30,
# held-out at step 30); its END held-out value (printed %.6f) is the repro value.  Two modes, never mixed:
#   PROBLEM pin : the PIN STEP (its own RUN line).  Refuses if the class already has a pin (pins are never overwritten).  Runs the
#                 fixed 30-step repro line once (no sweep, no tuning), writes the pin file with that END value (atomic hard link),
#                 prints "B2 REPRO PIN SET <problem> <class> <value> ..." and the pass marker "B2 PIN DONE <problem>".
#   PROBLEM     : the CHECK (standalone RUN line, and the first thing every sweep lane runs on its own GPU).  With no pin for the
#                 class: "REPRO NOT OK: no pin ...", exit 1, nothing is run (a check never pins).  Then, before running anything,
#                 the pin is tied to the pin step's own run (code audit P1): the pin line's log= file must exist as a regular file,
#                 its md5 must equal the line's log_md5=, its END held-out value must equal the pin value, the provenance.txt next
#                 to it must hold "B2 REPRO PIN SET <problem> <class> <value>", and class=/classmap= must match this run; any
#                 mismatch is "REPRO NOT OK: pin does not match its pin-step log (...)", exit 1.  The pin line and the pin file's
#                 md5 are printed ("B2 PIN LINE", "B2 PIN MD5") and written to provenance.  Then the repro line runs and prints
#                 "REPRO OK (... pin md5 ...)" if the value equals the pin to the printed digits, else "REPRO NOT OK: ..." (exit 1);
#                 pass marker "B2 REPRO PASS <problem>".
# Pin line: "<value> class= classmap= host= gpu_uuid= date= md5_bench2= log=<pin step's repro.log> log_md5=<its md5> label=self-pinned-first-measurement".
#   --class NAME: prints the device class of a GPU name under B2_CLASSMAP and exits (no side effects; for tests and audits).
# Device class (a parameter the active admin sets): B2_CLASSMAP=name (default): the full GPU name nvidia-smi reports for the
#   visible GPU (A100-PCIE-40GB and A100-SXM4-40GB are separate classes); B2_CLASSMAP=family: the name up to its first "-"
#   ("NVIDIA A100" for both).  The class is part of the pin file name, so a pin is only ever compared under the map that made it.
#   "cpu" is a class only under B2_DEBUG.
# Pins: $SCRATCH/hn_logs/bso_B2_repro_pins/<problem>_<class>.pin; runs: $SCRATCH/hn_logs/bso_B2_<problem>/repro/<date>_<host>_<pid>_*.
# B2_DEBUG=1: B2_OUT required (under $SCRATCH/hn_logs/dbg_b2_* or $SCRATCH/hn_logs/held/BENCH2/), pins go to $B2_OUT/pins,
#   B2_BENCH may name a staged bench directory; marked "DEBUG RUN, NOT ADMISSIBLE".  B2_DEBUG is refused when GATE or RUNQ_LOCK
#   is set (a gated run is never a debug run).
# YDEV defaults to cuda.  A TERM/INT to this script stops its repro run's whole process group.
set -u
# The swarm runner (node/swarm/run_task.py) stops a run with SIGKILL (its time limit; its own TERM/HUP), which runs no trap.
# So the kernel is asked to TERM this script when its parent dies, and every setsid child when this script dies.
if [ "${B2_PDEATH:-}" != "$$" ]; then export B2_PDEATH=$$; exec setpriv --pdeathsig TERM -- "$BASH" "$0" "$@"; fi
classof() {  # classof GPU_NAME -> class string under B2_CLASSMAP
  local n=$1
  case "${B2_CLASSMAP:-name}" in
    name) ;;
    family) n=${n%%-*} ;;
    *) echo "ABORT: B2_CLASSMAP must be name or family (got '${B2_CLASSMAP}')" >&2; return 2 ;;
  esac
  echo "$n" | tr -c 'A-Za-z0-9.\n-' '_'
}
if [ "${1:-}" = --class ]; then classof "${2:-}"; exit $?; fi
P=${1:-}; MODE=${2:-check}
case "$P" in cls|lm|dyn) ;; *) echo "usage: check_repro_b2.sh cls|lm|dyn [pin]  |  check_repro_b2.sh --class 'GPU NAME'"; exit 2;; esac
case "$MODE" in check|pin) ;; *) echo "usage: check_repro_b2.sh cls|lm|dyn [pin]"; exit 2;; esac
[ $# -le 2 ] || { echo "usage: check_repro_b2.sh cls|lm|dyn [pin]"; exit 2; }
BENCH=~/Pushforward_hardness/bs_optimizer/bench
IMG=nersc/pytorch:26.01.01
if [ -n "${B2_DEBUG:-}" ]; then
  [ -z "${GATE:-}${RUNQ_LOCK:-}" ] || { echo "ABORT: B2_DEBUG under GATE/RUNQ_LOCK (a gated run is never a debug run)"; exit 2; }
  case "${B2_OUT:-}" in $SCRATCH/hn_logs/dbg_b2_*|$SCRATCH/hn_logs/held/BENCH2/*) ;; *) echo "ABORT: B2_DEBUG needs B2_OUT under \$SCRATCH/hn_logs/dbg_b2_* or held/BENCH2/"; exit 2;; esac
  [ -n "${B2_BENCH:-}" ] && BENCH=$B2_BENCH
  PINDIR=$B2_OUT/pins; ROOT=$B2_OUT/repro
else
  [ -z "${B2_BENCH:-}${B2_OUT:-}" ] || { echo "ABORT: B2_BENCH and B2_OUT only with B2_DEBUG"; exit 2; }
  PINDIR=$SCRATCH/hn_logs/bso_B2_repro_pins; ROOT=$SCRATCH/hn_logs/bso_B2_$P/repro
fi
cd "$BENCH" || { echo "ABORT: no bench directory $BENCH"; exit 2; }
export YDEV=${YDEV:-cuda}
if [ "$YDEV" = cpu ]; then
  [ -n "${B2_DEBUG:-}" ] || { echo "ABORT: the cpu class exists only under B2_DEBUG (a CPU value is never a pin for the runs)"; exit 2; }
  CLASS=cpu; UUID=cpu
else
  if [[ "${CUDA_VISIBLE_DEVICES:-}" =~ ^[0-9,]+$ ]]; then NAME=$(nvidia-smi -i "$CUDA_VISIBLE_DEVICES" --query-gpu=name --format=csv,noheader 2>/dev/null | head -1)
  else NAME=$(nvidia-smi --query-gpu=name --format=csv,noheader 2>/dev/null | head -1); fi
  [ -n "$NAME" ] || { echo "REPRO NOT OK: no GPU name from nvidia-smi (YDEV=$YDEV)"; exit 1; }
  CLASS=$(classof "$NAME") || exit 2
  if [[ "${CUDA_VISIBLE_DEVICES:-}" =~ ^[0-9,]+$ ]]; then UUID=$(nvidia-smi -i "$CUDA_VISIBLE_DEVICES" --query-gpu=uuid --format=csv,noheader 2>/dev/null | head -1)
  else UUID=$(nvidia-smi --query-gpu=uuid --format=csv,noheader 2>/dev/null | head -1); fi
  UUID=${UUID:-unknown}
fi
PIN=$PINDIR/${P}_$CLASS.pin
if [ $MODE = check ] && [ ! -e "$PIN" ]; then
  echo "REPRO NOT OK: no pin for $P on $CLASS ($PIN; B2_CLASSMAP=${B2_CLASSMAP:-name}); a pin is set only by the pin step (check_repro_b2.sh $P pin)"; exit 1
fi
pinf() { sed -n "s/.* $1=\([^ ]*\).*/\1/p" <<< " $PL"; }
if [ $MODE = check ]; then     # code audit P1: the pin must match the pin step's own run, checked before anything runs
  PL=$(head -1 "$PIN"); PMD5=$(md5sum < "$PIN" | cut -c1-32); PV=${PL%% *}; PLOG=$(pinf log)
  echo "B2 PIN LINE $PL"; echo "B2 PIN MD5 $PMD5 ($PIN)"
  bad() { echo "REPRO NOT OK: pin does not match its pin-step log ($*; pin $PIN md5 $PMD5)"; exit 1; }
  [ "$(wc -l < "$PIN")" = 1 ] || bad "the pin file is not one line"
  [ "$(pinf class)" = "$CLASS" ] && [ "$(pinf classmap)" = "${B2_CLASSMAP:-name}" ] || bad "class/classmap $(pinf class)/$(pinf classmap) vs this run $CLASS/${B2_CLASSMAP:-name}"
  [ "$(pinf label)" = self-pinned-first-measurement ] || bad "no pin-step label"
  [ -n "$PLOG" ] && [ -f "$PLOG" ] && [ ! -L "$PLOG" ] || bad "pin-step log '$PLOG' missing or not a regular file"
  [ "$(md5sum < "$PLOG" | cut -c1-32)" = "$(pinf log_md5)" ] || bad "md5 of $PLOG is $(md5sum < "$PLOG" | cut -c1-32), the pin line says $(pinf log_md5)"
  LV=$(grep '^END ' "$PLOG" | sed -n 's/.* heldout=\([^ ]*\) .*/\1/p')
  [ "$(grep -c '^END ' "$PLOG")" = 1 ] && [ "$LV" = "$PV" ] || bad "END value in $PLOG is '$LV', the pin value is '$PV'"
  grep -qx "B2 REPRO PIN SET $P $CLASS $PV (pin step: self-pinned first measurement; the END value of this run; pin $PIN; log $PLOG)" "$(dirname "$PLOG")/provenance.txt" \
    || bad "no 'B2 REPRO PIN SET $P $CLASS $PV' line in $(dirname "$PLOG")/provenance.txt"
fi
if [ $MODE = pin ] && [ -e "$PIN" ]; then
  echo "B2 FAIL: a pin for $P on $CLASS exists ($PIN: $(head -1 "$PIN" | cut -d' ' -f1)); pins are never overwritten"; exit 2
fi
mkdir -p "$PINDIR" "$ROOT"
D=$(mktemp -d "$ROOT/$(date +%F_%H%M%S)_$(hostname)_$$_XXXX") || { echo "ABORT: cannot create a run directory under $ROOT"; exit 2; }
LOG=$D/repro.log
{ echo "host $(hostname) pid $$ start $(date -Is) problem $P mode $MODE class $CLASS (B2_CLASSMAP=${B2_CLASSMAP:-name}) YDEV $YDEV"
  [ -n "${B2_DEBUG:-}" ] && echo "DEBUG RUN, NOT ADMISSIBLE"
  echo "bench dir $(pwd)"; md5sum bench2.py check_repro_b2.sh
  [ $MODE = check ] && { echo "pin line: $PL"; echo "pin md5: $PMD5 ($PIN)"; }; } > $D/provenance.txt
CHILD=""
on_signal() {  # stop the repro run's whole process group, then exit
  if [ -n "$CHILD" ]; then
    kill -TERM -- -"$CHILD" 2>/dev/null
    for _ in 1 2 3 4 5 6 7 8 9 10; do kill -0 -- -"$CHILD" 2>/dev/null || break; sleep 1; done
    kill -KILL -- -"$CHILD" 2>/dev/null
  fi
  echo "B2 FAIL: check_repro_b2.sh $P $MODE stopped by a signal (process group ${CHILD:-none} sent TERM)" | tee -a $D/provenance.txt
  exit 143
}
trap on_signal TERM INT
env -u YK -u YEVAL -u YB -u YHO -u YT -u YSAVE -u M_AUX YPROB=$P YOPT=soap YLR=0.003 YSEED=5 YK=30 YEVAL=30 YOUT=$D/repro.json \
  setsid setpriv --pdeathsig TERM -- timeout 1800 shifter --image=$IMG python -u bench2.py > $LOG 2>&1 &
CHILD=$!; wait $CHILD; RC=$?; CHILD=""
GOT=$(grep '^END ' $LOG | sed -n 's/.* heldout=\([^ ]*\) .*/\1/p')
if [ $RC -ne 0 ] || [ -z "$GOT" ]; then echo "REPRO NOT OK: $P run rc=$RC, END value '$GOT' (log $LOG)"; exit 1; fi
if [ $MODE = pin ]; then
  T=$(mktemp "$PINDIR/.pin_XXXX")
  echo "$GOT class=$CLASS classmap=${B2_CLASSMAP:-name} host=$(hostname) gpu_uuid=$UUID date=$(date -Is) md5_bench2=$(md5sum < bench2.py | cut -c1-32) log=$LOG log_md5=$(md5sum < $LOG | cut -c1-32) label=self-pinned-first-measurement" > "$T"
  if ln "$T" "$PIN" 2>/dev/null; then
    rm -f "$T"
    echo "B2 REPRO PIN SET $P $CLASS $GOT (pin step: self-pinned first measurement; the END value of this run; pin $PIN; log $LOG)" | tee -a $D/provenance.txt
    echo "B2 PIN LINE $(cat "$PIN")" | tee -a $D/provenance.txt; echo "B2 PIN MD5 $(md5sum < "$PIN" | cut -c1-32) ($PIN)" | tee -a $D/provenance.txt
    echo "B2 PIN DONE $P"; exit 0
  fi
  rm -f "$T"; echo "B2 FAIL: a pin for $P on $CLASS appeared during this run ($PIN); not overwritten" | tee -a $D/provenance.txt; exit 2
fi
if [ "$PV" = "$GOT" ]; then
  echo "REPRO OK ($P $GOT on $CLASS gpu $UUID = pin $PIN md5 $PMD5, pin step log $PLOG; log $LOG)" | tee -a $D/provenance.txt
  echo "B2 REPRO PASS $P"; exit 0
fi
echo "REPRO NOT OK: $P on $CLASS got $GOT, pinned $PV ($PIN md5 $PMD5; log $LOG)" | tee -a $D/provenance.txt
exit 1
