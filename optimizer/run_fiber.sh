#!/bin/bash
# usage: run_fiber.sh <tag> [ENV=VAL ...]; log and .done in $SCRATCH/kx_tests/lift/
mkdir -p $SCRATCH/kx_tests/lift; T=$1; shift
cd ~/Pushforward_hardness/optimizer
env "$@" shifter --image=nersc/pytorch:26.01.01 python -u fiber_probe.py > $SCRATCH/kx_tests/lift/fiber_$T.log 2>&1
echo "exit=$? $(hostname) $(date '+%F %T')" > $SCRATCH/kx_tests/lift/fiber_$T.done
