#!/bin/bash
# P7i2.m1 wrapper (contract active/inbox/2026-12-14_P7i2.m1.md, md5 556c4039cadd18c76ffc0069df93ef8f).
# One label: e-hat(L) at L = 0, 5, 10, 30 with the direct projector, from the parent's saved vectors (P7i2 t6).
# Started by node/swarm/run_task.py (field gate, lane lock, check_repro) in bs_optimizer/bench with GATE=P7i2.m1 and REPRO_LOG;
# every refusal runs BEFORE mkdir and the first provenance write (wrap_common.sh).
#   env YDEV=cuda YLOSS=ce YSEED=5 YLR=0.025 YK=600 YSMOKE=<CPU smoke dir> ./run_p7i2m1.sh <OUT> <parent t6 OUT dir>
# Smoke (login CPU), on the parent's smoke output:
#   env -u GATE W7SMOKE=1 CUDA_VISIBLE_DEVICES= YDEV=cpu YLOSS=ce YSEED=5 YLR=0.025 YK=600 YN=32 YNA=32 YNF=64 Y7K=40 \
#       Y7TAUS=1e-3 OMP_NUM_THREADS=4 MKL_NUM_THREADS=4 ./run_p7i2m1.sh <new OUT> $SCRATCH/hn_logs/held/P7i2/smoke_r18/o6
#   repro_ok is stubbed with a printed line (GPU-only); everything else runs as gated. Ends with P7I2M1 SMOKE OK.
# Exit codes: 2 usage, 3 refusal/abort, 5 provenance changed, 6 p7i2m1.py or import check failed, 8 INVESTIGATE (gate G1-G4
# not met, or non-finite).
set -u
[ "${W7SMOKE:-0}" = 1 ] && export P7I2M1_WRAP_SMOKE=1
. "$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd -P)/wrap_common.sh"
wc_init P7I2M1
CODED=$WC_HERE; SMK=$WC_SMOKE
USAGE="usage: run_p7i2m1.sh <OUT dir> <parent t6 OUT dir>"
OUTD=${1:-}; PARD=${2:-}; [ -n "$OUTD" ] && [ -n "$PARD" ] || { echo "$USAGE"; exit 2; }
[ "${YLOSS:-}" = ce ] || { echo "YLOSS must be ce"; exit 2; }
if [ $SMK = 1 ]; then [ "${YN:-1024}" -le 64 ] || { echo "smoke needs YN <= 64"; exit 2; }
else [ "$YDEV" = cuda ] || wc_refuse "a gated run needs YDEV=cuda"
  [ "${GATE:-}" = P7i2.m1 ] || wc_refuse "GATE is '${GATE:-unset}', not P7i2.m1 (runs start only through run_task.py)"
  : "${YSMOKE:?YSMOKE (the CPU smoke directory) must be set}"; fi
wc_refuse_on_gate YN YNA YNF Y7K Y7TAUS YT YV YD YNB YB YTEMP YNOISE YBENCH
CONMD5=556c4039cadd18c76ffc0069df93ef8f
CONTRACT=bs_optimizer/active/inbox/2026-12-14_P7i2.m1.md
PCONMD5=c05bfb437d1fe98536ce62d2a5d1f0bf
IMG=nersc/pytorch:26.01.01
SOAPPY=$SCRATCH/swin_long24/code/optimizer/bench/third_party/soap/soap.py
YIN150=$SCRATCH/hn_logs/bso_A1s1a_pilot;          RESMD5=b4d0304246309797baa13dc571fe59bc
OWNF="run_p7i2m1.sh wrap_common.sh p7i2m1.py p7i2m1_unit.py p7i2_cg.py"
WC_FILES="$OWNF repro_ok.sh gate_check.py check_repro.sh a1late.py a1s3_split.py a1late_state.py a1s1b_red.py rootR.py series.py stepgap.py diag.py bso.py yardstick_seq.py runq.sh"
WC_SCOPE="bs_optimizer/bench $CONTRACT"
# ---- refusals: nothing is created or written before wc_begin ----
wc_check_absent_or_empty "$OUTD"
wc_check_clean
wc_check_repro
wc_check_contract "$CONTRACT" "$CONMD5"
wc_check_pin "$SOAPPY" d90c23e2042f506e7f6919e286a5982f "soap.py"
wc_check_pin "$YIN150/results.json" $RESMD5
if [ $SMK = 1 ]; then wc_check_grep "$PARD/provenance.txt" '^P7I2 SMOKE OK \(t6\)$' "parent dir $PARD does not end with P7I2 SMOKE OK (t6)"
else                                                               # the parent run ended exit 5 (PROVENANCE CHANGED: commits to bench
  # files it does not import, DF72), so it has no "P7I2 OK (t6)" line; its script and import check did end 0
  wc_check_grep "$PARD/provenance.txt" '^p7i2\.py exit 0$' "parent $PARD: p7i2.py did not exit 0"
  wc_check_grep "$PARD/provenance.txt" '^import subset check exit 0$' "parent $PARD: import subset check did not exit 0"
  wc_check_pin "$PARD/out/results.json" 37a5580d7759d792eb486e3fa98f4108 "parent results.json"; fi
