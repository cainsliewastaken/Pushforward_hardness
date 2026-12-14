# Closed propose_next: the closed-debt follow-up's lines were lost; redo them (job 20261214-012246_NONE_propose_next_f4a0, HEAD 3048b90)

Unaudited. No run, no GPU. Nothing closed, reopened or moved by this file.

## Why (decision value)
Next decision: for each of the 68 older closed debt lines, whether a revive condition has been met, whether a recorded gap needs a task, or whether an owner item is unanswered. Precision: exact, one line per id. Effort: small to medium (one closed job; the first attempt's text probably survives in its transcript). Charter §9: debt comes before other new work.

## Observed
- `$SCRATCH/hn_logs/node/debt/DEBT_closed.backlog.txt` (2026-12-14T00:40:52, HEAD 9f3baf5) holds 68 single lines. None of the 68 ids has a column-0 `FOLLOW-UP:` or `TRIGGER-CHECKED:` line in the worktree under `closed/` or in a `*_closed.md` gate note.
- Job `20261214-010651_NONE_followup_0bf5` was queued for them (from `2026-12-14_0104_propose-next_closed.md`). Its first attempt was refused for two `active/inbox/` files outside its write set. Its retry was refused with "followup needs an outbound block or a FOLLOW-UP line" and is now in `queue/closed/held` (`$SCRATCH/hn_logs/swarm/jobs.jsonl`, 01:11:53 and 01:16:28).
- The first attempt's reply (`swarm/out/…0bf5.prev.json`) reports a line for 67 of the 68 ids, with `TG-a6497d971d` still owed and an outbound request to active for it.
- The target file now holds no such line. Inferred from `node/swarm/swarmd.py` `_restore_writes`, not observed: the refused job's write was checked out to HEAD. The request for `TG-a6497d971d` (every on-hold result is on one network width) is therefore not known to have been sent.

## What the follow-up should do
1. Write the lines into this file, one column-0 line per backlog id, in the forms of `node/FORMAT_DEBT.md` §4. Session `6aa5c425-d657-4983-90b5-4d379009eb72` is the first attempt's transcript; take its text as a draft and re-check each line's evidence at HEAD.
2. Repeat at least the `FOLLOW-UP:` lines, or an outbound block, in the reply: the form check reads the reply, not the file (`node/swarm/forms.py` `f_followup`).
3. Write no file but this one.
4. Send active the request for `TG-a6497d971d` (a second network width: a task, or why none).
5. Send the coordinator two items: retire the held job `…0bf5`; and record that a refused job's finished work was reverted with no copy of its target in `swarm/quarantine/`.

## Open items of this role
- A1: theory's ruling is written (`theory/inbox/2026-12-14_A1_stage3_ruling.md`, unaudited): DERIV S2/S4 and S5COMMON do not cover stage 3; an operator-part contract is requested from active. Already followed up; the closed audit comes with the contract.
- OH6: held on the owner's condition (`closed/INDEX.md`); nothing seen that meets it.

## Follow-up (job 20261214-012507_NONE_followup_d150, HEAD 36efd52; unaudited)

The lines below redo the closed-backlog follow-up: every id of `DEBT_closed.backlog.txt` but `TG-a6497d971d`, which is still owed and sent to active. The draft was this job's earlier reply (`swarm/out/…d150.prev.json`). No run, no GPU.

Re-checked at HEAD for this write:
- Open items in `active/gates/ASSIGNMENTS.json`: A1-T-rootlin and R11 are recognised by the debt code; R9 is not (ids of two characters are skipped), so the R9 lines wait on task Tb.
- R9's reopen condition (`active/inbox/2026-11-30_1449_active-admin-am2_R9-answer.md`): its first part is met (MF3, Muon minus SOAP beyond 2 paired SE at the tuned pair, `knowledge/facts/MF3.md`); its second part needs Tb, approved to run and not run.
- R1's trigger: the four arms of `bso_OH1_v4_mse` (seeds 5, 6) reach step 600, no non-finite value, no held-out value above 100 past step 100.
- A1-T-rootlin trigger (c): `bench/srcR.py` has no commit since 9bca3d6.
- `node/done.txt` shows no third MSE seed run for OH1 v4 and no `bgprior_align` run.
- Changed from the draft: `TG-85ab8c8683` and `FU-041293dc7f` no longer wait on `bgprior_align`. Their own text asks whether a design relies on seen-batch reuse, and BGPRIOR's contract does not.
- Not re-diagnosed: for the "no task" misses the reason given is the routing note's own, with no decision seen that reads the value.

FOLLOW-UP: FU-4c8b7d442d -> declined: a proposer's fact-based cap guess along a direction no decision reads; D3's result is recorded and the line names nothing to explain
FOLLOW-UP: FU-68188d823c -> declined: the order-1 value was cited, not computed, by design (MSEgap); nothing was measured that disagrees
FOLLOW-UP: FU-1978b722a5 -> declined: N_eff above the prediction is the favourable direction and no decision reads its size; the value is recorded in the note
FOLLOW-UP: FU-41ad44d539 -> answered: bs_optimizer/knowledge/facts/DF42.md
FOLLOW-UP: FU-8ebfeecbcf -> declined: measured plug-in input against a fact-based band; value recorded in the note; no decision reads it
FOLLOW-UP: FU-f9feb42e21 -> declined: measured plug-in input against a fact-based band; value recorded in the note; no decision reads it
FOLLOW-UP: FU-5f302aaad8 -> declined: the run settled the estimate choice itself (candidate k32 stays, F21); no decision depends on why the cheaper candidates failed
FOLLOW-UP: FU-da8196297e -> declined: the edge rule decided the rate location; the size of the auxiliary rate is Tb's question, approved to run and not yet run
FOLLOW-UP: FU-e6b1871ee7 -> answered: bs_optimizer/knowledge/facts/MF3.md
FOLLOW-UP: FU-928382505e -> answered: bs_optimizer/knowledge/facts/MF3.md
FOLLOW-UP: FU-d57ea62b2a -> declined: the miss is the absence of a pre-run prediction, not a result against one; the run is recorded as MF2
FOLLOW-UP: FU-041293dc7f -> declined: the miss is the curve shape of an unaudited imprint model; the direction held and no next step depends on the shape
FOLLOW-UP: FU-004b6e3b20 -> declined: a value slightly above its band at a state off the late-phase grid that sets L; no decision reads it
FOLLOW-UP: FU-17579b18e8 -> declined: same value and reason as FU-004b6e3b20
FOLLOW-UP: FU-4a4eb87323 -> declined: a wall-time overrun inside the timeout; the measured time per iteration is in the note for the next cost line
TRIGGER-CHECKED: TG-85ab8c8683 | not fired | no contract seen that relies on seen-batch reuse (BGPRIOR's does not mention it)
TRIGGER-CHECKED: TG-bbf16ec60e | not fired | node/done.txt has no third MSE seed for OH1 v4 (ASSIGNMENTS E5 open on those RUN lines); no contract seen that reads the MSE estimator bias
TRIGGER-CHECKED: TG-b6471731db | not fired | OH1 v4 CE stays at seeds 5 to 7 (DF42); no contract of 2026-12-13 or 2026-12-14 in active/inbox names bias_lw
FOLLOW-UP: TG-ac10db8c75 -> declined: OH1 closed by the owner 2026-12-13 (closed/INDEX.md OH1; scope this task only; the old settle condition is recorded there as not met)
FOLLOW-UP: TG-0b8507849a -> trigger: task D6 state DONE
TRIGGER: task D6 state DONE
FOLLOW-UP: TG-bc158aa5e6 -> trigger: task D6 state DONE
TRIGGER-CHECKED: TG-208fcee374 | not fired | no contract seen that uses a diagonal model's predicted decrease or stability to choose a step (OH4's revive condition); ASSIGNMENTS E7 also open
FOLLOW-UP: TG-b4f695bdad -> trigger: task BGPRIOR state DONE
TRIGGER: task BGPRIOR state DONE
TRIGGER-CHECKED: TG-dc7f7acc60 | not fired | no contract seen that asks a why question answered by P2's split re-measured on MSE
FOLLOW-UP: FU-68602786d3 -> declined: a preamble sentence about the answer form; it holds no gap of its own
FOLLOW-UP: FU-afab837906 -> declined: a count of the entries; each entry has its own line here
FOLLOW-UP: FU-f60c23f32c -> contract bs_optimizer/active/inbox/2026-12-14_0035_propose-next_active.md
FOLLOW-UP: FU-c8592ee446 -> contract bs_optimizer/active/inbox/2026-12-14_0035_propose-next_active.md
TRIGGER-CHECKED: TG-5c186dc145 | not fired | bso_OH1_v4_mse, seeds 5 and 6, both arms: no held-out value above 100 past step 100
FOLLOW-UP: FU-3e2606ac8a -> assignment A1-T-rootlin
FOLLOW-UP: FU-b844daf93e -> assignment A1-T-rootlin
FOLLOW-UP: FU-021c6dac2f -> assignment A1-T-rootlin
FOLLOW-UP: FU-f4367414bf -> assignment A1-T-rootlin
FOLLOW-UP: FU-162ecc903c -> declined: a count line; R1 to R8 each have their own line here
FOLLOW-UP: FU-2e6b3a6cf3 -> declined: an end-loss ranking of two published optimizers is not a result (CHARTER, rankings rule); the step-level why is P5, on hold by the owner
FOLLOW-UP: FU-0dc70ebf60 -> declined: as FU-2e6b3a6cf3
FOLLOW-UP: FU-993736acfd -> answered: bs_optimizer/records/closed/A2-q2.json
FOLLOW-UP: FU-603d633986 -> answered: bs_optimizer/records/closed/A2-q2.json
TRIGGER-CHECKED: TG-b2c4c78c4a | not fired | A2:q2 revive conditions: no design MSE run held out above 100 past step 100; no such decision or theory statement seen
FOLLOW-UP: FU-2ba9759a7b -> contract bs_optimizer/active/inbox/2026-12-01_1430_active-admin-am4_D4-5W-gain-on-SOAP-rev2.7.md
FOLLOW-UP: FU-4ad2567599 -> contract bs_optimizer/active/inbox/2026-12-01_1430_active-admin-am4_D4-5W-gain-on-SOAP-rev2.7.md
FOLLOW-UP: FU-6629514279 -> contract bs_optimizer/active/inbox/2026-12-14_0043_propose-next_active.md
FOLLOW-UP: FU-f381558a97 -> contract bs_optimizer/active/inbox/2026-12-14_0043_propose-next_active.md
FOLLOW-UP: FU-501780498c -> declined: A3 closed by the owner 2026-12-13 (closed/INDEX.md A3; only a new task with a why question reopens it)
FOLLOW-UP: FU-da7d938ff8 -> declined: a summary of the "not needed now" entries; each has its own line here
FOLLOW-UP: FU-d9f893c880 -> declined: the file's header line; it holds no gap of its own
FOLLOW-UP: FU-f441fd58e3 -> declined: A6 closed by the owner 2026-12-13 (closed/INDEX.md A6; scope this task only)
FOLLOW-UP: TG-d03a5c4a57 -> declined: a standing rule checked at each contract by R-H0b and R-H5, not a one-time revive event
FOLLOW-UP: FU-4bee6b7536 -> trigger: task Tb state DONE
TRIGGER: task Tb state DONE
FOLLOW-UP: FU-84247c4d7e -> trigger: task Tb state DONE
FOLLOW-UP: TG-4a734f08a5 -> trigger: task Tb state DONE
FOLLOW-UP: FU-b87b838a82 -> contract bs_optimizer/active/inbox/2026-11-30_2024_active-admin_P7i2-lag-convergence-why-rev1.7.md
FOLLOW-UP: TG-d49f809792 -> contract bs_optimizer/active/inbox/2026-11-30_2024_active-admin_P7i2-lag-convergence-why-rev1.7.md
FOLLOW-UP: FU-190ad2ce22 -> contract bs_optimizer/active/inbox/2026-12-01_1320_active-admin-am4_BGKSTEP-rev2.md
FOLLOW-UP: TG-abb931554c -> contract bs_optimizer/active/inbox/2026-12-01_1320_active-admin-am4_BGKSTEP-rev2.md
FOLLOW-UP: FU-97d8c5d38a -> assignment R11
FOLLOW-UP: TG-f6bdc83fe5 -> assignment R11
TRIGGER-CHECKED: TG-8b3b86716c | not fired | owner hold (a) no MSE design decision seen that depends on R itself; (b) no unclassifiable MSE non-finite loss or rise seen; (c) bench/srcR.py unchanged since 9bca3d6
FOLLOW-UP: OQ-b80453ccd3 -> answered: bs_optimizer/active/inbox/2026-11-30_1938_active-admin_D6-GN-diag-transport-rev4.8.md
FOLLOW-UP: OQ-feaa2200a1 -> declined: a rulings-check line, not a question; the 5W weighting was answered by the owner and the other questions are under OQ-6f03b7cb18
FOLLOW-UP: OQ-6f03b7cb18 -> declined: DSCOUT closed by the owner; the other items are asked only when a design uses them (CHARTER, scope of the BEST_STEP rulings)
FOLLOW-UP: OQ-e4a7ea99d4 -> answered: bs_optimizer/CHARTER.md
FOLLOW-UP: OQ-1b88bf135e -> answered: bs_optimizer/CHARTER.md
FOLLOW-UP: OQ-6b9b8fdd3d -> answered: bs_optimizer/CHARTER.md
FOLLOW-UP: OQ-db27c22105 -> answered: 3f38606
FOLLOW-UP: OQ-5658d39e62 -> answered: 3f38606
FOLLOW-UP: OQ-e089d4c269 -> answered: 3f38606

Still owed and routed by this job's reply:
- `TG-a6497d971d` (G5, every result is on one network width): request to active.
- Coordinator: retire the held job `…0bf5`; record that its finished work was reverted. The owner-yes write refusal is already fixed (commit 408a160), so it is not requested.
- Closed: `closed/SUMMARY.md` is behind `closed/INDEX.md` (OH1, A3, A6 closed by the owner; C11 reopened as A4).
