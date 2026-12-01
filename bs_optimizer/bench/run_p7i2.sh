#!/bin/bash
# P7i2 wrapper r16 (contract active/inbox/2026-11-30_1845_active-admin_P7i2-lag-convergence-why-rev1.4.md, md5 76185804e19107e0f14aac2bcd3a6da7).
# r16: sources wrap_common.sh (MACHINERY wrap_common v1): every refusal (args, smoke switch, OUT must be new or empty, runq owner,
# clean tree, repro_ok, contract, pins, smoke dir) runs BEFORE mkdir and the first provenance write (cam fix 2, P7i2_code.md
# 2383f80); W7SMOKE / P7I2_WRAP_SMOKE is refused when GATE is set (cam S3); repo and bench from this script's own location.
#   GATE=P7i2 RUNQ_LOCK=<lane lock> YDEV=cuda YLOSS=ce YSEED=5 YLR=0.025 YK=600 YSMOKE=<CPU smoke dir> \
#       ./runq.sh p7i2_solve_k500 ./run_p7i2.sh solve <OUT dir>
# Smoke (login CPU; PLAN / run-note item p7i2_smoke_cpu, not a RUN line):
#   W7SMOKE=1 YDEV=cpu CUDA_VISIBLE_DEVICES= YLOSS=ce YN=32 YNA=32 YNF=64 Y7K=40 Y7TAUS="1e-2 1e-3" Y7CAP=400 Y7RECAP=600 Y7POWER=10 \
#       Y7BUDGET=900 Y7DREF_CAP=600 ./run_p7i2.sh solve <new OUT dir>
#   runq and repro_ok are stubbed with printed lines (GPU-only); everything else runs as gated. Ends with P7I2 SMOKE OK.
# Exit codes: 2 usage, 3 refusal/abort, 5 provenance changed, 6 p7i2.py or import check failed.
set -u
[ "${W7SMOKE:-0}" = 1 ] && export P7I2_WRAP_SMOKE=1          # legacy switch name; wrap_common refuses it under GATE
. "$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd -P)/wrap_common.sh"
wc_init P7I2
CODED=$WC_HERE; GITDIR=$WC_GITDIR; SMK=$WC_SMOKE
MODE=${1:-}; [ "$MODE" = solve ] || { echo "usage: run_p7i2.sh solve <OUT dir>"; exit 2; }
OUTD=${2:-}; [ -n "$OUTD" ] || { echo "usage: run_p7i2.sh solve <OUT dir>"; exit 2; }
[ "${YLOSS:-}" = ce ] || { echo "YLOSS must be ce"; exit 2; }
if [ $SMK = 1 ]; then [ "${YN:-1024}" -le 64 ] || { echo "smoke needs YN <= 64"; exit 2; }
else [ "$YDEV" = cuda ] || wc_refuse "a gated run needs YDEV=cuda"
  : "${YSMOKE:?YSMOKE (the CPU smoke directory) must be set}"; fi
wc_refuse_on_gate YN YNA YNF Y7K Y7LAGS Y7TAUS Y7TOL Y7CAP Y7RECAP Y7REREAD Y7POWER Y7BUDGET Y7DREF_TOL Y7DREF_CAP YCGTOL YCGMAX YBENCH
CONMD5=76185804e19107e0f14aac2bcd3a6da7
CONTRACT=bs_optimizer/active/inbox/2026-11-30_1845_active-admin_P7i2-lag-convergence-why-rev1.4.md
IMG=nersc/pytorch:26.01.01
SOAPPY=$SCRATCH/swin_long24/code/optimizer/bench/third_party/soap/soap.py
YIN150=$SCRATCH/hn_logs/bso_A1s1a_pilot;          RESMD5=b4d0304246309797baa13dc571fe59bc
S500=$SCRATCH/hn_logs/bso_A1s3_r1/state500
T500=abecb63c0f48c130eec4fb0405605ad8;            D500=76869d38a2a48430850006cc36e6c4e8
I2J=$SCRATCH/hn_logs/bso_P7r5_item2/out/results.json; I2MD5=31fc66ff91b8599772bb9f80f53b77d4
OWNF="run_p7i2.sh wrap_common.sh p7i2.py p7i2_cg.py p7i2_logtable.py p7i2_unit.py"
WC_FILES="$OWNF repro_ok.sh gate_check.py check_repro.sh a1late.py a1s3_split.py a1late_state.py a1s1b_red.py rootR.py series.py stepgap.py diag.py bso.py yardstick_seq.py runq.sh"
WC_SCOPE="bs_optimizer/bench $CONTRACT"
# ---- refusals: nothing is created or written before wc_begin ----
wc_check_absent_or_empty "$OUTD"
wc_check_runq
wc_check_clean
wc_check_repro
wc_check_contract "$CONTRACT" "$CONMD5"
wc_check_pin "$SOAPPY" d90c23e2042f506e7f6919e286a5982f "soap.py"
wc_check_pin "$YIN150/results.json" $RESMD5; wc_check_pin "$S500/tensors/theta_500.pt" $T500
wc_check_pin "$S500/tensors/d_soap.pt" $D500;  wc_check_pin "$I2J" $I2MD5
wc_say "PINS OK (contract $CONMD5, soap.py d90c23e2, theta_500 $T500, d_SOAP_500 $D500, item 2 results $I2MD5)"
if [ $SMK = 0 ]; then                                              # cam S2: the smoke ran with all five P7i2 files at these md5s
  wc_check_grep "$YSMOKE/provenance.txt" '^P7I2 SMOKE OK' "smoke $YSMOKE does not end with P7I2 SMOKE OK"
  for f in p7i2.py p7i2_cg.py p7i2_logtable.py p7i2_unit.py run_p7i2.sh; do
    h=$(md5sum < "$CODED/$f" | cut -c1-32)
    wc_check_grep "$YSMOKE/provenance.txt" "^$h  (.*/)?$f\$" "smoke $YSMOKE was not run with $f $h"
  done
  wc_say "SMOKE OK ($YSMOKE, all five P7i2 files match)"
