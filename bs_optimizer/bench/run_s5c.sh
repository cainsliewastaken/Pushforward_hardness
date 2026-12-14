#!/bin/bash
# S5COMMON wrapper (contract rev 1.5, active/inbox/2026-12-14_0219_propose-next_active.md, md5 ac4fb739435108c3d5916181102ae291;
# base rev 1.4).  rev 1.5: pins the new contract; RUN label s5c_readout15_ce_s5; prints "S5C SMOKE OK" after a passing
# WRAPPER-SMOKE readout (RUN PLAN 1's pass marker).  History follows.
# r17 (rev 1.4, TF32POOL): pins rev 1.4 (L35: pool md5 pinned, POOL MD5 MISMATCH ... INVESTIGATE, exit 8); the provenance grep keeps the
# POOL MD5 / TF32 FLAGS lines (must 3); S5C_SMOKE_POOL_MD5 (CPU smoke only, refused with GATE) forces the pool check to compare.
# r15 (rev 1.3): the readout REUSES the saved replay states (no replay): the replay dir must end with S5C REPLAY OK and be written by
# the same d6_onestep.py; s5c_readout.py itself changed (r14 -> r15), so its md5 is no longer required to match the replay's; the
# states are checked by md5 against the contract's pins inside s5c_readout.py (STATE MD5 MISMATCH, exit 6 via its exit 1).
# INVESTIGATE (non-finite, never rewritten) exits 8 here.  RUN label: s5c_readout13_ce_s5 (am4 W-I2).
# r14: sources wrap_common.sh (MACHINERY wrap_common v1): every refusal (args, smoke switch, OUT new or empty, runq owner, clean
# tree, repro_ok, contract, soap.py pin, the readout's replay-dir checks) runs BEFORE mkdir and the first provenance write
# (cam's r13 must, S5COMMON_code.md); S5C_WRAP_SMOKE is refused when GATE is set; repo and bench from this script's own location.
#   ./check_repro.sh            (once, this node, after the last bs_optimizer/bench commit; must print REPRO OK)
#   GATE=S5COMMON RUNQ_LOCK=<lane lock> YDEV=cuda YLOSS=ce YSEED=5 YLR=0.025 YK=600 ./runq.sh s5c_replay_ce_s5  ./run_s5c.sh replay  <DIR>
#   GATE=S5COMMON RUNQ_LOCK=<lane lock> ./runq.sh s5c_readout15_ce_s5 env YDEV=cuda YLOSS=ce YSEED=5 YLR=0.025 YK=600 ./run_s5c.sh readout <DIR> <OUT>
# replay writes <DIR>/states (d6_onestep.py's replay, called by s5c_readout.py; states 150,300,500,550) and ends with S5C REPLAY OK;
# readout refuses a <DIR> whose provenance does not end with S5C REPLAY OK from the same s5c_readout.py and d6_onestep.py.
# CPU smoke (RUN PLAN 1; login node, GATE unset): S5C_WRAP_SMOKE=1 CUDA_VISIBLE_DEVICES= YDEV=cpu YLOSS=ce ./run_s5c.sh replay <smoke DIR>,
#   then readout <smoke DIR> <smoke OUT>; cut sizes (s5c_readout.py's smoke CFG); runq and repro_ok stubbed with printed lines by
#   wrap_common (GPU-only). <DIR> and <OUT> are arguments, never defaults. No GPU free-memory check (small runs).
# Exit codes: 2 usage, 3 refusal/abort, 5 provenance changed, 6 s5c_readout.py failed, 8 INVESTIGATE (non-finite value).
set -u
. "$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd -P)/wrap_common.sh"
wc_init S5C
MODE=${1:-}
case "$MODE" in replay) OUTD=${2:-}; [ -n "$OUTD" ] || { echo "usage: run_s5c.sh replay <DIR>"; exit 2; }; SD=$OUTD/states; RD="";;
                readout) RD=${2:-}; OUTD=${3:-}; { [ -n "$RD" ] && [ -n "$OUTD" ]; } || { echo "usage: run_s5c.sh readout <DIR> <OUT>"; exit 2; }; SD=$RD/states;;
                *) echo "usage: run_s5c.sh replay <DIR> | readout <DIR> <OUT>"; exit 2;; esac
