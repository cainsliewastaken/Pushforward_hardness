# S5COMMON (rev 1.4): DERIV's common-protocol readout with no self-scaled candidate (AUTHOR active_admin:am4-proposer (fork), 2026-12-01)
**Why question:** at common CE states, batches and scoring set, which candidate step gives the most one-step loss decrease per flop, when no candidate's O4 scale takes its numerator from the memory that defines its own direction? This ranks one step at these states, not training per flop (§8 L191; DERIV L88). DERIV rev 1.9 (9dafd872) S4/S5.
**Restatement.** Goal: the highest accuracy per flop, no bar (charter §1). This is DERIV's S5 measurement (charter §3 stage 4, L422). The decision reads the real-loss decrease ΔL_F; Δ₁ is DERIV's order-1 prediction [truncation: order 1, kernel at θ], printed beside it. 1 seed, CE only (MSE held, R-H7), single problem: preliminary. RULES_AT 7d8eaea HEAD 094c272 FRAME_DIFF read (CHARTER: restart line, GPU node rule; SWARM_SETUP: wording; none touches this contract's items).
**Parent:** rev 1.2 (5dc5493c, ALL_FOUR_PASS 17770ce). Its replay ran and is scored held (S5COMMON_theory.md L190). Its readout was held before running by the coordinator: D3's η*_B and D6-a/b's self-projection η* sit at the cap (tm5, D3_theory.md and D6_theory.md L607; O4 survey 516ce0dc and addendum e1a28978), so P1–P3 would compare capped candidates.
**Rev 1.4 (2026-12-01):** pins the training-pool md5 at the replay's TF32 setting and adds its stop marker (theory decision, S5COMMON_theory.md L244–L285, commit be34508; code musts S5COMMON_code.md L247–L262, a38ec81; TF32POOL_code.md, 129d33c). Nothing else changes; see CHANGES (rev 1.4).

## Decision (R-H00)
DECISION: DERIV S4's one-step per-flop ranking among D3 and D6's arms at 15% precision
- DERIV's 3 design pairs are D3–D4, D3–D6 and D4–D6. D4's arms use oracle quantities that their step-only cost does not price, so D3–D4 and D4–D6 are [open] for S4 here. D4 is reported only as Δ₁/ΔL_F per arm and the within-D4 contrast A3 − A1.
- The deciding family is pre-registered: P1 = (D3, D6-a), P2 = (D3, D6-b), P3 = (D6-a, D6-b). S (published SOAP at its own scale) is a reference point; pairs against S are yardsticks, not a result about SOAP. All other pairs are a printed record only.
- **When each pair feeds S4 (W-A1):** P3 and the Δ₁-vs-ΔL_F check feed S4 now. P1 and P2 enter S4 only once BESTGAIN reports, re-read under its gain target.
- **Test, once per pair:** for each unit (batch b, sequence s), the per-flop contrast U_ij(b,s) = C_jΔL(d_i)_{b,s} − C_iΔL(d_j)_{b,s}, averaged over the 4 states. Settled in that mean's direction when |mean| > 2.64 SE (E12 (b) two-term SE, 7 dof; Bonferroni over P1–P3, |t₇| > 2.64 for FWER 0.10). The family rate is E12 (e)'s normal-units convention (a property of the rule, not a prediction; W10).
- **Agreement over the shared numerator draw (as D6 rev 4.8):** the independent numerator ḡ_D is one draw per state, shared by D3, D6-a and D6-b and by all batches. Each pair is therefore tested twice, with ḡ from D₁ and from D₂ (the two 512-sequence halves of set D). A pair settles only where both readings settle in the same direction; otherwise it is "unresolved". This adds no constant, keeps FWER ≤ 0.10, and can only withhold a settlement. Per-state values are a record only.
- **Effort: small:** a code delta on the installed readout and one GPU readout on the saved states. No replay. **Stop:** the per-state table (ΔL_F and Δ₁ per candidate and numerator half, with SE and cap-set counts), P1–P3's outcomes, D4's A3 − A1, and S5's predicted-versus-measured differences.

## Needed? (R-H0)
- **R-H0a: PARTLY_ANSWERED.** Given: the pair criterion (DERIV S4); O4 exact for Φ₁ needs an independent ḡ·u (D3_theory.md L426, L478: a self-built numerator overshoots); E12 (b), (c); MEMORY_GAIN Thm 3/5/5W and §11. Not given: the measured decreases at common states at an independent scale.
- **R-H0b: NOT_MEASURED** at common states. D3 ran (scored D3_theory.md; its own protocol, 1 batch): η*_D/s_A 0.76–1.23 at resolvable states (km3 fact). D6's TEST (held/D6/test_etaD, SCORED held): at η_D every D6 arm lowers L_F, capped 0/32, on 4 CPU-stream batches with no SE. Neither gives per-flop pairs on common batches, so this re-measures nothing.
- **R-H0c: NOT_DONE_BEFORE.** Rev 1.2's readout never ran. A1 stage 3 (F20) used stand-in corners.
- **So the task is:** a measurement of what the theory leaves open, on states already saved.

## Protocol (fixed before any reading)
- **States: reused, not replayed.** $SCRATCH/hn_logs/bso_S5C/s5c_ce_s5/states/, read by md5: k=150 5cdec3c8e22cdb2cd93a933d38d86dd5, k=300 ce8098602bb46a914919a7dd4d81d90f, k=500 e5fc3049803e01c81a104c6176cd5674, k=550 2458422d398713503f5bdca2caeb74a1 (replay.log L18–26; STATE MATCHES F20 at k=150 and 500, max rel 0.00e+00; S5C REPLAY OK, provenance_replay.txt L74; SCORED held, S5COMMON_theory.md L190; done.txt L194). The D6 shadow (g_a, g_b, λ) is read from the saved states.
- **Scored:** B = 8 batches (seeds 41000–41007) crossed with F (1024 sequences, seed 31021), as rev 1.2.
- **Set D (1024, seed 31001)** as rev 1.2, now also the numerator set, split D₁ = its first 512, D₂ = its last 512 (index order of the seed-31001 draw on the readout's generator; printed). Disjoint from F, the scored batches, D4's Σ̂ batches 41008–41063, the training pool (555) and the held-out set; overlap print as rev 1.2.
- **Candidates,** built per scored batch at each state; each candidate's direction is unchanged from rev 1.2, and only the scale's numerator changes:
  - **S:** uncapped, SOAP's own scale.
  - **D3:** SOAP's direction u at η_D3 = −ḡ_{Dh}·u/(uᵀG_B u), h ∈ {1, 2} (D3's η*_D numerator with the step's batch denominator, as η*_B's), capped at k32 on the batch (106.3 F; D3 rev 3.6, F21).
  - **D4-A1, D4-A3:** as rev 1.2 (oracle; not ranked).
  - **D6-a, D6-b:** D6's step rule on SOAP's memory (priors m̂_{k−1} and m̂_{k−1} + G̃d_{k−1}, gains g_a, g_b from the saved ppool shadow), scaled by O4 with numerator ḡ_{Dh}·u in place of the self-projection ⟨mix, u⟩ (bench/d6_onestep.py L489–492), as D6 rev 4.8; capped at k24 (72.0 F).
  - No 256-pool ρ̂ is computed: that dropped check rests on F21's CE row (own caps within factor 2 at all 40 CE points); an MSE extension would need it back (F21 MSE GN direction, out 12/20).
  - Any step still at its cap is labelled "cap-set (estimate; may have left R)", never "inside R" (E10, L390), with cap-set counts printed per candidate, state and half. W8: at cap-set states a D3–D6 difference includes the two cap orders (k32 vs k24; 24→32 spread up to 12.5% at edge points, ACCOUNTS (7)).
- **Conditional label:** D6 readings and P1–P3 are "conditional on the ppool gain: open BESTGAIN" (T6BIAS has ended: CE estimator bias negative and small, T6BIAS result rev 1.2, so it no longer conditions). The coordinator's labels for rev 1.2, "conditional on D6's scale result" and "η*_B overshoots per D3", are resolved by this revision: no candidate is self-scaled.
- **Readout:** ΔL_F(d) = L_s(θ) − L_s(θ + d) (decision); Δ₁(d) = −(x_sᵀd + ½dᵀG_sd) beside it; U_ij paired by batch and sequence, E12 (b) SE; E12 (d) resolvability printed. Non-finite values stop the run (INVESTIGATE, exit 8); none is rewritten.
- **TF32 flags (rev 1.4):** readout sets and measurements at TF32 off (KG2); the training-pool and shadow hashes of the overlap check at the replay's setting (TF32 on: cuda.matmul and cudnn allow_tf32 True, float32_matmul_precision 'high'), pool md5 718b0b1ba5c9ac500396aa6699f3d693 asserted. The pin is the md5 of pool[0] of `bso.make_pool(600)` as `gpu_replay_test.py` L33 computes it (D1 diagnostic, `$SCRATCH/hn_logs/held/D1/diag_replay/gpu_replay_2026-12-01.log` L6, TF32 True); the pool depends only on seed, K, batch size, loss and the flag (bso.py L64–L67), and this run's seed 5, K = 600, B = 32 and CE equal the diagnostic's. On GPU any other value prints a column-0 line `POOL MD5 MISMATCH: got <md5> want 718b0b1ba5c9ac500396aa6699f3d693 INVESTIGATE` and exits 8, before the overlap check is read and before any reading; on the CPU smoke the pin is not checkable (different stream) and the line reads `POOL MD5 NOT CHECKED (cpu)`, with no stop. Whether the TF32-on pool overlaps the read sets is first checked on the GPU at the first run after the code fix. No recorded S5COMMON result used the wrong pool: no overlap check was ever computed (S5COMMON_theory.md L265–L269).
- **C_i** (F units, FL1, each a count fixed at code audit): S 4.14; D3 4.14 + 3.0 + 106.3 + c_num; D6-a 10.1 + 72.0 + c_num; D6-b 12.6 + 72.0 + c_num; D4 arms as rev 1.2, not ranked. c_num is the cost of the 512-sequence numerator gradient per step, counted at code audit; it is the same for D3, D6-a and D6-b and is a stand-in for a design's fresh-sequence numerator.

## Predictions (theory admin's in its note; proposer's, facts-based)
- (i) P3 (D6-a vs D6-b) unresolved: 70% (D6 TEST: transport +3%/+15% of dec_a at k=150, ~1% at k=500, 4 batches, no SE).
- (ii) P1 and P2: at least one unresolved under the agreement rule: 65%.
- (iii) D4-A3 vs A1 unresolved at ≥ 3 of 4 states: 60%.
- (iv) At most 1 of the 3 independent-scale candidates cap-set on ≥ 2 of 8 batches at any state: 70% (D6 TEST capped 0/32; D3 η*_D/s_A 0.76–1.23).

## Cost
- Per state × batch: builds incl. caps ≈ 304 F + c_num terms, plus scoring 9 readings (S, D4 × 2, and D3, D6-a, D6-b × 2 halves) × (Δ₁ 96 + ΔL_F 32) = 1152 F, ≈ 1460 F. × 32 = 4.7e4 F. Plus ḡ_{D1}, ḡ_{D2} (≈ 1e2 F per state) and D4's Σ̂ (0.7e3). Total ≈ 4.8e4 F ≈ 7.2e12 flops. No replay (done, 489 s).
- Wall ≈ 2.3 min of compute at 2.9 ms/F (OH1v4MSE_theory.md L116); 8–12 min with I/O (estimate). One GPU on the swarm's GPU node (CHARTER GPU node rule), coordinator-scheduled.

## RUN PLAN
0. Precondition: S5COMMON code delta (code_r15: numerator replacement for D3 and D6-a/b, half-D split, agreement printing, states read by md5, no replay step) code-audited by cam, R-H1b by tm5, installed; wrapper sources bench/wrap_common.sh.
   Rev 1.4: also S5COMMON code_r17 (TF32POOL fix: pool and shadow draws at the replay's TF32 setting, pool md5 asserted as above; S5COMMON_code.md musts 1–4) code-audited by cam, R-H1b by tm5, installed.
1. CPU wrapper smoke on login05 (quick CPU job): 1 state, 1 batch, 64 F sequences, all candidates, both halves. Pass `S5C SMOKE OK`; stop `INVESTIGATE`, `NONFINITE`.
2. `check_repro` (REPRO OK), then `s5c_readout13_ce_s5`. Pass `S5C DONE`, `S5C OK`; stop `STATE MD5 MISMATCH`, `POOL MD5 MISMATCH ... INVESTIGATE` (exit 8), `INVESTIGATE` (exit 8), `NONFINITE`, `OVERLAP`, `PROVENANCE CHANGED`.

## Lookups
- Theory: DERIV rev 1.9; ESTIMATORS E9–E12; DESIGN O4, M2; MEMORY_GAIN Thm 3/5/5W, §11; BEST_STEP §7, L189, L191.
- Facts and results: F1c, F6, F20, F21, FL1; D3 run (D3_theory.md SCORED; km3 D3 fact); D6 rev 4.6 run and the D6 TEST (D6_theory.md L598–625); s5c_replay_ce_s5 (S5COMMON_theory.md L190).
- Contracts: D3 rev 3.6, D4 rev 2.2, D6 rev 4.8; O4 survey + addendum. Tried before: A1 stage 3/F20; rev 1.2's readout (not run). Movement history: active since 11-30; stuck loop: no.

## CHANGES (rev 1.3)
1. STRUCTURAL (tm5 via coordinator; O4 survey): D3 and D6-a/b take the independent numerator ḡ_D (set D 31001) instead of the step's own memory; directions and denominators unchanged. Areas: theory, active.
2. STRUCTURAL: the shared ḡ_D draw is handled as D6 rev 4.8: each pair is tested with ḡ from D₁ and D₂, and settles only where both agree. Areas: theory, active.
3. STRUCTURAL: no replay; the saved states are read by md5 (cited above). C_i adds c_num for the three independent-scale candidates. Cost restated ≈ 4.8e4 F ≈ 7.2e12 flops, 8–12 min. Areas: knowledge, active, closed (repeat check: the replay is reused, not rerun).
4. STRUCTURAL: predictions restated for the new scale; (iv) of rev 1.2 (family rate) moved out of the prediction list (tm5 W10). Area: theory.
5. STRUCTURAL: the conditional label drops T6BIAS (ended) and keeps BESTGAIN; the coordinator's two rev 1.2 labels are resolved by item 1. Areas: theory, knowledge.
6. WORDING: W-A1 (when P1/P2 vs P3 feed S4); tm5 W8 (cap-order effect, cap-set counts per candidate), W9 (frame stamp updated), W10 (above); km3 W1 (the dropped 256-pool check rests on F21's CE row, all 40 CE points within factor 2; an MSE extension would need it back, F21 MSE GN direction out 12/20); Why question rewritten for the numerator.

## CHANGES (rev 1.4)
1. WORDING (theory row: tm5's classification, S5COMMON_theory.md L276, "restores the object the contract already names"): the TF32 flags bullet. The overlap check's object is unchanged (rev 1.3 L24: D "Disjoint from ... the training pool"; L33 OVERLAP stop); the bullet names the stream that object is (the pool that trained the states, TF32 on) and pins its md5, a number restated from its source (D1 diagnostic log L6). Areas: theory (carries, tm5), code (code_r17, cam).
2. WORDING: RUN PLAN step 2 gains the stop marker `POOL MD5 MISMATCH ... INVESTIGATE` (exit 8), the existing INVESTIGATE class; step 0 names code_r17. Area: code (cam's code_r17 must match the marker text).
3. No change to the question, candidates, sets, seeds, test, predictions, cost or RUN line; readout sets and measurements stay TF32 off as in rev 1.3.
