# SOAP: summary (regenerated from the facts (`knowledge/facts/`, `Area: soap`) by the knowledge admin, 2026-11-30)

Use this page to find things; take every number from the fact it cites [F1c, F16]. Every fact here except F24 and F25 is on one problem (the set-up facts FL1 and KG1–KG3 are in `knowledge/setup/SUMMARY.md`): one synthetic bench, CE and MSE as two losses on it; the flop convention is fact FL1 in `knowledge/facts/FL1.md` [F1c, FL1, F24, F25].

## Other problems (BENCH2 pins; preliminary, not tuned)

- On CIFAR-100, FineWeb-Edu and KS_var, published SOAP at the untuned rate 0.003 ran 30 steps (seed 5): held-out 4.508384, 8.372066 and 23.720036, set as reproduction pins; these are not tuned references [F24]. A second run on the same GPU matched all three, 4.508384, 8.372066 and 23.720036 [F25].

## What it is and what it does on the bench

- Published SOAP, unmodified, is the project's baseline; it is judged by end loss ÷ floor after 600 steps, on CE and on MSE [F1c].
- Its step uses a bias-corrected first moment $m$ of the batch gradients [F4], averaged with $\beta_1=0.9$ [F9], and a per-direction step size $\eta p$ in its own basis, whose directions are weight-basis modes [F6, F9].
- Tuned rates at 3 seeds: CE 0.025 (mean 1.3419); MSE 0.015 (mean 10.88), which F1c labels preliminary [F1c].
- The tuned rates have full provenance (start and end blocks identical) [F1c].
- The seed-5 MSE values at rates 0.003, 0.1 and 0.3 were not rerun in F1b; they are saved in `bso_soap_mse.json` and match F1c [F1, F1c].
- Every fact except F1c and F14–F17 is from one seed (seed 5), so it is preliminary; F4, F6 and F7 are also from one state, and F8 from one draw per state [F4, F6, F7, F8, F14, F16].
- F18 and F19 are from one seed and one state (CE θ_150, rate 0.025), and F20 from one seed and two states (θ_150, θ_500), preliminary; their region is the root-test estimate of R at order 32, not R [F18, F19, F20].
- F10–F13 are from one seed and one state (CE θ_150, the tuned rate 0.025), so they are preliminary; they are the first root-test facts [F10, F11, F12, F13].
- Under the one-step measurement rule (theory/THEORY.md §8 (formerly ESTIMATORS E12)), F18–F20's one-step decreases have no SE over F's sequences, so every comparison read from them is not decided under E12; F8's, F11's and F12's ratios to SOAP's decrease are a readout only [F18, F19, F20, F8, F11, F12].
- E12's default resolvability floor for a one-step decrease is KG1's, about 1e-4 nat (a contract parameter) [KG1].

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
- MSE, rate 0.01, steps 25–105 (preliminary, 1 seed; membership in R not checked): the line optimum s_A is 3.24–4.44 times SOAP's step, so the step was short of it, not long; the earlier 0.017–0.47 were the line grid's cap [DF83, F3].
- MSE 300 (one draw, preliminary): SOAP's own one-step decrease was negative [F8].
- At CE states, directions that use more data get many times SOAP's one-step decrease (one draw per state, preliminary): `soapP_L` 6.1 / 70 / 21 / 29 and the stand-in `lbmin` 9.3 / 107 / 37 / 46 at CE 50 / 150 / 300 / 500; these ratios are a readout only under E12 [F8].
- Caveat on that line: the 1024-sequence gradient behind `soapP_L` and `lbmin` uses 32× the data, which memory does not give, and `lbmin` is capped by the linearised estimate of R, so it is not the best step [F8].
- At CE θ_150, rate 0.025 (preliminary): SOAP's one-step decrease is 3.616e-4 nats on F on the TF32-drawn sets of F13, and 3.2356e-4 on the FP32-drawn sets of F18; its change on D (+1.3e-5 / −2.97e-6) has no reliable sign [F13, F18, KG2].
- At that state, directions on 1024 sequences capped at 0.999 of the linearised edge lower $L_F$ far more. The capped `ceiling` step lowers it by 0.10764 nats (297.7× SOAP's, the A1 K4 definition, not the F8 quantity) and pcg2 by 0.0940 (260.0×); the ratios are a readout only under E12. Neither point has been checked against R (exact source zeros), and both use 32× the data [F11, F12, F8].
- Those ratios are large partly because SOAP's decrease at this state is small; the absolute decreases are the headline numbers [F13].
- One state (preliminary, log not saved): the component of $m-\bar g$ along $\bar g$ is −1% to −8% of $|\bar g|$ per tensor, which F4 reads as staleness [F4].
- MSE failures in time (one seed per pair, preliminary): the failing run stays on the early plateau, for example seed 6 at 100.04 against 36.07 at step 100, with no upward move in steps 10–150, and the failure is not monotone in the rate (seed 5: 10.9529 at 0.03, 14.5319 at 0.02) [F14].
- At CE θ_150 (preliminary), SOAP's one-step decrease on F is 3.2356e-4 against 0.10045 at the lowest-$L_D$ point found inside the root-test estimate, a ratio of 0.0032 (a readout only); that run was INCONCLUSIVE, and with no SE over F the comparison is not decided under E12 [F18].

## Other measurements (preliminary)

- Measured gain along SOAP (the pooled weight-basis estimator, a stand-in, not Theorem 12's per-kernel-mode $\chi_k$), from step 105: CE (rate 0.02) 0.046–0.224, MSE (rate 0.01) 0.077–0.681, against SOAP's fixed $1-\beta_1=0.1$ [F5].
- Maximum $\eta p\lambda$ (noise-inflated): CE (rate 0.02) 0.015–4.04; MSE (rate 0.01) 1.0–29.2, with 29.2 at step 125 [F9].
- On the diagonal quadratic model, which failed validation at one state, SOAP's average is stable for $\eta p\lambda<38$, and with transport only for $\eta p\lambda<2$ [F9, F6, OH4].
- The diagonal (weight-basis) order-1 model has the wrong sign for 2 of 3 steps at one state [F6, OH4].
- Within that failed diagonal model, SOAP's per-direction step is far shorter than the model's optimum: the weighted quantiles of $x_k$ are 0.0125 / 0.023 / 0.044 / 0.081 / 0.14 [F7].
- Weighted log-log slopes against $\lambda$ at that state: $\varsigma^2$ 0.98, $\bar g^2$ 1.10, $x$ 0.44, $\chi$ 0.07 [F7].
- Root test against the linearised edge at CE θ_150 (one state): along pcg2, 0.999 of the linearised edge is outside the root-test estimate ($\hat\rho_D$ 0.8389 / 0.8394, stable). At the capped `ceiling` step the position is undetermined ($\hat\rho_D$ 1.0125 / 0.9184, 9.3% apart, over the 5% tolerance) [F12, F10].
- For SOAP's own step on F, the root-test radius changes by 6.4% from order 24 to 32, over the 5% tolerance [F10].
- L-BFGS on $L_D$ from 0, from SOAP's step and from the capped `ceiling` step left the root-test estimate within its first 25 iterations in every run ($\hat\rho_D$ 0.20–0.21); R itself was not computed, so no interior or edge point of R was located [F12].
- `pcgB` with 1 / 2 / 8 iterations on the batch gradient gets less with more iterations at CE 150 / 300 / 500 and MSE 500, but is flat at CE 50 (2.0 / 2.0 / 1.7) and rises at MSE 150 (0.9 / 1.3 / 2.5) [F8].
- In the MSE failure pairs, SOAP's steps are outside the root-test estimate (an estimate of R, not validated this far out) on 0.993 of steps in both runs of 3 of 4 pairs; only at seed 6 is the fine run's median $m_B$ 0.837 [F15].
- CE, tuned rate, 3 seeds: the line optimum along SOAP's own step (a stand-in, membership in R not checked) exceeds the step from $k_x$ 495 on at every seed; the summed one-step estimate $G_{\rm tail}$ ÷ floor is 0.0342 / 0.0336 / 0.0382 [F16].
- Taking each step from 495 on at its one-step line optimum on fresh data raised the end loss: 1.3650 against 1.3604 (seed 5) and 1.3543 against 1.3486 (seed 7); seed 6 is not admissible [F17].
- At SOAP's own step at θ_150, the order-1 series misses the real loss by 3.21e-4 and order 2 by 3.20e-6 [F19].
- The ladder's order-1 rung lowers $L_F$ by 0.08980; orders 2 and 3 accepted no step from it, so the stop rule was not met; with no SE over F, comparisons with this decrease are not decided under E12 [F19].
- At CE θ_150 and θ_500 (1 seed), the information part of the one-step split is 0.06358 and 0.01931 nats against an operator part of 0.001126 (undetermined in sign; corner c is a stand-in) and 0.002847; the memory share is 0.954 in nats, 0.92–0.97 over corner c's uncertainty; with no SE over F, the information-against-operator comparison is not decided under E12, and the share is a readout only [F20].

- The gradient SOAP's memory reads (CE, rate 0.025, 1 seed, 6 states, preliminary): cos(m, $g_D$) is 0.048 / 0.049 / 0.009 / 0.075 / 0.121 / 0.160 at k 105 / 150 / 305 / 500 / 545 / 585, the same as F20 at θ_150 and θ_500; $|m|/|\bar g|$ is 0.49 to 2.01 and m's component along $\bar g$ is 0.020 to 0.484 of $\bar g$; the noise share of its error in the step's metric rises from 0.1092 to 0.9777; F4's along-$\bar g$ reading does not agree with this and is open [F22, F20, DF81, F4].

- Cheap estimates of the edge against the order-32 pool-and-batch root test (estimate-relative, 1 seed, 5 states): on CE, k32 on the batch stays within [1/2, 2] at all 40 points (max 1.829); on MSE, along SOAP's step k32's median is 1.00 and max 4.532, while along the Gauss–Newton direction it reaches 75.84 at early states [F21].
- Rebuilding SOAP's own step at CE θ_150 depends on arithmetic precision (debug, preliminary, 1 state): 4.9% off in float32 without TF32, 2.8e-6 with TF32 as SOAP ran it [DF58].

## Interpretations (open; marked as interpretations in the facts)

- *Interpretation:* the MSE failures fit the steps that go far past the estimated edge early in MSE training, but this is not explained [F1c, F2].
- *Interpretation (one state):* the coupling between SOAP's basis directions through $G$ dominates, and the order-1 Gauss–Newton quadratic is adequate only at SOAP-sized steps [F6].
- *Interpretation (one state):* SOAP's global rate is limited by the coupled Gauss–Newton quadratic, which the diagonal cannot see, and the batch noise scales with the Gauss–Newton diagonal [F7].
- *Interpretation (one draw per state):* the quality of the gradient estimate dominates the per-step decrease; this is not universal (CE 50, MSE 150) [F8].
- *Interpretation (one state):* the linearised estimate of R tracks the root test at SOAP-sized steps and lies beyond the root-test estimate near the edge along pcg2 (ratio 1.19) [F12].

## Unexplained, and the open task that covers it

- MSE's abrupt, seed-dependent failures above about 0.02: A2 is done (branch C, mixed, preliminary) without explaining them, and its follow-ups have no task; no open task [F1c, F15].
- MSE steps far past the estimated edge early (`edge_lin` 59.6 at step 25, rate 0.01) that still lower the fresh loss: no open task (A2 is done) [F2, F3].
- At MSE 50, SOAP's step was 26× past the estimated edge, and every direction kept inside the estimated R got only 0.05–0.80 of SOAP's decrease: A2 (root-test radius along SOAP's steps) and A1 (R from the exact source zeros; the root test as a cross-check) [F8].
- How much of the attainable one-step decrease SOAP gets, split into information, operator and order: A1 stage 3 measured the information and operator parts at two CE states; the best step $d^*$ is not computed, and no task covers MSE or the order part [F8, F9, F20].
- Why the diagonal model fails, and how much the coupling matters at other states: on hold as OH4 [F6, OH4].
- Why the measured gain differs from the fixed $1-\beta_1$, and whether that matters: on hold as OH5 [F5, OH5].
- Why CE steps are too short late in training (from step 505): A5 (done) places the shortfall in the schedule's tail ($k_x$ 495 at the tuned rate), and taking the tail steps at their line optimum raised the end loss, so the shortfall is not a one-step design target as measured [F3, F16, F17].
- F4, F6 and F7 have no saved log, and F2–F9 have one seed: no task yet re-measures them as such [F4, F6, F7, F9].
- Why the root test at orders 24 / 32 is unstable along some directions (6.4% for SOAP's step on F, 9.3% at the capped `ceiling` step) and stable along pcg2 (a property of the estimator): task A1-T-asym was closed on the owner's decision, because R comes from the exact source zeros and the root test is a cross-check only; where R lies along these directions is for A1 stage 1b (R from the exact source zeros) and the rescoped A1-T-rootlin [F10, F12, C9].
- Why the root-test estimate is at or below the linearised estimate at CE θ_150 (ratio 1.19 along pcg2), while F2's order-8 batch values put it above, and whether F8's capped steps were inside R at F8's own states: task A1-T-rootlin (proposed; to be rescoped to compare the linearised edge with the exact source zeros) [F12, F2, F8].
- SOAP's change of $L_D$ at θ_150 differs in sign between the two set draws (+1.3e-5 in F13, −2.97e-6 in F18): it is below the set-to-set difference, so it is not read [F13, F18, KG2].
- Why fitting D outside the root-test estimate lowers $L_F$ much less than $L_D$, or raises it: the capped `ceiling` step lowers $L_D$ by 0.2104 and $L_F$ by 0.10764, and L-BFGS from it ends at $L_F$ 3.0601, against θ's 3.045327. No task yet [F11, F13].
- Why SOAP at its tuned rate stops at about 0.4 of the root-test estimate's edge along its own direction, while capped directions on more data get many times its decrease: A1 stage 3, after a point of R is located (stage 1b) [F10, F11, F12].
- Why the MSE failures are delayed plateau escapes with seed- and rate-dependent timing: A2 is done (branch C); no open task [F14, F15].
- Why the one-step tail estimate (0.0353 mean ÷ floor) and the end-loss effect of greedy tail steps (−0.0046 and −0.0057) disagree in sign: no task yet; BEST_STEP §8 covers nothing beyond one step [F16, F17].
- Why θ_150's $L_F$ is 3.045070 in F18 and 3.045327 in F13 at the same set seeds, and θ_500's $L_D$ 2.548147 against 2.549817: known gap KG2; until it is recorded, numbers from the two paths are not compared [KG2, F13, F18, F20].
- Whether orders 2–3 change the ladder's rung at θ_150: A1 stage 2 (orders 2 and 3 did not move) [F19].
- Corner c (residual 3.41 at θ_150, 0.77 at θ_500; m partly in the null directions of $G_D$) is a stand-in; O with a null-projected, converged solve is not yet measured: the task that would redo it (P5) is on hold by the owner [F20].
- At CE θ_150 (1 seed, one state, preliminary; CPU spot-check), SOAP's first moment m has a null-space part of about 8% of its norm (the installed projector removes 0.082 of ‖m‖), while g_D and corner d lie in range(G) to rounding; the sub-auditor's 2e-2 is not reproduced to 2 digits [F23].
