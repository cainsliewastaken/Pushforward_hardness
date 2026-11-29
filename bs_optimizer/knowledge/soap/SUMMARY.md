# SOAP: summary (regenerated from `FACTS.md` by the knowledge admin, 2026-11-28)

Use this page to find things; take every number from the fact it cites [F1c].

## What it is and what it does on the bench

- Published SOAP, unmodified, is the project's baseline; it is judged by end loss ÷ floor after 600 steps, on CE and on MSE [F1c].
- Its step uses a bias-corrected first moment $m$ of the batch gradients [F4], averaged with $\beta_1=0.9$ [F9], and a per-direction step size $\eta p$ in its own basis, whose directions are weight-basis modes [F6, F9].
- Tuned rates at 3 seeds: CE 0.025 (mean 1.3419); MSE 0.015 (mean 10.88), which F1c labels preliminary [F1c].
- The tuned rates have full provenance (start and end blocks identical) [F1c].
- The seed-5 MSE values at rates 0.003, 0.1 and 0.3 were never rerun and have no saved log [F1, F1c].
- Every fact below except F1c is from one seed (seed 5), so it is preliminary; F4, F6 and F7 are also from one state, and F8 from one draw per state [F4, F6, F7, F8].
- F10–F13 are from one seed and one state (CE θ_150, the tuned rate 0.025), so they are preliminary; they are the first root-test facts [F10, F11, F12, F13].

## Strengths (measured)

- CE rate is well located: paired by seed, 0.025 beats 0.02 by 0.0063 and 0.03 by 0.0076, on all three seeds [F1c].
- CE, rate 0.02, steps 105–405 (preliminary): SOAP's step is near its line optimum (a stand-in, not the best step): `s_line` 0.59–1.33, and SOAP gets 0.50–1.00 of the decrease at `s_line` [F3].
- CE, rate 0.02 (preliminary): after the first steps it stays inside the estimated edge of R (an estimate, not R): `edge_lin` 1.41 at step 5, 0.30 at step 105, 0.05 at step 505 [F2].
- At the tuned CE rate (state θ_150, preliminary), SOAP's step is inside the root-test estimate (a cross-check, not R) on both sets: $1/\hat\rho$ is 0.3906 / 0.4087 on D and 0.3819 / 0.4079 on F at orders 24 / 32, about 0.4 of the distance to the estimated edge; R from the exact source zeros is not yet computed there [F10].
- At that step, the linearised rate (0.396) and the root test agree: the ratio is 0.99 / 1.03 at orders 24 / 32 [F12].
- One state (CE, rate 0.02, step 105; preliminary, log not saved): the averaged gradient is closer to the full-data gradient than the batch gradient is, $|m-\bar g|^2/|\hat g-\bar g|^2=0.20$ [F4].
- Same state (preliminary, log not saved): the order-1 full Gauss–Newton quadratic predicts SOAP's own one-step decrease within about 7% (measured +5.95e-3, predicted +5.52e-3) [F6].

## Weaknesses (measured)

