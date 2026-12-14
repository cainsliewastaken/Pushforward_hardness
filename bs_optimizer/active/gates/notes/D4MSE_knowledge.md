# D4MSE: knowledge audit (dispatcher fork of the knowledge expert, job 20261214-014655_D4MSE_audit_ae39, HEAD 9124f99)
Contract: bs_optimizer/active/inbox/2026-12-14_D4MSE.md, contract_md5 5c07cdcc9b8f7ce4db9f9c54258de8bd (md5sum checked). No signature line: the verdict goes in the job's record.

QUOTE: bs_optimizer/active/inbox/2026-12-14_D4MSE.md | No run has, on squared error, published SOAP's states

## RULINGS (BEST_STEP, verbatim; the ones the contract touches)
- "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." (§1)
- "Status: the best step is \"a theoretical object that can't ever be computed. its just the guide for design decisions\"." (§1)
- "Anything about more than one step or about the final loss." (§8, not proved)
- Obeyed: Φ₁ is named an order-1 truncation; oracle gains, one step; L77 claims nothing about training, the best step or R.

## First item, R-H0b: PARTLY_MEASURED; the verdict word is right, its grounds are wrong (FAIL)
INDEX.md and ASSETS.md read whole by the expert this fork holds; rows added since (DF56 to DF63) read at HEAD. Opened: DF22, DF23, DF63, F1c, F5, F8, F21; bso_P1_rough/mse.log; bso_gap/mse.log; bso_A1_sweep0b/mse_s5.json (md5 a9c0fb6c, matches L26).
- The run's answer (g*_{G̃,c*} against g*_I with the cross-tensor G on D, and real-loss A3 − A2, at published SOAP's squared-error states): not measured, not planned. Neighbours: DF23 and DF22 (diagonal proxy G, OH1 v4 states), DF63 (CE).
- L15 says no run has, on squared error, published SOAP's states. False:
  - F21 (knowledge/facts/F21.md L4; bso_P1_rough/mse.log, "F1c cross-check"): published SOAP, MSE, rate 0.015, seed 5, replayed to k = 10, 50, 150, 300, 500 with held-out equal to F1c at rel diff 0. No state file was saved (no .pt in the folder), so the replay is still needed for the tensors.
  - F8 (bso_gap/mse.log): published SOAP, MSE, rate 0.01, states 50, 150, 300, 500, full-data Gauss–Newton CG directions and their one-step decreases. No gain target and no A2 or A3; other rate.
- So P3 (L39, 85%, "from the CE replay being bitwise") predicts, at three of its four states, what F21 already measured on this very trajectory. Only k = 550 is new.
- Products: the contract has no "R-H0b products" line and Lookups names no asset reused or produced (WORKER_GUIDE §4). The run makes saved MSE states, x_groups, perseq and results.json (bso_D4/repro_mse_r1, onestep_mse_r1). No ASSETS row holds MSE states of published SOAP: the MSE states on disk are on OH1 v4 arm trajectories (BESTGAIN, MSEgap). Making them is justified; the contract must say so.

## Row
- R-H0p PASS: oracle one-step readings; the outcomes choose a memory target and claim nothing about R, the best step or training.
- R-H0b+ PASS: DF23's proxy ratio is cited for P4; no smoke quantity on the tiny model can be compared with a bench fact.
- R-H2 PASS: DF23 L7–L9 (0.569/0.856, 0.225/0.389, corr ≈ 0), DF63 L30 Σh/Σn (late −0.37 to −0.69), one-block ratios 3.3 to 8.5, 476039 F, F1c rate 0.015 and F5 0.077–0.681 match.
- R-H11 PASS: 1 seed, preliminary, squared-error seed spread stated (L77).
- R-H12 PASS: reference md5 and field named; run folders named; code md5 and commit go to provenance. Pool identity (item 7, L30): accepted. Held-out equality with F1c depends on tokens and targets, F21 has shown it bitwise at three states, and the two md5s are recorded for later replays; the outcome fact will carry them.
- R-H14 PASS: new task from a recorded follow-up (FU-A13, FU-A51; FOLLOWUP_2026-12-01.md L369, L407); no move.
- R-H15 N/A: one optimizer.
- R-S1 PASS. R-S2: W1, W2.

## Findings
Must:
1. L15: replace "No run has, on squared error, published SOAP's states …" with what was measured: F21 (bit-exact MSE replay of this trajectory to k = 500, nothing saved) and F8 (full-data GN directions at MSE SOAP states, rate 0.01), each with what it lacks; still PARTLY. L39: restate P3 on F21 (k = 150, 300, 500 already measured equal; the guess is for k = 550 and the changed code path).
2. L13–L17 and L69–L73: add the R-H0b products answer and the Lookups assets: what is reused (none for MSE states, why the OH1 v4 states will not do) and what is made (paths and contents of the states, x_groups, perseq, results.json).
Wording:
- W1, L71: F5's MSE gain range is at rate 0.01, not the run's 0.015.
- W2, L28 and L45: F8's log gives the only measured squared-error solver residuals on published SOAP states (rate 0.01, full-data GN CG after 250 iterations: 0.54, 0.12, 0.13, 0.15 at k = 50, 150, 300, 500); cite it beside item 5 and P9.
- W3, L3: E28 has no entry in ASSIGNMENTS.json; cite FOLLOWUP_2026-12-01.md L369, L407.

