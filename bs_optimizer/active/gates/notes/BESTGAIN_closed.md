# BESTGAIN rev 1 — closed row, round 1 (CLOSED ADMIN fork of the calibrated closed master closed_admin:cm), 2026-11-30
Brief: ACTIVE master am3 (socket 1205759 = ROSTER.json active role at HEAD 24a18bf). Gate ID BESTGAIN. Proposer: theory_admin:tm5 (CHARTER e804811, theory and knowledge admins propose tasks). Findings marked STRUCTURAL (blocks) or WORDING (never blocks; owner rule, CHARTER appendix "Structural vs wording vs code").
RULES_AT: 1919c28 HEAD: 0589753 FRAME_DIFF: read
CONTRACT: bs_optimizer/active/inbox/2026-11-30_1804_theory-admin_BESTGAIN-rev1.md, md5 1c1b2e4cfde7bf5a406e74c5614d299f

Frame diff read (1919c28..HEAD, CHARTER +32, SWARM_SETUP +32), incl. e804811 (theory and knowledge admins propose tasks; standing trigger "a derived gain losing to a fixed one at some step"), "Per-step causes first; path effects last", "Every open why gets a test at once", "Owner answers (design scout)" (5W weighting allowed as a labelled design choice), "Rankings of published optimizers are not results", "R is not the focus", 7d8eaea (closed admin standing triggers). None changes the closed row's items; e804811 makes the theory admin a valid proposer (R-H5/R-H14 below).

RULINGS: (BEST_STEP.md md5 3840590332a7191c9955fa8656912262, verbatim from held/masters/closed/RULINGS.md)
- L13: - **Batch (§7).** The batch best step is the same formula with the expected objective given what the step sees: the batch, the full kernel, and the uncertainty on each true kernel mode (what a method with perfect memory could track). It has the lowest expected full-data loss given the batch and on average over batches. The expected residual given the batch is an infinite series in the moments of the uncertainty (Theorem 13).
- L23: - Batch: the step is computed from the batch; the full dataset is used only by the theory, to judge a step once it is fixed. The full kernel and the uncertainty on each true kernel mode are taken as known ("left as an infinite series on the moments"). No distributional form (no Gaussian) is assumed. No per-mode trust levels. The metric is the expected loss on all the data.
- L189: - The per-mode form of the expected residual for cross-entropy.
- L191: - Anything about more than one step or about the final loss.
Obeyed? L13: the reference is the batch best step (contract L6); the gain target is the expected objective given 𝓘 (BG1, Th 9–10), not a stand-in called the best step. Obeyed. L23 (no distributional form; no per-mode trust levels): "Moments only; no distributional form (L23)" and "a per-direction gain is a per-mode trust level → OWNER QUESTION (L23) if proposed" (L17). Obeyed. L189: no χ_k or CE per-mode claim; Lookups cite "§8 L189 (no per-mode CE claim)" (L51); the CE control is a weight-basis pooled readout (5W §4(c)). Obeyed. L191: BG1 "in conditional expectation per step, not in the realised loss (Th 10 is an expectation; BEST_STEP §8 L191: nothing about more than one step)" (L16). Obeyed in the theorem; see W3 for L20's reading of a 600-step outcome.

## R-H0p (whole contract, in BEST_STEP terms): PASS
- Why-question (L4): why OH1 v4's derived gain (ppool) loses to the fixed 0.1 at the same step on MSE and early on CE, and which gain is the per-step best for the step the design takes. A theory follow-up of scored misses (WHY-OPEN lines MSEgap_theory.md L846–849, OHCE_theory.md L210–211 route here). The fixed 0.1 is SOAP's 1 − β₁ used as the comparison gain in the design's own step, a reference point, not a bar. Allowed.
- BG1 (L16) [exact, by definition]: a predictable minimiser of J̄_t(g) = E[J | 𝓘_{t−1}] is no worse than any fixed g₀ at every step, in conditional expectation only. The contract states this limit itself (L16). Allowed.
- BG2 (L17) [exact at order 1, R dropped, kernel at θ_t, c predictable, x ∈ range(G)]: g† = g*_{G̃,c} (5W §10.3(b),(c), merged) and the quadratic excess ½A(ĝ − g†)² for predictable ĝ. Truncations named; the gain is a per-tensor scalar (the 5W setting, MEMORY_GAIN L22 "scalar gain per tensor"), not χ_k. Extensions (a) m-dependent c, (b) cap-set c = ρ̂(u) (cap = edge of R, E10; "minimiser on [0, ρ̂)"), (c) order k / real loss inside R are marked "to derive". (d) W-weighting as a labelled design choice cites the owner's "yes" (CHARTER L409); per-direction gain → OWNER QUESTION. Allowed. See W4: BG2's core is already merged theory.
- BG3 (L18) [open → to derive]: the bias of the one-step plug-in with noisy 1/λ̂ weights, "as MEMORY_GAIN Th 3(ii) with weights 1/λ̂". Moments only. Allowed.
- Decision (L9) and precision (L10): the gain to ±0.05 and "the sign of J̄(ĝ) − J̄(0.1) per state"; the 0.05 is disclosed and tied to the gap to explain (0.47 vs 0.1 vs 0.225). M1 reads its contrasts with "E12 (b) crossed SE at 7 dof" (L34; E12 merged). Allowed under charter §5.4 (interim, disclosed).
- Stage M1 (L34): real-loss J̄(g) on F averaged over 8 batches at a gain grid, "the design's own scale (O4 η*, cap at ρ̂₃₂ where it binds, labelled cap-set)": the cap is the root-test estimate of the edge, never r_lin. Allowed.
- No bar, no ranking of published optimizers, no distributional model, no estimator called the theory's quantity (the 0.225 is a "proxy" with its stand-ins listed, RESULT.md "What was computed"), no closure language, no §8 claim presented as theory.

