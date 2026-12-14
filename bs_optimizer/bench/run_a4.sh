#!/bin/bash
# A4 wrapper (contract active/inbox/2026-12-14_0043_propose-next_active.md, rev 3).  Started by node/swarm/run_task.py (field
# gate, lane lock, check_repro) in bs_optimizer/bench with GATE=A4 and, for GPU runs, REPRO_LOG.
#   YDEV=cpu CUDA_VISIBLE_DEVICES= bash run_a4.sh smoke
#   YDEV=cuda bash run_a4.sh ends       (after smoke)
#   YDEV=cuda bash run_a4.sh step       (after ends)
#   YDEV=cuda bash run_a4.sh switch     (after step)
# Outputs: $SCRATCH/hn_logs/bso_A4/<mode>/ (never written into if not empty).  Each mode needs the earlier mode's
# 'A4 <MODE> OK' line from the same a4_switch.py.  Exit 3 refusal, 5 provenance changed, 6 a python step did not end with 0.
set -u
. "$(dirname "${BASH_SOURCE[0]}")/wrap_common.sh"
MODE=${1:-}
case "$MODE" in smoke|ends|step|switch) ;; *) echo "usage: run_a4.sh smoke|ends|step|switch"; exit 2;; esac
wc_init A4
[ "$WC_SMOKE" = 1 ] || [ "${GATE:-}" = A4 ] || wc_refuse "GATE is '${GATE:-unset}', not A4 (runs start only through run_task.py)"
IMG=nersc/pytorch:26.01.01
SOAPPY=$SCRATCH/swin_long24/code/optimizer/bench/third_party/soap/soap.py
F1C=$SCRATCH/hn_logs/bso_A1_sweep0b
ROOT=$SCRATCH/hn_logs/bso_A4
[ "$WC_SMOKE" = 1 ] && ROOT=$SCRATCH/hn_logs/bso_A4_wrapsmoke
OUT=$ROOT/$MODE
WC_SCOPE="bs_optimizer/bench"
WC_FILES="run_a4.sh a4_switch.py wrap_common.sh bso.py yardstick_seq.py series.py repro_ok.sh check_repro.sh"
WC_INPUTS="$SOAPPY $F1C/mse_s5.json $F1C/mse_s6.json $F1C/mse_s7.json $F1C/ce_s5.json $F1C/ce_s6.json $F1C/ce_s7.json"
WC_CONTRACT=bs_optimizer/active/inbox/2026-12-14_0043_propose-next_active.md
if [ "$MODE" = smoke ]; then
  [ "$YDEV" = cpu ] || wc_refuse "smoke needs YDEV=cpu"
  export CUDA_VISIBLE_DEVICES=
else
  [ "$YDEV" = cuda ] || wc_refuse "$MODE needs YDEV=cuda"
fi
wc_check_absent_or_empty "$OUT"
wc_check_clean
if [ "$MODE" != smoke ]; then wc_check_repro; wc_check_gpu_mem 8000; fi
wc_check_pin "$SOAPPY" d90c23e2042f506e7f6919e286a5982f "published soap.py"
wc_check_pin bso.py 9b09d4b0fe409783ad74536429127b6c "the variant under test (bso.py)"
wc_check_pin "$F1C/mse_s5.json" a9c0fb6cf1e25e3021ed3687fa3335ba
wc_check_pin "$F1C/mse_s6.json" f255250964aaf4cf1ff6ee0b38ca76f1
wc_check_pin "$F1C/mse_s7.json" 70bcfd390e445f7d4005707c4acf4dac
wc_check_pin "$F1C/ce_s5.json" a9cde7cfa7983fead9a44a5b06d18384
wc_check_pin "$F1C/ce_s6.json" e07255da5ab96a35ee7846944206eaa9
wc_check_pin "$F1C/ce_s7.json" f386912d603a3d50fc9717c09266bdf1
SELF=$(md5sum < a4_switch.py | cut -c1-32)
case "$MODE" in ends) PREV=smoke;; step) PREV=ends;; switch) PREV=step;; *) PREV="";; esac
if [ -n "$PREV" ]; then
  wc_check_grep "$ROOT/$PREV/provenance.txt" "^A4 ${PREV^^} OK\$" "$PREV has not passed ($ROOT/$PREV/provenance.txt)"
  wc_check_grep "$ROOT/$PREV/provenance.txt" "^$SELF  a4_switch\\.py\$" "$PREV was not run with this a4_switch.py ($SELF)"
fi
wc_begin "$OUT/provenance.txt" "$OUT"
wc_log "A4 $MODE: diagnostic copy of the published class (a stand-in, never a baseline); single problem; MSE preliminary"

run() {   # run LOSS SEED a4_switch.py-args...; extra python env in PYENV
  local l=$1 s=$2 rc; shift 2
  timeout --signal=TERM --kill-after=30 45m env YLOSS=$l YSEED=$s $PYENV shifter --image=$IMG python -u a4_switch.py "$@" 2>&1 | tee -a "$OUT/run.log"
  rc=${PIPESTATUS[0]}
  wc_log "a4_switch.py $1 $l s$s exit $rc"
  return $rc
}
ALL="mse:5 mse:6 mse:7 ce:5 ce:6 ce:7"
PYENV=""
RC=0
case "$MODE" in
  smoke)
    PYENV="YEVAL=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1"   # CPU runs repeat bitwise only on one thread
    for ls_ in mse:5 ce:5; do
      mkdir -p "$OUT/${ls_%:*}"
      run ${ls_%:*} ${ls_#*:} smoke "$OUT/${ls_%:*}" || { RC=6; break; }
    done ;;
  ends)
    for ls_ in mse:5 mse:6 mse:7 ce:5; do run ${ls_%:*} ${ls_#*:} check "$OUT" || { RC=6; break; }; done   # a mismatch stops the task
    if [ $RC = 0 ]; then
      for ls_ in $ALL; do run ${ls_%:*} ${ls_#*:} var "$OUT" || RC=6; done
    fi
    if [ $RC = 0 ]; then run ce 5 endsum "$OUT" || RC=6; fi ;;
  step)
    for ls_ in $ALL; do run ${ls_%:*} ${ls_#*:} step "$OUT" || RC=6; done
    if [ $RC = 0 ]; then run ce 5 stepsum "$OUT" || RC=6; fi ;;
  switch)
    for ls_ in $ALL; do run ${ls_%:*} ${ls_#*:} switch "$OUT" "$ROOT/ends" || RC=6; done
    if [ $RC = 0 ]; then run mse 5 table "$OUT" "$ROOT/ends" "$ROOT/step" || RC=6; fi ;;
esac
wc_end || exit 5
[ $RC -eq 0 ] || exit $RC
wc_log "A4 ${MODE^^} OK"
