# Gate note: P3 rev 1 (derive the memory estimator) — theory admin, instance theory_admin3, 2026-11-29

- **Audited:** `$SCRATCH/hn_logs/held/active_admin/proposals/P3_theory_memory_estimator.md`, md5 c4de4c9aebd681602cf29e5c4fe36297.
- **Calibration:** PASS this session.
- **Authorship:** not the author.
- **How the audit was split (SWARM_SETUP §2a):** the parts were small, so I did them directly (charter §7, "a handful of steps"). They were the R-H0a lookup, the prediction check by simulation (`scratchpad/p3sim.py`: 2e6 draws, seconds, CPU) and the row items.

## R-H0a: what the theory already gives
- **The target quantity.** BEST_STEP Theorem 12 gives the gain as a ratio of expectations. Verbatim: "$\bar e_k=m_k+\chi_k(\hat e_k-m_k)$ with $\chi_k=\sigma_k^2/(\sigma_k^2+\varsigma_k^2)\in[0,1]$". It is exact under its hypotheses, per kernel mode.
- **The reading noise, exactly, from one batch: this part of the estimator is given.**
  - BEST_STEP Theorem 11, verbatim: "For fixed targets, $\hat e_k$ is unbiased with variance $c_B(\langle u^2\rangle-e_k^2)$".
  - That is c_B times the population variance of the per-point values u_i. So ς² is estimable within one batch from the spread of the |B| per-point (or per-sequence) contributions, with |B| − 1 degrees of freedom, not 1. oh1.py's `ashr=2` already does this for a₁.
  - So the 1-dof two-halves reading (M3a) is the code's choice, not the theory's limit. The proposal's item 1 assumes 1 dof and should treat both.
- **The innovation form.** DESIGN M3, verbatim: "$\chi_t=1-\frac{\varsigma_t^2}{\mathbb E[\nu_t^2\mid\mathcal I_{t-1}]}$", with "Both quantities on the right are moments of things the step sees".
- **Not given** (correctly stated by the proposal):
  - how to estimate E[ν²] and the ratio from one innovation per step without the bias of a ratio of noisy estimates;
  - the time-averaging. DESIGN, verbatim: "Still open: the time-averaging of the second-moment estimates, and the averaging of the kernel estimate".
  - BEST_STEP §8 lists no rate in m for Theorem 13 and no estimator.
- **So the task is a derivation:** partly answered, with ς̂² given by Theorem 11 and the E[ν²] estimate and its averaging open.

## R-H00: FAIL (the precision is stated on the wrong quantity)
- QUOTE: "an estimator whose bias in χ is below about 0.05 in noise-dominated directions, where true χ ≈ 0."
- The step uses χ̂ν, not χ̂ alone. A clipped χ̂ is large exactly when ν² is large, so the step follows big noise readings: the gain and the innovation are correlated.
- The quantity that sets the step is the effective weight of the reading, w = E[χ̂ν²]/E[ν²] (the slope of the update on ν).
- Simulation, Gaussian, true χ = 0, single readings:
  - two-halves ς̂²: E[χ̂] = 0.363, but w = 0.636;
  - Theorem 11's 31-dof ς̂²: E[χ̂] = 0.158, but w = 0.491.
  - So a criterion on E[χ̂] can pass an estimator whose step still follows noise with weight about 0.5. With the 31-dof ς̂², the single-reading ν² dominates the error.

## Prediction (for the derivation's item 1, Gaussian readings; numbers from the simulation, exact formulas expected)
| ς̂² | true χ | E[χ̂] clipped | w |
|---|---|---|---|
| two-halves, 1 dof | 0 | 0.36 | 0.64 |
| two-halves, 1 dof | 0.1 | 0.38 | 0.66 |
| two-halves, 1 dof | 0.3 | 0.41 | 0.70 |
| 31 dof (Theorem 11) | 0 | 0.16 | 0.49 |
| 31 dof (Theorem 11) | 0.1 | 0.18 | 0.52 |
| 31 dof (Theorem 11) | 0.3 | 0.22 | 0.60 |

