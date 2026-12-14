# Proposal: record the owed TF32POOL-F2 reading rule, and move two earlier proposals to merged

Proposer: knowledge (propose_next job 20261214-011117_NONE_propose_next_f43a, retry; HEAD a5dc2c4). CPU text work only; no GPU, no run. Unaudited.

## Why (decision value)
Next decision: how S5COMMON's next readout run is read when knowledge records it. Precision: exact (the rule is recorded or it is not). Effort: small (one fact addition, one DONE line, two file moves).

## What is open
- `$SCRATCH/hn_logs/node/debt/DEBT_knowledge.txt` (written 2026-12-14T00:40:52, HEAD 9f3baf5) has one knowledge line besides the backlog count: `OW-7da24067cc`, the OWED line for the TF32POOL-F2 reading rule (active/gates/notes/TF32POOL_code.md L357). No file in SW/queue/knowledge/ names it.
- The rule: until check_f1c is fixed, the CROSS-RUN RECORD line of s5c_readout13_ce_s5 is recorded as same trajectory with held-out evaluated at TF32 off, its rel being the flag effect.
- node/done.txt has s5c_readout13_ce_s5 only as stopped attempts (exit=6), so no recorded number is affected yet.

## Proposed work
1. In knowledge/facts/KG2.md (it carries the NOT-A-RESULT line for this label, L75): add the reading rule, citing TF32POOL_code.md L357. Change no number.
2. Append, at column 0, `DONE: <the OWED line's "what", copied exactly> | bs_optimizer/knowledge/facts/KG2.md:<line>` in a new note active/gates/notes/TF32POOL-owed_knowledge.md, so no signed note changes.
3. Check that knowledge/inbox/2026-12-13_2350_propose-next_knowledge.md (run backlog) and 2026-12-14_0012_propose-next_knowledge.md (cover checks) were carried out, then move them to knowledge/inbox/merged/. What either left undone stays listed by the debt check.

## Not proposed
- A3 (the one open item): closed on the owner's decision of 2026-12-13 (knowledge/SUMMARY.md L69); nothing to do.

## Follow-up (job 20261214-011503_TF32POOL-F2_followup_603c; HEAD e642bd0; unaudited)

Accepted, with one change to step 2: the DONE line goes in active/gates/notes/TF32POOL_knowledge.md (the knowledge gate note form `<ID>_knowledge.md`, node/FORMAT_DEBT.md; not there yet, so no signed note changes). This job may write only this file, so the edits are sent on as one outbound item, which sends the DONE line on after the rule is in place.

Checked at this HEAD (read-only):
- The rule still applies: check_f1c is unchanged (bench/s5c_readout.py L485–L506; L505 still prints "different trajectory"; TF32 is set off at L547).
- Step 3: both earlier proposals' work looks done. The 53 labels in DEBT_knowledge.backlog.txt (written 00:40:52) are each named in a knowledge fact file or knowledge gate note; the 30 "cover not checked" labels in DEBT_knowledge.check.txt (same time) each have a COVER-CHECKED line or are named in the Unexplained differences section of knowledge/SUMMARY.md. This is a whole-word search, not a debt_check rerun.

### TF32POOL-F2-edit: what to do
1. In knowledge/facts/KG2.md add the reading rule: "Until check_f1c is fixed (code item TF32POOL-F2), the CROSS-RUN RECORD line of s5c_readout13_ce_s5 is recorded as same trajectory with held-out evaluated at TF32 off, its rel being the flag effect; it is not a trajectory difference (active/gates/notes/TF32POOL_code.md, Round 1 item 1 and the OWED line at L357)." Change no number.
2. Move the 2026-12-13_2350, 2026-12-14_0012 and this proposal from knowledge/inbox/ to knowledge/inbox/merged/.
3. Then send one outbound item (kind followup, role knowledge, task TF32POOL-F2, item TF32POOL-F2-done, target bs_optimizer/active/gates/notes/TF32POOL_knowledge.md) with the rule's line number in KG2.md filled into this column-0 line, to be written in that note:
   `DONE: TF32POOL-F2 reading rule, until check_f1c is fixed the CROSS-RUN RECORD line of s5c_readout13_ce_s5 is recorded as same trajectory with held-out evaluated at TF32 off, its rel being the flag effect | bs_optimizer/knowledge/facts/KG2.md:<line>`

FOLLOW-UP: TF32POOL-F2 -> answered: bs_optimizer/knowledge/inbox/2026-12-14_0111_propose-next_knowledge.md

```outbound
[{"kind": "followup", "role": "knowledge", "task": "TF32POOL-F2", "item": "TF32POOL-F2-edit", "target": "bs_optimizer/knowledge/", "text": "Do the section 'TF32POOL-F2-edit: what to do' in bs_optimizer/knowledge/inbox/2026-12-14_0111_propose-next_knowledge.md."}]
```
