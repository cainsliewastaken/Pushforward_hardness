# E6S.u1.u1: the diagonal metric's r against the step's metric on MSE and CE: what the saved tables say about the why (derivation from saved output; no run, no code)

AUTHOR theory (dispatcher fork, job 20261214-104834_E6S.u1.u1_draft_4a7a, HEAD 204a9f20, 2026-12-14). Opened by difference 1 of `records/facts/e6s_mse.json` (fact DF94).

**Why question:** on MSE, why does the diagonal metric P̃ read the noise-to-prior ratio r at 3.517 times the step's-metric value at k = 100 but 1.127 times at k = 300, while the unweighted form reads 0.96 and 0.88 times it (on CE 1.4–2.0 times)?

**Restatement.** Goal: the highest accuracy per flop, no bar. This splits the saved ratios with exact identities. Seven states (MSE 2, CE 5), 1 seed, states that share their fresh batches and pool halves within a loss: preliminary. One step, order 1, weight basis; nothing about a kernel mode, training or the end loss.

## Decision (R-H00)
- **Next decision it changes:** whether a task is opened to measure why (H's spectrum along the signal and the noise, H of §1), or the why is held with revive triggers.
- **Precision needed:** a factor of 2 on r (THEORY §5, "Precision needed" under Theorem 5.7); a design reads r in the step's metric M, so the why enters no number it uses.
- **Expected effort:** small: identities and arithmetic on two saved tables.
- **Stop condition:** the split at the seven states and the choice. No second round.

## Needed? (R-H0a–c)
- **R-H0a theory:** partly. Proposition 5.10 puts r in the metric M (`theory/THEORY.md:537`); Theorem 4.9(6) implies no correlation between a mode's noise share and its λ on squared error (`theory/THEORY.md:410`); §2.9a item 2 gives no bound from a diagonal model (`theory/THEORY.md:234`). None states what sets r_P̃/r_M at a state.
- **R-H0b knowledge:** partly. DF94 has the MSE ratios and leaves the why open (`knowledge/facts/DF94.md:34`); DF89 the CE ones (`knowledge/facts/DF89.md:31`). The split with and without the prior was not formed.
- **R-H0c closed:** not tried.

## 1. Identities [exact, algebra]
As E6S.u1 §1: y = P̃^{1/2}s, H = P̃^{1/2}GP̃^{1/2}, Σ_y the noise covariance in y, r_P̃/r_M = h_s/h_n, h_s = yᵀHy/yᵀy, h_n = tr(HΣ_y)/tr Σ_y. s = x − m⁻ gives rm; s = x gives r0.

**Covariance form.** Let (μ_j, q_j) be H's eigenpairs on the space used, a_j = (q_j·y)² > 0, ρ_j = q_jᵀΣ_y q_j / a_j, and E, Cov taken with weights a_j/Σa. Then

h_s/h_n = 1 − Cov(μ, ρ) / E[μρ].

So P̃ reads r above M's value exactly when directions of higher H-curvature carry a lower noise-to-signal ratio, and the two agree when μ and ρ are uncorrelated. (Proof: h_s = E μ and h_n = E[μρ]/E ρ.) With I in place of P̃ and H = M the same form holds for the unweighted reading, with another H.

If P̃ were G⁺, H would be the projector and r_P̃ = r_M for every signal and noise. So r_P̃ ≠ r_M shows that P̃ is not a rescaled G⁺ on the space used; it does not say which of signal or noise is placed where.

## 2. Split by the prior [exact identity; arithmetic on the saved tables]
rm_P̃/rm_M = (r0_P̃/r0_M) × f, f = (rm_P̃/rm_M)/(r0_P̃/r0_M). The first factor is the gradient x alone against the noise; f is what subtracting the prior m⁻ does.

| loss, state | P̃: x alone | P̃: about m⁻ | f | I: x alone | I: about m⁻ |
|---|---|---|---|---|---|
| MSE a1 k100 | 3.64 | 3.52 | 0.97 | 1.23 | 0.96 |
| MSE a1 k300 | 1.90 | 1.13 | 0.59 | 0.82 | 0.88 |
| CE a1 k60 | 2.62 | 1.81 | 0.69 | 1.78 | 1.44 |
| CE a1 k100 | 4.22 | 3.02 | 0.72 | 2.15 | 1.85 |
| CE a1 k300 | 2.86 | 1.97 | 0.69 | 1.73 | 1.48 |
| CE a2 k60 | 2.89 | 2.57 | 0.89 | 2.12 | 1.98 |
| CE a2 k100 | 3.11 | 2.52 | 0.81 | 1.90 | 1.75 |

(Values are r_W/r_M. From `$SCRATCH/hn_logs/bso_E6S/{mse,ce}/e6s_{mse,ce}.json`; every S resolved. r0_M − r0_P̃ is negative by more than 2 SE at all seven states; no SE of f was formed.)

Readings (preliminary):
1. **The prior is not the source of the P̃ offset.** The gradient's own signal already sits at higher H-curvature than the noise at all seven states, and subtracting m⁻ moves the ratio toward 1 at all seven (point estimates). An explanation through what m⁻ omits (Theorem 3.2's transport term) as the cause of the offset is not supported.
2. **The MSE change from k = 100 to 300** (factor 3.12) is 1.92 from x alone times 1.63 from the prior term. Both move; neither is the whole. The two states are one realisation each of the prior error.
3. **The unweighted form is not closer by any property derived here.** On x alone it reads 0.82–2.15 times M's value; on CE it is as far as 1.98 times about m⁻. It has another H (= M) and so another covariance in §1; no statement of the theory orders the two covariances.

The factors h_s and h_n are not compared across states: each carries P̃'s overall scale, which cancels only in their ratio.

## 3. What stays open
**[open]:** why Cov(μ, ρ) is negative for H = P̃^{1/2}GP̃^{1/2}, why it is nearer zero at MSE k = 300, and why it differs for H = M. A measurement would need the signal's and the noise's weights over H's spectrum (a Lanczos or per-direction readout with G); no saved table holds them (M is saved as one number per state, not per tensor).

## Decision taken
No task and no run. The why is **held**: E6S rule 1 already reads r with G on both losses, and E6S.u1 §4 reads r_M directly, so no decision reads the answer.

**Revive:** (T1) a signed design contract uses the P̃ reading or the unweighted reading of r (or a P̃ curvature reading in place of G's) in a decision; (T2) a design contract makes r_M's cost bind and asks for a corrected cheap form; (T3) more states or seeds of E6S exist and r_P̃/r_M changes by more than a factor 2 between states of one trajectory that a schedule would use.

## Cost
None: arithmetic on saved output. No GPU, no Slurm.

## Lookups
- Theory: Proposition 5.10; Theorem 4.9(6); Theorem 3.2; §2.9a. New: the covariance form of §1 and the split of §2.
- Facts: DF94, DF89 (preliminary), DF23. Saved output: `e6s_mse.json` (md5 1620e52c), `e6s_ce.json` (md5 5fdb8046).
- Tried before: E6S.u1 (identity, CE only; its why left open with no trigger; this gives it one). `closed/INDEX.md`: no entry asks this; OH4 (on hold) is the diagonal model used to choose a step.
- Predictions: none (no run). Stuck loop: no.