- MSE fails abruptly above about 0.02: the mean end ÷ floor is 10.88 at 0.015, 19.67 at 0.025 and 43.65 at 0.05, and single runs jump to 1.6–5.9× their loss at the next rate down [F1c].
- The MSE failure depends on the seed: seed 6 is at 8.70 at rate 0.025 and 25.57 at 0.03; seed 7 is at 12.00 at 0.02 and 27.11 at 0.025 [F1c].
- CE, rate 0.02, from step 505 (preliminary): SOAP's steps are too short; `s_line` is 1.9 up to 8, the grid top [F3].
- MSE, rate 0.01, steps 25–105 (preliminary): `s_line` 0.017–0.47, so the step was 2–60× longer than its line optimum [F3].
- MSE 300 (one draw, preliminary): SOAP's own one-step decrease was negative [F8].
- At CE states, directions that use more data get many times SOAP's one-step decrease (one draw per state, preliminary): `soapP_L` 6.1 / 70 / 21 / 29 and the stand-in `lbmin` 9.3 / 107 / 37 / 46 at CE 50 / 150 / 300 / 500 [F8].
- Caveat on that line: the 1024-sequence gradient behind `soapP_L` and `lbmin` uses 32× the data, which memory does not give, and `lbmin` is capped by the linearised estimate of R, so it is not the best step [F8].
- At CE θ_150, rate 0.025 (preliminary): SOAP's one-step decrease is 3.616e-4 nats on F, and on D the loss rises by 1.3e-5 [F13].
- At that state, directions on 1024 sequences capped at 0.999 of the linearised edge lower $L_F$ far more. The capped `ceiling` step lowers it by 0.10764 nats (297.7× SOAP's, the A1 K4 definition, not the F8 quantity) and pcg2 by 0.0940 (260.0×). Neither point has been checked against R (exact source zeros), and both use 32× the data [F11, F12, F8].
- Those ratios are large partly because SOAP's decrease at this state is small; the absolute decreases are the headline numbers [F13].
- One state (preliminary, log not saved): the component of $m-\bar g$ along $\bar g$ is −1% to −8% of $|\bar g|$ per tensor, which F4 reads as staleness [F4].

## Other measurements (preliminary)

- Measured gain $\chi$ along SOAP, from step 105: CE (rate 0.02) 0.046–0.224, MSE (rate 0.01) 0.077–0.681, against SOAP's fixed $1-\beta_1=0.1$ [F5].
- Maximum $\eta p\lambda$ (noise-inflated): CE (rate 0.02) 0.015–4.04; MSE (rate 0.01) 1.0–29.2, with 29.2 at step 125 [F9].
- On the diagonal quadratic model, which failed validation at one state, SOAP's average is stable for $\eta p\lambda<38$, and with transport only for $\eta p\lambda<2$ [F9, F6, OH4].
- The diagonal (weight-basis) order-1 model has the wrong sign for 2 of 3 steps at one state [F6, OH4].
- Within that failed diagonal model, SOAP's per-direction step is far shorter than the model's optimum: the weighted quantiles of $x_k$ are 0.0125 / 0.023 / 0.044 / 0.081 / 0.14 [F7].
- Weighted log-log slopes against $\lambda$ at that state: $\varsigma^2$ 0.98, $\bar g^2$ 1.10, $x$ 0.44, $\chi$ 0.07 [F7].
- Root test against the linearised edge at CE θ_150 (one state): along pcg2, 0.999 of the linearised edge is outside the root-test estimate ($\hat\rho_D$ 0.8389 / 0.8394, stable). At the capped `ceiling` step the position is undetermined ($\hat\rho_D$ 1.0125 / 0.9184, 9.3% apart, over the 5% tolerance) [F12, F10].
- For SOAP's own step on F, the root-test radius changes by 6.4% from order 24 to 32, over the 5% tolerance [F10].
- L-BFGS on $L_D$ from 0, from SOAP's step and from the capped `ceiling` step left the root-test estimate within its first 25 iterations in every run ($\hat\rho_D$ 0.20–0.21); R itself was not computed, so no interior or edge point of R was located [F12].
- `pcgB` with 1 / 2 / 8 iterations on the batch gradient gets less with more iterations at CE 150 / 300 / 500 and MSE 500, but is flat at CE 50 (2.0 / 2.0 / 1.7) and rises at MSE 150 (0.9 / 1.3 / 2.5) [F8].

## Interpretations (open; marked as interpretations in the facts)

- *Interpretation:* the MSE failures fit the steps that go far past the estimated edge early in MSE training, but this is not explained [F1c, F2].
- *Interpretation (one state):* the coupling between SOAP's basis directions through $G$ dominates, and the order-1 Gauss–Newton quadratic is adequate only at SOAP-sized steps [F6].
- *Interpretation (one state):* SOAP's global rate is limited by the coupled Gauss–Newton quadratic, which the diagonal cannot see, and the batch noise scales with the Gauss–Newton diagonal [F7].
- *Interpretation (one draw per state):* the quality of the gradient estimate dominates the per-step decrease; this is not universal (CE 50, MSE 150) [F8].
- *Interpretation (one state):* the linearised estimate of R tracks the root test at SOAP-sized steps and lies beyond the root-test estimate near the edge along pcg2 (ratio 1.19) [F12].

## Unexplained, and the open task that covers it

- MSE's abrupt, seed-dependent failures above about 0.02: active task A2 [F1c].
- MSE steps far past the estimated edge early (`edge_lin` 59.6 at step 25, rate 0.01) that still lower the fresh loss: active task A2 [F2, F3].
- At MSE 50, SOAP's step was 26× past the estimated edge, and every direction kept inside the estimated R got only 0.05–0.80 of SOAP's decrease: A2 (root-test radius along SOAP's steps) and A1 (R from the exact source zeros; the root test as a cross-check) [F8].
- How much of the attainable one-step decrease SOAP gets, split into information, operator and order: A1 stage 3; the best step $d^*$ has not been computed yet [F8, F9].
- Why the diagonal model fails, and how much the coupling matters at other states: on hold as OH4 [F6, OH4].
- Why the measured gain differs from the fixed $1-\beta_1$, and whether that matters: on hold as OH5 [F5, OH5].
- Why CE steps are too short late in training (from step 505): no task yet [F3].
- F4, F6 and F7 have no saved log, and F2–F9 have one seed: no task yet re-measures them as such [F4, F6, F7, F9].
- Why the root test at orders 24 / 32 is unstable along some directions (6.4% for SOAP's step on F, 9.3% at the capped `ceiling` step) and stable along pcg2 (a property of the estimator): task A1-T-asym was closed on the owner's decision, because R comes from the exact source zeros and the root test is a cross-check only; where R lies along these directions is for A1 stage 1b (R from the exact source zeros) and the rescoped A1-T-rootlin [F10, F12, C9].
- Why the root-test estimate is at or below the linearised estimate at CE θ_150 (ratio 1.19 along pcg2), while F2's order-8 batch values put it above, and whether F8's capped steps were inside R at F8's own states: task A1-T-rootlin (proposed; to be rescoped to compare the linearised edge with the exact source zeros) [F12, F2, F8].
- Why SOAP's step lowers $L_F$ by 3.616e-4 but raises $L_D$ by 1.3e-5 at the same state: no task yet; repeating at seeds 6 and 7 (A1) would show whether this is sampling noise [F13].
- Why fitting D outside the root-test estimate lowers $L_F$ much less than $L_D$, or raises it: the capped `ceiling` step lowers $L_D$ by 0.2104 and $L_F$ by 0.10764, and L-BFGS from it ends at $L_F$ 3.0601, against θ's 3.045327. No task yet [F11, F13].
- Why SOAP at its tuned rate stops at about 0.4 of the root-test estimate's edge along its own direction, while capped directions on more data get many times its decrease: A1 stage 3, after a point of R is located (stage 1b) [F10, F11, F12].
