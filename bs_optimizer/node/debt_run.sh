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
# Env: DEBT_RUN_TIMEOUT (s, default 110: under a 120 s tool limit), DEBT_RUN_CMD (test hook: replaces the python call).
TAG=${1:-manual}
HERE=$(cd "$(dirname "$0")" && pwd)
N=${DEBT_RUN_NODE:-$SCRATCH/hn_logs/node}
T=${DEBT_RUN_TIMEOUT:-110}
mkdir -p "$N"
tmp=$(mktemp "${TMPDIR:-/tmp}/debt_run.XXXXXX")
t0=$(date +%s)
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
  echo "$line"; echo "$line" >> "$N/DEBT_CHECK_FAILURES.log"; echo "$line" > "$N/debt_status.txt"
  rm -f "$tmp"; exit 2
fi
cp "$tmp" "$N/debt_last.txt"
if [ "$rc" -eq 3 ]; then
  line="$(grep -m1 '^DEBT_CHECK SLOW' "$tmp") ($stamp)"
  echo "$line" >> "$N/DEBT_CHECK_FAILURES.log"; echo "$line" > "$N/debt_status.txt"
  rm -f "$tmp"; exit 3
fi
echo "DEBT_CHECK OK $stamp $(grep -m1 -E '^DEBT (NONE|FOUND)' "$tmp")" > "$N/debt_status.txt"
rm -f "$tmp"; exit 0
