# Design scout: theory predictions per candidate (theory admin tm3, fork; submission, not canonical theory/)

theory_admin:tm3 (fork of the calibrated master), 2026-11-30 16:02. Brief: COORD term 2 (socket 1946880, checked against ROSTER). The candidate list is drafted separately by active_admin:am2; this file gives the theory side for am2 to merge.
RULES_AT: 18340db HEAD: 4dd238f FRAME_DIFF: read (CHARTER and SWARM_SETUP appendix lines on R, structural vs wording, node approval and smokes, and who starts masters; none changes a theory statement used below)

RULINGS (BEST_STEP, verbatim excerpts; full text in `$SCRATCH/hn_logs/held/masters/theory3/RULINGS.md`):
- L9 "The only cap is the edge of $R$. There is no ball, damping, radius, fraction or trust level, and no frozen kernel; nothing is truncated." Obeyed: every design object below is labelled a stand-in or truncation of the best step; none is called the best step.
- L21 "The infinite series is the result; no partial sum is a result." Obeyed: orders are parameters (k, K, m, L).
- L22 "the kernel is the one at the end of the step." Every O-statement used is "kernel at θ" [truncation].
- L23 "No distributional form (no Gaussian) is assumed. No per-mode trust levels." Design uses go to OWNER QUESTION (§3).
- L189 "The per-mode form of the expected residual for cross-entropy." Not proved: no CE per-mode claim below.
- L191 "Anything about more than one step or about the final loss." Every end-loss or per-flop-over-training number below is **[facts-based]**, never theory.

**Marks.** [exact] (statement, under its hypotheses); [truncation: what, parameter]; [facts-based] (a measured fact with its label, or a judgement from facts). Unit F = one forward pass on the batch (DESIGN §4); P = one weight-sized vector. Matrix-product flops per step from the facts: SOAP 6.255e8 (F1c 3.753e11 / 600), Muon 5.193e8 (MF3, NS 6.636e7), Adam 4.53e8 (AF3 2.718e11 / 600). No ranking: the numbers are side by side (CHARTER L11, L363, L392).

## 0. The measured states and SOAP's step there (the reference column)
- CE θ_150 and θ_500 (F20; 1 seed, CE only, preliminary; published SOAP, rate 0.025). SOAP's actual step decreases the loss on F by 3.2356e-4 (θ_150) and 8.715e-4 (θ_500). SOAP's direction at its line optimum (corner a) gives 0.001883 and 0.000984 [facts-based].
- CE step 105, rate 0.02 (F4–F7; 1 state, session output for F4/F6, not saved).
- CE k = 150/400/500/550 (P7 item 2, 1 seed) and MSE k ≤ 600 along OH1 v4 (OH1v4MSE note, 2 seeds).
- Every corner is scaled inside the root-test estimate {ρ̂₃₂ > 1}. Several corners are on its edge (F20: b, c, d at θ_150; d at θ_500), so those decreases are edge-bound (ESTIMATORS E8) [facts-based].

## 1. Memory axis (what the step uses as ḡ)
Theory frame: BEST_STEP Thms 9–13 decide the target, the conditional-mean residual Ē. DESIGN M1 [exact]: a step moves the prior mean by w(d). M2 [exact]: the gradient prior is ḡ_{t−1} + T_{t−1}. M3 [exact under its hypotheses; truncation: one scalar reading per direction, m = 1]: the gain is χ = 1 − ς²/E ν².

