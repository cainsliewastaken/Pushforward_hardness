#!/bin/bash
# run_tbm1u1.sh -- Tb.m1.u1 wrapper (contract bs_optimizer/theory/inbox/Tb.m1.u1.md, md5 6345020dc0b1449579a67a897125df6c):
# tb_m1u1.py at MSE state 500, aux group.  Built on wrap_common.sh: every refusal runs before any directory or file is written.
# RUN PLAN (gpu): env YDEV=cuda YLOSS=mse YOUT=$SCRATCH/hn_logs/bso_Tbm1.u1/r1 YCONMD5=<contract md5> ./run_tbm1u1.sh
# Pass line "TBM1U1 OK": printed last, only after tb_m1u1.py exits 0, the import subset check 0 and PROVENANCE UNCHANGED.
# CPU smoke: ./smoke_tbm1u1.sh (Tbm1u1_WRAP_SMOKE=1).
# Exit codes: 2 usage, 3 refusal, 5 provenance changed, 6 GPU busy (before any write), 8 INVESTIGATE (a gate or a non-finite
# value), 9 tb_m1u1.py or the import check did not pass.
set -u
. "$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd -P)/wrap_common.sh"
wc_init Tbm1u1
# run_task.py starts the gated run: it holds the lane lock, runs check_repro and sets GATE
[ "$WC_SMOKE" = 1 ] || [ "${GATE:-}" = Tb.m1.u1 ] || wc_refuse "GATE is '${GATE:-unset}', not Tb.m1.u1 (start the run with node/swarm/run_task.py)"
for v in YOUT YCONMD5 YLOSS; do [ -n "${!v:-}" ] || { echo "usage: $v must be set"; exit 2; }; done
[ "$YLOSS" = mse ] || wc_refuse "Tb.m1.u1 is squared error: YLOSS must be mse"
CONMD5=6345020dc0b1449579a67a897125df6c
CONTRACT=bs_optimizer/theory/inbox/Tb.m1.u1.md
[ "$YCONMD5" = "$CONMD5" ] || wc_refuse "YCONMD5 is not the signed contract md5 $CONMD5"
wc_refuse_on_gate YN YNA YNF YCGIT YSNAPS YNBOOT YEVALMAX YTMAX YTBM1U1_SMOKE YTBM1U1_NB YTBM1_SMOKE YTBM1_FORCE
[ "$WC_SMOKE" = 1 ] || [ "$YDEV" = cuda ] || wc_refuse "a gated run needs YDEV=cuda"
if [ "$WC_SMOKE" = 1 ]; then ROOT=$SCRATCH/hn_logs/held/Tb.m1.u1/; else ROOT=$SCRATCH/hn_logs/bso_Tbm1.u1/; fi
case "$YOUT" in "$ROOT"*) ;; *) wc_refuse "YOUT must be under $ROOT";; esac
IMG=nersc/pytorch:26.01.01
TB=$SCRATCH/hn_logs/bso_Tb/mse
M1=$SCRATCH/hn_logs/bso_Tbm1/mse_r1/s500
ST=$SCRATCH/hn_logs/bso_P6_muon/lrgrid_mse/states/mse_s5_l0.04/lr0.04_aux0.08
PINPAIRS="$TB/replay/results.json:f842534cd40c98fcb4e133fbdb47e79f $TB/replay/tensors/theta_500.pt:e9a682f5f817cfa29ada684e4eb903dd
$ST/state_00500.pt:476acf40dad8c10126ba8e717d38bc61 $TB/s500/results.json:824d741b1a8a8d187f7a39bcbf56c8df
$TB/s500/tensors/d.pt:766f194c82f17ec4a229192aa84ed983 $TB/s500/tensors/g_D.pt:7c920aa65345b91097c7e641c2f8e377
$TB/s500/tensors/r_a.pt:750d8e79a6a645ec287529a6cad35f19 $M1/results.json:b9f7722066e77194a5b74566f17e74e0
$M1/tensors/g_B.pt:a59d36d8137b912d40c3e7bd9134bd98 $M1/tensors/u_a.pt:840c890bd9d43a03082a53f179be8627
$M1/tensors/v_a.pt:138ee6b6ce165ba4a58c26c9da1e1f5f $M1/tensors/d_lin.pt:efc173984151e6f469f912c00a34a133"
WC_FILES="run_tbm1u1.sh smoke_tbm1u1.sh wrap_common.sh tb_m1u1.py tb_m1.py tb_split.py repro_ok.sh gate_check.py check_repro.sh a1s1b_red.py rootR.py series.py stepgap.py diag.py bso.py yardstick_seq.py runq.sh"
WC_SCOPE="bs_optimizer/bench $CONTRACT"
# ---- refusals: nothing is created or written before wc_begin ----
wc_check_absent "$YOUT"
wc_check_clean
wc_check_repro
wc_check_contract "$CONTRACT" "$CONMD5"
for pair in $PINPAIRS; do wc_check_pin "${pair%:*}" "${pair##*:}"; done
wc_say "PINS OK (contract $CONMD5; Tb's replay, state, tensors and results and Tb.m1's tensors and results at 500)"
wc_check_gpu_mem 4096
# ---- writes start here ----
wc_begin "$YOUT/provenance.txt" "$YOUT"
wc_log "image $(shifterimg lookup $IMG 2>/dev/null) ($IMG)"
wc_log "Tb.m1.u1: published Muon MSE seed 5 state 500, aux group; sets D 31001 F 31002 A 31021; fresh draws 31131 31132 31133; 1 seed, preliminary"
wc_log "check_repro log: ${REPRO_LOG:-none (smoke: stubbed)}"
export YLOSS YSEED=5 YDEV
unset YSTATE YTB_STATE
if [ "$WC_SMOKE" = 1 ]; then
  export OMP_NUM_THREADS=${OMP_NUM_THREADS:-4} MKL_NUM_THREADS=${MKL_NUM_THREADS:-4} YTBM1U1_SMOKE=1
  wc_log "WRAPPER SMOKE: GATE unset, YDEV=cpu, small sets (not a gated run) -- SMOKE: not usable"
