#!/bin/bash -l
# check_repro.sh -- startup check (charter §9): the bench must reproduce a known number before a session's first GPU run.
# Published SOAP, CE, seed 5, rate 0.02, 600 steps: end/floor 1.3642 (knowledge F1b; deterministic, reproduced exactly).
# The comparison is an exact 4-decimal match ON PURPOSE: a last-digit change (another GPU type, nondeterministic kernels)
# reports FAIL and must be explained before work goes on.
# v5.1 (G1, 2026-11-30; code auditor 3, REPRO_FIXES.md):
#   - the log name is unique (mktemp, created exclusively; the unique part sits before "_<host>.log", so the wrappers' glob
#     check_repro_*_$(hostname).log still matches): two lanes starting in the same second no longer share a log;
#   - exactly one ARM line is required (two lines = REPRO ERROR);
#   - after a pass the last line is a trailer, read by repro_ok.sh:
#       REPRO_RESULT got= host= runq_pid= child= start= end= gpu= md5_bso= md5_soap= md5_yardstick_seq= md5_series=
#                    md5_runq= md5_check_repro= md5_gate_check= sha256=<sha256 of every log line above the trailer>
#   - the stdout line "REPRO OK (<got> on <host>; log <path>)" is unchanged (runner_v4.sh line 161 parses it).
set -o pipefail
cd ~/Pushforward_hardness/bs_optimizer/bench || { echo "REPRO ERROR: no bench directory"; exit 1; }
EXPECT=1.3642
H=$(hostname)
LOGF=$(mktemp --suffix="_$H.log" "$SCRATCH/hn_logs/check_repro_$(date +%F_%H%M%S)_$$_XXXX") \
  || { echo "REPRO ERROR: cannot create a unique log under $SCRATCH/hn_logs"; exit 1; }
SOAPF=$SCRATCH/swin_long24/code/optimizer/bench/third_party/soap/soap.py
T0=$(date +%s)
./runq.sh check_repro env YSEED=5 YLOSS=ce YARMS='[{"opt":"soap","lr0":0.02}]' \
    shifter --image=nersc/pytorch:26.01.01 python -u bso.py 600 >> "$LOGF" 2>&1 &
RQ=$!
wait $RQ; RC=$?
T1=$(date +%s)
if [ $RC -eq 75 ]; then echo "REPRO BUSY (run lock held; see $LOGF)"; exit 75; fi
if [ $RC -ne 0 ]; then echo "REPRO ERROR rc=$RC (see $LOGF)"; exit 1; fi
NARM=$(grep -c '^ARM' "$LOGF")
if [ "$NARM" != 1 ]; then echo "REPRO ERROR: $NARM ARM lines in $LOGF (exactly one expected)"; exit 1; fi
GOT=$(grep '^ARM' "$LOGF" | sed -n 's/.*end\/floor \([0-9.]*\).*/\1/p')
if [ "$GOT" != "$EXPECT" ]; then echo "REPRO FAIL: expected $EXPECT, got '$GOT' (log $LOGF)"; exit 1; fi
# runq.sh's own START line for this runq pid gives the child pid (runq.log is written by runq.sh)
CHILD=$(grep " START check_repro host=$H pid=$RQ child=" "$SCRATCH/hn_logs/runq.log" 2>/dev/null | tail -1 | sed -n 's/.* child=\([0-9]*\) .*/\1/p')
if [[ "${CUDA_VISIBLE_DEVICES:-}" =~ ^[0-9,]+$ ]]; then GPU=$(nvidia-smi -i "$CUDA_VISIBLE_DEVICES" --query-gpu=uuid --format=csv,noheader 2>/dev/null | paste -sd,)
else GPU=$(nvidia-smi --query-gpu=uuid --format=csv,noheader 2>/dev/null | paste -sd,); fi
m5() { md5sum < "$1" 2>/dev/null | cut -c1-32; }
SHA=$(sha256sum < "$LOGF" | cut -c1-64)
echo "REPRO_RESULT got=$GOT host=$H runq_pid=$RQ child=${CHILD:-none} start=$T0 end=$T1 gpu=${GPU:-none} md5_bso=$(m5 bso.py) md5_soap=$(m5 "$SOAPF") md5_yardstick_seq=$(m5 yardstick_seq.py) md5_series=$(m5 series.py) md5_runq=$(m5 runq.sh) md5_check_repro=$(m5 check_repro.sh) md5_gate_check=$(m5 gate_check.py) sha256=$SHA" >> "$LOGF"
echo "REPRO OK ($GOT on $H; log $LOGF)"
