#!/bin/bash
# RKHS_FIBER.md 10.8 (2026-10-20): gradient descent on the loss with lift steps during the held-learning-rate phase, then the decay, against
# gradient descent alone; one arm per GPU on one interactive node, from the SOAP 18k state (seed 4): control, T = 0.05 every 100 steps,
# T = 0.05 every 500, T = 0.02 every 100; 6000 SGD steps (4800 held at 5e-3, then linear to 0), batch 128. The script releases the node itself.
R=$SCRATCH/kx_tests/lsgd_node; mkdir -p $R; ACCOUNT=${ACCOUNT:?set ACCOUNT}; TL=${TL:?set TL}
salloc --no-shell -A $ACCOUNT -C gpu -q interactive -N 1 -G 4 -t $TL --image=nersc/pytorch:26.01.01 -J lsgd_node > $R/salloc.log 2>&1
J=$(grep -o "Granted job allocation [0-9]*" $R/salloc.log | awk '{print $4}')
if [ -z "$J" ]; then echo "exit=no_allocation" > $R/all.done; exit 1; fi
echo $J > $R/JOBID; cd ~/Pushforward_hardness/optimizer; git log -1 --format=%h > $R/COMMIT
run() {  # name gpu env...
  local n=$1 g=$2; shift 2
  srun --jobid=$J --overlap -N 1 -n 1 --gpus=4 env CUDA_VISIBLE_DEVICES=$g SEED=4 CK=soap:18000 ${NSTEP:+NSTEP=$NSTEP} ${NHOLD:+NHOLD=$NHOLD} OUT=$R/$n.json "$@" shifter --image=nersc/pytorch:26.01.01 \
    python -u lift_sgd.py > $R/$n.log 2>&1
  echo "$n exit=$? $(date '+%T')" >> $R/status
}
run ctrl      0 LIFT=0 &
run T05_k100  1 LIFT=1 T=0.05 KL=100 &
run T05_k500  2 LIFT=1 T=0.05 KL=500 &
run T02_k100  3 LIFT=1 T=0.02 KL=100 &
wait
echo "done $(date '+%F %T')" > $R/all.done
scancel $J
