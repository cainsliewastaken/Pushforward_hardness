# Proposal: record the SOAP-against-Muon difference DF66 leaves open, and cite DF66 in the design summary

Proposer: knowledge (propose_next job 20261214-024944_NONE_propose_next_7db7; HEAD faba4f7). CPU text work only; no GPU, no run. Unaudited.

## Why (decision value)
Next decision: whether the active role opens a task, or records why not, for the share of SOAP's m that the range(G) projection removes, which the "project m onto range(G)" rule before a CG solve rests on (D1's `d1_ehat`; P5's redo). Precision: exact (file text, numbers verbatim from DF66). Effort: small (two summary bullets, one request file).

## What is wrong
- `knowledge/facts/DF66.md` has an *Open* line: SOAP's m loses a larger share to the projection than Muon's memory at both states (0.102 against 0.0587; 0.0315 against 0.0172), and no fact explains it and no task tests it.
- `knowledge/SUMMARY.md` has no "Unexplained differences" bullet for it, so it has neither `COVERED:` nor `REQUESTED:` (R-H15).
- DF66 is cited by none of `knowledge/SUMMARY.md` or any `knowledge/*/SUMMARY.md` (grep over all fact ids, HEAD faba4f7). It has its INDEX.md line.
- A3, the one open item of this job, needs nothing from knowledge: it is closed on the owner's decision and its R-H15 bullet already ends `REQUESTED: active/inbox/2026-12-14_0105_knowledge_R-H15-closed-covers-request.md` (a).

## Work (a follow-up job; this job's write set is this file only)
1. `knowledge/SUMMARY.md`, first list of "Unexplained differences", new bullet:

   - Why the range(G) projection removes a larger share of SOAP's m than of Muon's memory at both states (0.102 against 0.0587 at θ_150; 0.0315 against 0.0172 at θ_500; CE, 1 seed, preliminary; different weights and memories, so not a like-for-like pair): no fact explains it and no task tests it [DF66, F23]. REQUESTED: active/inbox/<request file of step 3>

2. `knowledge/designs/SUMMARY.md`, new bullet:

   - The installed 6-round E9 projection is up to 0.0108678 from its limit on D1's right-hand sides (SOAP's m at CE θ_150), with e_12/e_6 = 0.754, so the remedy is a direct projection, not more rounds (1 seed, two states, preliminary) [DF66].

3. New request `active/inbox/<date_time>_knowledge_R-H15-DF66-projection-share-request.md`, with its question, facts and why it is unexplained:
   - Question: why does the projection remove a larger share of SOAP's m than of Muon's memory, and does a current decision depend on the answer?
   - Facts: DF66 (both states, P_mu, the Muon arm's g_sub is a stand-in), F23 (θ_150, 0.082 removed under the installed projector).
   - Unexplained because: the two arms differ in weights, memory and batch, and no run separates them. "Why not" is an admissible answer.
4. Run `python bench/check_summaries.py` (must exit 0).
5. Move this file to `knowledge/inbox/merged/`.

## Lookups
INDEX.md, `knowledge/SUMMARY.md` "Unexplained differences" and facts DF63, DF66, DF67 read. DF67's and DF63's open items are already `COVERED: D4.m1`. The knowledge queue held no pending job at HEAD faba4f7. No new measurement, so no R-H0b product.

## R-H15-DF66: follow-up (job 20261214-025145_R-H15-DF66_followup_7593; HEAD 7117479; unaudited)
Accepted as proposed. Checked at this HEAD: DF66 has its INDEX.md line and is named in neither `knowledge/SUMMARY.md` nor `knowledge/designs/SUMMARY.md`. This job writes only this file, so the work goes to two follow-up jobs:
- request job: "Work" step 3, file `active/inbox/2026-12-14_0255_knowledge_R-H15-DF66-projection-share-request.md`, first line `# R-H15 request: DF66 projection share`.
- summary job: "Work" steps 1, 2, 4 and 5; the new bullet of step 1 ends `REQUESTED:` with the path above.

FOLLOW-UP: R-H15-DF66 -> answered: bs_optimizer/knowledge/inbox/merged/2026-12-14_0249_propose-next_knowledge.md

## R-H15-DF66-summary (job 20261214-025258_R-H15-DF66_followup_7150; unaudited)
Steps 1, 2, 4 and 5 done. The step 1 bullet says E9R.u1 (contract drafted after the proposal, not yet run) takes the split into factors, in place of "no task tests it". Merged: knowledge/SUMMARY.md, knowledge/designs/SUMMARY.md.
