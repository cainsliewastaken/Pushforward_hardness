#!/bin/bash
# BGPRIOR wrapper (contract active/inbox/2026-12-01_1415_active-admin-am4_BGPRIOR-rev5.md, text rev 9), on wrap_common.sh.
# Run by node/swarm/run_task.py (field gate, lane lock, check_repro), so no runq owner check.  Every refusal runs before any write.
#   ./run_bgprior.sh grid_ce_a2    <STATES_CE/a2> <OUT>                                  bestgain_grid.py unchanged, k 60,100
#   ./run_bgprior.sh align         <STATES_CE>    <OUT> <GRID_CE_A2>                     (smoke: no GRID_CE_A2)
#   ./run_bgprior.sh align_mse     <STATES_MSE>   <OUT> <ALIGN>
#   ./run_bgprior.sh replay_mse_a2 <STATES_A2>    <ALIGN> <ALIGN_MSE>                    conditional; reuses bgkstep_mse_a12's state
#   ./run_bgprior.sh grid_mse_a2   <STATES_A2>    <OUT> <ALIGN> <ALIGN_MSE>              conditional; k 100
#   ./run_bgprior.sh align_mse_a2  <STATES_A2>    <OUT> <GRID_MSE_A2> <ALIGN> <ALIGN_MSE>   conditional (M8)
# Gated: GATE=BGPRIOR, YDEV=cuda.  CPU smoke: BG_WRAP_SMOKE=1, GATE unset, YDEV=cpu, CUDA_VISIBLE_DEVICES empty (BG_SMOKE=1).
# The wrapper's own files go to <dir>_wrap/ (provenance_<mode>.txt and the step log).
# Exit: 0 BGPRIOR OK (or the not-run record) ; 2 bad args ; 3 refused ; 5 provenance changed ; 6 a python step did not finish or
#       GPU busy ; 8 INVESTIGATE.
set -u
. "$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd -P)/wrap_common.sh"
wc_init BG
MODE=${1:-}; [ $# -gt 0 ] && shift
usage() { echo "usage: run_bgprior.sh grid_ce_a2|align|align_mse|replay_mse_a2|grid_mse_a2|align_mse_a2 <dirs> (see the header)"; exit 2; }
need() { [ "$1" -ge "$2" ] && [ "$1" -le "$3" ] || usage; }
SD=""; OUTD=""; GRIDD=""; ALD=""; ALM=""; COND=0
case "$MODE" in
  grid_ce_a2) need $# 2 2; SD=$1; OUTD=$2; LOSSW=ce;;
  align) if [ "$WC_SMOKE" = 1 ]; then need $# 2 3; else need $# 3 3; fi; SD=$1; OUTD=$2; GRIDD=${3:-}; LOSSW=ce;;
  align_mse) need $# 3 3; SD=$1; OUTD=$2; ALD=$3; LOSSW=mse;;
  replay_mse_a2) need $# 3 3; SD=$1; ALD=$2; ALM=$3; LOSSW=mse; COND=1;;
  grid_mse_a2) need $# 4 4; SD=$1; OUTD=$2; ALD=$3; ALM=$4; LOSSW=mse; COND=1;;
  align_mse_a2) need $# 5 5; SD=$1; OUTD=$2; GRIDD=$3; ALD=$4; ALM=$5; LOSSW=mse; COND=1;;
  *) usage;;
