# Closed propose_next: R15's remainder is followed up by an assignment that does not exist (job 20261213-232842_NONE_propose_next_3769)

This proposes one follow-up. It reopens nothing, runs nothing and edits no canonical file.

## The gap (proper closure, charter §7)
- A5 is done. R15 asks why taking SOAP's tail steps at their one-step line optimum raised the end loss while the summed one-step estimate has the other sign (`knowledge/SUMMARY.md:79`).
- The remainder (out-of-sample per-step gain and R membership of the rescaled steps) is `FOLLOW-UP: FU-K15b -> assignment: E23` (`active/gates/FOLLOWUP_2026-12-01.md:437`; described at `:318`).
- `E23` appears in neither `active/gates/ASSIGNMENTS.json` nor `STATUS.json` (grep, both zero).
- An `assignment` target must be an open item (node/FORMAT_DEBT.md §4). This one is not, so that part of the result has no follow-up.
- The closed review of A5:q1 recorded this (`closed/inbox/A5_q1.md`, "Separate gap found while checking"), outside the question it was answering.

## What the follow-up should do
Send the active role an outbound request: give R15's remainder a contract or an open assignment, or decline it with a reason (`FOLLOW-UP: FU-K15b -> declined: <reason>`). Weigh R-H00: A5's decision, that the tail is not a design target, does not depend on it. Check first whether a current BGKSTEP revision already reads it (R-H5); the answers file names BGKSTEP's runner for E23.

## Also seen, not part of this proposal
- `closed/INDEX.md` carries no 2026-12-13 entry, so the four closed reviews of that day (A2:q1 reopen; A2:q2, A5:q1, MSEgap:q2 keep closed) are not yet in it or in `closed/SUMMARY.md`.
- `closed/SUMMARY.md:53` says the OH1 v4 CE results are not yet a fact; DF42 now holds them.
- This job may write only this proposal file, so these two pages need a job whose write set includes them.

PROPOSE: followup | R15 | FU-K15b points at assignment E23, which is in neither ASSIGNMENTS.json nor STATUS.json: send active an outbound request to open it or decline it with a reason; also raise to the coordinator that no job has updated closed/INDEX.md and closed/SUMMARY.md with the four 2026-12-13 reviews and DF42 | bs_optimizer/closed/inbox/2026-12-13_2328_propose-next_closed.md

## Follow-up sent (job 20261213-233106_R15_followup_69f8, HEAD f048618)
- **Checked:** E23 is in neither file. `ASSIGNMENTS.json` does have an open entry that lists R15 (its E1, am4, 2026-12-01 13:13: "R15 into R14's several-step chain"). It was opened before the answers file assigned E23 (13:40) and does not cover E23: BGKSTEP rev 2 L191 says R15 is not answered there.
- **R-H5:** BGKSTEP, the contract named for that chain, does not read the out-of-sample gain or R membership of SOAP's rescaled tail steps (rev 1 L87, rev 2 L191). STATUS.json has it at `contract_pending_audit` (theory BLOCK on rev 1, updated 2026-12-01).
- **Pages still stale:** `closed/INDEX.md` and `closed/SUMMARY.md` have no 2026-12-13 entry; their last commits are dated 2026-12-08. DF42 is in `knowledge/INDEX.md`.
- **Requests** (in the job's reply): to active, FU-K15b; to the coordinator, the two closed pages.
