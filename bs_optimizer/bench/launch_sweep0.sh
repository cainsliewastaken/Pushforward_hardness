#!/bin/bash -l
cd ~/Pushforward_hardness/bs_optimizer/bench
nohup ./sweep0.sh 600 > $SCRATCH/hn_logs/bso_A1_sweep0.launcher.log 2>&1 &
echo started $! on $(hostname)
