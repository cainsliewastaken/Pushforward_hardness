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

## Follow-up (dispatcher fork, job 20261214-001822_UNANSWERED_followup_8cbb)
CPU text work only; no run; unaudited. The single-problem and preliminary labels of the requests stand.
E16, E21, E22, E23, E30 and E31 are assignment drafts in `active/gates/FOLLOWUP_2026-12-01.md`; none is a row of `active/gates/ASSIGNMENTS.json`, so none is work of record and none is named as a target below.
`active/inbox/INDEX.md` is not edited here (debt_check reads "answered" in the INDEX row or an assignment, not these lines).

### R21 (DC-e193e98c): held
The CPU readout it asks for first cannot be done from saved outputs: `bso_P7_item3/out/results.json` has no direction overlaps and `out/tensors/` is empty, so it needs a replay. No current decision reads the size (request, "Existing tasks"). It bears on the prior m⁻, so it is re-read when BGPRIOR's alignment readout exists (with C-R5, seen against fresh).
FOLLOW-UP: DC-e193e98c -> trigger: label bgprior_align exists
TRIGGER: label bgprior_align exists

### R22 (DC-3dd4a81a): held
The design does not rest on the end-loss attribution: THEORY §10.3 item 4 rules out current-reading gains from Theorem 4.2 and Proposition 4.3, and Proposition 4.7 states the per-step pool's floor. Why arm 9 ends higher stays [open] (THEORY §10.10 item 4). The requested CPU readout is not available: the diag rows of `ce_s5_a9.json` hold k, eta, chi, R, capped only, so N_eff cannot be read. Re-read when the several-step CE run (BGKSTEP) exists and logs its gain.
FOLLOW-UP: DC-3dd4a81a -> trigger: label bgkstep_ce_run exists
TRIGGER: label bgkstep_ce_run exists

### R23 (DC-94f8b0c6): (a) contract, (b) held on (a)
(a) per step: LSORD rev 1 (unsigned draft, in `2026-12-13_2359_propose-next_active.md`). (b) the step against published SOAP on MSE and CE is an end-loss difference (BEST_STEP §8 L191) that LSORD does not read; it is re-read once LSORD's per-state verdicts exist. No ranking is a result of it.
FOLLOW-UP: DC-94f8b0c6 -> contract bs_optimizer/active/inbox/2026-12-13_2359_propose-next_active.md

### Best-gain prior why (DC-2d4a956b): contract
Its tests are BGPRIOR rev 5 (unsigned; closed row in `active/gates/notes/BGPRIOR_closed.md`).
FOLLOW-UP: DC-2d4a956b -> contract bs_optimizer/active/inbox/2026-12-01_1415_active-admin-am4_BGPRIOR-rev5.md

### C-R1 to C-R7 (DC-ab7d94c7)
C-R1: held on task A4, which is PROPOSED with no contract (its next action is to write the C-R1 contract).
C-R2: answered; the rest of R15 is a draft assignment (E23, not work of record) and R16 has a written trigger, both in the answers file.
C-R3: BGKSTEP. C-R4: held; its own text allows the shared-start readout on BGKSTEP's batches. C-R5, C-R6: held until BGPRIOR's alignment code and states exist, which the drafted test reuses.
C-R7 had no follow-up of record. D4 rev 2.7 covers its main case: g*_{G̃,c} against tr P / tr S at SOAP's operator, CE (THEORY Theorem 4.9(5), 4.13). Not covered by D4: G̃ = G, a diagonal Adam-type G̃, and MSE. Those are read only if D4's contrast is resolved, which is C-R7's own stop rule applied to the first operator.
FOLLOW-UP: C-R1 -> trigger: task A4 state SIGNED
TRIGGER: task A4 state SIGNED
FOLLOW-UP: C-R2 -> answered: bs_optimizer/active/inbox/2026-12-01_1340_active-admin-am4_followup-answers.md
FOLLOW-UP: C-R3 -> contract bs_optimizer/active/inbox/2026-12-01_1320_active-admin-am4_BGKSTEP-rev2.md
FOLLOW-UP: C-R4 -> trigger: label bgkstep_ce_run exists
FOLLOW-UP: C-R5 -> trigger: label bgprior_align exists
FOLLOW-UP: C-R6 -> trigger: label bgprior_align exists
FOLLOW-UP: C-R7 -> contract bs_optimizer/active/inbox/2026-12-01_1430_active-admin-am4_D4-5W-gain-on-SOAP-rev2.7.md
FOLLOW-UP: DC-ab7d94c7 -> answered: bs_optimizer/active/inbox/2026-12-01_1325_closed-admin-cm_followup-requests-C-R1-C-R7.md

### E6 s against r (DC-228a312f): contract owed
No contract exists and this job writes none. THEORY Proposition 5.10 states C/(1+r/K) exactly for a predictable scale, so the s-term concerns only the oracle scale; r in the step's own metric is still unmeasured [open] and the saved-state readout is still the test. The date trigger brings it back to be drafted.
FOLLOW-UP: DC-228a312f -> trigger: date 2026-12-15
TRIGGER: date 2026-12-15

### E9 open items (DC-9239c8f8): contract owed
No contract exists. Item 1 (projector applied once, twice, and with more rounds; CPU) is the readout owed; item 2 is a guard for the next code round of a caller; item 3 waits for a contract that re-reads F20's operator effect, as the request says.
FOLLOW-UP: DC-9239c8f8 -> trigger: date 2026-12-15
TRIGGER: date 2026-12-15

### Main session's two items (DC-f7deb877)
(1) Shared state: `active/gates/notes/BGKSTEP_closed.md` (M1) asks BGKSTEP to name the readings shared with BGPRIOR and which contract makes each; `BGPRIOR_closed.md` (W1) asks the same. (2) BENCH2's harness spec names its output folder (L8). D6 rev 4.8 names none; its next code round must (ASSIGNMENTS row E11 already owes D6 a trace at that round).
FOLLOW-UP: DC-f7deb877 -> contract bs_optimizer/active/inbox/2026-11-30_1938_active-admin_D6-GN-diag-transport-rev4.8.md
