#!/bin/bash
# BGKSTEP wrapper (contract active/inbox/2026-12-01_1320_active-admin-am4_BGKSTEP-rev2.md, md5 39000479615a09dc4cf25068d97f3655).
#   ./run_bgk.sh <label> <output root>          writes <root>/<label>/ (new or empty): provenance.txt, run.log, out/
# Sources wrap_common.sh: every refusal runs BEFORE any mkdir or write. No wc_check_runq (the launcher is node/swarm/run_task.py).
#   YDEV=cpu CUDA_VISIBLE_DEVICES= YSMOKE=1 ./run_bgk.sh bgkstep_smoke $SCRATCH/hn_logs/bso_BGKSTEP_smoke
#   YDEV=cuda YLOSS=<mse|ce> YSEED=5 ./run_bgk.sh <label> $SCRATCH/hn_logs/bso_BGKSTEP
# Plan order (each label needs every earlier one's pass marker, and the smoke at <root>_smoke with the same source md5s):
#   bgkstep_smoke, bgkstep_mse_a12, bgkstep_ce_run, bgkstep_mse_read_a2, bgkstep_mse_read_a1, bgkstep_mse_a3a,
#   bgkstep_mse_a3b (replays steps 1-50 from a3a's md5-pinned output), bgkstep_mse_read_a3, bgkstep_ce_read, bgkstep_mse_a4 (conditional: n_free_vs_same_neg_A1+A2+A3 >= 2 at the three MSE
#   readout labels, contract §"Choices" 2; otherwise it prints BGKSTEP SKIPPED and exits 0)
# Exit: 0 BGKSTEP OK (or SKIPPED) ; 2 bad args ; 3 refused (nothing written) ; 5 provenance changed ; 6 python failed or GPU busy ;
#       8 INVESTIGATE (a step printed INVESTIGATE or a NaN-type value).
set -u
set -o pipefail
usage() { echo "usage: run_bgk.sh <label> <output root>"; exit 2; }
[ $# -eq 2 ] && [ -n "$1" ] && [ -n "$2" ] || usage
LABEL=$1
ROOT=$(realpath -m -- "$2") || usage
. "$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd -P)/wrap_common.sh"
wc_init BGK
ORDER="bgkstep_mse_a12 bgkstep_ce_run bgkstep_mse_read_a2 bgkstep_mse_read_a1 bgkstep_mse_a3a bgkstep_mse_a3b bgkstep_mse_read_a3 bgkstep_ce_read bgkstep_mse_a4"
# spec <label>: LOSSW ; KIND run|read ; ARMS (run: arm list) ; SRC (run: label whose outputs are read, or empty;
# read: "ARM:label ...") ; MEM (MiB) ; PART (first|second: the MSE A3 parts) ; REPLAY (label the second part replays)
spec() {
  SRC=""; MEM=6144; LOSSW=mse; PART=""; REPLAY=""
  case "$1" in
    bgkstep_mse_a12) KIND=run; ARMS=A1,A2;;
    bgkstep_ce_run) KIND=run; ARMS=A1,A2,A3,A4; LOSSW=ce; MEM=4096;;
    bgkstep_mse_read_a2) KIND=read; ARMS=A2; SRC="A2:bgkstep_mse_a12";;
    bgkstep_mse_read_a1) KIND=read; ARMS=A1; SRC="A1:bgkstep_mse_a12";;
    bgkstep_mse_a3a) KIND=run; ARMS=A3; PART=first;;
    bgkstep_mse_a3b) KIND=run; ARMS=A3; SRC=bgkstep_mse_a12; PART=second; REPLAY=bgkstep_mse_a3a;;
    bgkstep_mse_read_a3) KIND=read; ARMS=A3; SRC="A3:bgkstep_mse_a3a A3:bgkstep_mse_a3b";;
    bgkstep_ce_read) KIND=read; ARMS=A1,A2,A3; SRC="A1:bgkstep_ce_run A2:bgkstep_ce_run A3:bgkstep_ce_run"; LOSSW=ce; MEM=4096;;
    bgkstep_mse_a4) KIND=run; ARMS=A4; SRC=bgkstep_mse_a12;;
    *) return 1;;
  esac
}
SMOKE=0
if [ "$LABEL" = bgkstep_smoke ]; then
  [ "${YSMOKE:-}" = 1 ] || wc_refuse "bgkstep_smoke needs YSMOKE=1"
  [ "$YDEV" = cpu ] || wc_refuse "bgkstep_smoke is a CPU run (YDEV=cpu)"
  SMOKE=1; export CUDA_VISIBLE_DEVICES=
else
  spec "$LABEL" || { echo "unknown label $LABEL; labels: bgkstep_smoke $ORDER"; exit 2; }
  [ -z "${YSMOKE+x}" ] || wc_refuse "YSMOKE is accepted only for bgkstep_smoke"
  [ "$YDEV" = cuda ] || wc_refuse "$LABEL needs YDEV=cuda"
  [ "${YLOSS:-$LOSSW}" = "$LOSSW" ] || wc_refuse "YLOSS must be $LOSSW for $LABEL"
