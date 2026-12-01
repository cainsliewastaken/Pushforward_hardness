# BESTGAIN — theory row (theory_admin:tm5, fork; independent of the drafting fork)

## Round 1 — rev 1 (contract md5 1c1b2e4cfde7bf5a406e74c5614d299f), am3 brief, 2026-11-30
RULES_AT: 6c6bc7d HEAD: 24a18bf FRAME_DIFF: read (CHARTER +3, SWARM_SETUP +1: e804811 proposer rule; obeyed — this task is a theory-admin proposal)
Evaluator separation: the contract was drafted by another tm5 fork; this fork did not draft it, and re-derived BG1–BG2 below from MEMORY_GAIN §10 and BEST_STEP rather than from the drafter's text.

RULINGS:
- L21 "No frozen-kernel statements. The infinite series is the result; no partial sum is a result." — OBEYED: BG2 is marked [exact under: order 1 (Φ₁), R dropped, kernel at θ_t …] (L17); labels L57 "Everything order-1 is [truncation …]". Nowhere is g† called the best step.
- L23 "No distributional form (no Gaussian) is assumed. No per-mode trust levels." — OBEYED: "Moments only; no distributional form (L23)"; per-direction gain flagged as OWNER QUESTION (L17 (d)); per-tensor scalar gain and W-weighting (owner "yes" 2026-11-30, design choice) fine.
- L191 "Anything about more than one step or about the final loss." — BG1 OBEYED (L16: "in conditional expectation per step, not in the realised loss … nothing about more than one step"). L20 reads end-loss outcomes as evidence about a per-step g† — see W1 (label required; no decision reads it).
- L189 "The per-mode form of the expected residual for cross-entropy." — OBEYED (CE only as a per-tensor control, L34).
- L9 "The only cap is the edge of R" — OBEYED: cap-set c = ρ̂(u(g)), edge of R, E10; cap-set case left to derive/[open] (L17 (b), L57).

## R-H0p (whole contract) — PASS
- Target "per-step best gain for the actual step": J̄_t(g) = E[J(θ_t + c·u(g)) | 𝓘_{t−1}] at one state, one step — a one-step conditional expectation (BEST_STEP Th 9–10 form, with SOAP's operator G̃ and scale c as the design's step). Allowed; it is a design objective built on Th 9, not the best step, and the contract does not call it the best step.
- BG1 "better at every step" is stated only in conditional expectation per step (L16) — the only sense the theory gives (Th 10 is an expectation; §8 L191). Inside §8.
- BG2's order-1 form is a truncation and labelled so. The cap is the edge of R (cap-set c = ρ̂), not a design option; cap-set steps open. No damping/fraction/trust input; W-weight and per-tensor scalar are owner-approved design choices; per-direction gain → OWNER QUESTION, stated.
- No reference optimizer is a bar; fixed 0.1 is the comparator the misses were read against.
- Per-step causes first (checklist 5): target, estimator, readout, code, in that order (L22–25); no path account. PASS.

## R-H0 — PASS: Decision with next decision, precision ±0.05 / sign per state, effort "medium" with reason (L8–12); Needed? (L44–48); Lookups (L50–54).

## R-H0a — PARTLY_ANSWERED
Re-derivation (mine). With A = G̃⁺, B = G⁺, Π = GG⁺, x = m⁻ + x̃ ∈ range(G), ν = x̃ + ξ, E[νν'] = S, E[x̃ν'] = P (DESIGN M3), predictable scalar c and g: d(g) − d_GN = −(cA − B)m⁻ − gcAν + Bx̃, so at order 1 (O3)
E[Φ₁(d(g)) − Φ₁(d_GN) | 𝓘] = ½(cA−B)m⁻ᵀG(cA−B)m⁻ + ½[g²c²tr(AGAS) − 2gc·tr(AΠP) + tr(BP)]
(the m⁻ cross terms vanish since E ν = 0; tr(AΠP) = tr(ΠAP) by transpose, A, P, Π symmetric). Hence g† = tr(ΠG̃⁺P)/(c·tr(G̃⁺GG̃⁺S)) = MEMORY_GAIN 5W §10.3(b)/(c) with scale c, and J̄(ĝ) − J̄(g†) = ½c²tr(G̃⁺GG̃⁺S)(ĝ − g†)² for predictable ĝ. "ĝ beats g₀ at step t iff |ĝ − g†| < |g₀ − g†|" is EXACT at order 1 with predictable c, same state and same m⁻ (both gains read at the same θ_t, m⁻). Beyond order 1 / with c = η*(m(g)) / cap-set, J̄ is not quadratic and the rule is a first-order statement — the contract says so (L17 (a)–(c)).
So: answered at order 1 (BG1, BG2 = 5W §10.3 with c; BEST_STEP Th 9); not answered: BG2 (a)–(c), BG3, and which approximation of the 0.225 proxy is wrong — a derivation plus measurement. Agrees with the contract's R-H0a (L45).

