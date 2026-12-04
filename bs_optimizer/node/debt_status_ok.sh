#!/bin/bash
# debt_status_ok.sh -- read the debt check's current state, never as a silent pass (M1, SPEC_r3 §2h.1 item 1).
# Prints one line and exits:
#   0  "DEBT_CHECK OK ..."            the newest check finished (debt found or not; see debt_last.txt)
#   3  "DEBT_CHECK SLOW ..."          the newest check finished past its limit (its output is still used)
#   2  "DEBT_CHECK DID NOT RUN: ..."  the newest check failed, was killed (a STARTED line older than the timeout + 60 s),
#                                     or no status exists
#   4  "DEBT_CHECK RUNNING ..."       a check started less than timeout + 60 s ago and has not finished
# Env: DEBT_RUN_NODE (default $SCRATCH/hn_logs/node), DEBT_RUN_TIMEOUT (default 110, as debt_run.sh).
case "${1:-}" in -h|--help) sed -n '2,9p' "$0"; exit 0;; -*|?*) echo "debt_status_ok.sh: no arguments (see --help)" >&2; exit 2;; esac
N=${DEBT_RUN_NODE:-${SCRATCH:?SCRATCH unset and no DEBT_RUN_NODE}/hn_logs/node}
T=${DEBT_RUN_TIMEOUT:-200}
S="$N/debt_status.txt"
[ -s "$S" ] || { echo "DEBT_CHECK DID NOT RUN: no $S"; exit 2; }
line=$(head -1 "$S")
case "$line" in
  "DEBT_CHECK OK "*)          echo "$line"; exit 0;;
  "DEBT_CHECK SLOW "*)        echo "$line"; exit 3;;
  "DEBT_CHECK DID NOT RUN"*)  echo "$line"; exit 2;;
  "DEBT_CHECK STARTED "*)
    age=$(( $(date +%s) - $(stat -c %Y "$S") ))
    if [ "$age" -gt $(( T + 60 )) ]; then
      echo "DEBT_CHECK DID NOT RUN: started ${age} s ago and never finished (killed from outside?): $line"; exit 2
    fi
    echo "DEBT_CHECK RUNNING (${age} s): $line"; exit 4;;
  *) echo "DEBT_CHECK DID NOT RUN: unreadable status line: $line"; exit 2;;
esac
