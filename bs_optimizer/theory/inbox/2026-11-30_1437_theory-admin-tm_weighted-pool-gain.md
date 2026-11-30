# The weighted pooled gain: which scalar gain minimises the error that the order-1 step sees (submission to theory/inbox)

theory_admin:tm (writer fork), 2026-11-30, for task MSEgap (rev 4 audit, active/gates/notes/MSEgap_theory.md). **Nothing may rest on this until a separate theory fork has checked it and it is merged** (charter §9; WORKER_GUIDE §1(b)).

**Mark (the whole note):** [exact for the stated weighted objective; truncation: order 1, R dropped, kernel at θ; scalar gain per tensor]. Item 3(c), the data-dependent scale, is [truncation: first order in the estimation error] and [open] beyond it.

**What it is NOT:**
- It is not BEST_STEP Theorem 12's per-kernel-mode χ_k. The gain here is one scalar per tensor, DESIGN M3's weight-basis memory (MEMORY_GAIN A1).
- It is not an end-loss statement. BEST_STEP §8 L191: "Anything about more than one step or about the final loss" is not proved.
- It is not about the best step. The order-1 objective Φ₁ with R dropped and the kernel at θ is a truncation (BEST_STEP L21 "no partial sum is a result"; L22 "the kernel is the one at the end of the step").

## 1. Setting and notation (as MEMORY_GAIN Theorem 5)
- One step t; one parameter tensor of dimension p (for several tensors, see 2(c)).
- x: the true full-data gradient on the tensor, x = ∇L(θ_t) restricted to it.
- m⁻: its prior mean given 𝓘_{t−1} (DESIGN M2).
- x̃ = x − m⁻: the prior error, with E[x̃ | 𝓘_{t−1}] = 0.
- The reading is x̂ = x + ξ, with E[ξ | targets, 𝓘_{t−1}] = 0 (DESIGN M3).
- The innovation is ν = x̂ − m⁻ = x̃ + ξ.
- Conditional second moments given 𝓘_{t−1}: P = Cov x̃, Σ = Cov ξ, S = P + Σ. Since ξ is uncorrelated with x̃ (M3), E[ν x̃ᵀ] = P.
- A predictable scalar gain g (a function of 𝓘_{t−1}) gives the filtered estimate m = m⁻ + gν. Its error is e = m − x = gν − x̃, with E[e | 𝓘_{t−1}] = 0.
- All expectations below are conditional on 𝓘_{t−1}.

## 2. The statement
**(a) [exact].** Let W be symmetric positive semi-definite and predictable (a function of 𝓘_{t−1}). Then
E[eᵀWe] = g² tr(WS) − 2g tr(WP) + tr(WP).
If tr(WS) > 0 it is minimised over scalar g at
**g\*_W = tr(WP) / tr(WS).**

**(b) Excess over the best linear gain [exact; S invertible].** Let K = PS⁻¹ (the matrix gain of the best linear predictor, MEMORY_GAIN Theorem 5). For any scalar g,
E[eᵀWe](g) − E[eᵀWe](K) = tr[W (gI − K) S (gI − K)ᵀ].
K minimises E[eᵀWe] over all matrix gains, for every W ⪰ 0.

**(c) Several tensors, one gain each [exact].** Let D(g) = blockdiag(g_i I) and let W have blocks W_ij. The gains solve the linear system
Σ_j g_j tr(W_ij S_ji) = Σ_j tr(W_ij P_ji) for every i.
When W is block-diagonal by tensor, this decouples into (a) per tensor. For a block-diagonal stand-in W [truncation: cross-tensor blocks of W dropped], label the per-tensor formula as such.

**(d) W = I [check].** The formula gives g\*_I = tr P / tr S, Theorem 5's target, and (b) gives Theorem 5's excess tr[(gI − K)S(gI − K)ᵀ].