Prediction (theory admin, written before any run; my own):
- BG2 proof: holds as above (99%; checked here algebraically).
- T1 (bootstrap over directions + first-order ratio correction): moves 0.225 by < 0.01 (90%). Basis (my check, $SCRATCH/hn_logs/held/masters/theory5/BESTGAIN_audit/t12feas.py cb801280, output 41676325): at k = 300, n = 79,326 range directions, N_eff(λ⁻¹ν²) = 18,045, top-0.1% share 0.02, bootstrap sd 0.005, mean 0.225 (no bias visible); k = 100: 0.569, sd 0.004; k = 60: 0.659, sd 0.003.
- T2 (λ̂ floor): moves 0.225 by < 0.02 (85%). Same check: floors at λ̂ quantiles 0.01/0.05/0.2 give 0.226/0.230/0.239 at k = 300 (0.570/0.572/0.583 at k = 100). The contract's "flooring λ̂ moves it by ≥ 0.05 (toward 0.1): 55%" (L38) is already contradicted by saved data (and the move is away from 0.1, upward).
- So T1–T2 leave > 0.05 unexplained (90%) → M1 runs.
- M1: empirical argmin at MSE k = 300 with c held at the state's c: in [0.05, 0.25] (60%); with the design's c = η*(m(g)): within 0.05 of the fixed-c argmin (65%); J̄(0.468) − J̄(0.1) > 0 resolved at k = 300 (75%), at k = 100 (55%); BG2 with diag(QᵀGQ) and windowed moments within 0.05 of the fixed-c argmin (45%) — the single-batch reading (one ν per direction, one batch) is the remaining approximation I expect to matter most, since all directions share the batch and the direction bootstrap cannot see it. CE control: |ppool − g†| ≤ 0.05 at k ≥ 300 (55%).

