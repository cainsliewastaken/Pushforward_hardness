#!/bin/bash
# UserPromptSubmit hook for every chat in this repo (project .claude/settings.local.json).  Python starts only for:
# a dispatcher job or an owner-start chat (env), a registered coordinator chat, or a prompt that names the coordinator
# (owner, 2026-12-13: "I can't just make a chat the coordinator").  Every other chat: one bash, one grep, no Python.
D=$(dirname "$(readlink -f "$0")")
if [ -n "$SWARM_JOB$SWARM_ROLE" ]; then exec python3 "$D/owner.py" --hook; fi
SW=${SWARM_SW:-${SCRATCH:-/pscratch/sd/c/cainslie}/hn_logs/swarm}
in=$(cat)
sid=$(printf '%s' "$in" | grep -o '"session_id": *"[^"]*"' | head -1 | sed 's/.*"\([^"]*\)"$/\1/')
if [ -z "$sid" ] || ! grep -qsxF -- "$sid" "$SW/owner/coordinators.txt"; then
  case "$in" in *[Cc][Oo][Oo][Rr][Dd][Ii][Nn][Aa][Tt][Oo][Rr]*) ;; *) exit 0;; esac
fi
printf '%s' "$in" | exec python3 "$D/owner.py" --hook --chat
