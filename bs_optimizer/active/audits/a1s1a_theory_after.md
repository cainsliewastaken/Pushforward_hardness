# Theory admin: A1 stage 1a, predictions against the pilot (2026-11-28)

Auditor: theory (charter §7, §9). Measured values are taken from `pilot/results.json`, `pilot/run.log` and `pilot/validate.log`, not from the worker's summary. Predictions come from `active/audits/v3_theory.md` (P1–P6), as revised in `v4_theory.md` (P3, P5, P7) and `v5_theory.md` (P8). Every number is from 1 seed and 1 state, so all of it is preliminary.

**Tally: 15 held, 18 missed, 3 not measurable from these files** (counted per sub-item). The misses come from four causes (M1–M4 below). Only one, M2 (ρ̂ unstable from order 24 to 32), shows a gap in the theory. It is one of the three misses that v3 pre-registered as changing how the reference is read.

## 1. Each prediction against the measurement

The rows are the prediction sub-items. The columns give the predicted value, the measured value, the verdict, and the cause (M1–M4, defined in section 2) for each miss.

| Item | Predicted | Measured | Verdict | Cause |
|---|---|---|---|---|
| P1 1/ρ̂_D(d_SOAP), order 24 | 0.32 (0.25–0.40) | 0.3906 | held | |
| P1 (1/ρ̂ at 32) ÷ (1/ρ̂ at 24), d_SOAP on D | 1.007 (0.995–1.01) | 1.046 | **missed** | M2 |
| P1 1/ρ̂_F ÷ 1/ρ̂_D | 1.02 (0.97–1.08), > 1 at ~75% | 0.978 at 24, 0.998 at 32 | held (range); the lean toward > 1 was wrong | |
| P1 branch (c) not triggered | ~97% | ρ̂_D = 2.56 / 2.45 | held | |
| P1 source that sets the radius | LayerNorm variance ~55% (tanh ~25%) | tanh1 (0.396), then tanh0, then smx1; no LayerNorm in the top 3 | **missed** | M3 |
| P2 start 0 | L_D 2.95 (2.8–3.1); ρ̂ = ∞ | 3.0417; ∞ | held | |
| P2 d_SOAP: L_D(θ) − L_D(θ+d) | (3–8)e-3 | −1.27e-5 (L_D rises) | **missed** | M1 |
| P2 d_SOAP: decrease on F | 5e-3 (3–7e-3) | 3.62e-4 | **missed** | M1 |
| P2 d_SOAP: ρ̂_D at 24 | 2.5–4 | 2.560 | held | |
| P2 lbmin: decrease on D | 0.35–0.8 | 0.2104 | **missed** | M1, M3 |
| P2 lbmin: decrease on F | 0.45 (0.3–0.7) | 0.1076 | **missed** | M1, M3 |
| P2 lbmin: ÷ SOAP | 90 (60–130) | 297.7 | **missed** | M1 |
| P2 lbmin: ρ̂_D 1.18 (1.05–1.33), feasible at both orders ~85% | | 1.0125 at 24, 0.918 at 32; not feasible | **missed** | M3 |
| P2 pcg2: decrease on D | 0.3–0.7 | 0.1627 | **missed** | M1, M3 |
| P2 pcg2: decrease on F | 0.40 (0.25–0.6) | 0.0940 | **missed** | M1, M3 |
| P2 pcg2: ÷ SOAP | 80 (55–115) | 260.0 | **missed** | M1 |
| P2 pcg2: the cap binds | ~65% | s = smax = 0.355 ("hi") | held | |
| P2 pcg2: ρ̂_D | 1.05–1.4 if the cap binds | 0.839 at 24, 0.839 at 32 | **missed** | M3 |
| P3 no interior candidate | ~90% | none (branch b) | held | |
| P3 first check with ρ̂_D(24) ≤ 1: lbmin at iteration 25; 0 and d_SOAP at 25–75 | ~80%, ~75% | all at check 1 (iteration 25); pcg2 not run, since its start was infeasible | held | |
| P3 all runs leave R before the gradient test | ~85% | 3 of 3 runs (gradient ratio 0.54–0.71) | held | |
| P3 L_D at the first infeasible check is below L_D(lbmin) | ~80% | 2.265, 2.269, 2.159 against 2.831 | held | |
| P3 lowest feasible point | lbmin start ~55%, a checked iterate ~40%, interior ~5% | the zero start (3.041658) | **missed** | M3, M4 |
| P3 spread of the lowest feasible L_D | 20–60% of lbmin's decrease on D (0.04–0.13) | 1.3e-5 | **missed** | M4 |
| P3 (v4) order 32 confirms the exit check | ~95% per run | 3 of 3 | held | |
| P3 (v4) the step-back moves one check | ~5% per run | 1 of 3 (lbmin: the start fails at 32) | **missed** | M3 |
| P3 no run-off | expected | not determinable: one check per run; the size of the change, 23.8 against 1.26 for SOAP, fits leaving R | n/a | |
| P4 `rootR` against `radius` at 1e-13 | ~98% | passed at the 1e-10 tolerance; the actual discrepancy is not logged (full-array against saved norms: 1.3e-15) | held at 1e-10; 1e-13 not shown | |
| P4 branch (e) not triggered; ρ̂_32/ρ̂_24 between 0.99 and 1.00 | ~90% | triggered. Ratios: 0.956 (d_SOAP on D), 0.936 (on F), 0.907 (lbmin), 1.0006 (pcg2), 0.970 / 0.983 / 0.963 (the check-1 points) | **missed** | M2 |
| P5 time per ρ̂ | 2–10 s at order 24 and 4–18 s at 32, at N = 64 | 1.2–1.4 s at 24 and 2.0–2.5 s at 32, at N = 1024 (smoke logs not in these files) | **missed** | M4 |
| P5 peak GPU memory | 1–6 GB | not in these files | n/a | |
| P5 (v4/v5) pilot time | 0.5–1.1 h | 94 s | **missed** (35–40× too high) | M4 |
| P5 under the 3-hour gate | ~95% | yes | held | |
| P6 branch (b) | ~85% | (b), with (e) flagged | held | |
| P7 | applies only if `max_eval` is not set | `max_eval` = 625 was set | n/a (moot) | |
| P8 a block ends before 25 iterations | ~10% of runs | 0 of 3 (28–30 evaluations per block) | held | |

