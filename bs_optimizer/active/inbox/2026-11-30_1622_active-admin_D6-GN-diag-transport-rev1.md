# Proposal D6 (rev 1): how much one-step headroom SOAP loses by carrying β₁m instead of the transported prior, and is the transported average stable at SOAP's steps (active admin am2-proposer (fork), 2026-11-30)
**Why question:** at a state along published SOAP, how much of the one-step decrease does SOAP give up by carrying β₁m (DESIGN M2 remark: momentum drops the transport term T) instead of the order-1 Gauss–Newton-diagonal transported prior m + G̃d_{t−1} (DESIGN §4 "Transport" (a)), as a function of how partial its step is (ηλ_k p̃_k), and is SOAP's averaged gradient with that transport stable at the steps SOAP actually takes? Parent: DSCOUT rev 2 D6 (2026-11-30_1614_active-admin_design-scout-rev2.md L22, L37; ALL_FOUR_PASS, CARRY 9f78d681). Status: rev 1, for the four audits. Single-problem (bench/yardstick_seq.py); no training run of the design is proposed here.

## Decision (R-H00)
- **Next decision:** whether the next memory design (DSCOUT's D4 line and its successors) carries the GN-diagonal transport term, and with which stability guard derived, not tuned. Branches: (A) carry transport if the one-step gain is ≥ 5% of SOAP's own one-step decrease at both states of a loss AND the stability quantity is inside the derived bound on ≥ 95% of the S-energy; (B) do not carry it (record why) if the gain is ≤ 1% at both states; (C) "not resolved" otherwise (then no design is built on it; R-H7).
- **Precision:** a factor 2 in the transport's one-step gain relative to SOAP's decrease (the branch thresholds are 5× apart); the stability bound to within the same factor.
- **Effort: small–medium.** One derivation (CPU), a unit check (CPU seconds), one new one-step script, two short replays and two one-step measurements (≈ 5 min of one GPU lane in all).
- **Stop condition:** T0 merged or refuted; M1's table per (loss, state); branch A/B/C.

## Needed? (R-H0)
- **R-H0a, theory: PARTLY_ANSWERED.** Given: M2 (transport, exact in integral form; GN order 1 a truncation), O1 (after a partial step d = −ηP̃ḡ the order-1 GN carried mean is (I − ηGP̃)ḡ; its sign flips where ηλ_k p̃_k > 1 while momentum keeps βḡ_k) [exact for Φ₁]. Not given: (i) the stability condition of SOAP's average with transport on the full GN quadratic (F9's "ηpλ < 2 with transport, < 38 without" rests on the diagonal model that failed validation at one state, F6/OH4) — **T0 derives it before any GPU run** and submits it to theory/inbox; (ii) the size of the one-step gain on this bench (measured, M1). The theory master's prediction goes in its note.
- **R-H0b, knowledge: PARTLY_MEASURED.** F9 (ηpλ per direction along SOAP: CE rate 0.02 max 0.015–4.04; MSE 0.01 max 1.0–29.2; λ a 4-reading stand-in for diag G; preliminary). F20 (information 0.954 of SOAP's one-step split at CE θ_150: an upper limit with full-data information, not a gain). OH2 facts (variant, bug, 1 seed). Not measured: transport on published SOAP, bug fixed, at a fixed state.
- **R-H0c, closed: NOT_DONE_BEFORE, but on hold nearby.** OH2/OH3 (ON_HOLD L66–L98) are on hold, settle condition "the bug fixed, on published SOAP, and a stability prediction from the coupled picture, tested at 3 seeds" (L84, L97). D6 meets the first two and makes T0 the stability prediction; it does **not** settle OH2/OH3 (no training run at 3 seeds here). OH1 v5 (on hold) has a full-GN transport arm with an extra pass inside the OH1 filter; D6 is the diagonal estimator (a), no extra pass, on published SOAP's own memory, and asks the one-step question first.
- **So the task is:** a derivation (T0), a unit check, and a one-step measurement of what the theory leaves open.

## Method
- **T0 (CPU, derivation):** the linear recursion of (m_t, θ_t) for SOAP's averaged gradient with and without the order-1 GN transport, on the full quadratic Φ₁ in SOAP's eigenbasis with G not diagonal (ON_HOLD closed note OH2 item 2), fixed β₁ = 0.9 (published, disclosed, held equal across arms): its spectral-radius condition, reduced to a computable per-state quantity ρ_T(η) (the recursion's spectral radius, by power iteration on G products). Submitted to theory/inbox; nothing below rests on it until merged.
- **U0 (CPU, seconds):** unit check of the coded transport against M2 on a model linear in the weights (order-1 GN transport exact): the transported prior equals the gradient at the new weights to ≤ 1e-10 (closed note OH2 item 3).
- **M1 (one-step, GPU):** replay published SOAP (rate F1c: CE 0.025, MSE 0.015; seed 5) to k = 150 and 500, saving θ_k, m_{k−1}, v, Q, d_{k−1} (the replay must reproduce F1c's seed-5 held-out values at k = 10, 20 to ≤ 1e-6 relative). At each state, 64 fresh batches (seeds 61000–61063, disjoint from F): SOAP's step from (a) β₁m + (1−β₁)ĝ (published) and (b) β₁(m + G̃d_{k−1}) + (1−β₁)ĝ, G̃ the GN diagonal in SOAP's basis from 4 sampled-output readings (a stand-in for diag G, as F9; its error stated from 4 vs 16 readings at one state); both scaled by O4's η* capped at the R estimate (root test, order 24, labelled estimate; R is not the focus, CHARTER L401). Score L_F(θ) − L_F(θ + d) on F (2048 sequences, seed 31002). Log per tensor: S-energy share with ηλ̃p̃ > 1, ρ_T(η) once T0 is merged, the paired decrease difference and its SE over the 64 batches.
- **Truncations:** order 1, GN (residual curvature dropped), diagonal in SOAP's basis, 4-reading λ̃; fixed β₁ (interim constant, the decision does not depend on its value since it is equal across arms; disclosed).

## Predictions (proposer, from facts, not theory; the theory master's in its note)
- U0 passes (95%). T0's bound with transport lies below the no-transport bound by a factor ≥ 5 at both states (70%).
- CE: S-energy share with ηλ̃p̃ > 1 is 2–15% at θ_150 and 5–25% at θ_500; transport's one-step gain 0–5% of SOAP's decrease → branch C or B (60%). MSE: share 20–60%; gain −10% to +20% → branch C (55%), with ρ_T > 1 on some tensors at η* (60%).

## Cost (1 F = 1.51e8 flops)
- Replays: 2 losses × 500 steps × 4.14 F ≈ 4.1e3 F. One-step: 2 losses × 2 states × 64 batches × 2 arms × (4.14 + 2.5 transport rotations + 3 O4 + 64 scoring) F ≈ 3.8e4 F. Total ≈ 4.2e4 F ≈ 6.3e12 flops; ≈ 2–3 min wall on one A100 lane (2.9 ms per F, OH1v4 T6), ≈ 5 min with load and the R estimate.
- Lane fit: one lane, ≈ 5 min: a filler on any signed node plan, or the login05 GPU through bench/runq.sh with the gate. No allocation of its own.

## RUN PLAN (signed with the contract; dependencies are code rules)
1. `d6_unit_cpu` — login node, `env CUDA_VISIBLE_DEVICES= YDEV=cpu`, thread-capped. Pass: `TRANSPORT UNIT OK`. Stop: any other line.
2. `d6_repro_cpu` — login node: bench/check_repro.sh on CPU path as signed for the bench. Pass: `REPRO OK`.
3. `d6_replay_ce_s5`, `d6_replay_mse_s5` (GPU, one lane, in order) — pass: `REPLAY OK k=10,20` and `STATE SAVED k=150 md5=…`, `STATE SAVED k=500 md5=…`; stop: `REPLAY MISMATCH`.
4. `d6_onestep_ce_s5`, `d6_onestep_mse_s5` — read the state files by the md5 the replay printed; pass: `ONESTEP DONE`; stop: `INVESTIGATE` (non-finite loss; a step outside the R estimate is classified "left R or unclassified", never "inside"; a divergence inside R is a software bug, CHARTER L390).
Code: new bench/d6_onestep.py (replay + one-step), code-audited with the theory master's R-H1b trace of G̃ and the transport line before any GPU run. Outputs to $SCRATCH/hn_logs/bso_D6/ (OUT per label), never the repo. Provenance: md5s, commit, clean tree, ALLDONE.

## Problem set
Synthetic bench (CE, MSE) first. If branch A or C on either loss, the same one-step on BENCH2's CIFAR-100 and FineWeb-Edu problems once their harness and tuned SOAP exist (BENCH2 rev 2 deliverable 2); not before.

## Lookups
- Theory: DESIGN M2, M3, O1, O3, O4, §4 "Transport" (a); BEST_STEP Thm 3 (R, estimated), §8 L191; MEMORY_GAIN (gain unchanged here). New mathematics: T0, to theory/inbox.
- Facts: F1c, F9, F20 (labels as above); OH2/OH3 facts (variant, bug). Tried before: OH2, OH3 (on hold), OH1 v1 arm 5 / 40-arm grid (trans=exact, estimator (b), re-implementation, C6), OH1 v5 (on hold). Different: published SOAP, bug fixed, estimator (a), one-step at fixed states, stability derived on the full GN quadratic first — each can change the answer because OH2's instability had the bug and the diagonal model confounded.
- Movement history: new item (child of DSCOUT D6); OH2/OH3 stay on hold. Stuck loop: no.

## Labels on the result
1 seed, 2 states, 2 losses, one bench: preliminary, single-problem. Conditional on fixed β₁ = 0.9 and the 4-reading G̃.
