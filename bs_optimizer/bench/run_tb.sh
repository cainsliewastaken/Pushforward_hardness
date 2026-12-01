#!/bin/bash
# T-b wrapper (contract active/inbox/2026-11-30_T-b-muon-group-split-rev2.2.md, md5 8d32940bed856ac2b553a5ff10d6c772).
# code_r01 (2026-11-30, answer to cam's delta FAIL, Tb_code.md item 4): built on bench/wrap_common.sh. Every refusal (usage,
# runq, clean tree, repro_ok, contract/MF3/muon.py pins, smoke and first-call chain, GPU memory, smoke switches under GATE) runs
# BEFORE any mkdir or write, so a refused attempt leaves nothing and the same signed RUN line can be retried on the same YOUT.
# One loss per call (RUN lines unchanged; they carry no YDEV, so YDEV=cuda is set here as before, except in a wrapper smoke):
#   ./check_repro.sh            (once, this node, after the last bs_optimizer/bench commit; must print REPRO OK)
#   GATE=Tb RUNQ_LOCK=<lane lock> YLOSS=<ce|mse> YTB_LRM=<MF3 lr_M> YTB_LRAUX=<MF3 aux rate> YTB_MF3=<MF3 run json> \
#     YTB_MF3MD5=<its md5> YOUT=<new dir> YCONMD5=8d32940bed856ac2b553a5ff10d6c772 [YN=64 smoke | YSMOKE=<smoke dir>] \
#     ./runq.sh tb_<loss> ./run_tb.sh
#   Extra state (contract stop condition, only if combine says so):  ... YTB_ANALYSE=300 YTB_FIRST=<the first call's YOUT> ...
# Wrapper smoke (login CPU, GATE unset; wc_init refuses it otherwise): Tb_WRAP_SMOKE=1 YDEV=cpu CUDA_VISIBLE_DEVICES= YN=64 ...
#   runq and repro_ok are stubbed by wrap_common; the replay runs with YTB_SMOKE=1 (a CPU replay cannot meet MF3's GPU 1e-6
#   check), unless Tb_WRAP_REPLAYCHECK=1 keeps the real check (to exercise the replay-miss stop). It ends with
#   "TB WRAP SMOKE OK", never "TB OK", so a wrapper smoke can never stand in for a signed smoke (chain greps are ^TB OK$).
# Exit codes: 2 usage; 3 refusal before any write (retry the same RUN line); 5 provenance changed; 6 GPU busy (wrap_common,
#   before any write; retry later); 8 INVESTIGATE (replay does not reproduce MF3 / gating flag; or a non-finite value);
#   9 a script failed (timeout, crash, import subset check). 0 with TB OK.
# Hard limits: replay 5m, each state 12m, combine 5m -> one call <= 34 min.
# Every output: 1 seed (5), 2 states per loss, preliminary.  Results go to the inboxes (main agent), never from here.
set -u
[ "${Tb_WRAP_SMOKE:-0}" = 1 ] || export YDEV=cuda                 # gated and non-smoke runs: cuda (as the old L82)
. "$(dirname "${BASH_SOURCE[0]}")/wrap_common.sh"
wc_init Tb
for v in YOUT YCONMD5 YLOSS YTB_LRM YTB_LRAUX YTB_MF3 YTB_MF3MD5; do [ -n "${!v:-}" ] || { echo "usage: $v must be set"; exit 2; }; done
case "$YLOSS" in ce|mse) ;; *) echo "usage: YLOSS must be ce or mse"; exit 2;; esac
wc_refuse_on_gate Tb_WRAP_REPLAYCHECK
CONMD5=8d32940bed856ac2b553a5ff10d6c772
[ "$YCONMD5" = "$CONMD5" ] || wc_refuse "YCONMD5 is not the signed contract md5 $CONMD5"
IMG=nersc/pytorch:26.01.01
CONTRACT=bs_optimizer/active/inbox/2026-11-30_T-b-muon-group-split-rev2.2.md
MUONPY=$SCRATCH/swin_long24/code/optimizer/bench/third_party/muon/muon.py
REPRO_LOG=${REPRO_LOG:-$(ls -t $SCRATCH/hn_logs/check_repro_*_$(hostname).log 2>/dev/null | head -1)}
SMOKE=0; [ "${YN:-1024}" -le 64 ] && SMOKE=1
STATES_CAP="150 300 500"                                       # captured by the one replay (capture is free; 300 = the extra state)
if [ -n "${YTB_FIRST:-}" ]; then [ -n "${YTB_ANALYSE:-}" ] || { echo "usage: YTB_ANALYSE must be set with YTB_FIRST"; exit 2; }; ANALYSE=$YTB_ANALYSE
elif [ $SMOKE = 1 ]; then ANALYSE=150; else ANALYSE=${YTB_ANALYSE:-150 500}; fi
WC_FILES="run_tb.sh wrap_common.sh tb_split.py repro_ok.sh gate_check.py check_repro.sh a1s1b_red.py rootR.py series.py stepgap.py diag.py bso.py yardstick_seq.py runq.sh"
WC_INPUTS="$MUONPY $YTB_MF3 ${REPRO_LOG:-}"
WC_SCOPE="bs_optimizer/bench $CONTRACT"