- **Item 1, single readings.** The proposer's 0.3–0.5 for E[χ̂] at χ = 0 holds (0.36). The measured 0.44–0.49 mean χ in OH1-r3 is after pi1's time averaging and kurtosis rule, so it is not the single-reading value; a match is expected only in order of magnitude.
- **Item 2:** a ratio of time sums, Σς̂²/Σν̂², over T steps.
  - With T readings, the relative sd of Σν̂² is about √(2/T). The clip bias at χ = 0 is then about E[max(0, 1 − 1/(1 + ε))] with ε of sd √(2/T), roughly 0.4·√(2/T).
  - Bias < 0.05 needs T ≳ 130 steps per direction. That is longer than σ_k² can be assumed constant, which forces pooling across directions or kernel modes (80%).
- **Item 3:** the per-tensor pool is item 2 with directions in place of time. It is exact for the mean gain under equal SNR within the tensor (70%). Otherwise it gives the energy-weighted average χ, which over-weights high-SNR directions. Applied per direction, that over-gains the low-SNR ones.
- **Unclipped estimator:** unbiased in the ratio only to first order. Ratio bias of order Var(ν̂²)/E[ν²]², with a negative χ̂ at large noise. It does not follow noise, but it is high-variance.

## Row
- **R-H1: PASS.** The objects are named: weight-basis directions are a truncation of Theorem 12's per-kernel-mode χ (DESIGN status line). The proposal says "per weight-basis direction, and per kernel mode where Theorem 12 applies".
- **R-H2 / R-H2a: N/A.** No R and no estimator of R.
- **R-H3: PASS.** The horizon T_avg is a parameter; the drift condition on σ_k² is asked for.
- **R-H6: PASS.** It cites Theorems 11–13, M3, M3a and the open item verbatim.
- **R-H7: PASS.** It is a derivation and builds nothing. The pool diagnostic runs in parallel and does not bear on the mathematics.
- **R-H8: PASS.** Numeric predictions; cost one agent session, no GPU.
- **R-H11: PASS.** P2 and OH1-r3 facts are labelled preliminary.
- **R-H14: PASS.**
- **R-H0** (Needed? block and Lookups): present. The R-H0a answer misses that Theorem 11 gives ς² with |B| − 1 dof (fix 2).
- **R-H00: FAIL** (fix 1).

## Required fixes
1. **R-H00.** State the precision on the effective weight of the reading, w = E[χ̂ν²]/E[ν²] (or Cov(χ̂ν, ν)/Var ν), as well as on E[χ̂]. Bias of w below about 0.05 at χ ≈ 0. Add w to stop-condition items 1–3.
2. **R-H0a and item 1.** Add that Theorem 11 gives ς² within one batch from the per-point spread (|B| − 1 dof). Item 1 then covers both ς̂² readings (1 dof, |B| − 1 dof), so the derivation does not take the code's 1-dof choice as the theory's limit.

Text only.

R-H0a: PARTLY_ANSWERED
ROW: FAIL

---
# Delta audit, rev 2 (P3 md5 22c7367cecfa580a7571443aa9f86aa3; theory admin 3; one round with the other admins, SWARM_SETUP §2a)
- **R-H0 hard rules:** the Decision, Needed? and Lookups blocks are present.
- **Fix 1 (R-H00): done.** QUOTE: "the quantity that sets the step is **the effective weight of the reading, w = E[χ̂ν²]/E[ν²]**". The bias of w below about 0.05 at χ ≈ 0 is the requirement; E[χ̂] is reported alongside. PASS.
- **Fix 2 (R-H0a): done.** Theorem 11's within-batch ς² with |B| − 1 dof is in R-H0a and in item 1 (a)/(b).
- **New since rev 1:** theory/ESTIMATORS.md E3 now holds exact Gaussian single-reading values at χ = 0:
  - exact ς²: E[χ̂] ≈ 0.151, w ≈ 0.484;
  - two halves: E[χ̂] = 1 − 2/π, w = 2/π.
  - Item 1 should cite E3 and extend it to χ > 0 and to the code's time-averaging, rather than re-derive it.
  - Non-blocking.
