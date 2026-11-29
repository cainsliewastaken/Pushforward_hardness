#!/bin/bash -l
# After the grid finishes on this node: the O6 arm (DESIGN Theorem O6), both losses, 600 steps.
while pgrep -u cainslie -f grid.sh > /dev/null; do sleep 30; done
cd ~/Pushforward_hardness/bs_optimizer/bench
A='[{"basis":"samp","prec":"gncap","gain":"pi1","trans":"gnd","eta":"line"},{"basis":"samp","prec":"gncap","gain":"pi1","trans":"gnd","eta":"line","c":0.5},{"basis":"samp","prec":"gncap","gain":"pi1","trans":"gnd","eta":"jvp"}]'
for L in ce mse; do
  YLOSS=$L YARMS="$A" YOUT=$SCRATCH/hn_logs/bso_gncap_$L.json shifter --image=nersc/pytorch:26.01.01 python -u bso.py 600 > $SCRATCH/hn_logs/bso_gncap_$L.log 2>&1
done
