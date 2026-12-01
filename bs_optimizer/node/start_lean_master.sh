#!/bin/bash
# Start one lean master (owner 2026-11-30, SWARM_SETUP §0 "Lean coordinator, lean masters, experts").
# Usage: node/start_lean_master.sh <role> <coordinator PID>   role: theory|closed|active|code|knowledge
# Fills lean/MASTER_START.md from ROSTER.json and starts tmux session <role>-lean on THIS node (run it on login05).
set -euo pipefail
role=${1:?role}; cpid=${2:?coordinator pid}
B=$HOME/Pushforward_hardness/bs_optimizer
case $role in
  theory) R="THEORY"; held=theory5;; closed) R="CLOSED"; held=closed;; active) R="ACTIVE"; held=active4;;
  code) R="CODE AUDITOR"; held=code;; knowledge) R="KNOWLEDGE"; held=knowledge3;; *) echo "unknown role $role" >&2; exit 2;;
esac
read -r signer exp status < <(python3 - "$B/active/gates/ROSTER.json" "$role" <<'PY'
import json,sys
e=json.load(open(sys.argv[1]))["roles"][sys.argv[2]]
print(e["signer"], e.get("expert_session",""), (e.get("expert_status","") or "none").split()[0])
PY
)
[ "$status" = PASS ] || { echo "role $role has no passed expert (expert_status: $status): see the handoff" >&2; exit 3; }
[ -f "$SCRATCH/hn_logs/held/masters/experts/DISPATCH_$role.txt" ] || { echo "no DISPATCH_$role.txt" >&2; exit 4; }
tmux has-session -t "$role-lean" 2>/dev/null && { echo "tmux session $role-lean already exists" >&2; exit 5; }
csock="uds:/run/user/$(id -u)/cc-socks/$cpid.sock"
brief=$(sed -e "s|<ROLE>|$R|g; s|<role>|$role|g; s|<SIGNER>|$signer|g; s|<EXP>|$exp|g; s|<CSOCK>|$csock|g; s|<HELD>|$held|g" "$B/lean/MASTER_START.md")
f="$SCRATCH/hn_logs/held/masters/$held/LEAN_START.txt"; printf '%s\n' "$brief" > "$f"
tmux new-session -d -s "$role-lean" -c "$HOME/Pushforward_hardness" "$HOME/.local/bin/claude --permission-mode auto -n '$R lean master' \"\$(cat $f)\""
sleep 3; pid=$(tmux list-panes -t "$role-lean" -F '#{pane_pid}')
echo "started $role-lean: signer $signer expert $exp pane pid $pid brief $f"
