#!/bin/bash
# A lean administrator (or the lean coordinator) makes its EXPERT by forking ITSELF (owner 2026-11-30: "experts have the
# needed info in their contexts. the administrators do not need that theory. Administrators come first, fork themselves to make the
# experts."). The fork does the full read and the full blind calibration; its new session id becomes the expert.
# Usage (run by the administrator itself): node/make_expert.sh <role> <my session id> <new expert folder>
#   role: theory|closed|active|code|knowledge|coordinator ; folder: a NEW name under $SCRATCH/hn_logs/held/masters/experts/
# Brief = the role's expert START template (experts/<role>/START.txt, knowledge: knowledge2) with its folder renamed,
# after a preamble that turns the fork into the expert. Runs in the background; writes <folder>/{START.txt,
# start_out.json,SESSION_ID,start.done}. The coordinator branch grades calib/ANSWERS_relay.txt (keys) and records it.
set -euo pipefail
role=${1:?role}; me=${2:?my session id}; folder=${3:?new folder}
X=$SCRATCH/hn_logs/held/masters/experts; E=$X/$folder
[ -e "$E" ] && { echo "$E exists; pick a new folder" >&2; exit 2; }
case $role in knowledge) tf=knowledge2;; theory) tf=theory2;; *) tf=$role;; esac
T=$X/$tf/START.txt; [ -f "$T" ] || { echo "no template $T" >&2; exit 3; }
mkdir -p "$E/calib"
{ echo "You are a FORK of the ${role} lean administrator (or lean coordinator). From this message on you are the ${role^^} EXPERT, not the administrator: the administrator's instructions about dispatching, committing, launching and messaging do not apply to you; you never dispatch, commit, launch or message anyone. Do not read anything under $SCRATCH/hn_logs/held/masters/experts/ except your own folder '$folder'/, nor any calibration key or audit_calibration/LOG.md. Your instructions follow."; echo
  sed -e "s#experts/$tf/#experts/$folder/#g; s#experts/$tf\b#experts/$folder#g; s#except your own folder $tf/#except your own folder $folder/#g" "$T"; } > "$E/START.txt"
cd "$HOME/Pushforward_hardness"
nohup bash -c "$HOME/.local/bin/claude --resume $me --fork-session -p --permission-mode auto --output-format json \"\$(cat $E/START.txt)\" > $E/start_out.json 2>&1 </dev/null; echo exit=\$? > $E/start.done; python3 -c \"import json;print(json.load(open('$E/start_out.json'))['session_id'])\" > $E/SESSION_ID 2>/dev/null || true" >/dev/null 2>&1 &
echo "expert fork for $role started from session $me into $E (pid $!); session id lands in $E/SESSION_ID"
