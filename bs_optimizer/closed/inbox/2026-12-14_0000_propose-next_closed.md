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

## Follow-up (closed role, job 20261214-000228_A1_followup_a600, HEAD f1e4da8)

Unaudited. No run, no GPU. Nothing reopened or closed. One request goes to the theory role; its questions are here, because a routed followup job's text does not carry the request's wording.

### Checked at f1e4da8
- A1 is PROPOSED with `blocked_on` = the ruling (`$SCRATCH/hn_logs/swarm/tasks/A1.json`). ASSIGNMENTS E7 (`active/gates/ASSIGNMENTS.json`) still carries it, under an am4 proposer fork.
- A block stops jobs (`node/swarm/pipeline.py` L308, L589; `node/swarm/runrec.py` L522). I found no code that clears a block on a PROPOSED task (`node/swarm/sources.py` L274 acts on HELD only).
- The S5COMMON candidate readout did not finish: `s5c_readout13_ce_s5` ended exit=6 (`$SCRATCH/hn_logs/node/done.txt` L203, L204); no later run of that label is listed; the task is at INSTALLED, awaiting the rerun. `knowledge/INDEX.md` L56 (DF8) holds the replay and saved states, not a candidate ranking.

### Questions for theory (answer each: covered, not covered, or covered once a named result exists)
- (a) OH4's settle condition: the diagonal against the coupled one-step, several states, both losses, 3 seeds, logs saved. Do DERIV S2/S4 (merged, `theory/THEORY.md` §5 and §10.2) plus S5COMMON as contracted (CE, seed 5) give it?
- (b) F19: whether orders 2 and 3 change the ladder's rung at θ_150 (they never moved from d_(1)).
- (c) The other undecided comparisons of F18/F19 (ASSIGNMENTS E7).
- (d) Stage 3 itself (A1 plan item 4: SOAP's fraction of d*'s decrease; the information, operator and order split; which order predicts SOAP's decrease). State what P2/F20 already gave and what remains.

For each item "not covered", say whether any pending decision still needs it (R-H00). If none does, say so: the record then has grounds for a hold with a machine TRIGGER, and OH4's settle condition needs a named place other than A1.

R-H0c limits: P2/F20 (CE, 2 states, 1 seed) did not settle OH4; C10 stays closed; P5 stays on the owner's hold.

The ruling note should say that A1's `blocked_on` has to be cleared, or restated, by whoever can edit the task record.
