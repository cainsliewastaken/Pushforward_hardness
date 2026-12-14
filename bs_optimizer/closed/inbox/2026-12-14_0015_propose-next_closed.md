# Closed propose_next: put the owner's 2026-12-13 closures and hold triggers into closed/INDEX.md (job 20261214-001509_NONE_propose_next_0598, HEAD 0902e38)

Unaudited. No run, no GPU. Nothing reopened or closed by this file.

## Why (decision value)
Next decision: every R-H0c check, which reads `closed/INDEX.md` whole, on whether a proposed task is blocked by a hold or a closure. Precision: exact (task records against index lines). Effort: small (one file, no run).

## The gap (checked at 0902e38)
- `$SCRATCH/hn_logs/swarm/tasks/`: OH1, A3, A6 are CLOSED (owner prompt 64, "Yes, accept all 12"); DSCOUT, G1, G2 are CLOSED (owner prompt 66, "Sure, sounds good").
- `closed/INDEX.md` L16, L24, L25 still read "on hold" for OH1, A3, A6, and it has no DSCOUT line.

## Why it is not queued
`2026-12-14_0005_propose-next_closed.md` reported this. Its job (`20261214-000513_NONE_propose_next_9774`) is held as bad_form for a write to another job's file (`jobs.jsonl`), so its request to the coordinator was never queued. `release_held_dirty` (`node/swarm/swarmd.py` L258) releases only "write path dirty" holds. No open coordinator job names A3, A6 or DSCOUT.

## The follow-up (a closed job writing closed/INDEX.md only)
1. OH1, A3, A6: state closed, recorded on the owner's decision with the quote and the reason in each task record; scope is that task only, not a research avenue.
2. OH1's line keeps what its old settle condition has not had: the charter stage-3 placement against the best step, and accuracy per flop at 3 seeds on both losses.
3. DSCOUT: one closed line. G1, G2: swarm machinery; one shared line saying so.
4. Revive column of OH2, OH3, OH5, OH1v5, P7 and A1-T-rootlin: the hold condition in the task record. OH4's line is already restated (0902e38); its record trigger is in the code role's A1-hold request.

`closed/SUMMARY.md` and the C11 line are left to the closed job already asked for (`closed-pages-2026-12-13`, C11 follow-up). Held job 9774 is superseded by this one.

## Follow-up (job 20261214-001730_NONE_followup_f018, HEAD 5cd2119)
The edit is queued from this proposal's request as job `20261214-001730_OH1_followup_b200` (writes `closed/INDEX.md` only; running when this line was written). No second edit is made here. Checked: the task records agree with items 1–4 above on each state and hold. `closed/INDEX.md` is unchanged at this HEAD, so the gap stays open until that job's commit.

FOLLOW-UP: NONE -> declined: no separate action; the index edit is job 20261214-001730_OH1_followup_b200
