# Closed propose_next: the ruling that blocks A1 has no job (job 20261214-000019_NONE_propose_next_ae94, HEAD 9d43102)

Unaudited. No run, no GPU. Nothing reopened.

## Why (decision value)
Next decision: whether A1 gets a stage-3 contract, or is put on hold with OH4's settle condition moved to a named place. Precision: a yes/no per remaining item. Effort: small (one theory ruling, from the written plans, no run).

## Observed
- `$SCRATCH/hn_logs/swarm/tasks/A1.json`: state PROPOSED (owner review, prompt 60), `blocked_on` = "ruling: do DERIV S2/S4 + S5COMMON cover stage 3 (theory, once fresh experts exist)", `next` = "the ruling".
- Code gives a blocked task no job: `node/swarm/pipeline.py:308` and `:589` skip it, and the no-job check at `node/swarm/runrec.py:522` excludes it.
- No A1 job is in `$SCRATCH/hn_logs/swarm/jobs.jsonl` or in any role's queue.
- The same ruling is ASSIGNMENTS E7 (`active/gates/ASSIGNMENTS.json`, open), given on 2026-12-01 to a lean administrator fork (am4). That role was removed at the cutover.
- I saw no ruling in `theory/`, `active/gates/notes/`, `active/inbox/` or `PROGRESS.md` (grep for "E7", "cover stage 3", "supersede stage 3").

## What waits on it (recorded gaps, charter §7)
- OH4 (on hold): its settle condition is to be met as an A1 stage-3 extension (`closed/INDEX.md`, OH4; `closed/FOLLOWUP_2026-12-01.md:70`).
- F19: orders 2 and 3 never moved from d_(1); `knowledge/SUMMARY.md:109` reads "COVERED: A1".
- F18/F19's undecided comparisons (ASSIGNMENTS E7).

## What the follow-up should do
Send the theory role one request: rule, item by item, whether DERIV S2/S4 + S5COMMON cover (a) OH4's settle condition (diagonal against coupled one-step, several states, both losses, 3 seeds), (b) F19's orders 2-3 and (c) F18/F19's undecided comparisons; write the ruling where the A1 record can take it, so `blocked_on` is cleared.

For R-H0c on the ruling and on any contract after it:
- Stage 3's information/operator split has run once (P2, F20; CE, 2 states, 1 seed). It did not settle OH4. A new contract does not repeat it without saying what differs.
- C10 stays closed (no certification of the exact edge of R), and P5 stays on the owner's hold (no MSE split without a why question).

## Other open item
- OH6: held on the owner's trigger. I know of no new underivable constant.
