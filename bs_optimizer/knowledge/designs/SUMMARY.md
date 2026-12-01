# Our designs and design-task runs: summary (regenerated from `FACTS.md` by the knowledge admin, 2026-12-01)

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

## Lag error of the operator (P7i2)

- At θ_500 the lag error ê at τ = 1e-6 is 0.0008430959320752901 / 0.1254536329230441 / 0.5552342023428534 / 0.9302367013592233 at L = 0 / 5 / 10 / 30; the side-of-0.2 decision was not delivered (W12 excluded every τ = 1e-4 side); covered by P7i2 rev 1.7 [DF5].
- P7 rev 5.1 item 2, the run before P7i2: 4 of 15 lagged-operator solves converge, no lag's r(L) is resolved, and the design lag falls back to L = 10; covered by P7i2 [DF27].

## Gain-readout bias checks (T6BIAS, T6BIASMSE)

- CE, 3 seeds: d = bias_lw − m is +0.03056 (SE 0.00664), resolved one-sided: the CE miss is the comparator, not the estimator [DF15].
- MSE, 2 seeds, k ≤ 100: not resolved (matched median mean −0.03019, SE 0.01308, 1 dof); the seed-6 bias_lw recomputes to −0.0505 against the logged −0.0648, unexplained (R17) [DF13].
- MSE at k ≤ 52 (a different phase): not used by theory [DF14].
- The readout's own small-window bias is small: jackknife medians −0.0001 to −0.0084 by phase, while the logged b is positive (+0.0001 to +0.0259) [DF16]; on the CE logs the bootstrap bias is −0.00172 (SE 0.00047), outcome A [DF18].
- At χ = 0.05 the clip alone biases the estimator by up to +0.0473 (T = 3, synthetic), and the bootstrap recovers only 0.18–0.44 of it; at χ ≥ 0.3 the gap is at most 0.0022, the basis of the 0.003 floor [DF17, DF18].
- The clip touches at most 0.8% of the S-weight on CE and MSE seed 5, but 0.124 (r > 0.9) at MSE seed 6, the seed whose bias_lw does not reproduce (R17) [DF19, DF13].

## State replays

- D3, D6 and S5COMMON replays of published SOAP CE seed 5 matched F20's θ_150 and θ_500 exactly and saved states for later readouts [DF7, DF8, DF11, DF12].
- D4's replay reproduced F1c's held-out 3.050064564 at k = 150 and saved four states [DF20].

## Published Muon's step split by group (Tb, smoke only)

- Smoke at state 150, CE (smoke sizes; not a T-b measurement): share_μ −0.9123, share_a 0.3455, interaction/dec 1.5668; Muon's s = 1 step raised the smoke-F loss (flag "dec(d) <= 0 on F at s = 1", unresolved at smoke size) and both restricted rays were unconverged (residual 0.166 / 0.171); replay exact, NONFINITE 0 [DF28].
