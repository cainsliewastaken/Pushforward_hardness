# Tb.u7: closed audit (dispatcher fork of the closed expert, job 20261214-035545_Tb.u7_audit_c53f, HEAD c3f91c2)
CONTRACT: bs_optimizer/theory/inbox/Tb.u7.md, contract_md5 42454745a4f2122e33b35fb6cc7a7a0d (md5sum checked, 60 lines). Not the author. No signature line: the verdict goes in the job's record.

## RULINGS (best_step/BEST_STEP.md, verbatim as quoted in the contract)
- "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." (§1): obeyed; only line optima at one state are read, and capped grid values are called caps.
- "Anything about more than one step or about the final loss." (§8, not proved): obeyed; why the tuned rate sits where it does is left unexplained.

DECISION: whether the MSE side of the SOAP/Muon scale difference calls for a measurement or a design change, or none

## First item, R-H0c: NOT_DONE_BEFORE for the contract's question; its side finding is already held by q1.r1.m1
- closed/INDEX.md: no closed or held item compares SOAP's and Muon's line-optimal rates on MSE. A3 (L24, closed by the owner) is Adam, CE against MSE. Tb.u5 is the CE counterpart, not a repeat.
- Tables re-read from bso_diag/mse-soap-0.01.json (md5 e73ed5be): s_best and s_best times phi as in item 2; s_best equals the grid top at k = 5 to 125 and not at 145 to 505. The saved mse-soap-0.03.json is capped at k = 105 to 205, so no saved rate supplies the reading item 5 lacks.
- Side finding (L42-L43): already in active/inbox/2026-12-14_q1.r1.m1.md L8-L13 (signed by closed), which also states the correction of F3 and runs the uncapped measurement; knowledge/SUMMARY.md L105 reads COVERED: q1.r1.m1.

## Row
- R-H0p PASS: a line optimum is read as a line quantity along the published step, never as R's membership or a best step; reference points, no ranking.
- R-H9 PASS: "Closed as decided" ends a why-task with the answer "none", as Tb.u5; no direction moves to closed/. Closed role's upkeep once signed: a closed/INDEX.md line (scope: this difference only; triggers T1, T2; level difference unexplained).
- R-H14 PASS: no directory move.
- R-H5 PASS with finding 2: Lookups present.
- R-H1 FAIL (finding 1): two different quantities are called the same.
- R-H3 PASS: the linearised grid cap is named a truncation (L48).
- R-H4 PASS: published SOAP and Muon; SOAP's rate is stated as not its tuned one (item 5); no ranking.
- R-H11 PASS: 1 seed each, preliminary.

## Findings
1. MUST. L54: the 2-60 in A1-T-rootlin rev2 L3 is F2's factor, SOAP's step against the linearised edge (edge_lin 59.6 at step 25, 2.12 at 105), not F3's line optimum. The two numbers coincide because F3's s_best was capped at 0.999/edge_lin. The statement there stands; flagging it would mark a correct premise of an on-hold task as wrong. Fix: delete the sentence (or say that it is the edge factor and is unaffected).
2. Wording. L42-L44, L54, L60: name q1.r1.m1 as holding the F3 capped-grid finding and its correction; say that "not measured" stands until its run.
3. Wording. L18, L46: the open item on the level of the line-optimal rate is theory/THEORY.md L875, not L874.
4. Wording. L43: s = 1 lay outside the grid at steps 5-105; at step 125 the top is 2.15 and s = 1 is in the grid (bench/diag.py appends it when the top exceeds 1).

QUOTE: bs_optimizer/theory/inbox/Tb.u7.md | quotes the same 2–60; knowledge to flag it there.
QUOTE: bs_optimizer/active/inbox/2026-11-30_A1-T-rootlin-rev2_T-a.md | and 2–60× beyond the linearised one (F2), yet the loss falls.
QUOTE: bs_optimizer/knowledge/facts/F2.md | **MSE, rate 0.01:** 59.6 at step 25, 17.1 at 45, 6.9 at 85, 2.12 at 105
QUOTE: bs_optimizer/active/inbox/2026-12-14_q1.r1.m1.md | are cap values, not line optima. This corrects F3 whatever the run below gives.

## Verdict
R-H0c: NOT_DONE_BEFORE
VERDICT: BLOCK

# Tb.u7: closed delta audit of the revision (dispatcher fork of the closed expert, job 20261214-040734_Tb.u7_audit_c4e1, HEAD 56bc440)
CONTRACT: bs_optimizer/theory/inbox/Tb.u7.md, contract_md5 c24b9e8be489991665cf0e201790b1c6 (md5sum checked). Not the author. Read: the diff 20b55a3..HEAD of the contract, and the whole contract for R-H0p.

## RULINGS (best_step/BEST_STEP.md, verbatim as quoted in the contract)
- "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." (§1): obeyed; line optima at one state only, capped grid values called caps.
- "Anything about more than one step or about the final loss." (§8, not proved): obeyed; L48 says the numbers carry no statement about the loss after more than one step.

DECISION: whether the MSE side of the SOAP/Muon scale difference calls for a measurement or a design change, or none

## First item, R-H0c: NOT_DONE_BEFORE (unchanged; the F3 capped-grid finding is now credited to q1.r1.m1)
- closed/INDEX.md: no closed or held item compares SOAP's and Muon's line-optimal rates on MSE. A3 is Adam, CE against MSE.

## Earlier findings of this role (md5 42454745)
1. MUST, fixed: L54 now says A1-T-rootlin rev2 L3 cites F2's multiple of the linearised edge and stands. F2 gives 59.6 at step 25 and 2.12 at step 105, which are edge factors.
2. Fixed: q1.r1.m1 is named in the side section (L42-L43), Done means and Lookups; "until then it is not measured" stands. q1m1_line_s5 has no line in $SCRATCH/hn_logs/node/done.txt, so "planned, not run" holds.
3. Fixed: L18 and L46 cite theory/THEORY.md L879, the level line at HEAD (the working tree, with an uncommitted theory edit, has it at L880).
4. Fixed: L43 says s = 1 lay outside the grid at steps 5-105.

## Row
- R-H0p PASS (whole contract): a line optimum is read along the published step, never as R's membership or a best step; the grid cap is a named truncation; reference points, no ranking.
- R-H9 PASS: ends a why-task with the answer "none"; nothing moves to closed/. Once signed by all, closed/INDEX.md owes one line (this difference only; triggers T1, T2; the level difference unexplained).
- R-H14 PASS: no directory move. R-H5 PASS: Lookups present; the repeat of q1.r1.m1's reading is stated and left to that task.
- R-H1 PASS: F2's edge factor and F3's line reading are now separate quantities.
- R-H3 PASS. R-H4 PASS (published SOAP and Muon; 0.01 stated as not SOAP's tuned rate). R-H11 PASS (1 seed each, preliminary).
- SOAP table rechecked from mse-soap-0.01.json (md5 e73ed5be): s_best times phi matches item 2; capped at k = 5 to 125 only.

QUOTE: bs_optimizer/theory/inbox/Tb.u7.md | cites F2's multiple of the linearised edge, not a line optimum; it stands.
QUOTE: bs_optimizer/theory/inbox/Tb.u7.md | this task adds nothing to it.
QUOTE: bs_optimizer/active/inbox/2026-12-14_q1.r1.m1.md | are cap values, not line optima. This corrects F3 whatever the run below gives.

## Verdict
R-H0c: NOT_DONE_BEFORE
VERDICT: PASS
