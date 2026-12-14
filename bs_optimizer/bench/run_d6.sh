#!/bin/bash
# D6 wrapper r50 (contract active/inbox/2026-11-30_1938_active-admin_D6-GN-diag-transport-rev4.8.md, md5 c82b7b9872ea5f962ab28a6b129ee5f4).
# Sources wrap_common.sh (v1): every refusal runs BEFORE any mkdir or provenance write; repo and bench from this script's location.
# Rev 4.8 reads the rev 4.6 replay states (no replay): <STATES dir> = $SCRATCH/hn_logs/bso_D6/d6_replay_ce_s5/states (md5-pinned).
#   RUN PLAN 1 (login CPU, outside the GPU gate; quick):
#     YDEV=cpu CUDA_VISIBLE_DEVICES= YLOSS=ce ./run_d6.sh test <STATES dir> <TEST dir>          -> D6 TEST OK outcome=T1|T2|T3
#   RUN PLAN 2 (GPU node, gated; only after T1 or T2):
#     GATE=D6 RUNQ_LOCK=<lane lock> YDEV=cuda YLOSS=ce YSEED=5 YLR=0.025 YK=600 ./runq.sh d6_onestep48_ce_s5 \
#         ./run_d6.sh onestep <STATES dir> <OUT dir> <TEST dir>                                     -> D6 OK
#   Wrapper smoke: D6_WRAP_SMOKE=1 YDEV=cpu CUDA_VISIBLE_DEVICES= (GATE unset): SMOKE=1 cut sizes; runq/repro_ok stubbed.
# Exit codes: 2 usage, 3 refusal/abort, 5 provenance changed, 6 d6_onestep.py failed, 8 INVESTIGATE (non-finite; never rewritten).
set -u
. "$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd -P)/wrap_common.sh"
wc_init D6
SMK=$WC_SMOKE
MODE=${1:-}; SD=${2:-}; OUTD=${3:-}; TD=${4:-}
case "$MODE" in test) [ -n "$SD" ] && [ -n "$OUTD" ] || { echo "usage: run_d6.sh test <STATES dir> <TEST dir>"; exit 2; };;
                onestep) [ -n "$SD" ] && [ -n "$OUTD" ] && [ -n "$TD" ] || { echo "usage: run_d6.sh onestep <STATES dir> <OUT dir> <TEST dir>"; exit 2; };;
                *) echo "mode must be test or onestep (rev 4.8 reads the rev 4.6 replay states; no replay mode)"; exit 2;; esac
[ "${YLOSS:-}" = ce ] || { echo "YLOSS must be ce (MSE held for MSEgap)"; exit 2; }
wc_refuse_on_gate SMOKE D6_SMOKE_FORCE_RHO D6_SMOKE_THETA_MD5 D6_SMOKE_FORCE_ETAD_NEG D6_SMOKE_FORCE_DEC_NEG D6_SMOKE_FORCE_T1 YD6NUM YSTATES_MD5
CONMD5=c82b7b9872ea5f962ab28a6b129ee5f4
CONTRACT=bs_optimizer/active/inbox/2026-11-30_1938_active-admin_D6-GN-diag-transport-rev4.8.md
IMG=nersc/pytorch:26.01.01
SOAPPY=$SCRATCH/swin_long24/code/optimizer/bench/third_party/soap/soap.py
REPLAY_CODE=3798cd92db19f40ff355d1a233ea1d10
S150=5cdec3c8e22cdb2cd93a933d38d86dd5; S500=67f6af5b753ed3e6d8d4902bdd52e6dd
WC_CONTRACT=$CONTRACT
WC_FILES="run_d6.sh wrap_common.sh d6_onestep.py repro_ok.sh gate_check.py check_repro.sh oh1.py bso.py yardstick_seq.py series.py rootR.py runq.sh"
WC_SCOPE="bs_optimizer/bench $CONTRACT"
# ---- refusals: nothing is created or written before wc_begin ----
wc_check_absent_or_empty "$OUTD"
if [ "$MODE" = test ]; then
  [ "$YDEV" = cpu ] || wc_refuse "the TEST is a login-CPU step (YDEV=cpu)"
  [ -z "${GATE:-}" ] || wc_refuse "the TEST runs outside the GPU gate (GATE unset)"
  wc_say "TEST mode: login CPU, outside the GPU gate (no runq lane, no check_repro)"
else
  [ $SMK = 1 ] || [ "$YDEV" = cuda ] || wc_refuse "a gated readout needs YDEV=cuda"
  wc_check_runq
