#!/bin/bash
# BGPRIOR.u1 wrapper (contract theory/inbox/BGPRIOR.u1.md, md5 f3d3cc961f3eb3ac05c683a1064cb351), on wrap_common.sh.
# Run by node/swarm/run_task.py (field gate, lane lock, check_repro), so no runq owner check.  Every refusal runs before any write.
#   ./run_bgpu1.sh replay ROOT      replays OH1 v4 CE arms 1 and 2 with the unchanged save hook; states in ROOT/states_ce/{a1,a2}
#                                   (arm 1 saves 59,60,99,100,299,300, stop 300; arm 2 saves 59,60,99,100, stop 100)
#   ./run_bgpu1.sh read   ROOT      bgpu1_read.py; writes ROOT/read/summary.json
# Gated: GATE=BGPRIOR.u1, YDEV=cuda.  CPU smoke: BG_WRAP_SMOKE=1, GATE unset, YDEV=cpu, CUDA_VISIBLE_DEVICES empty (sets
# BG_SMOKE=1; saves k-1, k = BG_SMOKE_K, default 12, per arm; ROOT may not be the gated one).
# The wrapper's own files: <ROOT>/states_ce_wrap/ (replay), <ROOT>/read_wrap/ (read).
# Exit: 0 BGPU1 OK ; 2 bad args ; 3 refused ; 5 provenance changed ; 6 a python step did not finish or GPU busy ; 8 INVESTIGATE.
set -u
. "$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd -P)/wrap_common.sh"
usage() { echo "usage: run_bgpu1.sh replay|read <ROOT>"; exit 2; }
[ $# -eq 2 ] || usage
MODE=$1; ROOT=${2%/}
case "$MODE" in replay|read) ;; *) usage;; esac
wc_init BG
[ "${YLOSS:-ce}" = ce ] || { echo "YLOSS must be ce"; exit 2; }
[ "${YSEED:-5}" = 5 ] || { echo "YSEED must be 5"; exit 2; }
CONMD5=f3d3cc961f3eb3ac05c683a1064cb351
CONTRACT=bs_optimizer/theory/inbox/BGPRIOR.u1.md
IMG=nersc/pytorch:26.01.01
SOAPPY=$SCRATCH/swin_long24/code/optimizer/bench/third_party/soap/soap.py
H=$SCRATCH/hn_logs
REF_CE1=$H/bso_OH1_v4_ce/ce_s5_a1.json; REF_CE2=$H/bso_OH1_v4_ce/ce_s5_a2.json
BGS=$H/bso_BESTGAIN/states_ce
ALIGN=$H/bso_BGPRIOR/align/summary.json
SD=$ROOT/states_ce; SWD=$ROOT/states_ce_wrap
if [ "$MODE" = replay ]; then WD=$SWD; NEW="$SD $SWD"; else WD=$ROOT/read_wrap; NEW="$ROOT/read $WD"; fi
WC_FILES="run_bgpu1.sh wrap_common.sh bgpu1_read.py bgprior_align.py signfit.py bestgain_grid.py bestgain_save.py mse_gap_onestep.py repro_ok.sh gate_check.py check_repro.sh runq.sh oh1.py bso.py yardstick_seq.py series.py rootR.py"
WC_SCOPE="bs_optimizer/bench $CONTRACT"

# ---- refusals: nothing is created or written before wc_begin ----
if [ "$WC_SMOKE" != 1 ]; then
  [ "$YDEV" = cuda ] || wc_refuse "a gated label needs YDEV=cuda"
  [ "${GATE:-}" = BGPRIOR.u1 ] || wc_refuse "a GPU label runs under GATE=BGPRIOR.u1 (node/swarm/run_task.py)"
else
  [ "$ROOT" != "$H/bso_BGPRIOR_u1" ] || wc_refuse "the smoke may not write to the gated root"
fi
wc_refuse_on_gate BG_SMOKE BG_SMOKE_K BG_POOLN BG_TRAINCHECK BG_WIN BG_T1_NBOOT
wc_check_clean
wc_check_contract "$CONTRACT" "$CONMD5"
wc_check_absent_or_empty $NEW
wc_check_repro
wc_check_pin "$SOAPPY" d90c23e2042f506e7f6919e286a5982f "soap.py"
if [ "$MODE" = replay ]; then
  wc_check_pin "$REF_CE1" 9827064c9ab612698a0f51db3d497da9 "ce_s5_a1.json"
  wc_check_pin "$REF_CE2" 2f8618a891582a1c0181b7f4e6efee4e "ce_s5_a2.json"
  INPUTS="$REF_CE1 $REF_CE2"
