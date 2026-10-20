#!/bin/bash
# usage: run_fgc.sh <tag> [ENV=VAL ...]; log and .done in $SCRATCH/kx_tests/lift/
mkdir -p $SCRATCH/kx_tests/lift; T=$1; shift
cd ~/Pushforward_hardness/optimizer
env "$@" shifter --image=nersc/pytorch:26.01.01 python -u fgamma_consistency.py > $SCRATCH/kx_tests/lift/fgc_$T.log 2>&1
echo "exit=$? $(hostname) $(date '+%F %T')" > $SCRATCH/kx_tests/lift/fgc_$T.done
