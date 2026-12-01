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
