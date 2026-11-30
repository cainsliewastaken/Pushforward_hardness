#!/bin/bash -l
# A1 stage 0b launcher: reproduction check, then smoke test, then the full sweep, each through the run lock.
cd ~/Pushforward_hardness/bs_optimizer/bench || exit 1
L=$SCRATCH/hn_logs/bso_A1_sweep0b.launcher.log
{ echo "start $(date -Is) on $(hostname)"
  R=$(./check_repro.sh); echo "$R"; case "$R" in "REPRO OK"*) ;; *) echo "STOP: reproduction check failed"; exit 1;; esac
  export REPRO_LOG=$(echo "$R" | sed -n 's/.*log \(.*\))$/\1/p')
  RO=$(./repro_ok.sh "$REPRO_LOG") || { echo "STOP: $RO"; exit 1; }; echo "$RO"  # v5.1 (G1): one verifier, repro_ok.sh
  SMOKE=1 ./runq.sh A1_sweep0b_smoke ./sweep0b.sh 20 || { echo "STOP: smoke test failed"; exit 1; }
  ./runq.sh A1_sweep0b ./sweep0b.sh 600; echo "sweep exit $?"
  echo "end $(date -Is)"; } > $L 2>&1
