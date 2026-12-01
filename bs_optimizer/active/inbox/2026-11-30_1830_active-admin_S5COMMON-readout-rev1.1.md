# S5COMMON (rev 1.1): DERIV's common-protocol readout (AUTHOR active_admin:am3-proposer (fork), 2026-11-30)
**Why question:** at common CE states, batches and scoring set, which candidate step gives the most one-step loss decrease per flop? This ranks one step at these states, not training per flop (§8 L191; DERIV L88). DERIV rev 1.9 (9dafd872) S4/S5.
**Restatement.** Goal: the highest accuracy per flop, no bar (charter §1). This is DERIV's S5 measurement (charter §3 stage 4, L422). Measured quantity: the real-loss decrease ΔL_F. Δ₁ is DERIV's order-1 prediction [truncation: order 1, kernel at θ], checked against ΔL_F (closed/SUMMARY L27; F6's ×2 at large steps). 1 seed, CE only (MSE held, R-H7), single problem: preliminary. RULES_AT 1708912 HEAD ed57e3c FRAME_DIFF read.

## Decision (R-H00)
- **Next decision:** DERIV S4's one-step per-flop ranking among D3 and D6's arms at 15% precision (DERIV L12, with its tie rule). DERIV's 3 design pairs are D3–D4, D3–D6 and D4–D6.
  - D4's arms use oracle quantities (set D, 56 extra batch readings) that their step-only cost does not price. So D3–D4 and D4–D6 are [open] for S4 here. D4 is reported only as Δ₁/ΔL_F per arm and the within-D4 contrast A3 − A1.
  - The deciding family is pre-registered: P1 = (D3, D6-a), P2 = (D3, D6-b), P3 = (D6-a, D6-b).
  - S (published SOAP at its own state) is a reference point. Pairs against S are yardsticks, not a result about SOAP.
  - All other pairs are a printed record only.
- **Cross-state rule:** a deciding pair is settled when its U on ΔL_F has the same sign at ≥ 3 of 4 states, each at |U| > 2 SE (E12 (b), 7 dof). Otherwise it is a tie.
  - Expected false settles under no effect: the per-state one-sided P(t₇ > 2) = 0.043, so P(settle) ≈ 2·4·0.043³ ≈ 6e-4 per pair, ≈ 2e-3 for the 3 pairs.
  - That figure assumes the states are independent. They share F and the batch seeds, so it is an E12 (e) convention, not a probability claim (L23).
- **Effort: small–medium.** **Stop:** the per-state table (ΔL_F and Δ₁ per candidate, with SE), P1–P3's outcomes, D4's A3 − A1, and S5's predicted-versus-measured differences.

## Needed? (R-H0)
- **R-H0a: PARTLY_ANSWERED.** Given: the pair criterion with D̄ cancelling (DERIV S4) [exact at order 1]; E12 (b)'s two-term SE (conservative by σ_e²/(B|F|)); O4, E11, MEMORY_GAIN Thm 3/5/5W. Not given: the measured decreases at these states.
- **R-H0b: NOT_MEASURED** at common states. D3, D4 and D6 measure within-task on their own protocols. D3 rev 3.6 (93809a46): k = 500/545/585, 1 batch, F 31002. D4 rev 2.2 (2c432af8): k = 300/500/550, 64 batches incl. 41000–41007, set A = 31021. D6 rev 4.6 (0f3c2395): k = 150/500, 64 batches 61000–61063. None has run.
  - F20 (preliminary) is the only cross-candidate split, with stand-in corners. P7 item 2's θ_500 reference solves are in RUNS L447.
  - Reused seeds, not new draws: F 31021 is D4's and F20's set A; 41005 was A5's set A. D4's batches 41000–41007 recur here, so the steps are rebuilt here, not shared.
- **R-H0c: NOT_DONE_BEFORE.** A1 stage 3 (F20) used stand-in corners and no per-flop pairs.

## Protocol (fixed before any reading)
- **States:** CE, published SOAP (soap.py d90c23e2…), rate 0.025, seed 5, replayed by D4's path to k ∈ {150, 300, 500, 550}.
  - Saved per state: θ_k; SOAP's state at the end of loop step k−1; d_{k−1}.
  - Repro: θ_150 md5 9fd7c960…, θ_500 md5 abecb63c….
- **Scored:** B = 8 batches (seeds 41000–41007) crossed with F (1024 sequences, seed 31021).
- **Disjoint from F and from the scored batches** (overlap print also covers the training pool, seed 555, and the held-out set, 77 + SEED, as a5_line.py L92–100):
  - set D (1024, seed 31001), for D4's x and Π and for c*;
  - D4's Σ̂ on batches 41008–41063 (55 dof). c* is taken from the batch-mean A2 step over those 56 unscored batches, so it does not depend on the 8 scored ones;
  - the classification pool (256, seed 31003; k32 root test, FL1 item 5);
  - D6's ppool shadow along the replay.
- **Candidates,** each built per scored batch at each state:
  - **S:** uncapped, SOAP's own scale.
  - **D3:** SOAP's direction at η*_B, capped.
  - **D4-A1, D4-A3:** D4's arms at c and c*. Oracle; not ranked.
  - **D6-a, D6-b:** "D6's step rule on SOAP's memory", a stand-in for D6's design. Priors m̂_{k−1} (exp_avg ÷ (1 − β₁^{state["step"]}), rotated into Q_k) and m̂_{k−1} + G̃d_{k−1} (λ state before batch k). Gains are the ppool shadow's g_a, g_b, the estimator of the open miss oh1v4_T6_bias (T6BIAS; late bias 0.002–0.008, changes no gain used). O4 scale, capped.
  - **The cap of each capped candidate:** a k32 root test on the step's own batch, ρ̂₃₂, as the OH1 CE design does. Its design cost of 106.3 F is in C_i (F21's row). r_lin is never a cap (F21: excluded). Capped and uncapped candidates are ranked together with the cap's cost included, because a design that caps pays it in training. S is uncapped.
  - Cap-set steps are "cap-set (rough ρ̂)", may have left R, and are classified (E10, L390).
  - The 256-pool ρ̂ (850.4 F) is a readout-side classification check, not part of C_i.
