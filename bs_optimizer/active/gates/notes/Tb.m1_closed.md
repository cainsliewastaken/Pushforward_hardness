# Tb.m1: closed audit (dispatcher fork of the closed expert, job 20261214-035854_Tb.m1_audit_1001, HEAD cbd53ff)
CONTRACT: bs_optimizer/active/inbox/2026-12-14_Tb.m1.md, contract_md5 c0f6ce8641418cf29fa869a04c3ed3ee (md5sum checked, 100 lines). Not the author. No signature line: the verdict goes in the job's record.

## RULINGS (best_step/BEST_STEP.md md5 3840590332a7191c9955fa8656912262, verbatim)
- L9: "The only cap is the edge of $R$. There is no ball, damping, radius, fraction or trust level, and no frozen kernel; nothing is truncated." Obeyed: the 0.999 guard is the labelled line guard; order 1 and K = 32 are labelled stand-ins.
- L21: "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." Obeyed: the 0.5 threshold is a disclosed reading convention, not an input of a theory object (L50).
- L191: "Anything about more than one step or about the final loss." Obeyed: L77.

DECISION: per group of Muon's step, whether a per-group rule in our design must change the operator, the information, both or either

## First item, R-H0c: NOT_DONE_BEFORE
- closed/INDEX.md: L26 (P5, revived as q1.r1) and F20 split SOAP's step, not Muon's groups. No closed, on-hold or retired line splits a Muon group into information and operator. Tb itself measured the groups' fractions and left the two unseparated (DF71 L31).
- knowledge/INDEX.md: no fact holds K10 or K01 for Muon. Nearest active item: D1 rev 2.7 (c2_op of Muon's polar step on the matrix block against its own memory, CE, states 150 and 500), signed, d1_repro_r27 run, d1_ehat not run. It is CE, has no information corner and no aux group, so it does not settle this question (finding 2).
- Not flawed by design: theory gives the split's form (Proposition 5.3), not its sizes.
- Assets re-hashed: the two Muon states, r_mu, r_a, g_D and results.json at 150 and 500 match the md5s at L16.

## Row
- R-H0p PASS: order-1 stand-ins, one step, no ranking, no bar; Muon's step is decomposed, not judged.
- R-H9 PASS: no closure; every outcome (L72-L76) keeps both directions open.
- R-H14 PASS: new item, no STATUS.json history.
- R-H5 PASS with finding 2: Decision, Needed? and Lookups present; the cited lines (closed/INDEX.md L26, DF71 L31) check.
- R-H1 FAIL (finding 1): v_x as written has the wrong sign.
- R-H3 PASS: order 1, block restriction, CG 250, K = 32 named.
- R-H4 PASS: published Muon at MF3's pair, muon.py 94073fa1.
- R-H11 PASS: 1 seed, MSE, preliminary (L100).

## Findings
1. MUST. L30: "v_x = -(CG, 250 iterations, on G_xx v = -g_hat)" is +G^+ g_hat, an ascent direction: the solution of G v = -g_hat is already the descent step (bench/stepgap.py cg(p, x, g) solves G d = -g, the convention of r_x at L20). Coded as written, K01 is at or below zero whatever the operator, reads "below 0.5", and P3 holds by construction; no gate (L40-L45) checks v_x and the cap flag does not mark a line that ends at the grid's low end. Fix: v_x = the 250th CG iterate of G_xx v = -g_hat_x (cg with right-hand side g_hat_x), no further sign; print g_hat_x . v_x < 0.
2. Wording. L94-L95: name D1 rev 2.7 (planned c2_op for Muon on the matrix block, CE, own memory) under Lookups and say what differs (MSE, information corner, aux group); "first split of Muon's parts" stays true.

QUOTE: bs_optimizer/active/inbox/2026-12-14_Tb.m1.md | v_x = −(CG, 250 iterations, on G_xx v = −ĝ_x)
QUOTE: bs_optimizer/bench/stepgap.py | """(Preconditioned) conjugate gradients for G d = -g from d = 0
QUOTE: bs_optimizer/knowledge/facts/DF71.md | so information and operator are not separated

## Verdict
R-H0c: NOT_DONE_BEFORE
VERDICT: BLOCK

# Tb.m1: closed audit of the revision (dispatcher fork of the closed expert, job 20261214-040734_Tb.m1_audit_ff80, HEAD 56bc440)
CONTRACT: bs_optimizer/active/inbox/2026-12-14_Tb.m1.md, contract_md5 f5efcc2fcdc291a213f52ce98cf5a8a6 (md5sum checked, 102 lines, read whole). Not the author. No signature line: the verdict goes in the job's record.

## RULINGS (best_step/BEST_STEP.md md5 3840590332a7191c9955fa8656912262, verbatim)
- L9: "The only cap is the edge of $R$. There is no ball, damping, radius, fraction or trust level, and no frozen kernel; nothing is truncated." Obeyed: the 0.999 guard is the labelled line guard; order 1, K = 32, CG 250 and 6 projection rounds are labelled stand-ins (L30, L102-L103).
- L21: "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." Obeyed: 0.5 is a disclosed reading convention (L52).
- L191: "Anything about more than one step or about the final loss." Obeyed: L79.

DECISION: per group of Muon's step, whether a per-group rule in our design must change the operator, the information, both or either

## First item, R-H0c: NOT_DONE_BEFORE
- closed/INDEX.md read whole: L26 (P5, revived as q1.r1) and F20 split SOAP's step; no closed, on-hold or retired line splits a Muon group into information and operator. DF71 L31 leaves the two unseparated.
- Nearest planned item: D1 rev 2.7 readout (2), Q_op for Muon's polar step on the matrix block against its own memory (knowledge/ASSETS.md L245, d1_ehat_r27, planned, not run). CE, no information corner, no aux group, so it does not settle this question.
- Not flawed by design: Proposition 5.3 gives the split's form, not its sizes.

## Earlier findings of job 20261214-035854_Tb.m1_audit_1001
- Finding 1 (sign of v_x): fixed. L30 takes the CG iterate of G_xx v = -Pi_x g_hat_x with no further sign, which matches bench/stepgap.py cg (solves G d = -g); gate 7 (L47) checks that v_x descends for its own right-hand side.
- Finding 2 (D1 rev 2.7 under Lookups): not applied (L96). Wording, not blocking.

## Row
- R-H0p PASS: whole contract re-read; order-1 block stand-ins, one step, no ranking, no bar; each reading states that other operators are not tested (L53-L56).
- R-H9 PASS: no closure; every outcome (L74-L78) keeps both directions open.
- R-H14 PASS: new item, no earlier move to repeat.
- R-H5 PASS with the wording finding: Decision, Needed? and Lookups present; the revive state of P5 is q1.r1 (closed/INDEX.md L26) and the contract names it (L17, L96).
- R-H1 PASS: v_x is the descent solve on the step's own information; make_project(keep=) exists (bench/d1_scale.py L224, L250); K is Tb's quantity.
- R-H3 PASS: order 1, block restriction, CG 250, 6 rounds, K = 32 named.
- R-H4 PASS: published Muon at MF3's pair, muon.py md5 94073fa1 (re-hashed).
- R-H11 PASS: 1 seed, MSE, state 150 record only, preliminary (L58, L102).

## Findings
1. Wording. L96: add D1 rev 2.7 (planned Q_op for Muon on the matrix block, CE, own memory) under Tried before and say what differs (MSE, information corner, aux group). Apply with the next structural revision.

QUOTE: bs_optimizer/active/inbox/2026-12-14_Tb.m1.md | The iterate is itself the descent step, with no further minus sign
QUOTE: bs_optimizer/bench/stepgap.py | """(Preconditioned) conjugate gradients for G d = -g from d = 0
QUOTE: bs_optimizer/knowledge/facts/DF71.md | so information and operator are not separated

## Verdict
R-H0c: NOT_DONE_BEFORE
VERDICT: PASS

# Tb.m1: closed audit of the launch-check revision (dispatcher fork of the closed expert, job 20261214-070413_Tb.m1_audit_69e4, HEAD 145c95ff)
CONTRACT: bs_optimizer/active/inbox/2026-12-14_Tb.m1.md, contract_md5 f4ba905c08e56598f72c38cc76924e19 (md5sum checked, 104 lines, read whole). Not the author. No signature line: the verdict goes in the job's record. Reading only; nothing run.

## RULINGS (best_step/BEST_STEP.md, verbatim as quoted and hashed in the section above)
- L9: "The only cap is the edge of $R$. There is no ball, damping, radius, fraction or trust level, and no frozen kernel; nothing is truncated." Obeyed: the 0.999 guard is the labelled line guard; order 1, K = 32, CG 250 and 6 projection rounds are labelled stand-ins.
- L21: "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." Obeyed: 0.5 is a disclosed reading convention.
- L191: "Anything about more than one step or about the final loss." Obeyed: contract L81.

DECISION: per group of Muon's step, whether a per-group rule in our design must change the operator, the information, both or either

## First item, R-H0c: NOT_DONE_BEFORE
- Changes against the version passed at 56bc440 (git diff): header note, the Proposition 5.3 line numbers (THEORY.md L485-L491, checked), the Launch paragraph, the RUN label tbm1_gpu2 in the RUN PLAN and the four PREDICT lines. Question, object, gates, reading rule and prediction ranges are unchanged.
- tbm1_gpu2 is not a repeat: tbm1_gpu ended exit=3 before any computation (node/tbm1_gpu.log L2, done.txt), no bso_Tbm1 directory, knowledge line NOT-A-RESULT. tbm1_smoke_cpu passed with the lock check stubbed and is not rerun.
- closed/INDEX.md lines changed since 56bc440: none splits a Muon group into information and operator. The new Tb line (done at (c), no per-group design task from Tb) does not close this question: its ruling (closed/inbox/2026-12-14_0530_active_Tb-k300-ruling.md L11) keeps a per-group rule open and names Tb.m1 as the MSE split.

## Row
- R-H0p PASS: whole contract re-read; order-1 block stand-ins, one step, no ranking, no bar.
- R-H9 PASS: no closure; every outcome keeps both directions open.
- R-H14 PASS: no move between directories.
- R-H5 PASS with the wording finding below.
- R-H1 PASS: Object unchanged; tb_m1.py md5 1ad505c4 (unchanged, as stated). The Launch cause checks against bench/wrap_common.sh wc_check_runq and node/swarm/run_task.py runq_lock; run_task sets GATE to the task id and runs check_repro.
- R-H3 PASS. R-H4 PASS: published Muon inputs unchanged. R-H11 PASS: 1 seed, MSE, preliminary.

## Findings
1. Wording, not blocking (carried from the section above, still not applied): Tried before does not name D1 rev 2.7 (planned Q_op for Muon on the matrix block, CE, own memory). It does not settle this question (CE, no information corner, no aux group).

QUOTE: bs_optimizer/active/inbox/2026-12-14_Tb.m1.md | the question, object, reading rule and prediction ranges are unchanged.
QUOTE: bs_optimizer/active/inbox/2026-12-14_Tb.m1.md | The rerun is `tbm1_gpu2`, with the same output directory (never created).
QUOTE: bs_optimizer/closed/inbox/2026-12-14_0530_active_Tb-k300-ruling.md | a per-group rule stays open (Tb.m1 drafts the MSE operator/information split)

## Verdict
R-H0c: NOT_DONE_BEFORE
VERDICT: PASS
