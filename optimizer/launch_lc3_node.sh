#!/bin/bash
# RKHS_FIBER.md 10.5 (2026-10-20): the drive test under the exact kernel step on one interactive GPU node, one arm per GPU, 100 drive cycles
# + 20 fit-only cooldown cycles each, scored every cycle on the fixed set. Arms: control; one-EMA drive (beta 0.7); two-EMA drive
# (beta_err 0.5, beta_lift 0.95); one-EMA drive with beta 0.95. T = 0.02, unmodified drive, 64-pair probes. The script releases the node itself.
# Usage: ACCOUNT=m5326 ./launch_lc3_node.sh   (needs the user's explicit yes for the allocation: account, 1 node, 4 GPUs, interactive, time limit)
R=$SCRATCH/kx_tests/lc3node; mkdir -p $R; ACCOUNT=${ACCOUNT:?set ACCOUNT}; TL=${TL:-03:15:00}; NC=${NC:-100}; NCOOL=${NCOOL:-20}
salloc --no-shell -A $ACCOUNT -C gpu -q interactive -N 1 -G 4 -t $TL --image=nersc/pytorch:26.01.01 -J lc3node > $R/salloc.log 2>&1
J=$(grep -o "Granted job allocation [0-9]*" $R/salloc.log | awk '{print $4}')
if [ -z "$J" ]; then echo "exit=no_allocation" > $R/all.done; exit 1; fi
echo $J > $R/JOBID; cd ~/Pushforward_hardness/optimizer; git log -1 --format=%h > $R/COMMIT
run() {  # name gpu env...
  local n=$1 g=$2; shift 2
  srun --jobid=$J --overlap -N 1 -n 1 --gpus=4 env CUDA_VISIBLE_DEVICES=$g SEED=4 CK=soap:24000 NC=$NC NCOOL=$NCOOL OUT=$R/$n.json "$@" shifter --image=nersc/pytorch:26.01.01 \
    python -u lift_compound3.py > $R/$n.log 2>&1
  echo "$n exit=$? $(date '+%T')" >> $R/status
}
run ctrl 0 LIFT=0 &
run u002 1 LIFT=1 FILT=0 T=0.02 &
run e2   2 LIFT=1 FILT=0 T=0.02 EMA2=1 BETA_ERR=0.5 BETA_LIFT=0.95 &
run b095 3 LIFT=1 FILT=0 T=0.02 BETA=0.95 &
wait
echo "done $(date '+%F %T')" > $R/all.done
scancel $J
