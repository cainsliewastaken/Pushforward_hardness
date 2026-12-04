#!/bin/bash
# debt_run.sh [TAG] -- run node/debt_check.py under a hard timeout; never a silent pass (r3b, owner 2026-12-01: "I want
# debt to be tracked via code, not just with agents. All debt is to be removed the second it is detected").
# The one way scripts call debt_check.  Every outcome is written where the administrators and the coordinator read it:
#   stdout (the caller's own output; after_run.sh sends it to $N/after_run.log),
#   $N/debt_last.txt        the last complete output (DEBT lines, DEBT NONE|FOUND, DEBT_CHECK WALL),
#   $N/debt_status.txt      ONE line: "DEBT_CHECK OK <time> ..." or the failure line below (current state),
#   $N/DEBT_CHECK_FAILURES.log  every failure and SLOW line, appended (history).
# Failure lines are column 0:  "DEBT_CHECK DID NOT RUN: <reason>"  (killed, timed out, crashed, no final line)
#                              "DEBT_CHECK SLOW <s>"  (it ran, past DEBT_CHECK_LIMIT; its output is still used).
# Exit: 0 ran (debt found or not), 3 ran but SLOW, 2 DID NOT RUN.   N = $DEBT_RUN_NODE or $SCRATCH/hn_logs/node.
# Env: DEBT_RUN_TIMEOUT (s, default 200, M1: above debt_check's 180 s watchdog; callers run it in the background), DEBT_RUN_CMD (test hook: replaces the python call).
# M1 (SPEC_r3 §2h.1, review of 6777e88 items 1-2):
#   - "DEBT_CHECK STARTED <tag> <time>" goes into debt_status.txt BEFORE the check runs, so a check killed from outside
#     (its process group or allocation ended) leaves STARTED, never the previous OK; a reader treats a STARTED line
#     older than DEBT_RUN_TIMEOUT as DID NOT RUN (node/debt_status_ok.sh does this).
#   - debt_status.txt / debt_last.txt are written under flock, and only by the run with the newest start time, so two
#     checks finishing out of order never leave the older result on top.
# Usage: debt_run.sh [TAG] [--help]
case "${1:-}" in -h|--help) sed -n '2,/^# Usage/p' "$0"; exit 0;; -*) echo "debt_run.sh: unknown option $1" >&2; exit 2;; esac
TAG=${1:-manual}
HERE=$(cd "$(dirname "$0")" && pwd)
N=${DEBT_RUN_NODE:-${SCRATCH:?SCRATCH unset and no DEBT_RUN_NODE}/hn_logs/node}
T=${DEBT_RUN_TIMEOUT:-200}   # M1: above debt_check's own 180 s watchdog (debt_check.py, timer rule)
mkdir -p "$N" || { echo "DEBT_CHECK DID NOT RUN: cannot create $N"; exit 2; }
t0=$(date +%s)
t0n=$(date +%s%N)
LOCK="$N/.debt_status.lock"
# publish <file> <text>: write only if no newer run has published (start time in $N/.debt_status.start)
publish() {
  ( flock -w 30 9 || { echo "DEBT_CHECK lock timeout on $LOCK" >&2; exit 1; }
    last=$(cat "$N/.debt_status.start" 2>/dev/null || echo 0)
    if [ "$t0n" -ge "$last" ]; then
      echo "$t0n" > "$N/.debt_status.start"
      for kv in "$@"; do f=${kv%%=*}; v=${kv#*=}; printf '%s\n' "$v" > "$N/$f.tmp" && mv -f "$N/$f.tmp" "$N/$f"; done
    else
      echo "(not published: a newer debt_run started at $last)"
    fi ) 9>"$LOCK"
}
publish "debt_status.txt=DEBT_CHECK STARTED tag=$TAG $(date -Is) $(hostname) pid=$$"
tmp=$(mktemp "${TMPDIR:-/tmp}/debt_run.XXXXXX")
if [ -n "${DEBT_RUN_CMD:-}" ]; then timeout -k 5 "$T" bash -c "$DEBT_RUN_CMD" > "$tmp" 2>&1; rc=$?
else timeout -k 5 "$T" python3 -I "$HERE/debt_check.py" > "$tmp" 2>&1; rc=$?; fi
dt=$(( $(date +%s) - t0 ))
final=$(grep -cE '^DEBT (NONE|FOUND)' "$tmp")
reason=""
case $rc in
  0)   [ "$final" -ge 1 ] || reason="exit 0 but no DEBT NONE/FOUND line (output cut)";;
  3)   [ "$final" -ge 1 ] || reason="$(grep -m1 '^DEBT_CHECK SLOW' "$tmp" || echo 'exit 3 without a final line')";;
  124) reason="timed out after ${T} s (timeout killed it)";;
  137) reason="killed (SIGKILL after the ${T} s timeout, or from outside)";;
  1)   reason="crashed (exit 1): $(grep -v '^\s*$' "$tmp" | tail -1 | cut -c1-200)";;
  *)   if [ "$rc" -gt 128 ]; then reason="killed by signal $((rc - 128))"; else reason="exit $rc"; fi;;
esac
stamp="$(date -Is) $(hostname) tag=$TAG wall=${dt}s"
echo "== $stamp debt_run"
cat "$tmp"
if [ -n "$reason" ]; then
  line="DEBT_CHECK DID NOT RUN: $reason ($stamp)"
  echo "$line"; echo "$line" >> "$N/DEBT_CHECK_FAILURES.log"
  publish "debt_status.txt=$line"
  rm -f "$tmp"; exit 2
fi
if [ "$rc" -eq 3 ]; then
  line="$(grep -m1 '^DEBT_CHECK SLOW' "$tmp") ($stamp)"
  echo "$line" >> "$N/DEBT_CHECK_FAILURES.log"
  publish "debt_status.txt=$line" "debt_last.txt=$(cat "$tmp")"
  rm -f "$tmp"; exit 3
fi
publish "debt_status.txt=DEBT_CHECK OK $stamp $(grep -m1 -E '^DEBT (NONE|FOUND)' "$tmp")" "debt_last.txt=$(cat "$tmp")"
rm -f "$tmp"; exit 0
