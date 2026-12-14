# E6S: closed audit (dispatcher fork of the closed expert, job 20261214-014539_E6S_audit_af41, HEAD 073c4c1)
Contract: bs_optimizer/active/inbox/2026-12-14_E6S.md, contract_md5 21bc4a493a23891e2fa4fa5b3bc25ada (md5sum checked). Verdict in the job's record.

## RULINGS (best_step/BEST_STEP.md, the ones the contract touches)
- §1: "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result."
- §1: "No distributional form (no Gaussian) is assumed. No per-mode trust levels."
- §8: "Anything about more than one step or about the final loss."
- Obeyed: order 1 and one step, stated (contract L5); no per-kernel-mode statement (L48); b* is a record only, labelled one-mode, A = 0 (L47); no training step.

## First item, R-H0c: not tried (PASS)
closed/INDEX.md and closed/SUMMARY.md read whole by the expert this fork holds (INDEX last changed at eb1ecf2). Searched closed/, active/, theory/, knowledge/ for a noise-to-signal ratio, an s' term, a split-half reading of the gradient noise, E6-RW, FU-T7b, E30.
- No closed or held item asks or settles it. OH1v5 (on hold) is the filter's propagation error on a training arm; OH5 (on hold) a measured gain in place of beta1; OH6 the derivative-of-the-gap solve. None reads r, R_W with G itself, or s'. No revive condition is met or due.
- Nearest measurements, none a duplicate: DF23 (R_W, MSE, window plug-ins, lambda-hat for G); DF42 (per-tensor tr Sigma / tr P, N_eff); DF43 (r inferred by fitting E6 to line-optimum decreases); theory/inbox/D4.u1.md (V, spread of the batch steps about the mean step in G). The source request (2026-12-01_1345) has no earlier contract.
- Not flawed by design: Proposition 5.10 defines r and s' and gives no value; "s' against r" is marked [open] in theory/THEORY.md.

