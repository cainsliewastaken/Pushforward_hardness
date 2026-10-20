#!/bin/bash
# the five-arm 300-step smoke of RKHS_FIBER.md 10.4 (2026-10-20): usage run_fg300.sh <arm> <extra args...>; log/jsonl in $SCRATCH/kx_tests/fg300/
A=$1; shift; R=$SCRATCH/kx_tests/fg300; mkdir -p $R; cd ~/Pushforward_hardness/optimizer
COMMON="--opt soap --wd 0.01 --budget 35e9 --warmup 100 --nval 128 --rollout 0 --save_final 0 --batch 128 --sched wsd --lr 4.24e-3 --soap_b1 0.98 --decay_start 24000 --decay_len 1000 --steps 24300 --eval_every 50 --seed 4 --resume $SCRATCH/swin_long24/state/L_soap_s4/state_24000.pt --fgamma_every 50 --fgamma_nb 64 --fgamma_score_every 50 --fgamma_score_nb 64 --fgamma_check 1"
shifter --image=nersc/pytorch:26.01.01 python -u swin_kalman.py $COMMON "$@" --out $R/$A.jsonl > $R/$A.log 2>&1
echo "exit=$? $(hostname) $(date '+%F %T')" > $R/$A.done