wc_check_grep "$PARD/provenance.txt" "^$PCONMD5 " "parent dir $PARD was not run on contract $PCONMD5"
[ -f "$PARD/out/results.json" ] || wc_refuse "parent results $PARD/out/results.json missing"
wc_say "PINS OK (contract $CONMD5, soap.py d90c23e2, parent $PARD)"
if [ $SMK = 0 ]; then                                              # the smoke ran with these files at these md5s
  wc_check_grep "$YSMOKE/provenance.txt" '^P7I2M1 SMOKE OK$' "smoke $YSMOKE does not end with P7I2M1 SMOKE OK"
  for f in $OWNF; do
    h=$(md5sum < "$CODED/$f" | cut -c1-32)
    wc_check_grep "$YSMOKE/provenance.txt" "^$h  (.*/)?$f\$" "smoke $YSMOKE was not run with $f $h"
  done
  wc_say "SMOKE OK ($YSMOKE, the P7i2.m1 files match)"
fi
WC_INPUTS="$YIN150/results.json $PARD/out/results.json $SOAPPY ${REPRO_LOG:-}"
# ---- all checks passed: create, then write ----
wc_begin "$OUTD/provenance.txt" "$OUTD" "$OUTD/out"
wc_log "P7i2.m1: CE seed 5, rate 0.025, K 600, k = 400; direct projection, L 0/5/10/30, parent $PARD; 1 seed, one state, preliminary"
if [ $SMK = 0 ]; then
  export YDEV=cuda YLOSS=ce YSEED=5 YLR=${YLR:-0.025} YK=${YK:-600}; TLIM=60m
else
  export YDEV=cpu YLOSS=ce YSEED=5 YLR=${YLR:-0.025} YK=${YK:-600} OMP_NUM_THREADS=${OMP_NUM_THREADS:-4} MKL_NUM_THREADS=${MKL_NUM_THREADS:-4}
  shifter --image=$IMG python -u "$CODED/p7i2m1_unit.py" > "$OUTD/unit.log" 2>&1
  wc_log "p7i2m1_unit.py exit $? | $(tail -1 "$OUTD/unit.log")"
  grep -q '^P7I2M1 UNIT OK' "$OUTD/unit.log" || wc_abort "unit test did not pass (see $OUTD/unit.log)"
  TLIM=45m
fi
wc_log "YDEV $YDEV"
YOUT=$OUTD/out YPAR=$PARD YIN=$YIN150 YRESMD5=$RESMD5 \
  timeout --signal=TERM --kill-after=60 $TLIM shifter --image=$IMG python -u "$CODED/p7i2m1.py" > "$OUTD/solve.log" 2>&1
RC=$?; wc_log "p7i2m1.py exit $RC$([ $RC -eq 124 ] && echo " (hard timeout $TLIM: partial results in out/results.json)")"
grep -E '^\[.*(GATE |ABORT|INVESTIGATE|READING |LAG |CORR |SMOKE:|L=[0-9]+ Q:|P7I2M1 DONE)' "$OUTD/solve.log" | sed 's/^\[[^]]*\] //' | tee -a "$WC_P"
RC3=0                                                              # import subset check (run_a1late.sh)
LIST=$(cd "$CODED" && md5sum $(for f in $WC_FILES; do readlink -f $f; done) 2>/dev/null)
for f in $(grep -h 'import md5 ' "$OUTD"/solve.log 2>/dev/null | sed 's/.*import md5 \([0-9a-f]*\)  \(.*\)$/\1:\2/' | sort -u); do
  h=${f%%:*}; path=$(readlink -f "${f#*:}")
  want=$(echo "$LIST" | awk -v p="$path" '$2==p {print $1}')
  if [ "$h" != "$want" ]; then wc_log "IMPORT NOT IN LIST OR MD5 DIFFERS: $path ($h vs ${want:-absent})"; RC3=4; fi
done
wc_log "import subset check exit $RC3"
python3 -c "import json; r=json.load(open('$OUTD/out/results.json')); n=r.get('nonfinite_paths'); print('non-finite check not run (p7i2m1.py stopped before it)' if n is None else (('NONFINITE %d' % len(n)) if n else 'non-finite paths: 0')); print('FLAGS', r.get('flags'))" 2>&1 | tee -a "$WC_P"
wc_end || exit 5
[ $RC -eq 8 ] && { wc_log "INVESTIGATE: p7i2m1.py exit 8 (a gate not met, or non-finite values)"; exit 8; }
[ $RC -eq 0 ] && [ $RC3 -eq 0 ] || exit 6
grep -q 'P7I2M1 DONE .*complete=True' "$OUTD/solve.log" || wc_abort "p7i2m1.py did not end with P7I2M1 DONE complete=True"
if [ $SMK = 1 ]; then wc_log "P7I2M1 SMOKE OK"; else wc_log "P7I2M1 OK"; fi
