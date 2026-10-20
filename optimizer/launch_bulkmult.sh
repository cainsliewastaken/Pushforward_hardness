#!/bin/bash
# LIFT_STEP.md 9 (2026-10-19): "SOAP minus the top" with the bulk step multiplied up toward its own edge. The 17.23 protocol: all arms
# SOAP's own settings (lr 4.24e-3, b1 0.98, wd 0.01, clip 1.0, TF32 default) and the SAME linear cooldown over 1,000 steps from the
# SOAP 24k checkpoints, seeds 3 and 4. Hybrid = 237/238 stored top vectors refreshed every 50 steps (Rayleigh-Ritz at the current
# weights), SOAP fed the top-deflated gradient, the bulk's push on the top cancelled from the residuals; the bulk step x MULT with the
# stage-error guard (halved while the step's relative Taylor remainder on 16 pairs exceeds 0.1). Arms per seed: SOAP; hybrid at
# MULT = 1 (the 17.23 arm at refresh 50), 2, 3. Two hybrid arms per GPU in sequence (~22 min each), SOAP after the second.
# Needs the user's yes for THIS run: account, QOS interactive, 1 node, 4 GPUs, 1 h.
R=$SCRATCH/bulkmult
mkdir -p $R/res $R/log
ACCOUNT=${ACCOUNT:?set ACCOUNT}
salloc --no-shell -A $ACCOUNT -C gpu -q interactive -N 1 -G 4 -t 01:00:00 --image=nersc/pytorch:26.01.01 -J bulkmult > $R/salloc.log 2>&1
J=$(grep -o "Granted job allocation [0-9]*" $R/salloc.log | awk '{print $4}')
if [ -z "$J" ]; then echo "exit=no_allocation" > $R/all.done; exit 1; fi
echo $J > $R/JOBID; cd ~/Pushforward_hardness/optimizer; git log -1 --format=%h > $R/COMMIT
COMMON="--opt soap --wd 0.01 --budget 35e9 --warmup 100 --nval 512 --rollout 0 --rollout_starts 16 --batch 128 --sched wsd --lr 4.24e-3 --soap_b1 0.98 --decay_start 24000 --decay_len 1000 --steps 25000 --eval_every 50"
run() {  # name gpu seed extra...
  local n=$1 g=$2 s=$3; shift 3
  srun --jobid=$J --overlap -N 1 -n 1 --gpus=4 env CUDA_VISIBLE_DEVICES=$g HYB_LOG=50 shifter --image=nersc/pytorch:26.01.01 \
    python -u swin_kalman.py $COMMON --seed $s --resume $SCRATCH/swin_long24/state/L_soap_s$s/state_24000.pt "$@" \
    --out $R/res/$n.jsonl > $R/log/$n.log 2>&1
  echo "$n exit=$? $(date '+%T')" >> $R/status
}
hyb() {  # name gpu seed mult
  run $1 $2 $3 --hyb_basis $SCRATCH/basis_repro/basis_s$3_nc256_A_grad.pt --hyb_deflate 1 --hyb_refresh 50 --hyb_mult $4 --hyb_rho 0.1
}
( hyb m2_s3 0 3 2; hyb m1_s3 0 3 1; run soap_s3 0 3 ) &
( hyb m3_s3 1 3 3; hyb m1_s4 1 4 1; run soap_s4 1 4 ) &
( hyb m2_s4 2 4 2 ) &
( hyb m3_s4 3 4 3 ) &
wait
echo "done $(date '+%F %T')" > $R/all.done
scancel $J
