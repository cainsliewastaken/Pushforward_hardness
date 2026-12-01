# Design scout (rev 1.3): which cheap point of the design space is closest to the batch best step per flop? (structural proposal; active admin am2-proposer (fork), 2026-11-30; owner-ordered)
**Why question:** what limits the accuracy per flop of our designs, and which cheap combination of memory, operator, refresh and scale does the theory say comes closest to the batch best step (BEST_STEP §7, Theorem 10) per flop? Status: structural proposal for the four masters' review. **No runs are proposed here**; each recommended candidate becomes its own contract. **Single-problem:** every fact below is from one synthetic teacher-sequence task (`bench/yardstick_seq.py`; CE and MSE are two losses on it); the ranking is re-ranked across the problem classes in $SCRATCH/training_data by BENCH2 (`active/inbox/2026-11-30_*_active-admin_BENCH2-multi-problem.md`, being drafted; CHARTER "Do not optimize for one problem").

## Decision (R-H00)
- **Next decision:** which 2–3 designs get contracts next, after OH1 (~250 F/step CE, ~1075 F/step MSE; OH1v4 rev 3.1 L79–84) with OH1 v5 on hold and the MSE derived gain held behind MSEgap.
- **Precision:** an ordering into "contract now / after an owner answer / not cheap / not at scale"; cost to ±50%; per-step gain to a factor 2. **Effort: small** (no runs). **Stop:** this table and the masters' review.

## Needed? (R-H0)
- **R-H0a: PARTLY_ANSWERED.** The theory master's prediction (submitted, not yet merged into theory/: `theory/inbox/2026-11-30_1602_theory-admin_design-scout-predictions.md`, md5 5f19f05f…, e35c2fc; "tm3 pred." below) lists 11 choices the theory decides (its §5: cap = edge of R; exclude the current reading; no pi1/single-reading gains; project onto range(G); O4's η* = 1 at G̃ = G; order-k models only inside ρ(u); scale read on unseen sequences; momentum drops transport, …). Left open: transport's size, ê(K), ê for Muon, g*_{G̃} vs g* on MSE, late L, end loss (§8 L191).
- **R-H0b: PARTLY_MEASURED.** F20 (CE, 1 seed, preliminary): memory 0.954 of the one-step split; full-information GN direction +35% over SOAP's operator at θ_500 only (θ_150 edge-bound, sign undetermined). MF3 (3 seeds; per step, references, not a bar): Muon − SOAP CE −0.1462, MSE −8.3296, flops 0.83×; why open (R9). F5/AF2, F3/F17, F21, P7 items 1–3, OH1 v4 CE tie (+0.0043, SE 0.016), MSE 2.7× worse (2 seeds; MSEgap).
- **R-H0c: NOT_DONE_BEFORE as a scout.** Held items touched (OH2/OH3 transport, OH5 gain) say what differs. C6, C8–C11 untouched.

## Axes, cost and cap
- Memory: M-a fixed β; M-b pooled gain (Thm 5, gradient-error target); M-c weighted gain g*_{G̃} (Thm 5W §10.3(b), the order-1 *loss* target of a preconditioned step; its per-direction weighting is **a design choice, not the theory's step**, allowed by the owner, CHARTER L409: "a design may use MEMORY_GAIN Theorem 5W's per-direction (curvature-weighted) weighting of the gain, labelled as a design choice and not as the theory's step"); M-d GN transport (DESIGN M2). Operator: diagonal, Kronecker/SOAP, polar/Muon (no theory statement; E11's ê is a readout, not a prediction), K CG steps (O2.5), low-rank GN. Refresh: P7 lag (L393). Scale: O4.
- **Cap:** always the edge of R by a rough labelled estimate (E10; L401). Carried between refreshes as a labelled lagged stand-in, error measured against the fresh estimate at each lag (L393, L401; settled in the swarm). Rough R (F21 r_lin) 3.0 F fresh ≈ +0.7× SOAP, ≈ +0.07× carried at L = 10; the order-32 test (106.3 F/step) is not used.
- Cost: matrix-product flops, SOAP 6.255e8/step = 1×; Muon 0.83×; Adam 0.72×; O4 +0.7–1.0×; K CG +0.7K–1.0K×; tm3 pred. §7. Memory per parameter at LLM scale decides first (≤ 2P + O(1)/tensor).