# ---- refusals: nothing is created or written before wc_begin ----
wc_check_absent "$YOUT"
wc_check_runq
wc_check_clean
wc_check_repro
wc_check_contract "$CONTRACT" "$CONMD5"
wc_check_pin "$YTB_MF3" "$YTB_MF3MD5" "MF3 json $YTB_MF3"
wc_check_pin "$MUONPY" 94073fa1508c12445c0ffe369281d84b "muon.py (the pinned published file)"
wc_say "PINS OK (contract $CONMD5, MF3 $YTB_MF3MD5, muon.py 94073fa1)"
if [ $SMOKE = 0 ]; then
  [ -n "${YSMOKE:-}" ] || wc_refuse "YSMOKE (the smoke run directory of this loss) must be set for the full run"
  wc_check_grep "$YSMOKE/provenance.txt" '^TB OK$' "smoke $YSMOKE does not end with TB OK"
  wc_check_grep "$YSMOKE/provenance.txt" "^T-b $YLOSS: published Muon seed 5, K 600, lr_M $YTB_LRM, aux $YTB_LRAUX " "smoke $YSMOKE is not this loss and rate pair"
  wc_say "SMOKE OK ($YSMOKE)"
fi
if [ -n "${YTB_FIRST:-}" ]; then
  wc_check_grep "$YTB_FIRST/provenance.txt" '^TB OK$' "first call $YTB_FIRST does not end with TB OK"
  [ -f "$YTB_FIRST/replay/results.json" ] || wc_refuse "first call $YTB_FIRST has no replay/results.json"
  wc_say "FIRST CALL OK ($YTB_FIRST)"
fi
wc_check_gpu_mem 4096                                          # D3 S1 / BESTGAIN convention; skipped on CPU; exit 6 = busy, retry

# ---- writes start here ----
wc_begin "$YOUT/provenance.txt" "$YOUT"
P=$WC_P
wc_log "image $(shifterimg lookup $IMG 2>/dev/null) ($IMG)"
wc_log "T-b $YLOSS: published Muon seed 5, K 600, lr_M $YTB_LRM, aux $YTB_LRAUX (MF3: $YTB_MF3); replay TF32 at the image default; states captured $STATES_CAP, analysed $ANALYSE; sets D 31001 F 31002 A 31021 drawn TF32 off; smoke $SMOKE; label: 1 seed, 2 states per loss, preliminary"
wc_log "check_repro log: ${REPRO_LOG:-none found on $(hostname)}; its ARM line: $(grep -h '^ARM' "${REPRO_LOG:-/dev/null}" 2>/dev/null | tail -1)"
export YLOSS YSEED=5 YDEV
wc_log "YDEV $YDEV"
unset YSTATE YTB_SMOKE                                             # tb_split.py refuses YSTATE; no smoke override on a gated run
if [ "$WC_SMOKE" = 1 ]; then
  export OMP_NUM_THREADS=${OMP_NUM_THREADS:-4} MKL_NUM_THREADS=${MKL_NUM_THREADS:-4}
  if [ "${Tb_WRAP_REPLAYCHECK:-0}" = 1 ]; then wc_log "WRAPPER SMOKE: real replay check kept (Tb_WRAP_REPLAYCHECK=1)"
  else export YTB_SMOKE=1; wc_log "WRAPPER SMOKE: YTB_SMOKE=1 (CPU replay cannot meet MF3's GPU 1e-6 check; not a gated run)"; fi
