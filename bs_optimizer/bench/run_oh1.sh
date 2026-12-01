#!/bin/bash -l
# run_oh1.sh -- OH1 revive v1 (contract active/inbox/2026-11-29_worker_OH1-revive-v1.md): published SOAP at the tuned rate and the
# derived design arms on top of it, CE, seed 5, K steps.  Order: check_repro.sh, then a smoke run (SMOKE steps), then the full run;
# the runs go through runq.sh.  Provenance as sweep0b.sh: clean bs_optimizer tree, check_repro log, md5 of every file the result
# depends on, recorded at start and end and compared.
# Usage: run_oh1.sh [K]   (K=600)   env: ARMSET=v1|v2|v3|v4 (v4: also SPS or T6=1, ARMI, YCONMD5 (mse: the OH1v4_MSE contract md5; P1/F21 file fixed in the script); see the v4 block), SMOKE=n (only the smoke run, n steps), YSEEDS (default "5"), OUT (default below),
#   YLOSS=ce|mse, ARMI=i (v3: only arm i of the set -- one queue line per arm and seed, each under its own lane lock RUNQ_LOCK),
#   YCONMD5 (v3: md5 of the pinned, committed contract; required)
#   ARMSET=gap (MSEgap rev 5.2): ARMI=1 (arm A, gain=sched) or 2 (arm B, replay + shadow + saves + one-step tests), YLOSS=mse,
#   YSEEDS=5|6, SPS, OUT_V4 (a new folder), YCONMD5 (090e6bf1...); see the gap block
set -u
CODE=$(cd "$(dirname "$0")" && pwd)                     # where oh1.py lives (held/oh1 now; bench/ once committed)
BENCH=~/Pushforward_hardness/bs_optimizer/bench
GITDIR=~/Pushforward_hardness
export PYTHONPATH=$CODE:$BENCH
K=${1:-600}
OUT=${OUT:-$SCRATCH/hn_logs/bso_OH1_v1${SMOKE:+_smoke}}; mkdir -p $OUT
SOAPPY=$SCRATCH/swin_long24/code/optimizer/bench/third_party/soap/soap.py
LOSS=${YLOSS:-ce}   # ce | mse (2026-11-29); tuned SOAP rate per loss: STATUS.json baseline.tuned_rate
case "$LOSS" in ce|mse) ;; *) echo "YLOSS must be ce or mse"; exit 2;; esac
SOAPLR=$([ "$LOSS" = mse ] && echo 0.015 || echo 0.025)
ARMS='[{"opt":"soap","lr0":0.025},
 {"basis":"samp","prec":"gn","gain":"pi1","trans":"gnd","eta":"line"},
 {"basis":"samp","prec":"gn","gain":"pi1","lamavg":"ema","trans":"gnd","eta":"line"},
 {"basis":"samp","prec":"gn","gain":"const","trans":"gnd","eta":"line"},
 {"basis":"samp","prec":"gn","gain":"pool","trans":"gnd","eta":"line"},
 {"basis":"samp","prec":"gn","gain":"pi1","trans":"exact","eta":"line"},
 {"basis":"samp","prec":"gn","gain":"pi1","trans":"gnd","eta":"jvp","c":1}]'
NARMS=7
if [ "${ARMSET:-v1}" = v2 ]; then   # OH1 v2 (contract held/oh1/2026-11-29_worker_OH1-revive-v2.md), provisional list
  C='"basis":"samp","prec":"gn","trans":"gnd","gne":2,"rint":10,"gain":"const"'
  ARMS="[{\"opt\":\"soap\",\"lr0\":$SOAPLR},{$C,\"eta\":\"jvp\",\"xfit\":1},{$C,\"eta\":\"jvp\",\"xfit\":1,\"beyond\":\"real\"},{$C,\"eta\":\"line\",\"k\":2,\"xfit\":1},{$C,\"eta\":\"jvp\",\"xfit\":1,\"decay\":1}]"
  NARMS=5
  OUT=${OUT_V2:-$OUT}
