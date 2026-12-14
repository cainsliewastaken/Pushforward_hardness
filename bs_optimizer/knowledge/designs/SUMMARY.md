# Our designs and design-task runs: summary (regenerated from the facts (`knowledge/facts/`, `Area: designs`) by the knowledge admin, 2026-12-01)

Use this page to find things; take every number from the fact it cites [DF1, DF2]. Every fact here is single-problem (one synthetic bench, CE and MSE as two losses), one seed unless stated, and preliminary; every ρ̂ is an estimate, never R; gains are weight-basis stand-ins, never Theorem 12's χ_k [DF1, DF9].

## Gain at a shared prior (BESTGAIN rev 1.5)

- CE, three OH1 v4 arm-1 states: ĝ beats g = 0.1 at all three, by −0.00792 (SE 0.00076), −0.00304 (SE 0.00066) and −0.000132 (SE 2.6e-5); the argmin is the grid's top g = 1 at all three, so the per-step best gain is censored at 1, not located [DF1].
- CE, the sign of J̄(0.1) is a readout: point means +5.3e-5 / +2.46e-4 / +1.51e-4 with no saved SE [DF1].
- CE, the carried prior's direction u(0): η̂* mean/SE −2.57 / −6.34 / −1.36, resolved negative at k = 60 and k = 100 only [DF1].
- MSE, two arm-1 states: ĝ beats g = 0.1 by −0.6583 (SE 0.0648) and −0.01712 (SE 0.00201); argmin 0.62 (unresolved) at k = 100 and g†_step in [0.45, 0.55] at k = 300; 81 of 176 cells cap-set at k = 100 [DF2].
- Both grids missed their predictions; the cause under test is the prior m⁻, not the gain target (open; R14 in `knowledge/SUMMARY.md`) [DF1, DF2].
- The replays reproduced OH1 v4's logs exactly (CE arms 1 and 2, MSE arm 1; worst relative difference 0) [DF3, DF4].
- MSE, the loss-weighted one-step gain target at arm 1's states is 0.659 / 0.569 / 0.225 at k = 60 / 100 / 300 (bootstrap sd over directions 0.003–0.005); at k = 300 it is about half of ppool's 0.468 and still above 0.1 [DF22, DF23].
- MSEgap arm B, one step at shared MSE states, each gain with its own memory: the fixed gain's step decreases more at k = 60 and 100 (−1.0626, SE 0.027; −1.8044, SE 0.013) and the derived gain's at k = 300 and 500 (+0.015621, SE 0.0017; +0.0092863, SE 0.0011); open, R14 [DF24].
- MSEgap arm A: arm 1's gain levels replayed as a fixed schedule end at 11.6658 against arm 1's 11.3533 and the fixed gain's 3.9891, so on MSE seed 5 the level of the gain, not its per-step noise, carries the gap [DF26].
- OHCE, CE, 3 seeds: the fixed gain is lower at k = 100 (mean +0.0352, SE 0.0097, 3/3 seeds) and the gap closes by the end (+0.0043, SE 0.0163); open, R14 and R10 [DF25].

## The scale's numerator (D3, D6)

- D3, six states along published SOAP CE: η*_B is cap-set at every state (raw 3.716 to 103.4) and its step raises the F loss at every state; the self-projection numerator is the established cause (5.7–17.6) [DF10].
- D6, 64 batches at θ_150 and θ_500: the arms are cap-set on most batches (k = 150 64 / 60 / 64 / 60 of 64) and raise the F loss, dec_a −0.01571 (SE 0.0017) and −0.05845 (SE 0.0025); branch (C) [DF9].
- D6 why-test, 4 batches: with the independent numerator η_D no arm is capped (0/4 per arm) and every arm lowers the F loss (+0.00249 to +0.00831 at k = 150); η_self/η_D is 4.4 to 13.6 [DF6].
- At η_D the transport arms (b) decrease more than (a) at 4/4 batches in every pair, about 3–15% of dec_a at k = 150; no SE, a readout [DF6].
- D4 at CE θ_150 stopped by its designed INVESTIGATE before any arm was compared: the oracle x on D has a half-split error 0.3338 of |x̃| against the 0.1 stop, and cos(m⁻, x) is −0.1229; routed to D4 rev 2.3 [DF21].