## R-H0c (first): NOT_DONE_BEFORE
- MEMORY_GAIN Th 5, Lemma 0(ii), Th 3, 5W §10 (merged): the order-1 target g*_{G̃,c} and its quadratic in g are given (§10.3(b): "minimised at g*_{G̃} = tr(ΠG̃⁺P)/tr(G̃⁺GG̃⁺S)"; §10.3(c) the predictable-c form); §10.3(c) marks the m-dependent scale and cap-set steps "the open case". BESTGAIN's new mathematics is BG2 (a)–(c) and BG3, which are not in theory/. The value of g† at the bench states is not given by the theory (a computation of a given formula from data, plus measurement of what the theory leaves open). Not "measuring what the theory already gives"; see W4 for BG2's core.
- PERFLOP (merged): stage 2 O2-a/O2-c assign "g*_W vs g*_I on MSE" to MSEgap arm B and "the per-step value of the 5W gain on SOAP (CE)" to D4 (PERFLOP L162–164). BESTGAIN's T stage reads MSEgap arm B's saved states and its M1 adds the per-step best gain on a grid; complementary, not a repeat. See W2.
- gaincheck ($SCRATCH/hn_logs/held/masters/theory5/gaincheck/RESULT.md; 1 seed, MSE, 3 states, "not yet a fact"): computed ppool, gI_1step, gW and the g*_{G̃,c} proxy (0.225 at k = 300) and states what it cannot settle ("whether the remaining factor ~2 (0.225 → 0.1) is G ≠ αG̃ … one-step noise … or neither"). BESTGAIN's T1/T2 (bootstrap, BG3 correction, λ̂ flooring) and M1 (true G, windowed moments, empirical argmin) are exactly those unsettled parts. Not a repeat.
- MSEgap (rev 5.2 signed; arm A run, msegap_A_s5_try3 RUNS L454): arm A replays ppool's level as a schedule (the level carries the gap); arm B scores u₁ vs u_c (g = 0.1 shadow) at shared states. Neither computes J̄(g) on a gain grid or g† with true G. BESTGAIN is the theory follow-up (L47). Not a repeat.
- OHCE (rev 1 closed PASS; WHY-OPEN OHCE_theory.md L210–211 routes here): log readout of CE per-phase contrasts; no per-step gain target. Not a repeat; BESTGAIN takes OHCE's scored k = 100 contrast as an input (verified: "+0.0181, +0.0517, +0.0357", t +3.63, OHCE_theory.md L195–196).
- T6BIAS (rev 1.2 BLOCK): the bias of ppool's windowed readout against a reference; BESTGAIN's BG3 is the bias of a different estimator (the one-step plug-in with 1/λ̂ weights). L25 assigns cause 3 to T6BIAS. Not a repeat.
- D4 (rev 2.2, md5 2c432af8, CONSOLIDATED ALL_FOUR_PASS; no d4 run in RUNS.md at HEAD): at CE states k = 150/300/500/550 it computes A0 g = 0.1, A1 g*_I, A2 g*_I at c*, A3 g*_{G̃,c*} with true G, 64 batches × set A (seed 31021). BESTGAIN M1's "Same at one CE state (control)" (L34) would compute 0.1 and BG2's g† with true G at a CE state with batches 41000–41007 (a subset of D4's 41000–41063) and F seed 31021 (D4's A seed). The grid argmin and windowed moments are new; the two coinciding points are not. See W1.
- OH1v5 (rev 2.5): item 0 is the transport/filter-error q̂, not a gain target. Not a repeat.
- OH5 (on hold; ON_HOLD L113–125: "What would settle it: that account first (charter stage 3), then published SOAP at 3 seeds"; closed notes OH5 item 2, settlement step 1: "compare the one-step decrease with χ and with 0.1 at the same states"): BESTGAIN M1, if run, compares the real one-step J̄ at the measured-gain level (0.47) and at 0.1 at the same MSE states, which is OH5's settlement step 1 at one step on MSE (D4's A0 vs A1 does it on CE, D4 L14), and BG2 supplies part of OH5's "account". It does not settle OH5 (one seed, OH1 v4's trajectory, not published SOAP at 3 seeds). Contract L47 calls OH5 "different question". See W5.
- closed/ (C6, C8–C11): not touched. C6: the states are OH1 v4 / published-SOAP-based (oh1.py on soap.py d90c23e2), no bso.py re-implementation. C9: no root-test stability study; the cap uses ρ̂₃₂ as a labelled estimate.

