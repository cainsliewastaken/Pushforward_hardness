#!/bin/bash
# run_tbm1.sh -- Tb.m1 wrapper (contract bs_optimizer/active/inbox/2026-12-14_Tb.m1.md, md5 f4ba905c08e56598f72c38cc76924e19):
# tb_m1.py at MSE states 150 and 500.  Built on wrap_common.sh: every refusal runs before any directory or file is written.
# RUN PLAN (gpu):  env YDEV=cuda YLOSS=mse YOUT=$SCRATCH/hn_logs/bso_Tbm1/mse_r1 YCONMD5=<contract md5> ./run_tbm1.sh
# Pass line "TBM1 OK": printed last, only after both states exit 0, the import subset check 0 and PROVENANCE UNCHANGED.
# CPU smoke: ./smoke_tbm1.sh (Tbm1_WRAP_SMOKE=1; ends "TBM1 WRAP SMOKE OK").
# Exit codes: 2 usage, 3 refusal, 5 provenance changed, 6 GPU busy (before any write), 8 INVESTIGATE (a gate or a non-finite
# value), 9 tb_m1.py or the import check did not pass.
set -u
. "$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd -P)/wrap_common.sh"
wc_init Tbm1
# run_task.py starts the gated run: it holds the lane lock (its own owner line, not runq.sh's), runs check_repro and sets GATE
[ "$WC_SMOKE" = 1 ] || [ "${GATE:-}" = Tb.m1 ] || wc_refuse "GATE is '${GATE:-unset}', not Tb.m1 (start the run with node/swarm/run_task.py)"
for v in YOUT YCONMD5 YLOSS; do [ -n "${!v:-}" ] || { echo "usage: $v must be set"; exit 2; }; done
[ "$YLOSS" = mse ] || wc_refuse "Tb.m1 is squared error: YLOSS must be mse"
CONMD5=f4ba905c08e56598f72c38cc76924e19
CONTRACT=bs_optimizer/active/inbox/2026-12-14_Tb.m1.md
[ "$YCONMD5" = "$CONMD5" ] || wc_refuse "YCONMD5 is not the signed contract md5 $CONMD5"
wc_refuse_on_gate YN YNA YNF YCGIT YSNAPS YNBOOT YEVALMAX YTMAX YTBM1_SMOKE YTBM1_FORCE YTBM1_STATES
[ "$WC_SMOKE" = 1 ] || [ "$YDEV" = cuda ] || wc_refuse "a gated run needs YDEV=cuda"
if [ "$WC_SMOKE" = 1 ]; then ROOT=$SCRATCH/hn_logs/held/Tb.m1/; else ROOT=$SCRATCH/hn_logs/bso_Tbm1/; fi
case "$YOUT" in "$ROOT"*) ;; *) wc_refuse "YOUT must be under $ROOT";; esac
STATES=${YTBM1_STATES:-150 500}
IMG=nersc/pytorch:26.01.01
TB=$SCRATCH/hn_logs/bso_Tb/mse
ST=$SCRATCH/hn_logs/bso_P6_muon/lrgrid_mse/states/mse_s5_l0.04/lr0.04_aux0.08
MUONPY=$SCRATCH/swin_long24/code/optimizer/bench/third_party/muon/muon.py
PINPAIRS="$MUONPY:94073fa1508c12445c0ffe369281d84b $TB/replay/results.json:f842534cd40c98fcb4e133fbdb47e79f
$ST/state_00150.pt:c176aa2a0187f2fdb846b7d02418cf15 $ST/state_00500.pt:476acf40dad8c10126ba8e717d38bc61
$TB/replay/tensors/theta_150.pt:cf21362422d7c14bc7496dcbe29b954f $TB/replay/tensors/theta_500.pt:e9a682f5f817cfa29ada684e4eb903dd
$TB/s150/results.json:cf36d2d8591c4de33fec3d091db4732d $TB/s500/results.json:824d741b1a8a8d187f7a39bcbf56c8df
$TB/s150/tensors/d.pt:4fbf4331798c7649dfb376c8749edb36 $TB/s500/tensors/d.pt:766f194c82f17ec4a229192aa84ed983
$TB/s150/tensors/g_D.pt:f2218ef907a6532f22c0df143635bde8 $TB/s500/tensors/g_D.pt:7c920aa65345b91097c7e641c2f8e377
$TB/s150/tensors/r_mu.pt:ca245025700a0bcfbdd50de24155da9b $TB/s500/tensors/r_mu.pt:8b4af942e325f213153da5fd0ac31463
$TB/s150/tensors/r_a.pt:3c1ad98b174bf073fa43890c68714c2c $TB/s500/tensors/r_a.pt:750d8e79a6a645ec287529a6cad35f19"
WC_FILES="run_tbm1.sh smoke_tbm1.sh wrap_common.sh tb_m1.py tb_split.py repro_ok.sh gate_check.py check_repro.sh a1s1b_red.py rootR.py series.py stepgap.py diag.py bso.py yardstick_seq.py runq.sh"
WC_SCOPE="bs_optimizer/bench $CONTRACT"
# ---- refusals: nothing is created or written before wc_begin ----
wc_check_absent "$YOUT"
wc_check_clean
wc_check_repro
wc_check_contract "$CONTRACT" "$CONMD5"
for pair in $PINPAIRS; do wc_check_pin "${pair%%:*}" "${pair##*:}"; done
wc_say "PINS OK (contract $CONMD5; muon.py, Tb's replay, states, tensors and results at 150 and 500)"
wc_check_gpu_mem 4096
# ---- writes start here ----
wc_begin "$YOUT/provenance.txt" "$YOUT"
wc_log "image $(shifterimg lookup $IMG 2>/dev/null) ($IMG)"
wc_log "Tb.m1: published Muon MSE seed 5, lr_M 0.04, aux 0.08, K 600; states $STATES; sets D 31001 F 31002 A 31021; 1 seed, preliminary"
wc_log "check_repro log: ${REPRO_LOG:-none (smoke: stubbed)}"
export YLOSS YSEED=5 YDEV
unset YSTATE
if [ "$WC_SMOKE" = 1 ]; then
  export OMP_NUM_THREADS=${OMP_NUM_THREADS:-4} MKL_NUM_THREADS=${MKL_NUM_THREADS:-4} YTBM1_SMOKE=1
  wc_log "WRAPPER SMOKE: GATE unset, YDEV=cpu, small sets (not a gated run) -- SMOKE: not usable"