## Step scale of a batch step (D4, D4.u1)

- At four CE states of published SOAP (1 seed, preliminary, oracle) the line scale of the mean step, c*, is past twice the batch steps' line scale at k = 150 (c*/s_b = 2.232), where Φ₁ and the real loss rise; the spread V of the batch steps about the mean step falls from 1.232 to 0.097 by k = 550 [DF64, DF63].
- At each arm's own batch line scale Φ₁ on D (not the real loss, no SE) puts the 5W coupled gain ahead of the pooled gain at three states and behind at k = 550 [DF64].
- On squared error with the real loss at each arm's own batch line scale (1 seed, preliminary, oracle), the 5W gain's decrease exceeds the pooled gain's by 0.121003, 0.0629059, 0.00539478, 0.00557038 at k = 150, 300, 500, 550; the 20 % rule is undecided at the three late states, to be settled by more states or a larger D; the 5W gains are the ones solved for c*, not for these scales [DF93].
- At the same states and SOAP's scale the gain, equal on all tensors, that maximises the Φ₁ decrease on D is 0.32948, 0.348104, 0.426054, 0.501466, above the fixed 0.1 and the one-block pooled gain at every state; the pooled gain's Φ₁ contrast with 0.1 is positive at k = 150, 300 and negative at k = 500, 550 [DF67].

## Lag error of the operator (P7i2)

- At θ_500 the lag error ê at τ = 1e-6 is 0.0008430959320752901 / 0.1254536329230441 / 0.5552342023428534 / 0.9302367013592233 at L = 0 / 5 / 10 / 30; the side-of-0.2 decision was not delivered (W12 excluded every τ = 1e-4 side); these are 6-projection-round readings, not ê(L); covered by P7i2 [DF5, DF72].
- At θ_400 (p7i2_solve_k400_t6, τ = 1e-6) no ê(L) is resolved at L = 5, 10, 30: ê falls with the projection rounds (L = 5: 0.6875242485123686 at 6, 0.32665944028628713 at 200; L = 10: 0.8868270630924272, 0.7336689369152681), while every CG leg is a tol stop [DF72].
- With a direct projection at the same state (p7i2m1_dproj) ê is 0.2938423327777931 at L = 5 and 0.7065828205531401 at L = 10 (1 seed, 1 state, preliminary; order-1 readout, Gauss–Newton stand-in) [DF100].
- P7 rev 5.1 item 2, the run before P7i2: 4 of 15 lagged-operator solves converge, no lag's r(L) is resolved, and the design lag falls back to L = 10; covered by P7i2 [DF27].

## Gain-readout bias checks (T6BIAS, T6BIASMSE)

- CE, 3 seeds: d = bias_lw − m is +0.03056 (SE 0.00664), resolved one-sided: the CE miss is the comparator, not the estimator [DF15].
- MSE, 2 seeds, k ≤ 100: not resolved (matched median mean −0.03019, SE 0.01308, 1 dof); the seed-6 bias_lw recomputes to −0.0505 against the logged −0.0648 because the two scripts mask non-finite rows differently (two definitions of one readout, neither shown in error; R17) [DF13].
- MSE at k ≤ 52 (a different phase): not used by theory [DF14].
- The readout's own small-window bias is small: jackknife medians −0.0001 to −0.0084 by phase, while the logged b is positive (+0.0001 to +0.0259) [DF16]; on the CE logs the bootstrap bias is −0.00172 (SE 0.00047), outcome A [DF18].
- At χ = 0.05 the clip alone biases the estimator by up to +0.0473 (T = 3, synthetic), and the bootstrap recovers only 0.18–0.44 of it; at χ ≥ 0.3 the gap is at most 0.0022, the basis of the 0.003 floor [DF17, DF18].
- The clip touches at most 0.8% of the S-weight on CE and MSE seed 5, but 0.124 (r > 0.9) at MSE seed 6 [DF19].

## State replays

- D3, D6 and S5COMMON replays of published SOAP CE seed 5 matched F20's θ_150 and θ_500 exactly and saved states for later readouts [DF7, DF8, DF11, DF12].
- D4's replay reproduced F1c's held-out 3.050064564 at k = 150 and saved four states [DF20].