esac
SD=${SD%/}; OUTD=${OUTD%/}; GRIDD=${GRIDD%/}; ALD=${ALD%/}; ALM=${ALM%/}
if [ "$MODE" = replay_mse_a2 ]; then WD="${SD}_wrap"; NEW="$WD $SD"; else WD="${OUTD}_wrap"; NEW="$WD $OUTD"; fi
[ "${YLOSS:-$LOSSW}" = "$LOSSW" ] || { echo "YLOSS must be $LOSSW for $MODE"; exit 2; }
YLOSS=$LOSSW
[ "${YSEED:-5}" = 5 ] || { echo "YSEED must be 5"; exit 2; }
CONMD5=f9721c2a9d7cd86389e5f17272744337
CONTRACT=bs_optimizer/active/inbox/2026-12-01_1415_active-admin-am4_BGPRIOR-rev5.md
IMG=nersc/pytorch:26.01.01
SOAPPY=$SCRATCH/swin_long24/code/optimizer/bench/third_party/soap/soap.py
H=$SCRATCH/hn_logs
REF_A2=$H/bso_OH1_v4_mse/mse_s5_a2.json; REF_A2_MD5=d9fc47f09453a96ba667dbbb1d802de3
BGK=$H/bso_BGKSTEP
WC_FILES="run_bgprior.sh wrap_common.sh bgprior_align.py signfit.py bestgain_grid.py bestgain_save.py mse_gap_onestep.py repro_ok.sh check_repro.sh oh1.py bso.py yardstick_seq.py series.py rootR.py"
WC_SCOPE="bs_optimizer/bench $CONTRACT"
ends_ok() { [ "$(tail -n 1 "$1" 2>/dev/null)" = "BGPRIOR OK" ]; }
chain() { ends_ok "$1" || wc_refuse "the earlier label's provenance does not end with BGPRIOR OK ($1): the plan is halted"; wc_say "CHAIN OK ($1)"; }

# ---- refusals: nothing is created or written before wc_begin ----
if [ "$WC_SMOKE" != 1 ]; then
  [ "$YDEV" = cuda ] || wc_refuse "a gated label needs YDEV=cuda"
  [ "${GATE:-}" = BGPRIOR ] || wc_refuse "a GPU label runs under GATE=BGPRIOR (node/swarm/run_task.py)"
fi
wc_refuse_on_gate BG_SMOKE BG_SMOKE_K BG_POOLN BG_TRAINCHECK BG_WIN BG_T1_NBOOT
wc_check_clean
wc_check_contract "$CONTRACT" "$CONMD5"
NOTRUN=0; COND_TEXT=""
# the task decision and part 3's condition, from the two part-1 summaries (signfit.py's rules; lineopt.json is not read)
cond_eval() {
  shifter --image=$IMG python -c '
import json, sys
sys.path.insert(0, sys.argv[1])
import signfit
a, b = (json.load(open(d + "/summary.json")) for d in sys.argv[2:4])
assert not a["smoke"] and not b["smoke"] and (a["mode"], b["mode"]) == ("align", "align_mse")
assert len(a["states"]) == 5 and len(b["states"]) == 2
d = signfit.task_decision(a["states"] + b["states"])
print("TASK DECISION over 7 states: %s ; CE outcome: %s ; MSE outcome: %s" % (d, a["outcome"], b["outcome"]))
print("PART3 %s" % ("yes" if signfit.part3_wanted(a["states"], b["states"]) else "no"))
' "$WC_HERE" "$ALD" "$ALM"
}
if [ "$WC_SMOKE" != 1 ]; then
  case "$MODE" in
    align) chain "${GRIDD}_wrap/provenance_grid_ce_a2.txt";;
    align_mse) chain "${ALD}_wrap/provenance_align.txt";;
  esac
  if [ "$COND" = 1 ]; then
    chain "${ALD}_wrap/provenance_align.txt"; chain "${ALM}_wrap/provenance_align_mse.txt"
    COND_TEXT=$(cond_eval) || wc_refuse "the part-3 condition could not be read from $ALD and $ALM"
    echo "$COND_TEXT"
    case "$COND_TEXT" in
      *"PART3 yes"*) ;;
      *"PART3 no"*) NOTRUN=1;;
      *) wc_refuse "no PART3 line from the condition";;
    esac
  fi
fi
wc_check_absent_or_empty $NEW
if [ "$NOTRUN" = 1 ]; then
  wc_begin "$WD/provenance_$MODE.txt" "$WD"
  wc_log "$COND_TEXT"
  wc_log "not run: (a) or indeterminate at every state, MSE not (a) throughout"
  exit 0
