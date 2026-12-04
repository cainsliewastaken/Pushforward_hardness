#!/bin/bash -p
# runner_v4.sh JOBID -- v3 plus the v2 audit gate (2026-11-29, gate/v2; AUDIT.md R3, R7, R8):
#   (i)   queue option gate=ID; the step runs as  GATE=ID ./runq.sh LABEL env COMMAND  (GATE now reaches runq).
#   (ii)  runq=0 is refused (done.txt exit=77 + NEED_MAIN), except a pure echo/notify line (first word echo or notify,
#         no shell metacharacters, no srun/sbatch/salloc/shifter/python); such a line runs on the login node, never srun.
#   (iii) before each step the runner itself runs gate_check.py GATE LABEL --cmdstr COMMAND; a refusal is written to
#         done.txt as exit=77 and to NEED_MAIN, and nothing is started.  Label check_repro is reserved for check_repro.sh.
#   (iv)  own STOP file node/STOP_v4 (v3's node/STOP no longer stops v4); log node/runner_v4.out; srun steps are named
#         after their label (-J), so DIGEST.sh can match sacct steps to done.txt.
#   gate v3 (re-audit of v2): PATH and SCRATCH fixed; every srun step is  srun --export=NONE ... /usr/bin/env -i <fixed vars>
#         /bin/bash --noprofile --norc -p -c CMD, and runq is started as  /usr/bin/env -i <fixed + lane vars + GATE> /bin/bash -p
#         ./runq.sh, so no caller variable, profile or exported function reaches runq or the run.  runq=0 lines: only
#         'echo MESSAGE >> $N/NEED_MAIN', which the runner writes itself (no shell, no program is started).
#   It must run as the committed copy bs_optimizer/node/runner_v4.sh, equal to HEAD (runq.sh refuses otherwise too).
# runner_v2.sh JOBID -- two-lane scheduler for one approved interactive GPU allocation (active admin, 2026-11-29).
# v2 (2026-11-29, after the first hours on job 62247360):
#   - REPRO_LOG: after a lane's check_repro, that lane exports REPRO_LOG=<its own completed log> into every job it starts,
#     so a wrapper never picks up another lane's (or run_oh1.sh's) half-written newest check_repro log. Wrappers honour
#     REPRO_LOG. A REPRO_LOG=... written into a queue line still wins over this (env order), so leave it out of queue lines.
#   - NEED_MAIN: one line is appended to $SCRATCH/hn_logs/node/NEED_MAIN whenever the main agent is needed: a commit window
#     opens, a lane has nothing runnable (queue starving), a dependency fails, or a check_repro fails. The main agent
#     handles the reason and deletes the file.
#   - GPU logging: in PIN mode the logged UUID is the GPU the lane is pinned to (v1 logged GPU 0 for both lanes).
#   - runner.out records the host and PID of the runner, for restarts.
# Owner: "make sure you properly utilize the nodes. I don't want them sitting idle." One loop per GPU (lane 1, lane 2).
#
# Launch from a login node (it holds no terminal; it only calls srun into the allocation):
#   nohup $SCRATCH/hn_logs/node/runner.sh <JOBID> > $SCRATCH/hn_logs/node/runner.out 2>&1 &
#
# Queue: $SCRATCH/hn_logs/node/queue.txt, one job per line, claimed atomically under flock:
#   LABEL|COMMAND                  or   LABEL|OPTS|COMMAND
#   OPTS (';'-separated):  after=L1,L2  (run only when these labels have exit=0 in done.txt; a failed dependency
#                                        moves the line to done.txt as exit=SKIP)
#                          lane=1|2     (only this lane takes it)
#                          max=MIN      (expected worst-case minutes; not started if it cannot end 5 min before the job ends)
#                          runq=1       (default 1: run as ./runq.sh LABEL env COMMAND with this lane's own RUNQ_LOCK;
#                                        COMMAND must then be one simple command "VAR=x ... ./script args")
#                          globallock=1 (use the global $SCRATCH/hn_logs/bso_runlock instead of the lane lock: needed for a
#                                        wrapper that still reads bso_runlock/owner itself; it then serialises with others)
#   Lines starting with '#' and blank lines are ignored. COMMAND runs in ~/Pushforward_hardness/bs_optimizer/bench.
#   COMMAND runs OUTSIDE the image: every wrapper (run_*.sh, sweepA3.sh, check_repro.sh) needs git, nvidia-smi and shifter
#   and calls `shifter --image=nersc/pytorch:26.01.01` itself. A bare python job must write the shifter prefix itself.
# Each job: srun --jobid=JOBID --overlap -N 1 --ntasks=1 --gpus=1 bash -lc "cd bench && <command>"
#   log $SCRATCH/hn_logs/node/<LABEL>.log; one line "LABEL exit=N start end lane=L gpu=UUID gate=ID" appended to done.txt
#   (v5.1, G1: gate=ID added; runq.sh also appends its own "LABEL exit=N ... gate=ID ... via=runq" line).
# Repro: before a lane's job, if HEAD differs from the HEAD of that lane's last REPRO OK (or none yet), the lane first runs
#   check_repro.sh on its own GPU (so the node has a check_repro log newer than HEAD, as every wrapper requires).
# Commit window: touch PAUSE -> lanes finish their current job and claim nothing new; when both lanes are idle the runner
#   writes WINDOW_OPEN (time, HEAD). The main agent commits, then removes PAUSE; lanes rerun check_repro and continue.
#   WINDOW_OPEN is also written whenever both lanes are idle because the queue has nothing runnable.
# STOP file: each lane exits after its current job. The runner also exits when the job is no longer RUNNING.
# GPU check: at start both lanes probe their GPU at the same time; if they see the same GPU UUID, the runner falls back to
#   PIN mode (each step gets --gpus=2 and CUDA_VISIBLE_DEVICES=<lane-1>), and says so in runner.out.
set -u
SYSPATH=/usr/bin:/bin             # GATE-PATH-LINE
export PATH=$SYSPATH
SCRATCH=/pscratch/sd/c/cainslie   # GATE-SCRATCH-LINE (fixed)
export SCRATCH
HOME=$(getent passwd "$(id -u)" | cut -d: -f6); export HOME
JOB=${1:?usage: runner.sh JOBID}
N=$SCRATCH/hn_logs/node
REPO=$(getent passwd "$(id -u)" | cut -d: -f6)/Pushforward_hardness   # GATE-REPO-LINE (tests patch this line only)
STOPF=$N/STOP_v4
Q=$N/queue.txt; D=$N/done.txt; QL=$N/queue.lock
BENCH=$REPO/bs_optimizer/bench
GIT=$REPO
mkdir -p $N; touch $Q $D
say() { echo "$(date -Is) $*" | tee -a $N/runner_v4.out >/dev/null; }
need_main() {   # append one reason line (deduplicated: the same reason is not repeated while the file still holds it)
  local r="$*"
  grep -qF -- "$r" $N/NEED_MAIN 2>/dev/null && return
  echo "$(date -Is) $r | HEAD $(git -C $GIT rev-parse --short HEAD) | runnable lines: $(runnable_count)" >> $N/NEED_MAIN
  say "NEED_MAIN: $r"
}
runnable_count() { grep -v '^[[:space:]]*#' $Q 2>/dev/null | grep -c '|' ; }