## OH1-r3 (per-direction and per-step pooled gains, 2026-11-29) and the P3 model checks

- OH1-r3 step 1, CE, 3 seeds, gain = pi1 (the per-direction clipped single-reading stand-in): every arm ends at 1.4406–1.4977 end/floor, mean 1.4681 (arm 1) and 1.4673 (arm 2), about +0.1262 above published SOAP per step; the cost-cut arm differs from arm 1 by −0.0008 (se 0.0046) and the lean twins by σ_r 0.0030; explained by theory as the estimator [DF48].
- With the per-step pooled gain in place of pi1 (arm 9, seed 5) the same design ends at 1.3741, against 1.4971; the logged pooled gain is below 0.15 at 24 of 50 checkpoints after k = 100 (min 0.033), not "0.15–0.27"; why it ends above OH1 v2's fixed-gain arm is open [DF46].
- Reading the scale on the training batch (arm 10, xsep = 0) changes the end by +0.0016 (1.4987), within σ_r [DF47].
- P3's model checks (CPU, not bench data): under the Gaussian model `pi1` sits at mean χ̂ 0.363–0.373 when every true gain is 0; over five laws the clipped single-reading weight at χ = 0 spans 0.3227–0.4899 (within-batch), so no single-law constant carries to the bench [DF45, DF44].

## Timing and pre-run checks, and the reading at SOAP's flops

- OH1-r3 timing check, CE seed 5, 100 steps (preliminary, stand-in, 1 seed): finite in all three arms, F/step 8.883 / 6.633 / 6.013 as counted; the logged per-direction pi1 gain (mean χ̂ 0.4388–0.4907) is far above F5's pooled 0.046–0.224, which the clipped single-reading estimator explains [DF55].
- OH1 v4 timing check, CE seed 5, 100 steps (preliminary, stand-in, 1 seed): finite, F/step 252.5 / 248.0 / 248.5, cap-set on 27 / 39 / 25 of 100 steps [DF60].
- OH1 v4 timing check, MSE seed 5, 100 steps (preliminary, stand-in, 1 seed): finite, F/step 1077.6 / 1073.2 / 1073.6, mostly the pool root test (844.6), cap-set on 91 / 90 / 92 of 100 steps; the derived gain's median 0.7127 was not investigated before the 600-step arms; why the batch-to-pool root-test ratio was smaller than guessed is requested [DF61].
- OH1 v4 read at SOAP's flop total (3.75e+11, diagnostics charged; preliminary, stand-in): CE 2.677–2.824 end/floor (arms 1, 2; seeds 5–7) and MSE 172.4–180.5 (seeds 5, 6); the CE values are about the loss at step 10 and each MSE value is an interpolation before step 10, so the reading reflects the logged per-step cost (CE 253.4 and 248.9, MSE 1085.6 and 1081.1 F/step) and says nothing about the design's accuracy per flop; no reading at design-only cost exists [DF56].

## Debug checks and on-hold inputs

- A1-T-asym check, CE θ_150 pilot coefficients (preliminary, stand-in, 1 seed): the decaying/growing call passes 3 of 5 named points, the class and 24→32 ratio checks fail (2 of 7 each); the question was closed on the owner's decision [DF57, C9].
- Rebuilding published SOAP's step at CE θ_150 (debug, 1 state): 4.9% off in float32 without TF32, 2.8e-6 with TF32, 10.5% with the operator applied in TF32, 3.0e-4 in float64, so rebuild it in SOAP's own arithmetic [DF58].
- A5 tail estimate from the F3 diagnostic logs, CE rate 0.02 (debug, stand-in, 1 seed): G(k ≥ 505) = 0.067444 nats = 0.0366 × floor from 5 checkpoints; replaced by F16 [DF59, F16].
- OH1v5 item 0 on OH1 v4 arm-1 logs (CPU debug, stand-in, unaudited): the memory filter's late propagation error q̂ is positive beyond 2 SE at CE seeds 5–7 and MSE seeds 5, 6; q̂/ΣS̄ is 0.0100–0.0142 on CE and 0.1248–0.1858 on MSE, resting on half the network or less at some seeds; CE is not resolvable under the rev 2.4 SE rule, MSE lacks a third seed, and the task is on hold [DF62].