fi
if [ "${ARMSET:-v1}" = v3 ]; then   # OH1-r3 (contract rev 6): decision arms 1, 6, 2 (M3 gain pi1, no cap, scale on separate sequences, xsep);
  # controls 3 (gain=const, [OH2] pairing), 4 (edge=ratio, disclosed etol/nback), 5 (ashr=2).  Orders fixed at 1 and recorded (F5).
  # Arms 7, 8 = arms 1, 2 with lean=0 (exact up to float rounding): with arms 1, 2 they measure the run noise sigma_r (step 1).
  C='"basis":"samp","prec":"gn","trans":"gnd","eta":"jvp","xfit":1,"xsep":1,"ktr":1,"gdeg":1,"kedge":1,"lean":1'
  ARMS="[{\"opt\":\"soap\",\"lr0\":$SOAPLR},
 {$C,\"gain\":\"pi1\",\"gne\":2,\"edge\":\"none\"},
 {$C,\"gain\":\"pi1\",\"gne\":4,\"edge\":\"none\",\"jsub\":8},
 {$C,\"gain\":\"const\",\"gne\":4,\"edge\":\"none\",\"jsub\":8},
 {$C,\"gain\":\"pi1\",\"gne\":4,\"edge\":\"ratio\",\"etol\":0.25,\"nback\":4,\"jsub\":8},
 {$C,\"gain\":\"pi1\",\"gne\":4,\"edge\":\"none\",\"jsub\":8,\"ashr\":2},
 {$C,\"gain\":\"pi1\",\"gne\":2,\"edge\":\"none\",\"jsub\":8},
 {${C%,\"lean\":1},\"lean\":0,\"gain\":\"pi1\",\"gne\":2,\"edge\":\"none\"},
 {${C%,\"lean\":1},\"lean\":0,\"gain\":\"pi1\",\"gne\":4,\"edge\":\"none\",\"jsub\":8},
 {$C,\"gain\":\"pool\",\"gne\":2,\"edge\":\"none\"},
 {${C/,\"xsep\":1/,\"xsep\":0},\"gain\":\"pi1\",\"gne\":2,\"edge\":\"none\"}]"
  NARMS=11; NSUM=9   # diagnostics: arm 9 = arm 1 with gain=pool, arm 10 = arm 1 with xsep=0; per-seed summaries stay on arms 0-8
  OUT=${OUT_V3:-$SCRATCH/hn_logs/bso_OH1_v3_${LOSS}${SMOKE:+_smoke}}; mkdir -p $OUT
  CONTRACT=bs_optimizer/active/inbox/2026-11-29_worker_OH1-r3-contract-rev6.md   # pinned (F2), as run_a2_steps.sh
  : "${YCONMD5:?YCONMD5 (contract md5) must be set for ARMSET=v3}"
fi
if [ "${ARMSET:-v1}" = v4 ]; then   # OH1 v4 (contract active/inbox/2026-11-30_OH1-v4-rev3.1.md, md5 8a2fa97a..., signed ALL_FOUR_PASS):
  # index i = the contract's arm i.  0: published SOAP (F1c), the reference, NOT rerun (refused below); 1: design, gain=ppool;
  # 2: control, gain=const (SOAP's beta1 0.9); 3: control, gain=pool (per step, current reading included), seed 5 only;
  # 4: T3c, arm 2 at v2's settings (xfit=1, edge=R with carry rint=10, kR 24; the v2 arm-1 dict, unchanged), against v2's logs.
  # Common (1-3): SOAP basis from sampled outputs, gn prec, gnd transport (ktr 1), gne 2, lamavg pi1, jvp scale on 32 separate
  # sequences (xsep, jsub 32), lean 0; root test every step at K = 24 and 32 from one series on those sequences; two-sided cap
  # at 0.999 rho^_32 (owner's guard); per-step log; every 10 steps the 256-sequence pool check and the late-phase readout.
  C='"basis":"samp","prec":"gn","trans":"gnd","gne":2,"lamavg":"pi1","eta":"jvp","xfit":1,"xsep":1,"jsub":32,"lean":0,"ktr":1,"gdeg":1,"kedge":1,"edge":"R","rint":1,"kR":32,"kR2":24,"cap2":1,"rcap":0.999,"plog":1,"pchk":10,"npool":256,"late":1,"tre":50,"geps":0.05,"nkap":8,"rise":50,"xchi":10'
  C2='"basis":"samp","prec":"gn","trans":"gnd","gne":2,"rint":10,"gain":"const"'
  CM='"capset":"pool","p1k":50,"n1k":1024'   # OH1v4_MSE: added to arms 1-3 for YLOSS=mse only (below)
  ARMS="[{\"opt\":\"soap\",\"lr0\":$SOAPLR},{$C,\"gain\":\"ppool\"},{$C,\"gain\":\"const\"},{$C,\"gain\":\"pool\"},{$C2,\"eta\":\"jvp\",\"xfit\":1}]"
  NARMS=5
  OUT=${OUT_V4:-$SCRATCH/hn_logs/bso_OH1_v4_${LOSS}${SMOKE:+_smoke}}; mkdir -p $OUT
  CONTRACT=bs_optimizer/active/inbox/2026-11-30_OH1-v4-rev3.1.md   # pinned (F2)
  : "${YCONMD5:?YCONMD5 (contract md5) must be set for ARMSET=v4}"
  [ -n "${ARMI:-}" ] || { echo "ARMSET=v4 runs one arm per call: set ARMI (1, 2, 3 or 4)"; exit 2; }
  [ "$ARMI" != 0 ] || { echo "ARMSET=v4: arm 0 is published SOAP (F1c), the reference; it is not rerun (contract)"; exit 2; }
  if [ "$ARMI" = 3 ] && [ "${YSEEDS:-5}" != 5 ]; then echo "ARMSET=v4: arm 3 runs at seed 5 only (contract, a4 R-S3)"; exit 2; fi
  if [ "$LOSS" = mse ]; then   # the MSE leg waits for P1's result (contract): a COMMITTED file naming it, checked by path and md5.
    # OH1v4_MSE (contract active/inbox/2026-11-30_OH1v4-MSE-rev2.md, md5 fa272f21..., signed ALL_FOUR_PASS): P1's result is F21,
    # committed as the merged fact draft below (immutable once merged; knowledge/soap/FACTS.md is not pinned because later merges
    # change its md5).  Fixed here, not taken from the environment.
    P1_FILE=bs_optimizer/knowledge/inbox/merged/2026-11-30_1220_knowledge-admin_P1-rough-fact-draft.md
    P1_MD5=b8f723beb654ecd998e06c617aecc2eb
    git -C $GITDIR ls-files --error-unmatch "$P1_FILE" >/dev/null 2>&1 || { echo "ARMSET=v4: P1 result $P1_FILE is not committed"; exit 2; }
    [ -z "$(git -C $GITDIR status --porcelain -- "$P1_FILE")" ] || { echo "ARMSET=v4: P1 result $P1_FILE has uncommitted changes"; exit 2; }
    [ "$(md5sum < $GITDIR/$P1_FILE | cut -c1-32)" = "$P1_MD5" ] || { echo "ARMSET=v4: P1 result $P1_FILE md5 is not P1_MD5 $P1_MD5"; exit 2; }
    grep -q '^## F21' $GITDIR/$P1_FILE || { echo "ARMSET=v4: P1 result $P1_FILE does not hold F21"; exit 2; }
    # The MSE leg's cap: the root test on the 256-sequence held-out pool plus the xsep set every step (capset=pool), the 1024 check
    # every 50 steps, content-hash disjoint pools (oh1.py).  Arms 1-3 only (the contract's runs); T3c (arm 4) is CE only.
    [ "$ARMI" != 4 ] || { echo "ARMSET=v4 YLOSS=mse: arm 4 (T3c) is not in the MSE contract's runs"; exit 2; }
    ARMS="[{\"opt\":\"soap\",\"lr0\":$SOAPLR},{$C,\"gain\":\"ppool\",$CM},{$C,\"gain\":\"const\",$CM},{$C,\"gain\":\"pool\",$CM},{$C2,\"eta\":\"jvp\",\"xfit\":1}]"
    CONTRACT0=$CONTRACT; CONTRACT0_MD5=8a2fa97a622da0dda1487d7a9c71fba9   # OH1_v4.md: everything the MSE contract does not state
    CONTRACT=bs_optimizer/active/inbox/2026-11-30_OH1v4-MSE-rev2.md       # pinned (F2); YCONMD5 is this file's md5 (fa272f21...)
  fi
  # Timeout (contract: "set from T6's measured s/step (1.5 x 600 x s/step per run)"): SPS = T6's measured seconds per step.
  # For T6 itself (before any measurement) set T6=1: SPS = 8 (code audit: generous, so T6 cannot time out before it measures;
  # the order-32 series and the pool check are expected above the r3 logs' 2.0-3.1 s/step; the limit only caps waste)
  [ "${T6:-}" = 1 ] && SPS=${SPS:-8}
  : "${SPS:?ARMSET=v4: SPS (seconds per step measured in T6) must be set; T6=1 for the T6 runs themselves}"
fi
if [ "${ARMSET:-v1}" = gap ]; then   # MSEgap rev 5.2 (contract active/inbox/2026-11-30_1445_active-admin_OH1v4-MSE-gain-gap-rev5.2.md,
  # md5 090e6bf1..., signed ALL_FOUR_PASS): why OH1 v4's derived gain ends ~2.7x worse than the fixed gain on MSE, by ablation.
  # index 1 = arm A: gain=sched, ppool's own Kalman-path update with chi from bench/mse_gap_sched_s<seed>.json (arm 1's logged
  #   per-tensor 50-step block statistics, written by bench/mse_gap_sched.py); 600 steps.
  # index 2 = arm B: arm 1 of the MSE leg (gain=ppool) replayed to k = 500 of the K = 600 run, with the read-only shadow const
  #   memory (shadowc) and state saves at k = 60, 100, 300, 500; then the replay check against the arm-1 log (any difference stops
  #   B) and bench/mse_gap_onestep.py's one-step tests at the saved states.  Arm 0 (published SOAP) is not run.
  # Every other key: the v4 MSE leg's arm keys (C and CM of the v4 block, copied verbatim; the replay check compares B's arm, minus
  # shadowc/save/kstop, with the arm-1 log's arm dict).  One arm and one seed (5 or 6) per call; OUT_V4 a new folder per run.
  [ "$LOSS" = mse ] || { echo "ARMSET=gap: YLOSS=mse only (contract)"; exit 2; }
  C='"basis":"samp","prec":"gn","trans":"gnd","gne":2,"lamavg":"pi1","eta":"jvp","xfit":1,"xsep":1,"jsub":32,"lean":0,"ktr":1,"gdeg":1,"kedge":1,"edge":"R","rint":1,"kR":32,"kR2":24,"cap2":1,"rcap":0.999,"plog":1,"pchk":10,"npool":256,"late":1,"tre":50,"geps":0.05,"nkap":8,"rise":50,"xchi":10'
  CM='"capset":"pool","p1k":50,"n1k":1024'
  ARMS="[{\"opt\":\"soap\",\"lr0\":$SOAPLR},{$C,\"gain\":\"sched\",$CM,\"sched\":\"$CODE/mse_gap_sched_s{seed}.json\"},{$C,\"gain\":\"ppool\",$CM,\"shadowc\":1,\"save\":\"60,100,300,500\",\"kstop\":500}]"
  NARMS=3
  [ -n "${ARMI:-}" ] || { echo "ARMSET=gap runs one arm per call: set ARMI (1 = A, 2 = B)"; exit 2; }
  [ "$ARMI" != 0 ] || { echo "ARMSET=gap: arm 0 is published SOAP (F1c), the reference; it is not run"; exit 2; }
  case "${YSEEDS:-5}" in 5|6) ;; *) echo "ARMSET=gap: YSEEDS must be one seed, 5 or 6 (contract)"; exit 2;; esac
  REFDIR=$SCRATCH/hn_logs/bso_OH1_v4_mse   # arms 1 and 2 of the MSE leg (read only); md5s: contract (arm 1), logs (arm 2)
  refmd5() { case $1 in 5_a1) echo a0bf2041cd0c170d2de88d482634c52c;; 5_a2) echo d9fc47f09453a96ba667dbbb1d802de3;;
                        6_a1) echo 18d2a1a16840bfcb454a011b365f0909;; 6_a2) echo 0022cab0bdbaffe5001a07a370c56742;; esac; }
  for S_ in 5 ${YSEEDS:-5}; do   # seed 5 always (the wrapper's smoke runs at seed 5), and the run's seed
    for a_ in a1 a2; do
      [ "$(md5sum < $REFDIR/mse_s${S_}_$a_.json 2>/dev/null | cut -c1-32)" = "$(refmd5 ${S_}_$a_)" ] \
        || { echo "ARMSET=gap: $REFDIR/mse_s${S_}_$a_.json is missing or its md5 is not $(refmd5 ${S_}_$a_)"; exit 2; }
    done
  done
  : "${OUT_V4:?ARMSET=gap: set OUT_V4 to a new folder for this run (e.g. \$SCRATCH/hn_logs/bso_MSEgap_A); never the bso_OH1_v4_mse folder}"
  case "$(readlink -m "$OUT_V4")/" in "$(readlink -m "$REFDIR")/"*) echo "ARMSET=gap: OUT_V4 must not be (inside) $REFDIR"; exit 2;; esac
  if [ -e "$OUT_V4" ] && [ -n "$(ls -A "$OUT_V4")" ]; then echo "ARMSET=gap: $OUT_V4 exists and is not empty (each run's output goes to its own new folder)"; exit 2; fi
  OUT=$OUT_V4; mkdir -p $OUT
  CONTRACT=bs_optimizer/active/inbox/2026-11-30_1445_active-admin_OH1v4-MSE-gain-gap-rev5.2.md   # pinned (F2)
  : "${YCONMD5:?YCONMD5 (contract md5) must be set for ARMSET=gap}"
  CONTRACT0=bs_optimizer/active/inbox/2026-11-30_OH1v4-MSE-rev2.md; CONTRACT0_MD5=fa272f218e0563c44ea6325b95e44c96   # the arm settings (MSE leg)
  [ "${T6:-}" = 1 ] && SPS=${SPS:-8}
  : "${SPS:?ARMSET=gap: SPS (seconds per step; arm 1 MSE runs: 3.19) must be set}"
fi
CONTRACT=${CONTRACT:-}
CONTRACT0=${CONTRACT0:-}
tmo() {   # tmo STEPS: the run's timeout in seconds; v4: ceil(1.5 x STEPS x SPS) (+ TSTART: 0 for runs of 100 steps or more, as
          # the contract; 120 s for shorter smoke-sized runs, a start-up allowance (imports, the batch pool, the first series),
          # disclosed, not in the contract; TSTART overrides)
  if [ "${ARMSET:-v1}" = v4 ] || [ "${ARMSET:-v1}" = gap ]; then
    awk -v k=$1 -v s=$SPS -v t=${TSTART:-$([ "$1" -lt 100 ] && echo 120 || echo 0)} 'BEGIN{x=1.5*k*s; printf "%ds", (x==int(x)?x:int(x)+1)+t}'
  else echo 15m; fi
}
# ARMI (v3): run only arm ARMI; every per-run file gets the tag _a<i>_s<seeds> so parallel queue lines do not collide
TAG=""
if [ -n "${ARMI:-}" ]; then
  case "$ARMI" in *[!0-9]*|"") echo "ARMI must be an arm index"; exit 2;; esac
  [ "$ARMI" -lt "$NARMS" ] || { echo "ARMI=$ARMI: the set has $NARMS arms"; exit 2; }
  TAG=_a${ARMI}_s$(echo ${YSEEDS:-5} | tr ' ' '-')
fi
SCOPE="bs_optimizer/bench${CONTRACT:+ $CONTRACT}${CONTRACT0:+ $CONTRACT0}"   # what a run uses: the bench code and its pinned files (owner rule, charter appendix)
provcmp() {   # owner rule: only bs_optimizer/bench and the pinned files count; doc-only commits never fail a run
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
  md5sum $CODE/run_oh1.sh $CODE/oh1.py $CODE/test_oh1.py $([ "${ARMSET:-v1}" = v4 ] && echo $CODE/oh1v4_summary.py) $BENCH/bso.py $BENCH/series.py $BENCH/rootR.py $BENCH/yardstick_seq.py \
         $BENCH/runq.sh $BENCH/check_repro.sh $SOAPPY \
         $([ "${ARMSET:-v1}" = gap ] && echo $CODE/mse_gap_onestep.py $CODE/mse_gap_sched.py $CODE/mse_gap_sched_s5.json $CODE/mse_gap_sched_s6.json)
  [ "${ARMSET:-v1}" = gap ] && { echo "reference logs (read only):"; md5sum $REFDIR/mse_s5_a1.json $REFDIR/mse_s5_a2.json \
         $([ "${YSEEDS:-5}" = 6 ] && echo $REFDIR/mse_s6_a1.json $REFDIR/mse_s6_a2.json) 2>&1; }
  [ -n "$CONTRACT" ] && { echo "pinned contract:"; md5sum $GITDIR/$CONTRACT 2>&1; }
  [ -n "$CONTRACT0" ] && { echo "pinned base contract:"; md5sum $GITDIR/$CONTRACT0 2>&1; }
  [ -n "${P1_FILE:-}" ] && { echo "P1 result (MSE guard):"; md5sum $GITDIR/$P1_FILE 2>&1; }
}
# Nested-lock guard (fix 2026-11-29: the node ran this script under runq.sh, and the inner runq calls waited for the lock their
# own parent held).  If the lock in use (RUNQ_LOCK or the global one) is owned by an ancestor of this shell, we are already
# inside it: run commands directly and honour REPRO_LOG (the lane's completed check_repro log) instead of calling check_repro.sh.
LOCKDIR=${RUNQ_LOCK:-$SCRATCH/hn_logs/bso_runlock}
INSIDE=0
OWNPID=$(awk '{print $2}' "$LOCKDIR/owner" 2>/dev/null)
if [ -n "$OWNPID" ] && [ "$(awk '{print $1}' "$LOCKDIR/owner" 2>/dev/null)" = "$(hostname)" ]; then
  P=$$; while [ -n "$P" ] && [ "$P" -gt 1 ]; do [ "$P" = "$OWNPID" ] && { INSIDE=1; break; }; P=$(awk '{print $4}' /proc/$P/stat 2>/dev/null); done
fi
RQ() { if [ $INSIDE = 1 ]; then shift; "$@"; else $BENCH/runq.sh "$@"; fi; }
repro() {   # v5.1 (G1): every path goes through repro_ok.sh; the old inline run under the held lock wrote a log without
            # the check_repro trailer, so it is gone: inside the lock, the lane's REPRO_LOG is required
  local L="${REPRO_LOG:-}"
  if [ -z "$L" ] && [ $INSIDE = 0 ]; then L=$($BENCH/check_repro.sh | sed -n 's/^REPRO OK (.*; log \(.*\))$/\1/p'); fi
  $BENCH/repro_ok.sh "$L" || true
}
if [ -n "$CONTRACT" ]; then   # F2: the contract is committed and is the audited one
  git -C $GITDIR ls-files --error-unmatch "$CONTRACT" >/dev/null 2>&1 || { echo "ABORT: contract $CONTRACT not committed"; exit 3; }
  [ "$(md5sum < $GITDIR/$CONTRACT | cut -c1-32)" = "$YCONMD5" ] || { echo "ABORT: contract md5 is not YCONMD5 $YCONMD5"; exit 3; }
fi
if [ -n "$CONTRACT0" ]; then  # OH1v4_MSE: the base contract (OH1_v4.md) is also committed and unchanged
  git -C $GITDIR ls-files --error-unmatch "$CONTRACT0" >/dev/null 2>&1 || { echo "ABORT: base contract $CONTRACT0 not committed"; exit 3; }
  [ "$(md5sum < $GITDIR/$CONTRACT0 | cut -c1-32)" = "$CONTRACT0_MD5" ] || { echo "ABORT: base contract md5 is not $CONTRACT0_MD5"; exit 3; }
fi
START=$(prov)
if [ -n "$(git -C $GITDIR status --porcelain -- $SCOPE)" ]; then echo "ABORT: bs_optimizer/bench or a pinned file has uncommitted changes"; exit 3; fi
if [ -n "${SMOKE:-}" ] && [ -n "${SKIP_REPRO:-}" ]; then R="REPRO OK (skipped: debug smoke; log none)"; else R=$(repro); fi; echo "$R"
case "$R" in "REPRO OK"*) ;; *) echo "STOP: reproduction check failed"; exit 1;; esac
REPRO_LOG=$(echo "$R" | sed -n 's/.*log \(.*\))$/\1/p')
{ echo "host $(hostname) pid $$ start $(date -Is)"
  echo "gpu $(nvidia-smi --query-gpu=name,uuid,driver_version --format=csv,noheader 2>/dev/null)"
  echo "image $(shifterimg lookup nersc/pytorch:26.01.01 2>/dev/null) (nersc/pytorch:26.01.01)"
  echo "check_repro log: $REPRO_LOG ; inside an outer lock: $INSIDE ($LOCKDIR)"
  echo "arms: $ARMS"
  echo "arm index (ARMI): ${ARMI:-all}"
  echo "== START"; echo "$START"; } > $OUT/provenance$TAG.txt
run() {   # run LABEL STEPS SEED FILE ARMJSON   (one process per arm: each well under 10 min at K=600)
  local TM; TM=$(tmo $2)
  echo "run $1: $2 steps, timeout $TM" >> $OUT/provenance$TAG.txt
  RQ $1 env YDEV=cuda YSEED=$3 YLOSS=$LOSS YARMS="$5" YOUT=$OUT/$4.json $([ "${ARMSET:-v1}" = gap ] && echo YSAVEDIR=$OUT/$4_states) \
    timeout $TM shifter --image=nersc/pytorch:26.01.01 python -u $CODE/oh1.py $2 > $OUT/$4.log 2>&1
  local rc=$?
  grep -h '^POOLS' $OUT/$4.log 2>/dev/null | sed "s/^/run $1: /" >> $OUT/provenance$TAG.txt   # OH1v4_MSE: pool draws, overlap counts, hash-list md5s
  return $rc
}
arm() { shifter --image=nersc/pytorch:26.01.01 python -c "import json,sys; print(json.dumps([json.loads(sys.argv[1])[int(sys.argv[2])]]))" "$ARMS" $1 2>/dev/null; }
if [ -n "${ARMI:-}" ]; then ARMLIST=$ARMI; SARMS=$(arm $ARMI); SN=1; else ARMLIST=$(seq 0 $((NARMS - 1))); SARMS=$ARMS; SN=$NARMS; fi
[ -n "$SARMS" ] || { echo "STOP: arm ${ARMI:-} could not be read from the set"; exit 2; }
an() { if [ "${ARMSET:-v1}" = gap ]; then [ "$1" = 1 ] && echo gapA || echo gapB; else echo a$1; fi; }   # per-arm file tag
SMARMS=$SARMS   # gap B's smoke: saves at k = 10, 20 and no kstop (the smoke has ${SMOKE:-20} steps); every other key unchanged
if [ "${ARMSET:-v1}" = gap ] && [ "$ARMI" = 2 ]; then
  SMARMS=$(shifter --image=nersc/pytorch:26.01.01 python -c "import json,sys; a=json.loads(sys.argv[1]); a[0].update(save='10,20', kstop=0); print(json.dumps(a))" "$SARMS" 2>/dev/null)
  [ -n "$SMARMS" ] || { echo "STOP: gap B smoke arm could not be built"; exit 2; }
fi
gapcheck() {   # gapcheck FILE SEED SMOKE(0|1): A: the logged g equals the schedule; B: the replay check, then the one-step tests
  if [ "$ARMI" = 1 ]; then
    shifter --image=nersc/pytorch:26.01.01 python -u $CODE/mse_gap_onestep.py sched $OUT/$1.json $CODE/mse_gap_sched_s$2.json 2>&1 \
      | grep -v -e pynvml -e FutureWarning | tee $OUT/$1_schedcheck.txt | tail -3
    grep -q "== schedule exactly (k = 2: 1): yes" $OUT/$1_schedcheck.txt || { echo "STOP: arm A's logged g differs from the schedule ($OUT/$1_schedcheck.txt)"; return 1; }
  else
    shifter --image=nersc/pytorch:26.01.01 python -u $CODE/mse_gap_onestep.py replay $OUT/$1.json $REFDIR/mse_s$2_a1.json 2>&1 \
      | grep -v -e pynvml -e FutureWarning | tee $OUT/$1_replay.txt | tail -3
    grep -q "^REPLAY OK" $OUT/$1_replay.txt || { echo "STOP: B's replay differs from mse_s$2_a1.json ($OUT/$1_replay.txt); no one-step test"; return 1; }
    RQ OH1_gap_onestep_$1 env YDEV=cuda YSEED=$2 YLOSS=$LOSS timeout 20m shifter --image=nersc/pytorch:26.01.01 python -u \
      $CODE/mse_gap_onestep.py onestep $OUT/$1_states $OUT/$1_onestep $([ "$3" = 1 ] && echo 20) > $OUT/$1_onestep.log 2>&1
    local rc=$?
    grep -h -e '^STATE' -e '^  paired' -e '^FLOPS' -e '^ONESTEP' $OUT/$1_onestep.log
    [ $rc = 0 ] || { echo "STOP: one-step tests exit $rc ($OUT/$1_onestep.log)"; return 1; }
  fi
}
if [ -z "${SMOKE:-}" ]; then   # F8: refuse stale arm files in OUT (a rerun must go to a new folder)
  for S in ${YSEEDS:-5}; do for i in $ARMLIST; do
    [ -e $OUT/${LOSS}_s${S}_$(an $i).json ] && { echo "STOP: $OUT already has ${LOSS}_s${S}_$(an $i).json (use a new OUT)"; exit 2; }
  done; done
fi
run OH1_v1_smoke$TAG ${SMOKE:-20} 5 smoke$TAG "$SMARMS" || { echo "STOP: smoke run failed (see $OUT/smoke$TAG.log)"; exit 1; }
if [ "${ARMSET:-v1}" = gap ]; then gapcheck smoke$TAG 5 1 || exit 6; fi
if [ -n "${SMOKE:-}" ]; then FILES=smoke$TAG; NPER=$SN
else
  FILES=""; NPER=1
  for S in ${YSEEDS:-5}; do for i in $ARMLIST; do
    run OH1_v1_s${S}_$(an $i) $K $S ${LOSS}_s${S}_$(an $i) "$(arm $i)" || echo "seed $S arm $i exit $?"
    FILES="$FILES ${LOSS}_s${S}_$(an $i)"
  done; done
fi
# completion: every arm present
shifter --image=nersc/pytorch:26.01.01 python - $OUT $NPER $FILES <<'EOF'
import json, os, sys
out, n, files = sys.argv[1], int(sys.argv[2]), sys.argv[3:]
bad = []
for f in files:
    try:
        r = json.load(open(os.path.join(out, f + ".json")))["res"]
        if len(r) != n:
            bad.append("%s: %d of %d arms" % (f, len(r), n))
    except Exception as e:
        bad.append("%s: %s" % (f, e))
print("FAILED: " + "; ".join(bad) if bad else "ALLDONE")
sys.exit(1 if bad else 0)
EOF
[ $? -ne 0 ] && { echo "COMPLETION FAILED" | tee $OUT/completion$TAG.txt; exit 5; }
echo ALLDONE > $OUT/completion$TAG.txt
if [ -z "${SMOKE:-}" ] && [ "${ARMSET:-v1}" = gap ]; then   # MSEgap: A's schedule check / B's replay check and one-step tests,
  # then the end/floor lines against arms 1 and 2 of the same seed (contract precision: "with arm 1" >= 9, "with arm 2" <= 6, seed 5)
  for S in ${YSEEDS:-5}; do
    gapcheck ${LOSS}_s${S}_$(an $ARMI) $S 0 || { echo "GAP CHECK FAILED" | tee -a $OUT/completion$TAG.txt; exit 6; }
    shifter --image=nersc/pytorch:26.01.01 python - $OUT/${LOSS}_s${S}_$(an $ARMI).json $REFDIR/mse_s${S}_a1.json $REFDIR/mse_s${S}_a2.json <<'EOF' 2>&1 | grep -v -e pynvml -e FutureWarning | tee $OUT/summary_gap_s$S.txt
import json, sys
r = [json.load(open(f))["res"][0] for f in sys.argv[1:]]
print("LABEL: 1 seed, preliminary; end losses are fact-based (BEST_STEP §8 L191), never read against MEMORY_GAIN; A's schedule and B's shadow are disclosed interim settings")
for nm, f, x in zip(("this arm", "arm 1 (ppool)", "arm 2 (const)"), sys.argv[1:], r):
    print("%-14s %s : end/floor %.4f (mean of the last three held-out points, last k %d)" % (nm, f, x["end"], max(k_ for k_, _, _ in x["hl"])))
if r[0]["arm"].get("gain") == "sched":
    e = r[0]["end"]
    print("arm A reading (contract, seed-5 rule; arms 2 / 1 at seed 5: 3.99 / 11.35): %s" % ("with arm 1 (>= 9)" if e >= 9 else ("with arm 2 (<= 6)" if e <= 6 else "between")))
EOF
  done
elif [ -z "${SMOKE:-}" ] && [ "${ARMSET:-v1}" = v4 ]; then   # v4: one summary over every v4 file of this loss present in OUT
  # (per arm, seed and phase: end/floor, F/step, binds, classes, gain estimates with block-bootstrap errors, late readout, the
  # paired arm-1 - arm-2 SE over seeds, the pre-run check lines); atomic; whichever queue line finishes last writes the full one
  { echo "LABEL: interim, conditional on SOAP's memory constants (b2 0.95, pf 10, zero-reading GG decay), lamavg = pi1, gne 2, jsub 32, the 0.999 guard, the root-test estimate and beta1 = 0.9 as the control (contract); end losses are fact-based, never read against MEMORY_GAIN"
    shifter --image=nersc/pytorch:26.01.01 python $CODE/oh1v4_summary.py $OUT/${LOSS}_s*_a*.json 2>&1 | grep -v -e pynvml -e FutureWarning; } \
    > $OUT/summary_v4.txt.tmp.$$ && mv $OUT/summary_v4.txt.tmp.$$ $OUT/summary_v4.txt
elif [ -z "${SMOKE:-}" ] && [ "${ARMSET:-v1}" != v3 ]; then   # v1/v2: the bench behaviour, unchanged
  shifter --image=nersc/pytorch:26.01.01 python $CODE/test_oh1.py summary $(for f in $FILES; do echo $OUT/$f.json; done) > $OUT/summary.txt 2>&1
elif [ -z "${SMOKE:-}" ]; then
  # per-seed completion: which arms of each seed are present in OUT so far (other queue lines may still be running)
  for S in ${YSEEDS:-5}; do
    have=""; for i in $(seq 0 $((NARMS - 1))); do [ -f $OUT/${LOSS}_s${S}_a$i.json ] && have="$have $i"; done
    echo "seed $S: arms present:$have (of 0-$((NARMS - 1)))" | tee -a $OUT/completion$TAG.txt
  done
  # one summary per seed (test_oh1.py takes the seed's opt=soap arm as the reference), written once all NARMS arms are present,
  # atomically (F8: tmp + mv; with ARMI, by whichever queue line finishes last)
  for S in ${YSEEDS:-5}; do
    fs=$(for i in $(seq 0 $((${NSUM:-$NARMS} - 1))); do [ -f $OUT/${LOSS}_s${S}_a$i.json ] && echo $OUT/${LOSS}_s${S}_a$i.json; done)
    [ $(echo $fs | wc -w) -eq ${NSUM:-$NARMS} ] || continue
    { echo "== seed $S"; echo "LABEL: conditional on SOAP's memory constants (b2=0.95, pf=10, zero-reading GG decay; underived; DESIGN §1 item 3 open); arm 4 also on etol=0.25, nback=4; interim, not a finalized statement about the design"; shifter --image=nersc/pytorch:26.01.01 python $CODE/test_oh1.py summary $fs 2>&1 | grep -v -e pynvml -e FutureWarning; } \
      > $OUT/summary_s$S.txt.tmp.$$ && mv $OUT/summary_s$S.txt.tmp.$$ $OUT/summary_s$S.txt
  done
fi
END=$(prov)
{ echo "== END $(date -Is)"; echo "$END"; } >> $OUT/provenance$TAG.txt
provcmp >> $OUT/provenance$TAG.txt || { echo "PROVENANCE CHANGED during the run (see $OUT/provenance$TAG.txt)"; exit 4; }
echo "OH1_v1 OK"