## Row
- R-H00 PASS: outcomes change which gain target/estimator D4, D6, DERIV S2 use and whether D4's MSE leg saves G's action and windowed moments; ±0.05 matches the gap (0.47 / 0.225 / 0.1); effort medium, proportionate; M1 small (~2.4e12 flops).
- R-H1 FAIL — S2 below (M1's empirical argmin at c(g) is not BG2's object at fixed c). Otherwise objects named correctly: g† is a truncation; gaincheck's 0.225 labelled [estimate] with its stand-ins (L23, L46).
- R-H1b N/A now (no code staged; Stage T reuses gaincheck.py — I opened it: per-direction nu, sig2q, lam from MSEgap B states, range by numerical-rank tol; M1 code to be traced at code audit). Trace items for M1: the c used per arm (fixed vs η*(g)), the cap classification, the diag(QᵀGQ) sampled-output estimator and its SE.
- R-H2 PASS (cap = edge of R via ρ̂₃₂, labelled cap-set).
- R-H2a FAIL — S1 below (M1's argmin has no estimator or error against ±0.05). The "> 0.05 unexplained" trigger after T1–T2 also has no stated error (W3; with my numbers it is far from the line, so non-blocking).
- R-H3 PASS: order 1, R dropped, kernel at θ, single readings, diagonal, G̃ for G each listed as truncations (L30–33, L57).
- R-H6 PASS: grid values, 8 batches, F seed disclosed; no decision on an underived constant beyond the grid (S1 covers its resolution).
- R-H7 PASS: open misses touching the gain — T6BIAS (estimator bias ~1e-3–1e-2, below ±0.05; my T6BIAS rev 1.2 round), OHCE, gaincheck — are the reason for this task and are cited (L25, L46); no branch reads a quantity they hold.
- R-H8 PASS with W2: proposer predictions numeric (L37–39), cost in flops/wall (L41–42). T2's prediction is contradicted by saved data (above) — restate.
- R-H11 PASS: "1 seed (s5) MSE + 1 CE state: preliminary" (L57).
- R-H14 PASS (new item; theory follow-up of MSEgap/OHCE misses, not a return).
- R-S3 PASS (one derivation fork, CPU readouts, ≤ 3 states).

## Findings
S1 (STRUCTURAL, R-H2a): M1 reads "the empirical per-step best gain directly" (L34) and compares BG2 to it within 0.05 (L39), but names no argmin estimator and no error. On a 9-point grid with 8 batches, the argmin's error is ≈ SE(slope of J̄ near the minimum)/curvature; near g† the paired differences J̄(g) − J̄(g†) = ½A(g − g†)² are second order, so a ±0.05 argmin needs SE(J̄ difference at Δg = 0.1) ≲ A·0.1·0.05. Fix: name the estimator (e.g. quadratic fit of the paired per-unit contrasts J̄(g) − J̄(0.1) over the grid points within ±0.25 of the minimum, E12 (b) per-unit SE propagated to the vertex), print its SE, and rule "argmin unresolved" when SE > 0.05; the sign of J̄(ĝ) − J̄(0.1) at ĝ = ppool stays the direct paired test it already is.
S2 (STRUCTURAL, R-H1): BG2's g† is the minimiser at a predictable, fixed c; M1 evaluates J̄(g) "at the design's own scale (O4 η*, cap …)" (L34), and η* is computed from m(g) (DESIGN O4), so c = c(g) and the empirical argmin is a different object from BG2's g† (the contract's own L17 (a)). Comparing them "within 0.05" (L39) cannot test BG2. Fix: run the grid twice at each state — (i) c held at the state's logged c (tests BG2 / BG3 / the approximations), (ii) c = η*(m(g)) with the cap (the design's objective, decision-relevant) — and report both argmins; cost ≈ 2× M1 (~5e12 flops), still small.
W1 (WORDING, required label; §8 L191): L20 "the fixed gain wins at that step, as observed — a per-step account" and "The run's outcome (fixed 0.1 ahead by ~3×) suggests the true g† lies nearer 0.1" read end-of-run losses as evidence about a one-state g†. Label as "facts-based hypothesis, not theory: end loss is multi-step (§8 L191); BG2 makes the per-step comparison only at the state where it is computed".
W2: restate T2's prediction (L38) — saved data give < 0.02 movement, upward (theory5/BESTGAIN_audit/t12feas_out.txt); T1's direction bootstrap cannot see the shared-batch noise (all directions share one batch; MEMORY_GAIN Prop 6 cross-direction 4th cumulants), so its sd (~0.005) is a lower bound — say so.
W3: give the "> 0.05 unexplained" trigger its error (T1's sd as a lower bound) or state that the trigger is met by a margin.
W4: WHY-OPEN lines checked — OHCE_theory.md L210–211 point at ohce_readout_k100_sign/_resolved (both SCORED missed, L195–196); MSEgap_theory.md L846–849 at oh1v4mse_paired_s5/_s6 and oh1v4mse_a1_s5/_s6 (all SCORED missed in OH1v4MSE_theory.md L126–131). Correct labels. No change needed.

DECISION: which gain target and estimator the memory design (D4, D6, DERIV S2) uses on SOAP's step — the 5W+c target as derived, a corrected form, or a fixed gain — and whether D4's MSE leg must save G's action and windowed per-direction moments (L9).
QUOTE: "Hence **ĝ beats g₀ at step t iff |ĝ − g†| < |g₀ − g†|** [exact at order 1]"
QUOTE: "the empirical per-step best gain directly: J̄(g) on F (2048 sequences, seed 31021) averaged over 8 batches (41000–41007) on the grid"
R-H0a: PARTLY_ANSWERED
SIGN gate=BESTGAIN role=theory rule=R-H0a verdict=PARTLY_ANSWERED by=theory_admin:tm5 contract_md5=1c1b2e4cfde7bf5a406e74c5614d299f items=R-H0a
ROW: FAIL
SIGN gate=BESTGAIN role=theory rule=ROW verdict=FAIL by=theory_admin:tm5 contract_md5=1c1b2e4cfde7bf5a406e74c5614d299f items=R-H1,R-H2a
