#!/bin/bash
# runq.sh LABEL CMD...   -- the project's single run lock (charter §9): only one GPU run at a time, anywhere.
# The lock is a directory on $SCRATCH (mkdir is atomic on a shared file system). It holds host, pid, label and start time.
# A lock whose holder is no longer alive (checked over ssh on its host) is stale and is removed.
# Waits for the lock (polling every 30 s) unless RUNQ_NOWAIT=1. Appends one line per run to $SCRATCH/hn_logs/runq.log.
set -u
LABEL=$1; shift
LOCK=$SCRATCH/hn_logs/bso_runlock
LOG=$SCRATCH/hn_logs/runq.log
mkdir -p $SCRATCH/hn_logs
while ! mkdir "$LOCK" 2>/dev/null; do
  read -r H P L T < "$LOCK/owner" 2>/dev/null || { sleep 2; continue; }
  if ! ssh -q -o BatchMode=yes -o ConnectTimeout=5 "$H" "kill -0 $P" 2>/dev/null; then
    echo "runq: removing stale lock of $L ($H pid $P, since $T)" | tee -a "$LOG"
    rm -rf "$LOCK"; continue
  fi
  if [ "${RUNQ_NOWAIT:-0}" = 1 ]; then echo "runq: busy with $L on $H (pid $P, since $T)"; exit 75; fi
  sleep 30
done
echo "$(hostname) $$ $LABEL $(date -Is)" > "$LOCK/owner"
trap 'rm -rf "$LOCK"' EXIT
echo "$(date -Is) START $LABEL host=$(hostname) pid=$$ cmd=$*" >> "$LOG"
"$@"; RC=$?
echo "$(date -Is) END   $LABEL rc=$RC" >> "$LOG"
exit $RC