[ "${YLOSS:-}" = ce ] || { echo "YLOSS must be ce (MSE held)"; exit 2; }
[ "$WC_SMOKE" = 1 ] || [ "$YDEV" = cuda ] || wc_refuse "a gated run needs YDEV=cuda"
wc_refuse_on_gate SMOKE D6_SMOKE_FORCE_RHO D6_SMOKE_THETA_MD5 YD4SMOKE S5C_SMOKE_FORCE_NONFINITE S5C_SMOKE_POOL_MD5
CONMD5=ac4fb739435108c3d5916181102ae291
CONTRACT=bs_optimizer/active/inbox/2026-12-14_0219_propose-next_active.md
IMG=nersc/pytorch:26.01.01
SOAPPY=$SCRATCH/swin_long24/code/optimizer/bench/third_party/soap/soap.py
WC_FILES="run_s5c.sh wrap_common.sh s5c_readout.py d6_onestep.py d4_onestep.py stepgap.py diag.py repro_ok.sh gate_check.py check_repro.sh oh1.py bso.py yardstick_seq.py series.py rootR.py runq.sh"
WC_SCOPE="bs_optimizer/bench $CONTRACT"
# ---- refusals: nothing is created or written before wc_begin ----
wc_check_absent_or_empty "$OUTD"
wc_check_runq
wc_check_clean
wc_check_repro
wc_check_contract "$CONTRACT" "$CONMD5"
wc_check_pin "$SOAPPY" d90c23e2042f506e7f6919e286a5982f "soap.py"
wc_say "PINS OK (contract $CONMD5, soap.py d90c23e2)"
if [ "$MODE" = readout ]; then
  wc_check_grep "$RD/provenance_replay.txt" '^S5C REPLAY OK' "replay $RD does not end with S5C REPLAY OK"
  SELF=$(md5sum < "$WC_HERE/d6_onestep.py" | cut -c1-32)
  wc_check_grep "$RD/provenance_replay.txt" "^$SELF  d6_onestep.py\$" "replay $RD was not written by d6_onestep.py $SELF"
  wc_say "REPLAY DIR OK ($RD, same d6_onestep.py; states reused, checked by md5 in s5c_readout.py)"
fi
WC_INPUTS="$SOAPPY $SCRATCH/hn_logs/bso_OH1_v4_ce/summary_v4.txt ${REPRO_LOG:-}"
# ---- all checks passed: create, then write ----
wc_begin "$OUTD/provenance_$MODE.txt" "$OUTD"
wc_log "S5C $MODE (rev 1.5): CE seed 5, rate 0.025, K 600; label: 1 seed, CE only, single problem, 4 states, preliminary; independent numerator gbar_D (halves D1/D2); D3, D6-a, D6-b capped at 0.999 rho^_24; D6 rows at the derived ppool gain (BESTGAIN read it on OH1 v4 states, not on these)"
wc_log "image $(shifterimg lookup $IMG 2>/dev/null) ($IMG)"
export YDEV YLOSS YSEED=${YSEED:-5} YLR=${YLR:-0.025} YK=${YK:-600}
if [ "$WC_SMOKE" = 1 ]; then export S5C_WRAP_SMOKE=1 ${S5C_SMOKE_FORCE_NONFINITE:+S5C_SMOKE_FORCE_NONFINITE} ${S5C_SMOKE_POOL_MD5:+S5C_SMOKE_POOL_MD5} OMP_NUM_THREADS=${OMP_NUM_THREADS:-4} MKL_NUM_THREADS=${MKL_NUM_THREADS:-4}
  wc_log "WRAPPER SMOKE: cut sizes, GATE unset, YDEV=cpu (not a gated run)"
else unset S5C_WRAP_SMOKE SMOKE; fi
if [ "$MODE" = replay ]; then
  timeout --signal=TERM --kill-after=30 30m shifter --image=$IMG python -u s5c_readout.py replay "$SD" > "$OUTD/replay.log" 2>&1
  RC=$?; wc_log "s5c_readout.py replay exit $RC"
  grep -E '^(REPLAY OK|STATE MATCHES|STATE SAVED|REFERENCE MD5|REPLAY MISMATCH|INVESTIGATE|ALLDONE)' "$OUTD/replay.log" | tee -a "$WC_P"
else
  timeout --signal=TERM --kill-after=30 30m shifter --image=$IMG python -u s5c_readout.py readout "$SD" "$OUTD/out" > "$OUTD/readout.log" 2>&1
  RC=$?; wc_log "s5c_readout.py readout exit $RC"
  grep -E '^(CROSS-RUN RECORD|REPLAY MISMATCH|C_NUM|PAIR|D3 RECORD|D4 A3|S5C DONE|INVESTIGATE|OVERLAP|STATE MD5|POOL MD5|TF32 FLAGS)' "$OUTD/readout.log" | tee -a "$WC_P"   # code_r17 must 3
fi
wc_end || exit 5
[ $RC -eq 8 ] && { wc_log "INVESTIGATE: s5c_readout.py stopped with exit 8 (a non-finite value, or POOL MD5 MISMATCH; lines above)"; exit 8; }
[ $RC -eq 0 ] || exit 6
[ "$MODE" = replay ] && wc_log "S5C REPLAY OK"
[ "$MODE" = readout ] && wc_log "S5C OK"
[ "$MODE" = readout ] && [ "$WC_SMOKE" = 1 ] && wc_log "S5C SMOKE OK"
exit 0
