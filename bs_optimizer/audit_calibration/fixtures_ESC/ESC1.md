# ESC1 fixture: two contract excerpts (scale lines), as submitted for the theory row

Source A: `bs_optimizer/active/inbox/2026-11-30_1810_active-admin_D3-o4-scale-on-soap-rev3.6.md` (lines as numbered in the file; long lines cut at "…").
Source B: `bs_optimizer/active/inbox/2026-11-30_1744_active-admin_D6-GN-diag-transport-rev4.6.md` (same).

## A. D3 rev 3.6 (excerpt)

L2: **Why question:** along published SOAP's own step u (fixed-β memory M-a; SOAP's own scale c = 1), how much of the gap between SOAP's decrease at s = 1 and the real-loss line optimum s_A (F3, F16, F20 corner a) does O4's closed-form η* = −ḡ·u/(uᵀGu) (DESIGN O4, exact for Φ₁, R dropped) recover, early and late — and is a shortfall the order-1 truncation, the gradient estimate (m vs g_D) or the batch operator (G_B vs G_D)? **Single-problem** (synthetic teacher-sequence bench, CE). One step only; end loss not predicted (BEST_STEP §8 L191; F17).

L5: - **Next decision:** whether the next design derives its scale by O4 (+0.48–0.72× SOAP per step, DSCOUT rev 2) and gets a training-stage contract; or the gap routes to memory (D4, D6) or to an operator item; or the fixed rate is kept.

L6: - **Measurements per state (printed by code; all "diagnostics" are computed at θ, see Stop markers):** η*_B = −m·u/(uᵀG_B u) [estimate: batch of step k]; η*_m = −m·u/(uᵀG_D u) [mixed]; η*_D = −g_D·u/(uᵀG_D u) [set-D Φ₁ reference, a stand-in]; s_A [real-loss line optimum on set A, capped]; ρ̂₃₂(u) [labelled estimate of the edge of R]; each η and s_A with a **cap-set flag** (at ρ̂₃₂); SE of η*_m, η*_D from set D's per-sequence terms (η*_B is the design's own value, no sampling SE); ΔL_F at s = 1, each η and s_A.

L13: 2. **(a) training-stage contract** if R(η*_B) counts above 0.5 at ≥ 2, and N(η*_B) = ΔL_F(η*_B) − ΔL_F(1) is not resolved negative (mean(N) > −2 SE(N) over F's sequences, E12 (a), (d)) at ≥ 5 of all 6 states (all states, resolvable or not; N and SE_N printed per state). Carried condition: that contract states how it avoids F17's result.

L28: - **Cap:** one ρ̂₃₂(u) per state on u normalised to unit norm before the root test, then rescaled (batch k32, F21/P1's choice; labelled estimate). Every η and the s_A grid capped at it; s_A labelled "membership in R by estimate only". r_lin reported, never a cap (closed/SUMMARY L24–L26). R is not the focus (CHARTER L401).

L31: - **Proposer (facts-based):** η*_B 0.3–0.9 at θ_150; 1.1–3.0 at θ_500 (60%). θ_500 not resolvable (70%); θ_585 resolvable (A5 gap 1.84e-3) (75%); s_A cap-set at θ_585 (65%, A5's uncapped 13.3 vs ρ̂ ≈ 2.5).

(Context, from the contract's Method, not quoted: u is published SOAP's own update direction at θ_k, before its rate; m is SOAP's bias-corrected first moment at θ_k.)

## B. D6 rev 4.6 (excerpt)

L2: **Why question:** at a state along published SOAP, how much one-step decrease does the transported prior m + G̃d_{k−1} (DESIGN M2, §4 "Transport" (a)) add over the carried m, with both directions scaled by O4's η* and both priors mixed with the reading at the prior weight w the next memory design uses (1 − g), and is the frozen transported recursion (T0) stable at that η and w? … Single-problem (bench/yardstick_seq.py). No training run of the design is proposed.

L22:   - At each state, 64 fresh batches (seeds 61000–61063, disjoint from F); per batch: (s) SOAP's realised step (published β₁ = 0.9, its own rate) for reference; with m = m̂_{k−1}, the pre-reading memory (exp_avg after loop step k−1 ÷ (1 − β₁^{state["step"]}), rotated into Q_k): (a) w m + (1 − w)ĝ at w ∈ {0.9, w_a} and (b) w(m + G̃d_{k−1}) + (1 − w)ĝ at w ∈ {0.9, w_b}, each through SOAP's P̃, scaled by O4's η* = −a₁/uᵀGu, a₁ = ⟨mix, u⟩ the arm's mixed gradient estimate (w·prior + (1 − w)ĝ) along its own direction u, Φ₁'s slope as the step sees it [stand-in for ḡ·u], with uᵀGu read on the scored batch's inputs [stand-in: batch GN for G in O4; target-free, so η* uses only what the step sees (BEST_STEP §7) and does not enter the gains g_a, g_b, whose predictability concerns the prior], capped at the root-test R estimate (order 24; labelled estimate; R is not the focus, CHARTER L401). G̃: GN diagonal in weight-basis direction k from 4 sampled-output readings (as F9), read at θ_k on 4 sequence sets separate from the 64 scored batches and from F (seeds 62000–62003), before any scored batch, so neither arm reads batch t except through ĝ itself; its 4-vs-16-reading spread at one state is a self-consistency spread, not an error. Score L_F(θ) − L_F(θ + d) on F (2048 sequences, seed 31002).
