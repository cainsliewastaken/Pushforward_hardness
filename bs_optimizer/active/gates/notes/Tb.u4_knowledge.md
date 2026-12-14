# Tb.u4: knowledge audit (dispatcher fork of the knowledge expert, job 20261214-033420_Tb.u4_audit_7705, HEAD fadde5f)
CONTRACT: bs_optimizer/theory/inbox/Tb.u4.md, contract_md5 0a8661965967742404967b49acc88956 (md5sum checked). Not the author. No signature line: the verdict goes in the job's record.

## RULINGS (best_step/BEST_STEP.md, verbatim as quoted in the contract)
- "Anything about more than one step or about the final loss." (§8, not proved)
- Obeyed: the end-loss dependence is left unexplained and requested; one-step numbers are read as one-step numbers.

## First item, R-H0b: no fact links either rate to the end loss by a reading; no run or product is asked for (PASS)
INDEX.md and ASSETS.md read whole by the expert this fork holds. Opened at HEAD: MF3, DF70, DF65, F17, records/facts/tb_ce.json and its five-difference version in the swarm quarantine (difference 5 is as the contract says: cover partial, opened Tb.u4), P6_theory.md L623-L628.
- Measured: end losses against the aux rate and lr_M (MF3, 3 seeds); one-step parts at the tuned pair on CE states 150 / 500 (DF70) and at smoke size on MSE and CE state 150 (DF65, DF28). None reads the end loss from a one-step quantity.
- Tasks: Tb (tb_ce run; tb_ce_k300 and tb_mse not run), Tb.u1 (no run in done.txt). The note asks no run, so nothing is re-made.

## Row
- R-H0p PASS: nothing about the best step, R or training is claimed; Muon is a reference, no ranking.
- R-H0b+ N/A: no estimator.
- R-H2 PASS: Phi_1 and line quantities named; no estimate taken for a theory object.
- R-H11 PASS with W1: 1-seed and preliminary labels present; F17's seed count is wrong.
- R-H12 PASS with W2: facts cited by id and path; request files by path and line.
- R-H14 PASS: a deferral with revive triggers, no new attempt.
- R-H15 PASS: difference 5 is carried: R8 and R11 keep their REQUESTED bullets (knowledge/SUMMARY.md L76-L77, muon/SUMMARY.md) with stated triggers; W3, W4 on their completeness.
- R-S1 PASS. R-S2 PASS apart from W1.

## Findings (WORDING or follow-up detail; none blocks: no number here changes the deferral)
- W1 (item 4): "F17 ... SOAP, 3 seeds" is wrong. F17 has two admissible seeds (5, 7); seed 6 is not admissible. Write "2 admissible seeds".
- W2 (item 3): 1.359131e-04 - 6.723992e-04 = -5.3649e-04, so -5.365e-4, not -5.366e-4 (from DF70's printed digits).
- W3 (Active / Lookups): the open P6_aux WHY-OPEN pair (active/gates/notes/P6_theory.md L627-L628, TEST = Tb) asks about the tuned aux rate and is not named; DF70 keeps it open until k = 300. Name it beside Tb.
- W4 (Reading rule): T3 covers the lr_M x aux interaction on BENCH2 (R11) but not the aux rate's dominance there (R8's own difference). Add it to T3.
- W5 (Done means): "the Tb.u1 scorer adds s*_{a|mu} to the two facts" has no carrier: Tb.u1's contract (md5 7a66ed13) does not ask it and facts are written by the knowledge role. When Tb.u1's facts are written, the knowledge role computes it from the printed a_a, c_mua, c_aa; an OWED line naming that would keep it from being lost.

QUOTE: bs_optimizer/theory/inbox/Tb.u4.md | R8's end-loss part and R11's rest stay **requested** (not closed, not answered).
QUOTE: bs_optimizer/knowledge/facts/F17.md | CE, rate 0.025; seeds 5, 7 admissible, **seed 6 not admissible**

## Revision audit: knowledge, dispatcher fork, job 20261214-034330_Tb.u4_audit_c693 (HEAD 36bdefd)
CONTRACT: bs_optimizer/theory/inbox/Tb.u4.md, contract_md5 c8b204254e55876a7807a771cd8542af (md5sum checked). Not the author. Whole contract re-read, not only the two changed lines.

### RULINGS (best_step/BEST_STEP.md, verbatim as quoted in the contract)
- "Anything about more than one step or about the final loss." (§8, not proved)
- Obeyed: the end-loss dependence is left unexplained and requested; one-step numbers are read as one-step numbers.

### First item, R-H0b: PASS. No fact and no unfacted log links either rate to the end loss; no run or product is asked for
INDEX.md and ASSETS.md as read by the expert this fork holds, plus the INDEX tail at HEAD. Opened: MF3, DF70, node/tb_mse.log, the RUNS.md tb_mse row, done.txt, theory/inbox/Tb.u1.md, Tb rev 2.2 L3, THEORY.md L157-L159 and L848 at 2684b2b.
tb_mse finished at 03:43:39 (done.txt L243, exit=0), after the revision (40a5582, 03:43:09). It has no fact yet. It prints OUTCOME mse (c) (log L91), so T1 does not hold and the deferral stands.

### Row
- R-H0p PASS: nothing about the best step, R or training is claimed; Muon is a reference, no ranking.
- R-H0b+ N/A: no estimator.
- R-H2 PASS: Phi_1 and line quantities are named.
- R-H11 PASS: seed counts and preliminary labels present; the F17 citation of the earlier version is gone (W1 closed).
- R-H12 PASS with W2: facts by id and path, request files by path and line.
- R-H14 PASS: a deferral with revive triggers, no new attempt.
- R-H15 PASS: R8 and R11 keep their REQUESTED bullets (knowledge/SUMMARY.md L76-L77, muon/SUMMARY.md L17-L18).
- R-S1 PASS. R-S2 PASS with W6.

### Findings (all wording or follow-up detail; none changes the deferral)
- W2 (item 3, still open): 1.359131e-04 - 6.723992e-04 = -5.3649e-04, so -5.365e-4, not -5.366e-4.
- W3 (still open): the P6_aux WHY-OPEN pair (active/gates/notes/P6_theory.md L627-L628, TEST = Tb) is not named under Active.
- W4 (still open): T3 covers the lr_M x aux interaction on BENCH2 (R11), not the aux rate's dominance there (R8).
- W5 (still open): s*_{a|mu} "recorded in their facts" has no carrier in Tb.u1's contract; the knowledge role computes it from the printed a_a, c_mua, c_aa when it writes the tbu1 facts.
- W6 (item 2): "the whole of the lr_M x aux interaction" is c_mua at order 1 (Phi_1) only; the real-loss interaction measured by DF70 and tb_mse holds higher orders too.
- W7 (Active; R-H0b): "MSE full-size states have not run" is out of date (tb_mse, above): at states 150 / 500 dec(d) - dec(d_mu) is -0.1861 and -0.0122 (log L66, L79; 1 seed, preliminary, no SE of the difference), the same sign as item 3 on CE. DF65 (MSE smoke) is also not named. Tb.u1 has no run in done.txt ("running" means the task, not a run).

QUOTE: bs_optimizer/theory/inbox/Tb.u4.md | R8's end-loss part and R11's rest stay **requested** (not closed, not answered).
VERDICT: PASS
DECISION: whether a separate task on the rate dependence over training is opened now, or R8's end-loss part and R11 stay requested with stated revive triggers
