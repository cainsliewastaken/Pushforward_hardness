# Proposal P10 (rev 2): does the memory direction need shrinkage at all? One-step test at saved SOAP states, CE (worker as proposer, 2026-11-29)
Status: rev 2 answers the proposer's R-H0 check and the active admin's pre-read (see CHANGES). For the four audits and the code audit. One-step measurements at saved states; no training run, no OH1 code, so the OH1 hold does not apply.

**Restatement.** The goal is the highest accuracy per flop the theory allows, with no bar (charter §1). Stage: charter §3 stage 4 (design), the memory direction. F20 puts most of SOAP's one-step shortfall in information (I 0.0636 against O 0.0011 nats at θ_150), so the memory design is where the per-step value is; P3 derives its gain estimator. Before that work goes further, this task settles what the memory step should aim at.

## Decision (R-H00)
- **Next decision this changes:** the target of the memory direction's design, and so the scope of P3 and OH1 v4.
- **The two candidate targets:**
  - (a) **shrinkage kept:** the memory step follows the conditional mean of the batch reading, ē_k = m_k + χ_k(ê_k − m_k), with Theorem 12's gain χ_k = σ_k²/(σ_k² + ς_k²); the design's target is the batch best step d_B of §7.
  - (b) **shrinkage dropped:** the step follows the batch reading in full (χ ≡ 1, plain batch gradient through the same operator), and the design's target is the best step for the batch loss. Then no gain estimator is needed, P3 stops after item 3, and OH1 v4 carries no gain.
- **Rule.** At each state, over 64 independent batches (|B| = 32 sequences), build the order-1 step −G_B⁺ g̃ along each target (a) with χ from the F5-pooled estimate per tensor, (b) with χ ≡ 1; scale both by O4 capped at the order-24 root-test estimate of ρ(u) [truncation: finite K]. Score each step's one-step decrease on F (2048 fresh sequences).
  - **(b) is adopted if its mean decrease over the 64 batches is within 5% of (a), or better, at both states.** Shrinkage is then not worth its estimator, and the theory's §7 target is replaced by the batch-loss target for design.
  - Otherwise (a) is kept, and P3 goes on as written.
- **Precision that decision needs:** 5% of the mean one-step decrease (standard error over 64 batches about 1.5%, from the 8-batch smoke).
- **Expected effort: small.**
- **Stop condition:** the table per state: mean decrease (a), (b), paired difference and its standard error; the adopted target.

## Needed? (R-H0)
- **R-H0a, theory: PARTLY_ANSWERED.**
  - Given: Theorem 9 (the expected loss given the batch); Theorem 12 (the gain under its hypotheses; BEST_STEP Theorem 12, line 163); Theorem 10 (d_B minimises the expected full-data objective given the batch).
  - Not given: whether, on this bench at these states, shrinkage lowers the loss by more than 5%. Measured.
- **R-H0b, knowledge: PARTLY_MEASURED.**
  - F5: pooled gain along SOAP, CE 0.046–0.224 (one seed).
  - F20: information dominates the split at θ_150 and θ_500.
  - Not measured: a batch-for-batch comparison of χ from F5 with χ ≡ 1 at fixed states.
- **R-H0c, closed: NOT_DONE_BEFORE.** OH5 (a measured per-tensor gain) is on hold for want of an account; P10 supplies a one-step comparison, not that account.
- **So the task is:** a one-step measurement of the value of shrinkage.

## Method
- States: CE θ_150 and θ_500 along published SOAP, rate 0.025, seed 5 (`bso_A1s1a_pilot/theta_150.pt`; `bso_A1s3_r1/state500/theta_500.pt`, md5 abecb63c0f48c130eec4fb0405605ad8), with SOAP's m and v at each state.
- Batches: 64 batches of 32 sequences, seeds 41000–41063, disjoint from F.
- Prior m_k: SOAP's first moment at the state (no transport) [truncation: transport dropped, DESIGN M2].
- χ for (a): F5's pooled per-tensor estimate, recomputed at the state from 32 past readings (`bso.pool`).
- Operator: −G_B⁺ by CG on the batch (250 iterations), right-hand side projected onto range(G_B) (ESTIMATORS E9).
- Scale: O4's η* on the batch, capped at ρ̂₂₄(u).
- Score: L_F(θ) − L_F(θ + η u) on 2048 sequences (seed 31002, as F20).

## Predictions (written before the run)
- **Theory admin:** in its note.
- **Proposer:**
  - mean decrease (a) − (b): +3% ± 4% at θ_150, +6% ± 4% at θ_500, so (b) adopted at θ_150 alone (50%) and at both (35%);
  - per batch, (a) beats (b) on about 60% of batches.

## Cost
- Per (state, batch, target): CG 250 iterations ≈ 250 × 2 F = 500 F; O4 2 F; root test 26 F; score 64 F; ≈ 592 F.
- 2 states × 64 batches × 2 targets × 592 F ≈ 1.5e5 F × 1.51e8 flops/F ≈ 2.3e12 flops.
- Wall: about 40 min on the login05 GPU through `bench/runq.sh`, plus check_repro and an 8-batch smoke of the exact command. No allocation.

## Lookups
- **Theory relied on:** BEST_STEP Theorems 9, 10, 12; DESIGN M2, M3, O1, O4; ESTIMATORS E4, E9. New mathematics: none.
- **Facts used:** F5, F20 (1 seed, 2 states, CE).
- **Code:** `bench/bso.py` 567a977a…, `bench/rootR.py` 2b5086e0…, `bench/a1s3_split.py` dd0ce4ed… (CG with projection), new `bench/p10_shrink.py` (md5 at commit).
- **Tried before:** OH5 (on hold); pi1 and pool inside OH1 runs (not batch-for-batch).
- **What is different, and why it can change the answer:** the two targets are compared on identical batches at fixed states, so the value of shrinkage is isolated from the trajectory.
- **Movement history:** new item. Stuck loop: no.

## CHANGES (rev 2)
1. The right-hand side is projected onto range(G_B) before CG (ESTIMATORS E9).
2. The batches are disjoint from F (they were drawn from the same pool in rev 1).
3. χ for (a) is the pooled estimate, since P3 has not yet derived a per-direction one.

## Pre-run checks (R-H10, R-H13)
- `REPRO OK`; an 8-batch smoke of the exact command printing (a) and (b)'s decreases per batch; gate record `active/gates/P10.md`.
