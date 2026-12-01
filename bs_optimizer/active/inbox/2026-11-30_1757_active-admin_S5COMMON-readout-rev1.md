# S5COMMON (rev 1): DERIV's common-protocol readout (AUTHOR active_admin:am3-proposer (fork), 2026-11-30)
**Why question:** at common CE states, batches and scoring set, which candidate step is best per flop? Pairs are settled by U_ij = C_jΔ₁(d_i) − C_iΔ₁(d_j) with E12 (b)'s crossed SE (DERIV rev 1.9, 9dafd872, S4/S5).
**Restatement.** Goal: the highest accuracy per flop, no bar (charter §1). This is DERIV's S5 measurement (charter §3 stage 4, main line, L422): it supplies S4's per-flop ranking and S5's check of S2. Reference: d_GN = −G⁺x on F (a stand-in; order 1, kernel at θ). 1 seed, CE only (MSE held for MSEgap, R-H7), single problem: preliminary. RULES_AT 1708912 HEAD (at commit) FRAME_DIFF read.

## Decision (R-H00)
- **Next decision:** DERIV S4's per-flop ranking of the candidates below, at 15% precision (DERIV rev 1.9 L12, with its tie rule).
- **Effort: small–medium.** One new script reusing D4's replay path and D6's shadow path. Under an hour of one GPU.
- **Stop:** the per-state table of Δ₁ per candidate with SE, every pair's U_ij with SE and its outcome (settled i, settled j, or tie), and the predicted-versus-measured S5 differences.

## Needed? (R-H0)
- **R-H0a: PARTLY_ANSWERED.** Given: the pair criterion and its exactness (DERIV S4, D̄ cancels); the E12 (b) two-term SE, conservative by σ_e²/(B|F|) [exact]; O4, E11, MEMORY_GAIN Thm 5/5W. Not given: the measured Δ₁ per candidate at these states.
- **R-H0b: NOT_MEASURED** at common states. D3, D4 and D6 each measure within-task, on their own protocols (D3: k = 500/545/585, 1 batch, F seed 31002; D4: k = 300/500/550, 64 batches, set A; D6: k = 150/500, 64 batches, seeds 61000–61063), and none has run yet. F20 (preliminary) is the only cross-candidate split, with stand-in corners.
- **R-H0c: NOT_DONE_BEFORE.** Not in closed/ or on hold; A1 stage 3 (F20) used stand-in corners and no per-flop pairs.
- **So the task is:** a measurement the theory leaves open, at a protocol fixed in advance.

## Protocol (fixed before any reading; DERIV rev 1.9 S5-common)
- **States:** CE, published SOAP (soap.py d90c23e2…, unmodified), rate 0.025, seed 5, replayed by D4's path (a1late_state.py loop, torch defaults, TF32 as F20) to k ∈ {150, 300, 500, 550}.
  - Saved per state: θ_k; SOAP's state at the end of loop step k−1 (exp_avg, v̂, Q_L/Q_R, state["step"]); d_{k−1} = θ_k − θ_{k−1}.
  - Repro: θ_150 md5 9fd7c960…, θ_500 md5 abecb63c….
- **Scored batches:** B = 8, seeds 41000–41007. **F:** 1024 sequences, seed 31021.
- **Estimation sets, disjoint from F and from the scored batches** (overlaps checked and printed):
  - ρ̂ pool: 256 sequences, seed 31003; rough R, r_lin/k32 (F21), labelled an estimate.
  - D4's oracle Σ̂: readings on batches 41008–41063, i.e. 56 readings, 55 dof. These are the 56 of D4's own 64 that are not scored here. Restricting to the 8 scored batches would give only 7 dof (W23).
  - D4's x and Π: set D, 1024 sequences, seed 31001, as D4.
  - D6's gains g_a, g_b: D6's ppool shadow along the replay (oh1.py 7a18b61a, L336–377), ending before step k.
  - D6's λ state for G̃: from that shadow, held before batch k (oh1.py L467–474).
