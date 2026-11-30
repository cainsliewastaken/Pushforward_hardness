#!/bin/bash
# P1 rev 12.2 wrapper (contract bs_optimizer/active/inbox/2026-11-30_P1-cheap-R-rev12.2.md, md5 294b7e53..., "Cost", "Command",
# "Provenance").  Built on run_a1s3.sh (scoped provenance: SCOPE = bs_optimizer/bench + the pinned contract).  Runs outside the image:
#   ./check_repro.sh   (once, this node, after the last bs_optimizer/bench commit; verified here by ./repro_ok.sh)
#   started in bench by runq.sh or the runner (gate v5.1; GATE and RUNQ_LOCK are set by the runner, never as command words):
#   RUN: P1_rough_smoke | YMODE=smoke YOUT=$SCRATCH/hn_logs/bso_P1_rough_smoke YCONMD5=294b7e53884f96d1b11de82705ce623c ./run_p1.sh
#   RUN: P1_rough | YOUT=$SCRATCH/hn_logs/bso_P1_rough YSMOKE=$SCRATCH/hn_logs/bso_P1_rough_smoke YCONMD5=294b7e53884f96d1b11de82705ce623c ./run_p1.sh
# Order: required env; runq check; provenance START; aborts (clean tree, REPRO, contract md5, pinned states, F1c json); p1_rough.py
# for ce then mse (one process per loss: yardstick_seq reads YLOSS at import); summarize -> $YOUT/summary.json; import subset check;
# END block, PROVENANCE UNCHANGED, P1 OK (full) / P1 SMOKE OK (smoke).
# Hard limits: full 13 min per loss + 2 min summary (contract timeout 30 min overall, 28 min used); smoke 6 min per loss.
# The smoke: one state (150) and one direction (soap), one point, every candidate printed, both losses, full pool and CG;
#   its timing projects the full run, which must fit 2 x 13 min.
# Every output: 1 seed, preliminary, estimate-relative.  Results go to active/inbox/ (main agent), never from here.
# GATE: required in the environment (abort if unset).  runq.sh v5.1 exports GATE=<id> to the gated child after gate_check.py has
#   validated it; a command cannot set GATE itself.  The gate decision is runq.sh/gate_check.py's; this wrapper records the id.
set -u
cd ~/Pushforward_hardness/bs_optimizer/bench || exit 1
: "${YOUT:?YOUT must be set}" "${YCONMD5:?YCONMD5 (contract md5) must be set}" "${GATE:?GATE must be set (exported by runq.sh v5.1 after gate_check)}"
YMODE=${YMODE:-full}
case "$YMODE" in full|smoke) ;; *) echo "ABORT: YMODE must be full or smoke"; exit 3;; esac
if [ -e "$YOUT" ]; then echo "ABORT: $YOUT exists; use a new YOUT"; exit 3; fi
mkdir -p "$YOUT"
P="$YOUT/provenance.txt"
GITDIR=~/Pushforward_hardness
IMG=nersc/pytorch:26.01.01
CONTRACT=bs_optimizer/active/inbox/2026-11-30_P1-cheap-R-rev12.2.md
SOAPPY=$SCRATCH/swin_long24/code/optimizer/bench/third_party/soap/soap.py
PIN150=$SCRATCH/hn_logs/bso_A1s1a_pilot;        PIN150MD5=b4d0304246309797baa13dc571fe59bc
PIN500=$SCRATCH/hn_logs/bso_A1s3_r1/state500;   PIN500MD5=670007d835713db7895c88fbb8c8e6e5
F1CCE=$SCRATCH/hn_logs/bso_A1_sweep0b/ce_s5.json;   F1CCEMD5=a9cde7cfa7983fead9a44a5b06d18384
F1CMSE=$SCRATCH/hn_logs/bso_A1_sweep0b/mse_s5.json; F1CMSEMD5=a9c0fb6cf1e25e3021ed3687fa3335ba
REPRO_LOG=${REPRO_LOG:-$(ls -t $SCRATCH/hn_logs/check_repro_*_$(hostname).log 2>/dev/null | head -1)}
case "$(basename "${REPRO_LOG:-none}")" in check_repro_*_"$(hostname)".log) ;; *) echo "ABORT: check_repro log ${REPRO_LOG:-none} is not from $(hostname)"; exit 3;; esac
FILES="run_p1.sh p1_rough.py repro_ok.sh runq.sh a1s1b_red.py a1s3_split.py rootR.py series.py stepgap.py bso.py diag.py yardstick_seq.py"
INPUTS="$PIN150/results.json $PIN150/tensors/theta_150.pt $PIN150/tensors/d_soap.pt $PIN500/results.json $PIN500/tensors/theta_500.pt $PIN500/tensors/d_soap.pt $F1CCE $F1CMSE $SOAPPY ${REPRO_LOG:-}"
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
{ echo "host $(hostname) pid $$ start $(date -Is) CUDA_VISIBLE_DEVICES=${CUDA_VISIBLE_DEVICES:-unset} GATE=$GATE mode $YMODE"
  echo "gpu $(nvidia-smi --query-gpu=name,uuid,driver_version,memory.used,memory.total --format=csv,noheader 2>/dev/null | tr '\n' ' ')"
  echo "image $(shifterimg lookup $IMG 2>/dev/null) ($IMG)"
  echo "env Y*: $(env | grep '^Y' | sort | tr '\n' ' ')"
  echo "SOAP seed 5, CE lr 0.025 / MSE lr 0.015, K 600; states 10 50 150 300 500 x 4 points x dirs soap gn; pool 256 (seed 31041) + batch; CG 64; carry lag0 6"
  echo "label: 1 seed, preliminary; every number an estimate relative to the order-32 pool-and-batch root test"
  echo "check_repro log: ${REPRO_LOG:-none found on $(hostname)}; its ARM line: $(grep -h '^ARM' "${REPRO_LOG:-/dev/null}" 2>/dev/null | tail -1)"
  echo "== START"; echo "$START"; } > "$P"
