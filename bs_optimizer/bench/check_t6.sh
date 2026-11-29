#!/bin/bash -l
# check_t6.sh -- OH1-r3 pre-run check T6 (CONTRACT rev 6.3): decision arms 1, 6, 2 of ARMSET=v3, taken from bench/run_oh1.sh's arm
# list, 100 steps, seed 5, CE, on the lane's GPU.  Pass: every held-out value finite, and F/step over steps 20-100 (an exact number of
# reading cycles for gne 2 and 4) within 0.05 of the contract's count (8.87, 6.62, 6.00).
# Run under the lane's lock:  RUNQ_LOCK=<lane lock> bench/runq.sh OH1_T6 bench/check_t6.sh
# Usage: check_t6.sh [OUTDIR]   (default $SCRATCH/hn_logs/bso_OH1_v3_T6; must not exist)
set -u -o pipefail
BENCH=~/Pushforward_hardness/bs_optimizer/bench
CODE=${CODE:-$BENCH}   # where oh1.py / run_oh1.sh are (bench after the commit; CODE=held/oh1/v3 only for a CPU dry test)
D=${1:-$SCRATCH/hn_logs/bso_OH1_v3_T6}
[ -e "$D" ] && { echo "STOP: $D exists (use a new folder)"; exit 2; }
mkdir -p $D
{ echo 'SOAPLR=0.025'; sed -n '/^  C=.*xsep/,/^  NARMS=9/p' $CODE/run_oh1.sh; echo 'echo "$ARMS"'; } > $D/armlist.sh
bash $D/armlist.sh > $D/arms_all.json || { echo "STOP: cannot build the arm list"; exit 2; }
A=$(shifter --image=nersc/pytorch:26.01.01 python -c "import json,sys; a=json.load(open(sys.argv[1])); print(json.dumps([a[1], a[6], a[2]]))" $D/arms_all.json 2>/dev/null)
echo "host $(hostname) gpu ${CUDA_VISIBLE_DEVICES:-none} $(date -Is); oh1 $(md5sum < $CODE/oh1.py | cut -c1-32) run_oh1 $(md5sum < $CODE/run_oh1.sh | cut -c1-32)" | tee $D/info.txt
env YSEED=5 YLOSS=ce YEVAL=10 YARMS="$A" YOUT=$D/t6.json PYTHONPATH=$CODE:$BENCH \
  timeout 10m shifter --image=nersc/pytorch:26.01.01 python -u $CODE/oh1.py 100 > $D/t6.log 2>&1 || { echo "STOP: run failed (see $D/t6.log)"; exit 1; }
shifter --image=nersc/pytorch:26.01.01 python - $D/t6.json <<'PY' 2>&1 | grep -v -e pynvml -e FutureWarning | tee -a $D/info.txt
import json, math, sys
J = json.load(open(sys.argv[1])); F = J["F"]
ok = True
for name, count, r in zip(("arm 1", "arm 6", "arm 2"), (8.87, 6.62, 6.00), J["res"]):
    h = {k: (f, v) for k, f, v in r["hl"]}
    fin = all(math.isfinite(v) for _, _, v in r["hl"]) and 100 in h
    fs = (h[100][0] - h[20][0]) / 80 / F if fin else float("nan")
    good = fin and abs(fs - count) <= 0.05
    ok &= good
    print("%s: finite %s, F/step(20-100) %.3f vs count %.2f -> %s" % (name, fin, fs, count, "ok" if good else "FAIL"))
print("T6 OK" if ok else "T6 FAIL")
sys.exit(0 if ok else 1)
PY
