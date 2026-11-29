#!/bin/bash -l
# run_oh1.sh -- OH1 revive v1 (contract active/inbox/2026-11-29_worker_OH1-revive-v1.md): published SOAP at the tuned rate and the
# derived design arms on top of it, CE, seed 5, K steps.  Order: check_repro.sh, then a smoke run (SMOKE steps), then the full run;
# the runs go through runq.sh.  Provenance as sweep0b.sh: clean bs_optimizer tree, check_repro log, md5 of every file the result
# depends on, recorded at start and end and compared.
# Usage: run_oh1.sh [K]   (K=600)   env: SMOKE=n (only the smoke run, n steps), YSEEDS (default "5"), OUT (default below)
set -u
CODE=$(cd "$(dirname "$0")" && pwd)                     # where oh1.py lives (held/oh1 now; bench/ once committed)
BENCH=~/Pushforward_hardness/bs_optimizer/bench
GITDIR=~/Pushforward_hardness
export PYTHONPATH=$CODE:$BENCH
K=${1:-600}
OUT=${OUT:-$SCRATCH/hn_logs/bso_OH1_v1${SMOKE:+_smoke}}; mkdir -p $OUT
SOAPPY=$SCRATCH/swin_long24/code/optimizer/bench/third_party/soap/soap.py
ARMS='[{"opt":"soap","lr0":0.025},
 {"basis":"samp","prec":"gn","gain":"pi1","trans":"gnd","eta":"line"},
 {"basis":"samp","prec":"gn","gain":"pi1","lamavg":"ema","trans":"gnd","eta":"line"},
 {"basis":"samp","prec":"gn","gain":"const","trans":"gnd","eta":"line"},
 {"basis":"samp","prec":"gn","gain":"pool","trans":"gnd","eta":"line"},
 {"basis":"samp","prec":"gn","gain":"pi1","trans":"exact","eta":"line"},
 {"basis":"samp","prec":"gn","gain":"pi1","trans":"gnd","eta":"jvp","c":1}]'
NARMS=7
prov() {
  echo "git $(git -C $GITDIR rev-parse HEAD) branch $(git -C $GITDIR branch --show-current)"
  echo "git status of bs_optimizer (must be empty):"; git -C $GITDIR status --porcelain bs_optimizer
  md5sum $CODE/run_oh1.sh $CODE/oh1.py $CODE/test_oh1.py $BENCH/bso.py $BENCH/series.py $BENCH/rootR.py $BENCH/yardstick_seq.py \
         $BENCH/runq.sh $BENCH/check_repro.sh $SOAPPY
}
START=$(prov)
if [ -n "$(git -C $GITDIR status --porcelain bs_optimizer)" ]; then echo "ABORT: bs_optimizer has uncommitted changes"; exit 3; fi
if [ -n "${SMOKE:-}" ] && [ -n "${SKIP_REPRO:-}" ]; then R="REPRO OK (skipped: debug smoke; log none)"; else R=$($BENCH/check_repro.sh); fi; echo "$R"
case "$R" in "REPRO OK"*) ;; *) echo "STOP: reproduction check failed"; exit 1;; esac
REPRO_LOG=$(echo "$R" | sed -n 's/.*log \(.*\))$/\1/p')
{ echo "host $(hostname) pid $$ start $(date -Is)"
  echo "gpu $(nvidia-smi --query-gpu=name,uuid,driver_version --format=csv,noheader 2>/dev/null)"
  echo "image $(shifterimg lookup nersc/pytorch:26.01.01 2>/dev/null) (nersc/pytorch:26.01.01)"
  echo "check_repro log: $REPRO_LOG"
  echo "arms: $ARMS"
  echo "== START"; echo "$START"; } > $OUT/provenance.txt
run() {   # run LABEL STEPS SEED FILE ARMJSON   (one process per arm: each well under 10 min at K=600)
  $BENCH/runq.sh $1 env YSEED=$3 YLOSS=ce YARMS="$5" YOUT=$OUT/$4.json \
    timeout 15m shifter --image=nersc/pytorch:26.01.01 python -u $CODE/oh1.py $2 > $OUT/$4.log 2>&1
}
arm() { shifter --image=nersc/pytorch:26.01.01 python -c "import json,sys; print(json.dumps([json.loads(sys.argv[1])[int(sys.argv[2])]]))" "$ARMS" $1 2>/dev/null; }
run OH1_v1_smoke ${SMOKE:-20} 5 smoke "$ARMS" || { echo "STOP: smoke run failed (see $OUT/smoke.log)"; exit 1; }
if [ -n "${SMOKE:-}" ]; then FILES=smoke; NPER=$NARMS
else
  FILES=""; NPER=1
  for S in ${YSEEDS:-5}; do for i in $(seq 0 $((NARMS - 1))); do
    run OH1_v1_s${S}_a$i $K $S ce_s${S}_a$i "$(arm $i)" || echo "seed $S arm $i exit $?"
    FILES="$FILES ce_s${S}_a$i"
  done; done
fi
# completion: every arm present
shifter --image=nersc/pytorch:26.01.01 python - $OUT $NPER $FILES <<'EOF'
import json, os, sys
out, n, files = sys.argv[1], int(sys.argv[2]), sys.argv[3:]
bad = []
for f in files:
    try:
        r = json.load(open(os.path.join(out, f + ".json")))["res"]
        if len(r) != n:
            bad.append("%s: %d of %d arms" % (f, len(r), n))
    except Exception as e:
        bad.append("%s: %s" % (f, e))
print("FAILED: " + "; ".join(bad) if bad else "ALLDONE")
sys.exit(1 if bad else 0)
EOF
[ $? -ne 0 ] && { echo "COMPLETION FAILED" | tee $OUT/completion.txt; exit 5; }
echo ALLDONE > $OUT/completion.txt
[ -z "${SMOKE:-}" ] && shifter --image=nersc/pytorch:26.01.01 python $CODE/test_oh1.py summary $(for f in $FILES; do echo $OUT/$f.json; done) > $OUT/summary.txt 2>&1
END=$(prov)
{ echo "== END $(date -Is)"; echo "$END"; } >> $OUT/provenance.txt
if [ "$START" != "$END" ]; then echo "PROVENANCE CHANGED during the run" | tee -a $OUT/provenance.txt; exit 4; fi
echo "PROVENANCE UNCHANGED" >> $OUT/provenance.txt
echo "OH1_v1 OK"
