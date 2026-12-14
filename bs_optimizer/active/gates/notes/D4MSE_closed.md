# D4MSE: closed audit (dispatcher fork of the closed expert, job 20261214-014655_D4MSE_audit_fce2)
Contract: bs_optimizer/active/inbox/2026-12-14_D4MSE.md, contract_md5 5c07cdcc9b8f7ce4db9f9c54258de8bd (md5sum checked), HEAD 9124f99. No signature line: the verdict goes in the job's record.

## RULINGS (best_step/BEST_STEP.md, the ones the contract touches)
- §1: "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result."
- §1: "Null space: nothing in the kernel's null space is fitted; the kernel is the one at the end of the step."
- §8: "Anything about more than one step or about the final loss."
- Obeyed: Φ₁ and the kernel at θ_k are labelled truncations (L20), one step, and L77 claims nothing about training, the best step or R.

## First item, R-H0c: not tried (PASS)
closed/INDEX.md read whole; closed/SUMMARY.md as held by the expert. Opened: DF63, DF23, DF22, DF2, the D4 contract (md5 c1c77993, checked), theory/inbox/D4.m1.md, the D4.u2 closed note, closed/TRIGGERS_2026-12-01.md C-R7, the 2026-12-14_0015 proposal, E28 in active/gates/FOLLOWUP_2026-12-01.md L347.
- No closed or retired item asks for the weighted target against the pooled one on squared error.
- OH5 (on hold): several-step runs with a measured gain; its settle condition is not met and not claimed. OH4 (on hold): a diagonal model of SOAP's step, another question.
- DF23, DF22: one-step plug-ins with a proxy for G, diagonal in SOAP's basis, at OH1 v4's ppool states. DF2: the per-step best pooled gain on MSE at OH1 v4 states. None has published SOAP's states, the cross-tensor G, or a real-loss A3 against A2. Not a repeat.
- DF63 and D4: CE only. D4.m1, D4.u1, D4.u2: CE only. q1.r1 saves published SOAP MSE states at rate 0.02 and calls up to 102, not the same states.
- C-R7 (TRIGGERS L178–L197) asks this on MSE among other things, and was left to be read once D4's contrast resolved (2026-12-14_0015 proposal). D4 resolved on CE. This task is its MSE leg for SOAP's operator.
- Not flawed by design: Theorem 4.9(6) leaves the sign on squared error to the state (L362), so theory does not give the answer.

## Row
- R-H0p PASS: the arms are design gain targets against a fixed 0.1 reference; no outcome reads R, the best step or training. L48's wording is in W1.
- Needed? R-H0a–c PASS: the block is present; theory "partly", knowledge "partly", closed "not_tried" agree with what was read.
- R-H9 N/A: nothing moves to closed/. W1 asks that L48 not read as one.
- R-H14 PASS: a new task for an open follow-up (FU-A13, FU-A51, E28); no directory move. Its new ground is MSEgap done and DF63.
- R-H5 PASS with W3, W4: difference from DF23 and D4 stated; Lookups present.
- R-H1 PASS: arms A0–A3, sets and c* are D4 rev 2.8's (md5 checked); the MSE changes are listed L23–L30; G on D with H = I is the kernel on D (L20). The gains are labelled oracle readings.
- R-H3 PASS: order 1, R dropped, kernel at θ_k (L20).
- R-H4 PASS: published SOAP (soap.py d90c23e2), rate 0.015 (F1c, 3 seeds, preliminary); mse_s5.json md5 a9c0fb6c checked and holds lr 0.015 with held-out values at k = 150, 300, 500, 550. A trajectory source, not a bar.
- R-H11 PASS: L77 labels 1 seed, squared error, single problem, 4 states, preliminary.