fi
wc_check_clean
[ "$MODE" = onestep ] && wc_check_repro
wc_check_contract "$CONTRACT" "$CONMD5"
wc_check_pin "$SOAPPY" d90c23e2042f506e7f6919e286a5982f "soap.py"
wc_check_pin "${SD%/}/state_k150.pt" $S150 "state_k150.pt"
wc_check_pin "${SD%/}/state_k500.pt" $S500 "state_k500.pt"
RP="${SD%/}_wrap/provenance_replay.txt"
wc_check_grep "$RP" '^D6 OK' "replay $SD does not end with D6 OK"
wc_check_grep "$RP" "^$REPLAY_CODE  (.*/)?d6_onestep.py\$" "replay $SD was not written by d6_onestep.py $REPLAY_CODE"
wc_say "PINS OK (contract $CONMD5, soap.py d90c23e2, states k150 $S150 k500 $S500, replay code $REPLAY_CODE)"
SELF=$(md5sum < d6_onestep.py | cut -c1-32)
if [ "$MODE" = onestep ]; then
  TP="${TD%/}/provenance.txt"
  wc_check_grep "$TP" '^D6 TEST OK' "TEST $TD does not end with D6 TEST OK"
  wc_check_grep "$TP" "^$SELF  (.*/)?d6_onestep.py\$" "TEST $TD was not run with d6_onestep.py $SELF"
  if grep -Eq '^ETAD TEST DONE outcome=T3' "$TP"; then
    wc_refuse "TEST outcome T3: no GPU readout (contract Routing): $(grep -o 'MISS-ROUTED.*' "$TP" | head -1)"; fi
  NUM=$(grep -Eo '^ETAD TEST DONE outcome=T[12]' "$TP" | head -1 | sed 's/.*=//')
  [ -n "$NUM" ] || wc_refuse "TEST $TD has no outcome=T1|T2 line"
  # r49 (cam S1): the TEST is bound by its run_d6.sh md5, its states md5s and its etad_test.json (outcome read from the json)
  RSELF=$(md5sum < run_d6.sh | cut -c1-32)
  wc_check_grep "$TP" "^$RSELF  (.*/)?run_d6.sh\$" "TEST $TD was not run with run_d6.sh $RSELF"
  wc_check_grep "$TP" "^$S150  .*state_k150.pt\$" "TEST $TD did not read state_k150.pt $S150"
  wc_check_grep "$TP" "^$S500  .*state_k500.pt\$" "TEST $TD did not read state_k500.pt $S500"
  TJ="${TD%/}/out/etad_test.json"
  [ -f "$TJ" ] || wc_refuse "TEST $TD has no out/etad_test.json"
  JNUM=$(grep -Eo '"outcome": *"T[123]"' "$TJ" | head -1 | grep -Eo 'T[123]')
  [ "$JNUM" = "$NUM" ] || wc_refuse "TEST outcome in etad_test.json ($JNUM) differs from its provenance line ($NUM)"
  TJMD5=$(md5sum < "$TJ" | cut -c1-32)
  wc_say "TEST OK ($TD, outcome $NUM from etad_test.json $TJMD5, same d6_onestep.py $SELF, run_d6.sh $RSELF, states $S150 $S500)"
  wc_check_gpu_mem 4096
fi
WC_INPUTS="$SOAPPY ${SD%/}/state_k150.pt ${SD%/}/state_k500.pt $RP ${REPRO_LOG:-}"
[ "$MODE" = onestep ] && WC_INPUTS="$WC_INPUTS ${TD%/}/out/etad_test.json ${TD%/}/provenance.txt"
# ---- all checks passed: create, then write ----
wc_begin "${OUTD%/}/provenance.txt" "$OUTD"
wc_log "D6 $MODE: CE seed 5, rate 0.025, K 600; label: 1 seed, 2 states, preliminary; steps at 0.999*rho^_24 are cap-set (may have left R)"
export YLOSS YSEED=${YSEED:-5} YLR=${YLR:-0.025} YK=${YK:-600} YSTATES_MD5="150:$S150,500:$S500"
if [ $SMK = 1 ]; then
  export SMOKE=1 OMP_NUM_THREADS=${OMP_NUM_THREADS:-4} MKL_NUM_THREADS=${MKL_NUM_THREADS:-4}; wc_log "WRAPPER SMOKE (SMOKE=1, cut sizes; not a gated run)"
else
  unset SMOKE D6_SMOKE_FORCE_RHO D6_SMOKE_THETA_MD5
fi
if [ "$MODE" = test ]; then
  export OMP_NUM_THREADS=${OMP_NUM_THREADS:-4} MKL_NUM_THREADS=${MKL_NUM_THREADS:-4}
  timeout --signal=TERM --kill-after=30 30m shifter --image=$IMG python -u d6_onestep.py etad_test "$SD" "${OUTD%/}/out" > "${OUTD%/}/test.log" 2>&1
  RC=$?; wc_log "d6_onestep.py etad_test exit $RC"
  grep -E '^(STATE|SETTINGS|ETAD|INVESTIGATE|OVERLAP|MISS-ROUTED|ALLDONE)' "${OUTD%/}/test.log" | tee -a "$WC_P"
else
  export YD6NUM=$NUM
  timeout --signal=TERM --kill-after=30 30m shifter --image=$IMG python -u d6_onestep.py onestep "$SD" "${OUTD%/}/out" > "${OUTD%/}/onestep.log" 2>&1
  RC=$?; wc_log "d6_onestep.py onestep exit $RC (numerator $NUM)"
  grep -E '^(STATE|SETTINGS|PERSEQ|ONESTEP|ETAD_NONPOS|ZTEST|GUARD|BRANCH|MISS-ROUTED|INVESTIGATE|OVERLAP|ALLDONE)' "${OUTD%/}/onestep.log" | tee -a "$WC_P"
fi
wc_end || exit 5
[ $RC -eq 8 ] && exit 8
[ $RC -eq 0 ] || exit 6
if [ "$MODE" = test ]; then wc_log "D6 TEST OK"; else wc_log "D6 OK"; fi
