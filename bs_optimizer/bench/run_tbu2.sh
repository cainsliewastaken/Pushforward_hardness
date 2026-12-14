#!/bin/bash
# Tb.u2 wrapper (contract theory/inbox/Tb.u2.md, md5 5167eedba1f5c472b1bfee54f79e819d), on bench/wrap_common.sh.
# Run specs (contract record), each run started by node/swarm/run_task.py Tb.u2 <label>, which runs the field gate, holds the
# lane lock, runs check_repro.sh and sets GATE and REPRO_LOG.  runq.sh is not used (its gate_check.py refuses a task id with a
# dot), as in run_d4.sh:
#   GATE=Tb.u2 YLOSS=.. YN=.. YCGIT=.. YOUT=$SCRATCH/hn_logs/bso_Tbu2/<ce64|mse64|ce1024|mse1024> ./run_tbu2.sh
#   GATE=Tb.u2 YOUT=$SCRATCH/hn_logs/bso_Tbu2/read ./run_tbu2.sh read
# The run is named by YOUT (required): loss, N and CG iterations follow from it; a YLOSS, YN or YCGIT that differs is refused.
# A run without GATE=Tb.u2 is refused.
# Every refusal (gate, YOUT, outputs, clean tree, repro_ok, contract, pins, GPU memory) runs BEFORE any mkdir or write.
# Code smoke: the Python file directly (YTBU2_SMOKE=1 YDEV=cpu CUDA_VISIBLE_DEVICES=); this wrapper has no smoke mode.
# Exit: 0 TBU2 OK ; 2 usage ; 3 refused ; 5 provenance changed ; 6 GPU busy ; 8 INVESTIGATE (check failed / non-finite) ;
#       9 the python step failed (crash or timeout).  Hard limits: N=64 14m, N=1024 44m, read 2m.
set -u
MODE=${1:-solve}
case "$#:$MODE" in 0:solve) export YDEV=cuda;; 1:read) export YDEV=cpu;; *) echo "usage: run_tbu2.sh [read]"; exit 2;; esac
. "$(dirname "${BASH_SOURCE[0]}")/wrap_common.sh"
wc_init Tbu2
[ "$WC_SMOKE" = 0 ] || wc_refuse "run_tbu2.sh has no wrapper smoke"
[ "${GATE:-}" = Tb.u2 ] || wc_refuse "GATE is '${GATE:-unset}', not Tb.u2 (start the run with node/swarm/run_task.py)"
IMG=nersc/pytorch:26.01.01
CONMD5=5167eedba1f5c472b1bfee54f79e819d
CONTRACT=bs_optimizer/theory/inbox/Tb.u2.md
ROOT=$SCRATCH/hn_logs/bso_Tbu2
TB=$SCRATCH/hn_logs/bso_Tb

# ---- refusals: nothing is created or written before wc_begin ----
[ -n "${YOUT:-}" ] || wc_refuse "YOUT must be set (it names the run)"
case "$YOUT" in
  "$ROOT/ce64")    LOSSW=ce;  N=64;   CGIT=1000; SUB=ce64;    TLIM=14m; MEM=6144;;
  "$ROOT/mse64")   LOSSW=mse; N=64;   CGIT=1000; SUB=mse64;   TLIM=14m; MEM=6144;;
  "$ROOT/ce1024")  LOSSW=ce;  N=1024; CGIT=250;  SUB=ce1024;  TLIM=44m; MEM=8192;;
  "$ROOT/mse1024") LOSSW=mse; N=1024; CGIT=250;  SUB=mse1024; TLIM=44m; MEM=8192;;
  "$ROOT/read")    LOSSW=;    N=;     CGIT=;     SUB=read;    TLIM=2m;  MEM=0;;
  *) wc_refuse "YOUT '$YOUT' is not $ROOT/<ce64|mse64|ce1024|mse1024|read>";;
