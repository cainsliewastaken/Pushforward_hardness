# Closed propose_next: the OH2 and OH3 lines say task D6 asks their open question; D6's contract says it does not (job 20261214-041515_NONE_propose_next_3b14, HEAD 8136e83)

Unaudited. No run, no GPU. Nothing closed, reopened or moved by this file.

## Why (decision value)
Next decision: what happens to OH2 and OH3 when D6 reaches DONE (task state CODE_PASS now), and every R-H0c check on a proposed transport design before then. Without the correction, D6 finishing reads as settling them. Precision: exact, one line per item. Effort: small (one closed job, two files, no run).

## The gap (charter §8: what would settle a held item is stated correctly)
- `closed/INDEX.md` L17 (OH2): "Task D6 reaches DONE (record hold: the open part, the coupled stability prediction at 3 seeds, is D6's question)". L18 (OH3): "the transport half, as OH2". `closed/SUMMARY.md` L63 says the same. The task records' hold `why` carries this wording (accepted by the owner, prompt 64).
- D6 rev 4.6 (`active/inbox/2026-11-30_1744_active-admin_D6-GN-diag-transport-rev4.6.md`, R-H0c): "it does not settle OH2/OH3 (no 3-seed training run)". Rev 4.8 (`…_1938_…-rev4.8.md` L16, L49): "OH2/OH3 stay on hold"; 1 seed, 2 states, CE only, one step, MSE leg on hold.
- `active/gates/notes/DSCOUT_closed.md` W2: a one-step D6 does not settle OH2/OH3.
- So D6 covers a frozen-model stability guard and a one-step gain at fixed states. The settle condition (`active/ON_HOLD_2026-11-28.md` #oh2: a stability prediction from the coupled picture, tested at 3 seeds) has no contract that I found.

## Proposed work (one closed job)
Keep both holds and their owner-accepted trigger. Correct only what the trigger is said to deliver.

1. `closed/INDEX.md`, OH2 revive cell:
   "Task D6 reaches DONE: this brings the item back for review and does not settle it. D6 is one step at fixed states (CE, one seed, two states) with a frozen-model stability guard; its contract says it does not settle OH2/OH3. Still missing: the coupled stability prediction tested in training at 3 seeds, on published SOAP with the bug fixed. When D6 is DONE, active writes that test's contract (using D6's result) or declines with a reason and names a new trigger."
2. `closed/INDEX.md`, OH3 revive cell: "As OH2 for the transport half. The measured-gain half is sent to BGPRIOR (`active/ON_HOLD_2026-11-28.md` #oh3)".
3. `closed/SUMMARY.md` OH2 bullet:
   "- **OH2 (was C2), transport on SOAP's averaged gradient:** the bug fix and published SOAP are already met; missing is the coupled stability prediction tested at 3 seeds. Task D6 (one step, one seed) does not supply it, and its completion only brings the item back for review [OH2]."
   Then run `bench/check_summaries.py`.
4. Read D6's task state first. If it is DONE, send active the outbound request for the contract or the decline.

## Open items of this role: nothing new
- A1: running; I found no new fact from it for this role.
- OH6: on hold; I found no result that meets the owner's trigger.

## Not proposed
- No new transport run now: the test should use D6's result, and D6 has not run.
