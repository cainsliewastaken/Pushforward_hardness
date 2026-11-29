#!/bin/bash
# SOAP (inside bso.py, matches published to 1e-3) vs SOAP + transport (G~d, lambda from sampled outputs every 10 steps)
# vs SOAP + transport + measured per-tensor gain. 600 steps, two rates per loss.
cd ~/Pushforward_hardness/bs_optimizer/bench
S='"basis":"true","prec":"sqrtv","eta":"sched"'
for spec in ce:0.02 ce:0.04 mse:0.01 mse:0.02; do
  L=${spec%%:*}; LR=${spec##*:}
  A="[{$S,\"gain\":\"const\",\"trans\":\"none\",\"lr0\":$LR},{$S,\"gain\":\"const\",\"trans\":\"gnd\",\"lamsrc\":\"gn\",\"gne\":10,\"lr0\":$LR},{$S,\"gain\":\"pool\",\"trans\":\"gnd\",\"lamsrc\":\"gn\",\"gne\":10,\"lr0\":$LR}]"
  echo "== loss $L rate $LR"
  YLOSS=$L YARMS="$A" YOUT=$SCRATCH/hn_logs/bso_soapT_${L}_$LR.json shifter --image=nersc/pytorch:26.01.01 python -u bso.py 600 2>&1 | grep -E "^ARM|eta,chi|Trace|Error"
done
echo ALLDONE