fi
RC=0; WHY=""
if [ -z "${YTB_FIRST:-}" ]; then                                   # ---- the one replay of this loss
  RD=$YOUT/replay
  YOUT=$RD YK=600 YTB_STATES="$STATES_CAP" timeout --signal=TERM --kill-after=30 5m shifter --image=$IMG python -u tb_split.py replay > "$YOUT/replay.log" 2>&1
  RC=$?; wc_log "tb_split.py replay exit $RC"
  if [ $RC -eq 3 ]; then WHY="INVESTIGATE: tb_split.py replay exit 3 (REPLAY DOES NOT REPRODUCE MF3 at steps 10/20 to 1e-6, or a gating flag): stop the plan; wrapper exit 8"; RC=8; fi
  grep -E '^\[.*\] (GROUPS|CAPTURED|REPLAY CHECK|REPLAY DONE)' "$YOUT/replay.log" | tee -a "$P"
  PREV=""
else                                                               # ---- extra state from the first call's replay
  RD=$YTB_FIRST/replay
  PREV="$YTB_FIRST/s150/results.json $YTB_FIRST/s500/results.json"
fi
RMD5=$(md5sum < $RD/results.json 2>/dev/null | cut -c1-32)
wc_log "replay $RD results.json md5 ${RMD5:-missing}"
if [ $RC -eq 0 ]; then
  for S in $ANALYSE; do
    YTB_STATE=$S YIN=$RD YRESMD5=$RMD5 YOUT=$YOUT/s$S \
      timeout --signal=TERM --kill-after=60 12m shifter --image=$IMG python -u tb_split.py > "$YOUT/s$S.log" 2>&1
    R=$?; wc_log "tb_split.py state $S exit $R$([ $R -eq 124 ] && echo ' (timeout 12m: partial results in results.json)')$([ $R -eq 8 ] && echo ' (INVESTIGATE: NON-FINITE value: arithmetic fault to find and fix before use)')"
    grep -E '^\[.*\] (GROUP NORMS|S1|RAY|LINE|FRACTION|SUMMARY)' "$YOUT/s$S.log" | tee -a "$P"
    [ $R -eq 0 ] || { RC=$R; [ $R -eq 8 ] && WHY="INVESTIGATE: non-finite value at state $S (tb_split.py exit 8)"; break; }
  done
fi
if [ $RC -eq 0 ] && [ $SMOKE = 0 ]; then
  timeout --signal=TERM --kill-after=30 5m shifter --image=$IMG python -u tb_split.py combine $PREV $(for S in $ANALYSE; do echo $YOUT/s$S/results.json; done) $YOUT/combined_$YLOSS.json > "$YOUT/combine.log" 2>&1
  RC=$?; wc_log "combine exit $RC"; grep '^OUTCOME' "$YOUT/combine.log" | tee -a "$P"
fi

RC3=0                                                            # import subset check (run_a1s3.sh)
LIST=$(md5sum $(for f in $WC_FILES; do readlink -f $f; done))
for f in $(grep -h 'import md5 ' "$YOUT"/s*.log 2>/dev/null | sed 's/.*import md5 \([0-9a-f]*\)  \(.*\)$/\1:\2/' | sort -u); do
  h=${f%%:*}; path=$(readlink -f "${f#*:}")
  want=$(echo "$LIST" | awk -v p="$path" '$2==p {print $1}')
  if [ "$h" != "$want" ]; then wc_log "IMPORT NOT IN LIST OR MD5 DIFFERS: $path ($h vs ${want:-absent})"; RC3=4; fi
done
wc_log "import subset check exit $RC3"
for S in $ANALYSE; do
  if [ -f "$YOUT/s$S/results.json" ]; then
    python3 -c "import json; r=json.load(open('$YOUT/s$S/results.json')); print('state $S NONFINITE', len(r.get('nonfinite_paths', ['missing'])), 'FLAGS', r.get('flags'), 'REPLAY REPORT', r.get('replay_report_flags'))" 2>&1 | tee -a "$P"
  else wc_log "state $S results.json absent (step not run or stopped)"; fi
done

wc_end || exit 5
[ $RC -eq 8 ] && { wc_log "$WHY"; exit 8; }
[ $RC -eq 0 ] && [ $RC3 -eq 0 ] || exit 9
if [ "$WC_SMOKE" = 1 ]; then wc_log "TB WRAP SMOKE OK"; else wc_log "TB OK"; fi
exit 0
