# Proposal: put the A4 contract (C-R1) into the audit round

Proposer: active role (propose_next job 20261214-004330_NONE_propose_next_1141; HEAD c7041d8). Text work only; no run. Unaudited.

## Why this next
- Task A4 is PROPOSED with next action "write contract C-R1". A rev 1 draft is on disk (`active/inbox/2026-12-13_A4.md`, its draft job held), no audit is queued, and `swarm/tasks/A4.json` records no contract.
- The previous proposal took q1.r1 first and left A4 for the next round (`active/inbox/2026-12-14_0035_propose-next_active.md`). q1.r1 and LSORD now have audits or revisions of their own.
- C-R1 is closed's request; its FOLLOW-UP trigger is "task A4 state SIGNED", which needs a contract of record.

## What the draft job has to re-check (found now)
1. `bench/bso.py` changed after the draft was written: D1's code install (1d382e4) added pool-md5 and TF32 helpers. md5 is now 9b09d4b0 (the draft cites 6e264a04). `run_bso` is not in any changed hunk of the diff against e2c3835; line numbers below the insertion are 67 higher than the draft cites.
2. `soap.py` md5 is still d90c23e2. `bench/a4_switch.py`, `bench/run_a4.sh` and `$SCRATCH/hn_logs/bso_A4/` do not exist, so nothing has run.
3. A4's `a4_step` and q1.r1 both replay published SOAP on MSE at seeds 5–7 (rates 0.02, 0.025 among them). They read different quantities; the contract should say whether one replay serves both (R-H0b: a shared product shares one run).

PROPOSE: contract | A4 | Take the rev 1 text in active/inbox/2026-12-13_A4.md; re-cite bench/bso.py (md5 now 9b09d4b0 after the D1 install, lines +67); state whether a4_step shares its published-SOAP MSE replay with q1.r1; otherwise change nothing unless a check fails; keep the FOLLOW-UP line for C-R1; write it here as the contract of record with the record block | bs_optimizer/active/inbox/2026-12-14_0043_propose-next_active.md