## Row
- R-H9 PASS: no closure or shelving. The decision's third option "a fixed gain until one is derived" (L9) is an interim design choice; see W6 for its label.
- R-H14 PASS: new item (L54); its opening is the required routing of scored misses (SWARM_SETUP §0c "Every missed prediction is routed"; WHY-OPEN lines above) by a valid proposer (e804811). Not a loop.
- R-H5 PASS: Lookups present (L50–54) and accurate except W1, W2, W5 (wording). Tried before lists OH1 v4, MSEgap A/B, OHCE, T6BIAS, D4 rev 2.2.
- R-H1 PASS: objects named: g† = g*_{G̃,c} at order 1; the 0.225 is the gaincheck's "proxy"; ppool is Th 5's estimator; J̄ is Th 9's conditional expectation, estimated in M1 by an 8-batch mean on F (a sample estimate, read with E12).
- R-H3 PASS: truncations stated with parameters ("order 1, R dropped, kernel at θ", L17, L57; first order in the estimation error for (a); cap-set [open] unless derived).
- R-H4 N/A: no per-flop comparison of optimizers; 0.1 is a gain value in the design's own step.
- R-H11 PASS: "1 seed (s5) MSE + 1 CE state: preliminary" (L57); facts cited with "all 1–2 seeds, preliminary" (L52).

## Findings
- W1 WORDING (R-H5; L34, L53): M1's CE control coincides with D4 rev 2.2 at two points (g = 0.1 = A0; BG2's g† with true G = A3) and in batches (41000–41007 ⊂ 41000–41063) and scoring seed (31021). Name the CE state, and either take those two points from D4's outputs when D4 has run, or state that only the grid argmin and the windowed moments are new and why repeating A0/A3 can change the answer.
- W2 WORDING (R-H5; L29, L46): Stage T reads `bso_MSEgap_B/mse_s5_gapB_states/` (state_k60.pt md5 8ae2825567f750ae401b8d3492f888cf, state_k100.pt 6526b2ff0f785b2b022440d697135d8b, state_k300.pt e6b5a96980dbfe507fcc93c31325683b, per mse_s5_gapB.log SAVE lines). The run that wrote them (17:22 on; log ends after "SAVE k=300") has no RUNS.md row and no done.txt line at HEAD (RUNS L451, L453 are earlier stopped attempts). Cite the md5s and the run, and read the states after the arm B run has its RUNS row (§2b). Also cite PERFLOP L162–164 (O2-a/O2-c), which assign the MSE g*_W reading to MSEgap arm B and the CE 5W per-step value to D4.
- W3 WORDING (R-H0p framing; L20): "The run's outcome (fixed 0.1 ahead by ~3×) suggests the true g† lies nearer 0.1 than 0.225" reads a 600-step end/floor ratio as evidence on a per-step quantity (BEST_STEP §8 L191). Label it a hypothesis that motivates T1/T2/M1, not evidence; likewise "as observed" in the same line rests on a 1-seed, 1-state proxy.
- W4 WORDING (R-H0c; L14, L17, L28): BG2's core (g† = g*_{G̃,c}; J̄ quadratic in g for predictable ĝ, so ĝ beats g₀ iff |ĝ − g†| < |g₀ − g†|) follows from merged 5W §10.3(b),(c). Cite it as a corollary, not a "target theorem (to be proved)"; Stage D's new derivation is (a)–(c) and BG3.
- W5 WORDING (R-H0c/R-H5; L47): OH5 is not a wholly "different question": M1 would perform OH5's settlement step 1 at one step on MSE (one-step decrease at the measured gain level vs 0.1 at the same states; D4 does it on CE), and BG2 is part of OH5's "account". Say so, and that OH5 stays on hold (one seed, OH1 v4 trajectory; not published SOAP at 3 seeds).
- W6 WORDING (R-H9/R-H11; L9, L57): label the outcome "a fixed gain until one is derived" as "interim, 1 seed, preliminary; not a closure of the derived gain".
No STRUCTURAL finding.

