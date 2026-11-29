#!/bin/bash -l
# check_t3c.sh -- OH1-r3 pre-run check T3c (CONTRACT rev 6.3): the committed v3 oh1.py with v2 arm 1's settings (defaults: xsep=0,
# edge=R, jsub=B, orders 1) reproduces the v2 oh1.py of bench commit 1d697ef exactly (held loss, flops, every eta), 20 steps, seed 5,
# CE, on the GPU the lane gives (CUDA_VISIBLE_DEVICES).  Run under the lane's lock:  RUNQ_LOCK=<lane lock> bench/runq.sh OH1_T3c bench/check_t3c.sh
# Usage: check_t3c.sh [OUTDIR]   (default $SCRATCH/hn_logs/bso_OH1_v3_T3c; must not exist)
set -u -o pipefail
BENCH=~/Pushforward_hardness/bs_optimizer/bench
CODE=${CODE:-$BENCH}   # where oh1.py / run_oh1.sh are (bench after the commit; CODE=held/oh1/v3 only for a CPU dry test)
D=${1:-$SCRATCH/hn_logs/bso_OH1_v3_T3c}
[ -e "$D" ] && { echo "STOP: $D exists (use a new folder)"; exit 2; }
mkdir -p $D/v2code
git -C ~/Pushforward_hardness show 1d697ef:bs_optimizer/bench/oh1.py > $D/v2code/oh1.py || { echo "STOP: cannot read v2 oh1.py at 1d697ef"; exit 2; }
V2='[{"basis":"samp","prec":"gn","trans":"gnd","gne":2,"rint":10,"gain":"const","eta":"jvp","xfit":1}]'
echo "host $(hostname) gpu ${CUDA_VISIBLE_DEVICES:-none} $(date -Is); v3 $(md5sum < $CODE/oh1.py | cut -c1-32) v2 $(md5sum < $D/v2code/oh1.py | cut -c1-32)" | tee $D/info.txt
for n in v2 v3; do
  p=$([ $n = v2 ] && echo $D/v2code || echo $CODE)
  env YSEED=5 YLOSS=ce YEVAL=2 YARMS="$V2" YOUT=$D/$n.json PYTHONPATH=$p:$BENCH \
    timeout 10m shifter --image=nersc/pytorch:26.01.01 python -u $p/oh1.py 20 > $D/$n.log 2>&1 || { echo "STOP: $n run failed (see $D/$n.log)"; exit 1; }
done
shifter --image=nersc/pytorch:26.01.01 python - $D <<'PY' 2>&1 | grep -v -e pynvml -e FutureWarning | tee -a $D/info.txt
import json, sys
d = sys.argv[1]
a, b = (json.load(open("%s/%s.json" % (d, n)))["res"][0] for n in ("v2", "v3"))
dh = max(abs(x[2] - y[2]) for x, y in zip(a["hl"], b["hl"]))
same = dh == 0 and len(a["hl"]) == len(b["hl"]) and [x[1] for x in a["hl"]] == [x[1] for x in b["hl"]] \
    and [q["eta"] for q in a["diag"]] == [q["eta"] for q in b["diag"]]
print("T3c: %d evaluations, max |held diff| %.3g, flops and eta %s -> %s" % (len(a["hl"]), dh, "equal" if same else "DIFFER",
      "T3C OK" if same else "T3C FAIL"))
sys.exit(0 if same else 1)
PY
