#!/bin/bash
# BESTGAIN wrapper r15 (contract active/inbox/2026-11-30_1832_theory-admin_BESTGAIN-rev1.4.md, md5 823d8b5f5dfe6a346a58260072e2529d).
# r15: sources wrap_common.sh (MACHINERY wrap_common v1): every refusal (args, smoke switch, output dirs new or empty, runq owner,
# clean tree, repro_ok, contract, soap.py and mode pins, the grid's replay-behind checks, GPU free memory) runs BEFORE any mkdir or
# provenance write; BG_WRAP_SMOKE is refused when GATE is set (wc_init); repo and bench from this script's own location.
#   T0 + T1, login CPU, no GPU, no runq, not gated (contract L33-L36):
#     YDEV=cpu CUDA_VISIBLE_DEVICES= ./run_bestgain.sh t0 <OUT dir>
#   M1, gated login GPU (each label < 1 h, CHARTER L415; check_repro first):
#     GATE=BESTGAIN RUNQ_LOCK=<lane lock> YDEV=cuda YLOSS=mse YSEED=5 ./runq.sh bestgain_replay_mse ./run_bestgain.sh replay_mse <STATES dir>
#     GATE=BESTGAIN RUNQ_LOCK=<lane lock> YDEV=cuda YLOSS=ce  YSEED=5 ./runq.sh bestgain_replay_ce  ./run_bestgain.sh replay_ce  <STATES dir>
#     GATE=BESTGAIN RUNQ_LOCK=<lane lock> YDEV=cuda YLOSS=mse YSEED=5 ./runq.sh bestgain_grid_mse   ./run_bestgain.sh grid_mse   <STATES dir> <OUT dir>
#     GATE=BESTGAIN RUNQ_LOCK=<lane lock> YDEV=cuda YLOSS=ce  YSEED=5 ./runq.sh bestgain_grid_ce    ./run_bestgain.sh grid_ce    <STATES dir> <OUT dir>
#   replay_mse: OH1 v4 MSE arm 1 (mse_s5_a1.json a0bf2041), K 600, stop after 300, saves 100,300 -> <STATES dir>
#   replay_ce:  OH1 v4 CE arm 1 (ce_s5_a1.json 9827064c) K 600 stop 300 saves 60,100,300 -> <STATES dir>/a1 ;
#               arm 2 (ce_s5_a2.json 2f8618a8) K 600 stop 100 saves 60,100 -> <STATES dir>/a2
#   grid_mse: states 100,300 of <STATES dir> ; grid_ce: states 60,100,300 of <STATES dir>/a1 (contract L40: 3 CE states)
# The wrapper's own files go to a sibling <dir>_wrap/ (provenance_<mode>.txt and the step logs).
# Wrapper smoke only (BG_WRAP_SMOKE=1, GATE unset, YDEV=cpu, CUDA_VISIBLE_DEVICES empty): BG_SMOKE=1 (cut sizes; the save and stop
# step become BG_SMOKE_K, default 20); runq and repro_ok stubbed with printed lines by wrap_common.
# Exit: 0 BESTGAIN OK ; 2 bad args ; 3 refused (ABORT, nothing written) ; 5 provenance changed ; 6 a python step failed or GPU busy ;
#       8 INVESTIGATE (a step printed INVESTIGATE: non-finite scale or rho^, a failed check, T0's contradiction).
set -u
. "$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd -P)/wrap_common.sh"
wc_init BG
MODE=${1:-}; [ $# -gt 0 ] && shift
case "$MODE" in
  t0) OUTD=${1:-}; [ -n "$OUTD" ] || { echo "usage: run_bestgain.sh t0 <OUT dir>"; exit 2; }; WD="${OUTD%/}_wrap"; LOSSW=mse; NEW="$WD $OUTD";;
  replay_mse) SD=${1:-}; [ -n "$SD" ] || { echo "usage: run_bestgain.sh replay_mse <STATES dir>"; exit 2; }; WD="${SD%/}_wrap"; LOSSW=mse; NEW="$WD $SD";;
  replay_ce) SD=${1:-}; [ -n "$SD" ] || { echo "usage: run_bestgain.sh replay_ce <STATES dir>"; exit 2; }; WD="${SD%/}_wrap"; LOSSW=ce; NEW="$WD $SD";;
  grid_mse|grid_ce) SD=${1:-}; OUTD=${2:-}; { [ -n "$SD" ] && [ -n "$OUTD" ]; } || { echo "usage: run_bestgain.sh $MODE <STATES dir> <OUT dir>"; exit 2; }
    WD="${OUTD%/}_wrap"; LOSSW=${MODE#grid_}; NEW="$WD $OUTD";;
  *) echo "mode must be t0|replay_mse|replay_ce|grid_mse|grid_ce"; exit 2;;