## Findings (wording; none blocks)
- W1, L48: "M-c is not carried further" on one seed reads as dropping it. Say: the pooled target stays the design's default; M-c is not closed (charter §8).
- W2, L48 with L51: at a realised state A3 is not the maximiser when h ≠ 0 (Theorem 4.13(3)). If |Σh| > 0.2·|Σn| (P5, 60%), "5W ~ pooled" does not separate the weighted target from the missing h. Say the L48 decision then waits on D4.m1's arms (for theory and active).
- W3, L16, L72–L73: cite C-R7 as the request whose MSE leg this is (its G̃ = G and diagonal Adam readings stay open there), and DF22 beside DF23. Cite E28's own text (FOLLOWUP_2026-12-01.md L347; it named the BESTGAIN states_mse at k = 100, 300) and say why published SOAP's states replace them.
- W4, L69–L73 (WORKER_GUIDE §4): Lookups has no "stuck loop: no" line, no assets reused or produced (repro_mse_r1 states, onestep_mse_r1), and "Tried before" omits C-R7, D4.u2 and BGPRIOR with what differs.
- W5, L33: D4.u2 also edits d4_onestep.py (it saves the arm arrays). Name it beside D4.m1; if its save is installed first, keep it on MSE so those arrays need no second run.

DECISION: the memory gain target of the next derived design on squared error: pooled tr P/tr S or the curvature-weighted target at SOAP's operator
QUOTE: bs_optimizer/active/inbox/2026-12-14_D4MSE.md | R-H0c closed: not_tried. The D4 contract held this leg ("MSE after MSEgap"); MSEgap is DONE.
VERDICT: PASS (no must finding; W1–W5 wording)
R-H0c: not_tried
ROW: PASS

## Delta audit of the revision (dispatcher fork of the closed expert, job 20261214-020138_D4MSE_audit_f5e7)
Contract: bs_optimizer/active/inbox/2026-12-14_D4MSE.md, contract_md5 e874aed5744d1fb83df47206db159cff (md5sum checked), HEAD 813782e. Read: the whole contract and its diff from 9124f99 (md5 5c07cdcc). No signature line: the verdict goes in the job's record.

### RULINGS (best_step/BEST_STEP.md, the ones the contract touches)
- §1: "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result."
- §1: "Null space: nothing in the kernel's null space is fitted; the kernel is the one at the end of the step."
- §8: "Anything about more than one step or about the final loss."
- Obeyed: order 1, R dropped, kernel at θ_k and the MINRES truncation are labelled (Object block); one step; the label block claims nothing about training, the best step or R.

### First item, R-H0c: not tried (PASS)
- Still not tried. closed/INDEX.md's new line since the first audit, CR56 (alignment of the carried prior at BGPRIOR's states, on hold), is another question. OH5 (L20) unchanged and not claimed.
- No saved state of published SOAP on MSE at rate 0.015: the MSE state files listed in knowledge/ASSETS.md are on OH1 v4 arm trajectories, so the replay duplicates no product. E6S reads r and s' at those states, not the weighted target.
- theory/THEORY.md §5.14 (merged bb998bf, after the first audit) does not settle it: (e) leaves the value of the target and the heterogeneity of χ under W open.

### Row
- The first audit's W1–W5 are applied: M-c "not closed" (W1); the h-large branch waits on D4.m1's arms (W2); C-R7, DF22 and E28 cited with why published SOAP's states replace BESTGAIN's (W3); stuck-loop line, assets reused and produced, "Tried before" (W4); YD4DUMP=1 and D4.u2 (W5).
- R-H0p PASS on the whole contract: arms are gain targets at one step against a fixed 0.1 reference; no outcome reads R, the best step or training; the h-large branch sets no target from a contrast that mixes two terms (Theorem 4.13(3)).
- Needed? R-H0a–c PASS. R-H9 N/A (nothing moves to closed/). R-H14 PASS (new task; no directory move). R-H5 PASS. R-H1 PASS (D4 rev 2.8's arms; MSE differences listed 1–10). R-H3 PASS. R-H4 PASS (unchanged: published SOAP, F1c's rate). R-H11 PASS (1 seed, preliminary, labelled).