## 2. Causes of the misses

**M1. SOAP's per-step decrease was taken from a weak fact.**
- *What the prediction relied on:* F6's 5.95e-3 per step, measured at step 105 with rate 0.02, carried over to step 150 [F + C]. At step 150 the decayed rate is about 0.019 and the data are fresh. The step lowers L_F by only 3.6e-4 and raises L_D.
- *Knock-on effects:* lbmin and pcg2 were predicted as "ratio × SOAP's decrease", so this error also drove their absolute decreases and their ÷ SOAP ratios.
- *The theory is not at fault.* Fix: predict absolute decreases directly. A ratio whose denominator is near sampling noise is ill-conditioned (see worker point 4).

**M2. The theory gives no asymptotic form for the coefficients. This is a theory gap.**
- *What the prediction relied on:* an isolated branch point with |c_k| ~ k^(−1/2) ρ^(−k). That form implies ρ̂ falls by about 0.8% from order 24 to 32.
- *What was measured:* drops of 1.7–9.3%. With a k^(−α) prefactor, these drops need α ≈ 1.2–7, which is not one fixed singularity type.
- *The pattern does not follow the distance to the edge:*
  - pcg2, beyond the edge: 0.06%;
  - lbmin, at the edge: 9.3%;
  - SOAP's step on F, far inside: 6.4%.
- *Candidate explanations:* a complex-conjugate pair of singularities (oscillating |c_k| against the 8-wide envelope window), or near-equal competing sources (tanh1, tanh0 and smx1 are within a factor of 1.6 of each other).
- *Why it matters:* this is the stability that stage 1b's edge solves rely on.

**M3. The ratio of root-test R to linearised R was taken from a weak fact.**
- *What the prediction relied on:* F2's ratio (root-test R about 1.15–1.3 times the linearised R; one state, order 8, batch of 32) used as a constant.
- *What was measured* (1/ρ̂_root ÷ the largest linearised per-source rate):
  - d_SOAP: 0.99 at order 24, 1.03 at 32;
  - lbmin: 0.99 at 24, 1.09 at 32;
  - pcg2: 1.19 at both orders.
  So R from the root test is about equal to, or smaller than, the linearised R, the opposite of F2.
- *Knock-on effects:* the lbmin and pcg2 starts are infeasible, so the lowest feasible point falls back to the zero start and the step-back occurs. The P1 source call (LayerNorm, from the §9 transformer) is the same kind of transfer from another setting.
- The theory gives no sign for this ratio, so the miss lies in the fact used, not in the theory. But F8 and `stepgap` `ceiling` both depend on this ratio, so it needs a task before F8's numbers are reused.

**M4. Weak classical estimates.**
- *L-BFGS speed:* I estimated "tens of iterations to reach an lbmin-sized decrease". The measured decrease was 0.78 nats in 25 iterations, ending 5× past the edge. Together with sampling only every 25 iterations, this collapses the spread and makes a start the lowest feasible point.
- *Throughput:* I assumed 4–9e10 flop/s, with Python loops dominating. The measured rate is about 1e12 flop/s effective, or the flop counts were overstated.
- Neither error is a theory problem.

