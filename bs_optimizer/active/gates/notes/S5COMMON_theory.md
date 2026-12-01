# S5COMMON — theory note (theory_admin:tm5)

## Round 1 — S5COMMON rev 1 (md5 3665935ce05a4387127ddda082fd1861), first full round, theory_admin:tm5 (fork), 2026-11-30
RULES_AT: cb34432 HEAD: aa1f80e FRAME_DIFF: read (one CHARTER line: published-optimizer rankings are not results — S5COMMON ranks candidate steps for DERIV S4, with SOAP as the reference point; obeyed as long as no SOAP-vs-candidate settle is reported as a result about SOAP)
RULINGS:
- L9 "The only cap is the edge of $R$. There is no ball, damping, radius, fraction or trust level, and no frozen kernel; nothing is truncated." — obeyed for the theory object: Δ₁ is order 1, kernel at θ_k, a truncation (L3 "a stand-in; order 1, kernel at θ"); caps at the rough ρ̂ are labelled "cap-set (rough ρ̂), never inside R" (L27).
- L21 "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." — obeyed: Δ₁ is never called the best step's decrease; it is S2/S4's order-1 object.
- L23 "No distributional form (no Gaussian) is assumed. No per-mode trust levels." — obeyed: E12 (b) moment identity; "2 SE" labelled E12 (e)'s convention (L36).
- L189 "The per-mode form of the expected residual for cross-entropy." — obeyed: weight-basis per-tensor gains only.
- L191 "Anything about more than one step or about the final loss." — obeyed: one-step decreases at replayed states; no end-loss claim.
DECISION: DERIV S4's per-flop ranking of the candidates below, at 15% precision (DERIV rev 1.9 L12, with its tie rule).
QUOTE: bs_optimizer/active/inbox/2026-11-30_1757_active-admin_S5COMMON-readout-rev1.md | with 15 pairs per state the union-bound sum is 1.3, so ties and false settles are expected and are reported as such

### R-H0p (whole contract) — FAIL (S1, S2)
Options/readings restated in BEST_STEP terms:
- Readout Δ₁(d) = −(x_sᵀd + ½dᵀG_sd) on F per sequence: order-1 objective, R dropped, kernel at θ_k [truncation]. Allowed as S2/S4's object (DERIV rev 1.9 L74–75), never the best step.
- U_ij = C_jΔ̄₁(d_i) − C_iΔ̄₁(d_j): exact pair criterion given costs (DERIV S4 L75, D̄ cancels [exact]). Allowed.
- Pair rule |U| > 2 SE: a per-comparison convention (E12 (e)); allowed only for a decision that reads one or a few pre-named pairs. Here the decision is a ranking read from 15 pairs × 4 states (L8, L36) → S1.
- Candidates S, D3, D4-A1, D4-A3, D6-a, D6-b, all priced at step-only cost C_i (L39–46). D4-A1/A3 are D4's oracle-quantity arms (D4 rev 2.2 L22 "unclipped oracle values", L41 "an oracle-quantity comparison ... expected but not proved to bound what an estimator of either target can buy"): their gains use set D's x and 56 batch readings (L23–24), which no step can compute at the priced cost → S2.
- SOAP as reference point: L28 "the reference"; no bar language. Allowed.

### Findings
**S1 — STRUCTURAL (R-H00, R-H2a): the ranking is read in its own false-settle noise.** The decision is a ranking from all pairs at 4 states (L6, L8), each settled at |U| > 2 SE with no family-wise control. Arithmetic (theory5/S5COMMON_check/mult.py, md5 7d742c6f…): P(|t₇| > 2) = 0.0856; per state 15 pairs → expected false settles 1.28 under no true difference (simulated with a shared batch effect: 1.28, P(≥1) = 0.56); over 60 tests 5.1 (P(≥1) ≈ 0.99 if independent). DERIV's family statement (rev 1.9 L83) covered 3 pairs (0.26); S5COMMON has 15 per state and does not say which pairs the decision reads or how states combine. A ranking at 15% precision read from ~5 expected noise settles does not meet the precision the decision states. Fix (any one, pre-registered in the contract): (a) the decision reads only DERIV's named design pairs (D3/D4/D6, 3 per state) with every other pair reported, not read; (b) a family-wise rule per state (Bonferroni/Holm: |t₇| > 3.81 for FWER 0.10 at 15 pairs; 4.94 over 60), stated as a convention; (c) a cross-state rule (a pair is settled only if the same sign is settled at ≥ k of 4 states, with that rule's false-settle rate printed). State the expected number of false settles under the rule chosen.
**S2 — STRUCTURAL (R-H1, R-H6): D4's arms are oracle quantities priced as implementable steps.** C(D4-A1) = 7.14 and C(D4-A3) ≈ 12.1 (L42–43) count the step and one jvp, but the gains g*_I and g*_{G̃,c*} are built from set D (1024 sequences, x and Π) and 56 extra batch readings (Σ̂) — oracle inputs that D4 itself labels as not an estimator (D4 rev 2.2 L22, L41; D4 stage 2 is where a predictable estimator would be derived). A per-flop U between an oracle arm and a costed step (S, D3, D6) compares an information source no step has against priced steps; the per-flop ordering is not DERIV S4's object for D4 (S4 ranks designs' "own expected capped decrease" per S1 cost, rev 1.9 L74). Fix: mark every cross-candidate pair involving D4-A1/A3 [open] for S4 (report their Δ₁ and the within-D4 A3−A1 weighting contrast only, which is D4's own question), or price them with a named predictable estimator and its cost once D4 stage 2 exists.

### Wording (non-blocking)
- W1: Lookups L68 cite superseded revisions (D3 rev 3.1 f6142a70, D4 rev 2, D6 rev 4.3 1f3b9b07); cite the signed D3 rev 3.6 (93809a46), D4 rev 2.2 (2c432af8), D6 rev 4.6 (0f3c2395) and check each candidate line against them.
- W2: D4-A3's c* (L31): say which batches form the "batch-mean A2 step". If D4's 64 (41000–41063), c* depends on the 8 scored batches and is common to all units, a term E12 (b)'s across-batch variance does not see; at O4's stationary point it enters Δ₁ only at second order — state that, or take c* from the 56 unscored batches.
- W3: cap-set states (L38): say the decision reads the per-sequence measured decreases there (DERIV rev 1.9 L86, W17), Δ₁ printed beside.
- W4: D6-a/b (L32–33) use SOAP's exp_avg at SOAP's replayed states, not D6's own filter memory along its own trajectory: label "D6's step rule on SOAP's memory" (a stand-in for D6's design).
- W5: D6's ppool shadow gains are the estimator of the open miss oh1v4_T6_bias (T6BIAS, OH1v4_theory.md MISS-ROUTED): cite it; late bias 0.002–0.008 at k ≥ 150 changes no gain used and blocks nothing (R-H7).
- W6: costs "≈ 2, count at code audit" (L43): U is linear in C, so state that every C_i is a count fixed at code audit before the run (DERIV W14); [model] tags may not enter a settled pair.
- W7: L3 "RULES_AT 1708912" — the contract's own frame stamp; update to the commit it was checked at.

