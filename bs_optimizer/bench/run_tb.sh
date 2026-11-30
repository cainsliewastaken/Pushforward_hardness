#!/bin/bash
# T-b wrapper (contract active/inbox/2026-11-30_T-b-muon-group-split-rev2.2.md, md5 8d32940bed856ac2b553a5ff10d6c772).
# Built on run_a1late.sh (scoped provenance: SCOPE = bs_optimizer/bench + the pinned contract).  One loss per call:
#   ./check_repro.sh            (once, this node, after the last bs_optimizer/bench commit; must print REPRO OK)
#   GATE=Tb RUNQ_LOCK=<lane lock> YLOSS=<ce|mse> YTB_LRM=<MF3 lr_M> YTB_LRAUX=<MF3 aux rate> YTB_MF3=<MF3 run json> \
#     YTB_MF3MD5=<its md5> YOUT=<new dir> YCONMD5=8d32940bed856ac2b553a5ff10d6c772 [YN=64 smoke | YSMOKE=<smoke dir>] \
#     ./runq.sh tb_<loss> ./run_tb.sh
#   Extra state (contract stop condition, only if combine says so):  ... YTB_ANALYSE=300 YTB_FIRST=<the first call's YOUT> ...
# Order: required env; never mix runs; runq check; provenance START; aborts; tb_split.py replay (one 600-step replay per loss,
# states 150, 300, 500 captured; the replay check against MF3 at steps 10 and 20 gates everything after it); tb_split.py at each
# analysed state; combine; import subset check; END block, PROVENANCE UNCHANGED, TB OK.  Smoke (YN <= 64): one state (150).
# Hard limits: replay 5m, each state 12m -> one call <= 29 min (contract: timeout 30 min).
# Every output: 1 seed (5), 2 states per loss, preliminary.  Results go to the inboxes (main agent), never from here.
set -u
cd ~/Pushforward_hardness/bs_optimizer/bench || exit 1
: "${YOUT:?YOUT must be set}" "${YCONMD5:?YCONMD5 (contract md5) must be set}" "${YLOSS:?YLOSS (ce|mse) must be set}"
: "${YTB_LRM:?YTB_LRM (lr_M of MF3) must be set}" "${YTB_LRAUX:?YTB_LRAUX (aux rate of MF3) must be set}"
: "${YTB_MF3:?YTB_MF3 (run json of MF3) must be set}" "${YTB_MF3MD5:?YTB_MF3MD5 must be set}"
case "$YLOSS" in ce|mse) ;; *) echo "YLOSS must be ce or mse"; exit 2;; esac
CONMD5=8d32940bed856ac2b553a5ff10d6c772
[ "$YCONMD5" = "$CONMD5" ] || { echo "ABORT: YCONMD5 is not the signed contract md5 $CONMD5"; exit 3; }
if [ -e "$YOUT" ]; then echo "ABORT: $YOUT exists; use a new YOUT"; exit 3; fi
mkdir -p "$YOUT"
P="$YOUT/provenance.txt"
GITDIR=~/Pushforward_hardness
IMG=nersc/pytorch:26.01.01
CONTRACT=bs_optimizer/active/inbox/2026-11-30_T-b-muon-group-split-rev2.2.md
MUONPY=$SCRATCH/swin_long24/code/optimizer/bench/third_party/muon/muon.py
REPRO_LOG=${REPRO_LOG:-$(ls -t $SCRATCH/hn_logs/check_repro_*_$(hostname).log 2>/dev/null | head -1)}
SMOKE=0; [ "${YN:-1024}" -le 64 ] && SMOKE=1
STATES_CAP="150 300 500"                                       # captured by the one replay (capture is free; 300 = the extra state)
if [ -n "${YTB_FIRST:-}" ]; then ANALYSE=${YTB_ANALYSE:?YTB_ANALYSE must be set with YTB_FIRST}
elif [ $SMOKE = 1 ]; then ANALYSE=150; else ANALYSE=${YTB_ANALYSE:-150 500}; fi
FILES="run_tb.sh tb_split.py repro_ok.sh gate_check.py check_repro.sh a1s1b_red.py rootR.py series.py stepgap.py diag.py bso.py yardstick_seq.py runq.sh"
INPUTS="$MUONPY $YTB_MF3 $REPRO_LOG"
SCOPE="bs_optimizer/bench $CONTRACT"
provcmp() {
  local sh eh sb eb n
  read -r _ sh _ sb <<< "$(echo "$START" | head -1)"; read -r _ eh _ eb <<< "$(echo "$END" | head -1)"
  n=$(git -C $GITDIR rev-list --count $sh..$eh -- $SCOPE 2>/dev/null || echo ERR)
  echo "HEAD start $sh end $eh; branch start $sb end $eb"
  if [ "${START#*$'\n'}" != "${END#*$'\n'}" ] || [ "$sb" != "$eb" ] || [ "$n" != 0 ] || ! git -C $GITDIR diff --quiet $sh $eh -- $SCOPE; then
    echo "PROVENANCE CHANGED (bench/pinned commits since start: $n)"; return 1; fi
  if [ "$sh" = "$eh" ]; then echo "PROVENANCE UNCHANGED"
  else echo "PROVENANCE UNCHANGED (doc-only commits since start: $(git -C $GITDIR rev-list --count $sh..$eh))"; fi
}
prov() {
  echo "git $(git -C $GITDIR rev-parse HEAD) branch $(git -C $GITDIR branch --show-current)"
  echo "git status of bs_optimizer/bench + pinned files (must be empty):"; git -C $GITDIR status --porcelain -- $SCOPE
  md5sum $FILES
  echo "pinned / inputs (not in bench):"; md5sum $GITDIR/$CONTRACT $INPUTS
}
START=$(prov)
{ echo "host $(hostname) pid $$ start $(date -Is) CUDA_VISIBLE_DEVICES=${CUDA_VISIBLE_DEVICES:-unset} GATE=${GATE:-unset}"
  echo "gpu $(nvidia-smi --query-gpu=name,uuid,driver_version,memory.used,memory.total --format=csv,noheader 2>/dev/null | tr '\n' ' ')"
  echo "image $(shifterimg lookup $IMG 2>/dev/null) ($IMG)"
  echo "env Y*: $(env | grep '^Y' | sort | tr '\n' ' ')"
  echo "T-b $YLOSS: published Muon seed 5, K 600, lr_M $YTB_LRM, aux $YTB_LRAUX (MF3: $YTB_MF3); replay TF32 at the image default; states captured $STATES_CAP, analysed $ANALYSE; sets D 31001 F 31002 A 31021 drawn TF32 off; smoke $SMOKE; label: 1 seed, 2 states per loss, preliminary"
  echo "check_repro log: ${REPRO_LOG:-none found on $(hostname)}; its ARM line: $(grep -h '^ARM' "${REPRO_LOG:-/dev/null}" 2>/dev/null | tail -1)"
  echo "== START"; echo "$START"; } > "$P"