## Proposed active/ tasks ("why the theory missed")

1. **A1-T-asym (M2, theory):** derive the asymptotic form of |c_k| for the CE series of this network, using the 12 saved norm vectors (numpy only, no compute): the prefactor exponent, conjugate-pair oscillation, or source competition. From it, give the K_rt that makes ρ̂ stable to 1%, before stage 1b fixes its orders.
2. **A1-T-rootlin (M3, fact revision; F8 depends on it):** explain why the root-test R is at or below the linearised R here (pcg2 0.84, lbmin 0.92 at order 32), while F2 found it above. Separate the effects of state, order 8 against 24/32, and batch against D. Then say whether F8's capped steps at its own state were inside R.

## 3. The worker's reading

**Point 1, "the 1a design cannot locate the edge".** Right about the brackets, but incomplete.
- *Supported:* every bracket is (start, check 1), and the check-1 points have ρ̂ ≈ 0.20–0.21. The design gives no location along the L-BFGS path.
- *Missing: one root test locates the edge along any ray.* c_k(s·d) = s^k·c_k(d), so ρ̂(s·d) ≈ ρ̂(d)/s. This is only approximate for the estimator, because the 8-wide envelope max does not commute with s^k, so a confirming test is needed.
  - The edge along the rays through the lbmin and pcg2 starts, and through the three check-1 points, follows from numbers already measured: s ≈ 0.92–0.99, 0.84 and about 0.20.
  - Rescaling those points gives feasible points with one evaluation of L_D/L_F and one confirming root test each.
- *Missing: the stand-in is an artefact of the search.* "Lowest found (stand-in) = the zero step" says nothing about the best step. |∇L_D(θ)| = 0.157 ≠ 0, and R contains a neighbourhood of 0, so the constrained infimum is strictly below L_D(θ).
- *For the stage 1b contract:*
  - (i) enforce feasibility at every iterate, not every 25. A root test costs about 1.4 s at order 24 and 2.1 s at 32 at N = 1024, so 300 iterations with a test each is about 7–10 min per run.
  - (ii) use rescaling along the ray (or a barrier) to stay at ρ̂ ≥ 1 + δ.
  - (iii) choose δ or K_rt from A1-T-asym; at present the edge is uncertain by up to about 9% in step size.
  - (iv) seed 1b with the rescaled starts and check-1 points.
  - (v) re-project the cost from the pilot's measured times.

**Point 2, the linearised edge overstates R along lbmin and pcg2.**
- *Supported:* at order 32 for both (ρ̂_32 = 0.918 and 0.839). At order 24 only for pcg2; lbmin is at 1.0125.
- *Not supported:* "F8's capped steps were therefore partly outside R". F8 used another state, rate 0.02, and a batch linearised edge. That claim is a hypothesis for A1-T-rootlin, not a measurement.

**Point 3, the 24→32 instability is largest near the edge.** Not supported. pcg2, also capped at the edge, is the most stable point (0.06%). SOAP's step on F, at ρ̂ ≈ 2.6, has 6.4%. The instability depends on the direction, not on the distance to the edge (M2).

**Point 4, SOAP's decrease is small, so the ratios are inflated.** Supported (3.6e-4 on F, a rise of 1.3e-5 on D). Headline numbers should be absolute decreases in nats; the ÷ SOAP ratios are secondary at this state.

**What the worker missed:**
- **D-fitting.** lbmin lowers L_D by 0.210 but L_F by only 0.108 (96% more on D; I predicted 5–30%). For pcg2 the gap is 73%. On 1024 sequences, the decreases on D overstate those on fresh data.
- **pcg2 is not a solved Gauss–Newton step.** The relative residual after 2 PCG iterations is 1.03, so the "pcg2" start is in effect a preconditioned gradient direction capped at the edge. Its name overstates it.
- **dtype.** `run.log` and `results.json` record `default_dtype torch.float32`, while the contract requires the L-BFGS solves in float64. The norm agreement at 1.3e-15 suggests the series ran in float64. Whether the L-BFGS and loss evaluations did must be confirmed; this is for the knowledge and closed admins, not a theory finding.
- L-BFGS used 1.1–1.2 evaluations per iteration (the contract assumed 1.5). This is minor.
- The fast unconstrained descent (L_D 2.27, about 1.23× floor, with the gradient still at 0.54–0.71 of its start) fits §4: CE's infimum is approached at the edge or at infinity, not at an interior point.
