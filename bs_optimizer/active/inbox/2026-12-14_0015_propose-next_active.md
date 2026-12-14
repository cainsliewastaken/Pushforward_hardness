# Proposal: answer the test requests to the active role that have no FOLLOW-UP line

Proposer: active role (propose_next job 20261214-001509_NONE_propose_next_e134; HEAD 0902e38). CPU text work only; no GPU, no run. Unaudited.

## Why (decision value)
Next decision: which of these requests gets a task, is folded into an open one, is held with a trigger, or is declined with a reason (a result with no follow-up is improperly closed; CHARTER §7, and active runs test requests ahead of new contracts, §9). Precision: per request, one of those four. Effort: small to medium (eight request files, one job).

## What is wrong
- `$SCRATCH/hn_logs/node/debt/DEBT_active.check.txt` (2026-12-13T23:53:34) lists the requests below as "unanswered and no fork is assigned".
- node/debt_check.py lines no longer become jobs (node/swarm/sources.py L128, owner 2026-12-13), so this list draws none.
- The jobs made for R21, R22 and R23 (20261213-160444_NONE_followup_1f0c, _58c4, _66ce) were retired by the owner (prompt 84, made before the old experts were banned). No later job for them was found.
- `git grep --untracked` finds no FOLLOW-UP line naming any of the files below.

## Requests (all under active/inbox/)
| request file | debt id | known cover (not judged here) |
|---|---|---|
| 2026-12-01_1315_knowledge-admin-km3_R-S2-request-R21.md (seen batches against fresh data) | DC-e193e98c | none found; P7 is on hold |
| 2026-12-01_1315_knowledge-admin-km3_R-S2-request-R22.md (per-step pool's estimator floor) | DC-3dd4a81a | the file names BGPRIOR and BGKSTEP as partial cover only |
| 2026-12-01_1315_knowledge-admin-km3_R-S2-request-R23.md (order of the line scale; step against SOAP) | DC-94f8b0c6 | (a) per step: LSORD rev 1 draft; (b): none found |
| 2026-12-01_1227_theory-admin_bestgain-prior-why.md | DC-2d4a956b | BGPRIOR rev 5 (unsigned draft) |
| 2026-12-01_1325_closed-admin-cm_followup-requests-C-R1-C-R7.md | DC-ab7d94c7 | C-R3, C-R5, C-R6 answered in 2026-12-01_1340_active-admin-am4_followup-answers.md; C-R1 is task A4's contract |
| 2026-12-01_1345_theory-admin_E6-RW-s-vs-r.md | DC-228a312f | not checked |
| 2026-12-01_1346_theory-admin_E9-open-items.md | DC-9239c8f8 | not checked |
| 2026-12-08_main_active-followups.md | DC-f7deb877 | not checked |

## Proposed work
One active followup job, write access to active/inbox/: for each file, one `FOLLOW-UP: <id> -> <contract | answered | hold with TRIGGER line | declined with reason>` line. A request already answered elsewhere gets the line pointing there. A request that needs a run gets a contract or a named task, not a run. R21 and R22 each ask for a CPU readout from saved outputs first.

## Not proposed
- The five code-role propose_next files on the same debt list (DC-ed634979, DC-16637193, DC-10ac9198, DC-6b654a09, DC-56252720): machinery requests, some already in the owner queue; not checked one by one here.
- Signed runs waiting to launch (Tb, OH1v4MSE, P7i2, S5COMMON, D6): already in the owner queue (items 606, 672, 890).
- Held drafts (A4, q1.r1, LSORD) and MCOS audits: queued already; held jobs have a coordinator follow-up pending.

PROPOSE: followup | UNANSWERED | answer the eight test requests to active that have no FOLLOW-UP line (R21, R22, R23 remainder first) | bs_optimizer/active/inbox/2026-12-14_0015_propose-next_active.md
