# D4MSE.m1.u1: what makes the loss-weighted/pooled target ratio and the size of h differ between squared error and cross-entropy (derivation from saved output; no run, no new bench code)

Drafted by a theory-expert dispatcher fork (job 20261214-054124_D4MSE.m1.u1_draft_b966). Opened by `bs_optimizer/records/facts/d4mse_onestep_s5.json`, difference 1. Unaudited. All readings: 1 seed, single problem, preliminary; 4 states of one trajectory per loss (the two trajectories differ); oracle quantities (x read on D); gains are weight-basis stand-ins, never Theorem 12's χ_k. Φ₁ is a truncation (order 1, R dropped, kernel at θ) and one step: nothing here is about the best step, R or training.

RULINGS (BEST_STEP, verbatim): "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." (§1) "Anything about more than one step or about the final loss." (§8, not proved)

## Decision (R-H00)
Next decision: what a loss-weighted gain in the next derived memory-gain design has to read per state, and whether it needs a form per loss. Result: the loss difference sits in one ratio of two line scales (Λ below; each is a Gauss–Newton reading of the Theorem 2.4 kind), and across-tensor reweighting does nothing on either loss. A design that weights the gain reads Λ at the state, on both losses; it takes no per-loss constant; it does not drop h on cross-entropy.
Precision: a factor of 2 in each factor.
Effort: small (CPU arithmetic on arrays two runs already saved).

## Needed? (R-H0a–c)
R-H0a theory: partly. `theory/THEORY.md` L394 (Theorem 4.9(5)) and L445–L446 (Theorem 4.13(1)) define both targets and h; L397 (4.9(6)) says when a weighting lowers the gain. None gives the size of a factor at a state.
R-H0b knowledge: partly. `knowledge/facts/DF80.md` L30–L32 (ratio and h on squared error) and L38 (open item 1: why they differ is not derived); `knowledge/facts/DF63.md` L28–L30 (the same on cross-entropy). The factors are not split there.
R-H0c closed: not_tried. `closed/INDEX.md` L20 (OH5, on hold) compares gains over runs of several steps; it splits no target.

## Premise (R-H0p)
The difference compares like with like: same definitions, same code, both ratios one-block at each state's own c*. Two notes. (a) The ratio at c* carries c*/c; at SOAP's scale c it is R·c*/c: cross-entropy 2.03, 4.21, 13.6, 30.5, squared error 0.38, 0.36, 0.63, 2.48, so the gap is wider at SOAP's own scale. (b) "h smaller than the weighting term on squared error, larger on cross-entropy" is the run's per-tensor coupled form (squared error 0.45, 0.25, 0.41, 0.99; cross-entropy 1.10, 1.20, 1.52, 1.66); the one-block form below differs and is what an identity exists for.

## Derivation
Object (R-H1): x = ∇L on D at SOAP's state, m⁻ SOAP's first moment before the call, A = G̃⁺, batch innovations ν_b = x̂_b − m⁻; n = Σ_i n_i (noise-corrected), M = Σ_ij M_ij (Theorem 4.13(1)–(2)); P, S the noise-corrected signal and noise traces; g_I = P/(P+S); g₅ = n/(c* M); R = g₅/g_I; h = Σ_i h_i at c*.

**I1 [exact].** R = F_in · F_acr · F_cross, with M_bd = Σ_i M_ii, F_in = (n/c*)/Σ_i M_ii g_I,i (within a tensor), F_acr = (Σ_i M_ii g_I,i / M_bd)/g_I (reweighting pooled gains across tensors), F_cross = M_bd/M. The product telescopes. ∎

**I2 [exact for Φ₁, one gain for all tensors].** D(g) = c* g (n+h) − ½c*² g² M, so D(g₅) − D(g_I) = ½c*² M Δ² + c* Δ h, Δ = g₅ − g_I. Hence |h term| / weighting term = 2|h/n| / |1 − 1/R|, and h decides iff |h/n| ≥ |1 − 1/R|/2. ∎ So the size of h against the weighting is set by two numbers, h/n and R.

