#!/bin/bash
# Check 2 of STABLE_PER_MODE_OPTIMIZER.md 10.6 (approved by the user 2026-10-18): polynomial Gauss-Newton step vs SOAP from the SOAP 24k
# checkpoints. One interactive node, account m5326, 4 GPUs, 1 h. Two waves (seed 3, then seed 4), four arms per wave on one GPU each:
# SOAP constant lr (8000 steps), SOAP linear cooldown to 0 over 8000 steps, polynomial step d = 20, delta = 0.01, c = 0.5 and c = 1.0
# (600 steps each, with the per-mode ring measurement). Code frozen at commit d298624. The allocation is released at the end.
# Start:  nohup bash ~/Pushforward_hardness/optimizer/launch_polycmp.sh > $SCRATCH/poly/launch.out 2>&1 &
# Done:   $SCRATCH/poly/run/all.done
set -u
R=$SCRATCH/poly/run
mkdir -p $R/log $R/res $R/ring
if [ ! -d $R/code ]; then
  (cd /global/u2/c/cainslie/Pushforward_hardness && git archive d298624 optimizer | tar -x -C $R) && mv $R/optimizer $R/code
fi
echo d298624 > $R/COMMIT; echo "$(hostname) $(date '+%F %T')" > $R/STARTED
salloc --no-shell -A m5326 -C gpu -q interactive -N 1 -t 01:00:00 --image=nersc/pytorch:26.01.01 -J polycmp > $R/salloc.log 2>&1
J=$(grep -o "Granted job allocation [0-9]*" $R/salloc.log | awk '{print $4}')
if [ -z "$J" ]; then echo "exit=no_allocation" > $R/all.done; exit 1; fi
echo $J > $R/JOBID
cd $R/code
declare -A X
for s in 3 4; do
  B="--opt soap --wd 0.01 --budget 35e9 --warmup 100 --nval 512 --rollout 0 --rollout_starts 16 --batch 128 --sched wsd --lr 4.24e-3 --soap_b1 0.98 --seed $s --resume $SCRATCH/swin_long24/state/L_soap_s$s/state_24000.pt"
  X[soap_const]="--decay_start -1 --steps 32000 --eval_every 250"
  X[soap_cool]="--decay_start 24000 --decay_len 8000 --steps 32000 --eval_every 250"
  X[poly_c05]="--decay_start -1 --steps 24600 --eval_every 25 --poly 20 --poly_c 0.5 --ring_dir $R/ring/poly_c05_s$s"
  X[poly_c1]="--decay_start -1 --steps 24600 --eval_every 25 --poly 20 --poly_c 1.0 --ring_dir $R/ring/poly_c1_s$s"
  for arm in soap_const soap_cool poly_c05 poly_c1; do
    n=${arm}_s$s
    ( srun --jobid=$J --overlap -N 1 -n 1 --gpus=1 -c 32 shifter --image=nersc/pytorch:26.01.01 python -u swin_kalman.py $B ${X[$arm]} --out $R/res/$n.jsonl > $R/log/$n.log 2>&1; echo "exit=$?" > $R/res/$n.done ) &
  done
  wait
done
echo "done $(date '+%F %T')" > $R/all.done
scancel $J