esac
[ "${YLOSS:-$LOSSW}" = "$LOSSW" ] || { echo "YLOSS must be $LOSSW for $MODE"; exit 2; }
YLOSS=$LOSSW
CONMD5=823d8b5f5dfe6a346a58260072e2529d
CONTRACT=bs_optimizer/active/inbox/2026-11-30_1832_theory-admin_BESTGAIN-rev1.4.md
IMG=nersc/pytorch:26.01.01
SOAPPY=$SCRATCH/swin_long24/code/optimizer/bench/third_party/soap/soap.py
H=$SCRATCH/hn_logs
REF_MSE=$H/bso_OH1_v4_mse/mse_s5_a1.json; REF_CE1=$H/bso_OH1_v4_ce/ce_s5_a1.json; REF_CE2=$H/bso_OH1_v4_ce/ce_s5_a2.json
GB=$H/bso_MSEgap_B; T0S=$GB/mse_s5_gapB_states; T0J=$GB/mse_s5_gapB_onestep/onestep.json
WC_FILES="run_bestgain.sh wrap_common.sh bestgain_t0.py bestgain_save.py bestgain_grid.py mse_gap_onestep.py repro_ok.sh gate_check.py check_repro.sh oh1.py bso.py yardstick_seq.py series.py rootR.py runq.sh"
WC_SCOPE="bs_optimizer/bench $CONTRACT"
# ---- refusals: nothing is created or written before wc_begin ----
if [ "$MODE" = t0 ]; then [ "$YDEV" = cpu ] || wc_refuse "t0 is the login-CPU stage (YDEV=cpu, contract L33)"
elif [ "$WC_SMOKE" != 1 ]; then [ "$YDEV" = cuda ] || wc_refuse "a gated M1 label needs YDEV=cuda"; fi
wc_refuse_on_gate BG_SMOKE BG_SMOKE_K BG_POOLN BG_T0_NS BG_TRAINCHECK BG_T1_NBOOT BG_WIN   # r16: cam r15 should
wc_check_absent_or_empty $NEW
if [ "$MODE" != t0 ]; then wc_check_runq; fi
wc_check_clean
if [ "$MODE" != t0 ]; then wc_check_repro; fi
wc_check_contract "$CONTRACT" "$CONMD5"
wc_check_pin "$SOAPPY" d90c23e2042f506e7f6919e286a5982f "soap.py"
case "$MODE" in
  t0) wc_check_pin "$T0J" 24bb13f09d86b68d4d1141191e80d7d9;;
  replay_mse) wc_check_pin "$REF_MSE" a0bf2041cd0c170d2de88d482634c52c;;
  replay_ce) wc_check_pin "$REF_CE1" 9827064c9ab612698a0f51db3d497da9; wc_check_pin "$REF_CE2" 2f8618a891582a1c0181b7f4e6efee4e;;
esac
wc_say "PINS OK (contract $CONMD5, soap.py d90c23e2, mode inputs)"
if [ "${MODE#grid}" != "$MODE" ]; then
  RP="${SD%/}_wrap/provenance_replay_${LOSSW}.txt"; [ "$LOSSW" = ce ] && RP="$(dirname "${SD%/}")_wrap/provenance_replay_ce.txt"
  wc_check_grep "$RP" '^BESTGAIN OK' "the replay behind $SD does not end with BESTGAIN OK ($RP)"
  SELF=$(md5sum < "$WC_HERE/bestgain_save.py" | cut -c1-32)
  wc_check_grep "$RP" "^$SELF  bestgain_save.py\$" "the replay behind $SD was not written by bestgain_save.py $SELF"
  wc_say "REPLAY BEHIND OK ($SD, same bestgain_save.py $SELF)"
fi
if [ "$MODE" != t0 ]; then wc_check_gpu_mem 4096; fi           # D3 S1 convention; skipped on CPU; the lane's GPU (exit 6)
WC_INPUTS="$SOAPPY $REF_MSE $REF_CE1 $REF_CE2 $T0J ${REPRO_LOG:-}"
# ---- all checks passed: create, then write ----
wc_begin "$WD/provenance_$MODE.txt" "$WD"
wc_log "BESTGAIN $MODE: seed 5, $LOSSW; label: 1 seed, preliminary; capped steps are cap-set (at 0.999 rho^_32; the cap an ESTIMATE of the edge of R)"
wc_log "image $(shifterimg lookup $IMG 2>/dev/null) ($IMG) ; check_repro log: ${REPRO_LOG:-none (t0 or smoke)}"
export YDEV YLOSS YSEED=${YSEED:-5}
SMK=""
if [ "$WC_SMOKE" = 1 ]; then export BG_SMOKE=1; SMK=${BG_SMOKE_K:-20}; export OMP_NUM_THREADS=${OMP_NUM_THREADS:-4} MKL_NUM_THREADS=${MKL_NUM_THREADS:-4}
  wc_log "WRAPPER SMOKE (BG_SMOKE=1, cut sizes, stop/save step $SMK; not a gated run)"
