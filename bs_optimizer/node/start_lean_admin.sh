#!/bin/bash
# Start one lean administrator (owner 2026-11-30, SWARM_SETUP §0 "Lean coordinator, lean administrators, experts").
# Usage: node/start_lean_admin.sh <role> <coordinator PID>   role: theory|closed|active|code|knowledge
# Fills lean/ADMIN_START.md from ROSTER.json and starts tmux session <role>-lean on THIS node (run it on login05).
set -euo pipefail
role=${1:?role}; cpid=${2:?coordinator pid}
B=$HOME/Pushforward_hardness/bs_optimizer
case $role in
  theory) R="THEORY"; held=theory5;; closed) R="CLOSED"; held=closed;; active) R="ACTIVE"; held=active4;;
  code) R="CODE AUDITOR"; held=code;; knowledge) R="KNOWLEDGE"; held=knowledge3;; *) echo "unknown role $role" >&2; exit 2;;
esac
IFS=$'\t' read -r signer exp status < <(python3 - "$B/active/gates/ROSTER.json" "$role" <<'PY'
import json,sys
e=json.load(open(sys.argv[1]))["roles"][sys.argv[2]]
print("\t".join([e["signer"], e.get("expert_session","") or "", (e.get("expert_status","") or "none").split()[0]]))
PY
)
# a role without a passed expert still gets its lean administrator: it forks itself to make the expert (node/make_expert.sh)
[ -f "$SCRATCH/hn_logs/held/masters/experts/DISPATCH_$role.txt" ] || cp "$SCRATCH/hn_logs/held/masters/experts/DISPATCH_BRIEF.txt" "$SCRATCH/hn_logs/held/masters/experts/DISPATCH_$role.txt"
tmux has-session -t "$role-lean" 2>/dev/null && { echo "tmux session $role-lean already exists" >&2; exit 5; }
csock="uds:/run/user/$(id -u)/cc-socks/$cpid.sock"
sid=$(python3 -c "import uuid;print(uuid.uuid4())"); echo "$sid" > "$SCRATCH/hn_logs/held/masters/$held/LEAN_SESSION_ID"
brief=$(sed -e "s|<ROLE>|$R|g; s|<role>|$role|g; s|<SIGNER>|$signer|g; s|<EXP>|$exp|g; s|<CSOCK>|$csock|g; s|<HELD>|$held|g; s|<MYSID>|$sid|g; s|<STATUS>|$status|g" "$B/lean/ADMIN_START.md")
f="$SCRATCH/hn_logs/held/masters/$held/LEAN_START.txt"; printf '%s\n' "$brief" > "$f"
tmux new-session -d -s "$role-lean" -c "$HOME/Pushforward_hardness" "$HOME/.local/bin/claude --session-id $sid --permission-mode auto -n '$R lean administrator' \"\$(cat $f)\""
sleep 3; pid=$(tmux list-panes -t "$role-lean" -F '#{pane_pid}')
echo "started $role-lean: signer $signer session $sid expert ${exp:-none} ($status) pane pid $pid brief $f"