fi
RC=0; RC3=0
for S in $STATES; do
  YTB_STATE=$S YOUT=$YOUT/s$S timeout --signal=TERM --kill-after=60 14m shifter --image=$IMG python -u tb_m1.py > "$YOUT/s$S.log" 2>&1
  R=$?; wc_log "tb_m1.py state $S exit $R$([ $R -eq 124 ] && echo ' (timeout 14m: partial results in results.json)')"
  grep -E '^(ROW|PRED|INVESTIGATE|TBM1)|^\[.*\] (BATCH|PUB CHECK|H CHECK|GATE|PI|SOLVE|LINE|KEPT|P53|NOTE|SMOKE|DONE)' "$YOUT/s$S.log" | tee -a "$WC_P"
  [ $R -eq 0 ] || { RC=$R; break; }
done
LIST=$(md5sum $(for f in $WC_FILES; do readlink -f $f; done))
for f in $(grep -h 'import md5 ' "$YOUT"/s*.log 2>/dev/null | sed 's/.*import md5 \([0-9a-f]*\)  \(.*\)$/\1:\2/' | sort -u); do
  h=${f%%:*}; path=$(readlink -f "${f#*:}")
  want=$(echo "$LIST" | awk -v p="$path" '$2==p {print $1}')
  if [ "$h" != "$want" ]; then wc_log "IMPORT NOT IN LIST OR MD5 DIFFERS: $path ($h vs ${want:-absent})"; RC3=4; fi
done
wc_log "import subset check exit $RC3"
wc_end || exit 5
[ $RC -eq 8 ] && { wc_log "INVESTIGATE: tb_m1.py exit 8 (a gate not met or a non-finite value): no reading from that state"; exit 8; }
[ $RC -eq 0 ] && [ $RC3 -eq 0 ] || exit 9
if [ "$WC_SMOKE" = 1 ]; then wc_log "TBM1 WRAP SMOKE OK"; else wc_log "TBM1 OK"; fi
exit 0