| Candidate | What the theory says one step gets | Measured at the states [facts-based] | Flops / memory |
|---|---|---|---|
| M-a fixed β₁ = 0.9 (SOAP, Adam, Muon) | A predictable scalar gain g = 0.1 with no transport. MEMORY_GAIN Thm 5 [exact, second moments]: the excess over the best scalar gain is tr S·(g − g*)², with g* = tr P/tr S. M2 remark: drops T. | F5 pooled gain along SOAP: CE 0.046–0.224, MSE 0.077–0.681, against 0.1 (stand-in, E4; not χ_k). The information loss is large. F20: replacing m by g_D at SOAP's operator (b vs a) is 36.6× at θ_150 (edge-bound) and 17.4× at θ_500. cos(m, g_D) is 0.049 / 0.075. F4: \|m−ḡ\|²/\|ĝ−ḡ\|² = 0.20 at step 105. | 0 extra; 1P (m) |
| M-b derived pooled gain, Thm 5 target, predictable window, current reading excluded (MEMORY_GAIN §7) | Thm 5 [exact]: g* = tr P/tr S minimises the S-weighted gradient error. Thm 3 [first order in T^{-1/2}]: bias O(T⁻²) after b_T; sd √(2(1+1/f)/T) at χ ≈ 0, any law. Prop 6: the floor ½√(v_pool/T). One step: the gradient error falls from tr S(0.1 − g*)² to Prop 6's floor. | OH1 v4 CE (gain = ppool vs const 0.1): late g_ew median 0.096 / 0.120 / 0.095 (s5/s6/s7); paired end/floor arm1 − arm2 −0.0229 / +0.0333 / +0.0026, mean +0.0043, paired SE 0.016 (a tie). MSE: g_t median 0.71 early; arm1 − arm2 end +7.36 / +6.69 (2 seeds, against ppool). N̂_eff late median 203 (CE s5). | +O(1) per tensor (Σν², Σς̂², EMAs); ς̂² from E1 within-batch (31 dof) needs the per-sequence gradient variance; halves (M3a) need +1P transient. DESIGN §4 |
| M-c Thm 5W weighted gain (MEMORY_GAIN §10) | §10.3(b) [exact for Φ₁; truncation: order 1, R dropped, kernel at θ, scalar per tensor]: the order-1 loss target of the preconditioned step is g*_{G̃} = tr(ΠG̃⁺P)/tr(G̃⁺GG̃⁺S). It differs from Thm 5's g* exactly when Cov_S(w, χ) ≠ 0 (§10.4(a)). It is the one-step loss target, where Thm 5 is the gradient-error target. | Not measured yet (MSEgap arm B at saved states). §10.4(b): "small-λ noisy directions on MSE" is a hypothesis that would account for the MSE ppool gap. | As M-b plus λ̂ per direction (SOAP already holds it): ≈ 0 extra |
| M-d transport M2, order k (a: GN diagonal in the basis; b: old weights on the new batch) | M2 [exact; integral form]. Order-k Taylor [truncation: k]. O1 [exact for Φ₁]: after a full unconstrained GN step the carried mean is 0, so transport matters in proportion to how partial the step is, (I − ηGP̃)ḡ. (b) breaks M3's gain formula (DESIGN §4; E2). On CE the radius also has the loss-softmax zeros (M2 scope). | No one-step value measured. P7 item 3: K-step displacements are inside the estimate for K ≤ 2 (θ_150) and K ≤ 8 (θ_500) (outputs-only estimate, not the CE transport radius). | (a) 2 rotations, 0P; (b) ≈3F, +1P (DESIGN §4) |
| M-e K past batches re-evaluated (P7 item 3) | E5 [exact in sign]: biased, not the M1–M2 prior. E6 [truncation: order 1, O4 scale, isotropic noise]: fresh K gives C/(1 + r/K). | Fresh r ≈ 12 at θ_500. Seen batches I_32/b = 0.39 (θ_500), 0.72 (θ_150). K by dec/cost = 1 at both states (cost (K−1)·3F). | (K−1)·3F |