esac
LABEL=tb_u2_$SUB
if [ "$SUB" = read ]; then [ "$MODE" = read ] || wc_refuse "$LABEL needs the argument read"
else [ "$MODE" = solve ] || wc_refuse "$LABEL takes no argument"; fi
OUT=$ROOT/$SUB
for pair in "YLOSS:$LOSSW" "YN:$N" "YCGIT:$CGIT"; do
  v=${pair%%:*}; [ -z "${!v:-}" ] || [ "${!v}" = "${pair#*:}" ] || wc_refuse "$v=${!v} differs from the value of label $LABEL (${pair#*:})"
done
WC_FILES="run_tbu2.sh wrap_common.sh tb_u2_ritz.py stepgap.py series.py diag.py bso.py yardstick_seq.py repro_ok.sh gate_check.py check_repro.sh runq.sh"
WC_SCOPE="bs_optimizer/bench $CONTRACT"
wc_check_absent "$OUT"
wc_check_clean
wc_check_contract "$CONTRACT" "$CONMD5"
if [ "$MODE" = solve ]; then
  wc_check_repro
  if [ $LOSSW = ce ]; then RESMD5=8e64ebbcf47c9873323653e925ee56e5; SMD5=1499ba8de6a9ba3b512a9effcd0549b2
  else RESMD5=9e87595fd3b14da50fba4a5d739c02d8; SMD5=360fa3e21d0c372b37d5cd630594a931; fi
  RD=$TB/smoke_$LOSSW/replay; SRES=$TB/smoke_$LOSSW/s150/results.json
  wc_check_pin "$RD/results.json" "$RESMD5" "$LOSSW replay results.json"
  wc_check_pin "$SRES" "$SMD5" "$LOSSW smoke s150 results.json"
  WC_INPUTS="$RD/results.json $RD/tensors/theta_150.pt $SRES ${REPRO_LOG:-}"
  wc_say "PINS OK ($LOSSW replay $RESMD5, smoke $SMD5)"
  wc_check_gpu_mem $MEM
else
  WC_INPUTS=""
  for s in ce64 mse64 ce1024 mse1024; do
    wc_check_grep "$ROOT/$s/provenance.txt" '^TBU2 OK$' "solve $ROOT/$s does not end with TBU2 OK"
    WC_INPUTS="$WC_INPUTS $ROOT/$s/results.json"
  done
fi

# ---- writes start here ----
wc_begin "$OUT/provenance.txt" "$OUT"
wc_log "image $(shifterimg lookup $IMG 2>/dev/null) ($IMG)"
wc_log "Tb.u2 $LABEL: loss ${LOSSW:-both} N ${N:-64,1024} CGIT ${CGIT:-as saved}; 1 seed, one state per loss (150), preliminary"
if [ "$MODE" = solve ]; then
  YLOSS=$LOSSW YSEED=5 YN=$N YCGIT=$CGIT YDEV=$YDEV YOUT=$OUT YIN=$RD YRESMD5=$RESMD5 YSMOKE_RES=$SRES YSMOKE_MD5=$SMD5 \
    timeout --signal=TERM --kill-after=30 $TLIM shifter --image=$IMG python -u tb_u2_ritz.py 2>&1 | tee "$OUT/run.log"
else
  timeout --signal=TERM --kill-after=30 $TLIM shifter --image=$IMG python -u tb_u2_ritz.py read "$ROOT" 2>&1 | tee "$OUT/run.log"
fi
RC=${PIPESTATUS[0]}
wc_log "tb_u2_ritz.py exit $RC$([ $RC -eq 124 ] && echo ' (timeout: partial results in results.json)')"
wc_end || exit 5
[ $RC -eq 8 ] && { wc_log "INVESTIGATE: a check failed or a non-finite value (code or arithmetic fault; nothing is read)"; exit 8; }
[ $RC -eq 0 ] || exit 9
wc_log "TBU2 OK"
exit 0
