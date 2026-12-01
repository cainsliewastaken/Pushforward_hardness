# BESTGAIN rev 1 — the per-step best memory gain for the actual step (theory admin as proposer, theory_admin:tm5, 2026-11-30)
Status: rev 1, theory task proposed by the theory admin (charter §7: "A miss means the theory is lacking: it writes an active/ task to find out why"); for the four audits. Derivation first; then CPU readouts from saved data; one small measurement only where saved data cannot decide.

**Why question.** Why does a gain derived from the theory (OH1 v4's ppool) lose to a fixed β-type gain 0.1 at the same step, on MSE (paired end/floor +7.36 / +6.69, s5/s6) and early on CE (k=100 +0.0352, SE 0.0097, 3/3 seeds) — and what gain is the per-step best for the step the design actually takes?

**Restatement.** Goal: highest accuracy per flop (charter §1). Reference: the batch best step (BEST_STEP §7, Th 9–10). Stage: charter §3 stage 4 (design), memory direction; main theory line (CHARTER appendix "The theory is the novel part"; theory/PERFLOP.md stage 2).

## Decision (R-H00)
- Next decision: which gain target and estimator the memory design (D4, D6, DERIV S2) uses on SOAP's step — the 5W+c target as derived, a corrected form, or a fixed gain until one is derived; and whether D4's MSE leg must save G's action and windowed per-direction moments.
- Precision: the gain to ±0.05 at the states read (the gap to explain is ppool 0.47 vs fixed 0.1 vs g*_{G̃,c} proxy 0.225 at MSE k=300); the sign of J̄(ĝ) − J̄(0.1) per state.
- Expected effort: medium — one derivation (order 1 exact, cap-set and m-dependent scale as stated extensions), CPU readouts from saved states, and one ~3 min login-GPU readout at ≤ 3 saved states.
- Stop condition: the target theorem below proved (or its failure point stated), and each approximation in the gaincheck's g*_{G̃,c} estimate either cleared or measured as the cause, to the precision above.

## Target theorem (to be proved; marks as stated)
Setting: step t, tensor block; memory m(g) = m⁻ + gν with g a scalar predictable from 𝓘_{t−1}; direction u(g) = −G̃⁺m(g), G̃ SOAP's operator (fixed given 𝓘_{t−1}); step d(g) = c·u(g), c the scale actually used; J̄_t(g) = E[J(θ_t + d(g)) | 𝓘_{t−1}] over the batch draw and the residual's law given 𝓘_{t−1} (Th 9).
- **BG1 [exact, by definition]:** if g† ∈ argmin_g J̄_t(g) exists and is predictable, then J̄_t(g†) ≤ J̄_t(g₀) for every fixed g₀ (0.1 included) at every step. This is the only sense of "better at every step" the theory can give: in conditional expectation per step, not in the realised loss (Th 10 is an expectation; BEST_STEP §8 L191: nothing about more than one step).
- **BG2 [exact under: order 1 (Φ₁), R dropped, kernel at θ_t, c predictable, x ∈ range(G)]:** g† = g*_{G̃,c} = tr(ΠG̃⁺P)/(c·tr(G̃⁺GG̃⁺S)) (MEMORY_GAIN 5W §10.3(b),(c)), and J̄ is quadratic in g with curvature A = c²·tr(G̃⁺GG̃⁺S), so for any predictable estimate ĝ: J̄(ĝ) − J̄(g†) = ½A(ĝ − g†)². Hence **ĝ beats g₀ at step t iff |ĝ − g†| < |g₀ − g†|** [exact at order 1]. To derive: (a) c = O4's η*(g) read with the same m (c depends on ν: J̄ no longer quadratic; first order in the estimation error, 5W 3(c)); (b) cap-set steps, c = ρ̂(u(g)) (edge of R, E10; minimiser on [0, ρ̂) — BEST_STEP Th 8 one-dimensional form); (c) order k / real loss inside R (O5); (d) a W-weighted gain is a labelled design choice (owner "yes" 2026-11-30); a per-direction gain is a per-mode trust level → OWNER QUESTION (L23) if proposed. Moments only; no distributional form (L23).
- **BG3 [open → to derive]:** the bias of the plug-in ĝ = Σ(ν²−ς̂²)/λ̂ ÷ Σν²/λ̂ (ratio of noisy sums, single readings) and its first-order correction, as MEMORY_GAIN Th 3(ii) with weights 1/λ̂ (λ̂ itself noisy: the weight is a ratio of estimates; its small-λ̂ tail dominates).

**Check against the facts by BG2:** at MSE k=300 (gaincheck, preliminary), |ppool − g†| = |0.468 − 0.225| = 0.243 > |0.1 − 0.225| = 0.125 if g† ≈ 0.225: the fixed gain wins at that step, as observed — a per-step account, no path effect needed (FORK_CHECKLIST item 5). The run's outcome (fixed 0.1 ahead by ~3×) suggests the true g† lies nearer 0.1 than 0.225: "the rest" below.

## Per-step causes, in order (owner rule 6c6bc7d)
1. Target: Thm 5's tr P/tr S (ppool) vs BG2's g† — explains about half (0.468 → 0.225) [estimate].
2. Estimator of g†: which approximation of the gaincheck's 0.225 accounts for the rest (tests below).
3. Readout (T6BIAS covers the bias readout); 4. code (oh1.py ppool L336–385 traced at OH1 v4's code audit).

## Method
Stage D (derivation, theory_admin fork; submitted to theory/inbox, checked by a separate fork before merge): BG2 with proof; (a)–(c) as far as exact, else marked [truncation]/[open]; BG3.
Stage T (CPU readouts from saved data, login05, thread-capped; inputs read-only): MSEgap arm B states k = 60/100/300 ($SCRATCH/hn_logs/bso_MSEgap_B/mse_s5_gapB_states/), OH1 v4 MSE/CE logs; scripts reuse $SCRATCH/hn_logs/held/masters/theory5/gaincheck/gaincheck.py.
- T1 single readings: bootstrap over directions and the BG3 first-order correction on the one-step plug-in → how far 0.225 moves (no new data).
- T2 λ̂ weight noise: recompute with λ̂ floored at its estimation SE and with λ̂ from the shadow vs SOAP's v (both saved) → sensitivity of g† to the small-λ̂ tail.
- T3 G̃ for G: the scalar proxy G ≈ αG̃ is checked only through η*/c; if T1–T2 leave > 0.05 unexplained, saved data cannot decide → measurement M1.
- T4 diagonal in SOAP's basis and order 1 / R dropped: cannot be decided from saved per-direction single readings → M1.
Stage M1 (login-GPU, gated, ≤ 3 states, only if T1–T2 leave > 0.05): at the saved states, the empirical per-step best gain directly: J̄(g) on F (2048 sequences, seed 31021) averaged over 8 batches (41000–41007) on the grid g ∈ {0, 0.05, 0.1, 0.15, 0.225, 0.3, 0.47, 0.7, 1}, the design's own scale (O4 η*, cap at ρ̂₃₂ where it binds, labelled cap-set), E12 (b) crossed SE at 7 dof; plus diag(QᵀGQ) by sampled-output backward and per-direction ν², ς̂² averaged over the T* window at the same states — so BG2's g† is computed with true G and windowed moments and compared with the empirical argmin. Same at one CE state (control).

## Predictions (theory admin; [fact-based] where marked)
- BG2 proved as stated (order 1, predictable c): 95%; (a) changes g† by < 0.05 at uncapped states: 70%; (b) cap-set g† not given in closed form: 80%.
- T1: the one-step plug-in's ratio bias moves 0.225 by ≤ 0.03: 60%. T2: flooring λ̂ moves it by ≥ 0.05 (toward 0.1): 55% [fact-based].
- M1 (if run): empirical argmin g† at MSE k=300 in [0.05, 0.2]: 65%; BG2 with true G and windowed moments within 0.05 of it: 55%; |ppool − g†| > |0.1 − g†| at k = 100 and 300: 85%; CE control: |ppool − g†| ≤ 0.05 and |0.1 − g†| ≤ 0.05 at k ≥ 300: 60%.

## Cost
Stage D: one fork. Stage T: CPU, < 15 min, no allocation. M1: per state 9 g × 8 batches × (64 F score + ~8 F step) + diag G (~2F × 32 probes) ≈ 5.3e3 F ≈ 8e11 flops; 3 states ≈ 2.4e12 flops, ~3–5 min on a login GPU through runq and the gate.

## Needed? (R-H0)
- R-H0a: PARTLY_ANSWERED. Given: MEMORY_GAIN 5W §10.3(a)–(b) (order-1 target, predictable scale), Th 5 (gradient-error target), Lemma 0(ii) (predictable-gain excess S(ĝ−χ)²), Th 3 (windowed ratio bias/variance); DESIGN M3, O3, O4; ESTIMATORS E10 (cap), E11, E12; PERFLOP stage 1 L30 (order-1 reading rule). Not given: §10.3(c) (m-dependent scale, cap-set) [open]; the plug-in's bias with noisy 1/λ̂ weights; which approximation moves 0.225 → the run's apparent g†.
- R-H0b: PARTLY_MEASURED. OH1 v4 MSE paired +7.3642/+6.6933 (OH1v4MSE_theory.md L130–131); OHCE readout k=100 +0.0352 (OHCE_theory.md L195–196); gaincheck observation (theory5/gaincheck/RESULT.md; 1 seed, 1 state, preliminary, not yet a fact); F5 (pooled gain along SOAP). Not measured: J̄(g) on a grid at a fixed state; G's action in SOAP's basis.
- R-H0c: OH1 (on hold), OH5 (measured per-tensor gain, on hold) — different question (an account of a per-step target, not a new gain arm); MSEgap (asks the MSE gap, measured arms A/B) — BESTGAIN is its theory follow-up, not a repeat. NOT_DONE_BEFORE.
- So the task is: a derivation, then computations from saved data, then one small measurement of what the theory leaves open.

## Lookups
- Theory: MEMORY_GAIN Th 3, 5, 5W §10, Lemma 0; DESIGN M3, O1–O5; ESTIMATORS E10–E12; PERFLOP stages 1–2; BEST_STEP Th 9, 10, §8 L189 (no per-mode CE claim), L191, L23. New mathematics: BG2 (a)–(c), BG3 → theory/inbox at Stage D.
- Facts: as R-H0b; all 1–2 seeds, preliminary.
- Tried before: OH1 v4 (ppool), MSEgap A/B, OHCE, T6BIAS (bias readout), D4 rev 2.2 (5W gain one-step, CE). Different: the target is the per-step expected objective of the design's own step; each approximation is isolated.
- Movement history: new item. Stuck loop: no.

## Labels
1 seed (s5) MSE + 1 CE state: preliminary. Everything order-1 is [truncation: order 1, R dropped, kernel at θ]; cap-set results [open] unless BG2(b) is derived.