*Proof.*
- (a): e = gν − x̃. So E[eᵀWe] = g² tr(W E[ννᵀ]) − 2g tr(W E[ν x̃ᵀ]) + tr(W E[x̃ x̃ᵀ]) = g² tr(WS) − 2g tr(WP) + tr(WP), using E[ν x̃ᵀ] = P and the symmetry of W. This is a convex quadratic in g when tr(WS) > 0, with derivative zero at g\*_W.
- (b): For any matrix gain A, E[(Aν − x̃)ᵀW(Aν − x̃)] = tr[W(ASAᵀ − AP − PAᵀ + P)]. Since KS = P and P is symmetric, ASAᵀ − AP − PAᵀ = (A − K)S(A − K)ᵀ − PS⁻¹P. So the objective equals tr[W(A − K)S(A − K)ᵀ] + tr[W(P − PS⁻¹P)], which is minimised at A = K for every W ⪰ 0. Put A = gI.
- (c): The same expansion per block pair; set the gradient in (g_i) to zero.
- (d): Substitution.
∎

## 3. Why W ≈ G⁺ is the weight for this design (DESIGN O1, O3, O4; ESTIMATORS E11)
Notation as DESIGN §3:
- G = ΨᵀΨ/n (cross-entropy: ΨᵀH_ℓΨ/n [truncation: the loss to order 2]);
- the full-data order-1 objective is Φ₁(d) = (1/2n)|E + Ψd|²;
- its gradient at d = 0 is x = ΨᵀE/n ∈ range(Ψᵀ) = range(G);
- its least-norm minimiser is d_GN = −G⁺x (DESIGN O1).

Hypotheses throughout this item:
- order 1 (Φ₁);
- R dropped [truncation: R dropped; it re-enters through the cap];
- the kernel at θ (G at θ_t; BEST_STEP L22 would use the kernel at the end of the step);
- x ∈ range(G);
- one tensor block, or G block-diagonal by tensor [truncation].

**(a) Exact operator [exact].** For the step d̃ = −G⁺m and δ = m − x = e:
Φ₁(d̃) − Φ₁(d_GN) = ½ δᵀG⁺δ.
- Proof: DESIGN O3 gives Φ₁(d̃) − Φ₁(d_GN) = ½(d̃ − d_GN)ᵀG(d̃ − d_GN). Here d̃ − d_GN = −G⁺δ, and G⁺GG⁺ = G⁺. The null-space part of δ is annihilated by G⁺.
- So the expected order-1 excess is ½ E[eᵀG⁺e], minimised over g by 2(a) with **W = G⁺**: g\* = tr(G⁺P)/tr(G⁺S).

**(b) The design's preconditioner G̃ ≠ G [exact].** For the step d̃ = −G̃⁺m with a fixed predictable scale, put A = G̃⁺, B = G⁺, Π = GG⁺ (the projector onto range(G)). Then
d̃ − d_GN = −[(A − B)m⁻ + (gA − B)x̃ + gAξ],
and
E[Φ₁(d̃) − Φ₁(d_GN)] = ½(A − B)m⁻ᵀG(A − B)m⁻ + ½[g² tr(AGA S) − 2g tr(Π A P) + tr(BP)],
which is minimised at
**g\*_{G̃} = tr(Π G̃⁺ P) / tr(G̃⁺ G G̃⁺ S).**
- **This is NOT of the form tr(WP)/tr(WS) with W = G̃⁺GG̃⁺.** The numerator carries ΠG̃⁺ because the operator error (G̃⁺ − G⁺) couples to the prior error x̃. The check gives a median gap of 0.21 between the two forms.
- At G̃ = G it reduces to (a): tr(G⁺P)/tr(G⁺S).
- Proof: write a = (A − B)m⁻ + (gA − B)x̃ + gAξ, with x̃ and ξ mean zero given 𝓘_{t−1} and uncorrelated (§1, DESIGN M3); independence is not needed, since only second moments enter and the cross-covariance of x̃ and ξ is zero. Then E[aᵀGa] = μᵀGμ + tr(G[(gA − B)P(gA − B)ᵀ + g²AΣA]) with μ = (A − B)m⁻. Expand in g. The linear coefficient is −2 tr(GAPB) = −2 tr(ΠAP), by the cyclic trace and B G = G⁺G, which equals Π on symmetric G. ∎

