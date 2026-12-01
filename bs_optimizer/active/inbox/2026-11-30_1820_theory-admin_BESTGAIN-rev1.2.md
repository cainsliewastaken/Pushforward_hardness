# BESTGAIN rev 1.2 — the per-step best memory gain for the step the design actually takes (theory admin as proposer, theory_admin:tm5, 2026-11-30)
Status: rev 1.2 of `2026-11-30_1811_theory-admin_BESTGAIN-rev1.1.md` (md5 b417f2ee…), answering the rev 1.1 round in one batch: BESTGAIN_active.md (cbf1ad2), BESTGAIN_knowledge.md (6b90284), BESTGAIN_closed.md, BESTGAIN_theory.md (proposer-side, 085d8d7). Theory row: tmB (author is tm5; charter §9).

**Why question.** Why does a gain derived from the theory (OH1 v4's ppool) lose to a fixed gain 0.1 at the same step — early on MSE (one-step, k=60/100) and early on CE (k=100 +0.0352, SE 0.0097, 3/3 seeds) — while it wins late on MSE (one-step k=300/500), and which gain is the per-step best for the step the design actually takes, with its own scale and cap?

**Restatement.** Goal: highest accuracy per flop (charter §1). Reference: the batch best step (BEST_STEP §7, Th 9–10). Stage: charter §3 stage 4, memory direction; main theory line (PERFLOP stage 2).

## Decision (R-H00)
- Next decision: which gain target and estimator the memory design (D4, D6, DERIV S2) uses on SOAP's step. Options: (a) the c(g)+cap target g†_step below, with a named estimator; (b) a corrected form if Stage T or M1 shows an approximation dominating; (c) a fixed gain until one is derived (interim, preliminary; OH5 stays on hold). BG2 at fixed c is **not** an option on its own: it is a check (msegap_B: wrong sign at k=100, 300; MSEgap_theory.md L863).
- Decision-bearing object: J̄_t(g) at the design's own step d(g) = c(g)·u(g), c(g) = min(η*(u(g)), 0.999·ρ̂₃₂(u(g))) (cap estimate: root test at order 32 on the 1024 pool, as MSEgap B; cap-set where η* ≥ cap).
- Precision: g†_step to ±0.05 per state (or "unresolved"); the sign of J̄(ĝ_k) − J̄(0.1) at 2 SE per state.
- Expected effort: medium — one derivation fork, a CPU sign test (< 20 min), and three gated login-GPU labels each ≤ 1 h (≈ 30 min in all), because the saved states lack m⁻ and G's action (K1, K3).
- Stop condition: Stage T's four-state sign table; at each M1 state g†_step (or "unresolved"), the fixed-c vertex beside it, and each approximation of the 5W proxy cleared or named as the cause, to ±0.05.

## Target theorem (to be proved; Stage D)
Setting: step t, one tensor block; m(g) = m⁻ + gν, g a scalar predictable from 𝓘_{t−1}; u(g) = −G̃⁺m(g), G̃ SOAP's operator; d(g) = c(g)·u(g); J̄_t(g) = E[J(θ_t + d(g)) | 𝓘_{t−1}] (Th 9).
- **BG1 [exact, by definition]:** if a predictable g†_step ∈ argmin J̄_t exists, J̄_t(g†_step) ≤ J̄_t(g₀) for every fixed g₀ at every step — in conditional expectation per step only, not the realised loss (Th 10; §8 L191).
- **BG2 [exact under: order 1 (Φ₁), R dropped, kernel at θ_t, c fixed and predictable, x ∈ range(G)] — a corollary of MEMORY_GAIN 5W §10.3(b),(c):** g† = tr(ΠG̃⁺P)/(c·tr(G̃⁺GG̃⁺S)), J̄(ĝ) − J̄(g†) = ½c²tr(G̃⁺GG̃⁺S)(ĝ − g†)². Used only as the fixed-c check.
- **BG4 [to derive; main line]:** g†_step with c = c(g): (a) uncapped, c = η*(u(g)) (Φ₁ becomes −½(ḡ·u(g))²/u(g)ᵀGu(g), a ratio of quadratics in g); (b) cap-set, c = 0.999·ρ̂₃₂(u(g)) (edge of R, E10; one-dimensional Th 8 form); the kink where η* = cap; (c) real loss inside R (O5). W-weighting is a labelled design choice (owner "yes"); a per-direction gain is a per-mode trust level → OWNER QUESTION (L23). Moments only (L23).
- **BG3 [open → derive]:** bias of the plug-in ĝ = Σ(ν²−ς̂²)/λ̂ ÷ Σν²/λ̂ (Th 3(ii) with noisy weights).

**Readings (facts, preliminary, 1 seed):** msegap_B_s5 is SCORED (MSEgap_theory.md L858–861, commit 8fa7556; RUNS.md msegap_B_s5_try3): one-step paired u_c − u1 on the 1024 pool, negative = fixed-gain step decreases more: k=60 −1.0626 (SE 0.027), k=100 −1.8044 (0.013), k=300 +0.0156 (0.0017), k=500 +0.0093 (0.0011); ρ̂₃₂(u_c)/ρ̂₃₂(u1) = 2.4/3.8/3.5/1.9, η*(u_c)/η*(u1) = 4.2/10.3/2.2/0.18 (L856, L863). Gaincheck at MSE k=300: g*_{G̃,c} 0.225 [estimate] vs ppool 0.468 (RESULT.md e0406457…); T1 0.225 ± 0.005 and single-reading λ̂ floor 0.226–0.239 (t12feas_out.txt md5 41676325…, L3; also k=60/100 there). **Hypothesis (facts-based, §8 L191):** the end/floor gaps (OH1 v4 MSE +7.36/+6.69, s5/s6) point the same way; they are not evidence about a one-state g†.

## Per-step causes, in order (CHARTER 6c6bc7d)
1. Target: Th 5's tr P/tr S (ppool) vs the step's own g†_step — scale and cap of u(g) included (msegap_B mechanism).
2. Estimator of the target (T1, M1).
3. Readout: T6BIAS's early readout separates the estimator's own early bias at k ≤ 100 (input).
4. Code: oh1.py ppool L336–385 (OH1 v4 code audit).

## Method
**Stage D** (derivation; one fork; to theory/inbox, checked by a separate theory instance before merge): BG2 proof (fixed-c check); BG4 (a)–(c) exact where possible, else [truncation]/[open]; BG3.
**Stage T** (CPU, login05, thread-capped, read-only; before M1). Inputs: `bso_MSEgap_B/mse_s5_gapB_states/` state_k60.pt 8ae28255…, state_k100.pt 6526b2ff…, state_k300.pt e6b5a969…, state_k500.pt e67f6e93…, pools.pt bc874b96… (RUNS row exists). Each holds θ, u1, uc, basis, η, η*, ρ̂₂₄/₃₂(u1), 32 batch sequences; ρ̂₃₂(u_c) from mse_s5_gapB_onestep.log.
- **T0 (sign test):** at each k, for u ∈ {u1, uc}: ḡ·u and uᵀGu on the 1024 pool (jvp), then the order-1 decrease under three candidate targets: C1 BG2 fixed c (the logged c of u1 for both); C2 c(g) = η*(u); C3 c(g) = min(η*(u), 0.999·ρ̂₃₂(u)). A candidate passes if its sign of ΔΦ₁(uc) − ΔΦ₁(u1) matches the measured sign at all four states. Caveat: uc comes from the shadow's own memory history, so the pair differs in m⁻ as well as g; T0 tests targets on the pair as run, not at shared m⁻ (M1 does that).
  - Outcomes: C3 passes, C1 fails → M1 decides on the c(g)+cap grid as below (expected). C3 fails at some k → order 1 is not enough there; M1 reads the real-loss c(g) grid only, Stage D adds order k (O5) before any order-1 target is adopted. C1 passes → contradicts the scoring; INVESTIGATE before M1.
- **T1** (ν/ς̂² part only; λ̂-noise term skipped, its SE not saved; the direction bootstrap's SE is a lower bound, shared batch): done at k=300 (0.225 ± 0.005); repeat at k=60/100/500. T2 (λ̂ history/noise) is not computable here; its data are in M1's saves.
**Stage M1** (unconditional; gated login GPU through runq, `bench/check_repro.sh` REPRO OK first; the emptiest login GPU at launch, CHARTER L423; signed runs ≤ 1 h each, CHARTER L415). Saves at each listed k (read-only hooks): θ, **m⁻ (the design's prior memory used at step k, signed, per tensor, in SOAP's basis, as oh1.py forms it) and the step's own signed ν_k**, SOAP's v̂, Q_L/Q_R, λ̂ and its history over the T* window, per-direction ν², ς̂² over the T* window, η, η*, ρ̂₃₂, cap flag; diag(QᵀGQ) per tensor by sampled-output backward (32 probes); md5 of each saved file printed.
- **bestgain_replay_mse** (M1a): OH1 v4 MSE arm 1 (ppool), seed 5, steps 0 → 300, saves at k ∈ {100, 300}. This re-runs the trajectory msegap_B_s5 already replayed to k=500 (REPLAY OK, RUNS msegap_B_s5_try3) only for the extra saves. Pass marker `REPLAY OK`: held-out values at every logged k ≤ 300 equal mse_s5_a1.json (bso_OH1_v4_mse/) to the msegap_B tolerance, and ρ̂/η*/η equal the logged values at k=100, 300.
- **bestgain_replay_ce** (M1b): OH1 v4 CE arm 1, seed 5, steps 0 → 300, saves at k ∈ {60, 100, 300}; arm 2, seed 5, steps 0 → 100, saves at k ∈ {60, 100}. Pass marker `REPLAY OK` vs ce_s5_a1.json / ce_s5_a2.json (bso_OH1_v4_ce/). The CE late control (k=300) is on OH1 v4's trajectory, saved here; it does not wait on D4 (D4 has not run: RUNS has only d4_smoke_cpu). When D4's A0/A3 cells exist they are cited beside it, as a cross-check only.
- **bestgain_grid** (M1c): at each of the 5 states (MSE k=100, 300; CE k=60, 100, 300), with ν_b = ĝ_b − m⁻ formed from the saved m⁻ for each fresh batch b ∈ 41000–41007, J̄(g) on F (2048 sequences, seed 31021) for g ∈ {0, 0.05, 0.1, 0.15, 0.225, 0.3, 0.47, 0.7, 1} plus the state's own ĝ_k: (i) **at c(g)** (decision-bearing; ρ̂₃₂(u(g)) recomputed per g on the 1024 pool); (ii) at the state's logged fixed c (BG2's check). Cap-set evaluations labelled; their decreases are measured, not order-1 (PERFLOP L30). F seed 31021 and batches 41000–41007 are also S5COMMON's; here they are disjoint from every estimation set of this task (the replays' training batches, the 32 probes, the T* windows, the 1024 ρ̂ pool). Pass marker `GRID OK`; stop markers INVESTIGATE, non-finite.
- **g†_step estimator (i):** the grid argmin of J̄(c(g)) and the set of grid points whose paired contrast with it is within 2 SE (E12 (b) crossed SE, 7 dof); reported as an interval; "unresolved" if it spans more than 0.1. No quadratic fit on (i) (ratio of quadratics, kink at the cap). Sign readout: J̄(ĝ_k) − J̄(0.1) on (i) at 2 SE.
- **Fixed-c check (ii):** quadratic fit of the paired contrasts J̄(g) − J̄(0.1), E12 (b) SE carried to the vertex, model error = fit residual RMS, stated; "unresolved" if SE > 0.05. BG2's g† recomputed with diag(QᵀGQ) and windowed moments; agreement if |difference| ≤ 0.05 + 2 SE.
- **Re-scoring note:** the grid's (0.1, ppool) pair at MSE k=100, 300 re-scores msegap_B_s5's contrast at the same states; it can differ because here both gains share m⁻ (msegap_B's shadow had its own memory), F is 2048 sequences over 8 batches (msegap_B: 1024 pool, 1 batch), and the scale is c(g) per g.
- **Settle items (R12):** (1) diag(QᵀGQ); (2) T*-window ν², ς̂²; (3) states/seeds as above, seed 5. A further seed (s6) is proposed as a new RUN label, not in this plan, if the two MSE states disagree in the sign of |ĝ_k − g†_step| − |0.1 − g†_step|, or if (i) and (ii) argmins at a state differ by more than 0.1.

## Predictions (proposer; [fact-based] where marked)
- Stage D: BG2 proved as stated 95%; BG4(a) closed form at order 1 80%; BG4(b) cap-set not in closed form 80%.
- T0: C1 reproduces all four signs 10%; C2 30%; C3 50% [fact-based: msegap_B ratios].
- T1 at k=60/100/500 moves each plug-in by < 0.01: 85%.
- M1 (i) g†_step: MSE k=100 ≤ 0.15 (65%); MSE k=300 ≥ 0.2 (55%); resolved (interval ≤ 0.1) at each MSE state 60%. Sign J̄(ĝ_k) − J̄(0.1) on (i): MSE k=100 > 0 (fixed better) 75%; MSE k=300 < 0 (ĝ better) 65% [fact-based: msegap_B]. **Restated from rev 1.1 L41** (its "J̄(0.468) − J̄(0.1) > 0 at k=300, 75%" was for the fixed-c object and runs against msegap_B's +0.0156 on the c(g)+cap step).
- M1 (ii) fixed-c vertex at MSE k=300 in [0.05, 0.25]: 55%; BG2 with true G and windowed moments within 0.05 + 2 SE of it: 45%.
- CE k=60, 100: |ĝ_k − g†_step| > |0.1 − g†_step| 65% [fact-based: OHCE k=100]; CE k=300: both within the interval 55%.

## Cost and lane
Stage D: one fork. Stage T: CPU < 20 min (4 states × 2 directions × jvp on 1024 sequences), no allocation. M1 (flops at the logged per-step costs, diagnostics included): M1a 300 × 1085.3 F (mse_s5_gapB.log L15) ≈ 3.26e5 F ≈ 4.9e13 flops, wall 300 × 3.09 s ≈ 16 min (3.09 s/step: OH1v4MSE_theory.md T6 lines L115–116, oh1v4mse_T6_a2/a3); M1b 300 × 253.4 + 100 × 248.9 ≈ 1.01e5 F ≈ 1.5e13 flops, wall ≈ 0.7 s/step (OH1v4_theory.md L214) ≈ 5 min; M1c 5 states × 2 rules × 10 g × 8 batches × 72 F ≈ 5.8e4 F, plus ρ̂₃₂ per g (≈ 34 F × 10 × 5) and diag G (≈ 3e2 F) ≈ 6.0e4 F ≈ 9.1e12 flops, ≈ 5 min. Total ≈ 4.86e5 F ≈ 7.3e13 flops, ≈ 30 min plus check_repro; each label ≤ 1 h; one login GPU through runq and the gate; signed login-GPU runs ≤ 1 h need no per-run yes (CHARTER L415), the coordinator tells the owner one line.

## Needed? (R-H0)
- R-H0a: PARTLY_ANSWERED. Given: 5W §10.3(a)–(b), Th 5, Lemma 0(ii), Th 3; DESIGN M3, O3, O4, O5; ESTIMATORS E10–E12; PERFLOP stage 1 L30, L162–164. Not given: the c(g)+cap target BG4 (the leading open item, MSEgap_theory.md L871), §10.3(c), BG3, which approximation moves the proxy.
- R-H0b: PARTLY_MEASURED. OH1 v4 MSE paired (OH1v4MSE_theory.md L130–131); OHCE k=100 (OHCE_theory.md L195–196); msegap_B_s5 (scored, above); gaincheck and t12feas (preliminary readings). Not measured: J̄(g) on a grid at a fixed state with shared m⁻; G's action in SOAP's basis; any CE per-direction state.
- R-H0c: OH1 on hold; OH5 on hold (its settle step bears on M1 and BG2); MSEgap — BESTGAIN is its theory follow-up; D4 — not a dependency (its cells only cross-check). NOT_DONE_BEFORE.

## Lookups
- Theory: as R-H0a; BEST_STEP Th 9, 10, §8 L189, L191, L23. New mathematics: BG4 (a)–(c), BG3 → theory/inbox at Stage D.
- Facts: as R-H0b; 1–2 seeds, preliminary. Tried before: OH1 v4 (ppool), MSEgap A/B, OHCE, T6BIAS (bias readout), D4 rev 2.2 (5W gain one-step, CE). **Different:** the target is the per-step expected objective of the design's own step, with its scale c(g) and cap inside it; each approximation is isolated; the gain is varied at shared m⁻. Movement history: new item; stuck loop: no.

## Labels
Seed 5, MSE 2 states + CE 3 states: preliminary. Order-1 results [truncation: order 1, R dropped, kernel at θ]; cap-set results [open] unless BG4(b) is derived. "Fixed gain until one is derived" is interim.

## CHANGES (rev 1.1 → 1.2)
1. STRUCTURAL (active S-B1; theory-proposer S3): the decision reads g†_step on the c(g) = min(η*, 0.999·ρ̂₃₂) grid at the design's own step; estimator = grid argmin with a 2-SE contrast interval (no quadratic fit across the kink); fixed-c grid kept only as BG2's check; "BG2's target" removed as an option; BG4 added as the main derivation.
2. STRUCTURAL (active S-B2; theory-proposer S3): Stage T0 sign test at the four saved MSEgap-B states (k=60/100/300/500) with candidates C1–C3, run before M1; each outcome's consequence stated; msegap_B cited as scored (8fa7556), "pending" dropped.
3. STRUCTURAL (knowledge K3 = closed S2): M1 saves m⁻ and the step's signed ν_k; per-batch ν_b formed from m⁻ at grid time.
4. STRUCTURAL (closed S1; theory-proposer S4): CE late control saved in M1b on OH1 v4's trajectory (k=300); no dependency on D4; D4's cells only a later cross-check.
5. STRUCTURAL (closed note on L41; theory row R-H8): predictions re-derived for the c(g) object; rev 1.1 L41 restated; T0, T1 (k=60/100/500) and Stage D predictions revised; CE late prediction restated.
6. STRUCTURAL (active W-B1): M1 split into RUN labels bestgain_replay_mse, bestgain_replay_ce, bestgain_grid, each ≤ 1 h, with pass/stop markers.
7. WORDING (active W-B2; F-C1(b)): Lookups "Different:" clause restored and extended.
8. WORDING (active W-B3): cap estimate named (0.999·ρ̂₃₂ on the 1024 pool).
9. WORDING (active W-B4): CHARTER cites L415 (login-GPU class), L423 (where code runs).
10. WORDING (active W-B5; closed W7; knowledge W5): replay-match markers (REPLAY OK vs mse_s5_a1.json, ce_s5_a1/a2.json); saved files' md5s printed.
11. WORDING (active W3 rev 1): reuse of F seed 31021 and batches 41000–41007 with S5COMMON stated; disjointness restated.
12. WORDING (active F-C1(a)): the revised predictions are listed here (item 5) as STRUCTURAL.
13. WORDING (knowledge W1, W2): msegap_B RUNS row and SCORED lines cited; t12feas_out.txt (md5 41676325…) cited.
14. WORDING (knowledge W3, W4): s/step sources cited (OH1v4MSE_theory.md L115–116; OH1v4_theory.md L214); cost recomputed (≈ 7.3e13 flops incl. the CE k=300 save; ≈ 30 min).
15. WORDING (knowledge W6): D4's cells do not exist yet (stated in M1b).
16. WORDING (closed W5): OH5's "different question" removed; its settle step bears on M1/BG2.
17. WORDING (closed W8): M1a cites msegap_B_s5's replay and why it is repeated.
18. WORDING (closed W9): re-scoring note on the (0.1, ppool) pair and why it can differ.
19. WORDING (theory-proposer W5): end/floor gaps labelled facts-based (§8 L191).
20. WORDING (theory-proposer W6): s6 also proposed if (i) and (ii) argmins differ by > 0.1.
21. WORDING (theory-proposer W7): CE late control now on OH1 v4's trajectory (not SOAP's), per item 4.
