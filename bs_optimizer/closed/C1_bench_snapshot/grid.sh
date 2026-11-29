#!/bin/bash
# The arm grid of DESIGN section 7 (2026-11-28): one loss per argument; 600 steps; seed 5.
cd ~/Pushforward_hardness/bs_optimizer/bench
L=$1; LR=$2
B='"basis":"samp","prec":"gn","gain":"pi1","trans":"gnd","eta":"line"'
ARMS='[{"lr0":'$LR'},
{'$B'},
{"basis":"true","prec":"emp","gain":"pi1","trans":"gnd","eta":"line"},
{"basis":"true","prec":"gn","gain":"pi1","trans":"gnd","eta":"line"},
{"basis":"samp","prec":"emp","gain":"pi1","trans":"gnd","eta":"line"},
{"basis":"samp","prec":"gn","gain":"pi1","trans":"none","eta":"line"},
{"basis":"samp","prec":"gn","gain":"pi1","trans":"exact","eta":"line"},
{"basis":"samp","prec":"gn","gain":"const","trans":"gnd","eta":"line"},
{"basis":"samp","prec":"gn","gain":"pool","trans":"gnd","eta":"line"},
{"basis":"samp","prec":"gn","gain":"ema","trans":"gnd","eta":"line"},
{"basis":"samp","prec":"gn","gain":"pi1","lamavg":"ema","trans":"gnd","eta":"line"},
{"basis":"samp","prec":"gn","gain":"pi1","trans":"gnd","eta":"line","c":0.5},
{"basis":"samp","prec":"gn","gain":"pi1","trans":"gnd","eta":"line","k":2},
{"basis":"samp","prec":"gn","gain":"pi1","trans":"gnd","eta":"line","k":8},
{"basis":"samp","prec":"gn","gain":"pi1","trans":"gnd","eta":"jvp","c":1},
{"basis":"samp","prec":"gn","gain":"pi1","trans":"gnd","eta":"jvp","c":0.5},
{"basis":"samp","prec":"gn","gain":"pi1","trans":"gnd","eta":"jvp","c":2}]'
YLOSS=$L YARMS="$(echo $ARMS | tr -d '\n')" YOUT=$SCRATCH/hn_logs/bso_grid_$L.json shifter --image=nersc/pytorch:26.01.01 python -u bso.py 600
