# propose_next (active): two active-role items cannot advance (HEAD d632644)

No new experiment is proposed. Two written contracts are stuck before their audits can finish; both block work already ordered.

## 1. S5COMMON: stale blocked_on stops the audits of rev 1.5
- Contract: bs_optimizer/active/inbox/2026-12-14_0219_propose-next_active.md (md5 d5fd9c9c). Task state DRAFTED.
- The task record still reads blocked_on = "install TF32POOL fix (code review passed 2026-12-01, not installed)".
- The fix is installed: commit a6e4444 (bench/run_s5c.sh, bench/s5c_readout.py).
- node/swarm/pipeline.py skips any task with a non-empty blocked_on (rows(), line 308; run_rows() likewise), so no audit job is created. None was queued or running for S5COMMON when checked.
- DERIV waits on this readout (S5), and D6 is queued behind it.
- Needed: the code role or coordinator clears blocked_on (task records are written by code only). The audits should then dispatch on the current md5.

## 2. CAPEST: the revision its audits require is rejected by the validator
- Contract: bs_optimizer/active/inbox/2026-12-14_0047_propose-next_active.md (md5 8182c532). Task state AUDITED with BLOCK.
- The audit musts drop the CAPEST_split run (a repeat of saved data) and state the decision from the saved rows.
- The revise job 20261214-010607_CAPEST_revise_fa72 is held: "an experiment contract lists at least one run spec" (node/swarm/pipeline.py validate(), lines 111-112). Its edits were reverted (alarms.log 01:20:14; copies in quarantine/).
- The held job keeps its source key, so no second revise is issued.
- Needed: the code role either sets the task kind to a non-experiment kind or lets validate() accept a no-run decision contract, then reruns the revise.

## Follow-up of item 1 (job 20261214-024409_S5COMMON_followup_c9af, HEAD 4db5e15)
- Checked: SW/tasks/S5COMMON.json is DRAFTED on md5 d5fd9c9c, with no verdicts and the old blocked_on entry.
- In node/swarm, blocked_on is emptied only when a new task is made (runrec.py) or a held task's trigger fires (sources.py); neither applies. Request sent to the coordinator.

FOLLOW-UP: S5COMMON -> contract active/inbox/2026-12-14_0219_propose-next_active.md

## Follow-up of item 2 (job 20261214-024409_CAPEST_followup_f6a5, HEAD 4db5e15)
- Checked: SW/tasks/CAPEST.json is AUDITED with BLOCK on md5 8182c532; CAPEST_revise_fa72 is in queue/active/held.
- A release alone does not pass. The coordinator released it with run-spec guidance; the fork again returned `runs: []`, as the musts require (drop CAPEST_split), and was refused. Its contract edit is not in the tree (the file is unchanged in git).
- node/swarm/pipeline.py needs three changes for a no-run decision contract: validate() (L111) accepts empty runs when the record says no run is needed; rows() (L315) does not then ask for run specs; a signed task with an empty plan reaches DONE (now only run events reach it, node/swarm/tasks.py). The empty list then replaces the old plan and run_specs (L176), so CAPEST_split does not launch.
- The held job's `fields.retry` asks for a run spec; it has to be cleared at the rerun.

FOLLOW-UP: CAPEST -> request to code (no-run contracts), then the coordinator releases CAPEST_revise_fa72