else unset BG_SMOKE BG_SMOKE_K BG_POOLN BG_T0_NS BG_TRAINCHECK BG_T1_NBOOT BG_WIN; fi
if [ "$MODE" = t0 ]; then export CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=${OMP_NUM_THREADS:-4}; fi
TO="timeout --signal=TERM --kill-after=30 55m shifter --image=$IMG python -u"
RC=0
run() { local lg=$1; shift; $TO "$@" > "$lg" 2>&1; local r=$?; wc_log "$1 $2 exit $r ($lg)"; return $r; }
case "$MODE" in
  t0)
    run "$WD/t0.log" bestgain_t0.py t0 "$T0S" "$T0J" "${OUTD%/}/t0" || RC=1
    grep -E '^(INPUT|POOL|T0 |  C[123]|INVESTIGATE|STOP|NONFINITE)' "$WD/t0.log" | tee -a "$WC_P"
    run "$WD/t1.log" bestgain_t0.py t1 "$T0S" "${OUTD%/}/t1" || RC=1
    grep -E '^(T1 |STOP|INVESTIGATE|NONFINITE)' "$WD/t1.log" | tee -a "$WC_P"
    grep -q '^T0 DONE' "$WD/t0.log" && grep -q '^T1 DONE' "$WD/t1.log" || RC=1;;
  replay_mse)
    KS=${SMK:-300}; SV=${SMK:-100,300}
    run "$WD/save.log" bestgain_save.py "$REF_MSE" 600 "$KS" "$SV" "$SD" || RC=1
    grep -E '^(PROVENANCE|ARM|HOOK|HOOKED|RUN |REPLAY|POOL|SAVE|BESTGAIN|INVESTIGATE|STOP|NONFINITE)' "$WD/save.log" | tee -a "$WC_P"
    grep -q '^REPLAY OK' "$WD/save.log" || [ -n "$SMK" ] || RC=1
    grep -q '^SAVE OK' "$WD/save.log" || RC=1;;
  replay_ce)
    KS1=${SMK:-300}; SV1=${SMK:-60,100,300}; KS2=${SMK:-100}; SV2=${SMK:-60,100}
    run "$WD/save_a1.log" bestgain_save.py "$REF_CE1" 600 "$KS1" "$SV1" "${SD%/}/a1" || RC=1
    run "$WD/save_a2.log" bestgain_save.py "$REF_CE2" 600 "$KS2" "$SV2" "${SD%/}/a2" || RC=1
    for f in save_a1 save_a2; do
      grep -E '^(PROVENANCE|ARM|HOOK|HOOKED|RUN |REPLAY|SAVE|BESTGAIN|INVESTIGATE|STOP|NONFINITE)' "$WD/$f.log" | tee -a "$WC_P"
      grep -q '^REPLAY OK' "$WD/$f.log" || [ -n "$SMK" ] || RC=1
      grep -q '^SAVE OK' "$WD/$f.log" || RC=1
    done;;
  grid_mse|grid_ce)
    if [ "$MODE" = grid_mse ]; then GK=${SMK:-100,300}; else GK=${SMK:-60,100,300}; fi
    run "$WD/grid.log" bestgain_grid.py "$SD" "$OUTD" "$GK" || RC=1
    grep -E '^(PROVENANCE|POOL|SMOKE|STATE|SETS|  design scale|  cap2|  \(i\)|    ghat|  \(ii\)|  S6|S6|FLOPS|GRID OK|INVESTIGATE|NONFINITE|non-finite)' "$WD/grid.log" | tee -a "$WC_P"
    grep -q '^GRID OK' "$WD/grid.log" || RC=1;;
esac
wc_end || exit 5
if grep -qs '^INVESTIGATE' "$WD"/*.log; then wc_log "INVESTIGATE line(s) in a step log (see above): exit 8"; exit 8; fi   # cam S1
if grep -qsE '^NONFINITE [1-9]' "$WD"/*.log; then wc_log "NONFINITE: NaN-type value(s) printed in a step log (see above): exit 8"; exit 8; fi   # r16: cam r15 MUST 3
[ $RC -eq 0 ] || exit 6
wc_log "BESTGAIN OK"
exit 0
