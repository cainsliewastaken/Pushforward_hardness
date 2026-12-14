# Closed propose_next: C11 still reads "owner question pending" after the owner opened A4 (job 20261213-234310_NONE_propose_next_ccbd, HEAD 9a8a200)

This proposes one follow-up. It reopens nothing, runs nothing and edits no canonical file.

## The gap (charter §7: the index line is edited with any change of state)
- The owner opened A4 on 2026-12-13 (prompt 60). Records: `$SCRATCH/hn_logs/swarm/tasks/A4.json` (`reviewed.owner_prompt` 60, state PROPOSED); contract draft `active/inbox/2026-12-13_A4.md`.
- `closed/INDEX.md:15` still reads "reopened; owner question pending" and "Never run, no fact ... follow-up request C-R1 to active".
- `closed/SUMMARY.md` L5, L10 and L16-L18 and `closed/README.md` L90-L96 still put the owner question as open.
- This matters because INDEX.md is read whole at every R-H0c check, including the one on the A4 contract.

## Not covered by the request already queued
The coordinator job `20261213-233252_NONE_followup_9e5d` (item `closed-pages-2026-12-13`) asks for a closed job for the four 2026-12-13 reviews and the DF42 line. Its quoted text, as far as read, does not name C11.

## What the follow-up should do
Ask the coordinator to include C11 in that same closed job (not a second job):
- INDEX.md C11 line: state "revived: active/ task A4 (owner, prompt 60)", record column `closed/README.md#c11`.
- SUMMARY.md and README.md C11: the owner question is answered; nothing about A4 is closed; no result yet.

## Also checked, nothing to propose
Theorems 4.11-4.14 (merged into `theory/THEORY.md` since d5d361b) meet no hold condition. They are one-step statements about Φ_1 for a gain per tensor. They give no account of why OH5's measured gain lowers the loss on the bench, no coupled stability prediction for OH2/OH3, and no underivable constant for OH6's trigger.

## Follow-up (job 20261213-234514_A4_followup_a218, HEAD 0effdd3)
Checked: `tasks/A4.json` reads PROPOSED with `reviewed.owner_prompt` 60; job `…233252_NONE_followup_9e5d` is still pending and its full quoted text does not name C11.
Sent to the coordinator (in the job reply): add C11 to the closed job asked for by `closed-pages-2026-12-13`, with C11 in the three pages reading as follows.
- State: reopened; opened by the owner 2026-12-13 (prompt 60) as task A4; contract drafted (`active/inbox/2026-12-13_A4.md`), task state PROPOSED; never run, no fact. The owner question is answered. Nothing about A4 is closed.
- C6, and OH1–OH5, are unchanged.
