#!/bin/bash
# A1 stage 0: published SOAP rate sweep, seeds 5 6 7, CE and MSE, 600 steps (active/A1_reference_and_ladder.md).
# Usage: sweep0.sh [K]   (K=600 default; the smoke test uses K=20 with SMOKE=1: one arm)
cd ~/Pushforward_hardness/bs_optimizer/bench
K=${1:-600}
OUT=$SCRATCH/hn_logs/bso_A1_sweep0${SMOKE:+_smoke}; mkdir -p $OUT
{ echo "host $(hostname) pid $$ start $(date -Is)"; md5sum bso.py series.py yardstick_seq.py $SCRATCH/swin_long24/code/optimizer/bench/third_party/soap/soap.py; } > $OUT/provenance.txt
for S in 5 6 7; do
  for L in ce mse; do
    if [ $L = ce ]; then R="0.01 0.015 0.02 0.025 0.03 0.04"; else R="0.005 0.01 0.015 0.02 0.025 0.03 0.04 0.05"; fi
    [ -n "$SMOKE" ] && R="0.02"
    A="["; for LR in $R; do A="$A{\"opt\":\"soap\",\"lr0\":$LR},"; done; A="${A%,}]"
    YSEED=$S YLOSS=$L YARMS="$A" YOUT=$OUT/${L}_s$S.json shifter --image=nersc/pytorch:26.01.01 python -u bso.py $K > $OUT/${L}_s$S.log 2>&1
    [ -n "$SMOKE" ] && break 2
  done
done
# failure check: every expected json exists and has all arms
shifter --image=nersc/pytorch:26.01.01 python - "$OUT" "${SMOKE:-}" <<'EOF'
import json, os, sys
out, smoke = sys.argv[1], sys.argv[2]
need = [("ce", 5, 1)] if smoke else [(L, s, 6 if L == "ce" else 8) for s in (5, 6, 7) for L in ("ce", "mse")]
bad = []
for L, s, n in need:
    f = os.path.join(out, "%s_s%d.json" % (L, s))
    try:
        r = json.load(open(f))["res"]
        if len(r) != n:
            bad.append("%s: %d of %d arms" % (f, len(r), n))
    except Exception as e:
        bad.append("%s: %s" % (f, e))
print("FAILED: " + "; ".join(bad) if bad else "ALLDONE")
EOF
