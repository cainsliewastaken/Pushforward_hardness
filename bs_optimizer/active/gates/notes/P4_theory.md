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

---
# Theory admin instance 5 (theory_admin:t5): audit of P4 rev 2. SUPERSEDES instance 3's notes above on rev 1.
Checked: `$SCRATCH/hn_logs/held/active_admin/proposals/P4_memory_horizon.md` rev 2, md5 47856bfc0aeb69f86d2d5456bb2c3b89. Theory: BEST_STEP Theorems 9, 11, 12; DESIGN M1, M2 (transport series and its radius), O4; theory/ESTIMATORS.md E5, E6. Facts: F10 (m = 1/ρ̂ of SOAP's step at θ_150), F18, F20. Calibration: PASS this session.
DECISION: the memory horizon K, chosen for the memory design by the per-flop trade-off, with no threshold.
QUOTE: bs_optimizer/theory/DESIGN.md | The series converges at $\tau=1$ when $d$ is inside the radius of $\tau\mapsto\nabla\bar L_{t-1}(\theta_{t-1}+\tau d)$.
QUOTE: bs_optimizer/theory/ESTIMATORS.md | A finite reference set of $|D|$ sequences is the case $K=|D|/|B|$.

## Hard rules first
- R-H0: Decision, Needed? and Lookups blocks are present. The R-H0a answer is right in substance: the 1/K shape holds for fresh, independent readings and fails for seen batches. Non-blocking: cite ESTIMATORS E5 (re-evaluated past-batch gradients are not unbiased [exact; size open]) and E6 (the C/(1 + r/K) law [truncation: order 1, O4 scale, fixed weights]), both merged at 15:27, just before rev 2.
- R-H2: the region is the root-test estimate of R, labelled. PASS.
- R-H2a: FAIL. The estimator of R is fine (root test, 2–9%, within the ±20% need). The failing item is a stand-in whose error is not stated against the decision: the decision is Δ(K)/cost(K), where Δ(K) is measured for **re-evaluation** of the K seen batches at θ_k (I_K), while cost(K) is charged for **order-1 Gauss–Newton transport** of K stored readings (about K × 1F, memory K × P). Transport is a truncation of that re-evaluation (DESIGN M2, order-k Taylor in τ, residual-curvature term dropped), and its error is not stated. From the theory it is not small at the K this task is about: M2's series converges only when the displacement is inside the radius of τ ↦ ∇L̄(θ + τd). F10 measures m = 1/ρ̂ ≈ 0.41 for one SOAP step at θ_150 (root-test estimate). The displacement θ_k − θ_{k−K} then has m ≈ 0.41 K if the steps are aligned (above 1 from K = 3) and about 0.41 √K if they are not (above 1 from K ≈ 6). So for most of the K grid, order-1 transport of the oldest readings is outside the series' radius, and Δ(K) is not what the charged cost buys.

## R-H1: FAIL (same finding seen as object identity)
The object measured (I_K, named a stand-in, good) and the object costed (transported readings) are different objects, and the decision divides one by the other. Everything else in the naming is right after rev 2 (no "exact", "unbiased" or "upper bound").

## R-H0a: PARTLY_ANSWERED
Given: E6's law for fresh readings (variance ς²/K, decrease C/(1 + r/K) at the O4 scale), E5's sign of the seen-batch bias. Not given: dec(K) at these states for seen batches; r; the size of E5's bias. Measured.

## Prediction (derived from E6 and E5; R-H8)
- E6 gives dec(K)/dec(32) = (1 + r/32)/(1 + r/K). For r ≫ 32 this is K/32 for every K in the grid, so R(K) tracks K/32; for r = 32 it is 2/(1 + 32/K) (0.06, 0.22, 0.40, 0.67 at K = 1, 4, 8, 16). E5 lowers the seen-batch values below the fresh law, most where θ_k fitted the batches most (the most recent ones).
- Side reading (against b), θ_150: R(1) 0.03 (0.00–0.08), R(4) 0.13 (0.07–0.25), R(8) 0.26 (0.17–0.42), R(16) 0.52 (0.38–0.70), R(32) 0.92 (0.75–1.0). θ_500: about 0.8× those at K ≤ 16 (more fitting of seen batches late), R(32) 0.85 (0.65–1.0).
- r: the fit over K ≤ 32 gives only a lower bound when r ≫ 32, since dec(K) ≈ (C/r)·K is linear there and C and r are not separately identified. P(fitted r > 64 at both states) = 70%. The 4096 corner identifies r only if r ≲ 500: dec(4096)/dec(1024) = (1 + r/32)/(1 + r/128), between 1 and 4; predicted 2.5–4 (60%).
- Consequence for the decision (non-blocking for R-H00): in the linear regime Δ(K)/cost(K) is flat in K, so K is set by the memory budget, not by r (60%). The "r to a factor of 2" precision is then not reachable and not needed.
- Window spread at K = 1 above ±20% of Δ(1) (80%), as the proposer says.
- The 4096 corner is fresh and I_K is seen, so a miss of the K = 128 prediction mixes E6's law with E5's bias; it is to be read that way (R-H2b order), not as "the 1/K model rejected" alone.

## Rest of the row
- R-H00: PASS as to decision, precision, effort and stop rule (with the identifiability note above).
- R-H1b: N/A until the code change in `a1s3_split.py` exists; at the code audit the I_K corner must be traced to "mean of the K replayed batch gradients at θ_k, through P0".
- R-H3: PASS (K a parameter; truncations named except transport's, see fix). R-H6: PASS (no constant the decision depends on). R-H7: PASS (P0 corners only; corner c not reused). R-H8: PASS with the numbers above; cost about 8e13 flops, about 10 min. R-H11: PASS (1 seed, 2 states, preliminary). R-H14: PASS.

## Required fix (text only)
1. R-H1 / R-H2a: cost what is measured. Either charge Δ(K) at re-evaluation cost (K gradient passes on the stored batches per step, about K × 3F, memory K batches of inputs rather than K × P), or keep the transport cost and label the chosen K "conditional on order-1 transport reaching Δ(K) [truncation: order 1 in τ, residual curvature dropped; valid only while the K-step displacement is inside the radius of DESIGN M2's series]", with the K beyond which F10's m makes that fail stated (about 3–6).
2. Non-blocking: cite E5 and E6; state how a miss of the 4096 corner is read (E5 bias vs E6 law).
R-H0a: PARTLY_ANSWERED
SIGN gate=P4 role=theory rule=R-H0a verdict=PARTLY_ANSWERED by=theory_admin:t5 contract_md5=47856bfc0aeb69f86d2d5456bb2c3b89 items=R-H0a
ROW: FAIL
SIGN gate=P4 role=theory rule=ROW verdict=FAIL by=theory_admin:t5 contract_md5=47856bfc0aeb69f86d2d5456bb2c3b89 items=R-H1,R-H2a,R-H00,R-H8

---
# Theory admin instance 5 (theory_admin:t5): addendum to my P4 rev 2 audit above, after the code-trace sub-auditor's report (`held/theory_admin3/codetrace_P1_P4_P5_P6.md`, checked by me against a1s3_split.py 155-172 and F20's results.json flag for corner b at θ_150). ROW stays FAIL, with two more items.
DECISION: the memory horizon K, chosen for the memory design by the per-flop trade-off, with no threshold.
QUOTE: bs_optimizer/theory/ESTIMATORS.md | their decreases compare how far each ray can go inside the region
- **R-H1 (added): the fitted r is not E6's object.** E6 is derived at O4's scale, order 1, unconstrained, for independent readings. The code's dec(K) is the real-loss decrease at a grid line optimum capped at 0.999 ρ̂₃₂ (a1s3_split.py 156-158; stepgap.py 137-141). At θ_150 F20's corner b is already on that edge (grid end "hi", m 0.996). Where the cap binds, E8 applies: the decreases measure how far each ray goes inside the region, so dec(K) saturates for reasons unrelated to 1/K, and the fit's r and C are biased toward small r. Contract text calls r "the theory's quantity" and cites O4 for the scale. Fix: fit only corners whose line optimum is interior (no grid end, m < 0.97), or add per corner an O4-scale readout (uncapped order-1 model decrease, one JVP) and fit E6 to that, with the capped real-loss decrease reported beside it.
- **I_K's batch convention:** state whether K = 1 is the fresh batch of the current call (unseen at θ_k) or the last seen batch; E5's bias applies only to the latter, and R(1) and r change with it.
- These join my fix 1 above (cost what is measured; transport conditional on M2's radius).
R-H0a: PARTLY_ANSWERED
SIGN gate=P4 role=theory rule=R-H0a verdict=PARTLY_ANSWERED by=theory_admin:t5 contract_md5=47856bfc0aeb69f86d2d5456bb2c3b89 items=R-H0a
ROW: FAIL
SIGN gate=P4 role=theory rule=ROW verdict=FAIL by=theory_admin:t5 contract_md5=47856bfc0aeb69f86d2d5456bb2c3b89 items=R-H1,R-H2a,R-H00,R-H8

---
# Theory admin instance 5 (theory_admin:t5): delta check of P4 rev 3 (md5 1480161e10711b60a3e6703a9d7376b2). Supersedes my rev 2 signatures above. Part-audit by a prediction sub-auditor (round 3); I re-read contract lines 9–20 and 35, and a1s3_split.py 155–159.
DECISION: the memory horizon K, chosen for the memory design by the per-flop trade-off, with no threshold.
QUOTE: bs_optimizer/theory/DESIGN.md | The series converges at $\tau=1$ when $d$ is inside the radius of $\tau\mapsto\nabla\bar L_{t-1}(\theta_{t-1}+\tau d)$.
- Round-2 fixes applied: (A) the trade-off is costed at re-evaluation (K gradient passes, about K × 3F, memory K batches of inputs, not K × P), and transport is a conditional reading carrying the M2 radius label (lines 9–12); (B) E6 is fitted to an O4-scale readout, the uncapped order-1 model change −(ḡ·u)²/(2uᵀGu) at η*, with the capped real-loss decrease beside it and a second fit on interior corners only (lines 17–20); (C) K = 1 is the batch SOAP's own step uses, unseen at θ_k, and E5's bias applies to K ≥ 2 only (line 35, matching a1s3_split.py's state() replay). All three PASS.
- Non-blocking text fixes:
  1. Line 14's limit is off by one: at K = 3, 0.41·3 = 1.23, and at K = 6, 0.41·√6 = 1.004, both already outside. Read "K ≤ 2 (aligned) to 5 (unaligned)" (also lines 32, 108).
  2. Name the set the O4 readout uses for ḡ and G (A, as the line search), and that G for CE is ΨᵀH_ℓΨ/n [truncation: loss to order 2]. The readout is a change, negative; call it "the order-1 model decrease (ḡ·u)²/(2uᵀGu)".
  3. The fact label (line 84) should carry E6's truncation for C and r, since they now come from the uncapped readout, not the region.
  4. Flops: corner() runs two root tests per corner (a1s3_split.py 155 and 159), and the line grid is 25 points (stepgap.py 137), so about 7.6e13 per state, 1.5e14 in total; wall time unchanged (about 3.5 s per corner measured in s150.log).
- R-H1b at the code audit: the I_K corner and the O4 readout are not written yet; trace them then.
- Prediction restated (unchanged): side reading θ_150 R(1) 0.03 (0.00–0.08), R(4) 0.13 (0.07–0.25), R(8) 0.26 (0.17–0.42), R(16) 0.52 (0.38–0.70), R(32) 0.92 (0.75–1.0); θ_500 about 0.8× at K ≤ 16, R(32) 0.85 (0.65–1.0); fitted r > 64 at both states (70%); dec(4096)/dec(1024) 2.5–4 (60%); Δ/cost flat in K, K set by memory (60%). New, for the readout: the O4 readout and the capped decrease differ by more than 20% at θ_150 for K ≥ 16 (70%, E8 edge binding; the proposer has 65%).
- Hard rules: Needed? (E5, E6 cited) and Lookups present; R-H2, R-H2a PASS.
R-H0a: PARTLY_ANSWERED
SIGN gate=P4 role=theory rule=R-H0a verdict=PARTLY_ANSWERED by=theory_admin:t5 contract_md5=1480161e10711b60a3e6703a9d7376b2 items=R-H0a
ROW: PASS
SIGN gate=P4 role=theory rule=ROW verdict=PASS by=theory_admin:t5 contract_md5=1480161e10711b60a3e6703a9d7376b2 items=R-H1,R-H2a,R-H00,R-H8

---
# theory_admin:t5, re-check of P4 rev 3 for the P1 error (owner, 2026-11-29: "The presence of a cap is a function of the analytic radius of the network."; theory/ESTIMATORS.md E10)
DECISION: the memory horizon K, chosen for the memory design by the per-flop trade-off, with no threshold.
QUOTE: bs_optimizer/theory/ESTIMATORS.md | So whether a step is capped is not a choice: a reference step, or a design that approximates it, stays in R by definition.
- No option or rule treats staying inside R as optional or tests it by leaving R: Δ(K) is read from corners scaled to their line optimum inside {ρ̂₃₂ > 1}, the root-test estimate (lines 7, 17), and the transport reading is marked invalid beyond M2's radius (lines 11–14).
- One label is required by E10's "For contracts" line, and it was my own round-2 fix that introduced the quantity: the O4 readout (line 18) is Φ₁'s change with R dropped. Label it "[truncation: R dropped; read as a model quantity, not a loss decrease, wherever η* ≥ ρ̂(u)]", and report per state the number of I_K corners with η* ≥ ρ̂₃₂. E6's fitted r is then a property of the order-1 model's information content; the decision does not rest on it (it reads Δ(K)/cost from the measured capped curve, line 10), so this is non-blocking for the verdict.
- Verdict unchanged.
R-H0a: PARTLY_ANSWERED
ROW: PASS
SIGN gate=P4 role=theory rule=ROW verdict=PASS by=theory_admin:t5 contract_md5=1480161e10711b60a3e6703a9d7376b2 items=R-H0a,R-H3

---
# theory_admin:t6, full audit of P4 rev 4 (2026-11-29; R-H0p on the whole contract; sub-audit `$SCRATCH/hn_logs/held/theory_admin6/subaudit/P4_theory_draft.md`; blocking quotes and the cost claim re-checked by me against the contract and `bench/a1s3_split.py` lines 108–124)
Audited: `$SCRATCH/hn_logs/held/active_admin/proposals/P4_memory_horizon.md`, md5 f6e815315bbfa787c8ddf25b2ed1d756. Calibration: PASS 12/12 this session. Not the author.
RULINGS:
- BEST_STEP line 19 "its the best step within the radius of convergence." (R is the owner's definition) — VIOLATED in wording: the root-test estimate is stated as R ("nothing is read from outside R").
- BEST_STEP line 21 "No frozen-kernel statements." — the O4 readout and the E6 fit are order-1, kernel at θ, R-dropped quantities, labelled [truncation: R dropped] (E10 "For contracts"); obeyed, but the CE loss-order label on G_D is missing.
- BEST_STEP line 191 — obeyed in the decision (a one-step decrease per step-flop); the per-flop wording needs the one-step label.
- Owner ruling on divergence classes (charter appendix, 2026-11-29: "Yes, if it diverges inside the radius of convergence, it's a software bug.") — no training runs here, so class (iii) cannot arise. A non-finite loss at an edge-bound corner is "left R or unclassified" (E10 item 5).
OWNER QUESTION: none.
R-H0p: FAIL
QUOTE: /pscratch/sd/c/cainslie/hn_logs/held/active_admin/proposals/P4_memory_horizon.md | corners are taken inside the root-test region; nothing is read from outside R;
- (1) The estimate is stated as R. At edge-bound corners, membership in R is undetermined (ACCOUNTS (7); ACCOUNTS (5) as relabelled today).
QUOTE: /pscratch/sd/c/cainslie/hn_logs/held/active_admin/proposals/P4_memory_horizon.md | r is reported as the theory's horizon quantity
- (2) r is E6's model parameter (order 1, isotropic noise [assumed; checkable on data, pending]), not a theory quantity. The rev-2 line is never retracted, though line 64 says the opposite.
QUOTE: /pscratch/sd/c/cainslie/hn_logs/held/active_admin/proposals/P4_memory_horizon.md | A large residual is E6's own truncation failing (single direction scale, isotropic noise), read as such.
- (3) The reading skips R-H2b order: E5's seen-batch bias, whose share grows with K, is a stand-in effect to rule out first.
QUOTE: /pscratch/sd/c/cainslie/hn_logs/held/active_admin/proposals/P4_memory_horizon.md | It is biased toward zero along what θ_k fitted
- (4) E5 proves only that the reading is not unbiased (size and direction [open]). "Biased toward zero" is an expectation from an order-1 argument, not a theory statement: label it so.
- R-H1 FAIL:
  - (a) The cost is K × 3F, but the K = 1 batch is SOAP's own gradient at θ_k (a1s3_split.py lines 117–121, gB), so re-evaluation costs (K − 1) × 3F. The per-flop rule and K_opt must use the step's total cost.
  - (b) Corner b's O4 readout is in-sample: u = P0 g_D scored with the same g_D, an upward bias of about (1 + r/32)². Score it on an independent set.
  - (c) F8's capped real-loss values are inverted through E6, whose object (line 17) is not the capped decrease (E8).
- R-H1b FAIL: the P4 code (I_K, readout, windows, the 4096 corner) is not written, so its trace is at the code audit. In existing code, every results.json gets "root_test_error": "2-9%" (a1s1b_red.py line 50, dumped at a1s3_split.py line 220), a band ACCOUNTS (7) withdrew at edge points.
- R-H2 FAIL (1). R-H2a FAIL: the ±20% target on Δ(K) is not checked against the 24→32 cap shift at edge-bound corners (5–12%) or the 25-point grid (≤ 4.5% per decrease). Report the capped decrease at both caps and read Δ(K) only where they agree.
- R-H3 FAIL: the CE G_D is "[truncation: loss expanded to order 2 in the output change]" (DESIGN §3) and is unlabelled. The transport range should be K ≤ 2–5 from the contract's own numbers (still K ≤ 3–6). Both are t5's rev-3 notes, unfixed.
- R-H00 PASS; R-H6 PASS (interim; constants disclosed); R-H7 PASS; R-H11 PASS (1 seed, preliminary); R-H14 PASS.
- Theory admin's prediction (replaces t5's; answers knowledge N1). The theory gives E1 [exact] (fresh noise ∝ 1/K) and E6 [truncation]. The rest rests on facts F8, F20 and on an order-1 "imprint" model of E5 (new, unaudited; to go to theory/inbox through a worker if it is kept; a model, not theory).
  - t5's P(r > 64 at both) = 70%, "Δ/cost flat in K" and dec(4096)/dec(1024) 2.5–4 are withdrawn. F8 and F20 at θ_500 agree on r ≈ 8–9 under that model.
  - Predictions (1 seed, CE, O4 readout unless said): the seen-batch I_K curve is non-monotone, peaking at K = 2–4 (65%; non-monotone at ≥ 1 state 75%); dec(1)/a 2–8 at θ_150 and 1.5–3.5 at θ_500 (75%); seen I_32 capped ≤ 0.3 b (75%); 4096 vs 1024 fresh readout 1.05–1.35 at θ_150 and 1.10–1.30 at θ_500 (70%); E6 on K ≤ 4 gives r 3–20 / 5–15 (60%); per-flop K ≤ 2 at both states (70%).
  - The model is off by about 2× on corner a's s_A, so the bands are wide.
- Required fixes: (1)–(4) above; (a)–(c) above; the results label from ACCOUNTS (7) in the P4 path; both-cap reporting; the two R-H3 labels; replace t5's prediction block; and a one-step label on the per-flop rule ("a one-step decrease per step-flop; the theory decides nothing about training per flop", BEST_STEP §8 line 191). Non-blocking: the flops for two root tests per corner (about 1.8×).
R-H0a: PARTLY_ANSWERED
SIGN gate=P4 role=theory rule=R-H0a verdict=PARTLY_ANSWERED by=theory_admin:t6 contract_md5=f6e815315bbfa787c8ddf25b2ed1d756 items=R-H0a
ROW: FAIL
SIGN gate=P4 role=theory rule=ROW verdict=FAIL by=theory_admin:t6 contract_md5=f6e815315bbfa787c8ddf25b2ed1d756 items=R-H0p,R-H1,R-H1b,R-H2,R-H2a,R-H3
VERDICT: BLOCK

---
# theory_admin:t6, round 4: P4 rev 5 (2026-11-29; R-H0p on the whole contract incl. the late-phase section, then my round-3 findings, then the row; sub-audit `$SCRATCH/hn_logs/held/theory_admin6/subaudit/P4_r4_draft.md`; blocking quotes re-checked by me)
Audited: `$SCRATCH/hn_logs/held/active_admin/proposals/P4_memory_horizon.md`, md5 f09d0b9c6408c54b0d122604313b8d2a.
RULINGS:
- BEST_STEP line 19, R is the owner's definition, and line 9, the cap is the edge of R: the 0.999·ρ̂₃₂ guard is labelled correctly. "Transport-valid" is claimed from an estimate (finding 3).
- BEST_STEP line 191: the per-flop rule must be a one-step decrease per step-flop. It is labelled so, but the rule computes something else (finding 1).
OWNER QUESTION: none.
R-H0p: FAIL
QUOTE: /pscratch/sd/c/cainslie/hn_logs/held/active_admin/proposals/P4_memory_horizon.md | K at the largest measured Δ(K)/cost(K) within the memory budget. No threshold.
- (1) Δ(K) = dec_F(I_K) − dec_F(a) divided by the whole step's cost is not a decrease per flop. Under E6 at θ_500 it chooses K = 4, where dec_F(I_K)/cost(K) chooses K = 2. Rank by dec_F(I_K)/cost(K) (or say which ratio and why).
QUOTE: /pscratch/sd/c/cainslie/hn_logs/held/active_admin/proposals/P4_memory_horizon.md | Where the spread exceeds ±20%, the decision is limited to the K where it does not.
- (2) At K = 1 the windows are one unseen batch and 31 seen ones, so the spread is mostly E5's seen-vs-unseen bias (age), not the error of Δ(K). Every prediction puts K = 1's spread above ±20%, so the clause excludes K = 1 whatever its value; K = 32 has one window and never can be excluded. Replace it with Δ(1)'s draw error from 16–32 fresh 32-sequence batches of the 4096 set.
QUOTE: /pscratch/sd/c/cainslie/hn_logs/held/active_admin/proposals/P4_memory_horizon.md | the measured transport-valid K (displacement m < 1 at both orders);
- (3) Transport validity (DESIGN M2) needs the radius of τ ↦ ∇L̄(θ + τd), which includes the loss. On CE the outputs-only root test does not see the loss softmax's singularities, as the contract's line 66 admits. "Valid" claimed from an estimate is R-H2. Label it "inside the outputs-only root-test estimate (not shown valid)". The sub-auditor's linearised logit-spread check (imaginary-part spread < π) is new and unaudited, and not merged.
QUOTE: /pscratch/sd/c/cainslie/hn_logs/held/active_admin/proposals/P4_memory_horizon.md | F20's full-information order-1 direction, the room reference inside the estimate, a stand-in
- (4) Corner d is edge-bound at both states, and b and F18's lowest point exceed it at θ_150, so "room reference" overstates it. The O4 readout's error is unstated: squaring g_F adds a noise bias. Use the product of two disjoint halves of F.
- Round-3 findings: almost all fixed; the ones left are non-blocking.
- Row: R-H00 FAIL (1, 2). R-H1 FAIL (1, 4). R-H2 FAIL (3). R-H2a FAIL (2, 4). R-H8 FAIL: flops understated 5–7×. In the code's own convention a root test on 1024 rows costs about 2.71e12, consistent with F20's 3.18e13 total, so with three root tests per direction the total is about 0.7–1.1e15, not 1.45e14; the wall time is about right. R-H1b: P4 code not yet written; existing paths traced. R-H3, R-H6, R-H7, R-H11, R-H14 PASS.
- Theory admin's prediction: as round 3 (E1 [exact], E6 [truncation; isotropy assumed, checkable], plus the unaudited order-1 imprint model, a model and not theory), updated with the edge_lin fact and F2/F10/F20's logged m. Corners sit at m ≈ 0.216/0.215 (a), 0.9965/0.462 (b) and ≈ 0.98 (d) at θ_150/θ_500. So edge binding is expected for b at θ_150 and the 4096 corner; the seen I_K corners and θ_500 are interior. dec(1)/a at θ_500 is 1.5–5. P(K ≤ 2) is 60% under the contract's rule and 70% under dec/cost. K-step displacements stay inside the root-test estimate for K ≤ 2–4 at θ_150 and K ≤ 8–16 at θ_500 (65%).
- Required fixes: (1) rank by dec/cost; (2) replace the spread clause with fresh-batch draw errors; (3) "not shown valid" labels for transport, with CE's loss singularities named; (4) the corner d label and the split-half readout; (5) the corrected flop total.
R-H0a: PARTLY_ANSWERED
SIGN gate=P4 role=theory rule=R-H0a verdict=PARTLY_ANSWERED by=theory_admin:t6 contract_md5=f09d0b9c6408c54b0d122604313b8d2a items=R-H0a
ROW: FAIL
SIGN gate=P4 role=theory rule=ROW verdict=FAIL by=theory_admin:t6 contract_md5=f09d0b9c6408c54b0d122604313b8d2a items=R-H0p,R-H00,R-H1,R-H2,R-H2a,R-H8
VERDICT: BLOCK

---
# theory_admin:t6, round 5: P4 rev 6 (2026-11-30; R-H0p on the whole contract, then my round-4 fixes, then new text; the sub-auditor of round 4 re-ran: `$SCRATCH/hn_logs/held/theory_admin6/subaudit/P4_r5_draft.md`; both blocking lines re-read by me)
Audited: `$SCRATCH/hn_logs/held/active_admin/proposals/P4_memory_horizon.md`, md5 53774575ae44cadc2edc8aaed181fe70.
RULINGS: BEST_STEP line 9, "The only cap is the edge of $R$.", and owner, charter line 395 (cap-set corners readable, labelled): obeyed in substance; the rule's wording conflicts (finding 2). BEST_STEP line 191: obeyed (the per-flop rule is now a decrease per step-flop).
OWNER QUESTION: none.
- Round-4 fixes: (1) rank by dec/cost: done (L27). (2) the spread clause is replaced in the decision (L34–35), but not in the self-check (finding 1). (3) transport labels: done. (4) the corner d label and the split-half readout: done. (5) flops: done.
R-H0p: FAIL
QUOTE: /pscratch/sd/c/cainslie/hn_logs/held/active_admin/proposals/P4_memory_horizon.md | **No spread is used as a bound:** window spreads limit the decision's reach; the 24→32 change and the cap dependence are reported as spreads.
- (1) The self-check (L106) still says window spreads limit the decision. L35 says "it limits nothing". Replace the clause.
QUOTE: /pscratch/sd/c/cainslie/hn_logs/held/active_admin/proposals/P4_memory_horizon.md | **Rule:** K at the largest measured dec_F(I_K)/cost(K) within that budget, on corners that are not edge-bound. No threshold.
- (2) L27 reads only corners that are not edge-bound, while L28 lets the chosen K rest on a cap-set corner, labelled. "Edge-bound" (code: hi or m ≥ 0.97) and "cap-set" (hi only) are different sets. State the rule once, with one term and its code definition.
- Row: R-H00 FAIL (2). R-H1, R-H1b (traced at the code audit), R-H2, R-H2a, R-H3, R-H6, R-H7, R-H8, R-H11, R-H14 PASS.
- Non-blocking:
  - L118 says "the imprint model's r, not E6's r". The quantity scored is the r of the E6 fit on K ≤ 4; name it so.
  - Wall time is about 16–20 min for both states, not 10 (inside the 30-min timeout).
- Prediction changes: P(K ≤ 2) is 70% under dec/cost. New: the relative s.d. of dec_F(I_1) over 16–32 fresh single batches is 0.10–0.40 at both states (50%; not decided by the theory). With the rule stated once, the chosen K rests on an interior corner at both states (70%). Other items are as in round 4.
- Required fixes: (1) replace L106's clause; (2) one rule term with its code definition, reconciling L27 and L28.
R-H0a: PARTLY_ANSWERED
SIGN gate=P4 role=theory rule=R-H0a verdict=PARTLY_ANSWERED by=theory_admin:t6 contract_md5=53774575ae44cadc2edc8aaed181fe70 items=R-H0a
ROW: FAIL
SIGN gate=P4 role=theory rule=ROW verdict=FAIL by=theory_admin:t6 contract_md5=53774575ae44cadc2edc8aaed181fe70 items=R-H0p,R-H00
VERDICT: BLOCK

---
# theory_admin:t6, addendum (2026-11-30): cost findings re-checked against the project's flop method
QUOTE: /pscratch/sd/c/cainslie/hn_logs/held/knowledge_admin5/FLOP_RULING_2026-11-30.md | **Ruling: the project's one method is matrix products only**
- The knowledge admin's ruling: the project counts flops with series_flops (oh1.py lines 103–105, bso.py lines 356–357). a1s1b_red.py's flops() is an upper bound, about 4.9× at K = 32.
- My round-4 R-H8 finding ("flops understated 5–7×; a root test on 1024 rows costs about 2.71e12") used that upper bound, so it is withdrawn. By series_flops a root test at K = 32 on 1024 rows is 32 × series_flops(32) ≈ 32 × 115 F ≈ 5.5e11 flops, close to rev 4's original 4.8e11.
- Contract rev 6 line 136 and fix 6 now restate the total "by the code's own counter" as 0.7–1.1e15. That must be restated by series_flops, about 1.5–2e14 (rev 4's 1.45e14 plus the second cap). Mixing the counters in one comparison is a FAIL under R-H4 (ruling).
- This is a cost-label fix carried into the next round. It does not change the round-5 verdict, which rests on R-H0p and R-H00.
R-H0a: PARTLY_ANSWERED
ROW: FAIL
VERDICT: BLOCK
