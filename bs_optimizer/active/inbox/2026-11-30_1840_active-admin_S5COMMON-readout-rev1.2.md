# S5COMMON (rev 1.2): DERIV's common-protocol readout (AUTHOR active_admin:am3-proposer (fork), 2026-11-30)
**Why question:** at common CE states, batches and scoring set, which candidate step gives the most one-step loss decrease per flop? This ranks one step at these states, not training per flop (§8 L191; DERIV L88). DERIV rev 1.9 (9dafd872) S4/S5.
**Restatement.** Goal: the highest accuracy per flop, no bar (charter §1). This is DERIV's S5 measurement (charter §3 stage 4, L422). Measured quantity: the real-loss decrease ΔL_F. Δ₁ is DERIV's order-1 prediction [truncation: order 1, kernel at θ], checked against ΔL_F (closed/SUMMARY L27; F6's ×2 at large steps). 1 seed, CE only (MSE held, R-H7), single problem: preliminary. RULES_AT 1708912 HEAD 97bf7ff FRAME_DIFF read.

## Decision (R-H00)
- **Next decision:** DERIV S4's one-step per-flop ranking among D3 and D6's arms at 15% precision (DERIV L12, with its tie rule). DERIV's 3 design pairs are D3–D4, D3–D6 and D4–D6.
  - D4's arms use oracle quantities (set D, 56 extra batch readings) that their step-only cost does not price. So D3–D4 and D4–D6 are [open] for S4 here. D4 is reported only as Δ₁/ΔL_F per arm and the within-D4 contrast A3 − A1.
  - The deciding family is pre-registered: P1 = (D3, D6-a), P2 = (D3, D6-b), P3 = (D6-a, D6-b).
  - S (published SOAP at its own state) is a reference point. Pairs against S are yardsticks, not a result about SOAP.
  - All other pairs are a printed record only.
- **Test, once per pair:** for each unit (batch b, sequence s), take the per-flop contrast U_ij(b,s) = C_jΔL(d_i)_{b,s} − C_iΔL(d_j)_{b,s} and average it over the 4 states. The pair is settled in that mean's direction when |mean| > 2.64 SE, using E12 (b)'s two-term SE at 7 dof. This is Bonferroni over P1–P3: |t₇| > 2.64 for FWER 0.10.
  - Family false-settle rate under no effect: ≤ 0.10. This is E12 (e)'s normal-units convention, not a probability claim (L23). The states share F and the batches, which the unit-level average handles.
  - Otherwise the pair is "unresolved".
  - Per-state values are printed as a record only.
- **Effort: small–medium:** one new script reusing D4's and D6's code paths, one replay, ~15 min of one GPU. **Stop:** the per-state table (ΔL_F and Δ₁ per candidate, with SE), P1–P3's outcomes, D4's A3 − A1, and S5's predicted-versus-measured differences.

## Needed? (R-H0)
- **R-H0a: PARTLY_ANSWERED.** Given: the pair criterion (DERIV S4). D̄ cancels for the Δ₁ prediction [exact at order 1]; ΔL_F, the measured real loss, is compared directly and has no D̄; E12 (b)'s two-term SE (conservative by σ_e²/(B|F|)); O4, E11, MEMORY_GAIN Thm 3/5/5W. Not given: the measured decreases at these states.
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
  - D6's ppool shadow along the replay.
- **Candidates,** each built per scored batch at each state:
  - **S:** uncapped, SOAP's own scale.
  - **D3:** SOAP's direction at η*_B, capped.
  - **D4-A1, D4-A3:** D4's arms at c and c*. Oracle; not ranked. They differ from D4's own cells: c* and Σ̂ come from the 56 unscored batches here, and the steps are rebuilt on S5COMMON's scored batches.
  - **D6-a, D6-b:** "D6's step rule on SOAP's memory", a stand-in for D6's design. Priors m̂_{k−1} (exp_avg ÷ (1 − β₁^{state["step"]}), rotated into Q_k) and m̂_{k−1} + G̃d_{k−1} (λ state before batch k). Gains are the ppool shadow's g_a, g_b. O4 scale, capped.
    - **Conditional label (tm5 R-H7 ruling, S5COMMON_theory.md L111–112; L31):** every D6 reading at every state, and P1–P3's outcomes, are "conditional on the ppool gain: open T6BIAS (estimator bias) and BESTGAIN (gain target)".
    - The late bias 0.002–0.008 is at k > 300. At k = 150 the logged bias_lw is printed beside the D6 rows.
    - No D6-vs-D3 design conclusion is drawn until BESTGAIN reports.
  - **The cap of each capped candidate, as its signed contract states:**
    - D3: k32 root test on the step's own batch, 106.3 F (D3 rev 3.6; F21);
    - D6-a/b: order-24 root test, 72.0 F (D6 rev 4.6; F21).
    - The cap is charged only to capped candidates. S and the D4 arms are uncapped.
    - r_lin is never a cap (F21: excluded).
    - Capped and uncapped candidates are ranked together with the cap's cost included, because a design that caps pays it in training.
  - Cap-set labels use each candidate's own cap estimate (k32 for D3, k24 for D6), under the owner's rule that "a rough R estimate is enough". Cap-set steps may have left R and are classified (E10, L390). No 256-pool ρ̂ is computed: no stated decision needs it.
- **Readout,** per state, batch and sequence:
  - ΔL_F(d) = L_s(θ) − L_s(θ + d), the real loss, which the decision reads;
  - Δ₁(d) = −(x_sᵀd + ½dᵀG_sd), DERIV's prediction, printed beside.
  - U_ij = C_jΔ̄(d_i) − C_iΔ̄(d_j), paired by batch and sequence, with E12 (b)'s two-term SE. E12 (d) resolvability is printed.
- **C_i** (F units, FL1 convention, step plus cap; each a count fixed at code audit before the run; [model] tags may not enter a settled pair):
  - S 4.14;
  - D3 4.14 + 3.0 (jvp) + 106.3 = 113.4;
  - D6-a 10.1 + 72.0 = 82.1;
  - D6-b 12.6 + 72.0 = 84.6;
  - D4 arms: A1 7.14 at oracle; A3 ≈ 12.1 at oracle, provisional; not ranked.

## Predictions (theory admin tm5, S5COMMON_theory.md L38, inserted; proposer's agree)
- (i) D3 vs S settled toward S, or unresolved, at ≥ 3 of 4 states: 65%. This reads a record-only S pair.
- (ii) D4-A3 vs A1 unresolved at ≥ 3 of 4: 60%.
- (iii) D6-b vs D6-a unresolved on the cross-state test: 65%.
- (iv) Restated for the single Bonferroni test: the family false-settle rate is ≤ 0.10 (convention).
- (v) At k = 150, at least one candidate is cap-set on ≥ 2 of 8 batches: 60%.

## Cost
- Per state × batch: the six candidates' builds incl. caps (4.14 + 113.4 + 7.14 + 12.1 + 82.1 + 84.6 ≈ 304 F), plus scoring 6 × (Δ₁ 96 + ΔL_F 32) = 768 F, ≈ 1072 F.
- × 32 (4 states × 8 batches) = 3.4e4 F. Plus the replay (2.3e3), the shadow (4.4e3) and D4's Σ̂ readings (0.7e3).
- Total ≈ 4.2e4 F ≈ 6.3e12 flops.
- Wall: ≈ 2 min of compute at 2.9 ms/F (3.09 s per 1073.6 F step, OH1v4MSE_theory.md L116); 10–15 min with replay and I/O (estimate).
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
- Each candidate traced to its contract line and code path. D6's m̂ exponent uses state["step"]. G̃ is read before batch k. c* and Σ̂ come from the 56 unscored batches. Caps: k32 on the batch for D3, k24 for D6 (as signed). bias_lw is printed at k = 150.
- ΔL_F and Δ₁ per sequence; U and the two-term SE from the (batch, sequence) table. Disjointness and C_i counts printed.

## CHANGES (rev 1.2)
1. STRUCTURAL (tm5 S3): one test per pair on each unit's cross-state mean contrast, E12 (b) at 7 dof, Bonferroni over P1–P3 (|t₇| > 2.64, FWER 0.10); per-state values are a record only.
2. STRUCTURAL (km3 K2, N2): D6-a/b capped at k24 (72.0 F, as D6 rev 4.6); D3 at batch k32 (106.3 F); the cap is charged only to capped candidates.
3. STRUCTURAL (cm, active W3): the 256-pool ρ̂ is dropped; cap-set labels use each candidate's own cap. Cost restated: ≈ 4.2e4 F ≈ 6.3e12 flops, 10–15 min (cm W6: the cost change is classed STRUCTURAL).
4. STRUCTURAL (tm5 R-H7 ruling): D6 readings and P1–P3 are conditional on the ppool gain (T6BIAS, BESTGAIN); bias_lw printed at k = 150; no D6-vs-D3 design conclusion until BESTGAIN reports.
5. STRUCTURAL (cm W6): the prediction block is restated for the new test (unresolved, family ≤ 0.10).
6. WORDING: tm5 W1–W7 (D̄ cancels for Δ₁ only; "unresolved"; effort reason; the D6 label; the frame stamp; the cap charge; (i) record-only); cm W7 (D4 arms differ from D4's cells) and W8 (S5COMMON_theory.md L31 cited); km3 N1 (the late bias is at k > 300).

## CHANGES (rev 1.1, history)
1. STRUCTURAL (cm S1): the decision reads the real-loss ΔL_F; Δ₁ is the labelled order-1 prediction.
2. STRUCTURAL (tm5 S1, active S-A1): pre-registered deciding pairs P1–P3; cross-state rule ≥ 3 of 4 at 2 SE; expected false settles about 2e-3 (convention); other pairs are a record only.
3. STRUCTURAL (km3 K1, active S-A2): cap k32 on the batch (F21's 106.3 F) is added to C_i; capped and uncapped ranked together; S is uncapped; r_lin is never a cap.
4. STRUCTURAL (tm5 S2): D4's oracle arms are not ranked; D3–D4 and D4–D6 are [open]; only within-D4 A3 − A1 is reported.
5. WORDING: tm5 W1–W7; cm W1–W5; km3 W1–W5 (cost restated about 2.2e5 F); active W1 (precondition) and W2 (A3 cost provisional); tm5's prediction inserted.