- **Readout,** per state, batch and sequence:
  - ΔL_F(d) = L_s(θ) − L_s(θ + d), the real loss, which the decision reads;
  - Δ₁(d) = −(x_sᵀd + ½dᵀG_sd), DERIV's prediction, printed beside.
  - U_ij = C_jΔ̄(d_i) − C_iΔ̄(d_j), paired by batch and sequence, with E12 (b)'s two-term SE. E12 (d) resolvability is printed.
- **C_i** (F units, FL1 convention, step plus cap; each a count fixed at code audit before the run; [model] tags may not enter a settled pair):
  - S 4.14;
  - D3 4.14 + 3.0 (jvp) + 106.3 = 113.4;
  - D6-a 10.1 + 106.3 = 116.4;
  - D6-b 12.6 + 106.3 = 118.9;
  - D4 arms: A1 7.14 at oracle; A3 ≈ 12.1 at oracle, provisional; not ranked.

## Predictions (theory admin tm5, S5COMMON_theory.md L38, inserted; proposer's agree)
- (i) D3 vs S settled toward S, or tied, at ≥ 3 of 4 states: 65%.
- (ii) D4-A3 vs A1 tie at ≥ 3 of 4: 60%.
- (iii) D6-b vs D6-a tie at ≥ 3 of 4: 65%.
- (iv) Was stated for rev 1's per-state rule. Under the cross-state rule, a false settle is about 2e-3 (convention).
- (v) At k = 150, at least one candidate is cap-set on ≥ 2 of 8 batches: 60%.

## Cost
- Per state × batch × candidate:
  - build ≤ 13 F;
  - cap k32 on the batch 106.3 F;
  - classification ρ̂ on 256: 850.4 F;
  - Δ₁ scoring 96 F;
  - ΔL_F 32 F.
  Total ≈ 1098 F; × 192 = 2.1e5 F.
- Plus the replay (2.3e3 F), the shadow (4.4e3 F) and D4's Σ̂ readings (0.7e3 F).
- Total ≈ 2.2e5 F ≈ 3.3e13 flops.
- Wall: ≈ 11 min of compute at 2.9 ms/F (3.09 s per 1073.6 F step, OH1 v4 MSE T6 log, OH1v4MSE_theory.md L116); 20–30 min with replay and I/O (estimate).
- Login-GPU lane (CHARTER "Login-GPU runs as a class"), coordinator-scheduled.

## RUN PLAN
0. Precondition: D4 code_r22 and D6 code_r46b installed and code-audited; S5COMMON's script code-audited.
1. CPU smoke on login05: 1 state, 1 batch, 64 F sequences, all candidates. Pass `S5C SMOKE OK`; stop `INVESTIGATE`.
2. `check_repro` (REPRO OK), then `s5c_replay_ce_s5`. Pass `REPLAY OK k=10,20`, `STATE SAVED k=… md5=…`; stop `REPLAY MISMATCH`.
3. `s5c_readout_ce_s5`. Pass `S5C DONE`; stop `INVESTIGATE` (non-finite: classified, L390) or `OVERLAP`.

## Lookups
- Theory: DERIV rev 1.9; ESTIMATORS E9–E12; DESIGN O4, M2; MEMORY_GAIN Thm 3/5/5W; BEST_STEP §7, L189, L191.
- Facts: F1c, F6, F20, F21, FL1.
- Contracts: D3 rev 3.6, D4 rev 2.2, D6 rev 4.6.
- Tried before: A1 stage 3/F20; P7 item 2 (RUNS L447).
- Movement history: new item; stuck loop: no.

## Code-audit items
- Each candidate traced to its contract line and code path. D6's m̂ exponent uses state["step"]. G̃ is read before batch k. c* and Σ̂ come from the 56 unscored batches. The cap is k32 on the batch.
- ΔL_F and Δ₁ per sequence; U and the two-term SE from the (batch, sequence) table. Disjointness and C_i counts printed.

## CHANGES (rev 1.1)
1. STRUCTURAL (cm S1): the decision reads the real-loss ΔL_F; Δ₁ is the labelled order-1 prediction.
2. STRUCTURAL (tm5 S1, active S-A1): pre-registered deciding pairs P1–P3; cross-state rule ≥ 3 of 4 at 2 SE; expected false settles about 2e-3 (convention); other pairs are a record only.
3. STRUCTURAL (km3 K1, active S-A2): cap k32 on the batch (F21's 106.3 F) is added to C_i; capped and uncapped ranked together; S is uncapped; r_lin is never a cap.
4. STRUCTURAL (tm5 S2): D4's oracle arms are not ranked; D3–D4 and D4–D6 are [open]; only within-D4 A3 − A1 is reported.
5. WORDING: tm5 W1–W7; cm W1–W5; km3 W1–W5 (cost restated about 2.2e5 F); active W1 (precondition) and W2 (A3 cost provisional); tm5's prediction inserted.