QUOTE: bs_optimizer/active/inbox/2026-11-30_1804_theory-admin_BESTGAIN-rev1.md | in conditional expectation per step, not in the realised loss
QUOTE: bs_optimizer/active/inbox/2026-11-30_1804_theory-admin_BESTGAIN-rev1.md | a per-direction gain is a per-mode trust level → OWNER QUESTION (L23) if proposed
QUOTE: bs_optimizer/active/inbox/2026-11-30_1804_theory-admin_BESTGAIN-rev1.md | 1 seed (s5) MSE + 1 CE state: preliminary
QUOTE: bs_optimizer/theory/MEMORY_GAIN.md | Cap-set steps, about 90% at k ≤ 100 on MSE, are the open case.
DECISION: which gain target and estimator the memory design (D4, D6, DERIV S2) uses on SOAP's step
R-H0c: NOT_DONE_BEFORE
SIGN gate=BESTGAIN role=closed rule=R-H0c verdict=NOT_DONE_BEFORE by=closed_admin:cm contract_md5=1c1b2e4cfde7bf5a406e74c5614d299f items=R-H0c
ROW: PASS
SIGN gate=BESTGAIN role=closed rule=ROW verdict=PASS by=closed_admin:cm contract_md5=1c1b2e4cfde7bf5a406e74c5614d299f items=R-H0p,R-H9,R-H14,R-H5,R-H1,R-H3,R-H4,R-H11

## Rev 1.1 delta (round 2), closed row, 2026-11-30 — contract md5 b417f2ee898d84904e373acdc69a598d (rev 1 PASS not carried: active note cbf1ad2, CARRIED roles=none)
RULES_AT: 1919c28 HEAD: 61824c7 FRAME_DIFF: read
CONTRACT: bs_optimizer/active/inbox/2026-11-30_1811_theory-admin_BESTGAIN-rev1.1.md, md5 b417f2ee898d84904e373acdc69a598d
Brief: ACTIVE master am4 (socket 913615, ROSTER active role at HEAD 6b90284). Scope: R-H0p on the whole revision; R-H0c/R-H5 on CHANGES items 2, 6, 7; W1–W6 against the diff (rev 1 1c1b2e4c → rev 1.1); row on the changed parts.

RULINGS: (BEST_STEP.md md5 3840590332a7191c9955fa8656912262, verbatim from held/masters/closed/RULINGS.md)
- L13: - **Batch (§7).** The batch best step is the same formula with the expected objective given what the step sees: the batch, the full kernel, and the uncertainty on each true kernel mode (what a method with perfect memory could track). It has the lowest expected full-data loss given the batch and on average over batches. The expected residual given the batch is an infinite series in the moments of the uncertainty (Theorem 13).
- L21: - No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result.
- L23: - Batch: the step is computed from the batch; the full dataset is used only by the theory, to judge a step once it is fixed. The full kernel and the uncertainty on each true kernel mode are taken as known ("left as an infinite series on the moments"). No distributional form (no Gaussian) is assumed. No per-mode trust levels. The metric is the expected loss on all the data.
- L189: - The per-mode form of the expected residual for cross-entropy.
- L191: - Anything about more than one step or about the final loss.
Obeys? L13/L191: BG1 is stated per step in conditional expectation only (L16), the 600-step outcome is a labelled hypothesis (L20): obeyed. L23: per-direction gain routed to OWNER QUESTION, moments only (L17): obeyed. L189: the CE readings are measured grid values, not a per-mode theory claim: obeyed. L21: no damping/fraction input; the cap enters as ρ̂ with labelled cap-set evaluations (L34): obeyed.

## R-H0p (whole revision): PASS
- BG1 (L16): per-step conditional-expectation claim (Th 9–10), not realised loss: allowed. BG2 (L17): order-1, R dropped, kernel at θ, a corollary of 5W §10.3(b),(c), labelled truncation; W-weighting a labelled design choice (owner yes, CHARTER L409 "Owner answers, 2026-11-30 (design scout)"); per-direction gain → OWNER QUESTION: allowed. BG3 [open → derive]: allowed.
- 0.1 is SOAP's own 1 − β₁, a reference/comparison constant, not a bar; the decision chooses our design's gain target: allowed. No §8 claim; seeds labelled preliminary (L57).
- Note for the theory row (not my row): the prediction "J̄(0.468) − J̄(0.1) > 0 resolved at k=300: 75%" (L41) runs against the cited msegap_B_s5 reading at the same MSE k=300 state, +0.0156 (SE 0.0017) where positive means ppool's step decreases more (RUNS L468), i.e. J̄(ppool) < J̄(0.1) there (scale rules differ: η*/line optimum vs the logged fixed c).