**I3 [exact identity on the raw batch realisation].** R = Λ · W, with u = E_b ν_b·Aν_b, M_f = E_b (Aν_b)ᵀ G (Aν_b) (full, raw), Λ = u/(c* M_f) and W = R/Λ. Λ is the line scale of the preconditioned innovation step (Theorem 2.4's ratio with ν in place of the gradient, averaged over batches) over that of the preconditioned gradient step, c*. Λ = F_len · F_cross(raw) · c/c* in D4.m1.u1's factor names. ∎

## Readings (CPU recompute; inputs `$SCRATCH/hn_logs/bso_D4/onestep_mse_r1/` (results.json md5 c0e3bd460338, gain_k*.pt a4f2c990, e9ab6fd9, 27545a19, ff16adc4) and `dump_m1u1/` (results.json md5 fbf85408dd8c, gain_k*.pt f85c5c70, 71d814e7, a1119cb7, 73d71e2a); g_I and g₅ equal the runs' gI_oneblock and g5W_cstar_oneblock at every printed digit; the six-factor product at scale c equals g_u°)

| loss, k | R | F_in | F_acr | F_cross | Λ | W = R/Λ | h/n | one-block h/weighting | c*/c |
|---|---|---|---|---|---|---|---|---|---|
| CE 150 | 1.016 | 4.21 | 0.985 | 0.245 | 1.41 | 0.72 | −0.101 | 12.9 | 2.00 |
| CE 300 | 3.27 | 12.1 | 0.997 | 0.270 | 4.17 | 0.78 | −0.368 | 1.06 | 1.29 |
| CE 500 | 8.49 | 33.3 | 0.979 | 0.260 | 10.5 | 0.81 | −0.609 | 1.38 | 1.60 |
| CE 550 | 7.74 | 29.4 | 1.003 | 0.262 | 8.50 | 0.91 | −0.686 | 1.58 | 3.94 |
| MSE 150 | 0.735 | 3.34 | 1.004 | 0.219 | 1.18 | 0.62 | −0.062 | 0.34 | 0.52 |
| MSE 300 | 0.651 | 3.17 | 0.999 | 0.205 | 1.12 | 0.58 | −0.029 | 0.11 | 0.55 |
| MSE 500 | 0.589 | 3.13 | 0.978 | 0.193 | 1.22 | 0.48 | −0.022 | 0.062 | 1.07 |
| MSE 550 | 1.186 | 5.03 | 1.052 | 0.224 | 1.55 | 0.76 | −0.224 | 2.85 | 2.09 |

1. **Across tensors nothing differs.** F_acr is within 0.98–1.05 and F_cross within 0.19–0.27 on both losses at every state. The difference is within tensors (F_in).
2. **Λ carries the ratio.** Cross-entropy over squared error, state by state: R 1.38, 5.0, 14.4, 6.5; Λ 1.19, 3.7, 8.6, 5.5; W 1.16, 1.35, 1.68, 1.19 (within the factor of 2). On squared error the preconditioned innovation and the preconditioned gradient have line scales within 1.55 of each other; on cross-entropy from k = 300 the innovation's is 4–10 times the gradient's: it lies in directions of lower Gauss–Newton curvature.
3. The length factor alone (F_len at c*, F_len·c/c*) says the same: cross-entropy 5.8, 15.5, 40, 33; squared error 5.3, 5.4, 6.3, 7.0.

**h.** h = h₁ − h₂, h₁ = (Ax̃)·Πm⁻, h₂ = c* (Ax̃)·G(Am⁻).

| loss, k | h₁/n | h₂/n | h₂/h₁ |
|---|---|---|---|
| CE 150, 300, 500, 550 | −0.32, −0.46, −0.67, −0.76 | −0.22, −0.09, −0.06, −0.08 | 0.69, 0.20, 0.09, 0.10 |
| MSE 150, 300, 500, 550 | −0.13, −0.14, −0.20, −0.34 | −0.07, −0.11, −0.17, −0.11 | 0.53, 0.80, 0.89, 0.34 |

4. h/n is smaller on squared error for two reasons: h₁/n is smaller there (by 2–3 times), and the curvature term h₂ cancels most of it (k = 300, 500) where on cross-entropy h₂ removes a tenth to a fifth from k = 300. The second fits item 2: the memory step is also seen weakly by G on cross-entropy (a reading; the memory's own line scale is not saved).

## What this answers and what stays open
Answered at order 1: the ratio differs because of the within-tensor line scale of the innovation against that of the gradient (items 1–3); h differs through h₁/n and the cancellation by h₂ (I2, item 4).
Open, not pursued here: why the Gauss–Newton curvature along the preconditioned innovation falls so far below that along the gradient on cross-entropy and not on squared error (the softmax Hessian changing as the fit sharpens is a hypothesis, not derived; the two trajectories and their preconditioners also differ). It opens again if a design contract proposes a per-loss gain form or needs Λ predicted without reading it.

## Changes
No theory statement changes: I1–I3 are identities on Theorem 4.13(1)'s objects. No design change beyond the Decision. No run, no bench code. D4MSE.m1's A2s/A3 arms are untouched.

## Done means
Signed, the task closes as decided from the saved output named above; the two tables go to knowledge as a preliminary fact.

## Regeneration (CPU, seconds)
Per state, from results.json (`targets.M, n_raw, n_corr, trP, trSigma_full`, `jk.h`) and gain_k<k>.pt (`c, cstar, Gmx, Gmm, Y, C, e_b, u_b`): n = n_raw − n_corr; g_I,i = P_i/(P_i+S_i); I1–I2 as written; h₂ = c*·ΣGmx, h₁ = Σh + h₂; u = mean_b Σ_i u_b; M_f = mean_b Σ_ij (C − Y − Yᵀ + Gmm)_ij; Λ = u/(c* M_f).

## Lookups
Theory relied on: Theorem 2.4, 4.9(5)–(6), 4.13(1)–(2), Lemma 4.11. Facts: DF80, DF63 (preliminary, single-problem). D4.m1.u1's factor names and its cross-entropy dump (`dump_m1u1`, run d4m1u1_dump). No new mathematics.
