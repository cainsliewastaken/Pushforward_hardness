#!/bin/bash
# Controls (2026-11-28): finer rate sweep for published SOAP and the bso SOAP variant; gain-only arm (no transport);
# transport + gain at each rate. 600 steps, seed 5.
cd ~/Pushforward_hardness/bs_optimizer/bench
S='"basis":"true","prec":"sqrtv","eta":"sched"'
for L in ce mse; do
  if [ $L = ce ]; then RATES="0.03 0.04 0.05 0.06"; else RATES="0.015 0.02 0.025 0.03"; fi
  A="["
  for LR in $RATES; do
    A="$A{\"opt\":\"soap\",\"lr0\":$LR},{$S,\"gain\":\"const\",\"trans\":\"none\",\"lr0\":$LR},{$S,\"gain\":\"pool\",\"trans\":\"none\",\"lr0\":$LR},{$S,\"gain\":\"pool\",\"trans\":\"gnd\",\"lamsrc\":\"gn\",\"gne\":10,\"lr0\":$LR},"
  done
  A="${A%,}]"
  echo "== loss $L"
  YLOSS=$L YARMS="$A" YOUT=$SCRATCH/hn_logs/bso_controls_$L.json shifter --image=nersc/pytorch:26.01.01 python -u bso.py 600 2>&1 | grep -E "^ARM|Trace|Error"
done
echo ALLDONE
