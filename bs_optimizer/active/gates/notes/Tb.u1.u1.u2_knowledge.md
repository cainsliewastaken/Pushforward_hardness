# Tb.u1.u1.u2: knowledge audit (dispatcher fork of the knowledge expert, job 20261214-063854_Tb.u1.u1.u2_audit_f0fc, HEAD 197422d4)
CONTRACT: bs_optimizer/theory/inbox/Tb.u1.u1.u2.md, contract_md5 2a7f9203180a4932e2622677098a4fa4 (md5sum checked). Not the author. No signature line: the verdict goes in the job's record.

## RULINGS (BEST_STEP, the ones the contract touches)
- "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." (§1) Obeyed: the conditional and joint multipliers are marked order 1; no input constant.
- "Anything about more than one step or about the final loss." (§8) Obeyed: no statement links a one-step multiplier to the 600-step loss; no run.

## First item, R-H0b: nothing is run or made; the link is not measured (PASS)
INDEX.md and ASSETS.md searched by what was measured. End loss against the two rates: MF3. One-step parts on MSE: DF71, DF85; on CE: DF70, DF76, DF84. DF85 already records the aux multiplier with the Muon part taken (0.421, 0.428); no fact holds the Muon multiplier with the aux part taken (0.099, 0.294), which is new arithmetic on DF85. tbu1_ce has not run (node/done.txt holds tbu1_mse only). Products: none new; Tb.u1's MSE output reused.

## Numbers checked
- DF85 L11-L20: the alone ratios, c_mua, the two-scale factors. tbu1_mse.log matches DF85's table.
- Conditional: (0.566448-0.530392)/0.363271 = 0.0993; (1.59748-0.530392)/2.53528 = 0.421; (0.0389065-0.031263)/0.0260207 = 0.294; (0.105457-0.031263)/0.173438 = 0.428.
- Joint: 0.920484x1.20265 = 1.107, 0.43753x1.20265 = 0.526; 0.976064x0.886605 = 0.865, 0.432096x0.886605 = 0.383. Common multiplier = s_line(d) 0.481, 0.501.
- Real loss on F (DF85 dec_F at s=1): dec(d)-dec(d_a) = -0.131, -0.0049; dec(d)-dec(d_mu) = -0.186, -0.0122.
- c_mua/a_mu = 0.94, 0.80. results.json md5 a19427d4 as DF85.

## Row
- R-H0b+: N/A, nothing is estimated in a design.
- R-H2: PASS. Order-1 ratios and line optima are labelled; no estimate is read as R.
- R-H11: PASS: MSE, seed 5, two states, one step, preliminary, stated.
- R-H12: PASS. Numbers trace to DF85 (run tbu1_mse, commit dbbe9abb) with results.json and log paths.
- R-H14: PASS. First contract on this difference; no move, no new run.
- R-H15: PASS with W1. The end-loss part stays requested (R8, R11); knowledge/SUMMARY.md L77-L79 and L105 keep their covers.
- R-S1: PASS. R-S2: PASS with W2.

## Findings (wording and merge follow-ups; none changes the decision or a number)
- W1. DF71 L33 and knowledge/SUMMARY.md L77 read "on MSE the per-step line scale accounts for the tuned aux rate to a factor 2" from the aux part ALONE (s_line 0.608, 0.690). By this note's own premise (Proposition 5.12c) the dependence on that rate is the conditional one, 0.421 / 0.428 (order 1, 1 seed), which is outside the rule's [0.5, 2]. The pre-registered reading stands as scored; its scope must be said. The note's "Done means" for knowledge names only the s=1 line: the merge also carries this into DF71 and SUMMARY L77.
- W2. "(T1), (T5) cannot fire" holds while Tb stays done; closed/INDEX.md L39 gives Tb a revive condition (same wording point as W3 of the Tb.u6.u1 knowledge audit).
- W3. The row label "other part taken at the tuned rate" means the call's step (the tuned rate after linear decay, DF85 rate lines), not the initial rate.

QUOTE: bs_optimizer/theory/inbox/Tb.u1.u1.u2.md | **There both parts are longer than their one-step best, at both states.** The Muon part is not shorter.
QUOTE: bs_optimizer/theory/inbox/Tb.u1.u1.u2.md | Closed as decided from saved output. No design takes a rate from Muon

## Verdict
VERDICT: PASS
