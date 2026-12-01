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

# Round 2 — BESTGAIN rev 1.1 (theory row; theory_admin:tm5 fork, not the drafter of rev 1 or rev 1.1), 2026-11-30
Contract: active/inbox/2026-11-30_1811_theory-admin_BESTGAIN-rev1.1.md, md5 b417f2ee898d84904e373acdc69a598d (verified; committed 7483b3a). Diffed against rev 1 (1c1b2e4c…).
RULES_AT: 6c6bc7d HEAD: 8fa7556 FRAME_DIFF: read (CHARTER +3: proposer rule e804811, closed admin moves work back into active, "every open why gets a test at once" — WHY-OPEN lines carry `TEST: <active/inbox file>`; SWARM_SETUP +1 same rule). The test rule bears on S3 below.
RULINGS:
- L21 "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." — obeyed: BG2 labelled [exact under order 1, R dropped, kernel at θ_t] (L17), order-1 results labelled truncations (L57).
- L23 "No distributional form (no Gaussian) is assumed. No per-mode trust levels." — obeyed: moments only; per-direction gain → OWNER QUESTION (L17); W-weighting owner-approved design choice.
- L191 "Anything about more than one step or about the final loss." — obeyed: BG1 per-step conditional expectation only (L16); end/floor numbers labelled a facts-based hypothesis (L20).
- L9/L19 "The only cap is the edge of $R$" — obeyed: cap-set evaluations labelled and read on measured decreases (L34); BG2(b) at the edge via the one-dimensional Th 8 form (L17).

R-H0p (whole revision): PASS. Readings restated: BG1 = definition of the per-step best predictable gain for J̄_t(g)=E[J(θ+d(g))|𝓘_{t−1}] (allowed: Th 9–10, one step); BG2 = 5W §10.3(b) at fixed predictable c (allowed, labelled truncation); M1 = measurement of J̄(g) on a grid at saved states (allowed, a fact); "fixed gain until one is derived" = interim, preliminary (allowed). No theory object is a design option, no reference optimizer is a bar, no estimate questions R.

Earlier findings vs the diff:
- S1 (R-H2a) — RESOLVED for the fixed-c grid: L35 "a quadratic fit of the paired contrasts J̄(g) − J̄(0.1) over the grid, with the E12 (b) crossed SE (7 dof) propagated to the vertex; "unresolved" if SE(vertex) > 0.05". At fixed c, J̄ is exactly quadratic in g at order 1 (BG2), so the fit is the right model there. NOT valid on the c(g) grid — see S3.
- S2 (R-H1) — RESOLVED in form: L34 "twice: at the state's logged fixed c, and at c(g) = η*(m(g)) (S2: only the fixed-c grid tests BG2; the c(g) grid measures BG2(a))".
- T1 — applied: L30 restricted to the ν/ς̂² part, "the λ̂-noise term is skipped … its SE is a lower bound".
- T2 — applied (km3 K1): L31 "T2 as written … is dropped from Stage T … its data are saved in M1's replay"; single-reading floor recorded as done (0.226–0.239).
- W1–W4 applied (L20 relabelled; T2 prediction replaced L40; trigger removed L60; WHY-OPEN unchanged and correct).

New findings:
S3 (STRUCTURAL; R-H00, R-H7, R-H2a): the decision reads the wrong grid, and the open miss that motivates the task has no test.
- The decision (L9) is "which gain target and estimator the memory design (D4, D6, DERIV S2) uses on SOAP's step". The design's step uses c(g) = η*(m(g)) capped at ρ̂(u(g)) (D4, D6, OH1 v4), i.e. the c(g) grid. Rev 1.1 makes the fixed-c grid the one with an estimator and an error rule (L35) and the c(g) grid a side measurement of "BG2(a)" (L34); predictions (L41) are all fixed-c. No rule says which grid's minimum decides L9.
- Open miss (R-H7): msegap_B_s5 (MSEgap_theory.md L858–872, SCORED etastar_late/lineopt missed, MISS-ROUTED and WHY-OPEN to BESTGAIN) shows BG2 at fixed c predicts the WRONG sign of J̄(ppool) − J̄(0.1) at k = 100 (ppool 0.82 nearer g* 0.57 than 0.1, yet the fixed gain decreased more, −1.80, SE 0.013) and k = 300 (fixed/tie predicted, ppool decreased more, +0.0156, SE 0.0017). Mechanism logged: ρ̂(u(g)) 2.4–3.8× and η* 4–10× larger under g = 0.1 early; early steps cap-set. The contract cites these numbers only as a hypothesis/reading (L20) and still offers "BG2's target with a named estimator" (L9) as an outcome with no condition that it reproduce the measured signs. A branch reads a quantity with an open miss.
- The c(g) objective is not quadratic in g: at uncapped states Φ₁ at c = η* is −½(ḡ·u(g))²/(u(g)ᵀGu(g)), a ratio of quadratics in g, and at cap-set states c = 0.999·ρ̂(u(g)) has a kink where the cap starts to bind. So L35's quadratic vertex fit has no stated model error on the c(g) grid.
- Frame rule (CHARTER, "every open why gets a test at once"): the WHY-OPEN lines at MSEgap L871–872 need a TEST; BESTGAIN is named but the sign-reproduction test is not written.
- Fix: (1) state that L9 is decided on the c(g) (capped) grid, the step the design takes; the fixed-c grid tests BG2 only; (2) on the c(g) grid use the grid argmin with paired contrasts against each neighbour at 2 SE (E12 (b), 7 dof), or a local fit over the 3 points around the minimum with its curvature-model error stated, "unresolved" otherwise; (3) add an explicit Stage-T CPU test on the saved MSEgap-B states k = 60, 100, 300, 500 (state_k500.pt e67f6e93… exists; rev 1.1 lists only 60/100/300): any candidate target (BG2 fixed-c; BG2(a) with c(g); BG2(b) with the cap) must reproduce the measured sign of u_c − u1 at all four states before M1's reading is attributed to it; (4) make "BG2's target" an outcome of L9 only if it agrees with the c(g) argmin.
S4 (STRUCTURAL; R-H00, R-H8 — dependency): the CE late control (L33 (iii)) "reuses D4 rev 2.2's replayed SOAP state k = 300 and its cells". D4 has not run (no D4 row in knowledge/RUNS.md; no bso_D4 output in $SCRATCH/hn_logs). Rev 1.1's plan, cost (L45) and lane assume data that do not exist. Fix: state the dependency (M1's CE control after D4's run, with its RUNS row) or include the k = 300 CE save in M1's replay (ii) and price it (~200 CE steps more, ≈ 7.5e12 flops, ≈ 6 min).

WORDING (non-blocking):
- W5 (L4): the why-question cites end/floor gaps (+7.36/+6.69); add "facts-based, §8 L191" there as at L20.
- W6 (L36): one seed is justified for the ±0.05 per-state readout; say the s6 rule also triggers if a state's fixed-c and c(g) argmins disagree by > 0.1.
- W7 (L33 (iii)): the CE control sits on SOAP's trajectory, not OH1 v4's; say it controls the estimator, not OHCE's trajectory.

