# SOAP: summary (regenerated from `FACTS.md` by the knowledge admin, 2026-11-28)

Use this page to find things; take every number from the fact it cites [F1c].

## What it is and what it does on the bench

- Published SOAP, unmodified, is the project's baseline; it is judged by end loss ÷ floor after 600 steps, on CE and on MSE [F1c].
- Its step uses a bias-corrected first moment $m$ of the batch gradients [F4], averaged with $\beta_1=0.9$ [F9], and a per-direction step size $\eta p$ in its own basis, whose directions are weight-basis modes [F6, F9].
- Tuned rates at 3 seeds: CE 0.025 (mean 1.3419); MSE 0.015 (mean 10.88), which F1c labels preliminary [F1c].
- The tuned rates have full provenance (start and end blocks identical) [F1c].
- The seed-5 MSE values at rates 0.003, 0.1 and 0.3 were never rerun and have no saved log [F1, F1c].
- Every fact below except F1c is from one seed (seed 5), so it is preliminary; F4, F6 and F7 are also from one state, and F8 from one draw per state [F4, F6, F7, F8].

## Strengths (measured)

- CE rate is well located: paired by seed, 0.025 beats 0.02 by 0.0063 and 0.03 by 0.0076, on all three seeds [F1c].
- CE, rate 0.02, steps 105–405 (preliminary): SOAP's step is near its line optimum (a stand-in, not the best step): `s_line` 0.59–1.33, and SOAP gets 0.50–1.00 of the decrease at `s_line` [F3].
- CE, rate 0.02 (preliminary): after the first steps it stays inside the estimated edge of R (an estimate, not R): `edge_lin` 1.41 at step 5, 0.30 at step 105, 0.05 at step 505 [F2].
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
- One state (preliminary, log not saved): the component of $m-\bar g$ along $\bar g$ is −1% to −8% of $|\bar g|$ per tensor, which F4 reads as staleness [F4].

## Other measurements (preliminary)

- Measured gain $\chi$ along SOAP, from step 105: CE (rate 0.02) 0.046–0.224, MSE (rate 0.01) 0.077–0.681, against SOAP's fixed $1-\beta_1=0.1$ [F5].
- Maximum $\eta p\lambda$ (noise-inflated): CE (rate 0.02) 0.015–4.04; MSE (rate 0.01) 1.0–29.2, with 29.2 at step 125 [F9].
- On the diagonal quadratic model, which failed validation at one state, SOAP's average is stable for $\eta p\lambda<38$, and with transport only for $\eta p\lambda<2$ [F9, F6, OH4].
- The diagonal (weight-basis) order-1 model has the wrong sign for 2 of 3 steps at one state [F6, OH4].
- Within that failed diagonal model, SOAP's per-direction step is far shorter than the model's optimum: the weighted quantiles of $x_k$ are 0.0125 / 0.023 / 0.044 / 0.081 / 0.14 [F7].
- Weighted log-log slopes against $\lambda$ at that state: $\varsigma^2$ 0.98, $\bar g^2$ 1.10, $x$ 0.44, $\chi$ 0.07 [F7].
- `pcgB` with 1 / 2 / 8 iterations on the batch gradient gets less with more iterations at CE 150 / 300 / 500 and MSE 500, but is flat at CE 50 (2.0 / 2.0 / 1.7) and rises at MSE 150 (0.9 / 1.3 / 2.5) [F8].

## Interpretations (open; marked as interpretations in the facts)

- *Interpretation:* the MSE failures fit the steps that go far past the estimated edge early in MSE training, but this is not explained [F1c, F2].
- *Interpretation (one state):* the coupling between SOAP's basis directions through $G$ dominates, and the order-1 Gauss–Newton quadratic is adequate only at SOAP-sized steps [F6].
- *Interpretation (one state):* SOAP's global rate is limited by the coupled Gauss–Newton quadratic, which the diagonal cannot see, and the batch noise scales with the Gauss–Newton diagonal [F7].
- *Interpretation (one draw per state):* the quality of the gradient estimate dominates the per-step decrease; this is not universal (CE 50, MSE 150) [F8].

## Unexplained, and the open task that covers it

- MSE's abrupt, seed-dependent failures above about 0.02: active task A2 [F1c].
- MSE steps far past the estimated edge early (`edge_lin` 59.6 at step 25, rate 0.01) that still lower the fresh loss: active task A2 [F2, F3].
- At MSE 50, SOAP's step was 26× past the estimated edge, and every direction kept inside the estimated R got only 0.05–0.80 of SOAP's decrease: A2 (root-test radius along SOAP's steps) and A1 (R by the root test) [F8].
- How much of the attainable one-step decrease SOAP gets, split into information, operator and order: A1 stage 3; the best step $d^*$ has not been computed yet [F8, F9].
- Why the diagonal model fails, and how much the coupling matters at other states: on hold as OH4 [F6, OH4].
- Why the measured gain differs from the fixed $1-\beta_1$, and whether that matters: on hold as OH5 [F5, OH5].
- Why CE steps are too short late in training (from step 505): no task yet [F3].
- F4, F6 and F7 have no saved log, and F2–F9 have one seed: no task yet re-measures them as such [F4, F6, F7, F9].