fi
WC_INPUTS="$YIN150/results.json $S500/tensors/theta_500.pt $S500/tensors/d_soap.pt $I2J $SOAPPY ${REPRO_LOG:-}"
# ---- all checks passed: create, then write ----
wc_begin "$OUTD/provenance.txt" "$OUTD" "$OUTD/out"
wc_log "P7i2 solve: CE seed 5, rate 0.025, K 600, k = 500, L in {0, 5, 10, 30}, tau in {1e-6, 1e-4}; label: 1 seed, one state, preliminary; u_L(delta) a stand-in (CHARTER L393)"
if [ $SMK = 0 ]; then
  export YDEV=cuda YLOSS=ce YSEED=5 YLR=${YLR:-0.025} YK=${YK:-600}; TLIM=65m
else
  export YDEV=cpu YLOSS=ce YSEED=5 YLR=${YLR:-0.025} YK=${YK:-600} OMP_NUM_THREADS=${OMP_NUM_THREADS:-4} MKL_NUM_THREADS=${MKL_NUM_THREADS:-4}
  python3 "$CODED/p7i2_logtable.py" $SCRATCH/hn_logs/bso_P7r5_item2 "$OUTD/logtable" > "$OUTD/logtable.log" 2>&1
  wc_log "p7i2_logtable.py exit $? | $(tail -1 "$OUTD/logtable.log")"
  grep -q '^P7I2 LOGTABLE OK' "$OUTD/logtable.log" || wc_abort "step 1 log table failed"
  shifter --image=$IMG python -u "$CODED/p7i2_unit.py" > "$OUTD/unit.log" 2>&1
  wc_log "p7i2_unit.py exit $? | $(tail -1 "$OUTD/unit.log")"
  grep -q '^P7I2 UNIT OK' "$OUTD/unit.log" || wc_abort "unit test failed"
  TLIM=25m
fi
wc_log "YDEV $YDEV"
YOUT=$OUTD/out YIN=$YIN150 YRESMD5=$RESMD5 YPIN500=$S500 Y7I2JSON=$I2J \
  timeout --signal=TERM --kill-after=60 $TLIM shifter --image=$IMG python -u "$CODED/p7i2.py" > "$OUTD/solve.log" 2>&1
RC=$?; wc_log "p7i2.py exit $RC$([ $RC -eq 124 ] && echo " (hard timeout $TLIM: partial results in out/results.json)")"
grep -E '^\[.*(REPLAY OK|REPLAY MISMATCH|GBAR OK|GBAR MISMATCH|ABORT|INVESTIGATE|TIMEOUT|SIDE L=|LEG |REREAD |P7I2 DONE)' "$OUTD/solve.log" | sed 's/^\[[^]]*\] //' | tee -a "$WC_P"
RC3=0                                                              # import subset check (run_a1late.sh)
LIST=$(cd "$CODED" && md5sum $(for f in $WC_FILES; do readlink -f $f; done) 2>/dev/null)
for f in $(grep -h 'import md5 ' "$OUTD"/solve.log 2>/dev/null | sed 's/.*import md5 \([0-9a-f]*\)  \(.*\)$/\1:\2/' | sort -u); do
  h=${f%%:*}; path=$(readlink -f "${f#*:}")
  want=$(echo "$LIST" | awk -v p="$path" '$2==p {print $1}')
  if [ "$h" != "$want" ]; then wc_log "IMPORT NOT IN LIST OR MD5 DIFFERS: $path ($h vs ${want:-absent})"; RC3=4; fi
done
wc_log "import subset check exit $RC3"
python3 -c "import json; r=json.load(open('$OUTD/out/results.json')); print('NONFINITE', len(r.get('nonfinite_paths', ['missing']))); print('FLAGS', r.get('flags'))" 2>&1 | tee -a "$WC_P"
wc_end || exit 5
[ $RC -eq 0 ] && [ $RC3 -eq 0 ] || exit 6
if [ $SMK = 1 ]; then
  grep -q 'P7I2 DONE .*complete=True' "$OUTD/solve.log" || wc_abort "p7i2.py did not end with P7I2 DONE complete=True"
  wc_log "P7I2 SMOKE OK"
else
  wc_log "P7I2 OK"
fi