## Candidates (gain column: tm3 pred., one-step, facts-based unless marked; CE, 1 seed)
| id | design | cost (with cap carried) | tm3 pred., one step | status |
|---|---|---|---|---|
| D4 | M-c (5W weighting: design choice, L409) × SOAP × 10 × O4 | ≈ 1.8–2.1× | memory carries ≈ 0.95 of headroom (F20); M-c is the order-1 loss target [exact, Thm 5W]; size not measured (MSEgap B) | contract now (owner yes, L409) |
| D2 | M-c (5W weighting: design choice, L409) × polar × O4 | ≈ 1.6–1.9× | as D4 for Muon's G̃; ê readout for the direction | contract now (owner yes, L409) |
| D6 | M-d(a) GN-diagonal transport × SOAP × O4 | ≈ 1.8–2.1× (+2 rotations, 0P) | transport ∝ partialness (I − ηGP̃)ḡ (O1, M2) [exact]; size [open] | contract now |
| D3 | M-a × SOAP × 10 × O4 | ≈ 1.8–2.1× | (1 − frac) of the line-optimum decrease; SOAP late short (F3 s_line 1.9 to ≥ 8); end loss not predicted (F17, L191) | contract now |
| D1 | M-a × polar × O4 | ≈ 1.6–1.9× | as D3; plus ê(u_Muon) readout (E11) | contract now |
| D7 | M-b × SOAP × O4 | ≈ 1.8–2.1× | gradient-error target, not the loss target (Thm 5 vs 5W); CE tie measured | after MSEgap |
| D5 | M-a × SOAP + K CG × L × O4 | ≈ 1.8–2.1× + 0.7K–1.0K× | with M-a memory a few % of corner b; toward +35% only with better memory, θ_500 | after a memory row |
| D8 | OH1 line (O5 order-k + R every step) | ≈ 80× (CE) | per-step decrease would need to grow ∝ cost | not cheap |
| D9 | low-rank GN, rank r | +r(2–3)F, +rP memory | excess = G-mass outside top r (O3) [open as a statement] | not at LLM scale (r > O(1)) |
Removed (theory decides against, tm3 §5 item 4): per-direction or single-reading gains (pi1, per-direction χ̂) — Thm 1, Prop 2, Cor 4, and an OWNER QUESTION under L23.

## Ranking (single-problem; predicted one-step gain ÷ cost)
Rule: tm3's predicted share of headroom ÷ cost with cap carried; memory rows first (≈ 0.95 share), operator rows after (≈ 0.05 share with M-a memory). Order: **D4, D2, D6, D3, D1** (now; D4/D2 no longer held, owner yes, L409), D7 (after MSEgap), D5; D8 not cheap; D9 not at scale. BENCH2 re-ranks across problems.

## Recommended contracts now (each starts with one-step measurements at saved states, charter §3 / R-H7)
By the existing ranking, now that the hold is lifted (L409), the top of the list is D4 and D2 (5W weighting labelled a design choice), then D6, D3, D1. D4's first measurement is the two gain targets (Thm 5 vs 5W) at θ_150/θ_500 and MSEgap arm B's saved states; D2's is the plug-in g*_{G̃} against Muon's 0.05 at D1's saved states, each a plug-in stand-in with its error. The three below keep their rev 1.2 text.
1. **D6 — why:** how much of the one-step headroom does SOAP lose by carrying β₁m instead of the transported prior (M2), as a function of how partial its step is? Decision: whether the next memory design carries transport. First: one-step at θ_150/θ_500 (saved, F20) and late P7 states. Differs from OH2/OH3: published SOAP, bug fixed, O4 scale, GN-diagonal transport (no extra pass).
2. **D3 — why:** how far is tuned SOAP's fixed-rate step from O4's η* along its own direction, early and late? Decision: whether the next design derives its scale. First: η*/rate and Φ₁ decrease at the same states, with the carried R estimate's lag error.
3. **D1 — why:** the same for tuned Muon, plus ê(u_Muon) (E11): how close is the polar direction to d_GN in the G-norm (bears on R9)? First: MF3 states saved by one replay, then one-step readouts.
D2/D4: owner answered yes (L409); see the paragraph above.

## OWNER QUESTIONS (from tm3 §6, not settled in the swarm)
1. Thm 7 shrinkage toward the pool (L23). 2. A W-weighted pooled gain (Thm 5W §10.5; D2, D4): **answered yes** (L409), as a labelled design choice. 3. Any per-direction gain as a per-mode trust level (L23; also excluded by Thm 1, Cor 4). 4. Any Gaussian-model constant (E3, E4) as a design constant (L23). The R carry is settled (L393, L401), not asked.

## Lookups
Theory: BEST_STEP §7, §8 L189/L191, L9, L23; DESIGN M2, O1–O5; MEMORY_GAIN Thm 1, 3, 5, 5W; ESTIMATORS E1, E2, E7, E9–E11; tm3 pred. (inbox, not merged). Facts: F1c, F3, F5, F17, F20, F21, AF2–AF4, MF3, P7 items 1–3, OH1 v4. Tried before: OH1–OH6, OH1 v5 (held), C6–C11. Movement: new item; stuck loop: no.

## CHANGES (rev 1.2, from rev 1.1)
1. Single-problem label and BENCH2 re-ranking (owner, CHARTER "Do not optimize for one problem").
2. Gain column filled from tm3's submitted prediction (cited as inbox, not theory/); costs restated on tm3's/F21's basis (rough R r_lin 3.0 F; O4 +0.7–1.0×).
3. Removed per-direction gains (theory decides against); D8 not cheap; D9 not at LLM scale; D7 after MSEgap (gradient-error target).
4. Re-ranked: D4, D2 (held), D6, D3, D1, D7, D5 (was D1, D3, D2, D4, D7, D5, D6); recommended now: D6, D3, D1.
5. tm3's four owner questions added; the R carry stays settled (L393, L401).

## CHANGES (rev 1.3, from rev 1.2)
1. Owner answer (CHARTER L409): the hold on D2 and D4 is dropped; the 5W per-direction weighting is labelled a design choice, not the theory's step, wherever used; ranking order unchanged; D4 and D2 now head the recommended contracts by that order. No other change.