abort() { echo "ABORT: $*" | tee -a "$P"; exit 3; }
OWN=""; for i in 1 2 3 4 5 6 7 8 9 10; do OWN=$(cat ${RUNQ_LOCK:-$SCRATCH/hn_logs/bso_runlock}/owner 2>/dev/null)
  read -r H_ _ _ _ C_ <<< "$OWN"; [ "${H_:-}" = "$(hostname)" ] && [ "${C_:-}" = "$$" ] && break; OWN=""; sleep 1; done
[ -n "$OWN" ] || abort "not launched by runq.sh on this node (lock owner: $(cat ${RUNQ_LOCK:-$SCRATCH/hn_logs/bso_runlock}/owner 2>/dev/null))"
echo "RUNQ OK ($OWN)" | tee -a "$P"
[ -z "$(git -C $GITDIR status --porcelain -- $SCOPE)" ] || abort "bs_optimizer/bench or a pinned file has uncommitted changes"
RO=$(./repro_ok.sh "${REPRO_LOG:-}") || abort "${RO#REPRO NOT OK: }"  # v5.1 (G1): one verifier, repro_ok.sh
echo "$RO" | tee -a "$P"
git -C $GITDIR ls-files --error-unmatch "$CONTRACT" >/dev/null 2>&1 || abort "$CONTRACT not committed"
git -C $GITDIR diff --quiet HEAD -- "$CONTRACT" || abort "$CONTRACT differs from HEAD"
[ "$(md5sum < $GITDIR/$CONTRACT | cut -c1-32)" = "$CONMD5" ] || abort "contract md5 is not $CONMD5"
[ "$(md5sum < $YTB_MF3 | cut -c1-32)" = "$YTB_MF3MD5" ] || abort "MF3 json $YTB_MF3 md5 is not $YTB_MF3MD5"
[ "$(md5sum < $MUONPY | cut -c1-32)" = 94073fa1508c12445c0ffe369281d84b ] || abort "muon.py is not the pinned published file"
echo "PINS OK (contract $CONMD5, MF3 $YTB_MF3MD5, muon.py 94073fa1)" | tee -a "$P"
if [ $SMOKE = 0 ]; then
  : "${YSMOKE:?YSMOKE (the smoke run directory of this loss) must be set for the full run}"
  grep -q 'TB OK' "$YSMOKE/provenance.txt" 2>/dev/null || abort "smoke $YSMOKE does not end with TB OK"
  grep -q "^T-b $YLOSS: published Muon seed 5, K 600, lr_M $YTB_LRM, aux $YTB_LRAUX " "$YSMOKE/provenance.txt" || abort "smoke $YSMOKE is not this loss and rate pair"
  echo "SMOKE OK ($YSMOKE)" | tee -a "$P"
