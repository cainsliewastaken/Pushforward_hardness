#!/bin/bash
# worker.sh GPU_INDEX NWORKERS: runs lines i, i+N, ... of jobs.txt (loss<TAB>arms JSON), one arm per python call.
cd ~/Pushforward_hardness/bs_optimizer/bench
i=$1; N=$2; n=0
while IFS=$'\t' read -r L A; do
  if [ $((n % N)) -eq $i ]; then
    YLOSS=$L YARMS="$A" YOUT=$SCRATCH/hn_logs/bso_slurm/arm$n.json python -u bso.py 600 > $SCRATCH/hn_logs/bso_slurm/arm$n.log 2>&1
  fi
  n=$((n + 1))
done < jobs.txt
