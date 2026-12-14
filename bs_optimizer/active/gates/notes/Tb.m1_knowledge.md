# Tb.m1 knowledge audit (dispatcher fork of the knowledge expert, job 20261214-035854_Tb.m1_audit_9e55, HEAD cbd53ff)
CONTRACT: bs_optimizer/active/inbox/2026-12-14_Tb.m1.md, contract_md5 c0f6ce8641418cf29fa869a04c3ed3ee (md5sum checked). Not the author. No signature line: the verdict goes in the job's record.

DECISION: what the first component of a per-group rule (matrix group, vector group) in our design must change for that group: its operator, its information (memory and gain), both, or either

RULINGS (best_step/BEST_STEP.md L191, verbatim):
- "Anything about more than one step or about the final loss."
- Obeyed: one step per state, two states; contract L77 says nothing about training, the end loss, the best step or R. Muon is a reference point, no rankings (L3): obeyed. Rays, v_x and K are labelled stand-ins (L100): obeyed.

First item, R-H0b (PARTLY_MEASURED, PASS): INDEX.md and ASSETS.md read through DF71. K10, K01 per Muon group are not measured. Nearest matches: DF71 (actual step's fractions, MSE; information and operator not separated), F20 (the four corners for SOAP on CE), DF68 (the same split attempted for SOAP on MSE, not established), DF65 (smoke), planned d1_ehat (D1: Muon's operator error on block mu, CE, k = 150, 500; other loss, other quantity). Products: reused ones verified on disk, all md5s of L16 match (two MF3 states, g_D, r_mu, r_a at both states, both results.json); the made ones (u_x, w_mu, v_x, batch gradient of call k+1) are in no ASSETS row.

Row:
- R-H0p PASS: one-step measurement of stand-ins at two states; no theory object is an option; 0.5 is a disclosed convention.
- R-H0b+ FAIL (K1): the design's estimator of the information corner, v_x, is a kind of solve the facts measured as failing.
- R-H2 PASS apart from K1. R-H11 PASS (1 seed, one step per state, preliminary, L100). R-H12 PASS (L16 names files and md5s; output folder named).
- R-H14 PASS (new task from the missed fraction prediction). R-H15 PASS: the SUMMARY bullet "Why each part of Muon's step keeps about 0.1" is COVERED: Tb.m1; if K1 is not met the cover can be only partial.
- R-S1 PASS. R-S2 PASS.

