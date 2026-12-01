#!/bin/bash
# Owner's start command for the bs_optimizer swarm (owner 2026-11-30: "I need a command to call the lean dispatcher
# myself, and then have it call everything else"). Starts or re-attaches the LEAN COORDINATOR in tmux session
# bso-coord on login05 (all swarm sessions live there: cross-session sockets are node-local).
# Installed as ~/.local/bin/bso-start. Usage: bso-start          (start, or attach if already running)
#                                              bso-start status   (is it running?)
set -u
NODE=login05
if [ "$(hostname)" != "$NODE" ]; then exec ssh -t "$NODE" "$HOME/.local/bin/bso-start ${1:-}"; fi
if [ "${1:-}" = status ]; then tmux has-session -t bso-coord 2>/dev/null && echo "bso-coord running on $NODE" || echo "bso-coord not running"; exit 0; fi
if ! tmux has-session -t bso-coord 2>/dev/null; then
  sid=$(python3 -c "import uuid;print(uuid.uuid4())"); mkdir -p "$SCRATCH/hn_logs/held/masters/coordinator_lean"; echo "$sid" > "$SCRATCH/hn_logs/held/masters/coordinator_lean/LEAN_SESSION_ID"
  tmux new-session -d -s bso-coord -c "$HOME/Pushforward_hardness" \
    "$HOME/.local/bin/claude --session-id $sid --permission-mode auto -n 'bso lean coordinator' \"\$(cat $HOME/Pushforward_hardness/bs_optimizer/lean/COORDINATOR_START.md)\""
fi
exec tmux attach -t bso-coord
