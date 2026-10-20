#!/bin/bash
# usage: run_lift_compound.sh <tag> [ENV=VAL ...]; log and .done in $SCRATCH/kx_tests/lift/
mkdir -p $SCRATCH/kx_tests/lift; T=$1; shift
cd ~/Pushforward_hardness/optimizer
env "$@" shifter --image=nersc/pytorch:26.01.01 python -u lift_compound.py > $SCRATCH/kx_tests/lift/compound_$T.log 2>&1
echo "exit=$? $(hostname) $(date '+%F %T')" > $SCRATCH/kx_tests/lift/compound_$T.done
