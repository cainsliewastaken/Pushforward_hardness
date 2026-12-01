# BESTGAIN rev 1.1 — the per-step best memory gain for the actual step (theory admin as proposer, theory_admin:tm5, 2026-11-30)
Status: rev 1.1 of `2026-11-30_1804_theory-admin_BESTGAIN-rev1.md` (md5 1c1b2e4c…), answering the rev 1 round (BESTGAIN_theory/active/knowledge/closed.md) and km3's R12/R13 (`2026-11-30_1806_active-admin_answer-R12-R13.md`). Derivation first; CPU readouts from saved data; one gated login-GPU measurement M1 (unconditional).

**Why question.** Why does a gain derived from the theory (OH1 v4's ppool) lose to a fixed gain 0.1 at the same step — on MSE (paired end/floor +7.36/+6.69, s5/s6) and early on CE (k=100 +0.0352, SE 0.0097, 3/3 seeds) — and what gain is the per-step best for the step the design actually takes?

**Restatement.** Goal: highest accuracy per flop (charter §1). Reference: the batch best step (BEST_STEP §7, Th 9–10). Stage: charter §3 stage 4, memory direction; main theory line (PERFLOP stage 2).

## Decision (R-H00)
- Next decision: which gain target and estimator the memory design (D4, D6, DERIV S2) uses on SOAP's step — BG2's target with a named estimator, a corrected form, or a fixed gain until one is derived (that last is interim, preliminary; OH5 stays on hold).
- Precision: g† to ±0.05 per state read; the sign of J̄(ĝ) − J̄(0.1) per state at 2 SE.
- Expected effort: medium — one derivation (exact at order 1; (a)–(c) as stated extensions), CPU readouts (< 15 min), and one gated login-GPU measurement of ~0.9 h (below), because saved data cannot give G's action, windowed moments or any CE per-direction state (K1).
- Stop condition: BG1–BG3 proved or their failure point stated; at each M1 state, g† measured (or "unresolved") and each approximation in the gaincheck proxy either cleared or measured as the cause, to ±0.05.

## Target theorem (to be proved)
Setting: step t, one tensor block; memory m(g) = m⁻ + gν, g a scalar predictable from 𝓘_{t−1}; u(g) = −G̃⁺m(g), G̃ SOAP's operator; d(g) = c·u(g); J̄_t(g) = E[J(θ_t + d(g)) | 𝓘_{t−1}] (Th 9).
- **BG1 [exact, by definition]:** if a predictable g† ∈ argmin J̄_t exists, J̄_t(g†) ≤ J̄_t(g₀) for every fixed g₀ at every step — in conditional expectation per step only, not the realised loss (Th 10; §8 L191).
- **BG2 [exact under: order 1 (Φ₁), R dropped, kernel at θ_t, c predictable, x ∈ range(G)] — a corollary of MEMORY_GAIN 5W §10.3(b),(c):** g† = tr(ΠG̃⁺P)/(c·tr(G̃⁺GG̃⁺S)); J̄(ĝ) − J̄(g†) = ½c²tr(G̃⁺GG̃⁺S)(ĝ − g†)², so **ĝ beats g₀ at step t iff |ĝ − g†| < |g₀ − g†|**. To derive: (a) c = O4's η*(m(g)) (J̄ not quadratic; first order in the estimation error, 5W 3(c)); (b) cap-set steps, c = ρ̂(u(g)) (edge of R, E10; one-dimensional Th 8 form); (c) order k / real loss inside R (O5). A W-weighted gain is a labelled design choice (owner "yes" 2026-11-30); a per-direction gain would be a per-mode trust level → OWNER QUESTION (L23). Moments only (L23).
- **BG3 [open → derive]:** bias of the plug-in ĝ = Σ(ν²−ς̂²)/λ̂ ÷ Σν²/λ̂ and its first-order correction (as Th 3(ii) with noisy weights 1/λ̂).

**Hypothesis, not evidence (facts-based, §8 L191):** the run's outcome (fixed 0.1 ahead on MSE by ~3× end/floor) suggests g† nearer 0.1 than the proxy 0.225. Per-step readings so far (preliminary, 1 seed): gaincheck k=300 g*_{G̃,c} 0.225 [estimate] vs ppool 0.468 (gaincheck.py b7893d00…, RESULT.md e0406457…); msegap_B_s5 one-step paired u_c − u1 on the 1024 pool (negative = fixed-gain step decreases more): k=60 −1.0626 (SE 0.027), k=100 −1.8044 (0.013), k=300 +0.0156 (0.0017), k=500 +0.0093 (0.0011) (summary_gap_s5.txt; **reading pending its SCORED line and RUNS row**).

## Per-step causes, in order (CHARTER 6c6bc7d)
1. Target: Th 5's tr P/tr S (ppool) vs BG2's g† — about half at MSE k=300 (0.468 → 0.225) [estimate].
2. Estimator of g†: which approximation of the proxy accounts for the rest (T1, M1).
3. Readout: BESTGAIN reads T6BIAS's early readout (the estimator's own early bias, jackknife same-window reference) as the input that separates estimator bias from the target at k ≤ 100 (T6BIAS's decision has this reader). 4. Code: oh1.py ppool L336–385 (OH1 v4 code audit).

## Method
**Stage D** (derivation; theory_admin fork; to theory/inbox, checked by a separate fork before merge): BG2 with proof; (a)–(c) exact where possible, else [truncation]/[open]; BG3.
**Stage T** (CPU, login05, thread-capped, read-only). Inputs: MSEgap arm B states k = 60/100/300 (`bso_MSEgap_B/mse_s5_gapB_states/`: state_k60.pt 8ae28255…, state_k100.pt 6526b2ff…, state_k300.pt e6b5a969…, pools.pt bc874b96…), read only after msegap_B_s5's RUNS row exists. The states hold one step's nu, sig2q, lam, θ, u1, uc and 32 batch sequences — no SOAP v, λ̂ history or SE, basis Q, T*-window moments, no CE per-direction state (K1).
- **T1** (computable): bootstrap over directions of the one-step plug-in + BG3's first-order correction for the ν/ς̂² part; the λ̂-noise term is skipped (λ̂'s SE not saved). A direction bootstrap cannot see the shared-batch noise; its SE is a lower bound. Already done at k=300 (preliminary): 0.225 ± 0.005.
- **Single-reading λ̂ floor** (done, preliminary, recorded): flooring the one saved λ̂ moves the proxy to 0.226–0.239 (upward, not toward 0.1). **T2 as written (λ̂ history/noise, shadow vs SOAP's v) is dropped from Stage T** — not computable from saved data; its data are saved in M1's replay below.
**Stage M1** (unconditional; gated login GPU through runq; `bench/check_repro.sh` REPRO OK first).
- **Replay (named, K2/R12/R13):** (i) MSE: OH1 v4 arm 1 (ppool), seed 5, replayed from step 0 to k = 300 with read-only hooks saving at k ∈ {100, 300}: θ, SOAP's v̂, Q_L/Q_R, λ̂ and its history over the T* window, per-direction ν², ς̂² over the T* window, η, η*, cap flag; plus diag(QᵀGQ) per tensor by sampled-output backward (32 probes). (ii) CE early (R13): OH1 v4 arms 1 and 2, seed 5, replayed to k = 100 with the same saves at k ∈ {60, 100}. (iii) CE late control: D4 rev 2.2's replayed SOAP state k = 300 and its cells (D4 signed, code passed) are reused, not repeated — D4 has no state at k ≤ 100 and none on OH1 v4's trajectory, which is why (ii) is new.
- **Grid at each saved state:** J̄(g) for g ∈ {0, 0.05, 0.1, 0.15, 0.225, 0.3, 0.47, 0.7, 1}, on F (2048 sequences, seed 31021, disjoint from every estimation set: the replay's training batches, the 32 probe sequences, the T* windows), averaged over 8 batches (41000–41007), **twice: at the state's logged fixed c, and at c(g) = η*(m(g))** (S2: only the fixed-c grid tests BG2; the c(g) grid measures BG2(a)). Cap-set evaluations labelled; their decreases are measured, not order-1 (PERFLOP L30).
- **g† estimator (S1):** a quadratic fit of the paired contrasts J̄(g) − J̄(0.1) over the grid, with the E12 (b) crossed SE (7 dof) propagated to the vertex; **"unresolved" if SE(vertex) > 0.05**. Then BG2's g† recomputed with diag(QᵀGQ) for G and windowed moments, compared with the vertex: |difference| ≤ 0.05 + 2 SE counts as agreement.
- **Settle items (R12):** (1) G's action in SOAP's basis: diag(QᵀGQ) per tensor; (2) per-direction ν², ς̂² averaged over the T* window; (3) states/seeds: MSE k = 100, 300 and CE k = 60, 100 on seed 5, CE k = 300 from D4; one seed suffices for the ±0.05 per-state readout because the vertex SE is from 8 batches × 2048 sequences per state; a second seed (s6) is added only if the two MSE states disagree in sign of |ppool − g†| − |0.1 − g†|.

## Predictions (theory admin; [fact-based] where marked)
- BG2 proved as stated: 95%; (a) changes g† by < 0.05 at uncapped states: 70%; (b) cap-set g† not in closed form: 80%.
- T1 (ν/ς̂² part) moves 0.225 by < 0.01: 90%. Single-reading λ̂ floor: recorded (0.226–0.239), not a prediction.
- M1 fixed-c vertex at MSE k=300 in [0.05, 0.25]: 60%; resolved (SE ≤ 0.05): 70%; J̄(0.468) − J̄(0.1) > 0 resolved at k=300: 75%; BG2 with true G and windowed moments within 0.05 + 2 SE of the vertex: 45% — the single-batch reading expected to be the dominant approximation [fact-based].
- CE early (k=60, 100): |ppool − g†| > |0.1 − g†|: 70% [fact-based: OHCE k=100]; CE late control: both within 0.05 of g†: 60%.

## Cost and lane
Stage D: one fork. Stage T: CPU < 15 min, no allocation. M1: replays (i) 300 MSE steps (~3.1 s/step measured, ≈ 16 min) and (ii) 2 × 100 CE steps (≈ 6 min); grids 5 states × 2 scale rules × 9 g × 8 batches × (64 F score + ~8 F step) ≈ 5.2e4 F, diag G ≈ 3e2 F → ≈ 8e12 flops; replays ≈ 5e13 flops; total ≈ 6e13 flops, ≈ 0.9 h wall, one login GPU (the emptiest at launch, CHARTER L203) through runq and the gate; signed login-GPU runs ≤ 1 h need no per-run yes (CHARTER L195), the coordinator tells the owner one line.

## Needed? (R-H0)
- R-H0a: PARTLY_ANSWERED. Given: 5W §10.3(a)–(b), Th 5, Lemma 0(ii), Th 3; DESIGN M3, O3, O4; ESTIMATORS E10–E12; PERFLOP stage 1 L30, L162–164 (O2-c open quantities). Not given: §10.3(c), BG3, which approximation moves the proxy.
- R-H0b: PARTLY_MEASURED. OH1 v4 MSE paired (OH1v4MSE_theory.md L130–131); OHCE k=100 (OHCE_theory.md L195–196); gaincheck (RESULT.md e0406457…, preliminary, not a fact); msegap_B_s5 one-step (pending SCORED/RUNS). Not measured: J̄(g) on a grid at a fixed state; G's action in SOAP's basis; any CE per-direction state.
- R-H0c: OH1, OH5 on hold (different question); MSEgap — BESTGAIN is its theory follow-up; D4 — reused for the CE late control, not repeated. NOT_DONE_BEFORE.

## Lookups
- Theory: as R-H0a; BEST_STEP Th 9, 10, §8 L189, L191, L23. New mathematics: BG2 (a)–(c), BG3 → theory/inbox at Stage D.
- Facts: as R-H0b; 1–2 seeds, preliminary. Tried before: OH1 v4, MSEgap A/B, OHCE, T6BIAS, D4 rev 2.2. Movement history: new item; stuck loop: no.

## Labels
Seed 5, MSE 2 states + CE 3 states: preliminary. Order-1 results [truncation: order 1, R dropped, kernel at θ]; cap-set results [open] unless BG2(b) is derived. "Fixed gain until one is derived" is interim.

## CHANGES (rev 1 → 1.1)
1. STRUCTURAL (active S-A1 / theory W3): M1 unconditional; the "> 0.05 unexplained" trigger removed.
2. STRUCTURAL (active S-A2; R13): CE early states k = 60, 100 from a named OH1 v4 CE replay, read against OHCE's k=100 gap.
3. STRUCTURAL (theory S1): g† estimator = quadratic fit of paired contrasts, E12 (b) SE to the vertex, "unresolved" if > 0.05.
4. STRUCTURAL (theory S2): grid at the logged fixed c and at c(g); only fixed c tests BG2.
5. STRUCTURAL (knowledge K1): T2 dropped from Stage T (not computable); its data moved into M1's replay; T1 restricted to the ν/ς̂² part; single-reading λ̂ floor recorded as done.
6. STRUCTURAL (knowledge K2; R12): M1's replay named and priced; settle items 1–3 stated; cost/lane restated (≈ 6e13 flops, ≈ 0.9 h).
7. STRUCTURAL (closed W1): CE late control reuses D4's k=300 state and cells; why CE early is new stated.
8. WORDING (closed W2; knowledge wording): MSEgap-B states read only after their RUNS row; md5s of the states and gaincheck files cited; PERFLOP L162–164 cited.
9. WORDING (closed W3; theory W1; knowledge wording): L20 relabelled a facts-based hypothesis/reading.
10. WORDING (closed W4): BG2 stated as a corollary of 5W §10.3(b),(c).
11. WORDING (closed W5, W6): OH5 stays on hold; "fixed gain until one is derived" interim, preliminary.
12. WORDING (theory W2): T2's prediction replaced by the recorded floor result; T1's bootstrap SE a lower bound (shared batch).
13. WORDING (active wording): check_repro before M1; F disjoint from all estimation data; error rule for the vertex; T6BIAS's early readout named as an input (active W1).
14. WORDING (new reading): msegap_B_s5 one-step paired values cited as a reading pending SCORED/RUNS.
