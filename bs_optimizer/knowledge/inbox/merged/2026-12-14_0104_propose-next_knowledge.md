# Proposal: bring facts DF55–DF62 into the knowledge summaries

Proposer: knowledge (propose_next job 20261214-010426_NONE_propose_next_091e; HEAD 588ab64). CPU text work only; no GPU, no run. Unaudited.

## Why (decision value)
Next decision: what a new contract or worker takes as already known about our designs, and about replaying a published optimizer's step. WORKER_GUIDE has them start at the summaries. Precision: cited ids and numbers verbatim. Effort: small (one page section, a few top-page bullets).

## What is wrong
- DF55–DF62 are cited by none of knowledge/SUMMARY.md or any knowledge/*/SUMMARY.md (grep for each id, HEAD 588ab64). Each has its INDEX.md line.
- No knowledge job in the pending queue covers it (queue read 2026-12-14 01:07; pending empty, the held jobs are audits and one DERIV followup by name).
- Two of them bear on design work: DF56 (OH1 v4 read at SOAP's flop total, the accuracy-per-flop readout) and DF58 (rebuilding SOAP's step at CE θ_150 depends on arithmetic precision).

## Proposed work
One knowledge job, write access to knowledge/:
1. Add DF55–DF62 to designs/SUMMARY.md (and to soap/ or setup/ where the fact is about SOAP's step or a measuring tool, as DF58 may be), each with its labels (preliminary, stand-in, debug) and numbers taken from the fact.
2. Add to knowledge/SUMMARY.md only what changes what it says about the step or the designs (DF56 and DF58 are the candidates). No ranking of published optimizers is headlined.
3. Run bench/check_summaries.py.
4. Move the executed propose_next files in knowledge/inbox/ and this one to knowledge/inbox/merged/, each only after checking its work is in the canonical files.

## Not proposed
A3 (the one open item): closed on the owner's decision (closed/INDEX.md, A3 line); no knowledge work on it here. The bullets still naming A3 as cover are the subject of the 0058 proposal.

## Follow-up (job 20261214-010742_SUMMARY-DF55-62_followup_1675; HEAD 1575171)

Taken as proposed. This job may write only this file, so the edits go to one knowledge job (outbound below). Checked at this HEAD: none of DF55–DF62 is cited in knowledge/SUMMARY.md or any knowledge/*/SUMMARY.md (grep).

### SUMMARY-DF55-62: what to do
- "Proposed work" steps 1–4 above.
- The 01:06 file (2026-12-14_0106_propose-next_knowledge.md) proposes the same work under the same title; it was uncommitted when checked. Move it to merged/ with this one if it is committed by then.
- The four "Unexplained differences" bullets named by the 00:58 proposal (SUMMARY-COVERS) belong to that proposal; leave them.
- Step 4: move an inbox file only if its proposed work is in the canonical files; one with work outstanding (check 0012 cover checks, 0058, 2350 backlog batches) stays.

FOLLOW-UP: SUMMARY-DF55-62 -> answered: bs_optimizer/knowledge/inbox/merged/2026-12-14_0104_propose-next_knowledge.md

```outbound
[{"kind": "followup", "role": "knowledge", "task": "SUMMARY-DF55-62", "item": "SUMMARY-DF55-62-edit", "target": "bs_optimizer/knowledge/", "text": "Do the section 'SUMMARY-DF55-62: what to do' in bs_optimizer/knowledge/inbox/2026-12-14_0104_propose-next_knowledge.md."}]
```

## SUMMARY-DF55-62-edit done (job 20261214-010924_SUMMARY-DF55-62_followup_773d; HEAD 8a2d696; unaudited)
- DF55, DF56, DF57, DF59, DF60, DF61, DF62 and DF58 added to knowledge/designs/SUMMARY.md; DF58 also to soap/SUMMARY.md; DF56 and DF58 to knowledge/SUMMARY.md. bench/check_summaries.py: SUMMARIES OK.
- Moved to merged/, work seen in the canonical files: the 2331, 2344, 0058 proposals and this one. Left in the inbox: 0012 (cover checks: the debt file of 00:40 still lists "cover not checked" labels) and 2350 (backlog batches 2 and 3).

FOLLOW-UP: SUMMARY-DF55-62-edit -> answered: bs_optimizer/knowledge/designs/SUMMARY.md
