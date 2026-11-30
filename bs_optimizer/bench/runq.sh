#!/bin/bash -p
# runq.sh LABEL CMD...   -- the project's single run lock (charter §9) and the GPU audit gate (charter §10), v3.
# v5.1 (G1, 2026-11-30): END lines carry host/pid/child; every gated run appends 'LABEL exit=RC start end gate=ID host= pid= via=runq'
# to node/done.txt.
# Lock = directory on $SCRATCH (mkdir is atomic on the shared file system). Owner line: "HOST PID START_EPOCH LABEL CHILDPID" (the run counts as alive while runq OR its child is alive).
# A lock is removed as stale only when its holder is PROVEN dead (kill -0 fails on its own host; ssh exit code 1).
# Unknown (ssh timeout/unreachable, rc 255) means wait, never remove. Removal is atomic (mv) and re-checked.
# Waits (polling every 30 s) unless RUNQ_NOWAIT=1 (then exits 75 when busy). One line per run in $SCRATCH/hn_logs/runq.log.
# Gate v3 (re-audit of v2, 2026-11-29): bash -p (no BASH_ENV, no imported functions); SCRATCH, HOME, PATH fixed; refusals
# exit 77 with the reason in runq.log and node/NEED_MAIN. Opens only if the gate machinery equals HEAD and either
#   LABEL=check_repro with exactly the reproduction argv and gate_check.py --repro OK (whole bench, machinery, EXTERNAL.json
#   pins), run as env -i + /usr/bin/shifter with no inherited variables; or
#   gate_check.py GATE LABEL -- "$@" opens; the child then runs under env -i with only the fixed variables, the runner's
#   lane variables and the gate's own VAR= words.
# Not started with -p (e.g. 'bash runq.sh' with a crafted BASH_ENV that redefines exit/builtin): stop by a failed
# ${x:?} expansion, which ends a non-interactive shell without calling any (overridable) command.
__runq_p=; case $- in *p*) __runq_p=ok;; esac
: "${__runq_p:?runq: refused (exit 1): must run as '#!/bin/bash -p', not via 'bash runq.sh' or similar}"
SCRATCH=/pscratch/sd/c/cainslie   # GATE-SCRATCH-LINE (fixed: the caller's SCRATCH is never used)
SYSPATH=/usr/bin:/bin             # GATE-PATH-LINE
SHIFTER=/usr/bin/shifter          # GATE-SHIFTER-LINE
export SCRATCH PATH=$SYSPATH LANG=C.UTF-8 LC_ALL=C.UTF-8
unset BASH_ENV ENV CDPATH GLOBIGNORE
HOME=$(getent passwd "$(id -u)" | cut -d: -f6); export HOME
LABEL=${1:-}; shift || true
REPO=$HOME/Pushforward_hardness   # GATE-REPO-LINE (tests patch this line only)
BENCH=$REPO/bs_optimizer/bench
G() { /usr/bin/env -i PATH=$SYSPATH HOME=$HOME /usr/bin/git --no-replace-objects -C "$REPO" "$@"; }
same_as_head() {   # 0 if every path is a regular file whose content equals its HEAD blob (index flags cannot hide edits)
  local f h w
  for f in "$@"; do
    h=$(G rev-parse --verify -q "HEAD:$f") || return 1
    [ -f "$REPO/$f" ] && [ ! -L "$REPO/$f" ] || return 1
    w=$(G hash-object --no-filters -- "$f") || return 1
    [ "$h" = "$w" ] || return 1
  done
}
refuse() {
  echo "runq: $LABEL refused by the audit gate (GATE='${GATE:-}'):"; echo "$*"
  mkdir -p $SCRATCH/hn_logs/node
  echo "$(date -Is) $LABEL refused by the audit gate (GATE='${GATE:-}'): $(echo "$*" | tr '\n' ' ' | cut -c1-600)" >> $SCRATCH/hn_logs/node/NEED_MAIN
  echo "$(date -Is) GATE REFUSED $LABEL GATE='${GATE:-}' host=$(hostname) pid=$$ reason: $(echo "$*" | tr '\n' ' ' | cut -c1-600)" >> $SCRATCH/hn_logs/runq.log
  [ -n "${HAVELOCK:-}" ] && rm -rf "$LOCK"
  builtin exit 77
}
case "$LABEL" in *[[:space:]]*|"") refuse "label must be non-empty and contain no whitespace";; esac
[ $# -gt 0 ] || refuse "no command"
[ "$(readlink -f "$0")" = "$(readlink -f "$BENCH")/runq.sh" ] || refuse "runq.sh runs from $(readlink -f "$0"), not $BENCH"
[ "$(pwd -P)" = "$(readlink -f "$BENCH")" ] || refuse "runq.sh must be started in $BENCH (cwd $(pwd -P))"
case "${RUNQ_LOCK:-}" in ""|$SCRATCH/hn_logs/bso_runlock|$SCRATCH/hn_logs/bso_runlock_lane[0-9]|$SCRATCH/hn_logs/bso_runlock_lane[0-9][0-9]) ;;
  *) refuse "RUNQ_LOCK='$RUNQ_LOCK' is not a project lock under $SCRATCH/hn_logs";; esac
