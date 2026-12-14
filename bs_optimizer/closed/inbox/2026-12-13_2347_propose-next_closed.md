# Closed propose_next: the closed audits of BGKSTEP and BGPRIOR are written but never recorded (job 20261213-234752_NONE_propose_next_b4df, HEAD d746ad5; follow-up job 20261213-234947_BGKSTEP_followup_9690, HEAD fb5b054)

Unaudited. No run, no GPU. Nothing reopened.

## Why (decision value)
Next decision: whether BGKSTEP and BGPRIOR get a counted closed verdict on their current contracts. Precision: exact (file state and task records). Effort: small (clear two notes, run two audits).

## Observed
- `active/gates/notes/BGKSTEP_closed.md`: ROW: BLOCK, VERDICT: BLOCK (M1). Its CONTRACT line is md5 9d097bcef0c0c8bdf825fbdb83cc1f99; the current contract is md5 625a40c1f654fcacd4c25d5a29de418f (the note says it read the diff and wrote no SIGN line). Untracked.
- `active/gates/notes/BGPRIOR_closed.md`: ROW: PASS, VERDICT: PASS. Its SIGN lines carry md5 c351f144384c761228240e249d9ce425; the current contract is md5 1cd01fda2e5217accea5b70197d8bf1a (the note says those signatures need carrying). Untracked.
- `$SCRATCH/hn_logs/swarm/tasks/BGKSTEP.json` has verdicts from knowledge and theory only (both BLOCK); `BGPRIOR.json` has none.
- First attempts (jobs `…204308_BGKSTEP_audit_3dbc`, `…_BGPRIOR_audit_505e`) are held in `queue/closed/held` with "write outside set" naming other jobs' files.
- Retries (jobs `…232335_BGKSTEP_audit_43e9`, `…232437_BGPRIOR_audit_f96a`) are held with "write path dirty": their write path is the note left by the first attempt. `swarmd.py` refuses a launch while a write path differs from HEAD and moves the job to held, so they need the notes cleared and a release.

## Effect
- The substance of BGKSTEP's M1 (DF1 and DF2 already hold readings at A2's states that the contract calls not measured; readings shared with BGPRIOR not named) is in the task record as finding knowledge.1 (must), so the revise job receives it without the closed note.
- BGKSTEP has no recorded closed verdict. Theory and knowledge block the current contract, so it will be revised; the closed verdict is needed on the revised md5, with M1 and W1 to W5 of the note checked there.
- BGPRIOR lacks a recorded closed signature.

## Follow-up (BGKSTEP, with BGPRIOR)
Sent to the coordinator as the outbound request of this job:
1. Commit (or set aside) both untracked notes, so the write paths match HEAD. Neither is a signature on the current contract.
2. BGPRIOR: release the held retry `…f96a` (it audits the current md5).
3. BGKSTEP: retire the held retry `…43e9` if the contract is revised first, and queue the closed audit on the revised md5; release it only if md5 625a40c1 is still current.
4. Retire the first attempts `…3dbc` and `…505e`.
5. In the same sitting, look at the five held closed followup jobs (`…160442` ×2, `…181920` ×2, `…182755`). Edits to `closed/FOLLOWUP_2026-12-01.md` and `closed/TRIGGERS_2026-12-01.md` are still uncommitted, so a later closed job writing those files would be held the same way, and the debt lines TG-ac93a9831e and TG-0fa02d79e7 stay open while the follow-up lines are uncommitted.

## Open items of this role: nothing new
- A1: blocked on the ruling recorded in `tasks/A1.json`.
- OH6: held on the owner's trigger; I saw no new underivable constant.
- C11 pages: already sent to the coordinator (job `…234655_NONE_followup_d05e`).
- D4_closed.md is committed (9d69503). Whether it is counted was not checked beyond `D4.json` showing no closed verdict.