fi
RC=0; RC3=0
YOUT=$YOUT/s500 timeout --signal=TERM --kill-after=60 18m shifter --image=$IMG python -u tb_m1u1.py > "$YOUT/s500.log" 2>&1
RC=$?; wc_log "tb_m1u1.py exit $RC$([ $RC -eq 124 ] && echo ' (timeout 18m: partial results in results.json)')"
grep -E '^(ROW|PRED|INVESTIGATE|TBM1U1)|^\[.*\] (GATE|DRAWCHECK|PAIR|PI|SOLVE|LINE|CORNER|NL|NOTE|SMOKE|DONE)' "$YOUT/s500.log" | tee -a "$WC_P"
LIST=$(md5sum $(for f in $WC_FILES; do readlink -f $f; done))
for f in $(grep -h 'import md5 ' "$YOUT"/s500.log 2>/dev/null | sed 's/.*import md5 \([0-9a-f]*\)  \(.*\)$/\1:\2/' | sort -u); do
  h=${f%%:*}; path=$(readlink -f "${f#*:}")
  want=$(echo "$LIST" | awk -v p="$path" '$2==p {print $1}')
  if [ "$h" != "$want" ]; then wc_log "IMPORT NOT IN LIST OR MD5 DIFFERS: $path ($h vs ${want:-absent})"; RC3=4; fi
done
wc_log "import subset check exit $RC3"
wc_end || exit 5
[ $RC -eq 8 ] && { wc_log "INVESTIGATE: tb_m1u1.py exit 8 (a gate not met or a non-finite value): no reading"; exit 8; }
[ $RC -eq 0 ] && [ $RC3 -eq 0 ] || exit 9
if [ "$WC_SMOKE" = 1 ]; then wc_log "TBM1U1 WRAP SMOKE OK"; else wc_log "TBM1U1 OK"; fi
exit 0