REPRO=(env YSEED=5 YLOSS=ce 'YARMS=[{"opt":"soap","lr0":0.02}]' shifter --image=nersc/pytorch:26.01.01 python -u bso.py 600)
gate_decide() {   # refuses (exit 77) or returns; run before waiting for the lock and again once it is held
  same_as_head bs_optimizer/bench/runq.sh bs_optimizer/bench/gate_check.py bs_optimizer/node/runner_v4.sh \
    || refuse "gate machinery (bench/runq.sh, bench/gate_check.py, node/runner_v4.sh) is not committed or differs from HEAD"
  if [ "$LABEL" = check_repro ]; then
    local ok=1 i=0 a
    [ $# -eq ${#REPRO[@]} ] || ok=0
    if [ $ok = 1 ]; then for a in "$@"; do [ "$a" = "${REPRO[$i]}" ] || ok=0; i=$((i+1)); done; fi
    [ $ok = 1 ] || refuse "label check_repro is only for the exact reproduction command: ${REPRO[*]}"
    GOUT=$(/usr/bin/env -i PATH=$SYSPATH HOME=$HOME LANG=C.UTF-8 /usr/bin/python3 -I "$BENCH/gate_check.py" --repro 2>&1) \
      || refuse "check_repro: $GOUT"
    [ -n "${HAVELOCK:-}" ] && echo "$(date -Is) GATE EXEMPT check_repro host=$(hostname) pid=$$ HEAD=$(G rev-parse --short HEAD) $(head -1 <<< "$GOUT")" >> $SCRATCH/hn_logs/runq.log
  else
    GOUT=$(/usr/bin/env -i PATH=$SYSPATH HOME=$HOME LANG=C.UTF-8 /usr/bin/python3 -I "$BENCH/gate_check.py" "${GATE:-}" "$LABEL" -- "$@" 2>&1) \
      || refuse "$GOUT"
    if [ -n "${HAVELOCK:-}" ]; then echo "$GOUT"; echo "$(date -Is) $(head -1 <<< "$GOUT") host=$(hostname) pid=$$ HEAD=$(G rev-parse --short HEAD)" >> $SCRATCH/hn_logs/runq.log; fi
  fi
  return 0
}
gate_decide "$@"
LOCK=${RUNQ_LOCK:-$SCRATCH/hn_logs/bso_runlock}   # per-lane locks on the interactive node (owner, 2026-11-29: keep both GPUs busy)
LOG=$SCRATCH/hn_logs/runq.log
ME=$(hostname)
mkdir -p $SCRATCH/hn_logs

alive() {   # 0 alive, 1 dead, 2 unknown
  local h=$1 p=$2
  [[ "$p" =~ ^[0-9]+$ && -n "$h" ]] || return 2
  if [ "$h" = "$ME" ]; then kill -0 "$p" 2>/dev/null && return 0 || return 1; fi
  ssh -q -o BatchMode=yes -o ConnectTimeout=5 "$h" "kill -0 $p" 2>/dev/null; local rc=$?
  [ $rc -eq 0 ] && return 0; [ $rc -eq 1 ] && return 1; return 2
}

remove_stale() {  # atomically move the lock away, then confirm it was the one we judged dead
  local seen=$1 tmp="$LOCK.stale.$$"
  mv "$LOCK" "$tmp" 2>/dev/null || return 1
  if [ "$(cat "$tmp/owner" 2>/dev/null)" = "$seen" ]; then
    echo "$(date -Is) STALE removed: $seen" >> "$LOG"; rm -rf "$tmp"; return 0
  fi
  mv "$tmp" "$LOCK" 2>/dev/null || rm -rf "$tmp"   # not the one we saw: put it back
  return 1
}

while ! mkdir "$LOCK" 2>/dev/null; do
  if OWN=$(cat "$LOCK/owner" 2>/dev/null) && [ -n "$OWN" ]; then
    read -r H P T L C <<< "$OWN"
    alive "$H" "$P"; st=$?
    if [ $st -ne 0 ] && [ -n "${C:-}" ]; then alive "$H" "$C"; st2=$?; [ $st2 -eq 0 ] && st=0; [ $st2 -eq 2 ] && st=2; fi
    if [ $st -eq 1 ]; then remove_stale "$OWN" && continue; fi
    MSG="busy with $L on $H (pid $P)"
  else
    # lock without an owner line: stale only if older than 60 s
    age=$(( $(date +%s) - $(stat -c %Y "$LOCK" 2>/dev/null || date +%s) ))
    if [ $age -gt 60 ]; then remove_stale "" && continue; fi
    MSG="lock without owner (age ${age}s)"
  fi
  if [ "${RUNQ_NOWAIT:-0}" = 1 ]; then echo "runq: $MSG"; exit 75; fi
  sleep 30
done
HAVELOCK=1; gate_decide "$@"   # re-check now that the lock is held (the repo may have moved while waiting)
PYC=$(mktemp -d "$SCRATCH/hn_logs/pyc.$LABEL.XXXXXX") || refuse "cannot make a pycache dir"
# The child's whole environment: fixed values, the runner's lane variables (validated) and the command's own VAR= words.
KEEP=(PATH=$SYSPATH HOME=$HOME SCRATCH=$SCRATCH LANG=C.UTF-8 LC_ALL=C.UTF-8 PYTHONPYCACHEPREFIX=$PYC)
[[ "${CUDA_VISIBLE_DEVICES:-}" =~ ^[0-9,]+$ ]] && KEEP+=(CUDA_VISIBLE_DEVICES=$CUDA_VISIBLE_DEVICES)
[[ "${NODE_LANE:-}" =~ ^[0-9]+$ ]] && KEEP+=(NODE_LANE=$NODE_LANE)
[[ "${REPRO_LOG:-}" =~ ^$SCRATCH/hn_logs/[A-Za-z0-9_./-]+$ && "${REPRO_LOG:-}" != *..* ]] && KEEP+=(REPRO_LOG=$REPRO_LOG)
[ -n "${RUNQ_LOCK:-}" ] && KEEP+=(RUNQ_LOCK=$RUNQ_LOCK)   # wrappers read the lock owner to confirm they were started by runq
# v5.1 (G1 code audit): the gated child sees its own gate id (wrappers such as P1's need it); GATE was validated by
# gate_check.py above (id pattern) and opened this exact label and command; check_repro gets none.
[ "$LABEL" != check_repro ] && [[ "${GATE:-}" =~ ^[A-Za-z0-9][A-Za-z0-9_-]{0,63}$ ]] && KEEP+=(GATE=$GATE)
if [ "$LABEL" = check_repro ]; then CHILD=(/usr/bin/env -i "${KEEP[@]}" YSEED=5 YLOSS=ce 'YARMS=[{"opt":"soap","lr0":0.02}]' "$SHIFTER" --image=nersc/pytorch:26.01.01 python -u bso.py 600)
elif [ "$1" = env ]; then CHILD=(/usr/bin/env -i "${KEEP[@]}" "${@:2}")
else CHILD=(/usr/bin/env -i "${KEEP[@]}" "$@"); fi
MYOWN="$ME $$ $(date +%s) $LABEL"
trap '[ "$(cat "$LOCK/owner" 2>/dev/null)" = "$MYOWN" ] && rm -rf "$LOCK"; rm -rf "$PYC"' EXIT
echo "$MYOWN" > "$LOCK/owner.tmp.$$" && mv "$LOCK/owner.tmp.$$" "$LOCK/owner"
# v5.1 (G1): every run started here leaves a node/done.txt line tagged with its gate, so the gate's SCORED and RUNS-row
# checks see runq.sh-direct runs too (code auditor 3, hole (a)); check_repro is exempt (its START/END are in runq.log).
T0=$(date -Is)
done_line() {
  [ "$LABEL" = check_repro ] && return 0
  mkdir -p $SCRATCH/hn_logs/node
  echo "$LABEL exit=$1 $T0 $(date -Is) gate=${GATE:-} host=$ME pid=$$ via=runq" >> $SCRATCH/hn_logs/node/done.txt
}
"${CHILD[@]}" &
CP=$!
trap 'kill $CP 2>/dev/null; wait $CP; done_line 143; echo "$(date -Is) END   $LABEL rc=143 host=$ME pid=$$ child=$CP" >> "$LOG"; exit 143' TERM INT
NEWOWN="$MYOWN $CP"
echo "$NEWOWN" > "$LOCK/owner.tmp.$$" && mv "$LOCK/owner.tmp.$$" "$LOCK/owner" && MYOWN="$NEWOWN"
echo "$(date -Is) START $LABEL host=$ME pid=$$ child=$CP cmd=$*" >> "$LOG"
wait $CP; RC=$?
echo "$(date -Is) END   $LABEL rc=$RC host=$ME pid=$$ child=$CP" >> "$LOG"   # v5.1: START and END pair by pid
done_line $RC
exit $RC
