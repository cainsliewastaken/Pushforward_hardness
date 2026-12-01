# D4 (rev 1): does Theorem 5W's loss target for SOAP's operator differ from the pooled target by enough to build it? (child of DSCOUT rev 2; author active_admin:am2-proposer (fork), 2026-11-30)
**Why question:** at SOAP's own preconditioner G̃, does the order-1 loss target g*_{G̃} = tr(ΠG̃⁺P)/tr(G̃⁺GG̃⁺S) (MEMORY_GAIN Thm 5W §10.3(b)) differ from the pooled target g*_I = tr P/tr S (Thm 5) where it matters, i.e. in the one-step decrease it buys on unseen sequences? Thm 5W §10.4(a) says they differ exactly when Cov_S(w, χ) ≠ 0 (small-λ directions carrying low χ); whether that covariance is material here is not decided by the theory. The 5W per-direction weighting is **a design choice, not the theory's step** (CHARTER L409). **Single-problem** (synthetic teacher-sequence bench, CE); BENCH2 extends it (below).
Status: rev 1, for the four audits and the code audit. First measurement only: one-step, at saved states, oracle quantities on both arms; no training run is proposed here.

## Decision (R-H00)
- **Next decision:** whether D4 stage 2 is opened (a predictable estimator of g*_{G̃} for SOAP-basis memory, then a training run), or SOAP-basis memory keeps the pooled target (M-b) / fixed β (M-a) on CE. The same readout answers OH1 v5's settle item "theory ruling on whether Theorem 5W changes the gain target" (STATUS OH1v5; DSCOUT L36): done once, cited by both.
- **Rule:** open stage 2 iff, at ≥ 2 of 3 states, the paired mean one-step decrease at g*_{G̃} exceeds that at g*_I by ≥ 20% of the latter, with paired SE ≤ ⅓ of the difference. Otherwise "5W ≈ pooled on CE here": stage 2 is not opened now; MSE is re-asked after MSEgap.
- **Precision:** 20% of the pooled arm's one-step decrease (smaller differences cannot pay for a predictable estimator's added error and cost, DSCOUT L21 cost 1.55–1.8×). **Effort: small** — one replay, one one-step script reusing a1s3_split.py's projection and bso.py's readings. **Stop:** the per-state table below and the rule's outcome.

## Needed? (R-H0)
- **R-H0a, theory: PARTLY_ANSWERED.** Decided and cited, not measured: the two targets' formulas and the per-step excess of any gain, E[Φ₁(d̃) − Φ₁(d_GN)] (Thm 5W §10.3(b), [exact for Φ₁; truncation: order 1, R dropped, kernel at θ, scalar per tensor]); g*_W < g*_I ⟺ Cov_S(w, χ) < 0 (§10.4(a)); at G̃ = G, η* = 1 (§10.3(c)). Not decided: the size of Cov_S(w, χ) at SOAP's G̃ on this bench, and what the difference buys on the real loss (Φ₁ is a truncation; end loss §8 L191). Theory admin's prediction: in its note.
- **R-H0b, knowledge: NOT_MEASURED** for 5W (merged 2026-11-30). Related: F5 (pooled gain CE 0.046–0.224, 1 seed, preliminary); OH1 v4 derived pooled gain CE tie (+0.0043, SE 0.016, 3 seeds); F20 (memory share 0.954, an upper limit with full-data information, not a gain); MSEgap (signed, runs pending).
- **R-H0c, closed: NOT_DONE_BEFORE.** OH5 (measured per-tensor gain replacing β₁; on hold for want of a theory-backed account): D4 tests a theory target, one-step, before any run. OH1 v5 (on hold): D4 is its settle item, not a repeat. OH1-r3's pi1 (single-reading per-direction gain) is excluded by Thm 1/Cor 4 and not used.
- **So the task is:** a computation of two theory targets at saved states and a measurement of what their difference buys on the real loss.