### Findings (wording; none blocks)
- D1, Decision and outcome bullet "h not large, 5W ~ pooled": theory/THEORY.md §5.14(d)2 names the target as the maximiser of Theorem 4.13(2) and the pooled g*_I as a stand-in. Cite it and call the pooled default a stand-in.
- D2, header: C-R7 is marked OWED (closed/TRIGGERS_2026-12-01.md L179). This task carries only its MSE, SOAP-operator part; the G̃ = G and diagonal Adam readings stay owed, so the active admin's follow-up entry for C-R7 should say which parts remain.

DECISION: the memory gain target of the next derived design on squared error: pooled tr P/tr S (a stand-in) or the curvature-weighted target at SOAP's operator
QUOTE: bs_optimizer/active/inbox/2026-12-14_D4MSE.md | R-H0c closed: not_tried. The D4 contract held this leg ("MSE after MSEgap"); MSEgap is DONE.
VERDICT: PASS (no must finding; D1, D2 wording)
R-H0c: not_tried
ROW: PASS

## Delta audit of the second revision (dispatcher fork of the closed expert, job 20261214-021116_D4MSE_audit_d6d4)
Contract: bs_optimizer/active/inbox/2026-12-14_D4MSE.md, contract_md5 a49ddb9326dabfade86f373b081deca4 (md5sum checked), HEAD d80055f. Read: the whole contract and its diff from 3701b15 (md5 e874aed5). No signature line: the verdict goes in the job's record.

### RULINGS (best_step/BEST_STEP.md, the ones the contract touches)
- §1: "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result."
- §1: "Null space: nothing in the kernel's null space is fitted; the kernel is the one at the end of the step."
- §8: "Anything about more than one step or about the final loss."
- Obeyed: order 1, R dropped, kernel at θ_k and the MINRES truncation are labelled; one step; the label block claims nothing about training, the best step or R.

### First item, R-H0c: not tried (PASS)
- closed/ unchanged since the last delta audit (813782e to HEAD). The new fact rows (D4.u2's dump_u2 arrays) are CE only. No new active/ file asks for the weighted target against the pooled one on squared error.
- THEORY.md changed (33ace39, former §10 discharged); it does not settle the question: Proposition 5.8a (L490-L493) leaves which side wins at a state to a measurement, and §9's O2-c stays open. The cited lines L381, L387, L432, L433 and 73428f7 L903, L909 hold the cited text.

### Row
- R-H0p PASS on the whole contract: arms are gain targets at one step against a fixed 0.1 reference; no outcome reads R, the best step or training. "h decides" compares the two exact terms of D_A3 - D_A2 (Method 9) and adds no constant; where it holds at 2 or more late states, a not-ahead or undecided outcome sets no target.
- Needed? R-H0a-c PASS. R-H9 N/A (nothing moves to closed/). R-H14 PASS (same task, changed content; no directory move). R-H5 PASS. R-H1 PASS. R-H3 PASS. R-H4 PASS (unchanged: published SOAP, F1c's rate). R-H11 PASS (1 seed, preliminary, labelled).

### Findings (wording; none blocks)
- D1 of the previous section is not applied: the outcome bullet "h does not decide, 5W ~ pooled" should call the pooled default a stand-in (theory/THEORY.md §5.14(d)2, "The pooled g*_I (Theorem 4.6) is a **stand-in** for it").

DECISION: the memory gain target of the next derived design on squared error: pooled tr P/tr S (a stand-in) or the curvature-weighted target at SOAP's operator
QUOTE: bs_optimizer/active/inbox/2026-12-14_D4MSE.md | R-H0c closed: not_tried. The D4 contract held this leg ("MSE after MSEgap"); MSEgap is DONE.
VERDICT: PASS (no must finding)
R-H0c: not_tried
ROW: PASS