abort() { echo "ABORT: $*" | tee -a "$P"; exit 3; }
OWN=""; for i in 1 2 3 4 5 6 7 8 9 10; do OWN=$(cat ${RUNQ_LOCK:-$SCRATCH/hn_logs/bso_runlock}/owner 2>/dev/null)
  read -r H_ _ _ _ C_ <<< "$OWN"; [ "${H_:-}" = "$(hostname)" ] && [ "${C_:-}" = "$$" ] && break; OWN=""; sleep 1; done
[ -n "$OWN" ] || abort "not launched by runq.sh on this node (lock owner: $(cat ${RUNQ_LOCK:-$SCRATCH/hn_logs/bso_runlock}/owner 2>/dev/null))"
echo "RUNQ OK ($OWN)" | tee -a "$P"
echo "GATE $GATE (exported by runq.sh)" | tee -a "$P"
[ -z "$(git -C $GITDIR status --porcelain -- $SCOPE)" ] || abort "bs_optimizer/bench or a pinned file has uncommitted changes"
RO=$(./repro_ok.sh "${REPRO_LOG:-}" 2>&1) || abort "${RO:-repro_ok.sh gave no output}"  # v5.1 (G1): one verifier, repro_ok.sh
echo "$RO" | tee -a "$P"
git -C $GITDIR ls-files --error-unmatch "$CONTRACT" >/dev/null 2>&1 || abort "contract $CONTRACT not committed"
git -C $GITDIR diff --quiet HEAD -- "$CONTRACT" || abort "contract $CONTRACT differs from HEAD"
[ "$(md5sum < $GITDIR/$CONTRACT | cut -c1-32)" = "$YCONMD5" ] || abort "contract md5 is not YCONMD5 $YCONMD5"
[ "$(md5sum < $PIN150/results.json | cut -c1-32)" = "$PIN150MD5" ] || abort "pinned theta_150 results.json md5 is not $PIN150MD5"
[ "$(md5sum < $PIN500/results.json | cut -c1-32)" = "$PIN500MD5" ] || abort "pinned theta_500 results.json md5 is not $PIN500MD5"
[ "$(md5sum < $F1CCE | cut -c1-32)" = "$F1CCEMD5" ] || abort "F1c ce_s5.json md5 is not $F1CCEMD5"
[ "$(md5sum < $F1CMSE | cut -c1-32)" = "$F1CMSEMD5" ] || abort "F1c mse_s5.json md5 is not $F1CMSEMD5"
export YDEV=cuda YSEED=5 YK=600 YNPOOL=256 YPOOLSEED=31041 YCGIT=64 YCLAG0=6
if [ "$YMODE" = smoke ]; then
  export YSTATES=150 YNPTS=1 YDIRS=soap; TLIM=6m; YTMAX=330