Findings:
- K1 (must): v_x = -(CG 250 on G_xx v = -g_hat_x), g_hat_x a momentum average over earlier batches, K01 unreadable above residual 0.1 (L30, L55). The recorded solves of this kind did not meet such a limit: DF68 (SOAP's m, MSE, this bench) corner c is not a G^+ solve at 7 of 7 states, residual 0.867 to 50.1 although the right-hand side was projected onto range(G_D), while g_D solved at 5 of 7; F20 (CE) corner c residual 3.41 and 0.77 against d 0.053 and 0.072; F23 puts about 8 per cent of SOAP's m in G's null space. Muon's buffers and block restriction differ, so this is not proof, but it is the only evidence, and the contract cites DF68 nowhere, gives P5 (an unreadable K01 cell) 30 per cent, and in Lookups states x in range(G) (true of x_x, not of g_hat_x). With K01 unreadable the run can return only "operator must change / need not change", so the question in its title and the information half of the decision stay open, and the Stop condition forbids a second pass. Minimal fix: cite DF68 and F23 in Lookups and R-H0b (L15: the split was attempted on MSE and failed); then either fix before the run how v_x is made solvable (right-hand side projected per group with E9 and the removed share printed, best-residual or MINRES iterate, residuals at 64, 250 and more, with the pass limit), or restate Decision, Reading rule and P5 so that an unsolved v_x still gives a usable reading (for example K01 above 0.5 from the printed iterate is readable one-sided, since it is a real F decrease of a direction built from the step's information).
- W1: the contract does not mention D1's planned d1_ehat (ASSETS planned rows), which measures Muon's block operator error on CE.
- W2: ASSETS needs planned rows for bso_Tbm1/mse_r1 when the contract is approved (knowledge's page).

QUOTE: bs_optimizer/active/inbox/2026-12-14_Tb.m1.md | Qualifiers: (i) K01 is unreadable if v_x's CG residual at 250 exceeds 0.1
QUOTE: bs_optimizer/knowledge/facts/DF68.md | is **not a G⁺ solve at 7 of 7 states**
QUOTE: bs_optimizer/knowledge/facts/F20.md | Corner c is a stand-in, not $-G_D^+m$

VERDICT: BLOCK (knowledge row: K1).

## Revised contract (dispatcher fork of the knowledge expert, job 20261214-040734_Tb.m1_audit_17bb, HEAD 56bc440)
CONTRACT: bs_optimizer/active/inbox/2026-12-14_Tb.m1.md, contract_md5 f5efcc2fcdc291a213f52ce98cf5a8a6 (md5sum checked). Not the author. No signature line: the verdict goes in the job's record.

DECISION: which single change the first component of a per-group rule (matrix group, vector group) makes for that group: its information under its own operator, or its operator as the block Gauss–Newton solve on the step's own information; both; or either

RULINGS (best_step/BEST_STEP.md L191, verbatim):
- "Anything about more than one step or about the final loss."
- Obeyed: one step per state; the contract says nothing about training, the end loss, the best step or R (L79). Muon is a reference point (L3). Rays, v_x and K are labelled stand-ins (L102).

First item, R-H0b (PARTLY_MEASURED, PASS): INDEX.md and ASSETS.md as read through DF71; new since the first round only DF72 (P7i2, CE) and a theory inbox file, neither measures this. K10, K01 per Muon group are not measured. Nearest matches as in the first round (DF71, F20, DF68, DF65, planned d1_ehat). Reused products verified on disk: both MF3 states, r_mu, r_a, g_D and results.json at both states match the md5s of L16; theta_k.pt and d.pt exist; tb_mse.log L61 has saved states 0.0. Made products (batch gradient, u_x, w_mu, v_x) are in no ASSETS row and go to a new folder.

K1 of the first round: met. DF68 and F23 are cited in R-H0b (L15); v_x's right-hand side is projected per group with the removed share printed; K01 is defined at any residual, labelled truncated solve above 0.1, and then cited only for that iterate (L57), so an unsolved solve still gives a usable reading.

Row:
- R-H0p PASS: one-step measurement of named stand-ins; no theory object is an option; 0.5 is disclosed.
- R-H0b+ PASS: the recorded solve failures (DF68, F20) are cited and the reading rule covers them; gate 5 (L45) checks Tb's recorded lines, those of DF71.
- R-H2 PASS. R-H11 PASS (1 seed, one step per state, preliminary, L79, L102). R-H12 PASS (files, md5s, output folder).
- R-H14 PASS (new content after the block). R-H15 PASS: the SUMMARY bullet on the 0.1 fractions is COVERED: Tb.m1.
- R-S1 PASS. R-S2: W3 below.

Findings (wording, none blocks):
- W1: the prediction basis (L61) reads F20's corner c as "the exact-operator corner on m did not" without its labels: c is a stand-in, not a G^+ solve, 1 seed, and F20 says not to cite it as an operator effect before the projected redo. Only guesses rest on it; add the label.
- W2: L30 drops "the hb and head mean removals" of lin_proj as cross-entropy only. lin_proj has two on head: dim 0 (cross-entropy only) and dim 1 (LayerNorm centring, null for squared error too, kept by bench/q1r1_parts.py, the MSE copy behind DF68). Say "head dim-0"; the code role checks it.
- W3: D1's planned d1_ehat (Muon's operator error on block mu, CE) is still not mentioned.
- W4: ASSETS planned rows for bso_Tbm1/mse_r1 are owed when the contract is approved (knowledge's page).

QUOTE: bs_optimizer/active/inbox/2026-12-14_Tb.m1.md | says nothing about G⁺
QUOTE: bs_optimizer/active/inbox/2026-12-14_Tb.m1.md | the exact-operator corner on m did not
QUOTE: bs_optimizer/knowledge/facts/F20.md | Corner c is a stand-in, not $-G_D^+m$
QUOTE: bs_optimizer/knowledge/facts/DF68.md | is **not a G⁺ solve at 7 of 7 states**

VERDICT: PASS (knowledge row).

## Run tbm1_smoke_cpu (dispatcher fork of the knowledge expert, job 20261214-054347_Tb.m1_fact_94d0, HEAD 0a6ae072)
CPU code smoke at small sets (CG 20, lines marked SMOKE: not usable), rc=0; $SCRATCH/hn_logs/node/tbm1_smoke_cpu.log; theory score cell `check`. No reading of K, I, O, X or a ROW verdict; no product another run reuses.
NOT-A-RESULT: tbm1_smoke_cpu | CPU code smoke of the Tb.m1 wrapper at small sets (scored check): it measured nothing and left no reusable product

## Run tbm1_gpu (dispatcher fork of the knowledge expert, job 20261214-064109_Tb.m1_fact_9f5e, HEAD b59dec73)
Launch refusal, exit=3, before any computation: `ABORT: not launched by runq.sh on this node (lock owner: )` ($SCRATCH/hn_logs/node/tbm1_gpu.log L2); no bso_Tbm1 output directory; theory score "not scorable". No K, I, O, X or ROW reading, no product; the planned bso_Tbm1/mse_r1 products remain unmade.
NOT-A-RESULT: tbm1_gpu | launch refusal before any computation (exit=3, wrapper lock check): it measured nothing and left no reusable product

## Revision for the tbm1_gpu launch stop (dispatcher fork of the knowledge expert, job 20261214-070413_Tb.m1_audit_5e8b, HEAD 145c95ff)
CONTRACT: bs_optimizer/active/inbox/2026-12-14_Tb.m1.md, contract_md5 f4ba905c08e56598f72c38cc76924e19 (md5sum checked). Not the author. No signature line: the verdict goes in the job's record.

DECISION: which single change the first component of a per-group rule (matrix group, vector group) makes for that group: its information under its own operator, or its operator as the block Gauss–Newton solve on the step's own information; both; or either

RULINGS (best_step/BEST_STEP.md L191, verbatim):
- "Anything about more than one step or about the final loss."
- Obeyed: one step per state; the contract says nothing about training, the end loss, the best step or R (L81). Muon is a reference point (L3). Rays, v_x and K are labelled stand-ins (L104): obeyed.

First item, R-H0b (PARTLY_MEASURED, PASS): diff against the version passed above (md5 f5efcc2fcdc291a213f52ce98cf5a8a6, commit dee4688d): the Launch paragraph (L40), run label tbm1_gpu2 (L70-L73, L93), the Proposition 5.3 line citation (theory/THEORY.md L485, checked) and the header line. Question, object, gates, reading rule and prediction ranges are unchanged. K10 and K01 per Muon group are still not measured: INDEX lines through DF90 hold no information/operator split of Muon's groups; DF90 (block CG on g_D at MSE state 150, N = 64, no saved vectors) and DF85 (line optima of d and its group parts) are neighbours on other quantities or sets. tbm1_gpu measured nothing (tbm1_gpu.log L2, done.txt L280, fact line NOT-A-RESULT above); bso_Tbm1/ does not exist, so nothing is remade. Reused products re-checked: both MF3 states, r_mu, r_a, g_D and results.json at both states match the md5s of L16; d.pt exists.

Row:
- R-H0p PASS (whole contract): one-step measurement of named stand-ins; the launch change alters no object, option or reading.
- R-H0b+ PASS (as above). R-H2 PASS. R-H11 PASS (1 seed, one step per state, preliminary, L81, L104). R-H12 PASS (files, md5s, output folder, log line of the stop).
- R-H14 PASS (new content: the launch change after the refusal). R-H15 PASS: knowledge/SUMMARY.md L106 COVERED: Tb.m1.
- R-S1 PASS. R-S2: the wording notes below.

Wording, none blocks, none enters the record: W1 (L64 basis reads F20's corner c without its stand-in label), W2 (L32 "head mean removals" should say head dim-0; code role) and W3 (D1's planned d1_ehat not mentioned) of the second round stand as they were. ASSETS planned rows for bso_Tbm1/mse_r1 are still owed (knowledge's page).

QUOTE: bs_optimizer/active/inbox/2026-12-14_Tb.m1.md | launch check only (Method, Launch); the question, object, reading rule and prediction ranges are unchanged
QUOTE: bs_optimizer/active/inbox/2026-12-14_Tb.m1.md | with the same output directory (never created)

VERDICT: PASS (knowledge row).
