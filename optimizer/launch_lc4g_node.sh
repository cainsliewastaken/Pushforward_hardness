#!/bin/bash
# RKHS_FIBER.md 10.7 (2026-10-20): the LOSS-BUDGETED floor drive on one interactive GPU node, one arm per GPU: control and v* gated by EPS = 0.5
# (nudge cap 0.05) at SOAP 24k and at SOAP 18k, 20 drive cycles + 6 fit-only cooldown cycles, fixed-set scoring every cycle.
# NOT yet approved. Planned: m5326, 1 node, 4 GPUs, interactive, 45 min (~30 min of work). The script releases the node itself.
R=$SCRATCH/kx_tests/lc4gnode; mkdir -p $R; ACCOUNT=${ACCOUNT:?set ACCOUNT}; TL=${TL:-00:45:00}
salloc --no-shell -A $ACCOUNT -C gpu -q interactive -N 1 -G 4 -t $TL --image=nersc/pytorch:26.01.01 -J lc4gnode > $R/salloc.log 2>&1
J=$(grep -o "Granted job allocation [0-9]*" $R/salloc.log | awk '{print $4}')
if [ -z "$J" ]; then echo "exit=no_allocation" > $R/all.done; exit 1; fi
echo $J > $R/JOBID; cd ~/Pushforward_hardness/optimizer; git log -1 --format=%h > $R/COMMIT
run() {  # name gpu env...
  local n=$1 g=$2; shift 2
  srun --jobid=$J --overlap -N 1 -n 1 --gpus=4 env CUDA_VISIBLE_DEVICES=$g SEED=4 NC=20 NCOOL=6 ML=5 MSP=48 PASSES=2 T=0.05 OUT=$R/$n.json "$@" shifter --image=nersc/pytorch:26.01.01 \
    python -u lift_compound4.py > $R/$n.log 2>&1
  echo "$n exit=$? $(date '+%T')" >> $R/status
}
run ctrl24 0 CK=soap:24000 LIFT=0 &
run g24    1 CK=soap:24000 LIFT=1 EPS=0.5 &
run ctrl18 2 CK=soap:18000 LIFT=0 &
run g18    3 CK=soap:18000 LIFT=1 EPS=0.5 &
wait
echo "done $(date '+%F %T')" > $R/all.done
scancel $J
