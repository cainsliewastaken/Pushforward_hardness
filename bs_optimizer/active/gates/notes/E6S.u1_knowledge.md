# E6S.u1: knowledge audit (dispatcher fork of the knowledge expert, job 20261214-070824_E6S.u1_audit_ea78, HEAD ee43e8e3)

contract_md5 ff77d45eda8c0fe86c990c9c2c543db3

QUOTE: bs_optimizer/theory/inbox/E6S.u1.md | No correction of the diagonal-form reading is pursued and no run is made. A CE design that needs r reads it in M by section 4

DECISION: how DERIV's data-per-step choice gets r: by correcting the diagonal-form reading, or by reading the step's metric itself

RULINGS (best_step/BEST_STEP.md, the ones the submission touches): §1 "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." §1 "No distributional form (no Gaussian) is assumed. No per-mode trust levels." §8 "Anything about more than one step or about the final loss." Obeyed: one step, order 1, weight basis, no kernel-mode, training or end-loss statement; the constant divisor is refused.

## First item, R-H0b: PARTLY_MEASURED, as the submission states (PASS)
DF89 holds the size of the ratios on CE (rm, r0, per metric) and leaves the why unread. DF23 holds R_W on MSE with λ̂ for G (another quantity); DF38 records the gap. INDEX.md and ASSETS.md hold no h_s/h_n split and no design-side reading of r in M. The saved table e6s_ce.json (ASSETS row, DF89) is reused; no run, no new asset. e6s_mse has since run (done.txt L288, exit 0) and has no fact yet: that fact is owed by this role's fact job, not by this submission.

## Checks
- e6s_ce.json md5 5fdb8046 matches.
- Section 2 table recomputed from the N and rm lines of node/e6s_ce.log: h_n = 17.94 / 13.46 / 9.66 / 16.98 / 10.88, h_s = 32.5 / 40.7 / 19.0 / 43.6 / 27.4, h_s/h_n = 1.81 / 3.02 / 1.97 / 2.57 / 2.52. All match, and h_s/h_n equals DF89's rm P̃ ÷ M.
- Quoted ratios 1.812–3.023 and 1.438–1.984 (SE 0.06 at a2 k60) match DF89 and the log.
- Section 4: with Ju_a, Ju_b from independent halves about m⁻, the two readings have means tr(MΣ) and sᵀMs for s = x − m⁻, so their ratio is rm (noise-to-prior, Theorem 5.7), the r of the named decision.
- e6s_mse.log, for the record: rm P̃ ÷ M 3.517 (k100), 1.127 (k300); rm I ÷ M 0.9596, 0.8842; rules 1 and 2 as on CE.

## Findings (none blocks; no number or decision changes)
- W1, L17 and L50: "r_M" means two ratios. Proposition 5.10's r (cited at L17 and in THEORY L539) is r0 = noise ÷ signal xᵀMx; DF89 and section 4 use rm, noise about the prior. The stand-in sentence (unweighted within a factor 2) holds for rm only. For r0 the log gives I ÷ M = 1.78 / 2.15 / 1.73 / 2.12 / 1.90: above 2 at a1 k100 and a2 k60. State "rm (noise-to-prior); not for r0".
- W2, Lookups L62: add the code commit of the run (1eb9c091; bench/e6s.py md5 0fa29e91, DF89) (R-H12).
- W3, L27 and L34: say that the five states share the fresh batches and pool halves, so "all five" is not five independent readings (DF89).
- W4, L23–L34: "curvature of H" for a Gauss–Newton form (R-S1: Gauss–Newton is not "curvature").
- W5, L53: "no number is claimed before e6s_mse" is out of date (see Checks; revive T2 is not met).
- W6, L36 and L55: the [open] why has no trigger (T1, T2 do not cover it). Declined reason to record: no decision reads it, since r is read in M. The knowledge/SUMMARY.md bullet ending "COVERED: E6S" no longer covers the why; this role restates that ending at its merge of this result.

## Row
- R-H0b+ N/A: the section 4 estimator has no reading yet; the submission requires it to be printed beside a split-pool rm_M at its first use.
- R-H2 PASS: numbers match the run log; h_s/h_n is an identity, the why is left [open].
- R-H11 PASS: CE, five states, 1 seed, preliminary, single-problem.
- R-H12 PASS with W2 (run log, JSON and md5 named).
- R-H14 PASS: new item opened by difference 1 of records/facts/e6s_ce.json; no move.
- R-H15 PASS: no comparison between optimizers; the metric difference keeps its cover per W6.
- R-S1 FAIL (soft): W4. R-S2 PASS with W1.

VERDICT: PASS
R-H0b: PARTLY_MEASURED
ROW: PASS