Row:
- R-H0 PASS (Decision with precision and effort "medium" with reason L8–12; Needed? L47–50; Lookups L52–54).
- R-H0a PARTLY_ANSWERED (BG1 by definition; BG2 given at fixed c by 5W §10.3(b); (a)–(c), BG3 and the measured g† not given).
- R-H00 FAIL (S3: the decision's grid is not named and BG2-at-fixed-c can be adopted against an open miss; S4: plan rests on D4 data that do not exist).
- R-H1 PASS for objects named (fixed-c vs c(g) distinguished L34; stand-ins labelled L29–31). R-H1b: code not yet staged — trace items: hooks in the OH1 v4 replay read-only; diag(QᵀGQ) by sampled-output backward (32 probes) and its error; c(g) recomputation = O4 with m(g), cap = min(η*, 0.999·ρ̂₂₄(u(g))).
- R-H2 PASS (caps labelled estimates). R-H2a FAIL (S3: no valid estimator/error on the c(g) grid).
- R-H3 PASS (order 1, R dropped labelled; k of the cap stated by the code it replays). R-H6 PASS (grid values, 0.05 disclosed; decision depends on 0.05 as the stated precision).
- R-H7 FAIL (S3: open msegap_B miss not held/tested). R-H8 PASS (numeric predictions L39–42; cost in flops and wall L45; recount: grid 5×2×9×8×72 F = 5.2e4 F ≈ 7.8e12; replays MSE 300×~1075 F ≈ 4.9e13, CE 200×~250 F ≈ 7.5e12; total ≈ 6.4e13 ✓).
- R-H11 PASS (seed 5, preliminary, L56). R-H14 PASS (new item; revision with new content).
- Proposer triggers (checklist 6): (b) fired — msegap_B's sign change is a held/missed result with an unproven cause; covered by BESTGAIN once S3's test is added (no new task).

Theory prediction (written before M1; basis: msegap_B one-step facts + BG2; preliminary):
- c(g) grid, MSE k = 100: argmin ≤ 0.15 (70%) — the cap/scale effect favours small g early; k = 300: argmin ≥ 0.2 (60%).
- Fixed-c grid, MSE k = 300: vertex in [0.05, 0.25] (55%), resolved (SE ≤ 0.05) 70%.
- Stage-T sign test: BG2 at fixed c reproduces all four measured signs 10%; BG2(a) with c(g) and the cap reproduces all four 45%.
- CE early (k = 60, 100, c(g) grid): |ppool − argmin| > |0.1 − argmin| at both (65%).

DECISION: which gain target and estimator the memory design (D4, D6, DERIV S2) uses on SOAP's actual step (c(g), capped) — BG2's target, a corrected form, or a fixed gain (interim) — read on the c(g) grid, with BG2 at fixed c as the order-1 test.
QUOTE: "twice: at the state's logged fixed c, and at c(g) = η*(m(g))"
QUOTE: "a quadratic fit of the paired contrasts J̄(g) − J̄(0.1) over the grid, with the E12 (b) crossed SE (7 dof) propagated to the vertex"
R-H0a: PARTLY_ANSWERED
SIGN gate=BESTGAIN role=theory rule=R-H0a verdict=PARTLY_ANSWERED by=theory_admin:tm5 contract_md5=b417f2ee898d84904e373acdc69a598d items=R-H0a
ROW: FAIL
SIGN gate=BESTGAIN role=theory rule=ROW verdict=FAIL by=theory_admin:tm5 contract_md5=b417f2ee898d84904e373acdc69a598d items=R-H00,R-H2a,R-H7

## BESTGAIN rev 1.2 theory row (theory_admin:tmB, fork, 2026-11-30 18:26)
RULES_AT: 7d8eaea HEAD: b3d866d FRAME_DIFF: none
- Audited: active/inbox/2026-11-30_1820_theory-admin_BESTGAIN-rev1.2.md, md5 e3c4739cccf41c114516ba4cb2f2c210 (verified). Author theory_admin:tm5; this is the first theory signature (tm5's earlier lines are proposer-side, 085d8d7). Read: the contract in full; this note (tm5 S1–S4, T1–T2, W1–W7); MSEgap_theory.md L850–875 (msegap_B_s5 scoring, 8fa7556); bench/oh1.py L805, L1040–1072, L1122–1130; $SCRATCH/hn_logs/bso_OH1_v4_mse/mse_s5_a1.log (ARM and CAPSET lines); MEMORY_GAIN §10.3; ESTIMATORS E10, E12; FORK_CHECKLIST items 1–6.

RULINGS: (BEST_STEP, verbatim; obeyed?)
- L9 "The only cap is the edge of $R$. There is no ball, damping, radius, fraction or trust level, and no frozen kernel; nothing is truncated." — obeyed: the cap is the estimate of the edge (0.999 guard owner-allowed, CHARTER appendix); order-1 objects labelled truncations (L66). Fixed-c points that leave R are not classified: S3.
- L21 "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." — obeyed: BG2 labelled "order 1 (Φ₁), R dropped, kernel at θ_t" (L18); a decision reads real-loss J̄ on F, not a partial sum.
- L22 "Null space: nothing in the kernel's null space is fitted; the kernel is the one at the end of the step." — kernel at θ_t labelled a truncation (L18, L66): obeyed as a label.
- L23 "No distributional form (no Gaussian) is assumed. No per-mode trust levels. The metric is the expected loss on all the data." — obeyed: moments only (L19); per-direction gain routed to OWNER QUESTION (L19); J̄ on F stands for the full-data expected loss (E12 setting).
- L189 "The per-mode form of the expected residual for cross-entropy." — not claimed: CE gains are per-tensor scalars read on the real loss. Obeyed.
- L191 "Anything about more than one step or about the final loss." — obeyed: BG1 "in conditional expectation per step only, not the realised loss (Th 10; §8 L191)" (L17); end/floor gaps labelled facts-based (L22).

### R-H0p (whole contract, BEST_STEP terms)
- Option (a): the design family's per-step best gain, argmin over predictable g of J̄_t(g) at the step the design takes (scale and cap included) — a family best step (DESIGN §4 d_F) for Th 9's expected objective, not the best step. Allowed (labelled so by BG1).
- Option (b): a corrected form if an approximation dominates — allowed (derived, Stage D).
- Option (c): a fixed gain, interim, preliminary — a design choice, allowed (charter §5.4 interim).
- Reading (i): grid argmin on real loss, cap-set points measured not order-1 — allowed. Reading (ii) BG2 fixed-c check — allowed in kind, but its points can leave R unclassified: S3 (R-H0p FAIL item: "reads a run that leaves R ... without classifying").
- Causes listed target → estimator → readout → code (L24–28); no trajectory account. Per-step-first rule obeyed.
- The cap: cap-set at 0.999·ρ̂₃₂ described at L19 as "edge of R, E10" — it is the estimate of the edge (WORDING W1).
- R-H0p: FAIL (S3 only).

### Re-derivation (checklist 3, tm5-sourced text)
- BG2 re-derived: d = −cAm(g), A = G̃⁺, B = G⁺, a = d − d_GN = −(cA−B)m⁻ − cgAν + Bx̃; E aᵀGa = μᵀGμ + c²g² tr(AGAS) − 2cg tr(ΠAP) + tr(BP). Minimiser g† = tr(ΠG̃⁺P)/(c·tr(G̃⁺GG̃⁺S)); excess ½c²tr(G̃⁺GG̃⁺S)(ĝ − g†)² for predictable ĝ. Matches L18. CONFIRMED.
- BG4(a) as written (L19): with c = η*(u(g)) = −ḡ·u/uᵀGu (ḡ the full-data gradient), Φ₁(cu) = −½(ḡ·u)²/uᵀGu — correct for that oracle scale. But the design's scale is not that object: S1.

### Findings
S1 (STRUCTURAL; R-H1, R-H1b): the "design's own step" scale is mis-identified.
- In OH1 v4 (ARM line: eta=jvp xfit=1 xsep=1 capset=pool; L805 enforces decay=0, c=1) η* = num/den with num = −â₁, the residual·Ψu reading on fresh xsep sequences, and den the Gauss–Newton uᵀGu on the batch subset (oh1.py L1044–1071). It is a noisy ratio estimate of O4's η* (DESIGN O4: "The ratio is a biased estimate"), random given 𝓘_{t−1}. The cap is capset=pool, ρ̂ on the 256 pool + xsep (CAPSET lines in mse_s5_a1.log: 256 vs 1024 ratio 0.596–0.608 at k=50, 0.951–0.998 at k=100), not the 1024 pool.
- The contract's decision object (L10) and BG4(a) (L19) use the oracle η* (full-data ḡ) and the 1024-pool cap. Then J̄_t(g) at c(g) is not J̄ of the step the design takes; the reading noise in η* (which grows with |ν| and hence with g) is left out of the target that BG4 derives and that M1c's (i) evaluates. T0's C2/C3 do not say which η* they use.
- Fix 1: define c(g) as oh1.py forms it (η̂* from the xsep reading and batch den, per fresh batch b in M1c, with its own xsep sequences disjoint from F; cap as capset=pool), and J̄_t(g) with the expectation over that reading; or keep the oracle scale and label it "[stand-in: oracle η*, 1024-pool cap]" with its error against the design's scale stated against ±0.05 (R-H2a). BG4(a) is derived for the object chosen (the oracle closed form becomes a labelled special case). T0 states which η* (logged design value per state recommended: state_k*.pt holds it).

S2 (STRUCTURAL; R-H2a): the grid cannot deliver the stated precision where the decision needs it.
- Precision ±0.05 (L11); estimator: "the grid argmin of J̄(c(g)) and the set of grid points whose paired contrast with it is within 2 SE" (L40), "unresolved" if the set spans > 0.1. The grid is {0, 0.05, 0.1, 0.15, 0.225, 0.3, 0.47, 0.7, 1} (L39). The true minimiser of a unimodal J̄ lies between the argmin's grid neighbours, whatever the SE; a one-point "set" is not ±0.05 when the neighbours are 0.15 apart (around 0.225) or 0.4 apart (around 0.47). The error of the estimator (discretisation, half the neighbour gaps) is not stated against ±0.05; above 0.15 the stated precision is unattainable, and the proposer's own prediction puts MSE k=300 at ≥ 0.2 (L49). Unimodality on the kinked c(g) objective is not shown.
- Fix 2: report the bracket between the argmin's grid neighbours (union with the 2-SE set); add a refinement pass at spacing ≤ 0.05 (≈ 0.025 preferred) around the first-pass argmin at each state (≈ +4 g × 8 batches × 72 F × 5 states ≈ 1.2e4 F, ≈ 1.7e12 flops); state unimodality as a hypothesis checked on the grid (a non-unimodal pattern → "unresolved").

S3 (STRUCTURAL; R-H0p (E10 item 5), R-H2a, checklist 2): the fixed-c check (ii) reads points that may lie outside R, and a vertex SE where its first-order form fails.
- At the state's logged fixed c, u(g) changes direction with g; msegap_B measured ρ̂₃₂(u_c)/ρ̂₃₂(u1) = 2.4–3.8 between g = 0.1 and ĝ. So for g above ĝ_k, c·u(g) can pass 0.999·ρ̂₃₂(u(g)); the contract recomputes ρ̂₃₂(u(g)) "per g" only for (i) (L39). Such points are "left R or unclassified" (E10 item 5); their real loss is not BG2's object, yet they enter the quadratic fit and the "agreement" test (L41).
- The vertex −b/(2a) with SE "carried to the vertex" (L41) is a first-order (delta-method) form; it breaks down where the curvature a is not resolved (SE(a) comparable to a), i.e. a flat J̄ near its minimum — the case the check most needs; "unresolved if SE > 0.05" uses that same invalid SE.
- Fix 3: compute ρ̂₃₂(u(g)) at every (ii) point; label points with c ≥ 0.999·ρ̂₃₂(u(g)) "left R or unclassified" and exclude them from the fit (report them); require the curvature resolved first (a ≥ 2 SE(a), E12 (d) order) before any vertex or vertex SE is read, else "unresolved". Cost: +ρ̂ for (ii), ≈ 1.7e3 F.

S4 (STRUCTURAL; checklist 2, E12 (d)): T0 reads signs with no resolvability rule.
- "A candidate passes if its sign of ΔΦ₁(uc) − ΔΦ₁(u1) matches the measured sign at all four states" (L33). The measured late contrasts are small (+0.0156, +0.0093); the computed ΔΦ₁ contrasts are pool means (ḡ·u and uᵀGu are means of per-sequence values over 1024 sequences) with a sampling SE that is not stated, and the branch consequences (C1 passes → INVESTIGATE; C3 fails → order k first, L34) are taken on any sign.
- Fix 4: compute per-sequence contributions and a paired SE for each ΔΦ₁ contrast (E12 (a)3; ratio terms at η* by the per-unit contrast, not delta method); a contrast within 2 SE is "indeterminate", and a candidate passes/fails only on resolved states; branches as L34 on resolved outcomes only.

WORDING (non-blocking):
- W1 (L19): "(b) cap-set, c = 0.999·ρ̂₃₂(u(g)) (edge of R, E10 ...)" → "the estimate of the edge of R" (R-H2).
- W2 (L16–19): label "one scalar gain per tensor block, affine in ν (m = 1, Th 13 degree-1 truncation)" in BG4's setting (R-H3; MEMORY_GAIN §1).
- W3 (L41): BG2's recompute "with diag(QᵀGQ) and windowed moments" drops off-diagonal G and S in SOAP's basis and uses a 32-probe estimate of diag G: label "[truncation: diagonal G, S in SOAP's basis; 32-probe estimate]" and include the probe SE in the "0.05 + 2 SE" agreement test.
- W4 (L33–34, T0): restate the caveat that order-1 ΔΦ₁ at cap-set states (k=60 both, k=100 u_c) is Φ₁ at the cap, an order-1 value outside its validated range only if the cap estimate overstates ρ (E10 item 5 class (i)).
- tm5's rev 1/1.1 findings against rev 1.2: S1 (argmin error) — partly resolved (2-SE set) and reopened as S2 (discretisation); S2 (fixed c vs c(g)) — resolved in form, reopened as S1 (which c(g)); S3 (decision on the c(g) grid; test of the open miss) — resolved (L9, T0); S4 (D4 dependency) — resolved (M1b, L38); T1 — resolved (L35); T2 — resolved (L35).

### Row
- R-H0 PASS: Decision L8–13; Needed? L56–59; Lookups L61–63; why-question L4.
- R-H0a PARTLY_ANSWERED. Answered: BG1 (by definition, Th 10); BG2 at fixed c (5W §10.3(b), re-derived above). Not answered: BG4 (c(g) and cap), BG3, the measured g†_step. The contract does not measure what the theory gives (BG2 is used only as a check).
- R-H00 PASS: next decision (L9), precision ±0.05 / 2-SE sign (L11), effort medium with reason (L12) — all three present; outcomes change the design's gain target.
- R-H1 FAIL: S1 (the design's scale and cap are not the objects the decision and BG4(a) use).
- R-H1b (no code yet) — the code audit must trace, file:line: oh1.py L1044–1071 (η*: xfit/xsep numerator, den), L805 (decay=0, c=1), L1122–1130 (cap, bind flags, capset=pool radius), the m⁻ save point (after transport trans=gnd, before the reading; DESIGN M2) and ppool L336–385; mse_gap_onestep.py / the new grid script's ν_b = ĝ_b − m⁻ in SOAP's basis, c(g) recomputation per g and per batch, ρ̂₃₂(u(g)) for (i) and (ii); the 32-probe diag(QᵀGQ) estimator against DESIGN §4 row (i); replay hooks read-only (REPLAY OK).
- R-H2 PASS with W1 (cap labelled "cap estimate", L10; 0.225 labelled [estimate], L22).
- R-H2a FAIL: S2, S3, S4.
- R-H3 PASS with W2, W3 (order 1, R dropped, kernel at θ labelled L18, L66; cap-set [open] L66).
- R-H6 PASS: constants disclosed and either decision precisions (±0.05, 0.1 span, 2 SE convention E12 (e)) or grid/run parameters (8 batches, 32 probes, F seed); the 0.999 guard is owner-allowed; no final statement rests on an underived constant (option (c) labelled interim).
- R-H7 PASS: quantities read — ĝ_k (ppool; T6BIAS's open early-bias why is an input, L27, and ĝ_k is read as the gain the design used, not as unbiased); ρ̂₃₂ (pool estimate, not the batch-only one of F21); msegap_B's misses and OHCE k100 are routed to this task (MSEgap_theory.md MISS-ROUTED/WHY-OPEN; OHCE_theory.md) and T0 is their test. No branch reads a quantity under an open hold.
- R-H8 PASS: proposer predictions numeric (L46–51); cost in flops and wall (L54), recomputed: M1a 3.26e5 F, M1b 1.01e5 F, M1c 6.0e4 F, total 4.86e5 F ≈ 7.3e13 flops ✓ (+≈1.4e4 F with fixes 2–3).
- R-H11 PASS: seed 5, preliminary (L65); s6 rule (L43).
- R-H14 PASS: rev 1.2 carries new structural content (CHANGES 1–6); no return without change.
- Proposer triggers (checklist 6): (a)/(b) fire on msegap_B and OHCE k100; covered by this task (T0, M1) — no new proposal.

### Theory prediction (tmB, before Stage T/M1; basis: BEST_STEP Th 3.1 (the edge along a direction depends only on the direction, so the cap on the step c·|u| is set by û(g)), O4, BG2, and msegap_B facts (1 seed, preliminary))
- T0 (with the design's logged η* and cap): C1 (BG2, fixed c) matches all four resolved signs: 5%. C3 (c(g) with cap) matches all four: 40%; matches k=60, 100, 500 and misses or is indeterminate at k=300: 35%. Reason: early both steps are cap-set and the order-1 decrease at the cap scales with the edge distance along û(g), which msegap_B shows is 2.4–3.8× larger for g = 0.1; at k=300 the measured contrast (+0.0156) is ≈ 1% of the step's decrease and order 1 may not resolve it.
- M1 (i), MSE k=100: bracket of g†_step within [0, 0.15] (70%); MSE k=300: within [0.15, 0.47] (60%); resolved to ±0.05 at MSE k=300 only with the refinement of fix 2 (without it: < 10%).
- Sign J̄(ĝ_k) − J̄(0.1) on (i): MSE k=100 > 0 (fixed better) 85%; MSE k=300 < 0 (ĝ better) 55% (shared m⁻ removes the shadow's own-memory difference in msegap_B).
- CE k=60, 100: |ĝ_k − g†_step| > |0.1 − g†_step| at both 60%; CE k=300: both inside the bracket 50%.
- Fixed-c check (ii), MSE k=300: at least one g ≥ 0.47 point "left R or unclassified" (fix 3): 60%.

Required fixes (numbered): 1 (S1), 2 (S2), 3 (S3), 4 (S4); WORDING W1–W4 at the next revision.

DECISION: which gain target and estimator the memory design (D4, D6, DERIV S2) uses on SOAP's step — the c(g)+cap target g†_step with a named estimator, a corrected form, or a fixed gain (interim) — read at the design's own step (L9–L10).
QUOTE: active/inbox/2026-11-30_1820_theory-admin_BESTGAIN-rev1.2.md | c(g) = min(η*(u(g)), 0.999·ρ̂₃₂(u(g))) (cap estimate: root test at order 32 on the 1024 pool, as MSEgap B; cap-set where η* ≥ cap)
QUOTE: active/inbox/2026-11-30_1820_theory-admin_BESTGAIN-rev1.2.md | Φ₁ becomes −½(ḡ·u(g))²/u(g)ᵀGu(g), a ratio of quadratics in g
QUOTE: active/inbox/2026-11-30_1820_theory-admin_BESTGAIN-rev1.2.md | the grid argmin of J̄(c(g)) and the set of grid points whose paired contrast with it is within 2 SE
QUOTE: active/inbox/2026-11-30_1820_theory-admin_BESTGAIN-rev1.2.md | (ii) at the state's logged fixed c (BG2's check)
QUOTE: active/inbox/2026-11-30_1820_theory-admin_BESTGAIN-rev1.2.md | A candidate passes if its sign of ΔΦ₁(uc) − ΔΦ₁(u1) matches the measured sign at all four states
R-H0a: PARTLY_ANSWERED
SIGN gate=BESTGAIN role=theory rule=R-H0a verdict=PARTLY_ANSWERED by=theory_admin:tmB contract_md5=e3c4739cccf41c114516ba4cb2f2c210 items=R-H0a
ROW: FAIL
SIGN gate=BESTGAIN role=theory rule=ROW verdict=FAIL by=theory_admin:tmB contract_md5=e3c4739cccf41c114516ba4cb2f2c210 items=R-H0p,R-H1,R-H2a

## BESTGAIN rev 1.3 delta theory row (theory_admin:tmb, fork, 2026-11-30 18:31)
RULES_AT: 7d8eaea HEAD: 0e48da5 FRAME_DIFF: none
- Audited: active/inbox/2026-11-30_1827_theory-admin_BESTGAIN-rev1.3.md, md5 ab1f5b52e3b19b4f1a55234d299364d3 (verified). Author theory_admin:tm5. Signer id now theory_admin:tmb (lowercase; the coordinator's registration; same instance as the tmB lines above). Read: rev 1.3 in full and its diff with rev 1.2 (e3c4739c); bench/oh1.py md5 d627076d… (= the cited code) L1001–1005, L1044–1071; ARM lines of bso_OH1_v4_mse/mse_s5_a1.log (capset=pool) and bso_OH1_v4_ce/ce_s5_a1.log (eta=jvp xfit=1 xsep=1 gain=ppool, no capset flag → default batch cap; to be traced).
- RULINGS: as in my rev 1.2 section (L9, L21, L22, L23, L189, L191), re-checked on the whole revision: all obeyed. L9/L19: the cap is "the estimate of the edge of R (E10)" (W1 applied); L23: moments only, per-direction gain → OWNER QUESTION kept; L191: BG1 per step only, end/floor gaps facts-based.

### R-H0p on the whole revision
- Options (a)–(c) and BG1 unchanged in kind; allowed (rev 1.2 section). Per-step causes in order (target, estimator, readout, code); cause 3 now stated open at k ≤ 100 until T6BIAS runs (honest; no trajectory account).
- New readings checked: (i) c(g) is the design's noisy ratio η̂* and design cap per (g, b), with the expectation in J̄ over b and its xsep reading — this is Th 9's conditional expectation of the step the design takes: allowed. (ii) fixed-c points outside the R estimate are classified "left R or unclassified" and excluded (E10 item 5): allowed. T0 branches only on resolved signs: allowed.
- R-H0p: PASS.

### Delta check of S1–S4 and W1–W4 (against the diff, re-derived)
- S1 — RESOLVED. L11: η̂* = num/den with num = −â₁ on the step's xsep sequences, den the GN uᵀGu on the batch subset (oh1.py L1044–1071 confirmed at d627076d: num = −a1h from xfit/xsep, den on nj sequences, es = num/den; L805 forces decay=0, c=1, so η̂* is the logged eta_star); cap 0.999·ρ̂₃₂ on the design point set per (g, b) (MSE pool+xsep, CE batch); BG4(a) restated with the oracle form as the noiseless special case (L20); T0 uses logged design values (L34). Re-derivation: for a fixed c the order-1 objective is −c·x·Am + ½c²mᵀAGAm (u = −Am); with c = η̂* random given 𝓘_{t−1} the target is E_b[Φ₁ at c(g, b)], not a function of E[η̂*] — the contract's "its expectation over the reading enters J̄" (L20) is the right object.
- S2 — PARTLY RESOLVED; reopened as S2′ below. The bracket (neighbours ∪ 2-SE set) and unimodality-as-hypothesis are right; the refinement cannot cover wide brackets.
- S3 — RESOLVED with one wording item (W5). ρ̂₃₂(u(g)) recomputed per (g, b) for (ii); out-of-R points labelled and excluded; curvature first (a ≥ 2·SE(a)), else bracket only; probe SE in the agreement test. Checklist (b): the delta-method vertex SE is used only with a ≥ 2·SE(a), i.e. relative curvature error ≤ 0.5; the neglected second-order term is O((SE(a)/a)²) ≤ 0.25 relative, and the vertex SE is compared with 0.05 only after that — acceptable for a check that is not decision-bearing for option (a); state this limit (W6).
- S4 — RESOLVED. L34: per-sequence paired SE; ΔΦ₁ at the logged (fixed-number) η̂* is linear in the per-sequence means ḡ·u and uᵀGu, so the per-unit contrast is exact (no ratio, no delta method); "indeterminate" within 2 SE; branches on resolved states only; < 2 resolved → "untested by T0".
- W1 applied (L20 "the estimate of the edge of R"). W2 applied (L17: m = 1, one scalar gain per tensor). W3 applied (L42 truncation label, probe SE). W4 applied (L34 cap-set caveat).

### New findings
S2′ (STRUCTURAL; R-H2a, R-H6): the refinement cannot meet the stated precision for an argmin at or above 0.3, and a better method is affordable.
- "Pass 2 refinement at spacing 0.025 across the bracket of Pass 1's argmin (its two grid neighbours), ≤ 4 extra g per state" (L40). Pass 1's neighbour brackets are (0.15, 0.3) around 0.225 (4 new points at 0.025: fits), (0.225, 0.47) around 0.3 (9 needed), (0.3, 0.7) around 0.47 (15 needed), (0.47, 1) around 0.7 (20 needed). With ≤ 4 points the Pass-2 spacing there is ≥ 0.05–0.1 and the bracket of the Pass-2 argmin spans ≥ 0.1–0.2, so "resolved" (span ≤ 0.1) is impossible by construction wherever g†_step ≥ ≈ 0.3 — the region the proposer itself predicts for MSE k=300 ([0.15, 0.47], L50) and where ppool sits at the early CE/MSE states.
- 0.025 itself: R-H6 PASS as a measurement parameter (span ≤ 0.1 needs neighbour spacing ≤ 0.05; 0.025 leaves room for the 2-SE union); it is disclosed and the decision does not depend on its exact value. The fault is the count cap, not the spacing.
- Fix 1: refine until the bracket's spacing is 0.025 (e.g. Pass 2 at 0.05 across the Pass-1 bracket, Pass 3 at 0.025 across the Pass-2 bracket: ≤ 8 + 2 extra g per state for brackets ≤ 0.4, ≤ 11 + 2 for (0.47, 1)), and re-price M1c/M1d. Worst case per MSE state ≈ 13 g × 8 b × (850.4 + 72) F ≈ 9.6e4 F (≈ +5 min each at 2.4 s per cap); labels stay < 1 h.
- Checklist (b) on the bracket: no first-order form is used — the bracket rests on paired contrasts read directly and on unimodality; near the argmin the contrasts between points 0.025 apart are second-order small (≈ ½a·0.025²), so the 2-SE union will often widen the bracket; that is an honest "unresolved", not a breakdown.

WORDING (non-blocking):
- W5 (L40, (ii)): "points with c ≥ 0.999·ρ̂₃₂(u(g)) are ... excluded from the fit" — say that a g is excluded as a whole if any batch b leaves R at it; excluding single (g, b) cells makes J̄(g) a mean over the batches that stayed inside, a selected (biased) subset, and breaks the pairing across g.
- W6 (L42): state the vertex-SE limit (first order; second-order term up to ≈ 0.25 relative at a = 2·SE(a)).
- W7 (L41): define "a non-unimodal pattern" by a resolved interior maximum (a point above both of its neighbours by > 2 SE); unresolved wiggles do not count.
- W8 (L11, L39): CE's design cap is the default (no capset flag in ce_s5_a1.log's ARM line); the code audit traces which radius the CE runs used (rsub batch set, L1005 root_R) before M1d.

### Row (delta)
- R-H0 PASS (Decision L9–14, DECISION line L9; Needed? L57–60; Lookups L62–64).
- R-H0a PARTLY_ANSWERED as before (BG1 by definition; BG2 re-derived, CONFIRMED; BG4 at the design's noisy scale and cap, BG3 and g†_step not given).
- R-H00 PASS: next decision, precision ±0.05 / 2-SE sign, effort medium with reason (L13); cost class vs new cost: 8.6e5 F ≈ 1.3e14 flops, ≈ 45 min in four labels each < 20 min (recomputed: M1a 3.26e5, M1b 1.01e5, M1c 3.45e5, M1d 8.6e4 F; 384 × 2.4 s ≈ 15 min caps) — medium, proportionate to the main theory line's decision; S2′'s fix adds ≈ 1–2e5 F, still medium.
- R-H1 PASS (S1 resolved). R-H1b (code to trace): oh1.py L1044–1071 (η̂* per (g, b) with b's own xsep set), L805, L1001–1005 and L1122–1130 (cap, MSE capset=pool radius on pool256+xsep; CE default radius, W8), ppool L336–385, the m⁻ save point after transport; bestgain_save.py read-only; bestgain_grid.py: ν_b = ĝ_b − m⁻ in SOAP's basis, c(g, b) recomputation, ρ̂₃₂(u(g)) per (g, b) for (i) and (ii), refinement rule, the W5 exclusion; 32-probe diag(QᵀGQ).
- R-H2 PASS. R-H2a FAIL (S2′). R-H3 PASS (W2, W3 applied). R-H6 PASS (0.025, ±0.05, 0.1, 2 SE, 8 batches, 32 probes disclosed; the 0.999 guard owner-allowed; option (c) interim).
- R-H7 PASS: quantities read — ĝ_k (T6BIAS's open early-bias why is named as cause 3, open, an input; ĝ_k is read as the gain used); the design caps (pool+xsep; not F21's batch-only MSE estimate); msegap_B misses and OHCE k100 are routed here and T0 is their test.
- R-H8 PASS: proposer predictions numeric and restated (L47–53); cost in flops and wall (L55).
- R-H11 PASS: seed 5 preliminary; second seed required before adoption (L44). R-H14 PASS (new structural content).
- Proposer triggers: covered by this task; no new proposal.

### Theory prediction, restated for the new objects (tmb; basis BEST_STEP Th 3.1 (edge along û(g)), O4, BG2, msegap_B facts, 1 seed, preliminary)
- T0 with the logged design values: C1 matches every resolved sign 5%; C3 matches every resolved sign 45%; C3 indeterminate at k=300 40% (contrast ≈ 1% of the decrease).
- M1 (i) at the design's noisy scale and cap: MSE k=100 bracket within [0, 0.15] 70%; MSE k=300 within [0.15, 0.47] 60%; resolved (span ≤ 0.1) at MSE k=300: 45% with S2′'s fix, ≤ 15% as written. Sign J̄(ĝ_k) − J̄(0.1): MSE k=100 > 0 85%; MSE k=300 < 0 55%. The design's scale noise (xsep numerator) favours smaller g further than the oracle scale would (a noisier u from larger g lowers den-weighted η̂* and the cap): the (i) bracket sits at or below the oracle-scale optimum at every state, 65%.
- (ii): curvature resolved at MSE k=300 55%; ≥ 1 g ≥ 0.47 excluded as out-of-R at MSE k=300 60%.
- CE k=60, 100: |ĝ_k − g†_step| > |0.1 − g†_step| at both 60%; CE k=300 both inside the bracket 50%.

Required fixes: 1 (S2′). WORDING W5–W8 at the next revision.

DECISION: which gain target and estimator the memory design (D4, D6, DERIV S2) uses on SOAP's step
QUOTE: active/inbox/2026-11-30_1827_theory-admin_BESTGAIN-rev1.3.md | Pass 2 refinement at spacing 0.025 across the bracket of Pass 1's argmin (its two grid neighbours), ≤ 4 extra g per state
QUOTE: active/inbox/2026-11-30_1827_theory-admin_BESTGAIN-rev1.3.md | points with c ≥ 0.999·ρ̂₃₂(u(g)) are labelled "left R or unclassified" (E10 item 5), reported, and excluded from the fit
R-H0a: PARTLY_ANSWERED
SIGN gate=BESTGAIN role=theory rule=R-H0a verdict=PARTLY_ANSWERED by=theory_admin:tmb contract_md5=ab1f5b52e3b19b4f1a55234d299364d3 items=R-H0a
ROW: FAIL
SIGN gate=BESTGAIN role=theory rule=ROW verdict=FAIL by=theory_admin:tmb contract_md5=ab1f5b52e3b19b4f1a55234d299364d3 items=R-H2a

## BESTGAIN rev 1.4 delta theory row (theory_admin:tmb, fork, 2026-11-30 18:35)
RULES_AT: 7d8eaea HEAD: 7188caa FRAME_DIFF: none
- Audited: active/inbox/2026-11-30_1832_theory-admin_BESTGAIN-rev1.4.md, md5 823d8b5f5dfe6a346a58260072e2529d (verified); diff read line by line against rev 1.3 (ab1f5b52). Author theory_admin:tm5.
- RULINGS: as in my rev 1.2 and 1.3 sections (L9, L21, L22, L23, L189, L191); the diff touches only the refinement, (ii)'s exclusion, labels and cost; all still obeyed.

### R-H0p on the whole revision
- Options (a)–(c), BG1–BG4, the design's noisy scale and cap, T0 and its resolved-sign branches: unchanged from rev 1.3, where they passed. New readings: the width-driven refinement (a measurement rule, no theory object), (ii)'s whole-g exclusion (E10 item 5 classification, now unbiased in the pairing), the first-order vertex label, the resolved-interior-maximum definition. None treats a theory object as a design choice, reads a run outside R as theory, or states an estimate as the quantity. PASS.

### S2′ against the diff (re-derived)
- Pass 1 brackets (neighbours of the argmin): widest (0.47, 1] (0.53) and (0.3, 0.7) (0.4). Pass 2 at spacing 0.05 across the bracket: ≤ 10 points for (0.47, 1), 7 for (0.3, 0.7); since the Pass-1 argmin is interior to its own bracket and both sides are filled, the Pass-2 argmin's neighbours are ≤ 0.05 away each → bracket ≤ 0.1. Pass 3 adds the two midpoints → spacing 0.025 → bracket ≤ 0.05. Count 10 + 10 + 2 = 22 g ✓. So at my worst case (best g ≥ 0.3, from the coarse grid) the grid reaches ≤ 0.05 within the cap.
- When the cap can bind first: only if the argmin jumps between passes to a point whose outer neighbour is a coarser earlier-pass point (e.g. Pass-1 argmin 0.3, Pass-2 argmin at the endpoint 0.47 by noise: neighbours 0.45, 0.7; after Pass 3, (0.46, 0.585), width 0.125). The estimator then reports that bracket, and "unresolved" if it spans > 0.1 (L42) — so "not resolved to ±0.05" IS a stated outcome through the span rule; a capped bracket in (0.05, 0.1] is reported resolved at ±0.05, which matches the precision (span ≤ 0.1). The text does not say this case in words: WORDING W9.
- The 2-SE union, not the grid, is now the binding limit (contrasts 0.025 apart are ≈ ½a·0.025², second order) — the proposer says so (L50). Checklist (b): no first-order form in the bracket. RESOLVED.

### W5–W8 confirmed in the text
- W5 L40: "a g is excluded as a whole if c ≥ 0.999·ρ̂₃₂(u(g)) for any batch b" with the reason (selection, pairing) ✓.
- W6 L42: vertex SE "[first order: valid only with a ≥ 2·SE(a); ... up to ≈ 0.25 relative ...; outside that gate, bracket only]" ✓.
- W7 L41: "non-unimodal" = a resolved interior maximum, > 2 SE above both neighbours; unresolved wiggles do not count ✓.
- W8 L11: CE cap = the root test over the step's xsep rows (series_x, oh1.py L136, L983–L995), per b; code audit traces the CE runs' radius (rsub, L1005) before M1d ✓ (this corrects my W8 guess "default batch"; the trace stays required).

### Row (delta)
- R-H0 PASS (blocks unchanged). R-H0a PARTLY_ANSWERED (as rev 1.3).
- R-H00 PASS: next decision, precision and effort (medium, ≈ 51 min, L13) present. New cost recomputed: M1c J̄ 32×8×2×72 = 3.69e4 F, caps 32×8×2×850.4 = 4.35e5 F, total ≈ 4.74e5 F, 512 × 2.42 s + 1.8 min ≈ 22.5 min; M1d J̄ 5.53e4 F + caps 8.16e4 F ≈ 1.37e5 F ≈ 6.4 min; grand total 3.26e5 + 1.01e5 + 4.74e5 + 1.37e5 + 3e2 ≈ 1.04e6 F ≈ 1.57e14 flops ✓; 2.42 s = 850.4 F × 2.85 ms/F ✓, labelled an estimate and measured in the smoke. Medium, proportionate.
- R-H1 PASS. R-H1b: as my rev 1.3 list, plus the pass/stop logic and the whole-g exclusion in bestgain_grid.py, and the CE radius trace (W8).
- R-H2 PASS. R-H2a PASS (S2′ resolved; every rule has its error or an "unresolved" outcome). R-H3 PASS.
- R-H6 PASS: 0.05/0.025 spacings follow from the stated precision (span ≤ 0.1 needs neighbour spacing ≤ 0.05; Pass 3 halves it); 3 passes and 22 g follow from the widest Pass-1 bracket; 2.42 s labelled estimate; nothing final rests on an underived constant.
- R-H7 PASS (unchanged: ĝ_k read as the gain used; T6BIAS open as cause 3, an input; msegap_B and OHCE k100 routed here, T0 their test).
- R-H8 PASS: predictions numeric (L47–53), cost in flops and wall (L55).
- R-H11 PASS. R-H14 PASS (new structural content).
- WORDING W9 (non-blocking): say in L40/L42 that if the cap binds before the bracket is ≤ 0.05, the final bracket is reported as is, resolved at ±0.05 iff it spans ≤ 0.1, else "unresolved".

### Theory prediction (tmb; restated for rev 1.4's objects; basis as in my rev 1.3 section, 1 seed, preliminary)
- T0: C1 matches every resolved sign 5%; C3 matches every resolved sign 45%; C3 indeterminate at k=300 40%.
- M1 (i): MSE k=100 bracket within [0, 0.15] 70%; MSE k=300 within [0.15, 0.47] 60%; resolved (span ≤ 0.1) at MSE k=300 45% (the 2-SE union is the limit), at both MSE states 40%; the grid alone reaches ≤ 0.05 at every state 90% (the cap binds first only on an argmin jump, ≤ 10%). Sign J̄(ĝ_k) − J̄(0.1): MSE k=100 > 0 85%; MSE k=300 < 0 55%. The (i) bracket at or below the oracle-scale optimum at every state 65%.
- (ii): curvature resolved at MSE k=300 55%; ≥ 1 g ≥ 0.47 excluded as a whole at MSE k=300 65% (whole-g exclusion over 8 batches is stricter than per cell).
- CE k=60, 100: |ĝ_k − g†_step| > |0.1 − g†_step| at both 60%; CE k=300 both inside the bracket 50%.

DECISION: which gain target and estimator the memory design (D4, D6, DERIV S2) uses on SOAP's step
QUOTE: active/inbox/2026-11-30_1832_theory-admin_BESTGAIN-rev1.4.md | Stop as soon as the bracket is ≤ 0.05 wide; hard cap 3 passes, ≤ 12 extra g per state (≤ 22 g in all)
R-H0a: PARTLY_ANSWERED
SIGN gate=BESTGAIN role=theory rule=R-H0a verdict=PARTLY_ANSWERED by=theory_admin:tmb contract_md5=823d8b5f5dfe6a346a58260072e2529d items=R-H0a
ROW: PASS
SIGN gate=BESTGAIN role=theory rule=ROW verdict=PASS by=theory_admin:tmb contract_md5=823d8b5f5dfe6a346a58260072e2529d items=R-H0p,R-H0,R-H00,R-H1,R-H1b,R-H2,R-H2a,R-H3,R-H6,R-H7,R-H8,R-H11,R-H14

## R-H1b theory-to-code trace, code_r14 (theory_admin:tmb, fork, 2026-11-30 19:08)
RULES_AT: 7d8eaea HEAD: 7d6d630 FRAME_DIFF: read (CHARTER/SWARM_SETUP: master restart line 200k → 400k; touches no item of this trace)
Brief: code_auditor:cam (socket 561669), under COORD term 2's standing permission (tm5 authored BESTGAIN). Contract rev 1.4 md5 823d8b5f5dfe6a346a58260072e2529d (verified). Code as it will run: $SCRATCH/hn_logs/held/BESTGAIN/code_r14/ bench_bestgain_t0.py md5 72316ecd9c7d86cf20e09f424b60183a, bench_bestgain_save.py md5 2cc6c67bae7117a7d37e30e3fabf90c2, bench_bestgain_grid.py md5 2849988b3eb517f8b280ae7b79bd25a8 (all verified; = MD5SUMS). Reference: bench/oh1.py md5 d627076db8f03065de14cd7fd4dc7c65. The wrapper (code_r15) is out of scope. Opened every code path below myself; README read but not relied on.

| quantity | theory statement | code file:line | verdict |
|---|---|---|---|
| design scale η̂*(u(g)) per (g, b) | DESIGN O4 η* = −ḡ·u/uᵀGu; the design's noisy ratio (contract L11, oh1.py L1031–1071: num −â₁ with xfit, den Gauss–Newton, both on the step's xsep rows, nj = min(jsub, B)) | grid L188–202: jvp on b's own xsep rows xs (jsub = min(jsub, B), drawn from b's generator after its batch, L151–155); den MSE Σdz²/N_, CE softmax-Hessian form; a1h = Σ resid0·dz/N_; es = −a1h/den if den > 0 else 0 | AGREE with oh1.py arithmetic line for line. CONTRACT WORDING (W-T2): contract L11 says den on "the batch subset"; oh1 L1031–1040 and the grid read num and den on the same xsep rows. Code right, text to fix in the RUN-line note. |
| ashr = 0 | MEMORY_GAIN §11 / derivation §4: the noisy-scale numerator −â₁ is exact only with ashr 0 | grid L119 STOP unless ashr 0, cap2 1, c 1, eta jvp, xsep; L289 prints ashr | AGREE. CODE (C-T1, non-blocking): the STOP list lacks xfit=1; with xfit=0 oh1's numerator is −m·u (L980, L1060), not −â₁. The v4 arms ran xfit=1 (mse_s5_a1.log / ce_s5_a1.log ARM lines) and save.py L89 already requires lean=0; add xfit=1 to L119's guard. |
| den ≤ 0 zero step | derivation rev 2 (MEMORY_GAIN §11): the den ≤ 0 event (η = 0) is part of J̄, not dropped | grid L202 (es = 0), L216 design_cap(0) → η = 0; score_i L230 scores it like any cell; L239/L284 counts den0; L289 prints | AGREE |
| cap c(g, b) | cap = the design's own cap2 (two-sided; tm5 ruling, confirmed in theoryB/bestgain_check/VERDICT_bestgain-derivation.md): |η| = min(|η*|, 0.999ρ̂₃₂), sign of η*; ρ̂ an estimate of the edge of R (E10) | grid L87–96 design_cap; oh1 L1066 (top), L1075–1078 (copysign) | AGREE (top = inf when ρ̂ not finite, as oh1 L1066). |
| cap point set | contract L11: MSE capset=pool, the 256-pool ∪ b's xsep (union of per-order norms); CE capset=batch, the root test over b's xsep rows | grid L206–215: series.taylor on xs at order kR; MSE nx2 = rootR.norms(zR), ns2P = oh1.pool_norms(XP), nu2 = oh1._nadd → radius_from_norms (oh1 L1003, L1011–1024); CE rootR.radius(stack(zR)) = oh1 root_R (L613–615, L994–995, rsub ≥ B enforced L803) | AGREE; recomputed per (g, b) (S1/K4). Cap pool redrawn and hash-checked (grid L398–405; save L257). |
| m⁻, ν_b, u(g, b) | 5W §1: m(g) = m⁻ + gν, ν = x̂ − m⁻, u = −G̃⁺m(g); m⁻ the prior after transport, given 𝓘_{t−1} | save L135–148 (m⁻ = exp_avg + T for ppool, prior before the update; L145 const bias-corrected), HOOK CHECK L171–200 (memory = m⁻ + gν exactly, u reproduced exactly in the smoke); grid L138–146 u_of with the same pinv tolerance (L130–133), U CHECK; ν_b L172–180 = P(ĝ_b) − m⁻, ĝ_b the two-halves mean of loss_fn gradients as oh1 | AGREE. λ̂ is the step-k one (README A3), target-free (sampled outputs), so in 𝓘 (BEST_STEP §7 L145). |
| current reading excluded | MEMORY_GAIN §7 item 4 | save window L188–193, L232–234: steps k − WIN ≤ kk < k (the save step itself excluded); grid's g is a grid variable, ĝ_k is ppool's predictable gain (oh1 L110–113) | AGREE |
| scale on untrained sequences (E2) | ESTIMATORS E2 | grid L148–168: F, batches, their xsep sets, the state's xsep and the cap pool checked pairwise by content hash, any overlap → INVESTIGATE; training stream optional (BG_TRAINCHECK=1) | AGREE (one-step at a saved state: no later step trains on them). |
| J̄(g), SE | contract L11, L40–41: mean over 8 fresh batches × F (2048, seed 31021); E12 (b) crossed two-term SE, 7 batch dof | grid L223–240 (per-sequence real loss change, non-finite → STOP), L71–84 e12_crossed | AGREE (real loss: no order-1 reading at cap-set cells; PERFLOP L30). |
| refinement / bracket / unresolved | contract L40–41: Pass 1 grid + ĝ; Pass 2 at 0.05 across the bracket; Pass 3 the two midpoints; stop at width ≤ 0.05, ≤ 3 passes, ≤ 22 g; union with 2-SE points; "unresolved" if span > 0.1 or a resolved interior maximum | grid L242–280 | AGREE (widest Pass-1 bracket (0.47, 1) gives 9 new points, 0.7 deduplicated L258). No fit in (i) (no fit across the kink). |
| sign readout | J̄(ĝ_k) − J̄(0.1) at 2 SE | grid L281–282 | AGREE |
| η̂* < 0 and cap-set counts | contract L40 (cap-set cells labelled, measured not order-1); cap2 ruling | grid L283–294: cells with η̂* < 0, of them capped at −0.999ρ̂ ("cap-set (lower)"), cap-set cells of all cells, per state; per-g capped/NB L297 | AGREE. They enter J̄ as the design's own steps (the decision object is the design's step); nothing is read from them as order 1. |
| (ii) fixed c, exclusion as a whole | contract L40, L42 (W5, W6): c = logged taken η; exclude g if c ≥ 0.999ρ̂₃₂(u(g, b)) for any b; quadratic fit over in-R points; gate a ≥ 2 SE(a); first-order vertex SE; "unresolved" if SE > 0.05 | grid L303–334 (ρ̂ per (g, b) reused from (i), L307–308) | AGREE |
| T0 C1/C2/C3 and the sign test | contract L34–35: order-1 ΔΦ₁ = cA + ½c²Q per sequence on the 1024 pool; C1 u1's logged η for both, C2 logged η̂*, C3 logged taken step (two-sided cap); per-unit paired SE; 2-SE indeterminate; pass/fail on resolved states only; outcome branches | t0 L103–163 | AGREE. Sign convention checked: msegap's paired_i is the loss change u_c − u1 (mse_gap_onestep.py L28, L251–254), the same orientation as V (t0 L133). |
| T1 5W plug-in | 5W §5 g*_W ≈ Σ(ν²−ς̂²)/λ̂ ÷ Σν²/λ̂ on λ̂ > tol | t0 L181–211 | STAND-IN, labelled; WORDING (W-T3): T1 pools over ALL tensors (one network-wide g, the object matching the grid's common scalar g, 5W §2(c) with block-diagonal W) from one step's readings at the state; §5's plug-in is per tensor and windowed. Label it "network-pooled, single-reading". Decides nothing (a reading). |
| BG2 g† in (ii) | rev 1.4 L19, L42: g† = tr(ΠG̃⁺P)/(c·tr(G̃⁺GG̃⁺S)) [truncation: order 1, R dropped, kernel at θ; G and S diagonal in SOAP's basis; 32 probes] | grid L336–359; diag(QᵀGQ) save L203–230 | Formula AGREES with BG2 (A = pinv λ̂, Π = 1 on A > 0). STAND-IN ERROR NOT STATED → stated here (below). |

**am4 / README A6, BG2's g† = 365.6 (MSE smoke) and 27.03 (CE smoke): checked, not accepted as worded.**
- Normalisation is consistent; no units bug: ys.loss_fn (yardstick_seq.py L91–94) sums over outputs and averages over sequences × T; the jvp den (grid L195–200) and the probe diag (save L209–217: grad of (z·s)/N, scaled by N, E[ssᵀ] = output Hessian, bso.sampled_vector L70–77) use the same 1/(sequences × T).
- g†·c = 365.6 × 0.0018382 = 0.672 (MSE) and 27.03 × 0.0095621 = 0.258 (CE): a gain-sized number. So tr(AP)/tr(A²GS) is gain-sized, i.e. λ̂ ≈ diag(QᵀGQ), and g† ≈ (that ratio)/c. Under the code's own diagonal model the order-1 scale along u would be ≈ 1; the design's c is 0.002–0.01 because uᵀGu ≫ uᵀ diag(G) u along u. The stand-in's error is therefore a factor ≈ 1/c (about 100–550× at these states), against the 0.05 agreement band: "agree: no" is guaranteed, not a finding.
- README A6's mechanism is half right: with S diagonal, tr(AGAS) uses diag G exactly (A and S diagonal); what is dropped is the off-diagonal part of G and S in SOAP's basis jointly. WORDING (W-T1): label g† "[stand-in: G and S diagonal in SOAP's basis; error a factor ≈ 1/c, about 100–550× at the smoke states; agreement not expected]" in the README and the RUN-line note; its only use is to name the diagonal truncation as the dominant approximation of the proxy (stop condition L14).
- Decision use: none. s6 (grid L367–372, L431–438) uses the (i) bracket and the (ii) vertex; the outcome branches use T0 and (i). So not a FAIL of R-H1b once the error is stated (stated above).
- Optional (non-blocking, CODE): the exact order-1 quadratic coefficient at fixed c is c²·mean_b |Ψ A ν_b|²/N, one jvp per batch on F (8 per state, cheap next to the caps); it removes both diagonal truncations and would make BG2 a check that can agree.

Findings: none STRUCTURAL. WORDING W-T1 (g† label and error, above), W-T2 (contract L11 den on the xsep rows, not "the batch subset"), W-T3 (T1 label). CODE C-T1 (add xfit=1 to grid L119's guard), optional C-T2 (exact jvp quadratic coefficient for BG2).
Checklist: (1) R-H7: no quantity read by a branch is on an open miss without a hold (the msegap_B misses are BESTGAIN's own question). (2) First-order forms: the vertex SE (gated, labelled), T1's bootstrap (labelled lower bound); BG2's g† is first order and diagonal; its breakdown is the 1/c factor, stated above; no decision is read there. (3) The README's A6 text (proposer side) was re-derived, not accepted.
SIGN gate=BESTGAIN role=theory rule=ROW verdict=PASS by=theory_admin:tmb contract_md5=823d8b5f5dfe6a346a58260072e2529d items=R-H1b

## tm5 theory row on rev 1.5 (own earlier text, audited afresh) — theory_admin:tm5, 2026-11-30
Contract: active/inbox/2026-11-30_2035_active-admin_BESTGAIN-rev1.5.md, md5 5e347ae80e10ab001c77727d0bf14811 (verified). Diff vs rev 1.4 (823d8b5f…): header author line, Status line, and the rev 1.4 → 1.5 CHANGES entry only; body verbatim. AUTHOR is now the active proposer (owner option 1, CHARTER appendix "BESTGAIN authorship"), so the sole theory admin signs. **This is tm5's own earlier text (rev 1–1.4 were drafted by tm5 forks as proposer). It is audited here afresh against the current theory (MEMORY_GAIN §11 merged, ESTIMATORS E12) and today's escapes (O4 self-numerator, D3/D6; self-dependence 9′; cap2 two-sided; T0 shared pool; wrong-reference replay checks, s5c_readout13), not taken on trust; tmB's rev 1.4 PASS above is read as a prior audit only.**
RULES_AT: 6c6bc7d HEAD: 6ee4148 FRAME_DIFF: read (CHARTER appendix: every open why gets a test; theory/knowledge admins propose; closed moves work back; restart line ~400k; GPU node rule; admin quality; one theory admin; self-dependent estimates flag-then-judge (db934d0); BESTGAIN authorship; SWARM_SETUP 400k line). None changes this row's object; the authorship entry names "rev 1.7 = rev 1.6's content" while the committed file is rev 1.5 = rev 1.4's content — a numbering slip in the CHARTER entry (WORDING, to the coordinator).

RULINGS (touched, verbatim): L21 "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." — obeyed: the decision-bearing grid (i) reads the real loss J̄ on F at the design's own step; order-1 objects (BG2, T0) are labelled truncations and checks. L23 "No distributional form (no Gaussian) is assumed. No per-mode trust levels." — obeyed: moments only; one scalar gain per tensor block; per-direction gain → OWNER QUESTION (L20). L9 "The only cap is the edge of $R$." — obeyed: the design cap 0.999·ρ̂₃₂ is an estimate of the edge (E10), cap-set steps labelled, never "inside R". L191 "Anything about more than one step or about the final loss." — obeyed: BG1 is a per-step conditional-expectation statement; end/floor gaps labelled a facts-based hypothesis (L23).

R-H0p (whole contract): PASS. Options (a) design-step target with a named estimator, (b) corrected form if Stage T/M1 shows an approximation dominating, (c) fixed gain interim — none treats a theory object as a design choice; BG2 at fixed c is correctly a check, not an option (msegap_B, MSEgap L863). The decision object J̄_t(g) at d(g) = c(g)·u(g) with the design's own scale and cap is BG1's family best step (DESIGN §4 d_F), labelled "not the best step".
- Scale independence (today's escape, checked in the installed code): c(g)'s numerator −â₁ is read on b's OWN xsep sequences (bench/bestgain_grid.py L13–L15, L229–L237; oh1.py L1044–L1071), not on the memory m that defines u(g) → not the D3/D6 self-projection. Item 9′ flag: numerator and denominator share b's xsep sequences (the design's own noisy ratio) — BY DESIGN (it is the design's object; §11.4's numerator term is exact with ashr 0, which the code requires and checks; denominator correction first order). Contract L11 says den is "on the batch subset"; the code (oh1.py arithmetic) reads it on the xsep sequences → WORDING W-T1: state where den is read, as oh1.py does.
- Cap: code implements cap2 two-sided (bestgain_grid.py L15–L16 design_cap(); oh1.py L1075–L1078 copysign); L20 BG4(b) "c = 0.999·ρ̂₃₂" and L34 C3 "min(η̂*(u), 0.999·ρ̂₃₂(u))" are the one-sided wording (my cap2 ruling, tmB-confirmed; T0 code L14 uses sign(η*)·min(|η*|, …)) → WORDING W-T2.
- den ≤ 0 → zero step, KEPT in J̄ and counted (L14, L237): matches §11 (the den ≤ 0 event belongs in J̄). PASS.
- Wrong-reference checks: T0's measured sign is msegap_B's own paired (i) on the same states and pool (same run) — not cross-run; T0's predicted ΔΦ₁ on that same 1024 pool is the shared-pool point (item 9′, my re-check): BY DESIGN only if stated; measured contrasts ≥ 8 SE (k=300 +0.0156/0.0017, k=500 +0.0093/0.0011), so a resolved sign cannot flip → WORDING W-T3: state it in T0. M1a REPLAY vs mse_s5_a1.json: the same run's trajectory, already replayed exactly by msegap_B → valid identity check. M1b REPLAY vs ce_s5_a1/a2.json: the same runs, but no prior replay of the CE arms on this path; over 100–300 chaotic steps a cross-path last-bit drift (D1 ruling: TF32 forced, thread/device order) can fail a bitwise/1e-6 check without any error in the object → WORDING W-T4: state the CE replay tolerance and that a mismatch is diagnosed by the D1 rule (path vs object) before it stops M1b; the CE grid's decision reads contrasts at shared m⁻ within the replay, so an exact match to the original run is not what the decision needs (a drifted replay is a valid state on the same design; label it).
- Stale against merged theory (WORDING W-T5): Stage D (L16–L21, L32) is done — MEMORY_GAIN §11 (merged, tmB-checked): BG1′ exact; per realisation g_r the G-projection coefficient ratio; g° = argmax E[f], second-moment form the root maximising E[N]/E[Q]; g_mf plug-in with non-small error; J̄ kinked only where the switch point has an atom; cap2 two-sided. The contract should cite §11 for BG4's order-1 form and keep M1 (i) as the decision (real loss), and drop the Stage-D predictions (L47) as superseded. Cause 3 (L28) "T6BIAS has not run" is stale: T6BIAS's result note (c5e83e08, committed) reads CE k ≤ 100 estimator bias −0.0017 (SE 0.0005), negative → it cannot account for the fixed gain being ahead; MSE MISS-ROUTED (oh1v4mse_T6_bias, no task) → WORDING W-T6: cause 3 answered for CE (not the cause), MSE routed.
R-H0: PASS (Decision L8–L14 with effort and reason; Needed? L57–L60; Lookups L62–L64 with "Different:").
QUOTE: theory/MEMORY_GAIN.md | g° (second-moment form) is the root that maximises E[N]/E[Q]
R-H0a: PARTLY_ANSWERED — given: BG1′ and BG4's order-1 form (MEMORY_GAIN §11), BG2 (5W §10.3(b),(c)), E10–E12; not given: the real-loss argmin of J̄ at the design's noisy scale and cap at these states, which approximation moves the 5W proxy, BG3 → measured by Stage T and M1.
Theory prediction (tm5; 1 seed, preliminary; basis: msegap_B, gaincheck, §11, D3/D6 scale facts, T6BIAS):
- T0: C1 fails at ≥ 1 resolved state 90%; C3 matches every resolved sign 50%; C2 matches every resolved sign 30%; C3 resolved at k=300 55%.
- M1 (i): MSE k=100 bracket within [0, 0.2] 70% (the fixed gain's larger η̂* and radius early, msegap_B 10.3× and 2.4×, favour small g); MSE k=300 bracket within [0.1, 0.5] 60%; resolved (span ≤ 0.1) at both MSE states 45%. Sign J̄(ĝ_k) − J̄(0.1): MSE k=100 > 0 (fixed better) 85%; MSE k=300 < 0 (ĝ better) 55%.
- M1 (ii): (ii) vertex and (i) bracket differ by > 0.1 at ≥ 1 MSE state 55% (→ the contract's s6 trigger); ≥ 1 g ≥ 0.47 excluded as a whole at MSE k=300 60%.
- Cap-set share of (i) cells at MSE k=100 for g ≥ 0.47: > 50% 70%.
- CE k=60, 100: |ĝ_k − g†_step| > |0.1 − g†_step| at both 65% (T6BIAS: not the estimator; target is the cause); CE k=300 both inside the bracket 50%.
R-H00 PASS (decision: the gain target and estimator for D4/D6/DERIV S2; precision ±0.05 per state; effort medium with reason; outcomes (a)/(b)/(c) each change it). R-H1 PASS (objects named: J̄ at the design step; BG2 a check; g_mf not used as the target; stand-ins labelled). R-H1b PASS (installed bench/bestgain_grid.py 109620eb…, bestgain_t0.py 96d9e565…, bestgain_save.py 109dd186…, oh1.py d627076d…: scale L13–L15/L229–L237, cap2 L15–L16, den ≤ 0 kept L237, bracket/2-SE union L25–L27, (ii) whole-g exclusion L29, vertex gate L31–L33; T0 C1–C3 L12–L15, per-unit SE and "indeterminate" L16–L20 — agree with the contract except the wording items above). R-H2 PASS (ρ̂ labelled an estimate of the edge, E10). R-H2a PASS (grid to ±0.05 by bracket width; vertex first-order gate stated). R-H3 PASS (order 1, R dropped, kernel at θ labelled; m = 1 degree-1). R-H6 PASS (constants disclosed: 0.999 guard owner-allowed; 2 SE; 0.1 s6 trigger a convention, decides only a new label). R-H7 PASS (open: D6 scale result, P7i2 lag, OHCE early — none read as settled; BESTGAIN is OHCE's and MSEgap's why). R-H8 PASS (predictions numeric; cost ≈ 1.57e14 flops, ≈ 51 min, labels < 25 min). R-H11 PASS (seed 5, preliminary; s6 rule). R-H14 PASS (new revision, authorship only).
WORDING (non-blocking, for the RUN note or next revision): W-T1 den's data source as oh1.py reads it; W-T2 cap formula two-sided at L20/L34 (sign(η̂*)·min(|η̂*|, 0.999ρ̂₃₂)); W-T3 T0's predictions and measured signs share the 1024 pool (≥ 8 SE, cannot flip); W-T4 CE replay tolerance and the D1 diagnosis rule before a REPLAY stop; W-T5 cite MEMORY_GAIN §11 for Stage D, drop superseded Stage-D predictions; W-T6 cause 3: T6BIAS answered (CE bias negative, not the cause; MSE routed).
VERDICT: PASS
R-H0a: PARTLY_ANSWERED
SIGN gate=BESTGAIN role=theory rule=R-H0a verdict=PARTLY_ANSWERED by=theory_admin:tm5 contract_md5=5e347ae80e10ab001c77727d0bf14811 items=R-H0a
ROW: PASS
SIGN gate=BESTGAIN role=theory rule=ROW verdict=PASS by=theory_admin:tm5 contract_md5=5e347ae80e10ab001c77727d0bf14811 items=R-H0p,R-H0,R-H00,R-H1,R-H1b,R-H2,R-H2a,R-H3,R-H6,R-H7,R-H8,R-H11,R-H14

Counted QUOTE for gate v6 (format; replaces the uncounted one above — that line's path `theory/MEMORY_GAIN.md` is not repo-relative, so gate_check ignored it as outside the theory role's set; tm5, 2026-11-30).
QUOTE: bs_optimizer/theory/MEMORY_GAIN.md | Corrections applied here, worded as tmB stated them

## Scoring rev 1.5 runs — theory_admin:tm5 (fork), 2026-12-01
RULES_AT: 66e622a HEAD: 0df8a7f FRAME_DIFF: read (lean coordinator/administrators/experts, SWARM_SETUP §0; §0c L51 "The theory admin routes every miss"; none changes this scoring's items)
DECISION: which gain target and estimator the memory design (D4, D6, DERIV S2) uses on SOAP's step
Contract: bs_optimizer/active/inbox/2026-11-30_2035_active-admin_BESTGAIN-rev1.5.md (runs pinned rev 1.4 823d8b5f, body identical; logs print CONTRACT OK 823d8b5f). Predictions scored: proposer (contract L46–L52) and tm5's (this note, rev 1.5 row, "Theory prediction (tm5 …)"). All four: login01, exit=0 (node/bestgain_*.done, bestgain_chain.done), REPRO OK, PROVENANCE UNCHANGED, BESTGAIN OK. Label on every number below: seed 5, 1 seed, 8 batches per state (41000–41007), F 2048 (seed 31021), preliminary; order-1 items [truncation: order 1, R dropped, kernel at θ]; cap-set cells are cap-set at 0.999·ρ̂₃₂, an estimate of the edge of R (E10), never "inside R".
Numbers (file:line; grids also in $SCRATCH/hn_logs/bso_BESTGAIN/grid_{mse,ce}/grid_k*.json, key i.J):
- replay_mse (node/bestgain_replay_mse.log L65–L71): 30 held-out points k ≤ 300 vs mse_s5_a1.json (a0bf2041), worst rel 0; η/η̂*/ρ̂ 1.71e-15; REPLAY OK; states k=100 (η̂* 0.0075057, ρ̂₃₂ 0.012527, class U), k=300 (0.018492, 0.091286, U); HOOK CHECK m = m⁻ + gν and u = project_back(−pinv(λ̂)m) max diff 0 (L60–L63).
- replay_ce (node/bestgain_replay_ce.log L58–L84): a1 30 points vs ce_s5_a1.json (9827064c) worst rel 0, 1.08e-15; a2 10 points vs ce_s5_a2.json (2f8618a8) worst rel 0, 8.72e-16; REPLAY OK ×2; a1 states k=60/100/300 (η̂* 0.0076686/0.01157/0.0031741, class U); a2 states k=60 (0.02593, class L), k=100 (0.016162, U).
- grid_mse (node/bestgain_grid_mse.log L58–L73): k=100 (i) argmin 0.62, bracket [0.595, 0.645], 2-SE union [0.52, 0.72] → unresolved; cap-set cells 81/176; J̄(0)=−0.126, J̄(0.1)=−0.274, J̄(ĝ)=−0.932, J̄(0.62)=−1.006, J̄(1)=−0.751; sign J̄(ĝ)−J̄(0.1) = −0.658 (SE 0.065) ĝ better. (ii) fixed c 0.0075057: excluded as a whole 0, 0.05, 0.1, 1.0; vertex 0.762 (SE 0.033), a 1.14 (SE 0.093) resolved. k=300 (i) argmin 0.525, g†_step in [0.45, 0.55] resolved; cap-set 0/152; J̄(0.1)=−0.0095, J̄(ĝ)=−0.0266, J̄(0.525)=−0.0280; sign −0.0171 (SE 0.0020) ĝ better. (ii) none excluded; vertex 0.426 (SE 0.017), a 0.188 (SE 0.0054) resolved. BG2 g† 36.4 / 12.26, agrees: no. η̂* < 0 cells 0; den ≤ 0 cells 0.
- grid_ce (node/bestgain_grid_ce.log L57–L80): argmin g = 1 (the grid's top) at k=60, 100, 300; k=60 bracket [0.95, 1] with a resolved interior maximum at 0.05 → unresolved; k=100 g†_step in [0.95, 1]; k=300 union [0.8, 1] → unresolved. J̄(0.1) = +5.3e-5 / +2.5e-4 / +1.5e-4 (the fixed-gain step raises the F loss in expectation at all three); J̄(ĝ) = −0.00786 / −0.00279 / +1.9e-5; J̄(1) = −0.0173 / −0.0165 / −0.0050. Sign J̄(ĝ)−J̄(0.1): −0.00792 (SE 0.00076), −0.00304 (SE 0.00066), −0.000132 (SE 2.6e-5): ĝ better at all three. η̂* < 0 in 13/25/13 of 120 cells; median η̂* at g = 0 negative at all three (−0.0027/−0.0072/−0.0015, grid_k*.json i.info["0.000000"].eta_med). (ii) vertices 0.612 (SE 0.015), 0.477 (0.011), 1.113 (0.044), all resolved; excluded 0.7, 1.0 at k=60, 100. S6 TRIGGER at k=100 (L71). BG2 g† 26.1 / 13.0 / 28.3, agrees: no.
SCORED: bestgain_replay_mse | pass REPLAY OK (contract L38: held-out k ≤ 300 equal mse_s5_a1.json; ρ̂/η̂*/η equal at k=100, 300) and BESTGAIN OK | REPLAY OK, worst rel 0 over 30 points, η/η̂*/ρ̂ 1.71e-15, 2 states saved, hooks exact (bestgain_replay_mse.log L60–L75) | held | the saved states are the logged trajectory's
SCORED: bestgain_replay_ce | pass REPLAY OK vs ce_s5_a1.json and ce_s5_a2.json (contract L39) and BESTGAIN OK | REPLAY OK ×2, worst rel 0 (30 and 10 points), 3 + 2 states saved (bestgain_replay_ce.log L64–L87) | held | the saved states are the logged trajectories'
SCORED: bestgain_grid_mse | proposer and tm5: k=100 bracket in [0, 0.15] / [0, 0.2] (70%), sign J̄(ĝ) − J̄(0.1) > 0 (80% / 85%); k=300 bracket in [0.15, 0.47] / [0.1, 0.5] (60%), sign < 0 (55%); curvature resolved at k=300 (55%); a g ≥ 0.47 excluded at k=300 (60%); BG2 within 0.05 + 2 SE of the vertex (45%); (ii) vertex and (i) bracket differ by > 0.1 at a state (55%) | k=100 argmin 0.62, union [0.52, 0.72] unresolved, sign −0.658 (SE 0.065); k=300 g†_step [0.45, 0.55], sign −0.0171 (SE 0.0020); vertex 0.762 / 0.426 resolved; none excluded at k=300; BG2 36.4 / 12.26; vertex vs bracket at k=100 0.762 vs 0.62 (bestgain_grid_mse.log L62–L71) | missed | both decision readouts at k=100 reversed (ĝ better, best gain about 0.6); k=300 sign and curvature held, bracket above the band, nothing excluded
SCORED: bestgain_grid_ce | proposer and tm5: CE k=60, 100 abs(ĝ − g†) > abs(0.1 − g†) at both (60% / 65%); CE k=300 both inside the bracket (50%) | g†_step at the grid top g = 1 at all three (k=60 and k=300 unresolved); ĝ better than 0.1 at all three (−0.00792, −0.00304, −0.000132; SE 0.00076, 0.00066, 2.6e-5); J̄(0.1) ≥ 0 at all three; neither ĝ nor 0.1 in the k=300 union [0.8, 1] (bestgain_grid_ce.log L61–L78) | missed | ĝ is the closer gain at k=60, 100 and the best gain is about 1, not near either
R-H2b, per-step causes first (FORK_CHECKLIST 5):
- bestgain_replay_mse, bestgain_replay_ce: held; no diagnosis owed.
- bestgain_grid_mse and bestgain_grid_ce: (i) TARGET of the predictions: both bands were fact-based from msegap_B (k=60/100 fixed better) and OHCE (CE k=100 fixed better +0.0352, 3/3 seeds), whose pairs differ in m⁻ as well as g (contract L34, L43 "it can differ because both gains share m⁻ here"); BESTGAIN varies g at a SHARED m⁻. So the predictions transferred a contrast of a different object; that is the miss's cause. It leaves the reason for the sign difference open (below). (ii) Estimator: the grid's own objects check out — U CHECK u(ĝ, saved ν) = taken u, max diff 0 at every state; overlaps 0; den ≤ 0 cells 0; the scale numerator is b's own xsep (independent of m⁻, item 9′: by design, stated in the code audit). (iii) Readout: J̄ on F 2048 × 8 batches, E12 (b) crossed SE, 7 dof; signs are 8–10 SE from 0 at every state, so the readout does not decide them. (iv) Code: replays exact; hooks exact; GRID OK; no bug found.
- BG2 "agrees: no" (all 5 states): explained, not new — the code's BG2 uses G and S diagonal in SOAP's basis, an error of order 1/c (tmB, this note, R-H1b section, "error a factor ≈ 1/c"); g†·c here = 0.27 / 0.23 (MSE), 0.20 / 0.15 / 0.09 (CE), gain-sized, as tmB found. No decision reads BG2 (contract L19, L42). MISS-ROUTED below covers only this part.
- CE argmin at the grid's top: the per-step best gain at the design's c(g) may lie at or above 1, outside a Kalman gain's [0, 1]; the grid does not extend past 1, so CE g†_step is censored, not located.
- What the grids show about the gain at a shared prior (preliminary): at every state, more weight on the current reading lowers J̄ up to about 0.5–0.6 (MSE) or 1 (CE). At CE the carried prior alone points uphill on the fresh reading (median η̂*(u(0)) < 0 at all three states; η̂* < 0 cells 13–25 of 120), and the fixed-gain step raises the F loss in expectation (J̄(0.1) ≥ 0). That is MEMORY_GAIN §11.2's E[α] → 0 regime (prior G̃⁺-orthogonal to the gradient; cos(m⁻, x) ≈ −0.12 at CE k=150, D4 reading). So the leading per-step cause of the arms' own-trajectory results is the prior m⁻ each arm carries (estimator of the gradient's prior), not the gain target.
WHY-OPEN: bestgain_grid_mse | estimator: the prior m⁻ (shared here, arm-specific on the runs) sets the sign of J̄(ĝ) − J̄(0.1), not the gain target; readout (1 batch, 1024 pool in msegap_B) secondary | TEST: bs_optimizer/active/inbox/2026-12-01_1227_theory-admin_bestgain-prior-why.md
WHY-OPEN: bestgain_grid_ce | estimator: the carried prior m⁻ points uphill at CE k=60/100/300 (median η̂*(u(0)) < 0, J̄(0.1) ≥ 0), so the per-step best gain goes to the grid's top g = 1; arm 2's own prior untested | TEST: bs_optimizer/active/inbox/2026-12-01_1227_theory-admin_bestgain-prior-why.md
MISS-ROUTED: bestgain_grid_mse | BG2 part only: diagonal-G/S stand-in, error of order 1/c (tmB R-H1b in this note; g†·c 0.23–0.27, gain-sized); no decision reads BG2; the rest of the label is routed by the WHY-OPEN above
Earlier WHY-OPENs whose TEST is BESTGAIN (do these runs settle the cause?), per label:
- oh1v4mse_a1_s5, oh1v4mse_a1_s6, oh1v4mse_paired_s5, oh1v4mse_paired_s6 (OH1v4MSE_theory.md L232–L237; MSEgap_theory.md L846–L849): cause stated "ppool targets Thm 5's tr P/tr S, not the per-step loss-optimal gain with c(g) and the cap", i.e. ppool too high. NOT SETTLED; the direction is contradicted at a shared prior: per-step loss-optimal gain 0.52–0.72 (k=100) and 0.45–0.55 (k=300), at or above ĝ's per-tensor values, and J̄(ĝ) − J̄(0.1) = −0.658 (SE 0.065), −0.0171 (SE 0.0020). The why moves to the prior m⁻ (new TEST above); routing updated in OH1v4MSE_theory.md.
- oh1v4mse_a2_s5, oh1v4mse_a2_s6 (OH1v4MSE_theory.md L225–L228, L234–L235): "the fixed gain beats ppool because ppool targets Thm 5": NOT SETTLED, same numbers; moved to the same TEST.
- For the record (not in the brief's list): MSEgap msegap_B_s5_etastar_late/_k60 (L871–L872) and OHCE ohce_readout_k100_sign/_resolved (L210–L211) name the same mechanism; at a shared prior CE k=100 gives ĝ better by −0.00304 (SE 0.00066), against OHCE's own-trajectory +0.0352. Their routing lines are for the administrator to move to the same TEST at the next routing round.
For the knowledge administrator's fact: J̄(g) grids at the design's own scale and cap, shared m⁻, seed 5, 8 batches: MSE g†_step ≈ 0.62 (k=100, unresolved [0.52, 0.72]) and [0.45, 0.55] (k=300); CE argmin at g = 1 (censored) at k=60/100/300; ĝ better than 0.1 at all five states; CE J̄(0.1) ≥ 0. Preliminary; the s6 trigger fired at CE k=100 (contract L44: propose the s6 RUN label before g†_step is adopted).

## Readout caution (knowledge, 2026-12-01): sign of J̄(0.1) at CE — theory_admin:tm5 (fork), 2026-12-01
RULES_AT: 66e622a HEAD: 8c2a6e0 FRAME_DIFF: read (no frame change bears on this readout)
Source: knowledge administrator's caution on this note (a46c90c), scoring section above ("J̄(0.1) = +5.3e-5 / +2.5e-4 / +1.5e-4 (the fixed-gain step raises the F loss in expectation at all three)") and the WHY-OPEN for bestgain_grid_ce. Inputs: $SCRATCH/hn_logs/bso_BESTGAIN/grid_ce/grid_k{60,100,300}.json (bench/bestgain_grid.py md5 109620eb91cba9371286bcfb72afbc58), $SCRATCH/hn_logs/bso_BESTGAIN/grid_ce_wrap/grid.log; json reading on the login node CPU only (no GPU, no rerun).
What is saved:
- Per-batch J at g = 0.1: NOT SAVED. The json keeps only J = mean of the (8 batches × 2048 F sequences) table (bestgain_grid.py L281, info_i[kk]["J"]); the table tabs_i is in memory only. The log prints, per g, the SE of J(g) − J(argmin) (grid.log L11, L33, L56: 0.00095, 0.00098, 0.00065), not the SE of J(g) itself. So the SE of J̄(0.1) is not available. To get it without a full rerun: add `se=e12_crossed(tabs_i[kk])` (and optionally save tabs_i per g as a .pt) in score_i next to J (bestgain_grid.py L281) and print it on the per-g line (L341–L342); that needs a code round (cam) and a rerun of grid_ce (178 s, login GPU class) to fill it.
- Per-batch η̂* at every g: SAVED (info[g].es, 8 values, the raw O4 scale num/den before the cap). At g = 0 the direction u(0) = −G̃⁺m⁻ is the same for all 8 batches; each batch's η̂* uses its own 32 xsep sequences for the numerator and its own batch for uᵀĜu (den ≤ 0 cells 0), so its sign is the sign of the fresh-data slope along u(0). The 8 batches are independent draws (seeds 41000–41007, overlaps 0); F (2048, seed 31021) does not enter η̂*. The SE below therefore covers the numerator's and denominator's sampling over batches; it does not cover the state (1 seed, one state per k) and has 7 dof (E12 (e) convention).
Numbers (η̂*(u(0)), per CE state; mean, SE over 8 batches, mean/SE, count < 0):
- k=60: mean −2.42e-3, SE 9.42e-4, mean/SE −2.57; 7/8 batches < 0.
- k=100: mean −8.61e-3, SE 1.36e-3, mean/SE −6.34; 8/8 batches < 0.
- k=300: mean −2.84e-3, SE 2.09e-3, mean/SE −1.36; 6/8 batches < 0.
- J̄(0.1) point means +5.30e-5 (k=60), +2.46e-4 (k=100), +1.51e-4 (k=300): SE NOT SAVED. For scale only (not a bound on the level's SE): the neighbouring contrasts J(0.1) − J(argmin) have SE 9.5e-4, 9.8e-4, 6.5e-4, 4–18× these means.
Rulings (E12 (d)–(e), 2-SE convention):
- RESOLVED: J̄(ĝ) − J̄(0.1) < 0 at all three CE states (−0.00792 SE 0.00076; −0.00304 SE 0.00066; −0.000132 SE 2.6e-5; crossed SE, printed by the run): the derived per-tensor gain beats 0.1 at a shared prior.
- RESOLVED: the carried prior's direction u(0) has a positive fresh-data slope (η̂* < 0) at k=60 and k=100 (mean/SE −2.57, −6.34).
- READOUT ONLY (unresolved): η̂*(u(0)) < 0 at k=300 (mean/SE −1.36, 6/8 batches); the "median η̂* < 0 at all three states" in the scoring section is a readout at k=300.
- READOUT ONLY (sign not established): "J̄(0.1) ≥ 0 at all three" and "the fixed-gain step raises the F loss in expectation at all three" in the scoring section (L384 area) and in the bestgain_grid_ce WHY-OPEN. Its SE was not saved; the point means are small against the printed contrast SEs, so the sign is not shown either way. The correct reading: at CE the fixed-gain step's expected change of the F loss is near zero (point means +5e-5 to +2.5e-4, SE not saved), and the derived gain is better at all three states.
- The WHY-OPEN's leading cause (the carried prior m⁻ points uphill on fresh data at CE) STANDS at k=60 and k=100 on a resolved sign, and is WEAKENED at k=300 (unresolved). It no longer rests on J̄(0.1) ≥ 0. Reworded below (last line wins); same TEST file.
Owner-facing correction (for the lean coordinator): "This morning's 'the fixed-gain step raises the expected loss there' is not established. At CE the fixed-gain step's expected change of the held-out loss is near zero, and its sign is not resolved. What is resolved: the derived gain beats the fixed 0.1 at all three CE states, and the carried prior's direction points uphill on fresh data at k = 60 and k = 100 (7/8 and 8/8 batches, 2.6 and 6.3 SE), not resolved at k = 300."
WHY-OPEN: bestgain_grid_ce | estimator: the carried prior m⁻ points uphill on fresh data at CE k=60/100 (η̂*(u(0)) < 0 in 7/8, 8/8 batches, mean/SE −2.6, −6.3; k=300 6/8, −1.4 unresolved), so the per-step best gain goes to the grid's top g = 1; J̄(0.1)'s sign is a readout (SE not saved); arm 2's own prior untested | TEST: bs_optimizer/active/inbox/2026-12-01_1227_theory-admin_bestgain-prior-why.md

## Routing to contracted tests (2026-12-01) — theory_admin:tm5 (expert fork theory2), 2026-12-01
RULES_AT: 100f12d HEAD: 6f4cf25 FRAME_DIFF: none
Rule applied: CHARTER appendix "debt_check: tests and outcomes owed" (100f12d): a TEST file needs an INDEX.md row with a contract or an assignment; a label's own test request does not count as its routing. The WHY-OPENs at L395, L396 and L422 named the request 2026-12-01_1227_theory-admin_bestgain-prior-why.md; the contract that runs that test is BGPRIOR, current revision rev 3 (md5 99d99ab2387df3cd878f52ee4ced36fe, committed 5e1be87, INDEX.md row "rev 3 … unsigned draft"). Cause and R-H2b unchanged (L395–L396, L422). These lines supersede L395, L396, L422 as the routing (last line wins).
Staleness: the TEST path is revision-specific. When BGPRIOR rev 4 is filed, rev 3's INDEX row becomes "superseded by rev 4", and these lines still resolve to the rev 3 text; the WHY-OPENs are to be re-appended with the then-current revision. No revision-stable form is accepted by the staged parser (r3): "<task> contract" needs a STATUS.json task id and BGPRIOR has none.
WHY-OPEN: bestgain_grid_mse | estimator: the prior m⁻ (shared in the grid, arm-specific on the runs) sets the sign of J̄(ĝ) − J̄(0.1), not the gain target; readout secondary | TEST: bs_optimizer/active/inbox/2026-12-01_1259_active-admin-am4_BGPRIOR-rev3.md
WHY-OPEN: bestgain_grid_ce | estimator: the carried prior m⁻ points uphill on fresh data at CE k=60/100 (k=300 unresolved), so the per-step best gain goes to the grid top g = 1; J̄(0.1)'s sign a readout; arm 2's own prior untested | TEST: bs_optimizer/active/inbox/2026-12-01_1259_active-admin-am4_BGPRIOR-rev3.md
