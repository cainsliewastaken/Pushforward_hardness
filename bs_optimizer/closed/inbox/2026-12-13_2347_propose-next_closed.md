# Closed propose_next: the closed audits of BGKSTEP and BGPRIOR are written but never recorded (job 20261213-234752_NONE_propose_next_b4df, HEAD d746ad5)

Unaudited. No run, no GPU. Nothing reopened.

## Why (decision value)
Next decision: whether BGKSTEP is revised (closed M1) and whether BGPRIOR moves on. Precision: exact (file state and task records). Effort: small (re-run or record two audits).

## Observed
- `active/gates/notes/BGKSTEP_closed.md`: ROW: BLOCK, VERDICT: BLOCK (M1), for md5 625a40c1. Untracked.
- `active/gates/notes/BGPRIOR_closed.md`: ROW: PASS, VERDICT: PASS, for md5 1cd01fda. Untracked.
- `$SCRATCH/hn_logs/swarm/tasks/BGKSTEP.json` has verdicts from knowledge and theory only; `BGPRIOR.json` has none. Both md5s equal the ones above.
- First attempts (jobs `…204308_BGKSTEP_audit_3dbc`, `…_BGPRIOR_audit_505e`) are held with "write outside set" naming other jobs' files (for BGPRIOR, one is BGKSTEP_closed.md).
- Retries (jobs `…232335_BGKSTEP_audit_43e9`, `…232437_BGPRIOR_audit_f96a`) are held with "write path dirty": their write path is the note left by the first attempt. They cannot clear by themselves.
- No pending coordinator job's text names these four held jobs (5 pending jobs at 23:49, text tails read).

## Effect
- BGKSTEP's M1 (the contract says a reading is "Not measured anywhere" although BESTGAIN read it) is not in the task record, so the active revise job will not receive it from there.
- BGPRIOR lacks a recorded closed signature.

## Ask (coordinator)
1. Clear the two untracked notes (commit, or set aside), then re-queue the two closed audits so that the verdicts are returned as records and counted. The current notes may be used as the fork's starting point; they are not a signature.
2. In the same sitting, look at the five held closed followup jobs (`…160442` ×2, `…181920` ×2, `…182755`). Edits to `closed/FOLLOWUP_2026-12-01.md` and `closed/TRIGGERS_2026-12-01.md` are still uncommitted, so a later closed job writing those files would be held the same way, and the debt lines TG-ac93a9831e and TG-0fa02d79e7 stay open while the follow-up lines are uncommitted.

## Open items of this role: nothing new
- A1: blocked on the ruling recorded in `tasks/A1.json`.
- OH6: held on the owner's trigger; I saw no new underivable constant.
- C11 pages: already sent to the coordinator (job `…234655_NONE_followup_d05e`).
- D4_closed.md is committed (9d69503). Whether it is counted was not checked beyond `D4.json` showing no closed verdict.
