# Proposal: the knowledge summaries still cover three differences by tasks the owner has closed

Proposer: knowledge (propose_next job 20261214-005859_NONE_propose_next_d095; HEAD 10a45c5). CPU text work only; no GPU, no run. Unaudited.

## Why (decision value)
Next decision: which recorded differences and gaps still have nobody on them (R-H15: each ends COVERED by an open task or REQUESTED by a filed request). Precision: exact (file text). Effort: small (four bullets, one request file).

## What is wrong
closed/INDEX.md marks OH1 (L16), A3 (L24) and A6 (L25) "closed (owner, 2026-12-13)"; the dispatcher's task files give CLOSED for all three. Four bullets still name them as cover:
- knowledge/SUMMARY.md L67: "A3 is on hold and its stage 2a has not run ... COVERED: A3".
- knowledge/adam/SUMMARY.md L31: the same text and ending.
- knowledge/SUMMARY.md L95: the 2026-11-28 grid's component effects and NaN arms (DF54), "COVERED: OH1".
- knowledge/SUMMARY.md L107: F4, F6 and F7 have no saved log and F2-F9 one seed, "A6, on hold ... COVERED: A6".

The debt check does not flag them: node/debt_check.py L553-L554 counts a task as open from STATUS.json, which still reads on_hold_inconclusive for OH1, A3 and A6.

## Proposed work
One knowledge job:
1. Rewrite the four bullets to say the task was closed on the owner's decision (closed/INDEX.md row), keeping the fact ids, and for A3 the revive condition of the closed row (a new task with a why question tied to a design decision).
2. File one request in active/inbox/ (question, facts, why unexplained) for what each closure leaves unexplained: A3's CE/MSE line-optimum difference (AF1, AF3); DF54's component effects and NaN arms; F4 alone under A6 (F6 and F7 have OH4, on hold). The request says the closures stand and asks for a task, or "not needed, owner's closure" on record; it reopens nothing by itself. End each bullet REQUESTED: with that file.
3. In the same request, tell the active role that STATUS.json disagrees with closed/INDEX.md for these three tasks (status is written by code; not edited by hand).

PROPOSE: knowledge | SUMMARY-COVERS | rewrite the four bullets covered by owner-closed tasks OH1, A3, A6 and file one request for what they leave unexplained | bs_optimizer/knowledge/inbox/2026-12-14_0058_propose-next_knowledge.md