## R-H0c / R-H5 on CHANGES items 2, 6, 7
- Item 2 (CE early k = 60, 100 from an OH1 v4 CE replay, arms 1 and 2, seed 5; L33 (ii)): no CE OH1 v4 state is saved anywhere — $SCRATCH/hn_logs/bso_OH1_v4_ce/ and bso_OH1_v4_T6/ hold logs/json only (no .pt); OHCE's k=100 readout is from held-out logs (RUNS L464), T6BIAS reads OHCE k=100 from logs; F20/A1/P7 states are on published SOAP (θ_150/300/500/550). So the states are new; the difference (no CE per-direction state exists, D4 has none at k ≤ 100 nor on OH1 v4's trajectory) is stated (L33). The trajectories themselves were run (oh1v4_ce_a1/a2_s5, RUNS L370–371; T6 a1/a2 to k=100, L362–363): the replay recomputes them only to save states, which is a reproduction, not a re-measurement. NOT a repeat: PASS. (W7 below: name the replay-proof marker.)
- Item 6 (M1 (i): OH1 v4 arm 1, MSE, seed 5, replayed to k = 300 with read-only saves at k ∈ {100, 300}; L33): this trajectory was already replayed by msegap_B_s5 (RUNS L468: "Replay proof: 50 held-out points k ≤ 500 equal mse_s5_a1.json … REPLAY OK"), whose states at k60/100/300/500 lack v̂, Q, λ̂ history, windowed moments and G (L29). The difference (the extra saves) and why it can change the answer (K1: saved data cannot give G's action or windowed moments) are stated across L29 and L33, but the contract does not say that (i) re-replays msegap_B_s5's trajectory or cite its replay proof (W8). Not a re-measurement of a logged result: PASS on R-H0c/R-H5. R-H1: see S2.
- Item 7 (CE late control reuses D4's k = 300 state and cells; L33 (iii)): D4 has NOT run — knowledge/RUNS.md has only d4_smoke_cpu (L470, CPU smoke, "not a result"); $SCRATCH/hn_logs/bso_D4/ does not exist; D4's RUN lines d4_repro_ce / d4_onestep_ce (D4_active.md L95–96) are unrun. So "reused, not repeated" (L33) names an input that does not yet exist, with no RUN label, path, md5 or ordering. Also, D4's cells are its arms A0 g = 0.1 at c, A1/A2 g*_I, A3 g*_{G̃,c*}, on set A (|A| = 1024) over 64 batches (D4 rev 2.2 L21–22); BESTGAIN's own 9-g grid × 2 scale rules on F (2048, seed 31021), 8 batches, is counted at this state in the cost ("grids 5 states × 2 scale rules × 9 g × 8 batches", L45), so the grid is computed there and "its cells … are reused, not repeated" overstates the reuse; the g = 0.1, fixed-c point re-scores D4's A0 cell on another set. FAIL (S1).

## Findings
- S1 STRUCTURAL (R-H5, R-H1; L33 (iii), L36, L45): the CE late control depends on D4's replayed k = 300 state, and D4 has not run (RUNS: d4_smoke_cpu only; no bso_D4). The contract states neither the dependency nor its order, so M1 (iii) either cannot run or regenerates the state and double-runs D4's replay. Fix: state that M1 (iii) runs only after d4_repro_ce's RUNS row exists, reading its saved k = 300 state by path and md5 (code rule, not a signed value); say what is recomputed there (BESTGAIN's 9-g × 2-scale grid on F) and cite D4's A0 (and A3) cells beside the matching grid points instead of calling them "reused, not repeated"; or, if D4 is not to be waited for, say M1 replays published SOAP to k = 300 itself and why that does not repeat D4.
- S2 STRUCTURAL (R-H1; L15, L33, L34; concurs with the knowledge row's K3): the grid evaluates J̄(g) with m(g) = m⁻ + gν and u(g) = −G̃⁺m(g) (L15) "at each saved state" (L34), but the save list (L33) has neither m⁻ nor the signed ν per batch (it saves ν² and ς̂² windows). As written the object the grid computes cannot be formed from what is saved. Fix: add m⁻ (the design's memory before step k) and the per-batch signed readings ν_b (or ĝ_b) for batches 41000–41007 to the saves, or state that the grid is evaluated in-run at k before the step, with the same inputs.
- W1 (rev 1): addressed in intent (reuse), but see S1.
- W2 (rev 1): FIXED. L29 "read only after msegap_B_s5's RUNS row exists"; the md5s 8ae28255…, 6526b2ff…, e6b5a969…, bc874b96… match RUNS L468; PERFLOP L162–164 cited (L48). The RUNS row now exists (L468).
- W3 (rev 1): FIXED. L20 "Hypothesis, not evidence (facts-based, §8 L191)".
- W4 (rev 1): FIXED. L17 "a corollary of MEMORY_GAIN 5W §10.3(b),(c)".
- W5 (rev 1): PARTLY. L9 "OH5 stays on hold"; L50 still reads "OH1, OH5 on hold (different question)". WORDING: drop "(different question)" for OH5 (M1/BG2 bear on OH5's settle step 1 and its account).
- W6 (rev 1): FIXED. L9 "(that last is interim, preliminary; OH5 stays on hold)"; L57 "is interim".
- W7 WORDING (R-H1/R-H13; L32–33): name the replay-proof pass marker for each replay: held-out values at k ≤ 100 equal ce_s5_a1.json / ce_s5_a2.json, and at k ≤ 300 equal mse_s5_a1.json, as msegap_B_s5 printed REPLAY OK.
- W8 WORDING (R-H5; L33 (i), L45): say that (i) re-replays the trajectory msegap_B_s5 already replayed to k = 500 (REPLAY OK, RUNS L468), only for the extra saves, and cite that row; its ≈ 16 min is the price of those saves.
- W9 WORDING (R-H5; L34–L36): the grid's (0.1, ppool) pair at MSE k = 100, 300 re-scores msegap_B_s5's paired one-step contrast at the same states; say so and why it can differ (F 2048 vs the 1024 pool, 8 batches, fixed logged c vs η*/line optimum).

## Classification check: CHANGES items 2, 6, 7 are classified STRUCTURAL (L61, L65, L66): correct. Items 8–14 WORDING: correct as far as read (they relabel, cite or restate).

## Row (changed parts)
- R-H0c: NOT_DONE_BEFORE — no closed/ entry or on-hold item is repeated (C6, C8–C11 untouched; OH1/OH5 on hold, informed not settled; MSEgap followed up, not repeated; D4 a dependency, S1).
- R-H9: PASS — no closure; "fixed gain until one is derived" interim (L9, L57).
- R-H14: PASS — new item; no movement.
- R-H5: FAIL (S1; W8, W9 wording).
- R-H1: FAIL (S2; S1's "reused" object).
- R-H3: PASS — order 1, R dropped, kernel at θ labelled (L17, L57); cap-set results [open] (L57).
- R-H4: PASS — 0.1 is SOAP's own constant used as a reference point; no per-flop comparison.
- R-H11: PASS — "Seed 5, MSE 2 states + CE 3 states: preliminary" (L57).
Fixes required (STRUCTURAL): (1) S1: state the D4 dependency and order (d4_repro_ce's RUNS row first; its k = 300 state read by path and md5), say BESTGAIN's grid is computed there and cite D4's cells beside the matching points; (2) S2: save m⁻ and the signed per-batch ν (or ĝ_b), or evaluate the grid in-run.

QUOTE: bs_optimizer/active/inbox/2026-11-30_1811_theory-admin_BESTGAIN-rev1.1.md | D4 rev 2.2's replayed SOAP state k = 300 and its cells (D4 signed, code passed) are reused, not repeated
QUOTE: bs_optimizer/active/inbox/2026-11-30_1811_theory-admin_BESTGAIN-rev1.1.md | θ, SOAP's v̂, Q_L/Q_R, λ̂ and its history over the T* window, per-direction ν², ς̂² over the T* window, η, η*, cap flag
QUOTE: bs_optimizer/active/inbox/2026-11-30_1811_theory-admin_BESTGAIN-rev1.1.md | grids 5 states × 2 scale rules × 9 g × 8 batches
QUOTE: bs_optimizer/active/inbox/2026-11-30_1811_theory-admin_BESTGAIN-rev1.1.md | in conditional expectation per step only, not the realised loss
QUOTE: bs_optimizer/active/inbox/2026-11-30_1811_theory-admin_BESTGAIN-rev1.1.md | read only after msegap_B_s5's RUNS row exists
DECISION: which gain target and estimator the memory design (D4, D6, DERIV S2) uses on SOAP's step
R-H0c: NOT_DONE_BEFORE
SIGN gate=BESTGAIN role=closed rule=R-H0c verdict=NOT_DONE_BEFORE by=closed_admin:cm contract_md5=b417f2ee898d84904e373acdc69a598d items=R-H0c
ROW: FAIL
SIGN gate=BESTGAIN role=closed rule=ROW verdict=FAIL by=closed_admin:cm contract_md5=b417f2ee898d84904e373acdc69a598d items=R-H0p,R-H9,R-H14,R-H5,R-H1,R-H3,R-H4,R-H11

# BESTGAIN rev 1.2 — closed row, delta round 3 (CLOSED ADMIN fork of closed_admin:cm), 2026-11-30
Brief: ACTIVE master am4 (socket 913615 = ROSTER.json active role at HEAD eeb3194). Contract md5 e3c4739cccf41c114516ba4cb2f2c210 verified on disk; diff read against rev 1.1 (b417f2ee898d84904e373acdc69a598d).
RULES_AT: 1919c28 HEAD: 2bb2a9e FRAME_DIFF: read
CONTRACT: bs_optimizer/active/inbox/2026-11-30_1820_theory-admin_BESTGAIN-rev1.2.md, md5 e3c4739cccf41c114516ba4cb2f2c210

Frame diff read (1919c28..HEAD, CHARTER +32, SWARM_SETUP +32), incl. "Per-step causes first; path effects last", "Every open why gets a test at once", the structural/wording rule, the mechanical-lines rule.

RULINGS: (BEST_STEP.md md5 3840590332a7191c9955fa8656912262, verbatim from held/masters/closed/RULINGS.md)
- L13: - **Batch (§7).** The batch best step is the same formula with the expected objective given what the step sees: the batch, the full kernel, and the uncertainty on each true kernel mode (what a method with perfect memory could track). It has the lowest expected full-data loss given the batch and on average over batches. The expected residual given the batch is an infinite series in the moments of the uncertainty (Theorem 13).
- L23: - Batch: the step is computed from the batch; the full dataset is used only by the theory, to judge a step once it is fixed. The full kernel and the uncertainty on each true kernel mode are taken as known ("left as an infinite series on the moments"). No distributional form (no Gaussian) is assumed. No per-mode trust levels. The metric is the expected loss on all the data.
- L189: - The per-mode form of the expected residual for cross-entropy.
- L191: - Anything about more than one step or about the final loss.
Obeyed? L13: yes, BG1's object is J̄_t(g) = E[J(θ_t + d(g)) | 𝓘_{t−1}] (Th 9) at the design's own step, read per step (rev 1.2 L16–L17). L23: yes, "Moments only (L23)" and per-direction gain routed to OWNER QUESTION (L19). L189: yes, g is a scalar per tensor block (L16), never called Theorem 12's χ_k on CE. L191: yes, BG1 "in conditional expectation per step only, not the realised loss" (L17); end/floor gaps labelled a facts-based hypothesis (L22).

## R-H0p (whole revision)
- Options (a) c(g)+cap target g†_step, (b) corrected form, (c) fixed gain interim (L9): (a) is the per-step expected objective of the design's own step with its scale and the cap at the edge-of-R estimate (0.999·ρ̂₃₂, the owner-allowed labelled guard; cap-set results [open], L66) — allowed; (b) allowed; (c) "interim, preliminary; OH5 stays on hold" — allowed, not a closure.
- New decision rule (i), grid argmin of J̄(c(g)) with a 2-SE contrast interval, E12 (b) crossed SE, 7 dof (L40): a one-step, fixed-state comparison on F independent of the selection, inside E12's scope; "2 SE" is E12 (d)'s stated convention; "unresolved" is an outcome. Allowed.
- New T0 sign test (L33–L34): order-1 candidate targets C1–C3 checked against the measured real-loss signs of msegap_B_s5 at four states; an order-1 model is validated against measured decreases before use (closed/SUMMARY "No explanation built on before it predicts measured decreases"), and a C3 failure sends the decision to the real-loss grid and adds order k. Allowed. Caveat stated (pair differs in m⁻; L33).
- Fixed 0.1 is SOAP's own 1 − β₁ used as the reference gain, not a bar; no ranking. No distributional model; no §8 claim. PASS.

## Earlier findings against the diff
- S1 (rev 1.1; R-H5, R-H1; item 7): FIXED. The CE k=300 control is saved in M1b on OH1 v4's trajectory, and "it does not wait on D4 (D4 has not run: RUNS has only d4_smoke_cpu)" (L38); D4's A0/A3 cells "cited beside it, as a cross-check only" (L38). No double-run of D4's arms: M1b's state is on OH1 v4 CE arm 1's trajectory, D4's would be on SOAP's, so the states differ (W11 asks this to be said).
- S2 (rev 1.1; R-H1): FIXED. M1 saves "m⁻ (the design's prior memory used at step k, signed, per tensor, in SOAP's basis, as oh1.py forms it) and the step's own signed ν_k" (L36); per-batch ν_b = ĝ_b − m⁻ is formed at grid time from the saved m⁻ and fresh batches 41000–41007 (L39); G̃ from the saved v̂, Q_L/Q_R, λ̂ (L36). Enough for the grid at shared m⁻.
- W5: FIXED. "OH5 on hold (its settle step bears on M1 and BG2)" (L59); L9 "(OH5 stays on hold)".
- W7: FIXED. Pass markers REPLAY OK vs mse_s5_a1.json and ce_s5_a1/a2.json, GRID OK, stop markers INVESTIGATE / non-finite (L37–L39).
- W8: FIXED. "This re-runs the trajectory msegap_B_s5 already replayed to k=500 (REPLAY OK, RUNS msegap_B_s5_try3) only for the extra saves" (L37).
- W9: FIXED. Re-scoring note on the (0.1, ppool) pair at MSE k=100/300 and three reasons it can differ (shared m⁻, F of 2048 over 8 batches, c(g) per g) (L42).
- rev 1.1 note to the theory row (L41 prediction against msegap_B): addressed, prediction restated for the c(g) object (L49).

## T0 stage: repeat check (R-H0c, R-H5)
- Inputs: the four MSEgap-B states and pools (L32). RUNS row exists (knowledge/RUNS.md L468, msegap_B_s5_try3); md5s checked on disk: state_k60 8ae28255…, state_k100 6526b2ff…, state_k300 e6b5a969…, state_k500 e67f6e93…, pools bc874b96… all match L32. Rev 1's W2 condition is met.
- Quantity: ḡ·u, uᵀGu and the order-1 decrease ΔΦ₁ under three candidate scales for u1 and uc. msegap_B_s5 measured the real-loss paired decrease u_c − u1 and logged ρ̂/η*/η, not ΔΦ₁ (MSEgap_theory.md SCORED msegap_B_s5_theory_i: "not measured: the run computes no d_GN, G-norm or cos²_G"). New quantity on the same states; the comparison with the measured sign is the purpose. Not a repeat of msegap_B, OHCE (log readouts over training), T6BIAS (estimator-bias readout) or D4 (not run). T1 at k=300 is cited as done and repeated only at k=60/100/500 (L35). PASS.

## Other changed parts
- M1b (L38) re-runs OH1 v4 CE arms 1 and 2, seed 5, to k=300 and k=100 for saves; no CE OH1 v4 state is saved anywhere (L58), so the re-run is needed, but unlike M1a it does not say "only for the saves" (W12).
- Grid batches and F seed shared with S5COMMON, stated with disjointness from this task's estimation sets (L39); different states, not a repeat.

## Classification check
CHANGES items 1–6 STRUCTURAL (L69–L74): correct (decision object and estimator, T0 rule, saves, D4 removal, predictions, RUN labels). Items 7–21 WORDING: correct as read (citations, labels, restated costs and markers). Item 12 refers back to item 5 as STRUCTURAL: consistent.

## Row (changed parts)
- R-H0c (row check): see binding line below — no closed/ entry or on-hold item repeated (C6, C8–C11 untouched; OH1/OH5 informed, not settled; MSEgap followed up; D4 no longer a dependency).
- R-H9: PASS — no closure; option (c) interim (L9, L66); BG2 kept as a check, not closed (L9).
- R-H14: PASS — new item, no movement.
- R-H5: PASS — Lookups "Different:" clause present and accurate (L63); W12 wording only.
- R-H1: PASS — objects named: J̄ at d(g), g scalar per tensor block, BG2 as the fixed-c check, cap-set evaluations measured (L16–L19, L39).
- R-H3: PASS — "[truncation: order 1, R dropped, kernel at θ]" and cap-set [open] (L66); T0's order-1 candidates labelled and escalated to order k on failure (L34).
- R-H4: PASS — 0.1 is SOAP's own constant as a reference; no per-flop comparison.
- R-H11: PASS with W10 — "Seed 5, MSE 2 states + CE 3 states: preliminary" (L66).

## Findings
- STRUCTURAL: none.
- W10 (WORDING): L22/L33 use msegap_B's per-state SEs for T0's signs; MSEgap_theory.md L858–861 states those SEs are "conditional on that batch" at ONE batch per state. Add "1 batch per state, SE conditional on the batch" beside "1 seed".
- W11 (WORDING): L38 should say D4's A0/A3 cells, when they exist, are on SOAP's trajectory, not OH1 v4's, so the cross-check compares different states.
- W12 (WORDING): L38 should say M1b re-runs OH1 v4 CE arms 1/2 (RUNS rows of bso_OH1_v4_ce) only to save the states, as M1a does for MSE.
- W13 (WORDING): L27 lists T6BIAS's early readout as an input to cause 3; T6BIAS has not run, so say cause 3 stays open at k ≤ 100 until it does.

QUOTE: bs_optimizer/active/inbox/2026-11-30_1820_theory-admin_BESTGAIN-rev1.2.md | in conditional expectation per step only, not the realised loss
QUOTE: bs_optimizer/active/inbox/2026-11-30_1820_theory-admin_BESTGAIN-rev1.2.md | it does not wait on D4 (D4 has not run: RUNS has only d4_smoke_cpu)
QUOTE: bs_optimizer/active/inbox/2026-11-30_1820_theory-admin_BESTGAIN-rev1.2.md | m⁻ (the design's prior memory used at step k, signed, per tensor, in SOAP's basis, as oh1.py forms it) and the step's own signed ν_k
QUOTE: bs_optimizer/active/inbox/2026-11-30_1820_theory-admin_BESTGAIN-rev1.2.md | This re-runs the trajectory msegap_B_s5 already replayed to k=500 (REPLAY OK, RUNS msegap_B_s5_try3) only for the extra saves
QUOTE: bs_optimizer/active/inbox/2026-11-30_1820_theory-admin_BESTGAIN-rev1.2.md | T0 tests targets on the pair as run, not at shared m⁻ (M1 does that)
DECISION: which gain target and estimator the memory design (D4, D6, DERIV S2) uses on SOAP's step
R-H0c: NOT_DONE_BEFORE
SIGN gate=BESTGAIN role=closed rule=R-H0c verdict=NOT_DONE_BEFORE by=closed_admin:cm contract_md5=e3c4739cccf41c114516ba4cb2f2c210 items=R-H0c
ROW: PASS
SIGN gate=BESTGAIN role=closed rule=ROW verdict=PASS by=closed_admin:cm contract_md5=e3c4739cccf41c114516ba4cb2f2c210 items=R-H0p,R-H9,R-H14,R-H5,R-H1,R-H3,R-H4,R-H11
# format: counted QUOTE from closed/ (OH5 settle condition the R-H0c verdict relied on: OH5 informed, not settled; no verdict change), 2026-11-30
QUOTE: bs_optimizer/closed/SUMMARY.md | a theory-backed account of why it helps (charter stage 3) first, then published SOAP at 3 seeds