## E9 projection distance (E9R)

- The installed 6-round E9 projection is up to 0.0108678 from its limit on D1's right-hand sides (SOAP's m at CE θ_150), with e_12/e_6 = 0.754, so the remedy is a direct projection, not more rounds (1 seed, two states, preliminary) [DF66].
- On MSE (seed 6, 7 states, preliminary) the known null set removed by a direct solve still leaves corner c unsolved at 7 of 7 states; the largest δ6 = |P6m − P∞m|/|P∞m| is 0.00885, and κ of m and g_D is larger in the failing SOAP run than in the fine run at 3 of 3 matched calls [DF92].
- On MSE at seed 7 (10 states, preliminary) the failing SOAP run's own step lowers the scoring set less than the fine run's at 4 of 5 matched calls, s_A is at least 1 at 9 of 10 states, and corner c is unsolved at 10 of 10 [DF99].
- E9R.u1 (CE, 1 seed, two states, preliminary): with real batch gradients SOAP's memory still loses a larger null share than Muon's (0.10203 against 0.0561802; 0.0315278 against 0.0172738), but the run halted at Verification 2 on SOAP's rows, so no factor is named; the smaller D̄ of SOAP comes from its shorter memory window, which outweighs its larger steps [DF103].

## Published Muon's step split by group (Tb; full size on CE, smoke on MSE)

