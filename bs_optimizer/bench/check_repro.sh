#!/bin/bash -l
# check_repro.sh -- startup check (charter §9): the bench must reproduce a known number before a session's first GPU run.
# Published SOAP, CE, seed 5, rate 0.02, 600 steps: end/floor 1.3642 (knowledge F1b; deterministic, reproduced exactly).
# The comparison is an exact 4-decimal match ON PURPOSE: a last-digit change (another GPU type, nondeterministic kernels)
# reports FAIL and must be explained before work goes on.
set -o pipefail
cd ~/Pushforward_hardness/bs_optimizer/bench || { echo "REPRO ERROR: no bench directory"; exit 1; }
EXPECT=1.3642
LOGF=$SCRATCH/hn_logs/check_repro_$(date +%F_%H%M%S)_$(hostname).log
./runq.sh check_repro env YSEED=5 YLOSS=ce YARMS='[{"opt":"soap","lr0":0.02}]' \
    shifter --image=nersc/pytorch:26.01.01 python -u bso.py 600 > "$LOGF" 2>&1
RC=$?
if [ $RC -eq 75 ]; then echo "REPRO BUSY (run lock held; see $LOGF)"; exit 75; fi
if [ $RC -ne 0 ]; then echo "REPRO ERROR rc=$RC (see $LOGF)"; exit 1; fi
GOT=$(grep '^ARM' "$LOGF" | sed -n 's/.*end\/floor \([0-9.]*\).*/\1/p')
if [ "$GOT" = "$EXPECT" ]; then echo "REPRO OK ($GOT on $(hostname); log $LOGF)"
else echo "REPRO FAIL: expected $EXPECT, got '$GOT' (log $LOGF)"; exit 1; fi