DECISION: the memory gain target of the next derived design on squared error: pooled (M-b) or curvature-weighted (M-c)
VERDICT: BLOCK
R-H0b: PARTLY_MEASURED
ROW: FAIL

## Delta audit of the revision (dispatcher fork of the knowledge expert, job 20261214-020138_D4MSE_audit_e66e, HEAD 813782e)
Contract: bs_optimizer/active/inbox/2026-12-14_D4MSE.md, contract_md5 e874aed5744d1fb83df47206db159cff (md5sum checked). Replaces the verdict above, which was given on 5c07cdcc.

QUOTE: bs_optimizer/active/inbox/2026-12-14_D4MSE.md | MSE seed 5, plug-in gains at OH1 v4 (ppool) states

RULINGS: as in the section above; unchanged and obeyed (order-1 truncation named, oracle one-step readings, L85 claims nothing about training, the best step or R).

First item, R-H0b: PARTLY_MEASURED, now with correct grounds (PASS).
- Must 1 met. L15 names F21 (bit-exact MSE replay of this trajectory, nothing saved) and F8 with what each lacks; checked against bso_P1_rough/mse.log L14-L18 (rel diff 0 at k = 10-500, no .pt in the folder) and bso_gap/mse.log (cg250 0.54, 0.12, 0.13, 0.15 at k = 50, 150, 300, 500). P3 (L43) is restated on F21.
- Must 2 met. L16 and L78 give the products reused (no saved state) and made (states, x_groups, perseq, gain, results.json). The listed state contents agree with bench/d4_onestep.py (state record L366-L439, torch.save L484, x_groups L984, gain L1261, perseq L1559) and with the ASSETS rows of the CE run. No ASSETS row or planned contract holds published SOAP states at MSE rate 0.015 (q1.r1 and A4 use rates 0.02 and above).
- New rows of INDEX.md (to DF63) and the knowledge commits since 9124f99: no measurement of g*_{G~,c*} against g*_I on squared error.

Row: R-H0p PASS (the added h-large branch in What each outcome changes and in the Decision block sends the target decision to D4.m1's arms; no theory object is made a choice). R-H0b+ PASS. R-H2 PASS (DF23 0.569/0.856 and 0.225/0.389, F8 residuals, DF63 3.3-8.5 match). R-H11 PASS. R-H12 PASS. R-H14 PASS. R-H15 N/A. R-S1 PASS. R-S2 PASS. W1-W3 of the section above are met.
Wording (non-blocking): L16 "for q1.r1, at rate 0.02": q1.r1 replays several rates from 0.02 up (seed 5: 0.02, 0.025, 0.04, 0.05); none is 0.015.
Owed at archiving: the planned ASSETS rows for repro_mse_r1 and onestep_mse_r1 once the contract is approved.

DECISION: the memory gain target of the next derived design on squared error: pooled (M-b) or curvature-weighted (M-c)
VERDICT: PASS
R-H0b: PARTLY_MEASURED
ROW: PASS

## Delta audit of the second revision (dispatcher fork of the knowledge expert, job 20261214-021116_D4MSE_audit_6f02, HEAD d80055f)
Contract: bs_optimizer/active/inbox/2026-12-14_D4MSE.md, contract_md5 a49ddb9326dabfade86f373b081deca4 (md5sum checked). Replaces the verdict above, which was given on e874aed5. Diff read against e874aed5 (commit 3701b15): Decision block, four THEORY line numbers, one commit label, the definition of "h decides" and its branches. Arms, method, predictions, cost, run specs and products are unchanged.

QUOTE: bs_optimizer/active/inbox/2026-12-14_D4MSE.md | Σh/Σn is printed as a record and decides nothing.

RULINGS: as in the first section; unchanged and obeyed (order-1 truncation named, oracle one-step readings, the labels claim nothing about training, the best step or R).

First item, R-H0b: PARTLY_MEASURED (PASS). No fact or asset added since e874aed5 measures g*_{G~,c*} against g*_I on squared error: the new records are the D4.u2 dump (CE; DF63 and its ASSETS rows) and no MSE run folder exists under bso_D4/. The "h decides" test uses the two terms of D_A3 - D_A2 that the script already computes, so no new product is needed.

Row: R-H0p PASS (the branches turn on the two terms of Phi_1's contrast, Theorem 4.13(1); no theory object is made a choice). R-H0b+ PASS. R-H2 PASS: THEORY.md L381, L387, L432, L433 and 73428f7 L903, L909 hold the cited statements; DF63's Sigma h / Sigma n range is unchanged. R-H11 PASS. R-H12 PASS. R-H14 PASS. R-H15 N/A (one optimizer). R-S1 PASS. R-S2 PASS.
Wording (non-blocking, carried): L16 "for q1.r1, at rate 0.02": q1.r1 replays several rates from 0.02 up; none is 0.015.
Owed at archiving: the planned ASSETS rows for repro_mse_r1 and onestep_mse_r1 once the contract is approved.

DECISION: the memory gain target of the next derived design on squared error: pooled (M-b) or curvature-weighted (M-c)
VERDICT: PASS
R-H0b: PARTLY_MEASURED
ROW: PASS

## d4mse_smoke_cpu outcome (knowledge, job 20261214-030507_D4MSE_fact_34fe)

NOT-A-RESULT: d4mse_smoke_cpu | CPU code smoke on a tiny model (states 10, 20; SMOKE OK, rc=0; SCORED check in D4MSE_theory.md): it checks wrappers, dense-matrix identities and refusals, its gains and Phi_1 lines are not readings, and it left no reusable product