fi
wc_check_repro
wc_check_pin "$SOAPPY" d90c23e2042f506e7f6919e286a5982f "soap.py"
if [ "$WC_SMOKE" != 1 ]; then
  case "$MODE" in
    grid_mse_a2) chain "${SD}_wrap/provenance_replay_mse_a2.txt";;
    align_mse_a2) chain "${GRIDD}_wrap/provenance_grid_mse_a2.txt";;
  esac
fi
case "$MODE" in                                                     # the BESTGAIN replays behind the saved states
  grid_ce_a2) RP="$(dirname "$SD")_wrap/provenance_replay_ce.txt";;
  align) RP="${SD}_wrap/provenance_replay_ce.txt";;
  align_mse) RP="${SD}_wrap/provenance_replay_mse.txt";;
  *) RP="";;
esac
if [ -n "$RP" ]; then
  wc_check_grep "$RP" '^BESTGAIN OK' "the replay behind $SD does not end with BESTGAIN OK ($RP)"
  SELF=$(md5sum < "$WC_HERE/bestgain_save.py" | cut -c1-32)
  wc_check_grep "$RP" "^$SELF  bestgain_save.py\$" "the replay behind $SD was not written by bestgain_save.py $SELF"
  wc_say "REPLAY BEHIND OK ($SD)"
fi
if [ "$MODE" = replay_mse_a2 ]; then wc_check_pin "$REF_A2" $REF_A2_MD5 "mse_s5_a2.json"; fi
wc_say "PINS OK (contract $CONMD5, soap.py d90c23e2, mode inputs)"
wc_check_gpu_mem 4096
WC_INPUTS="$SOAPPY $REF_A2 ${REPRO_LOG:-}"
# ---- all checks passed: create, then write ----
wc_begin "$WD/provenance_$MODE.txt" "$WD"
wc_log "BGPRIOR $MODE: seed 5, $LOSSW; label: 1 seed, preliminary; capped steps are cap-set (at 0.999 rho^_32; an ESTIMATE of the edge of R)"
wc_log "image $(shifterimg lookup $IMG 2>/dev/null) ($IMG) ; check_repro log: ${REPRO_LOG:-none (smoke)}"
[ -n "$COND_TEXT" ] && wc_log "$COND_TEXT"
export YDEV YLOSS YSEED=5
SMK=""
if [ "$WC_SMOKE" = 1 ]; then export BG_SMOKE=1; SMK=${BG_SMOKE_K:-20}; export BG_SMOKE_K=$SMK; export OMP_NUM_THREADS=${OMP_NUM_THREADS:-4} MKL_NUM_THREADS=${MKL_NUM_THREADS:-4}
  wc_log "WRAPPER SMOKE (BG_SMOKE=1, cut sizes; not a gated run)"
