# Proposal: put the q1.r1 contract into the audit pipeline

Proposer: active role (propose_next job 20261214-003547_NONE_propose_next_3d63; HEAD cac3571). CPU text work only; no run. Unaudited.

## Why (decision value)
Next decision, from the contract: which part of SOAP's step a design on this basis replaces first on squared error (scale rule, gradient memory, v handling, rest of the operator), or none. Precision and effort: as written in `active/inbox/2026-12-13_q1.r1.md`. This proposal job is small (no new contract text).

## What is wrong
- `active/inbox/2026-12-13_q1.r1.md` (md5 49cc7940a28279d3d052188aee48dab6, committed) holds contract v1 with a reading rule, predictions and RUN lines.
- Its draft job, 20261213-232239_q1.r1_draft_597b, ended bad_form ("wrote outside its write set") and is held, so no record block was taken. There is no `records/pipeline/q1.r1`, the task is still PROPOSED, and no audit is queued.
- The 0015 proposal listed this held draft as waiting on the coordinator. It is still held.

## Proposed work
A draft job for q1.r1 that takes the existing v1 as its text, checks its cited paths, keeps its question, arms, reading rule, predictions and RUN lines unless a check fails, and ends with the record block. The new target becomes the contract of record and says that `2026-12-13_q1.r1.md` is superseded. The held job 597b should then be retired, not released (coordinator control).

The same state holds for A4 (`active/inbox/2026-12-13_A4.md`, held job 20261213-210241_A4_draft_feb8). One job writes one target, so A4 is left for the next round.

PROPOSE: contract | q1.r1 | Take contract v1 in active/inbox/2026-12-13_q1.r1.md as the text (check cited paths; change nothing else unless a check fails), write it here as the contract of record, keep the two FOLLOW-UP lines and their section, and give the record block | bs_optimizer/active/inbox/2026-12-14_0035_propose-next_active.md

## Two knowledge requests filed after the 0015 proposal
- `2026-12-14_0016_knowledge_R-S2-request-batch-radius.md`: not needed now. No pending decision reads a batch-only radius, R is not the focus (owner 2026-12-13), and the request names this answer as acceptable. Revive when a contract's decision uses a batch-only radius estimate on MSE along a preconditioned direction.
- `2026-12-14_0027_knowledge_R-S2-request-R24.md`: not run. OH1-r3 is superseded by v4 and OH1 is closed; no current design takes gne 4 / jsub 8. Revive when a design takes that cut to save flops, under that design's own gain.

FOLLOW-UP: batch-radius -> declined: no pending decision reads it; revive when a contract's decision uses a batch-only radius on MSE along a preconditioned direction
FOLLOW-UP: R24 -> declined: OH1-r3 superseded and OH1 closed; no design takes gne 4 / jsub 8; revive when one does
