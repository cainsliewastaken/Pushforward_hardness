#!/bin/bash
# run_tbm1m1.sh -- Tb.m1.m1 wrapper (contract bs_optimizer/theory/inbox/Tb.m1.m1.md, md5 466050e6e8844ac5caae567ca18f823f):
# tb_m1m1.py on the saved tensors of MSE states 500 and 150.  CPU only.  Built on wrap_common.sh: every refusal runs before
# any directory or file is written.
# RUN PLAN (tbm1m1_dirs):  env CUDA_VISIBLE_DEVICES= YDEV=cpu OMP_NUM_THREADS=4 MKL_NUM_THREADS=4
#                          YOUT=$SCRATCH/hn_logs/bso_Tbm1/m1_r1 ./run_tbm1m1.sh
# Pass line "TBM1M1 OK": printed last, only after tb_m1m1.py exit 0 and PROVENANCE UNCHANGED.
# CPU smoke (GATE unset): env CUDA_VISIBLE_DEVICES= YDEV=cpu Tbm1m1_WRAP_SMOKE=1 YOUT=$SCRATCH/hn_logs/held/Tb.m1.m1/<new>
#                          ./run_tbm1m1.sh ; ends "TBM1M1 WRAP SMOKE OK".
# Exit codes: 2 usage, 3 refusal, 5 provenance changed, 8 INVESTIGATE (the gate or a non-finite reading), 9 tb_m1m1.py failed.
set -u
. "$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd -P)/wrap_common.sh"
wc_init Tbm1m1
# run_task.py starts the gated run: it holds the lock, runs check_repro and sets GATE and REPRO_LOG
[ "$WC_SMOKE" = 1 ] || [ "${GATE:-}" = Tb.m1.m1 ] || wc_refuse "GATE is '${GATE:-unset}', not Tb.m1.m1 (start the run with node/swarm/run_task.py)"
[ -n "${YOUT:-}" ] || { echo "usage: YOUT must be set"; exit 2; }
[ $# -eq 0 ] || { echo "usage: run_tbm1m1.sh takes no argument"; exit 2; }
[ "$YDEV" = cpu ] || wc_refuse "Tb.m1.m1 is a CPU run: YDEV must be cpu"
[ -z "${CUDA_VISIBLE_DEVICES-x}" ] || wc_refuse "Tb.m1.m1 needs CUDA_VISIBLE_DEVICES= (empty)"
wc_refuse_on_gate YTBM1M1_SMOKE
CONMD5=466050e6e8844ac5caae567ca18f823f
CONTRACT=bs_optimizer/theory/inbox/Tb.m1.m1.md
if [ "$WC_SMOKE" = 1 ]; then ROOT=$SCRATCH/hn_logs/held/Tb.m1.m1/; else ROOT=$SCRATCH/hn_logs/bso_Tbm1/; fi
case "$YOUT" in *..*) wc_refuse "YOUT may not contain '..'";; "$ROOT"*) ;; *) wc_refuse "YOUT must be under $ROOT";; esac
IMG=nersc/pytorch:26.01.01
TB=$SCRATCH/hn_logs/bso_Tb/mse
TBM=$SCRATCH/hn_logs/bso_Tbm1/mse_r1
ST=$SCRATCH/hn_logs/bso_P6_muon/lrgrid_mse/states/mse_s5_l0.04/lr0.04_aux0.08
# g_B, u_mu, w_mu are checked by tb_m1m1.py against each results.json manifest, which is pinned here
PINPAIRS="$ST/state_00500.pt:476acf40dad8c10126ba8e717d38bc61 $ST/state_00150.pt:c176aa2a0187f2fdb846b7d02418cf15
$TB/s500/tensors/g_D.pt:7c920aa65345b91097c7e641c2f8e377 $TB/s150/tensors/g_D.pt:f2218ef907a6532f22c0df143635bde8
$TBM/s500/results.json:b9f7722066e77194a5b74566f17e74e0 $TBM/s150/results.json:ed3c4db5b126ebc386dc4e06ddb660a8"
WC_FILES="run_tbm1m1.sh wrap_common.sh tb_m1m1.py repro_ok.sh gate_check.py check_repro.sh runq.sh"
WC_SCOPE="bs_optimizer/bench $CONTRACT"
# ---- refusals: nothing is created or written before wc_begin ----
wc_check_absent "$YOUT"
wc_check_clean
# run_task's check_repro runs with CUDA_VISIBLE_DEVICES=0; repro_ok compares that GPU, this run's own list is empty (CPU)
CUDA_VISIBLE_DEVICES=0 wc_check_repro
wc_check_contract "$CONTRACT" "$CONMD5"
for pair in $PINPAIRS; do wc_check_pin "${pair%%:*}" "${pair##*:}"; done
wc_say "PINS OK (contract $CONMD5; states, g_D and Tb.m1's results.json at 500 and 150)"
for pair in $PINPAIRS; do WC_INPUTS="$WC_INPUTS ${pair%%:*}"; done
# ---- writes start here ----
wc_begin "$YOUT/provenance.txt" "$YOUT"
wc_log "image $(shifterimg lookup $IMG 2>/dev/null) ($IMG)"
wc_log "Tb.m1.m1: published Muon MSE seed 5, states 500 (scored) and 150 (record); saved tensors only; 1 seed, preliminary"
export YDEV YOUT OMP_NUM_THREADS=${OMP_NUM_THREADS:-4} MKL_NUM_THREADS=${MKL_NUM_THREADS:-4}
unset YTBM1M1_SMOKE
if [ "$WC_SMOKE" = 1 ]; then export YTBM1M1_SMOKE=1; wc_log "WRAPPER SMOKE: GATE unset, readings on random tensors -- SMOKE: not usable"; fi
timeout --signal=TERM --kill-after=30 7m shifter --image=$IMG python -u tb_m1m1.py > "$YOUT/run.log" 2>&1
RC=$?; wc_log "tb_m1m1.py exit $RC ($YOUT/run.log)$([ $RC -eq 124 ] && echo ' (timeout 7m)')"
grep -E '^(SMOKE|GATE|TENSOR|POOLED|PRED|INVESTIGATE)' "$YOUT/run.log" | tee -a "$WC_P"
wc_end || exit 5
[ $RC -eq 8 ] && { wc_log "INVESTIGATE: tb_m1m1.py exit 8 (the u_mu gate or a non-finite reading)"; exit 8; }
if [ "$WC_SMOKE" = 1 ]; then
  { [ $RC -eq 0 ] && grep -q '^TBM1M1 SMOKE DONE' "$YOUT/run.log"; } || { tail -n 20 "$YOUT/run.log"; exit 9; }
  wc_log "TBM1M1 WRAP SMOKE OK"
else
  { [ $RC -eq 0 ] && grep -q '^TBM1M1 OK' "$YOUT/run.log"; } || { tail -n 20 "$YOUT/run.log"; exit 9; }
  wc_log "TBM1M1 OK"
fi
exit 0