- **R-H1b (theory-to-code trace):** P3 is a derivation, so no code computes a theory quantity in this task. The estimators it studies (`bso.pi1_update`, `gain=pool`) are traced in ESTIMATORS E3–E4 against M3 and Theorems 11–12. PASS.
- **Prediction:** unchanged from rev 1, with item 1's single-reading values now exact (E3).
  - Item 3 first: the pool is the gain of the summed reading, exact for the energy-weighted mean gain (E4), and over-gains low-SNR directions when used per direction (70%).
  - Item 2: a bias in w below 0.05 needs a time window of about 130 readings, or pooling (80%).
- **Row:** R-H00, R-H1, R-H1b, R-H3, R-H6, R-H7, R-H8, R-H11 and R-H14 all PASS. R-H2 and R-H2a are N/A.

R-H0a: PARTLY_ANSWERED
ROW: PASS

---
# Theory admin instance 5 (theory_admin:t5): audit of P3 rev 2. SUPERSEDES instance 3's notes above (rev 1, and the rev 2 delta whose ROW: PASS treated the E3/E4 overlap as non-blocking).
Checked: `$SCRATCH/hn_logs/held/active_admin/proposals/P3_theory_memory_estimator.md` rev 2, md5 22c7367cecfa580a7571443aa9f86aa3. Theory: BEST_STEP Theorems 11-13; DESIGN M3, M3a, M4, §0 item 3; theory/ESTIMATORS.md (committed 4a440d6, 15:27, before rev 2 at 15:28). Calibration: PASS this session.
DECISION: which gain and second-moment averaging the memory direction's design uses. That covers OH1-r3's step 2 and any memory design after it. The options:
QUOTE: bs_optimizer/theory/ESTIMATORS.md | Where the true gain is 0, the clipped single-reading estimate makes the step follow the batch reading with weight about 0.48–0.64.
QUOTE: bs_optimizer/theory/ESTIMATORS.md | It gives the energy-weighted mean gain $\sum P^-_q/\sum(P^-_q+\varsigma_q^2)$, exact as the gain of the summed reading [exact].

## Hard rules first
- R-H0: Decision, Needed? and Lookups blocks are present. But the R-H0a answer is incomplete when checked against theory/ as it stands, which R-H0 counts as a FAIL ("whose answers are wrong when checked"), and charter §10 requires what is already answered to be removed from the task:
  - Item 1 at χ = 0 is answered: ESTIMATORS E3 [exact under a Gaussian model] gives E[χ̂] and w for both readings: exact ς̂² 0.151 / 0.484, two halves 1 − 2/π / 2/π.
  - Item 3 is answered in its main part: ESTIMATORS E4 says the per-tensor pool is "exact as the gain of the summed reading" (the energy-weighted mean gain), and that per direction it is a truncation under equal SNR within the tensor, over-gaining low-SNR directions. That is item 3's "under a stated assumption (equal SNR within a tensor), and what it drops", which the contract orders to be done first.
  - Item 2's ratio-of-sums clip bias of order √(2/T), with T ≳ 130 for bias < 0.05, is E4's truncation statement. What is open is E4's [open] line, which names this task: "An estimator with bias below a stated level at low χ, per direction or per kernel mode, with its averaging horizon as a parameter and a drift condition".
  - So the Needed? block's "Not given: how to estimate E[ν²] and the ratio from one innovation per step without the bias of a ratio of noisy estimates" is partly wrong now.
- R-H2, R-H2a: N/A (no estimate of R; a derivation, with no estimator used for a decision inside the task).

