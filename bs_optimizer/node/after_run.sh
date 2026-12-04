#!/bin/bash
# after_run.sh GATE LABEL -- end-of-run trigger (owner 2026-11-30: "handle debt when it is created").
# Called by node/runner_v4.sh and node/login_run.sh right after a run's done.txt line.  For that one label it
#  1. drafts the RUNS.md row (runs_rows.py --label --apply) and scores a run that never reached a result
#     (score_aborted.py --label --apply); both append under a per-file flock (mech_common.locked_append);
#  2. commits exactly the files it touched, with `git commit -- <files>` (other staged work is not swept in), and only
#     when a file had no other uncommitted edits before the append (else its lines stay for the owner of those edits to
#     commit, and the log says so); never pushes;
#     plus AUDIT_LOG.md after node/auditlog_sync.py --apply (the post-commit hook was dropped in the re-audit);
#  3. appends "<time> <GATE> <LABEL> exit=<n> result=<yes|no>" to $SCRATCH/hn_logs/node/finished.txt (the coordinator
#     watches it and briefs the theory master on real results at once).
# Always exits 0; everything is logged to $SCRATCH/hn_logs/node/after_run.log.
G=${1:-}; L=${2:-}
HERE=$(cd "$(dirname "$0")" && pwd)
R=$(cd "$HERE/../.." && pwd)                        # <repo>/bs_optimizer/node -> <repo>
N=${AFTER_RUN_NODE:-$SCRATCH/hn_logs/node}          # tests point this at a copy
mkdir -p "$N/debt"                                  # M1: debt_check runs debt_extra --write, which writes $N/debt/
LOG=$N/after_run.log
{
  echo "== $(date -Is) after_run $G $L (repo $R)"
  if [ -z "$G" ] || [ -z "$L" ]; then echo "usage: after_run.sh GATE LABEL"; exit 0; fi
  # code audit fix 8: validate before any path is built (the gate's id and label patterns)
  if ! [[ "$G" =~ ^[A-Za-z0-9][A-Za-z0-9_-]{0,63}$ ]] || ! [[ "$L" =~ ^[A-Za-z0-9][A-Za-z0-9_.-]{0,127}$ ]]; then
    echo "refused: bad GATE or LABEL ($G / $L); nothing done"; exit 0; fi
  RUNS=bs_optimizer/knowledge/RUNS.md; TH=bs_optimizer/active/gates/notes/${G}_theory.md
  dirty() { ! git -C "$R" diff --quiet -- "$1" 2>/dev/null || ! git -C "$R" diff --cached --quiet -- "$1" 2>/dev/null; }
  pre_runs=clean; dirty $RUNS && pre_runs=dirty
  pre_th=clean; [ -f "$R/$TH" ] && dirty $TH && pre_th=dirty
  python3 -I "$HERE/runs_rows.py" --label "$L" --apply || echo "runs_rows.py failed (rc $?)"
  python3 -I "$HERE/score_aborted.py" --label "$L" --apply || echo "score_aborted.py failed (rc $?)"
  # AUDIT_LOG sync moved here from the dropped post-commit hook (re-audit): only if AUDIT_LOG.md had no pending edits
  AL=bs_optimizer/AUDIT_LOG.md; pre_al=clean; dirty $AL && pre_al=dirty
  # r3b: a hard timeout and a column-0 line when the sync does not run (it took ~2 min before r3b's auditlog_sync fix)
  if [ $pre_al = clean ]; then
    timeout -k 5 ${AUDITLOG_TIMEOUT:-110} python3 -I "$HERE/auditlog_sync.py" --apply; alrc=$?
    [ $alrc -eq 0 ] || echo "AUDITLOG_SYNC DID NOT RUN: rc $alrc$( [ $alrc -eq 124 ] && echo ' (timed out)' ) for $G $L"
  fi
  files=()
  if dirty $AL; then [ $pre_al = clean ] && files+=($AL) || echo "left uncommitted: $AL had other pending edits"; fi
  if dirty $RUNS; then [ $pre_runs = clean ] && files+=($RUNS) || echo "left uncommitted: $RUNS had other pending edits"; fi
  if [ -f "$R/$TH" ] && dirty $TH; then [ $pre_th = clean ] && files+=($TH) || echo "left uncommitted: $TH had other pending edits"; fi
  if [ ${#files[@]} -gt 0 ]; then
    for t in 1 2 3 4 5; do   # another session may hold .git/index.lock for a moment
      git -C "$R" commit -q -m "auto: $L row/score/AUDIT_LOG (after_run)" -- "${files[@]}" && { echo "committed: ${files[*]}"; break; }
      echo "commit attempt $t failed; retrying"; sleep 3
    done
  else
    echo "nothing to commit"
  fi
  INFO=$(python3 -I - "$HERE" "$L" "$G" <<'PY'
import os, sys, importlib.util as U; sp = U.spec_from_file_location("mech_common", os.path.join(sys.argv[1], "mech_common.py")); M = U.module_from_spec(sp); sp.loader.exec_module(M)
r = M.last_run_per_label().get((sys.argv[2], sys.argv[3]))
if not r: print("exit=? result=no")
else:
    ok, _ = M.outcome(sys.argv[2], r[1], sys.argv[3], r[2]); print("exit=%s result=%s" % (r[1], "yes" if ok else "no"))
PY
)
  echo "$(date -Is) $G $L ${INFO:-exit=? result=no}" >> "$N/finished.txt"
  echo "finished.txt: $G $L ${INFO:-exit=? result=no}"
  # r3b (owner 2026-12-01: "All debt is to be removed the second it is detected"): debt_check at every run end, through
  # debt_run.sh (hard timeout; "DEBT_CHECK DID NOT RUN: <reason>" / "DEBT_CHECK SLOW <s>" in this log, in
  # $N/debt_status.txt and $N/DEBT_CHECK_FAILURES.log). In the background, so a slow or hung check never holds the lane.
  if [ -x "$HERE/debt_run.sh" ]; then
    DEBT_RUN_NODE="$N" nohup "$HERE/debt_run.sh" "after_run:$G:$L" >> "$LOG" 2>&1 < /dev/null &
  else
    echo "DEBT_CHECK DID NOT RUN: node/debt_run.sh missing or not executable (after_run $G $L)" | tee -a "$N/DEBT_CHECK_FAILURES.log"
  fi
} >> "$LOG" 2>&1
exit 0