job_state() { squeue -j "$JOB" -h -o %T 2>/dev/null; }
job_end()   { date -d "$(squeue -j "$JOB" -h -o %e 2>/dev/null)" +%s 2>/dev/null || echo 0; }
[ "$(job_state)" = RUNNING ] || { say "job $JOB is not RUNNING; nothing started"; exit 1; }
self_ok() {   # the runner must be the committed bs_optimizer/node/runner_v4.sh, content equal to HEAD
  local f=bs_optimizer/node/runner_v4.sh h w
  [ "$(readlink -f "$0")" = "$(readlink -f "$GIT/$f")" ] || return 1
  h=$(/usr/bin/git --no-replace-objects -C $GIT rev-parse --verify -q "HEAD:$f") || return 1
  w=$(/usr/bin/git --no-replace-objects -C $GIT hash-object --no-filters -- "$f") || return 1
  [ "$h" = "$w" ]
}
self_ok || { say "runner_v4 is not the committed $GIT/bs_optimizer/node/runner_v4.sh (or differs from HEAD); nothing started"; exit 1; }
gate_refuse() {   # label lane reason -> done.txt exit=77 + NEED_MAIN
  echo "$1 exit=77 $(date -Is) $(date -Is) lane=$2 gate refused: $(echo "$3" | tr '\n' ' ' | cut -c1-400)" >> $D
  need_main "$1: refused by the audit gate (lane $2): $(echo "$3" | tr '\n' ' ' | cut -c1-400)"
  say "lane $2: GATE REFUSED $1"
}
notify_msg() {   # prints MESSAGE if COMMAND is exactly 'echo MESSAGE >> $N/NEED_MAIN' (plain text only); else fails
  local c=$1 re='^[[:space:]]*echo[[:space:]]+([A-Za-z0-9 _.,:=/+()%#@-]+)[[:space:]]+>>[[:space:]]*(\$N|\$\{N\})/NEED_MAIN[[:space:]]*$'
  [[ "$c" =~ $re ]] || return 1
  printf '%s' "${BASH_REMATCH[1]}"
}

