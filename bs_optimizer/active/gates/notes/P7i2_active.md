# P7i2 — active admin note (am3, signer fork; not the proposer)
RULES_AT: 1708912 HEAD: e8962f3 FRAME_DIFF: read (CHARTER appendix: one login node; Login-GPU runs as a class; D6 rev 4 / no drop; step-back only for loops; structural changes after a pass; derive, don't recombine; workers as forks)
CONTRACT: bs_optimizer/active/inbox/2026-11-30_1745_active-admin_P7i2-lag-convergence-why-rev1.md
DECISION: how DERIV S1/S3 (rev 1.6, L40, L107) values a lagged operator estimator
AUTHOR: active_admin:am3-proposer (fork)
QUOTE: bs_optimizer/active/inbox/2026-11-30_1745_active-admin_P7i2-lag-convergence-why-rev1.md | So the non-convergence is (H1) failing for the lagged right-hand side, not (o)
QUOTE: bs_optimizer/active/inbox/2026-11-30_1745_active-admin_P7i2-lag-convergence-why-rev1.md | This task reads no residual trend; it measures the floor directly by LSQR.

R-H0p: PASS. Readings in BEST_STEP terms:
- u_L = −G_{k−L}⁺Pḡ is a stand-in (lagged operator, CHARTER L393). It is labelled one, never the theory's kernel (L22: the kernel at the end of the step binds the theory, not this design object).
- The (H1) diagnosis reads E9/E11 (x ∈ range(G)) and makes no claim about R or the best step. The run reads no step against R.
- No §8 claim: one-step, fixed states. No bar, no distributional form, no partial sum as a result.
- The overflow (o) is excluded by the code path, not by prediction (L37). That is the right reading of a code fact.
R-H00: PASS.
- Next decision (L7): whether DERIV values a lagged Ĝ⁺ (refresh L) with the O3/E11 operator term only, or with an additional non-range (information-type) loss growing with L. It also sets whether D5 can be revived.
- Live now: DERIV rev 1.7's S1 carries refresh L ("[model: cost amortised over L steps]", rev 1.7 L42), and its missing M-op row values operator estimators by cos²_G at a common ḡ (rev 1.7 L100). Whether the lag costs range is an input to both.
- Precision: a factor of 2 on f_L, and its side of 0.05 (the run's CG tolerance, a sourced constant). This is in proportion.
- Effort: small. Step 1 is a free log table; step 2 ≈ 35 min.
- Stop condition: stated (L10).
- am2's miss is not repeated: L49 "This task reads no residual trend; it measures the floor directly by LSQR."
R-H0a–c (proposer check) and Needed?: PASS.
- The block is present (L12–22).
- Spot-checked against `$SCRATCH/hn_logs/bso_P7r5_item2/item2.log`:
  - L30: "k=500 L=0 solve: 663 iterations … true residual 0.04998, (H1) ratios phi 0.0913". The contract says 628–663 iterations, ≈ 0.05, φ 0.086–0.091; it matches.
  - L139: "k=500 L=30 … 'no r at cap 32', 'u_L solve not converged (cap, true residual 1.84)'". It matches L16.
  - L186: "k=550 L=0 … phi 0.0903". It matches.
- R-H0c: P7 rev 5.1 item 2 measured r(L), not (H1). Correct.
R-H5: PASS.
- Not a repeat: P7 item 2 measured r(L); P4 is merged into P7; A1-T-rootlin is the root-test estimator (unrelated).
- DERIV's M-op is not contracted, and this task feeds it.
- Lookups present (L46–51).
R-H6: PASS, as an interim why-task. Theory: E9/E11 (H1); LSQR's minimum-norm residual as the non-range fraction.
- Disclosed, underived constants: the (a)/(b) reading thresholds "≥ 2×" (matches the factor-2 precision), "within a factor of 1.25", and the projection depths 6/20/50. They are not labelled as underived, and the result is not labelled conditional on them → WORDING W1.
R-H8: PASS.
- Predictions are numeric (L37–40).
- Cost: 4 L × (≤ 2000 it × 2 products × 0.11 s ≈ 7.3 min) + replays ≲ 35 min, ≈ 2e14 flops. Checked against P7_theory.md L719's 0.10–0.11 s/it as cited.
- Question the next design needs: DERIV S1/S3, D5.
R-H10: PASS.
- Step 1 is CPU, seconds.
- Step 2 is on the login-GPU lane (CHARTER "Login-GPU runs as a class"), coordinator-scheduled, after RHOFIX's install and the code audit (L44). One login node.
R-H13: PASS, via the lane wrapper ("the lane's check_repro, then runq", CHARTER Login-node GPUs). WORDING W2: say REPRO OK in the pre-run line.
R-H14: PASS. P7 is on_hold_inconclusive with revive trigger "if a design reuses a lagged operator (D5) or needs L" (STATUS). DERIV S1's refresh L is a design needing L, so the trigger is met. Also new: method (LSQR) and quantity (f_L). Not a stuck loop.
R-S3: PASS. One log script, then one lane.
Findings:
- W1 (WORDING): label the 1.25 factor and the 6/20/50 depths as disclosed design constants, and the (a)/(b)/mixed result "conditional on them".
- W2 (WORDING): REPRO OK in the pre-run line.
- W3 (WORDING): DERIV is now rev 1.7 (fab36b41). Re-cite its line numbers (refresh L at L42, M-op at L100).
- W4 (WORDING): name the data set ḡ(θ_k) is computed on, and label f_L as conditional on that fixed vector.
- FLAG for the theory row, not judged here: the LSQR stop rule ("‖Δres‖ < 1e-3 relative over 100 iterations", L28) stops on a slow plateau. LSQR's residual is non-increasing, so a stopped f_L is an upper bound. Near-null (small but non-zero) eigendirections converge slowly, and that is exactly the (a)/(b)/near-null ambiguity. Is the stop rule's error stated against the factor-2 precision and the 0.05 side (R-H2a)?
ROW: PASS
SIGN gate=P7i2 role=active rule=R-H00 verdict=PASS by=active_admin:am3 contract_md5=0bdad002ffce6e6481fbfd931f923994 runs=d41d8cd98f00b204e9800998ecf8427e items=R-H00,R-H0p
SIGN gate=P7i2 role=active rule=ROW verdict=PASS by=active_admin:am3 contract_md5=0bdad002ffce6e6481fbfd931f923994 items=R-H0a,R-H0b,R-H0c,R-H5,R-H6,R-H8,R-H10,R-H13,R-H14,R-S3
CONSOLIDATED: PENDING (theory, closed, knowledge)
