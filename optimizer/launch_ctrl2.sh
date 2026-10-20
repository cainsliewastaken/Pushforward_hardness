#!/bin/bash
# ROLLOUT_QUALITY.md 8 (2026-10-19): the 17.23 controlled pair rerun with the quality metrics. SOAP against SOAP-minus-the-exact-top
# (237/238 stored top vectors refreshed every 50 steps, SOAP on the deflated gradient, the bulk's push cancelled; the bulkmult m1 arm,
# which reproduced 17.23), SOAP's own settings and the same 1,000-step linear cooldown from SOAP 24k, seeds 3 and 4. New defaults:
# 256 rollout starts over 20 steps and the final state saved (--save_final), so the fast residual energy can be measured afterwards.
# Approved by the user 2026-10-19: m5326, interactive, 1 node, 4 GPUs, 30 min. One arm per GPU; the script releases the node itself.
R=$SCRATCH/ctrl2
mkdir -p $R/res $R/log $R/state
ACCOUNT=${ACCOUNT:?set ACCOUNT}
salloc --no-shell -A $ACCOUNT -C gpu -q interactive -N 1 -G 4 -t 00:30:00 --image=nersc/pytorch:26.01.01 -J ctrl2 > $R/salloc.log 2>&1
J=$(grep -o "Granted job allocation [0-9]*" $R/salloc.log | awk '{print $4}')
if [ -z "$J" ]; then echo "exit=no_allocation" > $R/all.done; exit 1; fi
echo $J > $R/JOBID; cd ~/Pushforward_hardness/optimizer; git log -1 --format=%h > $R/COMMIT
COMMON="--opt soap --wd 0.01 --budget 35e9 --warmup 100 --nval 512 --rollout 20 --batch 128 --sched wsd --lr 4.24e-3 --soap_b1 0.98 --decay_start 24000 --decay_len 1000 --steps 25000 --eval_every 50"
run() {  # name gpu seed extra...
  local n=$1 g=$2 s=$3; shift 3
  srun --jobid=$J --overlap -N 1 -n 1 --gpus=4 env CUDA_VISIBLE_DEVICES=$g HYB_LOG=50 shifter --image=nersc/pytorch:26.01.01 \
    python -u swin_kalman.py $COMMON --seed $s --resume $SCRATCH/swin_long24/state/L_soap_s$s/state_24000.pt --state_dir $R/state/$n "$@" \
    --out $R/res/$n.jsonl > $R/log/$n.log 2>&1
  echo "$n exit=$? $(date '+%T')" >> $R/status
}
run soap_s3 0 3 &
run soap_s4 1 4 &
run hyb_s3 2 3 --hyb_basis $SCRATCH/basis_repro/basis_s3_nc256_A_grad.pt --hyb_deflate 1 --hyb_refresh 50 &
run hyb_s4 3 4 --hyb_basis $SCRATCH/basis_repro/basis_s4_nc256_A_grad.pt --hyb_deflate 1 --hyb_refresh 50 &
wait
echo "done $(date '+%F %T')" > $R/all.done
scancel $J
