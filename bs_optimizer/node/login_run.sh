#!/bin/bash
# login-node GPU run of one signed RUN line (coordinator, 2026-11-30; owner: "smaller experiments can be run on [login GPUs]";
# one login node for the whole swarm; "Login-GPU runs as a class").  Same wrapping as node/runner_v4.sh: GATE/LABEL
# validated, gate_check.py --cmdstr on the RUN line (runner_v4.sh L192; re-audit fix 6), the lane's check_repro, then
# env -i, GATE, per-lane RUNQ_LOCK, REPRO_LOG through runq.sh; after_run.sh only if it and its scripts equal HEAD by blob hash and node/ holds no untracked .py (delta N3, N4).
# usage: login_run.sh GATE LABEL LANE   (the command is read from the committed active note's RUN line)
set -u
G=$1; L=$2; LANE=$3; N=$SCRATCH/hn_logs/node; R=$HOME/Pushforward_hardness/bs_optimizer; REPO=$(dirname "$R")
if ! [[ "$G" =~ ^[A-Za-z0-9][A-Za-z0-9_-]{0,63}$ ]] || ! [[ "$L" =~ ^[A-Za-z0-9][A-Za-z0-9_.-]{0,127}$ ]] || ! [[ "$LANE" =~ ^[0-9]{1,2}$ ]]; then
  echo "login_run.sh: bad GATE/LABEL/LANE" >&2; exit 2; fi
C=$(git -C $R show HEAD:bs_optimizer/active/gates/notes/${G}_active.md | sed -n "s/^RUN: $L | //p" | head -1)
[ -n "$C" ] || { echo "no RUN line for $L" > $N/$L.log; echo "exit=NORUNLINE" > $N/$L.done; exit 2; }
GOUT=$(/usr/bin/env -i PATH=/usr/bin:/bin HOME=$HOME LANG=C.UTF-8 /usr/bin/python3 -I $R/bench/gate_check.py "$G" "$L" --cmdstr "$C" 2>&1)
if [ $? -ne 0 ]; then
  echo "$GOUT" > $N/$L.log
  echo "$L exit=77 $(date -Is) $(date -Is) host=$(hostname) gate=$G via=login_run gate refused: $(echo "$GOUT" | tr '\n' ' ' | cut -c1-300)" >> $N/done.txt
  echo "exit=77" > $N/$L.done; exit 77; fi
E="/usr/bin/env -i PATH=/usr/bin:/bin HOME=$HOME SCRATCH=$SCRATCH LANG=C.UTF-8 CUDA_VISIBLE_DEVICES=0 RUNQ_LOCK=$SCRATCH/hn_logs/bso_runlock_lane$LANE"
cd $R/bench
RO=$($E /bin/bash --noprofile --norc -p ./check_repro.sh 2>&1); echo "$RO" > $N/${L}_repro.log
RL=$(echo "$RO" | sed -n 's/^REPRO OK (.*; log \(.*\))$/\1/p' | tail -1)
if [ -z "$RL" ]; then echo "check_repro did not print REPRO OK (see ${L}_repro.log)" > $N/$L.log; echo "exit=REPRO_FAIL" > $N/$L.done; exit 3; fi
T0=$(date -Is)
$E GATE=$G REPRO_LOG=$RL /bin/bash -p -c "./runq.sh $L env $C" > $N/$L.log 2>&1
rc=$?
echo "$L exit=$rc $T0 $(date -Is) host=$(hostname) gate=$G via=login_run" >> $N/done.txt
AR="bs_optimizer/node/after_run.sh bs_optimizer/node/mech_common.py bs_optimizer/node/runs_rows.py bs_optimizer/node/score_aborted.py bs_optimizer/node/auditlog_sync.py bs_optimizer/node/debt_run.sh bs_optimizer/node/debt_check.py bs_optimizer/node/debt_extra.py bs_optimizer/bench/gate_check.py"
# delta N3: compare each file's blob with HEAD's (git hash-object --no-filters vs rev-parse HEAD:<f>), as runq.sh's
# same_as_head does, so index flags (assume-unchanged, skip-worktree) cannot hide an edit; an untracked file has no
# HEAD blob.  N4: refuse if node/ holds any untracked .py (a shadow module); the scripts also run with python3 -I.
AROK=1
for f in $AR; do
  h=$(git -C "$REPO" rev-parse -q --verify "HEAD:$f" 2>/dev/null) && [ "$h" = "$(git -C "$REPO" hash-object --no-filters "$REPO/$f" 2>/dev/null)" ] || AROK=0
done
[ -z "$(git -C "$REPO" ls-files --others -- 'bs_optimizer/node/*.py')" ] || AROK=0
if [ $AROK = 1 ]; then
  $R/node/after_run.sh $G $L > /dev/null 2>&1 || true   # RUNS row / aborted score / AUDIT_LOG / finished.txt at once
else
  echo "$(date -Is) after_run skipped for $G $L: after_run.sh or its scripts differ from HEAD, or node/ holds an untracked .py" >> $N/after_run.log
    echo "DEBT_CHECK DID NOT RUN: after_run skipped for $G $L (after_run.sh or its scripts differ from HEAD, or an untracked .py in node/) $(date -Is)" >> $N/DEBT_CHECK_FAILURES.log   # M1: never a silent skip
fi
echo "exit=$rc" > $N/$L.done
