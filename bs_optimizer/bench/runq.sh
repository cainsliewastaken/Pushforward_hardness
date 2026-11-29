#!/bin/bash
# runq.sh LABEL CMD...   -- the project's single run lock (charter §9): only one GPU run at a time, anywhere.
# Lock = directory on $SCRATCH (mkdir is atomic on the shared file system). Owner line: "HOST PID START_EPOCH LABEL CHILDPID" (the run counts as alive while runq OR its child is alive).
# A lock is removed as stale only when its holder is PROVEN dead (kill -0 fails on its own host; ssh exit code 1).
# Unknown (ssh timeout/unreachable, rc 255) means wait, never remove. Removal is atomic (mv) and re-checked.
# Waits (polling every 30 s) unless RUNQ_NOWAIT=1 (then exits 75 when busy). One line per run in $SCRATCH/hn_logs/runq.log.
set -u
LABEL=$1; shift
case "$LABEL" in *[[:space:]]*|"") echo "runq: label must be non-empty and contain no whitespace"; exit 2;; esac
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
MYOWN="$ME $$ $(date +%s) $LABEL"
trap '[ "$(cat "$LOCK/owner" 2>/dev/null)" = "$MYOWN" ] && rm -rf "$LOCK"' EXIT
echo "$MYOWN" > "$LOCK/owner.tmp.$$" && mv "$LOCK/owner.tmp.$$" "$LOCK/owner"
"$@" &
CP=$!
trap 'kill $CP 2>/dev/null; wait $CP; exit 143' TERM INT
NEWOWN="$MYOWN $CP"
echo "$NEWOWN" > "$LOCK/owner.tmp.$$" && mv "$LOCK/owner.tmp.$$" "$LOCK/owner" && MYOWN="$NEWOWN"
echo "$(date -Is) START $LABEL host=$ME pid=$$ child=$CP cmd=$*" >> "$LOG"
wait $CP; RC=$?
echo "$(date -Is) END   $LABEL rc=$RC" >> "$LOG"
exit $RC