**One-step prediction, memory [facts-based on F20, F5; 1 seed].** At these CE states the information part is 0.954 of the order-averaged split (F20; 0.92–0.97 over corner c's range). So the memory axis carries most of the one-step headroom. The headroom is the gap to corner b (0.069 / 0.017 at θ_150 / θ_500, full-data ḡ, an upper limit no batch memory reaches). A memory reaching the E6 fresh-law curve with r ≈ 12 would get C/(1 + 12/K). How much of that a pooled-gain filter with M-d transport recovers is [open]: Thm 5's g* is a gradient-error target, and only M-c is the order-1 loss target.

## 2. Operator axis (the map from ḡ to the direction)
Theory frame: DESIGN O1 [exact for Φ₁ on ℝ^P]: d_GN = −G⁺ḡ. O3 [exact]: the excess is ½δᵀGδ; errors cost in proportion to λ, and null directions cost nothing at order 1. E11 [exact; truncation: order 1, R dropped]: at O4's scale a direction u keeps the fraction cos²_G(u, d_GN) of the order-1 decrease, ê = 1 − cos²_G. E9 [exact]: project onto range(G) before any solve. F6 [facts-based, 1 state]: the full GN quadratic predicts SOAP-sized steps within about 7%, and the diagonal model has the wrong sign on 2 of 3 steps. So order 1 with the full G is the adequate model at SOAP-sized steps, not at large ones (factor 2 off).

| Candidate | Theory | Measured [facts-based] | Flops / step; memory per parameter |
|---|---|---|---|
| O-a diagonal (Adam) | Diagonal truncation of G̃ [truncation: diagonal in the weight basis]. Its O3 excess is the off-diagonal coupling. | AF3, per step at 600 steps: Adam − SOAP CE +0.0329, MSE +5.4188. AF4, equal flops: CE −0.0194, MSE +1.0396 (3 seeds; end loss). F6: the diagonal model fails. | 4.53e8; 2P |
| O-b Kronecker eigenbasis + diagonal in it (SOAP, pf = 10) | [truncation: Kronecker-factored second moment; diagonal in the rotated basis; basis fixed between refreshes]. O2 forms on G̃. | F20: at fixed full-data info, d − b (= −G_D⁺g_D vs SOAP's P) is +0.00606 at θ_500 (+35% of b; d edge-bound) and −0.0024 at θ_150 (edge-bound, sign undetermined). O at θ_150 rests on corner c, a stand-in (E9). | 6.255e8; 2P + per m×n matrix (m² + n²) for factors plus (m² + n²) for bases |
| O-c polar / Muon (NS on momentum) | No BEST_STEP or theory/ statement gives the polar factor as an approximation of G⁺. ê = 1 − cos²_G(u_Muon, d_GN) (E11) is a computable readout, not a prediction. | MF3 (3 seeds, settled pair; per step, not equal flops): Muon − SOAP CE −0.1462 (se 0.0097), MSE −8.3296 (se 0.8448). Flops ratio 0.83. Aux rates 6.4× / 5.3× SOAP's. Why: [open] (R9). | 5.193e8; 1P (momentum on matrices) + 2P on the aux-Adam tensors |
| O-d k CG / resolvent steps toward G⁺ in SOAP's basis (O2.5, F_K) | O2.5 [exact]: K GD steps give F_K(λ) = (1 − (1−αλ)^K)/λ; CG is minimal-residual in the Krylov space [truncation: K]. ê(K) is computable by E11. E9: project the RHS. | P7 item 2: CG(250–2000) residual 0.12–0.21 at N = 1024 late; F20 corner d at 250 iterations, residual 0.053 / 0.072. No ê(K) curve measured. | K·(2–3)F, one GN-vector product per iteration (O4's JVP + VJP); ≈ 3P CG vectors |
| O-e low-rank GN (top r modes) | [truncation: rank r]. O3 makes the excess the G-weighted mass of ḡ outside the top r modes (Σ_{k>r} ḡ_k²/λ_k). Not stated in theory/ as a statement [open]. | Not measured. | Lanczos r iterations ≈ r·(2–3)F; rP memory, which is r × parameters: at LLM scale only r = O(1) is feasible |
| O-f lagged operator (L steps old; owner L393) | E11 for u_L: ê(L) = 1 − cos²_{G_k}(u_L, d), with (H1) needed for G_k. | P7 item 2: L = 0/0/10/10 at k = 150/400/500/550 (1 seed); e(30) = 2.3 at θ_500. δ_G falls 7.3× (rand) / 8.3× (Lanczos) from k = 50 to 500 (P7 item 1). P7 rev 5 (ê at a converged solve) is running. | amortised: the operator cost / L |

**One-step prediction, operator [facts-based on F20 θ_500, 1 seed].** With full information, the order-1 GN direction adds about +35% over SOAP's preconditioner at θ_500 (d vs b). With SOAP's own memory, the operator part is ≈ 0.05 of the split (F20 O/I). So an operator change alone, with M-a memory, is predicted to move the one-step decrease by a few percent of corner b at most. With a better memory (M-b/M-c), the operator share rises toward the θ_500 +35% (interaction X > 0 at θ_500, +0.00642). This is a one-state reading with corner c a stand-in.

## 3. Refresh schedule (P7)
- SOAP refreshes its basis every 10 steps (pf = 10). Between refreshes the rotation is exactly 0 (P7 item 1, checked) [exact for the code].
- The kernel drift falls 7–8× from k = 50 to 500 (δ_G at Δ = 1). T_avg (trS-weighted T*) is about 14.5 late (P7 item 1, 1 seed) [facts-based]. Owner L394: late the kernel changes slowest.
- Prediction: the late refresh interval L may lengthen as δ_G falls. P7 item 2 gives L = 10 late on the grid, solver-marginal; rev 5's ê(L) decides it. The theory gives the readout (E11 with a lagged u), not the value [R-H0a: PARTLY_ANSWERED].

## 4. Step size and cap
- **Scale.** O4 [exact for Φ₁]: η* = −ḡ·u/(uᵀGu), one JVP (≈ 2–3F). With G̃ = G it is exactly 1, so η* read with the true G measures G̃'s error along u. O5 [exact; analytic, MSE, Ω = 0]: the order-k line minimiser converges inside ρ(u); cost ≈ 2kF.
- **Measured [facts-based].** F3: SOAP's late steps are short (CE s_line 1.9 to ≥ 8 at k ≥ 505; MSE 1.13–3.5 at k 525–585). F17: taking every tail step at its one-step line optimum raised the end loss (one-step ≠ end loss, L191). The predicted one-step gain from O4/O5 scaling late is (1 − frac) of the line optimum, where F3's frac is the share of the line-optimum decrease SOAP's step already gets (CE ≥ 0.5 early). Its end-loss effect is not predicted by the theory.
- **Cap.** E10: the edge of R is the only cap; it is not an option. Whether it binds is computed. Owner (CHARTER appendix, 2026-11-30): a rough R suffices. Measured bind rates: CE 0.025–0.045 over 600 steps, all at k ≤ 100; MSE 0.13–0.17, about 90% at k ≤ 100 and 0 at k > 300 (OH1 v4, 2–3 seeds). So late the cap rarely binds, and a cheap rough R (F21: r_lin 3.0F) serves; the order-32 test costs 106.3F/step (F21) [facts-based].
- **Cost flag [facts-based].** OH1 v4's design steps cost 248–253F/step (CE) and about 1073–1081F/step (MSE), against SOAP's ≈ 3F plus basis work. That is mostly the line search and R estimate (F21 costs). Any candidate carrying the O5 order-k line search plus a k32 R every step pays ≈ 80× SOAP per step. Its per-step decrease would have to grow in proportion.

## 5. R-H0a: design choices the theory already decides (computations, not experiments)
1. Cap or no cap: decided. The cap is the edge of R (E10 items 1–4; BEST_STEP L9; CHARTER L386). R's precision: a rough estimate (owner, CHARTER appendix 2026-11-30).
2. Divergence inside R is a bug, and a multi-step rise is a design fault (E10.5; CHARTER L390).
3. Gain target for the gradient error: tr P/tr S (MEMORY_GAIN Thm 5). For the order-1 loss of a preconditioned step: tr(ΠG̃⁺P)/tr(G̃⁺GG̃⁺S) (Thm 5W §10.3(b)). Which one a design needs is decided by its objective.
4. Exclude the current reading from the gain (Lemma 0(ii); §4 A4); pi1 / single-reading clipped gains are not to be used (Thm 1, Prop 2); clipping to [0, 1] never raises the excess (Lemma 0(ii)).
5. Pooling is forced under M4 decay; a single direction never meets the horizon (Cor 4).
6. ς² from one batch with |B| − 1 dof is the unbiased reading; halves are the noisiest unbiased choice (E1).
7. Project the RHS onto range(G) before CG or any G⁺ form (E9; O1 needs ḡ ∈ range(G)).
8. O4's scale with the true G is exactly 1 for G̃ = G (O4 identity), so it measures G̃'s error along u for one JVP.
9. Order-k models are used only inside ρ(u) (E7); the step's scale never leaves R by design.
10. The scale is read on sequences no later step trains on (E2 remedy, xsep = 1), or the M1–M3 setting fails.
11. Momentum drops transport. After a full order-1 GN step the GN prior mean is 0 (O1), so carrying β₁m after such a step contradicts M2.

**Left open by the theory (to measure, with a theory prediction written at contract time):** the size of transport's one-step effect; ê(K) for K CG steps and ê for Muon's polar step (E11 readouts); whether g*_{G̃} differs from g* on MSE (MSEgap B); the refresh L late (P7 rev 5); the degree m > 1 in Thm 13 (MEMORY_GAIN §6, open); low-rank GN error as a statement; anything about the end loss or flops over training (L191).

## 6. OWNER QUESTION items (a design use of what BEST_STEP §1 excludes from the theory)
- OWNER QUESTION: Thm 7 shrinkage of per-direction gains toward the pool (MEMORY_GAIN header, L23 "No per-mode trust levels"). Not used by §7's primary recommendation.
- OWNER QUESTION: a W-weighted pooled gain (Thm 5W, §10.5: "raises the same owner question under L23 as Theorem 7"). It is a computed weight, not tuned, but it weights directions.
- OWNER QUESTION: any per-direction gain (pi1, per-direction χ̂, per-direction T_avg), as a per-mode trust level (L23). It is also excluded on the theory's own grounds: Thm 1, Cor 4.
- OWNER QUESTION: any constant from the Gaussian model (E3's 0.151/0.484, E4's √(2/T) and T ≳ 130) used as a design constant (L23 "no Gaussian"). The distribution-free values (T_min 206/400, Thm 3) exist instead.
- Not an owner question: O6's μc_k (a KKT multiplier, an output of the step; BEST_STEP Thm 8's ν in diagonal form); O4's η* (a computed scale); the lagged operator (owner already allowed it, labelled, L393).