else
  : "${YSMOKE:?YSMOKE (the smoke run directory) must be set for the full run}"
  grep -q 'P1 SMOKE OK' "$YSMOKE/provenance.txt" 2>/dev/null || abort "smoke $YSMOKE does not end with P1 SMOKE OK"
  # projection: per point (one soap point per loss in the smoke) x 40 points per loss + replay; CG adds ~192F per gn point
  PROJ=$(python3 -c "
import json
w=0
for L in ('ce','mse'):
    r=json.load(open('$YSMOKE/%s/results.json'%L)); t=r['timing_per_state_dir_s'][0][2]; w=max(w, r['replay']['seconds']*500/151 + 40*t*1.3)
print(int(w))" 2>/dev/null)
  [ -n "${PROJ:-}" ] || abort "no timing in $YSMOKE/{ce,mse}/results.json"
  [ "$PROJ" -le 720 ] || abort "smoke projection $PROJ s per loss exceeds 720 s (13 min limit with margin): to the active admin"
  echo "SMOKE OK: projection $PROJ s per loss (limit 720 s); smoke $YSMOKE" | tee -a "$P"
  unset YSTATES YNPTS YDIRS; TLIM=13m; YTMAX=720
fi
RC=0
for L in ce mse; do
  YLOSS=$L YTMAX=$YTMAX YOUT=$YOUT/$L timeout --signal=TERM --kill-after=30 $TLIM shifter --image=$IMG python -u p1_rough.py > "$YOUT/$L.log" 2>&1
  R=$?; echo "p1_rough.py loss $L exit $R$([ $R -eq 124 ] && echo " (timeout $TLIM: partial results in results.json)")" | tee -a "$P"
  [ $R -eq 0 ] || { RC=$R; break; }
done
if [ $RC -eq 0 ]; then
  timeout 2m shifter --image=$IMG python -u p1_rough.py summarize $YOUT/ce/results.json $YOUT/mse/results.json $YOUT/summary.json > "$YOUT/summary.log" 2>&1
  RC=$?; echo "summarize exit $RC" | tee -a "$P"
  grep '^CHOICE' "$YOUT/summary.log" | tee -a "$P"
fi
NF=$(python3 -c "import json,sys; print(sum(len(json.load(open('$YOUT/%s/results.json'%L))['nonfinite']) for L in ('ce','mse')))" 2>/dev/null || echo ERR)
echo "non-finite values: $NF (any > 0: results withheld, checked as a software or arithmetic bug, E10 item 5)" | tee -a "$P"

RC3=0                                                            # import subset check (run_a1s3.sh)
LIST=$(md5sum $(for f in $FILES; do readlink -f $f; done) $SOAPPY)
for f in $(grep -h 'import md5 ' "$YOUT"/*.log 2>/dev/null | sed 's/.*import md5 \([0-9a-f]*\)  \(.*\)$/\1:\2/' | sort -u); do
  h=${f%%:*}; path=$(readlink -f "${f#*:}")
  want=$(echo "$LIST" | awk -v p="$path" '$2==p {print $1}')
  if [ "$h" != "$want" ]; then echo "IMPORT NOT IN LIST OR MD5 DIFFERS: $path ($h vs ${want:-absent})" | tee -a "$P"; RC3=4; fi
done
echo "import subset check exit $RC3" | tee -a "$P"

END=$(prov)
{ echo "== END $(date -Is)"; echo "$END"; } >> "$P"
provcmp | tee -a "$P"; [ ${PIPESTATUS[0]} -eq 0 ] || exit 5
[ $RC -eq 0 ] && [ $RC3 -eq 0 ] && [ "$NF" = 0 ] || exit 6
if [ "$YMODE" = smoke ]; then echo "P1 SMOKE OK" | tee -a "$P"; else echo "P1 OK" | tee -a "$P"; fi
