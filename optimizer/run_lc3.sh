#!/bin/bash
# usage: run_lc3.sh <tag> [ENV=VAL ...]; log and .done in $SCRATCH/kx_tests/lift/
mkdir -p $SCRATCH/kx_tests/lift; T=$1; shift
cd ~/Pushforward_hardness/optimizer
env "$@" shifter --image=nersc/pytorch:26.01.01 python -u lift_compound3.py > $SCRATCH/kx_tests/lift/lc3_$T.log 2>&1
echo "exit=$? $(hostname) $(date '+%F %T')" > $SCRATCH/kx_tests/lift/lc3_$T.done