else
  RP=$SWD/provenance_replay.txt
  [ "$(tail -n 1 "$RP" 2>/dev/null)" = "BGPU1 OK" ] || wc_refuse "the replay's provenance does not end with BGPU1 OK ($RP): the plan is halted"
  for f in bestgain_save.py oh1.py; do
    SELF=$(md5sum < "$WC_HERE/$f" | cut -c1-32)
    wc_check_grep "$RP" "^$SELF  $f\$" "the replay behind $SD was not run with $f $SELF"
  done
  wc_say "REPLAY BEHIND OK ($SD)"
  INPUTS=""
  if [ "$WC_SMOKE" != 1 ]; then
    wc_check_pin "$BGS/a1/state_k60.pt" 68035a056ae92f34cad4a7cdae2b02a1
    wc_check_pin "$BGS/a1/state_k100.pt" d6130093471b1bd96ba3f732da5674d7
    wc_check_pin "$BGS/a1/state_k300.pt" a0c09d810c13beae23e1c70cf1abaaab
    wc_check_pin "$BGS/a2/state_k60.pt" c8c9f7ab9951922186bd94518a6b80ce
    wc_check_pin "$BGS/a2/state_k100.pt" 23636c3f2788f5d5cef367d36bfaff24
    wc_check_pin "$ALIGN" 7ca06ebbecd83b0033d070bef920deef "align/summary.json"
    INPUTS="$ALIGN $BGS/a1/state_k60.pt $BGS/a1/state_k100.pt $BGS/a1/state_k300.pt $BGS/a2/state_k60.pt $BGS/a2/state_k100.pt"
  fi
fi
wc_say "PINS OK (contract $CONMD5, soap.py d90c23e2, mode inputs)"
wc_check_gpu_mem 4096
WC_INPUTS="$SOAPPY $INPUTS ${REPRO_LOG:-}"
# ---- all checks passed: create, then write ----
wc_begin "$WD/provenance_$MODE.txt" "$WD"
wc_log "BGPRIOR.u1 $MODE: seed 5, ce; label: 1 seed, preliminary; capped steps are cap-set (at 0.999 rho^_32; an ESTIMATE of the edge of R)"
wc_log "image $(shifterimg lookup $IMG 2>/dev/null) ($IMG) ; check_repro log: ${REPRO_LOG:-none (smoke)}"
export YDEV YLOSS=ce YSEED=5
SMK=""
if [ "$WC_SMOKE" = 1 ]; then SMK=${BG_SMOKE_K:-12}; export BG_SMOKE=1 BG_SMOKE_K=$SMK OMP_NUM_THREADS=${OMP_NUM_THREADS:-4}; export MKL_NUM_THREADS=$OMP_NUM_THREADS
  wc_log "WRAPPER SMOKE (BG_SMOKE=1, cut sizes, save steps $((SMK - 1)),$SMK; not a gated run)"
else unset BG_SMOKE BG_SMOKE_K BG_POOLN BG_TRAINCHECK BG_WIN BG_T1_NBOOT; fi
RC=0
if [ "$MODE" = replay ]; then
  for arm in a1 a2; do
    if [ $arm = a1 ]; then REF=$REF_CE1; KSTOP=300; SV=59,60,99,100,299,300; else REF=$REF_CE2; KSTOP=100; SV=59,60,99,100; fi
    if [ -n "$SMK" ]; then KSTOP=$SMK; SV=$((SMK - 1)),$SMK; fi
    mkdir -p "$SD"
    timeout --signal=TERM --kill-after=30 20m shifter --image=$IMG python -u bestgain_save.py "$REF" 600 "$KSTOP" "$SV" "$SD/$arm" 2>&1 | tee "$WD/save_$arm.log"
    r=${PIPESTATUS[0]}
    grep -E '^(PROVENANCE|ARM|HOOK|HOOKED|RUN |REPLAY|SAVE|BESTGAIN|INVESTIGATE|STOP|NONFINITE)' "$WD/save_$arm.log" >> "$WC_P"
    wc_log "bestgain_save.py $arm exit $r"
    [ "$r" = 0 ] && grep -q '^SAVE OK' "$WD/save_$arm.log" || { RC=1; break; }
    grep -q '^REPLAY OK$' "$WD/save_$arm.log" || [ -n "$SMK" ] || { RC=1; break; }
  done
  LOGS="$WD/save_*.log"
else
  if [ -n "$SMK" ]; then ARGS=("$SD" "$ROOT/read"); else ARGS=("$SD" "$ROOT/read" "$BGS" "$ALIGN"); fi
  timeout --signal=TERM --kill-after=30 15m shifter --image=$IMG python -u bgpu1_read.py "${ARGS[@]}" 2>&1 | tee "$WD/read.log"
  r=${PIPESTATUS[0]}
  grep -E '^(PROVENANCE|CHECK|BGPU1|ROW|RECORD|OUTCOME|SMOKE|SAVE|U CHECK|INVESTIGATE|STOP|NONFINITE)' "$WD/read.log" >> "$WC_P"
  wc_log "bgpu1_read.py exit $r"
  [ "$r" = 0 ] && grep -q '^BGPU1 READ OK$' "$WD/read.log" || RC=1
  LOGS="$WD/read.log"
fi
wc_end || exit 5
if grep -qs '^INVESTIGATE' $LOGS; then wc_log "INVESTIGATE line(s) in a step log (see above): exit 8"; exit 8; fi
if grep -qsE '^NONFINITE [1-9]' $LOGS; then wc_log "NONFINITE: NaN-type value(s) printed in a step log (see above): exit 8"; exit 8; fi
[ $RC -eq 0 ] || exit 6
wc_log "BGPU1 OK"
exit 0
