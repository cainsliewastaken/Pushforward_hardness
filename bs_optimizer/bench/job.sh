#!/bin/bash
# 4 GPUs, one worker per GPU (each worker: one shifter process, sequential arms)
mkdir -p $SCRATCH/hn_logs/bso_slurm
cd ~/Pushforward_hardness/bs_optimizer/bench
for g in 0 1 2 3; do
  srun --exact -n 1 --gpus=1 --cpus-per-task=16 shifter bash worker.sh $g 4 &
done
wait
echo ALLDONE