## 7. Cost per step and state memory per parameter, side by side (per step; matrix-product flops; DESIGN §4; facts)
| Candidate (memory × operator × scale) | Flops / step | Extra over SOAP | State memory |
|---|---|---|---|
| SOAP (M-a × O-b, fixed rate) | 6.255e8 (≈ 3F + basis work) | — | 2P + Kronecker factors and bases |
| Adam (M-a × O-a) | 4.53e8 | −0.28× | 2P |
| Muon (M-a × O-c) | 5.193e8 | −0.17× | 1P (+2P aux) |
| SOAP + pooled gain (M-b) | ≈ SOAP + within-batch ς̂² | per-sequence gradient variance (contract-specific) | + O(1) per tensor |
| SOAP + M-d(a) transport | + 2 rotations | small | +0P |
| SOAP + O4 scale every step | + 2–3F | ≈ +0.7–1.0× | +0P |
| SOAP + O-d (K CG steps) | + K·(2–3)F | ≈ +0.7K–1.0K× | +3P |
| O5 order-k line + k32 R every step (OH1 v4) | 248–253F (CE), ~1075F (MSE) | ≈ 80× (CE) | as its memory |
| rough R (F21 r_lin) instead of k32 | 3.0F vs 106.3F | −103F per step | 0 |
At LLM scale, memory per parameter decides first: candidates at ≤ 2P plus O(1) per tensor (M-b, M-c, M-d(a), O4) fit; O-e with r > O(1) and per-direction gain states (+2P each) do not.

## 8. Limits of this document
- Every one-step number is one seed and CE except where stated; F20's θ_150 O and I are edge-bound; corner c is a stand-in (E9).
- No end-loss or per-flop-over-training prediction is theory (L191). The ones quoted are facts.
- No candidate is named "best". The best step stays the reference (L9); d_GN, corners and the E11 ratios are order-1 stand-ins with R dropped.
