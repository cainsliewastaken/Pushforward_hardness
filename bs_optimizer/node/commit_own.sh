#!/bin/bash
# Commit only the given paths (owner 2026-11-30: administrators commit their own notes). Several administrators commit in parallel,
# so: pathspec commit (never the whole index), lint each gate note first, and retry while another commit holds index.lock.
# Usage: node/commit_own.sh "<message>" <path> [<path> ...]      (paths relative to ~/Pushforward_hardness or absolute)
set -u
msg=${1:?message}; shift; [ $# -ge 1 ] || { echo "no paths" >&2; exit 2; }
R=$HOME/Pushforward_hardness; cd "$R" || exit 2
for p in "$@"; do case "$p" in *active/gates/notes/*.md) python3 bs_optimizer/node/note_lint.py "$p" | tail -1 | grep -q "LINT OK" || { echo "LINT FAILED: $p" >&2; exit 3; };; esac; done
for i in $(seq 1 24); do
  if [ ! -e .git/index.lock ]; then
    git add -- "$@" && git commit -q -m "$msg" -m "Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>" -- "$@" && { git log -1 --oneline; exit 0; }
    [ -e .git/index.lock ] || { echo "commit failed (not a lock)" >&2; exit 4; }
  fi
  sleep 5
done
echo "index.lock held for 2 min; not committed" >&2; exit 5