## Method (first measurement)
- **States:** published SOAP (soap.py d90c23e2…, unmodified), CE, rate 0.025, seed 5, replayed by a1late_state.py's loop to k = 150, 500, 550 (P7's late states) with read-only hooks saving θ_k and SOAP's state at the end of step k−1 (m⁻ = β₁ memory, v̂, Q_L/Q_R): G̃ is then predictable given 𝓘_{t−1} (5W hypothesis). Repro: θ_150 md5 9fd7c960…, θ_500 md5 abecb63c…, held-out at k = 500 2.5505597591400146 (F20 provenance), exact.
- **Quantities, per tensor, labelled:** x = gradient on set F (2048 sequences, seed 31002) [stand-in for the full-data gradient; its error from two 1024-halves, printed]; x̃ = x − m⁻ [prior = SOAP's m; truncation: transport dropped, DESIGN M2]; readings x̂_b on 64 batches of 32 (seeds 41000–41063, disjoint from F and A); Σ from the 64 readings (Thm 11); P̂ = x̃x̃ᵀ [one realised draw at this state — an oracle stand-in for P, so both arms use the SAME oracle quantities and the comparison isolates the weighting, not estimation error]; Πx̃ by E9's projection (a1s3_split.py, 250 CG iterations); G̃⁺ = SOAP's preconditioner from t−1; G-products on 256 held-out sequences [stand-in for G on the data; error from two 128-halves].
- **Arms per batch b:** m_b = m⁻ + gν_b with g ∈ {g*_I, g*_{G̃}} (per tensor), step d = −c·G̃⁺m_b at SOAP's scheduled rate c (predictable, so §10.3(b) is exact for Φ₁); secondary readout with O4's η* read on the batch [truncation: first order, §10.3(c)], labelled.
- **Score:** decrease of the real loss on set A (1024 sequences, seed 31021), paired over the 64 batches; also Φ₁'s predicted excess for each arm (theory vs measured, a validation per R-H3). Printed: both targets per tensor, their ratio, Cov_S(w, χ)'s sign from the traces, decreases, paired difference and SE.
- **R:** every step's rough R estimate r_lin (F21 method, labelled estimate; R not the focus, L401) is printed; any step not inside by that estimate is classified "left R or unclassified"; a non-finite loss stops the run and is classified (L387, L390).

## Predictions (proposer; theory admin's in its note)
- g*_{G̃}/g*_I in [0.5, 1.5] at all three states (60%); the 5W arm's decrease minus the pooled arm's < 20% of the pooled arm's at ≥ 2 states (55%), so stage 2 not opened on CE (55%).
- Φ₁'s predicted excess ranks the two arms as the real-loss decrease does at ≥ 2 of 3 states (65%).

## Cost and lane fit (1 F = 1.51e8 flops)
- Replay to k = 550 with saves: 550 × 4.14 F ≈ 2.3e3 F. Per state: x on F 192 F; projection ≈ 500 F; per batch ≈ 30 F (reading, precondition, G-products) + 64 F (two scorings on A) ⇒ 64 × 94 ≈ 6.0e3 F. Three states ≈ 2.0e4 F. **Total ≈ 2.2e4 F ≈ 3.4e12 flops; ≈ 8–10 min on one A100 lane** (from F1c's ≈ 50 s per 600 SOAP steps). Fits one lane of a node already planned, or login05's GPU through runq. No new allocation is requested by this contract; a node needs the owner's yes.

## RUN PLAN (smokes on the login node first; dependencies are code rules)
1. `d4_smoke_cpu` (login node, `env CUDA_VISIBLE_DEVICES= YDEV=cpu`, thread-capped): 20-step replay with and without hooks; pass `SMOKE OK` (held-out at k = 10, 20 identical) and the target code on 2 batches at k = 20; stop `INVESTIGATE`, `FAIL`, non-finite. Scored and given a RUNS row before any GPU run.
2. `d4_repro_ce` (GPU lane): replay to 550 with saves; pass `REPRO OK` (the three repro values above); stop on any mismatch.
3. `d4_onestep_ce` (same lane, starts only if step 2 printed `REPRO OK`): pass `D4 ONESTEP DONE`; stop non-finite, `INVESTIGATE` (x's half-split error > 10% of ‖x̃‖, or G's half-split error > 20%).
Code: new `bench/d4_onestep.py` (reuses a1late_state.py, a1s3_split.py's projection, bso.py readings), md5 at commit; code audit and the theory admin's R-H1b trace (every quantity above against §10.3(b)) before any GPU.

## Problem set and labels
- Synthetic bench, CE first. MSE: after MSEgap (its arm B saves states; D4's MSE leg uses them). BENCH2: the same one-step test on CIFAR-100 and the FineWeb-Edu LM problem once BENCH2's tuned SOAP and its states exist; not before.
- Labels: 1 seed, 3 states, CE, single-problem, preliminary; oracle-quantity comparison (an upper limit on what any estimator of either target can buy); constants disclosed: |B| = 32, 64 batches, sets 256/1024/2048, seeds above, 20% threshold.

## Lookups
- Theory: MEMORY_GAIN Thm 5, Thm 5W §10.2–10.4; DESIGN M2, M3, O1–O4; ESTIMATORS E1, E9, E10; BEST_STEP §7, §8 L189/L191; CHARTER L401, L404–L409. New mathematics: none.
- Facts: F5, F10, F20, F21 (labels as stated); OH1 v4 CE (3 seeds); MF3/MF2 not used. Tried before: OH5, OH1-r3, OH1 v4, OH1 v5 (held), MSEgap (signed). Movement: new item, child of DSCOUT; stuck loop: no.