**(c) The O4 scale and the cap [truncation: first order; open beyond].** In the design the step is η·u with u = −G̃⁺m. Here η = O4's η\* = −m·u/(uᵀĜu), read on the batch, or the cap 0.999·ρ̂(u) when it binds. η depends on m, so the excess is not quadratic in e and (a)/(b) do not hold exactly.
- If η is replaced by a predictable scalar c (its value at m = m⁻ + E-level, or a fixed rate): (b) holds with A = cG̃⁺, and g\* = tr(ΠG̃⁺P)/(c·tr(G̃⁺GG̃⁺S)).
- With G̃ = G and η\* computed with the same G, O4's identity gives η\* = 1 exactly (DESIGN O4: "η\* with G̃ in place of G is exactly 1"), and (a) holds.
- With a batch Ĝ in η\*, or cap-set steps, it holds only to first order in e.
- **This is the open part:** at the MSE states of interest (k ≤ 100), the cap binds on about 90% of steps (MSEgap rev 4, (a)). The scale is then set by ρ̂(u), not by η\*.

## 4. Why it can separate MSE from CE (hypotheses for MSEgap arm B, not results)
**(a) The condition [exact].** In an orthonormal basis in which W is diagonal, with weights w_q, write χ_q := P_qq/S_qq (a definition: the diagonal ratio in that basis; not Theorem 12's χ_k). Then
g\*_W = Σ_q w_q S_qq χ_q / Σ_q w_q S_qq and g\*_I = Σ_q S_qq χ_q / Σ_q S_qq.
Write E_S for the S-weighted mean over q, E_S[f] = Σ_q S_qq f_q / Σ_q S_qq. Then
**g\*_W < g\*_I ⟺ Cov_S(w, χ) < 0,** with Cov_S(w, χ) = E_S[wχ] − E_S[w] E_S[χ].
For W = G⁺ in G's eigenbasis, w_q = 1/λ_q for λ_q > 0 and w_q = 0 on null(G); χ_q is defined only where S_qq > 0. So g\*_{G⁺} < g\*_I exactly when the directions with small λ carry the low χ: the noise-dominated directions sit where G is small.
- Proof: tr(WP) = Σ w_q P_qq when W is diagonal in the basis, and likewise for S; rearrange. ∎

**(b) Why this can differ between losses [hypothesis, to be checked at arm B's saved states].**
- The 1/λ weights amplify any such correlation in proportion to G's spread, and the MSE operator is more ill-conditioned than CE's (DESIGN O3; ACCOUNTS (1), a facts-based account).
- If on MSE the noisy directions lie at small λ, g\*_{G⁺} can sit far below the S-weighted target that ppool estimates, even with no heterogeneity visible under S-weighting.
- Illustration (check (4) below; constructed, not the bench): with λ spread 1 … 1e−4, g\*_I = 0.829 and g\*_{G⁺} = 0.248. With λ spread 1 … 0.32, they are 0.938 and 0.935.
- **Whether Cov_S(1/λ, χ) < 0 on the bench, and its size, is not known.** For squared error both the signal and the noise of a mode's gradient component scale with λ_k (Theorem 11's reading of e_k times √λ_k), so the correlation is not implied by the theory. It is a hypothesis to be measured at B's saved states, from per-direction ν² and ς̂² in SOAP's basis (one full rotation per state) and λ̂.

**(c) What the statement covers for CE.**
- It covers the weight-basis pooled gain (one scalar per tensor), with G the order-2 cross-entropy Gauss–Newton matrix [truncation: the loss to order 2].
- It uses only second moments of x̃ and ξ.
- It makes no per-kernel-mode statement. BEST_STEP §8 L189: the per-mode form of the expected residual for cross-entropy is not proved.

## 5. How a design would use it (for the MSEgap contract; not done here)
- At a saved state, the plug-in g\*_W = Σ_q (ν_q² − ς̂_q²)/λ̂_q ÷ Σ_q ν_q²/λ̂_q is a ratio of sums like ĝ [truncation: plug-in; G̃'s eigenvalues λ̂ for G; W = G̃⁺ diagonal in SOAP's basis].
- With G̃ ≠ G, item 3(b)'s form is the correct target. The plug-in above is its G̃ = G case, so label the difference.
- Its per-tensor estimate has the same first-order error structure as MEMORY_GAIN Theorem 3(ii), with S replaced by WS [not derived here].
- **The current reading must be excluded** (MEMORY_GAIN §4).
- Any design that adopts a W-weighted gain uses a computed per-tensor weighting, not a per-mode trust level. If a contract proposes it, the owner reads whether it conflicts with L23, as for MEMORY_GAIN Theorem 7.

## 6. Numerical check (login node, CPU, seconds; no GPU)
- Script: `/tmp/claude-105826/-global-u2-c-cainslie-Pushforward-hardness/15580a0f-b8aa-5c74-869e-acdecdda5130/scratchpad/wgain/check_wgain.py`, md5 46559f35c6625ad426552a83cdfc8ae6. numpy; seed 20261130; 1.2 s.
- Output: `check_wgain_output.txt`, md5 94239c47955bb20925169f8f7be4b3e7.
- **The scratchpad is session-local.** The checker may copy both files to `$SCRATCH/hn_logs/held/masters/theory/` on merge.

```
(1) g*_W = tr(WP)/tr(WS): max relative stationarity residual 2.00e-16 over 2000 trials (rank-deficient P, W); local-min check passed
    excess over the best linear gain K = P S^-1: f(g)-f(K) = tr(W(gI-K)S(gI-K)^T), max relative error 1.81e-14
    W = I: g*_W = 0.548793722264198, Theorem 5 tr P/tr S = 0.548793722264198 (identical formula)
(2) O3 with d~ = -G^+(gbar+delta): Phi1(d~)-Phi1(d_GN) = 1/2 delta^T G^+ delta, max rel error 1.54e-14 (rank 7 of 12)
(3) G~ != G: minimiser g* = tr(Pi G~^+ P)/tr(G~^+ G G~^+ S) (Pi = G G^+); stationarity / form agreement max rel 1.63e-09
    naive tr(WP)/tr(WS) with W = G~^+ G G~^+ differs: median |gap| 2.116e-01, max 7.893e-01 (so W alone is not enough when G~ != G)
    G~ = G: 0.324072524875565 vs tr(G^+P)/tr(G^+S) 0.324072524875565
(4) ill-conditioned example (lambda 1..1e-4): g*_I = 0.829, g*_W (W = G^+) = 0.248; Cov_S(1/lambda, chi) = -1.943e+02 (< 0 <=> g*_W < g*_I)
    mildly conditioned (lambda 1..0.32): g*_I = 0.938, g*_W = 0.935
```
- Notes on the checks:
  - (3)'s 1.6e−9 is a central finite difference of the exact expectation, at step 1e−5; the closed forms agree to rounding.
  - (2) uses a rank-deficient G (rank 7 of 12) and errors with null-space parts.

## 7. Audit items for the checker
- **Algebra:** re-derive 2(a), 2(b) and 3(b) independently, and confirm the sign of 3(b)'s linear term.
- **Hypotheses:** check those stated in 3 and 4. In particular, check that 3(c) is labelled first order, and that 4(b) is labelled a hypothesis.
- **Marks:** check that the "NOT" list matches BEST_STEP L21, L22, L189 and L191.
- **Independent check:** re-run a numerical check (rank-deficient G; G̃ ≠ G).