### Row
- R-H0: PASS — Decision (L5–8, effort "small–medium" with reason L7), Needed? (L10–14), Lookups (L66–69) present.
- R-H0a: PARTLY_ANSWERED — agrees with L11: the pair criterion, its exactness and the E12 (b) SE are given; the per-candidate Δ₁ at these states is not.
- Prediction (theory admin; facts-based where noted; one-step, CE, seed 5): (i) D3 vs S settled toward S or tied at ≥ 3 of 4 states, 65% (facts: DSCOUT per-step 1.48–1.72× vs cost ratio 7.14/4.14 = 1.72); (ii) D4-A3 vs D4-A1 tie at ≥ 3 of 4, 60%; (iii) D6-b vs D6-a tie at ≥ 3 of 4, 65% (tm4's |g_a − g_b| < 0.05 on CE); (iv) under the rule as written, ≥ 1 settled pair per state among pairs whose true difference is < 5%, 55% (S1 arithmetic); (v) at k = 150 at least one candidate cap-set on ≥ 2 of 8 batches, 60% (OH1 v4 CE bind32 0.14–0.27 early).
- R-H00: FAIL (S1): the ranking as read cannot meet 15% when ~5 settles are expected from noise. Effort line present and proportionate (7.4e12 flops, 10–20 min, login GPU).
- R-H1: FAIL (S2). Otherwise each object named: Δ₁ order-1 stand-in; U per DERIV S4; D6 priors predictable (exp_avg after loop step k−1 and λ before batch k are functions of 𝓘_{k−1}, DESIGN M3 predictability holds); E12 (b) independence: every candidate's step is built from batch b before F is read; F (31021) is disjoint from set D (31001), the ρ̂ pool (31003), the scored batches (41000–41007) and D4's Σ̂ batches (41008–41063), with overlaps printed (L21); 7 dof.
- R-H1b: PASS as planned (L71–74; code not staged — trace at code audit: m̂ bias exponent from state["step"], G̃ before batch k, Σ̂ disjointness, per-(b, s) table feeding U and the SE).
- R-H2: PASS (rough ρ̂ labelled an estimate, F21; cap-set never "inside R"). R-H2a: FAIL (S1).
- R-H3: PASS (order 1 stated; S5 validation of S2 is the point of the readout).
- R-H6: FAIL (S2: costs omit the oracle inputs' cost). Constants disclosed (B = 8, |F| = 1024, seeds, 2 SE).
- R-H7: PASS — open misses touching these quantities: oh1v4_T6_bias (W5, not read); P7i2 lag/refresh L (not read here: D6-b's G̃ is D6's signed design, not DERIV's held L choice); MSE held (L3).
- R-H8: PASS (proposer predictions numeric; mine above; cost in flops and wall).
- R-H11: PASS (L3: 1 seed, CE only, single problem, preliminary).
- R-H14: PASS (new item).
VERDICT: BLOCK
R-H0a: PARTLY_ANSWERED
SIGN gate=S5COMMON role=theory rule=R-H0a verdict=PARTLY_ANSWERED by=theory_admin:tm5 contract_md5=3665935ce05a4387127ddda082fd1861 items=R-H0a
ROW: FAIL
SIGN gate=S5COMMON role=theory rule=ROW verdict=FAIL by=theory_admin:tm5 contract_md5=3665935ce05a4387127ddda082fd1861 items=R-H0p,R-H00,R-H1,R-H2a,R-H6
Required fixes: S1 pre-register the pairs/states the decision reads with a stated family-wise or cross-state rule and its expected false settles; S2 mark D4-arm cross-candidate pairs [open] for S4 (or price them with a named estimator).

## Round 2 — S5COMMON rev 1.1 delta (theory_admin:tm5, fork; contract md5 10825c24d56f8ec7e7ec0dfb7bcbbaff, extract c92d4463)
RULES_AT: 6c6bc7d HEAD: 29a65b6 FRAME_DIFF: read (CHARTER + SWARM_SETUP: "Every open why gets a test at once" — scoring forks write WHY-OPEN lines; not a scoring round, no bearing on this contract's row)
RULINGS (touched):
- L21 "No frozen-kernel statements. The infinite series is the result; no partial sum is a result." — Δ₁ is now only the labelled order-1 prediction [truncation: order 1, kernel at θ] (L3, L43); the decision reads the real loss ΔL_F. OBEYED.
- L9 "The only cap is the edge of $R$." — capped candidates use ρ̂₃₂ on the batch, labelled "cap-set (rough ρ̂)", classified per E10 (L38–39); S uncapped is a reference point only. OBEYED.
- L191 "Anything about more than one step or about the final loss." — "ranks one step at these states, not training per flop" (L2). OBEYED.
- CHARTER rankings line — "Pairs against S are yardsticks, not a result about SOAP" (L9). OBEYED.
DECISION: DERIV S4's one-step per-flop ranking among D3 and D6's arms at 15% precision, read on the pre-registered pairs P1 = (D3, D6-a), P2 = (D3, D6-b), P3 = (D6-a, D6-b) by a cross-state rule.
QUOTE: bs_optimizer/active/inbox/2026-11-30_1830_active-admin_S5COMMON-readout-rev1.1.md | That figure assumes the states are independent. They share F and the batch seeds, so it is an E12 (e) convention, not a probability claim (L23).

R-H0p (whole revision): PASS. Restated: (a) the decision quantity is the measured one-step real-loss decrease per flop, U_ij = C_jΔ̄L(d_i) − C_iΔ̄L(d_j) ≥ 0 ⇔ ΔL_i/C_i ≥ ΔL_j/C_j — a facts-based per-flop comparison of measured one-step decreases at fixed states, not a theory result (allowed; see W1 on the R-H0a line); (b) Δ₁ is the order-1 prediction, labelled; (c) caps are rough ρ̂₃₂ estimates of the edge, classified, never a design option; (d) S is a yardstick; D4 oracle arms unranked. No theory object is a design option; no stand-in is called the best step.

Earlier findings vs the 1 → 1.1 diff:
- S2 (oracle arms priced at step cost): RESOLVED — L7, L36, L50: D4 arms not ranked; D3–D4, D4–D6 [open]; only Δ₁/ΔL_F per arm and A3 − A1 reported.
- S1 (multiplicity): PARTLY resolved — pairs pre-registered (L8) and a cross-state rule stated (L11), but its stated error is not its error: S3 below.
- W1–W7: applied (signed revisions cited L18/L81; c* batches L30; cap-set classification L39; D6 label L37; oh1v4_T6_bias cited L37; costs fixed at code audit L45; frame stamp L3 — see W5).

S3 (STRUCTURAL; R-H2a, R-H00) — the cross-state false-settle rate is not ≈ 2e-3 and the decision reads it. Arithmetic at independence is right (P(t₇ > 2) = 0.0428; per pair 2·[4p³(1−p)+p⁴] ≈ 6e-4; 3 pairs ≈ 2e-3). But the four states share the same 8 batch seeds and the same 1024 F sequences (L27), so the per-(batch, sequence) units are the SAME units at every state and the state-level t's are positively correlated (the batch component of U — the step built from the same batch data — and the sequence component both persist across θ_150…θ_550, most strongly between 500 and 550). Null simulation, 7 dof, equicorrelated numerators (theory5/S5COMMON11_check/xstate.py md5 e9d79759…, output 98879c0a…; A = independent SE denominators, B = shared SE noise):
  ρ = 0.3: per pair 0.005–0.014, 3 pairs 0.016–0.043; ρ = 0.6: 0.018–0.033 → 0.05–0.10; ρ = 0.8: 0.031–0.052 → 0.09–0.16; ρ = 0.9: 0.039–0.064 → 0.11–0.19; ρ → 1: 0.049–0.085 → 0.14–0.26.
  For plausible ρ ≈ 0.5–0.9 the family false-settle rate is ≈ 0.04–0.19, 20–100× the stated 2e-3, and at the upper end comparable to the 15% precision the decision needs. Calling it "an E12 (e) convention, not a probability claim" (L13) does not cure this: E12 (e)'s convention is the normal-units SE factor, not a licence to state a family error rate known to be understated by orders of magnitude when the decision reads that rate (FORK_CHECKLIST item 2: the first-order/independence form breaks down exactly where the decision is read).
  Fix (any one): (a) because the units are shared, test once per pair on the cross-state mean of the per-unit per-flop contrast (per (b, s): average over the 4 states of U_ij,state normalised by C_iC_j), with E12 (b)'s two-term SE at 7 dof — this uses the correlation instead of ignoring it — and Bonferroni over the 3 pairs: |t₇| > 2.64 (FWER 0.10) or 3.13 (0.05); keep the per-state table as record; or (b) keep "≥ 3 of 4, each at 2 SE" but print the empirical cross-state correlation of the per-batch U contributions and state the family false-settle rate from the table above at that ρ (≤ 0.19), with the decision accepting that rate explicitly.

Row:
- R-H0 PASS (Decision L5–14 incl. "Effort: small–medium" (W3), Needed? L16–21, Lookups L78–83).
- R-H00 FAIL (S3: the precision statement of the decision rule is wrong by 20–100×). Otherwise the decision and pre-registered family are right.
- R-H1 PASS: candidates traced to signed contracts (D3 rev 3.6, D4 rev 2.2, D6 rev 4.6); D6 labelled a stand-in "D6's step rule on SOAP's memory" with predictable priors (state["step"] exponent; G̃ before batch k; L37, L86); c*, Σ̂ from the 56 unscored batches (L30). ΔL_F per sequence is a mean over (b, s) cells of L_s(θ) − L_s(θ + d_b), linear in the cell values, so E12 (b)'s two-term SE is exact for U as a linear contrast (the C_i are fixed counts, L45).
- R-H1b N/A (script not staged; code-audit items L85–87 cover the trace).
- R-H2 PASS (cap = rough ρ̂₃₂ on the batch, labelled; classified; r_lin never a cap).
- R-H2a FAIL (S3).
- R-H3 PASS (Δ₁ labelled order 1, kernel at θ).
- R-H6 PASS (C_i counts disclosed; cap cost included for capped candidates, L38).
- R-H7 PASS with label: D6-a/b gains are the ppool shadow's, the estimator under two open misses (oh1v4_T6_bias, cited L37; and OHCE k100, MISS-ROUTED to the gain-target check, theory5/gaincheck/ running — ppool may not be the loss-optimal target). Neither blocks a readout of D6's stand-in as built, but P1–P3's outcomes must be labelled "conditional on the ppool gain (open: gain-target check)" and no adoption of D6 follows from them until that check reports (W4).
- R-H8 PASS (predictions numeric; cost 2.2e5 F ≈ 3.3e13 flops, wall stated as estimate). Prediction (iv) must be restated under the fixed rule (W2).
- R-H11 PASS (1 seed, CE only, single problem: preliminary, L3).
- R-H14 PASS (new item).

WORDING:
- W1 (L17): "the pair criterion with D̄ cancelling (DERIV S4) [exact at order 1]" is about Δ₁; for the decision quantity ΔL_F, U ≥ 0 is just the measured per-flop comparison — say so, labelled facts-based.
- W2 (L11, L56): "Otherwise it is a tie" → "unresolved (not a finding of equality)" (R-S2: not significant ≠ no effect) unless DERIV's tie rule (paired differences within its tie threshold) is applied as well; restate prediction (iv) as the family false-settle rate under the corrected rule.
- W3 (L14): give the effort's reason (≈ 2.2e5 F, 20–30 min).
- W4 (L37/L52): label P1–P3 "conditional on the ppool gain; open gain-target check (OHCE k100 miss)".
- W5 (L3): frame stamp "RULES_AT 1708912 HEAD ed57e3c" is stale; update.
- W6 (L38): say the 106.3 F cap cost is charged every step (no refresh amortisation assumed), since amortisation is a [model] and may not enter a settled pair (L45).
- W7 (L53): prediction (i) "D3 vs S settled toward S" — S pairs are record-only now; restate as a per-state record prediction.

Theory prediction (facts-based, preliminary): P3 (D6-a vs D6-b) unresolved 75%; P1, P2 unresolved 60% each (cap cost ~106 F dominates C_i for all three, so ΔL_F differences must exceed ~3–5% to settle); at k = 150 ≥ 1 candidate cap-set on ≥ 2 of 8 batches 60% (as L57); Δ₁ over-predicts ΔL_F at cap-set steps (F6's ×2) 70%.

R-H0a: PARTLY_ANSWERED
SIGN gate=S5COMMON role=theory rule=R-H0a verdict=PARTLY_ANSWERED by=theory_admin:tm5 contract_md5=10825c24d56f8ec7e7ec0dfb7bcbbaff items=R-H0a
ROW: FAIL
SIGN gate=S5COMMON role=theory rule=ROW verdict=FAIL by=theory_admin:tm5 contract_md5=10825c24d56f8ec7e7ec0dfb7bcbbaff items=R-H00,R-H2a
Required fixes: S3 — replace the independence-based 2e-3 with a rule whose family false-settle rate holds under the shared batches and F (pooled cross-state per-unit test, Bonferroni over P1–P3), or print the measured cross-state correlation and accept the corresponding rate (up to ≈ 0.19) explicitly.

R-H7 (addendum to round 2, on am3's flag relayed by the master; supersedes the R-H7 item above, verdict unchanged: PASS with label):
- Logged corrected-estimator bias, OH1 v4 CE ($SCRATCH/hn_logs/bso_OH1_v4_ce/summary_v4.txt THEORY CHECKS lines): k ≤ 100: 0.0152 (s5, L34), 0.0331 (s6, L124); 100 < k ≤ 300 (the phase containing k = 150): 0.0058 (s5, L63), 0.0025 (s6, L153); k > 300: 0.0024 (s5, L92), 0.0050 (s6, L182). So k = 150 is outside the early range in the logs, at 0.0025–0.0058 against mid-phase gains ≈ 0.14 (energy-weighted median 0.1376, L61): ~2–4% relative. Caveat: this summary readout is not the predicted object (T6BIAS S1; its toy gave 2–4× the logged lag early), and T6BIAS's exclusion of k < 52 is not evidence the bias is gone at 150 — the mid-phase value is a logged estimate with that open caveat.
- Does the bias cancel? Only partly. P1/P2 (D3 vs D6-a/b): D3 has no gain (SOAP's direction at η*), so D6's gain level — its estimator bias and, larger, its target (ppool estimates Thm 5's tr P/tr S, not the loss-optimal 5W g*_{G̃,c}; OHCE k=100 gap 0.23–0.35 in gain early, routed to BESTGAIN) — enters the comparison absolutely. P3 (D6-a vs D6-b): both arms take gains from the same shadow estimator (w_a = 1 − g_a, w_b = 1 − g_b), so a common bias shifts both and cancels only to first order in the arms' equal sensitivity to g; it does not cancel exactly, and the target error does not cancel since the arms differ in how the gain enters (transport).
- Ruling: no hold — S5COMMON measures D6's stand-in as built and adopts nothing. Label all D6 readings at every state, and P1–P3's outcomes, "conditional on the ppool gain: open T6BIAS (estimator bias) and BESTGAIN (gain target)"; at k = 150 additionally print the logged bias_lw beside the D6 rows. No design conclusion about D6 vs D3 (P1/P2) follows until BESTGAIN reports; P3 may be read as a within-estimator comparison, labelled. (This makes W4 a required label, still WORDING.)

## Round 3 — rev 1.2 delta (theory_admin:tm5 fork, 2026-11-30)
RULES_AT: 6c6bc7d HEAD: 2596fd0 FRAME_DIFF: read (CHARTER appendix: theory/knowledge admins propose tasks; closed admin moves work back; every open why gets a test at once — SWARM_SETUP same. None changes this contract's theory row.)
Contract: bs_optimizer/active/inbox/2026-11-30_1840_active-admin_S5COMMON-readout-rev1.2.md, md5 5dc5493c44e83fa2b9ba741dd553c219 (verified).
RULINGS (touched, verbatim): L21 "No frozen-kernel statements. The infinite series is the result; no partial sum is a result." — obeyed: Δ₁ is a labelled order-1 prediction, the decision reads the real-loss ΔL_F (L3, L49–50). L23 "No distributional form (no Gaussian) is assumed." — obeyed: the 2.64 threshold is labelled E12 (e)'s normal-units convention (L12). L191 "Anything about more than one step or about the final loss." — obeyed: "This ranks one step at these states, not training per flop" (L2). L9 "The only cap is the edge of $R$." — obeyed: caps are each candidate's estimate of the edge, cap-set steps classified (L47).
DECISION: DERIV S4's one-step per-flop ranking among D3 and D6's arms at 15% precision, on the pre-registered pairs P1 = (D3, D6-a), P2 = (D3, D6-b), P3 = (D6-a, D6-b).
QUOTE: "The pair is settled in that mean's direction when |mean| > 2.64 SE, using E12 (b)'s two-term SE at 7 dof."

R-H0p (whole revision): PASS. Each reading restated: (1) ΔL_F per (batch, sequence) cell is the measured one-step real-loss decrease at a fixed state — a fact, not theory; U_ij on it is the measured per-flop comparison (facts-based; D̄ cancels only for Δ₁, L18). (2) Δ₁ is DERIV's order-1 prediction [truncation: order 1, kernel at θ, R dropped], printed beside, never decides. (3) Caps are each signed contract's own edge estimate (k32 for D3, k24 for D6); cap-set steps classified per E10, never called "inside". (4) S is a yardstick (L9). (5) D4 oracle arms not ranked (L7). (6) D6 readings conditional on the ppool gain (L38). No theory object is a design option, no estimate questions R, no spread is called a bound, no reference is a bar, nothing multi-step is called theory.

S3 (my round-2 STRUCTURAL) — RESOLVED. L11: one test per pair on each unit's cross-state mean contrast, E12 (b) two-term SE at 7 dof, |t₇| > 2.64 (Bonferroni over P1–P3, FWER 0.10). The cross-state mean per cell is a linear combination of cells, so E12 (b)'s crossed form applies to it exactly; the shared batches and F enter once, as units, so cross-state correlation no longer inflates the rate. Null check (theory5/S5COMMON12_check/pooled.py md5 706ceab5…, output pooled_out.txt; toy crossed design, not bench data): per-pair false-settle 0.020–0.034 (nominal 0.0333) and 3-pair union 0.060–0.103 at cross-state ρ = 0, 0.6, 0.9 and three batch/sequence variance mixes; conservative where the sequence component dominates. C_i are per-candidate constants charged at every state (L52–57), so averaging U over states keeps the per-flop sign meaning.
R-H7 addendum — APPLIED verbatim (L38–40): "every D6 reading at every state, and P1–P3's outcomes, are 'conditional on the ppool gain: open T6BIAS (estimator bias) and BESTGAIN (gain target)'"; bias_lw printed at k = 150 (L39, L87); no D6-vs-D3 design conclusion until BESTGAIN (L40).
K2 (cap orders): D3 k32 106.3 F, D6 k24 72.0 F, each as its signed contract states (L41–44) — a property of each signed design, not a stand-in difference; cost charged only to capped candidates. Where a step is cap-set, the cap estimate's own error moves the step (ACCOUNTS (7): 24→32 spread up to 12.5% at edge points), so part of a D3–D6 difference at cap-set states can come from the cap order: WORDING W8 below. 256-pool ρ̂ dropped: CE only, where the batch-only root test did not exceed the pool reference by 2× at any point (DESIGN §8 scope note, F21); fine as labelled (L47).
Cost recount: per state×batch 304 F builds + 768 F scoring ≈ 1072 F; ×32 = 3.43e4 F; + replay 2.3e3 + shadow 4.4e3 + Σ̂ 0.7e3 ≈ 4.17e4 F ≈ 6.3e12 flops (1.51e8 flops/F); ≈ 2 min compute at 2.9 ms/F — matches L66–70.
Earlier wording W1–W7: applied (L18 D̄ for Δ₁ only; L13 "unresolved"; L15 effort reason; L38 D6 label; L46 cap charged every step; L60 (i) record-only). W5 (frame stamp) only partly: L3 still reads "RULES_AT 1708912 HEAD 97bf7ff" — see W9.

Row:
- R-H0 PASS (Decision with precision, effort small–medium with reason, stop L15; Needed? L17–22; Lookups L79–84).
- R-H0a PARTLY_ANSWERED (the pair criterion and SE form are given — DERIV S4, E12 (b); the decreases at these states are not).
- R-H00 PASS (pre-registered P1–P3 feed DERIV S4; family rate ≤ 0.10 against the 15% precision; ~6.3e12 flops, 10–15 min proportionate).
- R-H1 PASS (each candidate traced to its signed contract, L33–44; D6 named a stand-in "D6's step rule on SOAP's memory"; D4 arms oracle, unranked). R-H1b: code not yet staged — trace items listed L86–88 (D6 m̂ exponent via state["step"], G̃ before batch k, c*/Σ̂ from the 56 unscored batches, cap orders, bias_lw print, U and two-term SE from the cell table); to be traced at code stage.
- R-H2 PASS (caps are labelled rough estimates of the edge; cap-set classified). R-H2a PASS (S3 resolved; SE exact for the linear readout).
- R-H3 PASS (Δ₁ order 1 labelled). R-H6 PASS (C_i counts disclosed and fixed at code audit; [model] amortisation excluded from settled pairs, L52).
- R-H7 PASS with the conditional label (open T6BIAS, BESTGAIN, cited verbatim).
- R-H8 PASS (predictions numeric, cost in flops and wall). R-H11 PASS (1 seed, CE only, single problem: preliminary, L3). R-H14 PASS (new item).
- Proposer triggers (checklist item 6): none new — Δ₁ vs ΔL_F is printed per candidate (the approximation carries its own check).
WORDING (non-blocking):
- W8 (L47): at cap-set states, say a D3–D6 difference includes the effect of the two cap orders (k32 vs k24; 24→32 spread up to 12.5% at edge points, ACCOUNTS (7)); print cap-set counts per candidate per state beside P1–P3.
- W9 (L3): frame stamp stale ("RULES_AT 1708912 HEAD 97bf7ff"); update to the current frame (e804811 or later).
- W10 (L63): (iv) is a property of the rule (convention), not a prediction to score; move it out of the prediction list.
Theory prediction (facts-based, preliminary; rule as revised): P3 unresolved 75%; P1 and P2 each unresolved 60%, settled toward D6 25%, toward D3 15% (cap cost dominates C_i for all three); family false settle under no effect ≤ 0.10 (rule property).

R-H0a: PARTLY_ANSWERED
SIGN gate=S5COMMON role=theory rule=R-H0a verdict=PARTLY_ANSWERED by=theory_admin:tm5 contract_md5=5dc5493c44e83fa2b9ba741dd553c219 items=R-H0a
ROW: PASS
SIGN gate=S5COMMON role=theory rule=ROW verdict=PASS by=theory_admin:tm5 contract_md5=5dc5493c44e83fa2b9ba741dd553c219 items=R-H00,R-H1,R-H1b,R-H2,R-H2a,R-H3,R-H6,R-H7,R-H8,R-H11,R-H14

## R-H1b TRACE (rev 1.2 code) — theory_admin:tm5 (fork), 2026-11-30, at cam's request (COORD term 2 standing permission)
RULES_AT: 6c6bc7d HEAD: 3109e62 FRAME_DIFF: read (CHARTER + SWARM_SETUP: every open why gets a test; admins propose; closed moves work back — none changes this trace)
Contract AUTHOR active_admin:am3-proposer (not tm5; FORK_CHECKLIST item 7 satisfied). Code traced (md5s verified): bench_s5c_readout.py c69bf0b423cb17c1004663de0e62d21f (installs as s5c_readout.py), run_s5c.sh 05ee5b15bfb4b892c3221a276e0bc4f0, README.md de51e49f3b8625339f8750bbe2aac0ab; imports at smoke: d6_onestep.py 3798cd92…, d4_onestep.py adc97393…, oh1.py d627076d…, bso.py 6e264a04…, stepgap.py 8d397113…, soap.py d90c23e2….
- A5 pair rule — AGREES. L94 TCRIT = 2.64; L478–482: U = mean over the 4 states of C_j·dL(d_i) − C_i·dL(d_j) per (batch, sequence) unit, then d4.e12_crossed (d4_onestep.py L618–633: E12 (b) two-term SE, divisors B−1, F−1, exact identity, conservative by σ_e²/(BF)), settled iff |t| > 2.64; no floor. The "2 SE + 1e-4 floor" cam saw is d4.e12_resolve (d4_onestep.py L117–118, L636–642), used only for the per-candidate E12 (d) resolvability print (L458), which contract L51 asks for as a record — it never enters P1–P3.
- A4 Σ̂ — AGREES. L204, L259–266: 56 readings on seeds 41008–41063, sample variance with divisor NS−1 = 55 dof; scored batches 41000–41007 never enter; c* from the batch-mean A2 step over the same 56 on set D (L275–288). Overlap print (L218–227) covers F/D/scored/Σ̂/train/held/shadow by input hashes; smoke: all 17 overlaps 0.
- A3 G̃ for D6-b — AGREES WITH THIS CONTRACT, labelled stand-in needed (W-C1). L347–360: prior_b = m̂_{k−1} + lam_sh ⊙ P(d_{k−1}), lam_sh = the replay shadow's running diag-G (pi1-averaged half-batch sampled-output readings, d6_onestep.py L127–135, L234), held before the scored batch: target-free and predictable (DESIGN M3). Contract L37 specifies exactly this ("λ state before batch k"). It is NOT D6 rev 4.6's own G̃ (fresh 4 sampled-output readings at θ_k, d6_onestep.py L440–455). CPU check at the smoke state θ_150 (S5C_code_check/lamcmp.py md5 9989dae8…, out 3ec73427…): per-tensor sums agree (ratio 0.84–1.20), but the transport vectors differ |T_shadow − T_fresh|/|T_fresh| = 0.61 (part of it the 4-reading reference's own noise); the transport is 5.6% of |m̂| and the difference 3.4% of |m̂|. So P3 (D6-a vs D6-b) measures transport with the shadow's λ, not D6 rev 4.6's transport; a design reading of P3 must say so. Not a code fault (the contract signed this object).
- A2 D3 inline — AGREES with D3 rev 3.6 L6, L27–28. L314–339: u = S's own step on the batch; η*_B = −m·u/(uᵀG_B u), m = bias-corrected first moment incl. the reading (bc1 = 1 − 0.9^t, t = step + 1); uᵀG_B u by JVP with the softmax Hessian (bso.py L80–88, CE); cap 0.999·ρ̂₃₂ on the step's own batch, unit direction rescaled (d4_onestep.py L513–522); +inf ρ̂ → uncapped, labelled noedge. D3's other arms (η*_m, η*_D, s_A) are not part of S5COMMON (contract L35) — none needed.
- Also: D6-a/b arms match d6_onestep.py L461–504 line for line except the G̃ source (above); D4 arms as D4 rev 2.2 (traced in D4_theory.md); R-H7 label D6LAB (L95) printed on every D6 row and P1–P3 line; bias_lw printed at k = 150 (L409–417, L472–474); cap-set counts per state beside each pair (L495, tm5 W8); C_i fixed in code (L89) as contract L52–57.
- Smoke vs contract (RUN PLAN 1: pass "S5C SMOKE OK", stop INVESTIGATE/OVERLAP): held — S5C SMOKE OK, no stop marker, overlaps 0, state md5 matches STATE SAVED. Values at cut sizes (1 batch, 64 F seqs, 3-dof Σ̂; contract: "no value check"): D3, D6-a, D6-b cap-set and dL_F < 0 (−0.023, −0.014, −0.013) with D1 the same sign (D1/dL_F 1.13–1.20), so the order-1 model agrees — batch-noise overshoot on 64 F sequences, not a code fault; D4-A3's coupled gain median 1.037 at 3 dof (oracle, not ranked). Record only; R-H7: nothing stops the plan on theory grounds.
WORDING (code print, non-blocking): W-C1 label D6-b's G̃ in the output as "shadow λ (pi1-averaged half-batch diag-G, held before batch k) — not D6 rev 4.6's 4-reading G̃ at θ_k" and P3's line likewise; W-C2 label the per-candidate "resolved/not resolved" column "E12 (d) record (2 SE + 1e-4), not the decision rule".
DECISION: DERIV S4's one-step per-flop ranking among D3 and D6's arms at 15% precision, on the pre-registered pairs P1 = (D3, D6-a), P2 = (D3, D6-b), P3 = (D6-a, D6-b).
QUOTE: bs_optimizer/active/inbox/2026-11-30_1840_active-admin_S5COMMON-readout-rev1.2.md | The pair is settled in that mean's direction when |mean| > 2.64 SE, using E12 (b)'s two-term SE at 7 dof.
ROW: PASS
SIGN gate=S5COMMON role=theory rule=ROW verdict=PASS by=theory_admin:tm5 contract_md5=5dc5493c44e83fa2b9ba741dd553c219 items=R-H1,R-H1b,R-H7

## R-H1b TRACE delta (code r13/r14, installed c12b9e2) — theory_admin:tm5, 2026-11-30
RULES_AT: 6c6bc7d HEAD: c12b9e2 FRAME_DIFF: read (SWARM_SETUP small edits; none bears on this trace)
Files (md5 verified on the installed tree): bench/s5c_readout.py 9865e328a3e03047be372828db18f6da (= code_r13 = code_r14 Python), bench/run_s5c.sh da55b876133ea5e71ce3c419ca278ec2, bench/wrap_common.sh 7cf5f346565601234f443950799fcaeb. Traced against my r12 trace (bench_s5c_readout.py c69bf0b4…, run_s5c.sh 05ee5b15…). Contract unchanged: S5COMMON rev 1.2, md5 5dc5493c44e83fa2b9ba741dd553c219 (no later revision in active/inbox).
Hunks touching a theory quantity (diff r12 -> r13; r13 -> r14 changes only the wrapper):
- (1) D3 cap factor: RCAP_D3 = 1.0 (s5c_readout.py L82, applied L350: e3 = min(η*_B, 1.0·ρ̂₃₂)). AGREE. D3 rev 3.6 L28 defines D3's cap as "one ρ̂₃₂(u) per state … Every η and the s_A grid capped at it" — ρ̂₃₂ itself, no 0.999; the installed D3 code (bench/d3_scale.py L128 RCAP = 1.0, traced PASS) does the same. S5COMMON rev 1.2 L35 says only "D3: SOAP's direction at η*_B, capped", i.e. D3's own cap. r12's 0.999 was the departure; r13 aligns the D3 candidate with D3's object. The 0.999 guard stays for D6-a/b and D4 c* (CAPF L83, printed). CAPLAB for D3 now reads "cap-set (at rho^_32 …; may have left R)" — correct.
- (2) check_f1c (L423–456): before use, every state's held-out vs F1c's logged held-out (json md5-pinned a9cde7cf…, d4_onestep.py L130) at rel ≤ 1e-6; GPU mismatch → REPLAY MISMATCH, exit 1. AGREE as a provenance/object-identity stop (R-H1: the states are F1c's states). Achievability: D3's gated repro on the lane reproduced F1c 15/15 exactly with TF32 off (D3_theory.md SCORED d3_repro), so 1e-6 is reachable on that path. Per the D1 ruling (cross-path last-bit differences amplified by a chaotic map; TF32 forced by TORCH_ALLOW_TF32_CUBLAS_OVERRIDE), a mismatch on a different node or TF32 setting is a path difference, not a theory result: if it fires, classify it so (D1_theory.md ruling), and the fix is the path, not the tolerance. The CPU smoke's 0.0043 at k=150 is expected (CPU arithmetic) and only flagged. The wrapper logs tf32 flags (d4 tf32_flags) — keep them in provenance.
- (3) d4.NB set for per_tensor_grams and restored in a finally block (L276–281). AGREE: no leak into other candidates' Gram shapes.
- (4) Σ̂ label "across-batch estimate, 55 dof" and the x half-split print (L302–308): record only, AGREE. η*_B labelled "[estimate: batch of step k; biased ratio, E2]" (L352): AGREE, and now known to matter (below).
- Pair rule unchanged: TCRIT 2.64 (L100), U averaged over the 4 states with E12 (b) two-term SE (L535–539). Σ̂ 56 readings/55 dof, c* on set D, ΔL_F per sequence, D6 label (D6LAB L101), cap-set counts: unchanged from r12, AGREE.
- (5) NaN t at SE = 0 (L537–539) reads "unresolved". Under E12 an exact zero spread with a zero mean is neither side; a non-zero mean with SE = 0 is not reachable in a gated run (continuous ΔL_F). "unresolved" is acceptable; "degenerate (SE = 0)" is clearer — WORDING W-C4, non-blocking.
- W-C1 (label D6-b's G̃ and P3 "shadow λ, not D6 rev 4.6's 4-reading G̃"): only in the docstring (L30, L360), not in the printed P3/D6-b lines — still open, WORDING. W-C2 (resolvability column "E12 (d) record, not the decision rule"): header L504 says "E12 (d) resolvability" without "record, not the decision rule" — partly applied, WORDING. Both non-blocking; carry to the RUN-line note.
R-H7 on D3's new result (D3 SCORED d3_onestep: η*_B cap-set at ρ̂₃₂ at every state, raw η*_B 3–15× η*_D; N on F resolved negative at all 5 resolvable states): S5COMMON's D3 candidate is the same object (η*_B capped at ρ̂₃₂ on the step's batch), so at these states it will be the cap-set step, its scale set by the R estimate, not O4. P1/P2 (D3 vs D6-a/b) still read a measured per-flop decrease of the design's own step — a valid facts-based comparison — so NO HOLD. Label (WORDING W-C3): D3 rows and P1/P2 "conditional on D3's batch-scale result: D3's step is cap-set at ρ̂₃₂ at every state (same-batch η*_B biased up, E2); a D3–D6 difference compares D6 with a cap-set step, not with an O4-scaled step", and print D3's cap-set count beside P1/P2 (already printed per state).
Self-tests: s5c_readout.py has no separate unit test; the r14 smoke (held/S5COMMON/smoke_r14/) shows S5C REPLAY OK, S5C OK, PROVENANCE UNCHANGED, CPU F1c CHECK flagged as designed, no OVERLAP/INVESTIGATE.
Verdict: R-H1b delta PASS, no code change required; WORDING W-C1 (open), W-C2 (partly), W-C3 (D3 label), W-C4 (degenerate) for the RUN-line note.
SIGN gate=S5COMMON role=theory rule=ROW verdict=PASS by=theory_admin:tm5 contract_md5=5dc5493c44e83fa2b9ba741dd553c219 items=R-H1,R-H1b,R-H7

Counted QUOTE for gate v6 (format; theory_admin:tm5, 2026-11-30): the readout's SE rests on ESTIMATORS E12 (b), the crossed design.
QUOTE: bs_optimizer/theory/ESTIMATORS.md | B batches (arms) drawn iid, each scored on the same |F| sequences drawn iid and independently of the batches

Scoring of s5c_replay_ce_s5 (tm5, COORD term 2): log $SCRATCH/hn_logs/node/s5c_replay_ce_s5.log ends after the provenance header (REPRO/CONTRACT/PINS OK, no REPLAY or STATE SAVED line); stopped by the coordinator, nothing measured.
SCORED: s5c_replay_ce_s5 | pass REPLAY OK k=10,20 and STATE SAVED (contract L76) | none: stopped by the coordinator after 23 s (exit 143; one-node rule, FL31) | missed | no prediction tested; rerun under the same RUN line
MISS-ROUTED: s5c_replay_ce_s5 | no task: coordinator stop, FL31

## Scoring s5c_replay_ce_s5 (theory_admin:tm5, 2026-11-30, COORD term 2)
Read in full: $SCRATCH/hn_logs/node/s5c_replay_ce_s5.log (exit=0; REPLAY OK k=10,20; STATE MATCHES F20 k=150 and k=500 max rel 0.00e+00; REFERENCE MD5 OK k=500 abecb63c…; STATE SAVED k=150 5cdec3c8…, k=300 ce809860…, k=500 e5fc3049…, k=550 2458422d…; ALLDONE replay 489s; PROVENANCE UNCHANGED; S5C REPLAY OK). Installed s5c_readout.py md5 9865e328… = my traced version. Contract rev 1.2 RUN PLAN L76: pass `REPLAY OK k=10,20`, `STATE SAVED k=… md5=…`; stop `REPLAY MISMATCH` — all pass markers printed, no stop marker.
SCORED: s5c_replay_ce_s5 | REPLAY OK k=10,20 and STATE SAVED k=… md5=… (rev 1.2 RUN PLAN L76) | S5C REPLAY OK; REPLAY OK k=10,20; states 150/300/500/550 saved; k=150 and k=500 = F20 exactly (max rel 0.00e+00); 489 s; provenance unchanged; $SCRATCH/hn_logs/node/s5c_replay_ce_s5.log | held | replay passed as predicted

Labels carried to s5c_readout_ce_s5's scoring (COORD term 2):
1. D6-a/b rows: "conditional on D6's scale result". The D6 candidates' scale is η* = −a₁/uᵀGu with a₁ = ⟨mix, u⟩, u = −P̃·mix (s5c_readout.py L376–379, = d6_onestep rev 4.6's self-projection numerator, bench_d6_onestep.py L489–492), which D6's scoring and d6_test_etaD showed sends every arm to the cap (32/32) where the capped steps raise L_F; D6 rev 4.7/4.8 adopts the ḡ_D numerator. S5COMMON's D6 rows are therefore read at rev 4.6's capped scale.
2. D3 row: "η*_B overshoots per D3" (D3_theory.md scoring: m·u/g_D·u = 5.7–17.6; am4's survey 516ce0dc; S5COMMON's D3 row at the cap, RCAP_D3 = 1.0, s5c_readout.py L336–343).
3. Existing labels stand: W-C3 (D3 rows and P1/P2 "conditional on D3's batch-scale result: D3's step is cap-set at ρ̂₃₂ at every state") and "conditional on the ppool gain: open T6BIAS and BESTGAIN" on D6 rows (printed in the replay log header, L32).
So P1–P3 compare capped candidates; any settle is a reading of capped steps, not of the designs' intended scales.
