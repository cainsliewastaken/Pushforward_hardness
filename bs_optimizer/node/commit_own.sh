#!/bin/bash
# Commit only the given paths (owner 2026-11-30: administrators commit their own notes). Several administrators commit in parallel,
# so: pathspec commit (never the whole index), lint each gate note first, and retry while another commit holds index.lock.
# Usage: node/commit_own.sh "<message>" <path> [<path> ...]      (paths relative to ~/Pushforward_hardness or absolute)
# M1 (SPEC_r3 §2h, r2 §2h caller (i)): after every commit it starts node/debt_run.sh in the background (the commit-time
# caller; no git hook). Its outcome lands in debt_status.txt / DEBT_CHECK_FAILURES.log like every other debt run.
set -u
case "${1:-}" in -h|--help) sed -n '2,7p' "$0"; exit 0;; esac
msg=${1:?message}; shift; [ $# -ge 1 ] || { echo "no paths" >&2; exit 2; }
R=${COMMIT_OWN_REPO:-$HOME/Pushforward_hardness}; cd "$R" || exit 2   # COMMIT_OWN_REPO: test hook (clones only)
for p in "$@"; do case "$p" in *active/gates/notes/*.md) python3 bs_optimizer/node/note_lint.py "$p" | tail -1 | grep -q "LINT OK" || { echo "LINT FAILED: $p" >&2; exit 3; };; esac; done
debt_after_commit() {
  local D=$R/bs_optimizer/node/debt_run.sh N=${DEBT_RUN_NODE:-${SCRATCH:-}/hn_logs/node}
  mkdir -p "$N" 2>/dev/null
  if [ -x "$D" ]; then
    DEBT_REPO=${DEBT_REPO:-$R} nohup "$D" "commit:$(git rev-parse --short HEAD)" >> "$N/after_commit.log" 2>&1 < /dev/null &
  else
    echo "DEBT_CHECK DID NOT RUN: node/debt_run.sh missing or not executable (commit_own)" | tee -a "$N/DEBT_CHECK_FAILURES.log" >&2
  fi
}
# COMMIT_OWN_TRAILERS (swarm dispatcher): extra trailer lines (Swarm-Job / Swarm-Role) in the final paragraph
trailers="Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>"
[ -n "${COMMIT_OWN_TRAILERS:-}" ] && trailers="$trailers"$'\n'"$COMMIT_OWN_TRAILERS"
# COMMIT_OWN_TRIES: tries at 5 s while another commit holds index.lock (default 24 = 2 min; the dispatcher uses 3, CS5)
for i in $(seq 1 ${COMMIT_OWN_TRIES:-24}); do
  if [ ! -e .git/index.lock ]; then
    git add -- "$@" && git commit -q -m "$msg" -m "$trailers" -- "$@" && { git log -1 --oneline; debt_after_commit; exit 0; }
    [ -e .git/index.lock ] || { echo "commit failed (not a lock)" >&2; exit 4; }
  fi
  sleep 5
done
echo "index.lock held for 2 min; not committed" >&2; exit 5