fi
export YLOSS YSEED=5
if [ $SMOKE = 0 ]; then export YDEV=cuda; else export YDEV=${YDEV:-cuda}; fi   # tb_split.py exits if the device differs
echo "YDEV $YDEV" | tee -a "$P"
unset YSTATE YTB_SMOKE                                             # tb_split.py refuses YSTATE; no smoke override on the node
RC=0
if [ -z "${YTB_FIRST:-}" ]; then                                   # ---- the one replay of this loss
  RD=$YOUT/replay
  YOUT=$RD YK=600 YTB_STATES="$STATES_CAP" timeout --signal=TERM --kill-after=30 5m shifter --image=$IMG python -u tb_split.py replay > "$YOUT/replay.log" 2>&1
  RC=$?; echo "tb_split.py replay exit $RC$([ $RC -eq 3 ] && echo ' (REPLAY DOES NOT REPRODUCE or a gating flag: stop)')" | tee -a "$P"
  grep -E '^\[.*\] (GROUPS|CAPTURED|REPLAY CHECK|REPLAY DONE)' "$YOUT/replay.log" | tee -a "$P"
  PREV=""
else                                                               # ---- extra state from the first call's replay
  RD=$YTB_FIRST/replay
  grep -q 'TB OK' "$YTB_FIRST/provenance.txt" 2>/dev/null || abort "first call $YTB_FIRST does not end with TB OK"
  PREV="$YTB_FIRST/s150/results.json $YTB_FIRST/s500/results.json"
fi
RMD5=$(md5sum < $RD/results.json 2>/dev/null | cut -c1-32)
echo "replay $RD results.json md5 ${RMD5:-missing}" | tee -a "$P"
if [ $RC -eq 0 ]; then
  for S in $ANALYSE; do
    YTB_STATE=$S YIN=$RD YRESMD5=$RMD5 YOUT=$YOUT/s$S \
      timeout --signal=TERM --kill-after=60 12m shifter --image=$IMG python -u tb_split.py > "$YOUT/s$S.log" 2>&1
    R=$?; echo "tb_split.py state $S exit $R$([ $R -eq 124 ] && echo ' (timeout 12m: partial results in results.json)')$([ $R -eq 8 ] && echo ' (NON-FINITE: arithmetic fault to find and fix before use)')" | tee -a "$P"
    grep -E '^\[.*\] (GROUP NORMS|S1|RAY|LINE|FRACTION|SUMMARY)' "$YOUT/s$S.log" | tee -a "$P"
    [ $R -eq 0 ] || { RC=$R; break; }
  done
fi
if [ $RC -eq 0 ] && [ $SMOKE = 0 ]; then
  shifter --image=$IMG python -u tb_split.py combine $PREV $(for S in $ANALYSE; do echo $YOUT/s$S/results.json; done) $YOUT/combined_$YLOSS.json > "$YOUT/combine.log" 2>&1
  RC=$?; echo "combine exit $RC" | tee -a "$P"; grep '^OUTCOME' "$YOUT/combine.log" | tee -a "$P"
fi

RC3=0                                                            # import subset check (run_a1s3.sh)
LIST=$(md5sum $(for f in $FILES; do readlink -f $f; done))
for f in $(grep -h 'import md5 ' "$YOUT"/s*.log 2>/dev/null | sed 's/.*import md5 \([0-9a-f]*\)  \(.*\)$/\1:\2/' | sort -u); do
  h=${f%%:*}; path=$(readlink -f "${f#*:}")
  want=$(echo "$LIST" | awk -v p="$path" '$2==p {print $1}')
  if [ "$h" != "$want" ]; then echo "IMPORT NOT IN LIST OR MD5 DIFFERS: $path ($h vs ${want:-absent})" | tee -a "$P"; RC3=4; fi
done
echo "import subset check exit $RC3" | tee -a "$P"
for S in $ANALYSE; do
  python3 -c "import json; r=json.load(open('$YOUT/s$S/results.json')); print('state $S NONFINITE', len(r.get('nonfinite_paths', ['missing'])), 'FLAGS', r.get('flags'), 'REPLAY REPORT', r.get('replay_report_flags'))" 2>&1 | tee -a "$P"
done

END=$(prov)
{ echo "== END $(date -Is)"; echo "$END"; } >> "$P"
provcmp | tee -a "$P"; [ ${PIPESTATUS[0]} -eq 0 ] || exit 5
[ $RC -eq 0 ] && [ $RC3 -eq 0 ] || exit 6
echo "TB OK" | tee -a "$P"
