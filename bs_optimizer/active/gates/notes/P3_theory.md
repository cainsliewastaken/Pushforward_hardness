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