# ---- v3 (2026-11-29, job 62254066: 2 nodes x 4 GPUs): one lane per GPU, always pinned.
# lane L -> node NODES[(L-1)/GPN], GPU (L-1)%GPN; each step asks for the node's GPUs with --overlap and sets CUDA_VISIBLE_DEVICES.
GPN=${GPN:-4}
NODES=($(scontrol show hostnames "$(squeue -j $JOB -h -o %N)"))
LANES=${LANES:-$(( ${#NODES[@]} * GPN ))}
PIN=1
lnode() { echo ${NODES[$(( ($1-1) / GPN ))]}; }
lgpu()  { echo $(( ($1-1) % GPN )); }
say "runner v4 start host=$(hostname) pid=$$ job=$JOB end=$(date -d @$(job_end) -Is) nodes=${NODES[*]} lanes=$LANES"

stepcmd() {  # lane, command string -> runs one srun step on that lane's GPU
  local lane=$1 cmd=$2
  srun --export=NONE --jobid=$JOB --overlap -J "${3:-bso_step}" -N 1 --ntasks=1 -w "$(lnode $lane)" --gpus=$GPN \
    /usr/bin/env -i PATH=$SYSPATH HOME=$HOME SCRATCH=$SCRATCH LANG=C.UTF-8 CUDA_VISIBLE_DEVICES=$(lgpu $lane) \
    /bin/bash --noprofile --norc -p -c "$cmd"
}

# ---- claim: under flock, take the first runnable line for this lane; print "LABEL<TAB>OPTS<TAB>COMMAND"
claim() {
  local lane=$1 now end
  now=$(date +%s); end=$(job_end)
  (
    flock -x 9
    : > $Q.new; local got=""
    while IFS= read -r line || [ -n "$line" ]; do
      if [ -n "$got" ] || [ -z "${line// }" ] || [ "${line#\#}" != "$line" ]; then echo "$line" >> $Q.new; continue; fi
      label=${line%%|*}; rest=${line#*|}; opts=""
      f2=${rest%%|*}
      if [ "$f2" != "$rest" ] && [[ "$f2" =~ ^([a-z]+=[^;]*)(;[a-z]+=[^;]*)*$ ]]; then opts=$f2; rest=${rest#*|}; fi
      ok=1; after=""; want=""; max=0
      IFS=';' read -ra kv <<< "$opts"
      for o in "${kv[@]}"; do case $o in after=*) after=${o#after=};; lane=*) want=${o#lane=};; max=*) max=${o#max=};; esac; done
      [ -n "$want" ] && [ "$want" != "$lane" ] && ok=0
      if [ -n "$after" ]; then
        IFS=',' read -ra deps <<< "$after"
        for dl in "${deps[@]}"; do
          if grep -q "^$dl exit=0 " $D; then :
          elif grep -q "^$dl exit=" $D; then
            echo "$label exit=SKIP $(date -Is) $(date -Is) lane=$lane dependency $dl failed" >> $D; ok=2
            echo "$(date -Is) $label skipped: dependency $dl failed | HEAD $(git -C $GIT rev-parse --short HEAD)" >> $N/NEED_MAIN
            break
          else ok=0; fi
        done
      fi
      [ $ok = 1 ] && [ "$max" -gt 0 ] && [ $((now + max*60)) -gt $((end - 300)) ] && ok=0
      if [ $ok = 1 ]; then got=1; printf '%s\t%s\t%s\n' "$label" "$opts" "$rest"
      elif [ $ok = 0 ]; then echo "$line" >> $Q.new; fi
    done < $Q
    mv $Q.new $Q
  ) 9> $QL
}

lane_loop() {
  local lane=$1 lastrepro="" head lastlog=""
  while :; do
    [ -e $STOPF ] && { say "lane $lane: STOP_v4"; return; }
    [ "$(job_state)" = RUNNING ] || { say "lane $lane: job $JOB ended"; return; }
    if [ -e $N/PAUSE ]; then touch $N/idle_lane$lane; sleep 20; continue; fi
    rm -f $N/idle_lane$lane
    head=$(git -C $GIT rev-parse HEAD)
    if [ "$head" != "$lastrepro" ]; then                 # a fresh check_repro on this node after any commit
      local rl=$N/check_repro_lane${lane}_$(date +%H%M%S).log
      stepcmd $lane "cd $BENCH && /usr/bin/env -i PATH=$SYSPATH HOME=$HOME SCRATCH=$SCRATCH LANG=C.UTF-8 CUDA_VISIBLE_DEVICES=$(lgpu $lane) RUNQ_LOCK=$SCRATCH/hn_logs/bso_runlock_lane$lane /bin/bash --noprofile --norc -p ./check_repro.sh" check_repro_lane$lane > $rl 2>&1
      lastlog=$(sed -n 's/^REPRO OK (.*; log \(.*\))$/\1/p' $rl | tail -1)
      if [ -n "$lastlog" ] && [ -s "$lastlog" ] && grep -q '^ARM' "$lastlog"; then
           lastrepro=$head; say "lane $lane: REPRO OK at $head ($rl; REPRO_LOG=$lastlog)"
      else say "lane $lane: REPRO NOT OK at $head ($rl); lane stops (explain before going on, charter §9)"
           echo "check_repro_lane$lane exit=FAIL $(date -Is) $(date -Is) lane=$lane" >> $D
           need_main "lane $lane check_repro not OK ($rl); lane stopped"; return; fi
    fi
    local c; c=$(claim $lane)
    if [ -z "$c" ]; then
      touch $N/idle_lane$lane
      need_main "lane $lane idle: nothing runnable in queue.txt (queue more work, or open a window)"
      sleep 60; continue; fi
    local label opts cmd runq=1
    IFS=$'\t' read -r label opts cmd <<< "$c"
    [[ ";$opts;" == *";runq=0;"* ]] && runq=0
    local gid=""; gid=$(tr ';' '\n' <<< "$opts" | sed -n 's/^gate=//p' | tail -1)
    if ! [[ "$label" =~ ^[A-Za-z0-9][A-Za-z0-9_.-]{0,127}$ ]]; then
      gate_refuse "bad_label" "$lane" "label '$label' is not [A-Za-z0-9_.-]"; continue; fi
    if [ $runq = 0 ]; then
      local msg
      if msg=$(notify_msg "$cmd"); then       # the runner writes the line itself: no shell, no program, no srun
        echo "$(date -Is) notify $label: $msg" >> $N/NEED_MAIN
        echo "$label exit=0 $(date -Is) $(date -Is) lane=$lane notify-only (no srun)" >> $D; continue
      fi
      gate_refuse "$label" "$lane" "runq=0 is not allowed (only 'echo MESSAGE >> \$N/NEED_MAIN' lines may skip runq): $cmd"; continue
    fi
    if [ "$label" = check_repro ] || [[ "$label" == check_repro_lane* ]]; then
      gate_refuse "$label" "$lane" "label $label is reserved for check_repro.sh"; continue; fi
    if ! [[ "$gid" =~ ^[A-Za-z0-9][A-Za-z0-9_-]{0,63}$ ]]; then
      gate_refuse "$label" "$lane" "no valid gate=ID option (got '$gid')"; continue; fi
    local gout; gout=$(/usr/bin/env -i PATH=$SYSPATH HOME=$HOME LANG=C.UTF-8 /usr/bin/python3 -I $BENCH/gate_check.py "$gid" "$label" --cmdstr "$cmd" 2>&1)
    if [ $? -ne 0 ]; then gate_refuse "$label" "$lane" "$gout"; continue; fi
    say "lane $lane: $(head -1 <<< "$gout")"
    local lk="RUNQ_LOCK=$SCRATCH/hn_logs/bso_runlock_lane$lane"
    [[ ";$opts;" == *";globallock=1;"* ]] && lk=""   # global lock, for a wrapper still reading bso_runlock/owner itself
    local full="cd $BENCH && "
    local sel="-i $(lgpu $lane)"
    full+="echo \"node lane $lane gpu \$(nvidia-smi $sel --query-gpu=uuid --format=csv,noheader | head -1) host \$(hostname) REPRO_LOG $lastlog\" && "
    # COMMAND passed gate_check --cmdstr: one simple command "VAR=x ... ./script args" with no shell metacharacters, so
    # nothing in it runs outside runq; runq re-checks the gate on the node against the argv it actually starts.
    full+="/usr/bin/env -i PATH=$SYSPATH HOME=$HOME SCRATCH=$SCRATCH LANG=C.UTF-8 CUDA_VISIBLE_DEVICES=$(lgpu $lane) GATE=$gid $lk NODE_LANE=$lane REPRO_LOG=$lastlog /bin/bash -p ./runq.sh $label env $cmd"
    local t0; t0=$(date -Is); say "lane $lane: START $label"
    stepcmd $lane "$full" "$label" > $N/$label.log 2>&1; local rc=$?
    local gpu; gpu=$(grep -m1 '^node lane' $N/$label.log | awk '{print $5}')
    echo "$label exit=$rc $t0 $(date -Is) lane=$lane gpu=${gpu:-?} gate=$gid" >> $D   # v5.1: gate id (runq.sh writes its own line too)
    # wire (re-audit fix 5; delta N3, N4): after_run.sh only if it and its scripts equal HEAD by blob hash (index flags
    # cannot hide an edit) and node/ holds no untracked .py; the scripts run with python3 -I
    local ar="bs_optimizer/node/after_run.sh bs_optimizer/node/mech_common.py bs_optimizer/node/runs_rows.py bs_optimizer/node/score_aborted.py bs_optimizer/node/auditlog_sync.py bs_optimizer/node/debt_run.sh bs_optimizer/node/debt_check.py bs_optimizer/node/debt_extra.py bs_optimizer/bench/gate_check.py" arok=1 f h
    for f in $ar; do
      h=$(git -C "$REPO" rev-parse -q --verify "HEAD:$f" 2>/dev/null) && [ "$h" = "$(git -C "$REPO" hash-object --no-filters "$REPO/$f" 2>/dev/null)" ] || arok=0
    done
    [ -z "$(git -C "$REPO" ls-files --others -- 'bs_optimizer/node/*.py')" ] || arok=0
    if [ $arok = 1 ]; then
      "$REPO/bs_optimizer/node/after_run.sh" "$gid" "$label" > /dev/null 2>&1 || true   # RUNS row / aborted score / AUDIT_LOG / finished.txt
    else
      echo "$(date -Is) after_run skipped for $gid $label: after_run.sh or its scripts differ from HEAD, or node/ holds an untracked .py" >> $N/after_run.log
    echo "DEBT_CHECK DID NOT RUN: after_run skipped for $gid $label (after_run.sh or its scripts differ from HEAD, or an untracked .py in node/) $(date -Is)" >> $N/DEBT_CHECK_FAILURES.log   # M1: never a silent skip
    fi
    say "lane $lane: END $label exit=$rc"
  done
}

window_watch() {   # writes WINDOW_OPEN when both lanes are idle (paused or nothing runnable)
  while [ ! -e $STOPF ] && [ "$(job_state)" = RUNNING ]; do
    local all=1 l; for l in $(seq 1 $LANES); do [ -e $N/idle_lane$l ] || all=0; done
    if [ $all = 1 ]; then
      [ -e $N/WINDOW_OPEN ] || { echo "$(date -Is) all $LANES lanes idle; HEAD $(git -C $GIT rev-parse --short HEAD); PAUSE=$([ -e $N/PAUSE ] && echo yes || echo no)" > $N/WINDOW_OPEN; say "commit window open"
        need_main "commit window open: all lanes idle (PAUSE=$([ -e $N/PAUSE ] && echo yes || echo no)); commit, then rm PAUSE"; }
    else rm -f $N/WINDOW_OPEN; fi
    sleep 15
  done
}

LP=""; for l in $(seq 1 $LANES); do lane_loop $l & LP+=" $!"; sleep 3; done
window_watch & W=$!
wait $LP; kill $W 2>/dev/null
say "runner end"
