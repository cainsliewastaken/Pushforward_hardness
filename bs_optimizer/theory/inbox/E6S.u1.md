# E6S.u1: why the diagonal metric reads r higher than the step's metric, and whether a design can correct it (derivation from saved output; no run, no code)

AUTHOR theory (dispatcher fork, job 20261214-065706_E6S.u1_draft_4220, HEAD 2976ffbd, 2026-12-14). Opened by difference 1 of `records/facts/e6s_ce.json`.

**Why question:** fact DF89 reads the noise-to-prior ratio with W = P̃ at 1.812–3.023 times its value with the step's metric M = P̃GP̃ (unweighted: 1.438–1.984 times). Why, and can a design correct the reading from its own state?

**Restatement.** Goal: the highest accuracy per flop, no bar. This reads the saved table of e6s_ce and adds one identity and one count. CE, five states, 1 seed: preliminary. One step, order 1, weight basis; nothing about a kernel mode, training or the end loss.

## Decision (R-H00)
- **Next decision it changes:** how DERIV's data-per-step choice gets r: by correcting the diagonal-form reading, or by reading the step's metric itself.
- **Precision needed:** a factor of 2 on r (THEORY §5, "Precision needed" under Theorem 5.7).
- **Expected effort:** small: the two factors of the identity follow by arithmetic from the N and rm that e6s_ce already printed.
- **Stop condition:** the identity, its two factors at the five states, and the choice. No second round.

## Needed? (R-H0a–c)
- **R-H0a theory:** partly. Proposition 5.10 gives r in the metric M and says it is read in the step's own metric (`theory/THEORY.md:537`); §2.9a item 2 says a diagonal model supplies no bound on the coupled form (`theory/THEORY.md:234`). Neither states what r_P̃/r_M is made of, nor how a design reads r_M.
- **R-H0b knowledge:** partly. DF89 has the ratios and leaves the why unread (`knowledge/facts/DF89.md:31`). N and rm per metric are printed (node log below); the two factors were not formed.
- **R-H0c closed:** not tried.

## 1. Identity [exact, algebra]
s = x − m⁻ (x for r0), Σ the covariance of one batch reading, W symmetric PSD, r_W = tr(WΣ)/sᵀWs (both positive). Put y = P̃^{1/2}s, Σ_y = P̃^{1/2}ΣP̃^{1/2}, H = P̃^{1/2}GP̃^{1/2}. Then M = P̃^{1/2}HP̃^{1/2} and

r_P̃ / r_M = h_s / h_n,  h_s = yᵀHy / yᵀy,  h_n = tr(HΣ_y) / tr(Σ_y).

h_s is the mean curvature of H seen by the signal, h_n the mean seen by the noise. It holds term by term for the estimates too (the same N and S sums). So r_P̃ differs from r_M only if H is not a multiple of the identity on the space used **and** the signal and the noise weight its eigen-directions differently; a common scale of P̃ or G cancels. The same with I in place of P̃ and H = M.

## 2. The five CE states (arithmetic on `$SCRATCH/hn_logs/node/e6s_ce.log`, N and rm per metric; 1 seed, preliminary)
| state | h_n = N_M/N_P̃ | h_s = S_M/S_P̃ | h_s/h_n |
|---|---|---|---|
| a1 k60 | 17.9 | 32.5 | 1.81 |
| a1 k100 | 13.5 | 40.7 | 3.02 |
| a1 k300 | 9.66 | 19.0 | 1.97 |
| a2 k60 | 17.0 | 43.6 | 2.57 |
| a2 k100 | 10.9 | 27.4 | 2.52 |

(S = N/rm.) At all five states the signal sits at higher curvature of H than the noise. That is why P̃ reads r high. **[open]:** why the signal and the noise weight H this way at these states, and why the unweighted form is closer than P̃ (it has another pair of factors, not this H). No statement of the theory implies either (Theorem 4.9(6): signal and noise of a mode scale alike on squared error; nothing is said for CE). No prediction is made.

## 3. Correction from the state alone
h_s/h_n contains G between basis directions. The state holds Q and the diagonal λ, which do not fix it (§2.9a item 2). So there is no derived correction of the P̃ reading. A constant divisor fitted to the table would be a tuned constant; it is not taken.

## 4. Reading r_M directly [exact in mean under the hypotheses; count]
No correction is needed, because M is a quadratic form that forward-mode products read. Split the step's batch into halves with gradients g_a, g_b; u_a = P̃(g_a − m⁻), u_b = P̃(g_b − m⁻); one tangent pass each gives J u_a, J u_b. Then, with ⟨·,·⟩_H the output-Hessian inner product averaged over the points,
- N̂_M = ‖J u_a − J u_b‖²_H / 4 (the two-halves noise reading, Lemma 3.4(2));
- Ŝ_M = ⟨J u_a, J u_b⟩_H.

E N̂_M = tr(MΣ) and E Ŝ_M = sᵀMs when m⁻ and P̃ are fixed before the batch, the halves are independent (**[truncation: |B|/n]** without replacement) and G's inputs are independent of the batch. G on the step's own inputs, as a design would have it, is a **[batch estimate]**. r is the ratio of sums over a window of readings, never a mean of ratios; single readings have one degree of freedom, and the window needed for a factor 2 is **[open]**.

**Count** (§5.11b rows 3, 8c; FL1): one primal and two tangents, 5F b/B on b sequences, plus the rotations of the two P̃ applications and one extra gradient buffer; per step it is divided by the reading interval. No per-sequence gradients.

**Stand-in without products:** on CE, E6S rule 2 read the unweighted ratio within a factor 2 of r_M from point estimates (largest 1.984, SE 0.06, a2 k60, so not settled by 2 SE). It may be used only with that label.

## Decision taken
No correction of the diagonal-form reading is pursued and no run is made. A CE design that needs r reads it in M by section 4, or takes the unweighted ratio as a labelled stand-in. The estimator of section 4 is derived, not measured: the first design contract that uses it prints it beside a split-pool reading of rm_M at the same state. MSE: the identity holds; no number is claimed before e6s_mse (task E6S).

**Revive:** (T1) a signed design contract needs r each step and the count of section 4 is above its budget; or (T2) e6s_mse's rule 1 or 2 outcome differs from CE's and a design on MSE needs a form of r.

## Cost
None: arithmetic on saved output. No GPU, no Slurm.

## Lookups
- Theory: Proposition 5.10; §2.9a; Lemma 3.4(2); Lemma 2.10; Theorem 4.9(6); §5.11b. New: the identity of section 1 and the estimator of section 4.
- Facts: DF89 (preliminary), DF23, DF38. Saved output: `$SCRATCH/hn_logs/bso_E6S/ce/e6s_ce.json` (md5 5fdb8046), node log `$SCRATCH/hn_logs/node/e6s_ce.log`.
- Predictions: none (no run). Stuck loop: no.
