# Gate note: P4 rev 1 (memory horizon K at CE θ_150, θ_500) — theory admin, instance theory_admin3, 2026-11-29

- **Audited:** `$SCRATCH/hn_logs/held/active_admin/proposals/P4_memory_horizon.md`, md5 55aa58275b06c3195ef69fa589c69c4f.
- **Calibration:** PASS this session.
- **Authorship:** not the author.
- **Number checks against logs:** P2's corners (a 0.00188 / b 0.06896 at θ_150; a 0.00098 / b 0.01709 at θ_500) match `bso_A1s3_r1/s{150,500}/results.json` (dec_F 0.0018832, 0.0689557, 0.00098395, 0.0170854).
- **How the audit was split (SWARM_SETUP §2a):** small parts, done directly.

## R-H0a: what the theory gives
- **Not decided:** dec_F as a function of K at a state. It depends on the per-mode signal-to-noise. This is measured, correctly stated.
- **The noise law of I_K is answered.** BEST_STEP Theorem 11, verbatim: "For fixed targets, $\hat e_k$ is unbiased with variance $c_B(\langle u^2\rangle-e_k^2)$".
  - The mean of K independent batch readings at fixed weights has reading variance ς²/K. g_D on 1024 sequences is the same law with K = 32.
  - So the shape of R(K) is predicted by the theory once r, the noise-to-signal energy ratio of one batch at P0's metric, is known: dec(K) ≈ C/(1 + r/K) at the line optimum (O4's scale: the decrease is the signal energy times S/(S + N)).
- **Against the proposal's "exact" claim (R-H0: an answer wrong when checked).**
  - QUOTE: "So I_K = the mean of the batch gradients of the last K batches SOAP saw (k−K+1 … k), all evaluated at θ_k. This is the exact transport of K past readings".
  - Theorem 11's unbiasedness is "For fixed targets" and a batch drawn independently of the weights at which it is read.
  - θ_k was trained on those K batches: it depends on their targets through every step since. A seen batch's gradient at θ_k is biased toward zero along what training already fitted (the gap between seen and fresh loss).
  - DESIGN M1–M2's exact prior is the gradient of L̄ with the conditional-mean residual on all n points, verbatim: "$\bar L_{t-1}(\theta)=\frac1{2n}|\bar E_{t-1}+\hat Y(\theta)-\hat Y(\theta_{t-1})|^2$". It is not the mean of seen-batch gradients.
  - So I_K is a stand-in (equal weights, and biased by the fit to the seen batches), not "exact transport".
- **What the theory says about the reference: the horizon is tied to |D| by construction.** If one batch is noise-dominated (r ≫ 32), then R(K) ≈ (K/32 − a/b)/(1 − a/b): R reaches ½ near K ≈ 16 because D has 1024 = 32 × 32 sequences, not because of anything about memory.
  - With |D| = 4096 the same rule would give K ≈ 64.
  - The decision ("a few / tens / none") would then rest on the size of the reference set, an arbitrary constant the decision depends on (charter §5.4 as corrected; R-H00).

## R-H00: FAIL
- The rule normalises by b, the g_D corner at |D| = 1024. Under Theorem 11's 1/K law this makes the horizon scale with |D|.
- The decision needs the horizon against the full-data limit. A minimal fix exists:
  - fit dec(K) = C/(1 + r/K) over K ∈ {1, …, 32}, plus one more reference corner at |D'| = 4096 (one big gradient and one line grid, minutes);
  - define R(K) against the fitted C (the K → ∞ decrease);
  - report r. It is the theory's quantity for the horizon: the K at which memory removes half the noise energy is K ≈ r.

## Prediction (dec_F at s_A, 1 seed, CE; under the proposal's rule, normalised by b at |D| = 1024)
**The model, and its basis.**
- dec(K) ≈ C/(1 + r/K), with the corner a matched to an effective K_m (SOAP's m).
- θ_150: a/b = 0.027.
  - If r ≫ 32: K_m ≈ 0.9. SOAP's EMA is worth about one fresh batch here, which is consistent with its staleness. F4 (step 105) gave m's noise energy as 0.20 of the batch's. That does not fit a pure-noise reading of a/b, so staleness is the larger loss.
  - θ_150 R(K):

| K | R(K) |
|---|---|
| 1 | 0.00–0.05 |
| 4 | 0.08–0.20 |
| 8 | 0.20–0.35 |
| 16 | 0.40–0.65 |
| 32 | 0.75–1.0 |

  - R(32) is below 1 by the seen-batch fit bias, and possibly saturated by the edge: b is on the region's edge.
  - Horizon 16 (60%), 8 (20%), 32 (15%).
- θ_500: a/b = 0.057, K_m ≈ 1.8; b is not on the edge.
  - θ_500 R(K):

| K | R(K) |
|---|---|
| 1 | −0.03 to +0.02 |
| 4 | 0.03–0.12 |
| 8 | 0.15–0.28 |
| 16 | 0.38–0.58 |
| 32 | 0.7–0.95 |

  - Horizon 16 (50%), 32 (40%).
- **Against the proposer:** I predict lower R at small K than the proposer (R(4) 0.15–0.35 at θ_150). R(K) should track K/32 closely.
- **Under the fixed rule** (against the fitted C): r ≫ 32 at both states (70%). Then the true horizon is K ≈ r ≫ 32, i.e. "tens to hundreds". That is a different verdict from the K ≈ 16 the rule as written gives.

## Row
- **R-H1: FAIL.** "Exact transport" names a stand-in as the theory's object (above).
- **R-H2: PASS.** The region is the root-test estimate, so labelled.
- **R-H2a: PASS.** The root test (2–9%) is well within ±0.1 on R.
- **R-H3: PASS.** K is a parameter.
- **R-H6: PASS.** No design; it cites Theorems 11 and 12, M1 and M2.
- **R-H7: PASS.** P2 is explained (`held/theory_admin3/P2_after_run.md`), and P4 uses only P0 corners, not P2's unconverged CG corner c.
- **R-H8: PASS.** Numbers; cost under 4e12 flops, under 20 min.
- **R-H11: PASS.** 1 seed, 2 states, preliminary.
- **R-H14: PASS.**
- **R-H0** (Needed? block and Lookups): present. The R-H0a "exact" claim is wrong (fix 1).

## Required fixes
1. **R-H1 and R-H0a.** Rename I_K "the equal-weight mean of the last K batch gradients re-evaluated at θ_k [stand-in: not the conditional mean; biased toward zero along what θ_k fitted on those batches]". Drop "exact transport" and "unbiased".
2. **R-H00.** Normalise R(K) by the K → ∞ decrease from a fit of dec(K) = C/(1 + r/K), with one more g_D corner at 4096 sequences to check the 1/K law. Report r and the horizon against C. Keep the |D| = 1024 ratio as a side reading.

Fix 2 adds one corner per state, a few minutes.

R-H0a: PARTLY_ANSWERED
ROW: FAIL