else unset BG_SMOKE BG_SMOKE_K BG_POOLN BG_TRAINCHECK BG_WIN BG_T1_NBOOT; fi
TO="timeout --signal=TERM --kill-after=30 55m shifter --image=$IMG python -u"
RC=0
KEYS='^(PROVENANCE|POOL|SMOKE|SETS|U CHECK|SCALE CHECK|STATE|alpha_|ca_|dJ_|d01_|RULE|OUTCOME|a3b_|LINEOPT|FLOPS|ALIGN OK|INVESTIGATE|NONFINITE)'
align_step() {      # <python mode> <out> [ref]: the script's output goes to the run log in full (predict_score reads its keys)
  $TO bgprior_align.py "$1" "$SD" "$2" ${3:+"$3"} 2>&1 | tee "$WD/$MODE.log"
  local r=${PIPESTATUS[0]}
  grep -E "$KEYS" "$WD/$MODE.log" >> "$WC_P"
  wc_log "bgprior_align.py $1 exit $r"
  [ "$r" = 0 ] && grep -q '^ALIGN OK$' "$WD/$MODE.log" || RC=1
}
grid_step() {       # <k list>: the unchanged grid; gridcheck applies the const-arm rule and prints the run-log lines
  $TO bestgain_grid.py "$SD" "$OUTD" "$1" > "$WD/grid.log" 2>&1
  local r=$?
  wc_log "bestgain_grid.py $1 exit $r ($WD/grid.log)"
  $TO bgprior_align.py gridcheck "$SD" "$OUTD" "$1" "$WD/grid.log" "$r" 2>&1 | tee "$WD/gridcheck.out"
  local c=${PIPESTATUS[0]}
  grep -E '^(PROVENANCE|STATE|SETS|GRID OK|gbest_|  k=|FLOPS|INVESTIGATE|NONFINITE)' "$WD/gridcheck.out" >> "$WC_P"
  wc_log "gridcheck exit $c"
  [ "$c" = 0 ] && grep -q '^GRID OK$' "$WD/gridcheck.out" || RC=1
}
case "$MODE" in
  grid_ce_a2) grid_step 60,100;;
  grid_mse_a2) grid_step "${SMK:-100}";;            # smoke: the cut replay's save step
  align) align_step align "$OUTD" "$GRIDD";;
  align_mse) align_step align_mse "$OUTD" "$ALD";;              # ALIGN: the script reads its lineopt.json for the a3b key only
  align_mse_a2) align_step align_mse_a2 "$OUTD" "$GRIDD";;
  replay_mse_a2)
    REUSED=0
    if [ "$WC_SMOKE" != 1 ] && [ -d "$BGK" ] && grep -rqxF 'BGKSTEP OK (bgkstep_mse_a12)' "$BGK" 2>/dev/null; then
      while read -r f; do
        d=$(dirname "$f")
        grep -rqxF 'REPLAY OK' "$d" "${d}_wrap" 2>/dev/null || continue
        if $TO bgprior_align.py keycheck "$d" 100 $REF_A2_MD5 > "$WD/keycheck.log" 2>&1; then
          grep '^KEYCHECK' "$WD/keycheck.log" | tee -a "$WC_P"
          mkdir -p "$SD" && cp "$d/state_k100.pt" "$d/pools.pt" "$SD/" || { RC=1; break; }
          wc_log "$(cd "$SD" && md5sum state_k100.pt pools.pt)"
          wc_log "REUSE bgkstep_mse_a12"; wc_log "REPLAY OK"; wc_log "SAVE OK"
          REUSED=1; break
        fi
      done < <(find "$BGK" -name state_k100.pt 2>/dev/null | sort)
    fi
    if [ $REUSED = 0 ] && [ $RC -eq 0 ]; then
      KS=${SMK:-100}
      $TO bestgain_save.py "$REF_A2" 600 "$KS" "$KS" "$SD" 2>&1 | tee "$WD/save.log"
      r=${PIPESTATUS[0]}
      grep -E '^(PROVENANCE|ARM|HOOK|HOOKED|RUN |REPLAY|POOL|SAVE|BESTGAIN|INVESTIGATE|STOP|NONFINITE)' "$WD/save.log" >> "$WC_P"
      wc_log "bestgain_save.py exit $r"
      [ "$r" = 0 ] && grep -q '^SAVE OK' "$WD/save.log" || RC=1
      grep -q '^REPLAY OK$' "$WD/save.log" || [ -n "$SMK" ] || RC=1
    fi;;
esac
wc_end || exit 5
if grep -qs '^INVESTIGATE' "$WD"/align*.log "$WD"/save.log "$WD"/gridcheck.out; then wc_log "INVESTIGATE line(s) in a step log (see above): exit 8"; exit 8; fi
if grep -qsE '^NONFINITE [1-9]' "$WD"/*.log "$WD"/gridcheck.out; then wc_log "NONFINITE: NaN-type value(s) printed in a step log (see above): exit 8"; exit 8; fi
[ $RC -eq 0 ] || exit 6
wc_log "BGPRIOR OK"
exit 0