## Row
- R-H0p PASS: reading rules choose which form of r is read and whether the factor (1 + s'/K) is kept; no bar; R not used; "not resolved" outcomes exist; nothing about training or more than one step.
- R-H0 PASS: Decision block (L9-L13) and Needed? block (L15-L23) present.
- R-H9 N/A: nothing moves to closed/.
- R-H14 PASS: first contract; FU-T7 -> E17 -> FU-T7b -> E30 (active/gates/FOLLOWUP_2026-12-01.md); no earlier move to return to.
- R-H5 PASS with W1, W2: Lookups (L77-L82) present. The seven state files under bso_BESTGAIN have the md5s of L27-L29 (md5sum). "bso_MSEgap_B states hold no basis Q" (L21) is correct: their 'basis' key holds nu, sig2q, lam, mh, mhc in that basis (bench/oh1.py save_state), and no Q. The departure from the source note's eight states is stated (L81).
- R-H1 PASS: r = N/S0 with W = P̃GP̃ and s' are Proposition 5.10's quantities with split-half estimators; the Sm form is named apart as the noise-to-prior ratio and G-bar (256 sequences) as a set.
- R-H3 PASS: order 1 and one step (L5); b* labelled one-mode, A = 0.
- R-H4 N/A: no comparison between optimizers.
- R-H11 PASS: "1 seed, one synthetic problem per loss: preliminary" (L5); W3.

## Findings (wording; none blocks)
- W1, L17: "any CE value of r ... are not measured". Model-inferred values of r at CE exist: DF43 (fresh-law r about 12 at θ_500; P7_theory.md also has r about 1.9 from the seen-batch fit), fits of E6 to capped line optima. They are not Proposition 5.10's trace form and are at other states, so nothing is reused. Say "no CE value of r in the trace form".
- W2, L80-L82: Lookups omits DF38 row 7 (the record of this gap) and theory/inbox/D4.u1.md (unaudited: V = spread of the batch steps about the mean step over the mean step's energy, in G, at four CE states of published SOAP; V/g^2 = 29, 24, 24, 22). V/g^2 has the mean step, not the full gradient, in its denominator, so it is a partial reading and not r. Cite it and set the two beside each other in the knowledge fact.
- W3, L26-L29: the states are on OH1 v4 design trajectories (arm 1 ppool, arm 2 const 0.1; DF3, DF4), not on a published SOAP trajectory. P̃ and r depend on the trajectory: say so in the labels and in the fact.

DECISION: which r DERIV's data-per-step choice reads (diagonal form or with G), and whether C/(1+r/K) is cited without the s' term at the oracle scale
QUOTE: bs_optimizer/active/inbox/2026-12-14_E6S.md | **R-H0c closed:** none. OH1v5 (on hold) is a training arm with a full GN transport, not this readout.
VERDICT: PASS (no must finding; W1-W3 wording)
R-H0c: not_tried
ROW: PASS

# E6S rev 2: closed audit (dispatcher fork of the closed expert, job 20261214-015159_E6S_audit_2a0f, HEAD 73428f7)
Contract: bs_optimizer/active/inbox/2026-12-14_E6S.md, contract_md5 ed29e98c258df0f1132a7683829880f4 (md5sum checked). The text above is the rev 1 audit.

## RULINGS (best_step/BEST_STEP.md, the ones the contract touches)
- §1: "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result."
- §1: "No distributional form (no Gaussian) is assumed. No per-mode trust levels."
- §8: "Anything about more than one step or about the final loss."
- Obeyed: one step, order 1, no step taken; no per-kernel-mode statement; b* stays a one-mode record.

## What rev 2 changes (diff against rev 1 read)
- The integrity check redraws the training pool and takes rows (k-1)*32 to k*32 (bench/oh1.py L908 reads the same rows; bench/bestgain_save.py L274 draws the pool by bso.make_pool). The saved xe, ye are used only for the overlap check.
- Reading rule 3, the Why question, the precision line and the s' predictions read s' itself: the left-out factor 1+s'/K is at most 1.1 when s' is below 0.1.

## First item, R-H0c: not tried (PASS)
closed/ changed since the rev 1 audit by one new line, CR56 (INDEX, README, SUMMARY; on hold, never run: alignment of the carried prior m- at BGPRIOR's states). It asks neither r nor s', and its condition (BGPRIOR DONE) is not met. Rev 2 adds no new quantity or run, so the rev 1 search stands: no closed or held item asks or settles this question; DF23, DF42, DF43 and theory/inbox/D4.u1.md are neighbours, none a duplicate.

## Row
- R-H0p PASS on the whole contract: the reading rules choose a form of r and whether the factor (1+s'/K) is kept; no bar; R not used; unresolved outcomes exist.
- R-H9 N/A. R-H14 PASS: rev 2 is new content, no directory move. R-H4 N/A.
- R-H5 PASS (W2). R-H1 PASS: the redrawn batch is the one behind nu, and r, s' are Proposition 5.10's quantities. R-H3 PASS (W4). R-H11 PASS: 1 seed, preliminary (W3).

## Findings (wording; none blocks; W1-W3 of rev 1 were not applied in rev 2)
- W1, L18: "any CE value of r" is not measured. DF43 has model-inferred r at CE (not the trace form, other states). Say "no CE value of r in the trace form".
- W2, L80: Lookups omits DF38 row 7 (the record of this gap) and theory/inbox/D4.u1.md (unaudited, partial reading in G).
- W3, L25-L30: the states lie on OH1 v4 design trajectories (DF3, DF4), not on published SOAP's. Say so in the labels and in the fact.
- W4, L16: the oracle-scale form C(1+s'/K)/(1+r/K) is a ratio of expectations (theory/THEORY.md L489 marks it a truncation). Name the truncation.

DECISION: which r DERIV's data-per-step choice reads (diagonal form or with G), and whether C/(1+r/K) is cited without the s' term at the oracle scale
QUOTE: bs_optimizer/active/inbox/2026-12-14_E6S.md | **R-H0c closed:** none. OH1v5 (on hold) is a training arm with a full GN transport, not this readout.
VERDICT: PASS (no must finding; W1-W4 wording)
R-H0c: not_tried
ROW: PASS
