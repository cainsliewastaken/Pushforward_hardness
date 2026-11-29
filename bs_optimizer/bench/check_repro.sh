#!/bin/bash -l
# check_repro.sh -- startup check (charter §9): the bench must reproduce a known number before any new run.
# Published SOAP, CE, seed 5, rate 0.02, 600 steps: end/floor 1.3642 (knowledge F1b; deterministic, reproduced exactly).
cd ~/Pushforward_hardness/bs_optimizer/bench
EXPECT=1.3642
OUT=$(./runq.sh check_repro env YSEED=5 YLOSS=ce YARMS='[{"opt":"soap","lr0":0.02}]' \
      shifter --image=nersc/pytorch:26.01.01 python -u bso.py 600 2>&1 | grep '^ARM')
GOT=$(echo "$OUT" | sed -n 's/.*end\/floor \([0-9.]*\).*/\1/p')
if [ "$GOT" = "$EXPECT" ]; then echo "REPRO OK ($GOT on $(hostname))"; else echo "REPRO FAIL: expected $EXPECT, got '${GOT}' ($OUT)"; exit 1; fi