- Smoke at state 150, CE (smoke sizes; not a T-b measurement), scored held: Muon's s = 1 step raised the smoke-F loss as an overshoot of a downhill direction (s = 1 is about 1.94 times d's line optimum; unresolved at smoke size), not an uphill direction and not the uphill-prior finding of DF1; share_μ and interaction/dec are ratios over a denominator that crosses zero and carry no meaning; both restricted rays were unconverged (residual 0.166 / 0.171); replay exact, NONFINITE 0; theory's gaps G1–G3 went to active [DF28].
- Smoke at state 150, MSE (smoke sizes; not a T-b measurement; not yet scored): Muon's s = 1 step lowers the smoke-F loss (dec(d) 0.2268) but is longer than its line optimum (s_line 0.5822), the aux part likewise (0.5469) and the Muon part shorter (1.601); both restricted rays converged and are cap-set [DF65].
- Full size, CE (`tb_ce`, 1 seed, preliminary): at states 150 and 500 Muon's s = 1 step is longer than the line optimum of the whole step (s_line 0.3522, 0.5287) and of its aux part (0.3625, 0.7202) and shorter than that of its Muon part (1.343, 1.25); at 150 it raises the F loss (dec(d) -1.502938e-02, sd 0.00186); the two parts are not additive; all four restricted rays are unconverged and cap-set; outcome (c), `tb_ce_k300` not run [DF70].
- Tb.u5 (CE, saved output, preliminary, not like for like): a step is short of its line optimum iff the decay factor φ is below η†/η0; at states 150 / 500, η†/η0 is 0.395 / 0.316 for published SOAP and 0.264 / 0.088 for Muon; the level is not derived [DF75].
- Tb.u7 (MSE, saved output, preliminary, not like for like): η†/η0 is 1.39 / 1.63 for published SOAP (rate 0.01) at steps 145, 165 and 0.36 / 0.084 for Muon at states 150 / 500, so SOAP's step there is short and Muon's long; the level is not derived [DF77].
- Tb.u4 (CE, DF70's values, 1 seed, one batch per state, preliminary): at s = 1 adding Muon's aux part to its Muon part raised the F loss at states 150 and 500 (-2.816835e-02, -5.364861e-04; no SE of the difference) [DF76].
- Tb.u6 (`tbu6_ce`, CE, 1 seed, one step, preliminary): over 64 fresh batches Muon's aux part at s = 1 raises the F loss after the Muon part at state 150 (mean 1.869968e-02, SE 1.700e-03, share 1.0000; pool batch 2.816835e-02) and is indeterminate at state 500 (3.817989e-04, SE 3.371e-04, share 0.6094) [DF84].
- Full size, MSE (`tb_mse`, 1 seed, preliminary): at states 150 and 500 Muon's s = 1 step lowers the F loss (dec(d) 2.129844e-01, 1.415395e-02) but is longer than the line optimum of the whole step (s_line 0.4808, 0.5014) and of its aux part (0.6077, 0.6899) and shorter than that of its Muon part (1.656, 1.391); the parts are not additive; the restricted rays converged; scale-removed fractions 0.0939 (μ) and 0.1103 (a) at state 500; outcome (c) [DF71].
- Tb.u1 (`tbu1_mse`, MSE, 1 seed, one step, preliminary): the line optima of Muon's step and of each part are the order-1 Gauss–Newton ones; a two-scale step gains W/dec 0.0238873 and 0.0484415 at states 150 and 500, outcome B (one scale) [DF85].
- Tb.u1 (`tbu1_ce`, CE, 1 seed, one step, preliminary): the line optima are of the order-1 class at both states; a two-scale step gains W/dec 0.131215 at state 150 and -0.0441363 at state 500, outcome C (indeterminate) [DF102].
- Tb.u2 (`tb_u2_ce64`, CE, state 150, N = 64, 1 seed, preliminary): the block-restricted order-1 solves are unconverged at 1000 iterations but their decrease changes only 0.114 (μ), 0.071 (a) from 500 to 1000, so more CG iterations is the reading; removing CE's output weighting does not account for where the Muon group's decrease sits (h 1.047), and is mixed for the aux group (h 8.64) [DF86].
- Tb.u2 (`tb_u2_mse64`, MSE, state 150, N = 64, 1 seed, preliminary): the solves are close to converged (decrease changes 0.0012 (μ), 0.00015 (a) from 500 to 1000) and CE's ρ50 at k = 250 is 0.00832 (μ), 0.0159 (a) of MSE's, so the near-null-tail reading is supported between the two (loss, trajectory) pairs; it isolates no cause [DF90].
- Tb.u2 (`tb_u2_ce1024`, CE, state 150, N = 1024, 1 seed, preliminary): the solves are unconverged at 250 iterations; removing CE's output weighting does not account for where the Muon group's decrease sits (h 1.02) and does for the aux group (h 20.2), so that reading is mixed [DF104].
- Tb.u2 (`tb_u2_mse1024`, MSE, state 150, N = 1024, 1 seed, preliminary): the solves are close to converged by 250 iterations (decrease changes 0.050 (μ), 0.057 (a) from 64 to 250) and CE's ρ50 at k = 250 is 0.00473 (μ), 0.00379 (a) of MSE's, so the tail reading is supported at full size too; it isolates no cause [DF114].
- RUN.u1 (`runu1`, MSE, pooled-gain direction, post hoc, 1 seed, one step, preliminary): at k = 500 a 2048-sequence set's order-2 correction has the batch's sign on all changed batches and the residual-curvature term decides 57 of 62; at k = 60 the share is 0.846154 (mixed) and the cross term decides all 13 [DF96].

## Own-trajectory end losses (OH1 v4)

- MSE, seeds 5 and 6, 600 steps: the fixed gain 0.1 ends at 3.9891 and 3.9337 × floor, the derived gain (ppool) at 11.3533 and 10.6270; paired difference +7.029 (SE 0.3355, 1 dof), beyond 2 paired SE; all four runs scored missed [DF39].
- MSE: the cap binds on 77–93 of the first 99 steps and on none after step 300 in every run; the derived gain's late median stays at 0.4102 / 0.2995 [DF39].
- CE, seeds 5, 6, 7, 600 steps: derived gain against fixed gain −0.0229 / +0.0333 / +0.0026, mean +0.004346 (SE 0.01626, 2 dof), a tie whose sign changes across seeds; per-step pool (seed 5) 1.3681 [DF42].
- CE: the derived gain levels off at about 0.1 late (k > 300 medians 0.09552 / 0.1196 / 0.09486); the cap binds almost only in the first 100 steps, more often for the fixed gain [DF42].
- BGKSTEP's replay to step 100 on MSE (seed 5): the derived gain's arm minus the fixed gain's is +4.1562 at t = 10, -3.5921 at t = 30 and +24.01 at t = 100 (× floor; SE over sequences only); the fixed-gain arm's carried-prior norm falls from 31.3 to 1.84 while the derived arm's stays 11.5 to 24.6 at t = 30–100 [DF88].

## Kernel drift and memory readouts (P7 items 1–3)

- Along published SOAP on CE, the Gauss–Newton stand-in's drift at Δ = 1 falls from 0.135 to 0.01843 between k = 50 and 500, the kernel action's from 0.09681 to 0.01488; the plug-in gain horizon T_avg is 7.398 to 14.56 steps [DF41].
- The lagged-kernel direction's lag error e(L) grows by orders of magnitude with the lag (θ_500: 0.0369 / 0.1798 / 2.2982 / 88.6112 at L = 5 / 10 / 30 / 100), the full-information reference ray sits at the cap at all four states, and the line-optimum decreases do not follow e(L); scored missed, covered by P7i2 [DF40].
- Re-evaluating K seen batches raises the one-step decrease with K, but at θ_500 32 seen batches give 6.6241e-03 against 2.1471e-02 for 4096 fresh sequences; per flop K = 1 at both states [DF43].

## OH1 v2 on published SOAP (3 seeds, ungated, preliminary)

- MSE: the jvp and order-2 line arms end below published SOAP per step at every seed (3.6367–7.5699 against 9.2698–12.3312 end ÷ floor; the beyond=real and decay arms are above SOAP at seed 6), but none reaches SOAP's end within SOAP's flops (F→soap 1.21–2.46 or never); the order-2 line scale ends below the order-1 jvp scale at every seed (4.3353 / 3.6367 / 4.9297 against 5.2880 / 7.5699 / 5.6717) [DF49].
- CE: the jvp and order-2 line arms end 0.02–0.05 below published SOAP per step (1.2900–1.3321 against 1.3168–1.3604) at 3.88–4.58× its flops; at SOAP's flop budget every design arm is above SOAP (1.5211–1.6750 against 1.3160–1.3595) [DF50].

## Re-implementation era (variant, not published SOAP; seed 5 only; C6)

- MSE, rates 0.015–0.03: the pooled measured gain ends below the fixed gain at all four rates (−1.4658, −0.8898, −0.2545, −1.7229); transport plus the pooled gain ends far lower at 0.025 and 0.03 (−0.7202, −4.9516) [DF51].
- CE, rates 0.03–0.06: the pooled measured gain is at the fixed gain at 0.03 (−0.0005) and above it at 0.04–0.06 (+0.0249 to +0.0405) [DF52].
- Transport with the known bug and the fixed gain blows up (CE 0.04 2.8349, MSE 0.01 90.2778, MSE 0.02 62.5602, all finite; class undetermined); with the pooled gain it does not [DF53].
- The OH1 grid of 2026-11-28: 16 of 19 arms end finite (15 CE, the MSE baseline), the λ-average arm lowest at 1.3451; arms 14, 16, 19 end NaN (class undetermined, conditional on the self-memory numerator); at the variant's flop budget every finite design arm is at 1.5682–2.3402 against 1.3644 [DF54].

## Handling choices in SOAP's basis (A4 per-step, published SOAP's states)

- Per step, the permuted second moment's step lowers the F loss more than the M∘M-rotated one at 132 of 135 post-refresh reads and less at 1 (MSE 0.02 / 0.025 and CE 0.04, seeds 5-7; MSE preliminary); the rotated step is also shorter, and the contract's rule reads mixed, unresolved [DF117].

## Theory findings of 2026-12-01 (diagnoses, rulings, predictions; recorded as facts)

- At a shared prior the earlier cause of the OH1 v4 MSE gain misses ("ppool's target sits above the per-step optimum") is contradicted: the per-step best gain is 0.52–0.72 at MSE k = 100 and 0.45–0.55 at k = 300, and ĝ beats 0.1 by −0.658 (SE 0.065) and −0.0171 (SE 0.0020); the six oh1v4mse WHY-OPENs now name the prior m⁻ [DF29].
- The same contradiction re-routes msegap_B_s5_etastar_late, msegap_B_s5_lineopt, ohce_readout_k100_sign and ohce_readout_k100_resolved to the prior m⁻; on MSE the prior is a candidate only by the arms' difference in m⁻ (0 of 176 negative-scale cells); MSE k = 60 is untested [DF32].
- P3's three missed derivation predictions are explained in theory/THEORY.md §4 (formerly MEMORY_GAIN): the dropped term is the v_pool floor (Prop. 6), the Gaussian table is not universal (sparse law w = 0.34), and the distribution-free horizon is 206 (31 dof) or 400 (halves), not 131 [DF30].
- P7i2 code_r17 passes theory's theory-to-code trace with no mismatch; the theory row carries on rev 1.7 [DF31].
- BGPRIOR: theory blocked rev 2 on six musts (same-split reference, SCALE CHECK, sign rule, prespecified 0.1 contrasts, path conditions, unconditional MSE) and rev 3 on one (M7: read the owner table and path conditions per loss; run MSE arm 2 when MSE gives (a) throughout); M1–M6 met [DF33].
- BGPRIOR predictions, written before any run (2026-12-01): α < 0 at arm 1 CE k = 100 (90%); decision (b) 50%, (a) 15%, indeterminate 35%; (b) at any MSE state 15%; path question opened 10% [DF34].
- OH1 v4's logs: on MSE the arm-1 − arm-2 held-out gap stays within ±4.2 to step 40, opens between steps 50 and 80 and peaks at steps 80–100 (+24.01 seed 5, +43.76 seed 6); on CE the fixed gain leads from step 10 at all three seeds (+0.0298 to +0.1094) [DF35].
- The several-step test request (θ_0 start, K = 100, arms fixed / ppool / greedy / free-sign, identical batches) carries numeric predictions written before any run; MSE pattern path 50%, per-step 40%; CE per-step sign item 55%, path 30% [DF36].
- theory/THEORY.md §10.9 and §10.8 at commit bb998bf (formerly PERFLOP §R1, §R2) merged as records; §R1's "the pooled target is the suspect" was not merged, contradicted by BESTGAIN at a shared prior; R2.3's OH1 v4 cost per step (248–253 F CE, 1073–1081 F MSE) omits FL1's "incl. diagnostics" label (design-only about 119.5 F and 969.9 F) [DF37, FL1].
- Theory recorded fourteen gaps with no follow-up on 2026-12-01 (MSE k = 60 state, BESTGAIN seed 6, level SE of J̄, T6 bias seeds, E9 spot-check, E6 isotropy, theory/THEORY.md §10.10 item 4 at commit bb998bf (formerly ACCOUNTS (4)), D6's F under TF32, replay pool checks, S5COMMON overlap print, D1 trace, Tb's stale record, wording), each with a cheapest test [DF38].
- q1.r1.m1: published SOAP's early MSE step (rate 0.01, seed 5) is short of its real-loss line optimum, s_A 3.24–4.44 at steps 25–105 with an uncapped grid; the earlier 0.017–0.47 were the grid's cap; s = 1 already lies outside the saved edge estimates, so this gives no licence to step longer (1 seed, stand-in) [DF83, F3].
- E6S (saved OH1 v4 states, 1 seed, preliminary): on CE the noise-to-prior ratio with the diagonal metric is 1.812–3.023 times the one with the step's metric; on MSE it is 3.517 times at k = 100 and 1.127 at k = 300, and unweighted shares are 0.9596 and 0.8842 times it; on both losses r is read with G [DF89, DF94].
- q1.r1.u3 (MSE, seed 6, preliminary): the share of SOAP's m outside range(G) is larger in the failing run mainly through the null response per unit displacement Γ (0.608686 fine against 2.86986 failing at call 52), while the displacement over the memory is smaller there (0.112851 against 0.0825396), so no single set of factors carries the gap at all three calls (end state (c)) [DF101, DF68].
- q1.r1.u3.m1 (MSE, seed 6, saved replays, preliminary): the failing run's smaller D̄ is carried by no single factor at call 52 and by the step length at call 97 (end state (c)); SOAP's step per unit rate is shorter there after about step 40 (81.8 fine against 45.3 failing over steps 61–80) [DF112, DF101].