- **Candidates** (each built per scored batch b at each state; step d = −η_c·(direction); η_c = min(η̂, ρ̂(u)), and a cap-set step is "cap-set (rough ρ̂)", never "inside R"):
  - **S:** SOAP's own step (published β₁ 0.9, its lr × bias correction c), the reference.
  - **D3:** SOAP's direction u at O4's batch-read scale η*_B = −m·u/(uᵀG_Bu), capped. This is D3's η*_B readout, built on S5-common's batches.
  - **D4-A1:** prior m⁻ (SOAP's m at k−1) plus the pooled g*_I·ν_b, at SOAP's c (D4 arm A1).
  - **D4-A3:** 5W g*_{G̃,c*} at c*, with c* = O4's η* for the batch-mean A2 step read on set D (not on F), held fixed across batches (D4 arm A3).
  - **D6-a:** prior m̂_{k−1} = exp_avg after loop step k−1 ÷ (1 − β₁^{state["step"]}), rotated into Q_k, mixed at g_a; O4 scale, capped.
  - **D6-b:** prior m̂_{k−1} + G̃d_{k−1}, mixed at g_b; O4 scale, capped.
  These reuse D4's and D6's code paths read-only where they exist. D4's and D6's own signed protocols are unchanged.
- **Readout:** per state, batch b and sequence s, Δ₁(d) = −(x_sᵀd + ½dᵀG_sd) on F (one jvp per 32-sequence block; GN with H_ℓ for CE). U_ij = C_jΔ̄₁(d_i) − C_iΔ̄₁(d_j), paired by batch and sequence.
  - SE: E12 (b)'s two-term SE (batch term 7 dof). A pair is settled at |U| > 2 SE (E12 (e) convention: P(|t₇| > 2) = 0.086 per pair under normal units; with 15 pairs per state the union-bound sum is 1.3, so ties and false settles are expected and are reported as such).
  - E12 (d) resolvability is printed per candidate.
  - Cap-set states: U is computed on the per-sequence real-loss decreases as well, and printed beside Δ₁ (DERIV W17).
- **Costs C_i** (F units, FL1 convention, step only; counts from the cited code; S1's exact counts replace them when merged):
  - S: 4.14.
  - D3: 4.14 + 3.0 (one jvp for uᵀG_Bu) = 7.14.
  - D4-A1: 4.14 + 3.0 (per-sequence readings for the pool) = 7.14.
  - D4-A3: 7.14 + 3.0 (O4 jvp) + the 5W weight's G̃⁺ products (≈ 2, count at code audit) ≈ 12.1.
  - D6-a: 4.14 + 3.0 + 3.0 = 10.1.
  - D6-b: 10.1 + 2.5 (G̃d) = 12.6.
  Each is tagged count or [model] and printed.

## Predictions (proposer, fact-based; theory admin's in its note)
- D3 is above S per flop at ≥ 2 of 4 states (55%).
- D4-A3 vs D4-A1: a tie at ≥ 3 of 4 states (60%; DSCOUT, OH1v4 CE tie).
- D6-b vs D6-a: a tie (65%; tm4's |g_a − g_b| < 0.05 on CE).
- At least 1 tie among D3, D4 and D6 per state (70%; DERIV's likely-tie note).

## Cost (of the readout)
- Replay to k = 550: 550 × 4.14 ≈ 2.3e3 F. D6 shadow: 4 states × 200 steps × 5.5 F ≈ 4.4e3 F.
- Per state × batch × candidate: build (≤ 13 F) + ρ̂ k32 on 256 (≈ 106 F, series_flops, OH1 log) + scoring on F (32 blocks × 3 F ≈ 96 F) ≈ 215 F. Times 4 × 8 × 6 = 192 → ≈ 4.1e4 F. Plus D4's oracle readings, 4 × 56 × 3 F ≈ 0.7e3 F.
- Total ≈ 4.9e4 F ≈ 7.4e12 flops.
- Wall: at OH1 v4's 2.9 ms/F on an A100 (3.09 s / 1073.6 F), ≈ 2.5 min of compute; about 10–20 min with replay and I/O (estimate).
- Lane: the login-GPU lane (CHARTER "Login-GPU runs as a class"), coordinator-scheduled; no node. CPU smoke first.

## RUN PLAN
1. CPU smoke (login05, thread-capped): 1 state, 1 batch, 64 F sequences, all 6 candidates. Pass `S5C SMOKE OK`; stop `INVESTIGATE`.
2. `check_repro` (REPRO OK), then `s5c_replay_ce_s5`. Pass `REPLAY OK k=10,20` and `STATE SAVED k=… md5=…`; stop `REPLAY MISMATCH`.
3. `s5c_readout_ce_s5`. Pass `S5C DONE`; stop `INVESTIGATE` (non-finite: classified per E10, L390) or `OVERLAP` (a set not disjoint).

## Lookups
- Theory: DERIV rev 1.9 (S2, S4, S5); ESTIMATORS E9–E12; DESIGN O4, M2; MEMORY_GAIN Thm 3, 5, 5W; BEST_STEP §7, L189, L191.
- Facts: F1c, F20 (preliminary), F21; FL1; the OH1 v4 logs (cost per F). Contracts reused: D3 rev 3.1 (f6142a70), D4 rev 2, D6 rev 4.3 (1f3b9b07).
- Tried before: none at common states. Movement history: new item; stuck loop: no.

## Code-audit items (R-H1, R-H1b)
- Each candidate traced to its contract line and code path. D6's m̂_{k−1} bias exponent uses state["step"]. G̃ is read before batch k. The D4 Σ̂ batches are disjoint from the scored 8.
- Δ₁ is per sequence; U and the E12 (b) two-term SE come from the per-(batch, sequence) table.
- The disjointness of F, set D, the ρ̂ pool and the batches is printed. The cost tags are printed.
