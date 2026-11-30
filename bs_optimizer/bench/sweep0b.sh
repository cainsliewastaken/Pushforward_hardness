#!/bin/bash
# A1 stage 0b: published SOAP rate sweep with full provenance (contract: active/A1_reference_and_ladder.md, stage 0b).
# Usage: sweep0b.sh [K]   (K=600; SMOKE=1 runs one arm with the given K).  Launch through runq.sh, after check_repro.sh.
set -u
cd ~/Pushforward_hardness/bs_optimizer/bench || exit 1
K=${1:-600}
OUT=$SCRATCH/hn_logs/bso_A1_sweep0b${SMOKE:+_smoke}; mkdir -p $OUT
CE_R="0.01 0.015 0.02 0.025 0.03 0.04"
MSE_R="0.003 0.005 0.01 0.015 0.02 0.025 0.03 0.04 0.05 0.1 0.3"
# provenance: every local file the result depends on (bso.py imports yardstick_seq and series; run_soap imports soap.py)
GITDIR=~/Pushforward_hardness
SCOPE="bs_optimizer/bench"   # what a run uses: the bench code and its pinned files (owner rule, charter appendix)
provcmp() {   # owner rule: only bs_optimizer/bench and the pinned files count; doc-only commits never fail a run
  local sh eh sb eb n
  read -r _ sh _ sb <<< "$(echo "$START" | head -1)"; read -r _ eh _ eb <<< "$(echo "$END" | head -1)"
  n=$(git -C $GITDIR rev-list --count $sh..$eh -- $SCOPE 2>/dev/null || echo ERR)
  echo "HEAD start $sh end $eh; branch start $sb end $eb"
  if [ "${START#*$'\n'}" != "${END#*$'\n'}" ] || [ "$sb" != "$eb" ] || [ "$n" != 0 ] || ! git -C $GITDIR diff --quiet $sh $eh -- $SCOPE; then
    echo "PROVENANCE CHANGED (bench/pinned commits since start: $n)"; return 1; fi
  if [ "$sh" = "$eh" ]; then echo "PROVENANCE UNCHANGED"
  else echo "PROVENANCE UNCHANGED (doc-only commits since start: $(git -C $GITDIR rev-list --count $sh..$eh))"; fi
}
prov() {  # the provenance block: commit, uncommitted changes (must be none), md5 of every local file the result depends on
  echo "git $(git -C $GITDIR rev-parse HEAD) branch $(git -C $GITDIR branch --show-current)"
  echo "git status of bs_optimizer/bench + pinned files (must be empty):"; git -C $GITDIR status --porcelain -- $SCOPE
  md5sum sweep0b.sh sweep_summary.py bso.py series.py yardstick_seq.py $SCRATCH/swin_long24/code/optimizer/bench/third_party/soap/soap.py
  md5sum $SCRATCH/hn_logs/bso_A1_sweep0/*.json
}
START=$(prov)
{ echo "host $(hostname) pid $$ start $(date -Is)"
  echo "gpu $(nvidia-smi --query-gpu=name,uuid,driver_version --format=csv,noheader 2>/dev/null)"
  echo "image $(shifterimg lookup nersc/pytorch:26.01.01 2>/dev/null) (nersc/pytorch:26.01.01)"
  echo "env Y*: $(env | grep '^Y' | tr '
' ' ')"
  echo "check_repro log: ${REPRO_LOG:-not given}"
  echo "== START"; echo "$START"; } > $OUT/provenance.txt
if [ -n "$(git -C $GITDIR status --porcelain -- $SCOPE)" ]; then echo "ABORT: bs_optimizer/bench or a pinned file has uncommitted changes (see $OUT/provenance.txt)"; exit 3; fi
RO=$(./repro_ok.sh "${REPRO_LOG:-}") || { echo "ABORT: $RO" | tee -a $OUT/provenance.txt; exit 3; }  # v5.1 (G1): one verifier, repro_ok.sh
echo "$RO" | tee -a $OUT/provenance.txt
for S in 5 6 7; do
  for L in ce mse; do
    if [ $L = ce ]; then R=$CE_R; else R=$MSE_R; fi
    [ -n "${SMOKE:-}" ] && R="0.02"
    A="["; for LR in $R; do A="$A{\"opt\":\"soap\",\"lr0\":$LR},"; done; A="${A%,}]"
    YSEED=$S YLOSS=$L YARMS="$A" YOUT=$OUT/${L}_s$S.json shifter --image=nersc/pytorch:26.01.01 python -u bso.py $K > $OUT/${L}_s$S.log 2>&1
    [ -n "${SMOKE:-}" ] && break 2
  done
done
# completion check: arm counts computed from the rate lists
NCE=$(echo $CE_R | wc -w); NMSE=$(echo $MSE_R | wc -w)
shifter --image=nersc/pytorch:26.01.01 python - "$OUT" "${SMOKE:-}" $NCE $NMSE <<'EOF'
import json, os, sys
out, smoke, nce, nmse = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
need = [("ce", 5, 1)] if smoke else [(L, s, nce if L == "ce" else nmse) for s in (5, 6, 7) for L in ("ce", "mse")]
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
sys.exit(1 if bad else 0)
EOF
CRC=$?

if [ $CRC -ne 0 ]; then echo "COMPLETION FAILED (see above)" | tee $OUT/completion.txt; exit 5; fi
echo "ALLDONE" > $OUT/completion.txt
[ -z "${SMOKE:-}" ] && shifter --image=nersc/pytorch:26.01.01 python sweep_summary.py $OUT $SCRATCH/hn_logs/bso_A1_sweep0 > $OUT/summary.txt 2>&1
END=$(prov)
{ echo "== END $(date -Is)"; echo "$END"; } >> $OUT/provenance.txt
provcmp >> $OUT/provenance.txt || { echo "PROVENANCE CHANGED during the run: the results are not traceable (see $OUT/provenance.txt)" | tee -a $OUT/provenance.txt; exit 4; }
if [ -z "${SMOKE:-}" ] && grep -q MISMATCH $OUT/summary.txt; then echo "MISMATCH against F1b: stop and explain (see $OUT/summary.txt)"; exit 6; fi
echo "SWEEP0B OK"
exit 0