fi
[ "${YSEED:-5}" = 5 ] || wc_refuse "YSEED must be 5 (the pinned references)"
for v in $(compgen -e | grep '^Y' || true); do case "$v" in YDEV|YLOSS|YSEED|YSMOKE) ;; *) unset "$v";; esac; done
CONMD5=39000479615a09dc4cf25068d97f3655
CONTRACT=bs_optimizer/active/inbox/2026-12-01_1320_active-admin-am4_BGKSTEP-rev2.md
IMG=nersc/pytorch:26.01.01
SOAPPY=$SCRATCH/swin_long24/code/optimizer/bench/third_party/soap/soap.py
H=$SCRATCH/hn_logs
WC_FILES="run_bgk.sh wrap_common.sh bgk_run.py bgk_read.py signfit.py bestgain_grid.py oh1.py bso.py yardstick_seq.py series.py rootR.py repro_ok.sh"
WC_SCOPE="bs_optimizer/bench $CONTRACT"
D="$ROOT/$LABEL"
# ---- refusals: nothing is created or written before wc_begin ----
wc_check_absent_or_empty "$D"
wc_check_clean
if [ "$SMOKE" = 1 ]; then wc_say "REPRO STUBBED (bgkstep_smoke is a CPU run; check_repro.sh is a GPU check)"; else wc_check_repro; fi
wc_check_contract "$CONTRACT" "$CONMD5"
wc_check_pin "$SOAPPY" d90c23e2042f506e7f6919e286a5982f "soap.py"
wc_check_pin oh1.py d627076db8f03065de14cd7fd4dc7c65
wc_check_pin bestgain_grid.py 109620eb91cba9371286bcfb72afbc58
wc_check_pin bso.py 9b09d4b0fe409783ad74536429127b6c
wc_check_pin yardstick_seq.py 4e4526aa08ce7a38d29b0a0c81c7caf7
wc_check_pin series.py 3ee90f934c9930588ebe20ea4256e06f
wc_check_pin rootR.py 9cdfc1537737a211ddf95f08fd3f6b36
wc_check_pin signfit.py 5e16f37167be7863d327ebb17ff15b48   # installed by BGPRIOR; imported, never replaced
wc_say "PINS OK (contract $CONMD5, soap.py d90c23e2, the imported bench modules)"
ok_marker() { grep -qxF "BGKSTEP OK ($2)" "$1" 2>/dev/null; }
SKIP=""
if [ "$SMOKE" != 1 ]; then
  SP="${ROOT}_smoke/bgkstep_smoke/provenance.txt"
  ok_marker "$SP" bgkstep_smoke || wc_refuse "no passed smoke at $SP"
  for f in run_bgk.sh bgk_run.py bgk_read.py signfit.py; do
    wc_check_grep "$SP" "^$(md5sum < "$WC_HERE/$f" | cut -c1-32)  $f\$" "the smoke at $SP ran another $f"
  done
  for p in $ORDER; do
    [ "$p" = "$LABEL" ] && break
    ok_marker "$ROOT/$p/provenance.txt" "$p" || wc_refuse "the earlier label $p has no pass marker under $ROOT"
  done
  wc_say "EARLIER LABELS OK"
  if [ "$LABEL" = bgkstep_mse_a4 ]; then
    SUM=0
    for x in a1:A1 a2:A2 a3:A3; do
      lab=bgkstep_mse_read_${x%:*}; arm=${x#*:}; kf="$ROOT/$lab/out/keys.txt"
      line=$(grep '^KEYS ' "$ROOT/$lab/provenance.txt" | tail -1)
      read -r _ kp _ km <<< "$line"
      [ "${kp:-}" = "$kf" ] || wc_refuse "$lab provenance names no keys file at $kf"
      wc_check_pin "$kf" "${km:-none}" "$kf"
      n=$(awk -v k="n_free_vs_same_neg_$arm" '$1 == k && $2 == "=" {print $3}' "$kf")
      [[ "$n" =~ ^[0-9]+$ ]] || wc_refuse "no n_free_vs_same_neg_$arm in $kf"
      SUM=$((SUM + n))
    done
    if [ "$SUM" -lt 2 ]; then SKIP="BGKSTEP SKIPPED (bgkstep_mse_a4): condition not met (n_free_vs_same_neg sum = $SUM)"
    else wc_say "A4 CONDITION MET (n_free_vs_same_neg sum = $SUM)"; fi
  fi
  [ -n "$SKIP" ] || wc_check_gpu_mem "$MEM"
fi
WC_INPUTS="$SOAPPY ${REPRO_LOG:-}"
# ---- all checks passed: create, then write ----
wc_begin "$D/provenance.txt" "$D"
if [ -n "$SKIP" ]; then wc_end || exit 5; wc_log "$SKIP"; exit 0; fi
wc_log "$LABEL: seed 5; label: 1 seed, preliminary; capped steps are cap-set (at 0.999 rho^_32; the cap an ESTIMATE of the edge of R)"
wc_log "image $(shifterimg lookup $IMG 2>/dev/null) ($IMG) ; check_repro log: ${REPRO_LOG:-none (smoke)}"
export YDEV YSEED=5
if [ "$SMOKE" = 1 ]; then export OMP_NUM_THREADS=4 MKL_NUM_THREADS=4; fi
fail() { wc_log "$2"; wc_end || true; exit "$1"; }
# manifest_of <file holding the MANIFEST line> <label dir>  ->  "<out dir>,<md5>"
manifest_of() {
  local line kp km
  line=$(grep '^MANIFEST ' "$1" 2>/dev/null | tail -1)
  read -r _ kp _ km <<< "$line"
  [ "${kp:-}" = "$2/out/manifest.json" ] && [ -n "${km:-}" ] || return 1
  echo "$2/out,$km"
}
# run_label <label> <base dir holding the label folders> <file name with the MANIFEST lines of earlier labels>
run_label() {
  local lab=$1 base=$2 mfile=$3 dir args=() x a s m r t0
  spec "$lab"
  dir="$base/$lab"; mkdir -p "$dir" || fail 6 "cannot create $dir"
  if [ "$KIND" = run ]; then
    args=(bgk_run.py --arms "$ARMS" --out "$dir/out")
    if [ -n "$SRC" ]; then m=$(manifest_of "$base/$SRC/$mfile" "$base/$SRC") || fail 6 "no manifest of $SRC"; args+=(--ref "$m"); fi
    if [ -n "$PART" ]; then args+=(--a3 "$PART"); fi
    if [ -n "$REPLAY" ]; then
      m=$(manifest_of "$base/$REPLAY/$mfile" "$base/$REPLAY") || fail 6 "no manifest of $REPLAY"; args+=(--replay "$m")
    fi
  else
    args=(bgk_read.py "$dir/out")
    for x in $SRC; do
      a=${x%:*}; s=${x#*:}
      m=$(manifest_of "$base/$s/$mfile" "$base/$s") || fail 6 "no manifest of $s"
      args+=("$a=$m")
    done
  fi
  t0=$(date +%s)
  wc_log "STEP $lab (loss $LOSSW): ${args[*]}"
  YLOSS=$LOSSW timeout --signal=TERM --kill-after=30 55m shifter --image=$IMG python -u "${args[@]}" 2>&1 | tee "$dir/run.log"
  r=${PIPESTATUS[0]}
  grep -E '^(PROVENANCE|POOL|POOLS|SETS|ARM |REPLAY|SCALE CHECK|CELL TIME|GPU PEAK|KSTEP|READOUT|WALL|FLOPS|MANIFEST|KEYS|A4 |COUNTS|CROSS|RUN DONE|INVESTIGATE|NONFINITE|[A-Za-z0-9_]+ = )' "$dir/run.log" >> "$WC_P"
  wc_log "STEP $lab exit $r, $(( $(date +%s) - t0 ))s ($dir/run.log)"
  if grep -qE '^(INVESTIGATE|NONFINITE [1-9])' "$dir/run.log" || [ "$r" = 8 ]; then fail 8 "INVESTIGATE in $lab (see above): exit 8"; fi
  [ "$r" = 0 ] || fail 6 "python failed in $lab (exit $r)"
  for a in ${ARMS//,/ }; do
    if [ "$KIND" = run ]; then
      grep -qx "KSTEP OK $a" "$dir/run.log" || fail 6 "no KSTEP OK $a in $lab"
      case "$a" in A1|A2) [ "$SMOKE" = 1 ] || grep -qx "REPLAY OK ($a)" "$dir/run.log" || fail 6 "no REPLAY OK ($a) in $lab";; esac
      [ "$PART" != second ] || grep -qx "REPLAY OK (A3)" "$dir/run.log" || fail 6 "no REPLAY OK (A3) in $lab"
    else
      grep -qx "READOUT OK $a" "$dir/run.log" || fail 6 "no READOUT OK $a in $lab"
    fi
  done
  grep -q '^RUN DONE' "$dir/run.log" || fail 6 "$lab did not finish"
  if [ "$SMOKE" != 1 ]; then
    case "$lab" in
      bgkstep_mse_read_a2) grep -q '^READOUT CHECK t=100 ' "$dir/run.log" || fail 6 "the readout check did not run";;
      bgkstep_ce_read) for t in 60 100; do grep -q "^READOUT CHECK t=$t " "$dir/run.log" || fail 6 "the readout check did not run at t=$t"; done;;
    esac
  fi
}
if [ "$SMOKE" = 1 ]; then
  wc_log "SMOKE: 3 steps (a3a: 1-2; a3b: replay 1-2, state check at t = 2, step 3), 1 readout at t = 2, F 256, 2 batches, CPU; every *_t10 / _t50 / _t100 key is computed at t = 2 (smoke values); no replay or readout check"
  for lab in $ORDER; do run_label "$lab" "$D" run.log; done
else
  # the label's own folder is <root>/<label>; earlier labels' MANIFEST lines are read from their provenance files
  run_label "$LABEL" "$ROOT" provenance.txt
fi
wc_end || exit 5
wc_log "BGKSTEP OK ($LABEL)"
exit 0