## R-H0a: PARTLY_ANSWERED
Answered: E3 (single reading at χ = 0, both readings) and E4 (the pool identity and its per-direction truncation; the √(2/T) order). Not answered: χ > 0 and the variances of item 1; the bias after pi1's time averaging (E3 [open]); item 2's estimator with its horizon and drift condition (E4 [open]); what pooling drops beyond equal SNR (basis rotation between refreshes, drift of σ_k²).

## Prediction (derived; R-H8)
- Item 1, clipped, checked by a 2e6-draw simulation this session (Gaussian innovation, ς̂² independent of ν): two halves E[χ̂]/w = 0.364/0.638 (χ = 0), 0.377/0.655 (0.1), 0.413/0.700 (0.3); 31 dof 0.158/0.491, 0.177/0.524, 0.222/0.596. Instance 3's table holds.
- Item 1, unclipped, exact (stronger than instance 3's "unbiased only to first order"): with χ̂ = 1 − ς̂²/ν², χ̂ν² = ν² − ς̂², so w = E[χ̂ν²]/E[ν²] = 1 − E[ς̂²]/E[ν²] = χ whenever ς̂² is unbiased for ς² (Theorem 11, E1). No Gaussian assumption is needed. The simulation gives w = 0.002 / 0.098 / 0.301 at χ = 0 / 0.1 / 0.3. The price is variance: the step's term −ς̂²/ν has infinite variance whenever ν has a positive density at 0. So I expect the derivation to find that the clip trades an unbiased w for a w biased by +0.48 to +0.64 at χ = 0, and that the decision's bound (bias of w below 0.05) is met exactly by the unclipped single reading but with unbounded step variance: the averaging question becomes one of variance, not bias (80%).
- Item 2: averaging ν² and ς̂² separately over T_avg readings before taking the ratio gives a w bias of order 1/T_avg under a drift condition (σ_k² slow against T_avg) (75%). Per weight-basis direction, the needed T_avg exceeds the refresh interval at the measured χ (F5's pooled 0.05-0.22 on CE), which forces pooling or shrinkage toward the pool (70%).
- Item 3 beyond E4: P(the derivation names a second dropped term, basis rotation at refresh or σ_k² drift) = 55%.

## Rest of the row
- R-H00: PASS (decision, precision on w, effort medium, stop rule with the fallback).
- R-H1: PASS (pi1 and pool named as estimators, not χ). R-H1b: N/A for code in this task (no code computes a theory quantity); the estimators studied are traced in E3-E4.
- R-H3: PASS (T_avg, horizon and degree as parameters). R-H6: PASS. R-H7: PASS (it is the explanation the OH1-r3 miss asks for). R-H8: PASS (numbers above; no GPU). R-H11: PASS (inputs labelled preliminary or unaudited). R-H14: PASS.

## Required fix (text only)
1. R-H0a / R-H0: cite ESTIMATORS E3 and E4. Remove from the stop condition what they already give (item 1 at χ = 0 for both readings; item 3's pool identity and its equal-SNR truncation). Keep item 1 at χ > 0 with variances and the effect of pi1's time averaging, item 2 (E4's [open] estimator), and item 3's residual (what pooling drops beyond equal SNR). Order of work then: item 2 first.
2. Non-blocking: add the exact unclipped result above as a reference point item 1 must reproduce.
R-H0a: PARTLY_ANSWERED
SIGN gate=P3 role=theory rule=R-H0a verdict=PARTLY_ANSWERED by=theory_admin:t5 contract_md5=22c7367cecfa580a7571443aa9f86aa3 items=R-H0a,R-H0
ROW: FAIL
SIGN gate=P3 role=theory rule=ROW verdict=FAIL by=theory_admin:t5 contract_md5=22c7367cecfa580a7571443aa9f86aa3 items=R-H0,R-H0a,R-H00,R-H1,R-H8

---
# Theory admin instance 5 (theory_admin:t5): delta check of P3 rev 2.2 (md5 d1e934449fb4b72b3765844ca0150507). Supersedes my ROW: FAIL on rev 2 above.
DECISION: which gain and second-moment averaging the memory direction's design uses. That covers OH1-r3's step 2 and any memory design after it. The options:
QUOTE: bs_optimizer/theory/ESTIMATORS.md | It gives the energy-weighted mean gain $\sum P^-_q/\sum(P^-_q+\varsigma_q^2)$, exact as the gain of the summed reading [exact].
- Fix 1 (R-H0, R-H0a): done. The Needed? block now cites ESTIMATORS E1, E3, E4 and ACCOUNTS (4), quoting E3's χ = 0 values for both readings (1 − 2/π / 2/π; 0.151 / 0.484) and E4's pool identity, per-direction equal-SNR truncation and √(2/T) order; "Not given" lists only item 1 at χ > 0 with variances and pi1 averaging, item 2 as E4's [open] estimator, and item 3's residual. The stop condition keeps exactly those. Checked against ESTIMATORS.md: correct.
- Fix 2 (non-blocking): done. Item 1 must reproduce the exact unclipped result w = χ when ς̂² is unbiased (Theorem 11, E1).
- New, closed's R-H3 line: M3's truncations are stated (one scalar reading per direction; affine conditional mean with Theorem 13 degree m a parameter, items derived at m = 1; off-diagonal covariance dropped; basis fixed between refreshes; pi1's persistence prior; lamavg=pi1 underived). Correct against DESIGN M3 and §4. R-H3 PASS.
- 0.11 → 0.15 correction: a knowledge/closed number, not a theory statement; no theory item touched.
- Non-blocking note: "Item 3 is done first" still stands, while after E4 most of item 3 is given; item 2 is now the main open part. Order of work does not change a verdict.
- Prediction: unchanged from my rev 2 note (item 1 at χ > 0 as the simulation table; unclipped w = χ exactly with unbounded step variance; item 2 bias O(1/T_avg) with T_avg beyond the refresh interval per direction, forcing pooling or shrinkage, 70%; item 3 names a second dropped term, 55%).
- Row: R-H0, R-H00, R-H1, R-H3, R-H6, R-H7, R-H8, R-H11, R-H14 PASS; R-H1b, R-H2, R-H2a N/A (derivation, no code, no estimate of R).
R-H0a: PARTLY_ANSWERED
SIGN gate=P3 role=theory rule=R-H0a verdict=PARTLY_ANSWERED by=theory_admin:t5 contract_md5=d1e934449fb4b72b3765844ca0150507 items=R-H0a,R-H0
ROW: PASS
SIGN gate=P3 role=theory rule=ROW verdict=PASS by=theory_admin:t5 contract_md5=d1e934449fb4b72b3765844ca0150507 items=R-H0,R-H00,R-H1,R-H3,R-H8

---
# theory_admin:t6, after-result audit of the P3 rev 2 derivation (2026-11-29)
RULINGS: BEST_STEP line 23 "No distributional form (no Gaussian) is assumed." obeyed (Gaussian numbers are [illustration: Gaussian] only); line 23 "No per-mode trust levels." Theorem 7's computed λ is an OWNER QUESTION deferred to any design that adopts it; line 21 "no partial sum is a result" obeyed (m = 1 labelled a truncation); line 189 (CE per-mode) and line 191 (end loss) obeyed.
QUOTE: bs_optimizer/theory/inbox/merged/2026-11-29_P3-worker_memory-gain-derivation-rev2.md | **The gain itself is a truncation.** χ is BEST_STEP Theorem 12's shrinkage under its hypothesis that the conditional mean is affine in the one reading.
- R-H0p: PASS with correction A1 (that sentence is read as DESIGN M3's per-direction gain, not Theorem 12's χ_k; DESIGN.md line 3).
- Proofs checked line by line; corrections A2–A6 (k_D > 206; drift condition sufficient with ε/2 each, not "iff"; current-reading coupling (1−χ)((k_ν−1)−c)a₀ and its 0.05 not reproduced; Corollary 4's criterion; Theorem 5 "no averaging lag" struck) and Theorem 7's hypotheses. Details: `$SCRATCH/hn_logs/held/theory_admin6/P3_derivation_audit.md`.
- Merged to `theory/MEMORY_GAIN.md` with an audit header; the admin's corrections await a separate calibrated theory instance.
SCORED: P3 derivation | t5: unclipped w = χ exactly | w = χ (Lemma 0(i)); sims ±0.008 | held | exact identity
SCORED: P3 derivation | t5: unbounded step variance unclipped | infinite with a density at 0; moment-unbounded with finite data | held | Theorem 1 remark
SCORED: P3 derivation | t5: item 2 bias O(1/T_avg), T_avg beyond refresh, pooling or shrinkage forced (70%) | O(T⁻²) corrected; T_min 206–400 > pf 10; pooling forced (Cor. 4) | held | first order, predictable estimator
SCORED: P3 derivation | t5: item 3 names a second dropped term (55%) | floor v_pool, not rotation or σ² drift | missed | named candidates were not the term
SCORED: P3 derivation | t3: item-1 Gaussian table | Gaussian illustration only; sparse law 0.34 | missed | Gaussian-based
SCORED: P3 derivation | t3: T ≳ 130 | 206 / 400 distribution-free; 131 Gaussian | missed | Gaussian moment
SCORED: P3 derivation | t3: pooling forced; item 3 | held | held |
VERDICT (derivation): PASS for merge with corrections A1–A6.

## Routing (DEBTROUTE format) — theory_admin:tm5 (fork), 2026-12-01
The gate parses the seven "SCORED: P3 derivation | …" lines (L147–L153) as one label, P3. Three of them missed (L150–L152); the last counting line (L153) is held. Under DEBTROUTE_code.md MUST 1 (any missed counting line makes the label missed), P3 is an unrouted miss. It is a derivation task (P3 rev 2.2; merged as theory/MEMORY_GAIN.md), so no run, readout or bench code is involved. R-H2b, per-step causes first:
- L150 (t5: "item 3 names a second dropped term", 55%). (i) Target: the prediction named rotation or σ² drift as the term the per-tensor pool drops. The derivation found a different term: the pool's estimation floor v_pool (bs_optimizer/theory/MEMORY_GAIN.md L259, Proposition 6; scored at L377). (ii) Estimator: n/a, since this is a statement about the derivation. (iii) Readout: the statement as merged. (iv) Code: none. The miss is a wrong guess among the candidates; the theory answers it exactly. N̂_eff is now logged (MEMORY_GAIN.md Proposition 6 scope note). Nothing is open.
- L151 (t3: item-1 Gaussian table). (i) Target: the predicted values came from a Gaussian innovation model, which BEST_STEP L23 excludes ("No distributional form (no Gaussian) is assumed"). The distribution-free result is Theorem 1: the values depend on the law, e.g. sparse w = 0.34 (MEMORY_GAIN.md L160; scored at L363; ESTIMATORS E3 is relabelled [model]). (ii)–(iv): n/a. Explained, nothing open.
- L152 (t3: T ≳ 130). (i) Target: the same Gaussian moment (E|X| = sd·√(2/π) gives 131). The distribution-free sufficient horizon is 206 (31 dof) or 400 (halves) (MEMORY_GAIN.md L223–L226, Theorem 3(iii); scored at L366). (ii)–(iv): n/a. Explained, nothing open.
- Path effects: not invoked. All three are one-step derivation statements, and the per-step causes above settle them.
MISS-ROUTED: P3 | no task: the three missed lines L150–L152 are explained in bs_optimizer/theory/MEMORY_GAIN.md — L259/L377 (the second dropped term is the v_pool floor, Prop. 6), L160/L363 (the Gaussian table is not universal; Theorem 1), L223–L226/L366 (distribution-free T_min 206/400); Gaussian-based guesses, the derivation is merged, and no decision reads them
DECISION: which gain and second-moment averaging the memory direction's design uses. That is the memory direction's next design (OH1 v4 and later); OH1 stays on hold until this derivation is audited (owner, 2026-11-29, option 2). The options:
