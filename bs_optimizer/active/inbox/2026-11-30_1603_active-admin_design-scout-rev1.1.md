# Design scout (rev 1.1): which cheap point of the design space is closest to the batch best step per flop? (structural proposal; active admin am2-proposer (fork), 2026-11-30; owner-ordered)
**Why question:** what limits the accuracy per flop of our designs, and which cheap combination of memory, operator, refresh and scale does the theory say comes closest to the batch best step (BEST_STEP §7, Theorem 10) per flop? Status: structural proposal for the four masters' review. **No runs are proposed here**; each recommended candidate becomes its own contract.

## Decision (R-H00)
- **Next decision:** which 2–3 designs get contracts next, after OH1 (the one line so far: ~250 F/step CE, ~1080 F/step MSE, against SOAP 4.14 F/step; OH1v4 rev 3.1 L79–84, OH1v4-MSE rev 2) and with OH1 v5 on hold (OH1v5_active.md, am2 block) and the MSE derived gain held behind MSEgap.
- **Precision:** an ordering into "contract now / later / not cheap"; cost to ±50% (flop counts below are estimates by the stated method) and the predicted per-step gain to a factor 2 (theory master's column). **Effort: small** (reading and arithmetic; no runs). **Stop:** this table with the theory master's column filled, and the masters' review.

## Needed? (R-H0)
- **R-H0a: PARTLY_ANSWERED.** Order-1 statements give, per candidate, the sign or bound of its one-step effect: O3 (G-norm error of any operator), O4 (scale along any u, exact for Φ₁), M2 (transport), MEMORY_GAIN Thm 5 / 5W (optimal predictable scalar gain at order 1), E10 (the cap is the edge of R, part of the target), E11 (excess at O4's scale). Not decided: sizes on this bench, and anything multi-step (§8 L191).
- **R-H0b: PARTLY_MEASURED.** F20 (CE, 1 seed, θ_150/θ_500, preliminary): information 0.0636/0.0193 nats vs operator 0.0011/0.0028, memory share 0.954. MF3 (3 seeds, tuned published Muon, lr_M 0.04, aux 0.16 CE / 0.08 MSE; flops 0.83× SOAP): side by side per step CE 1.1957 vs SOAP 1.3419 (F1c), MSE 2.5458 vs 10.8754 — references, not a bar; why is open (R8, R9). F5/AF2: pooled stand-in gain ranges contain 0.1. P7 item 1 (1 seed, preliminary): G drift at Δ=1 0.135→0.018 from k=50 to 500; item 2: lagged-operator ray at L=10 recovers 0.09–0.23 of the full-information ray. F21: batch k32 root test within ×2 of the order-32 reference on CE; on MSE along GN it overstates up to 75.84 early. OH1 v4 CE: derived vs fixed gain unresolved (+0.0043, SE 0.016, 3 seeds); MSE: derived gain 2.7× worse (2 seeds, preliminary; MSEgap open).
- **R-H0c: NOT_DONE_BEFORE as a scout.** Candidates touching held items say what differs: transport (OH2/OH3: bug fixed, published optimizer, derived gain), measured gain (OH5), diagonal account (OH4), OH1 v5 (held). C6, C8–C11 not touched.
- **So the task is:** a theory-and-facts enumeration; the masters decide which rows become contracts.

## Axes (each pruned to what the theory backs)
- **Memory:** M0 fixed β (published: SOAP 0.9, Muon 0.95); M1 derived pooled gain (MEMORY_GAIN Thm 5; MSE held behind MSEgap); M2 weighted gain g*_{G̃} = tr(ΠG̃⁺P)/tr(G̃⁺GG̃⁺S) for the design's own operator (Thm 5W §3(b); its §5 notes the owner question under BEST_STEP L23); M3 GN transport Gd (DESIGN M2 truncation; OH2/OH3 held).
- **Operator:** diagonal (Adam), Kronecker eigenbasis (SOAP), polar (Muon: no DESIGN statement derives it; O3 measures its error and O4 its scale), k CG/resolvent iterations on the batch G in SOAP's basis (O2.2/O2.5; [quoted: CG minimises the G-norm error over the Krylov space]), low-rank GN.
- **Refresh:** published every 10 steps; P7's lag rule (lagged G as a labelled stand-in, CHARTER L393; L for the late phase from P7 rev 5.1).
- **Scale and cap:** scale rule O4 (one forward-mode product) or published fixed rate; the cap is always the edge of R by a labelled estimate (E10; never a design option). The R estimate is refreshed every L steps and **carried between refreshes as a labelled lagged stand-in** ("R estimate carried, lag ≤ L", like the lagged operator, CHARTER L393; a rough R suffices, L401), with its error measured against the fresh estimate at each lag in the first measurement of any contract that uses it.

## Cost method
Matrix products only, as `bso.py`/F1c; F ≈ 1.51e8 flops. SOAP 4.14 F; Muon 3.44 F (MF3: 5.193e8/step, 0.83×); Adam 0.72× (AF3). Ψu (O4): ≈ 2 F (DESIGN O5, 2kF at k=1). One CG iteration on G_B: one JVP + one VJP, 2–4 F (to be counted by series_flops). Root-test R estimate at K=24–32: 26–34 F per evaluation, carried over L steps: +2.6–3.4 F/step at L=10 (+0.6–0.8× SOAP), included in every "with cap" cost below. The lag-error check (fresh estimate at each lag) is a one-off cost of the first measurement, not a per-step cost.

## Candidates (predicted gain per step: theory master, in parallel; sign/bound column from the cited statement)
| id | memory × operator × refresh × scale | backing | facts | cost/step vs SOAP (no cap / with cap carried, L=10) | sign or bound (order 1) | gain (tm) |
|---|---|---|---|---|---|---|
| D1 | M0 (0.95) × polar × — × O4 | O4, E11 | MF3, MF1 | 1.3× / 2.0× | O4 ≥ any fixed scale along u for Φ₁ | — |
| D2 | M2 × polar × — × O4 (waits on the OWNER QUESTION, L23) | Thm 5W(b), O4 | MF3, F5/AF2 | 1.3× / 2.0× | g*_{G̃} ≤ excess of any predictable g at fixed G̃ | — |
| D3 | M0 (0.9) × SOAP × 10 × O4 | O4, E11 | F1c, F20, F10 | 1.5× / 2.2× | as D1 | — |
| D4 | M2 × SOAP × 10 × O4 (adoption waits on the same OWNER QUESTION) | Thm 5W(b), O4 | F20 (info 0.954), F5 | 1.5× / 2.2× | as D2 | — |
| D5 | M0 × SOAP+k CG (k=1–3, warm start = SOAP's u) × L × O4 | O2, O3, O4 | F20 (operator small on CE), P7 item 2 | 2.0–3.4× / 2.7–4.1× | O3 error non-increasing in k | — |
| D6 | M3 × SOAP × 10 × O4 | M2, O1 | OH2/OH3 (held, re-impl.), F9 | 2.0× / 2.7× | transport removes the carried-mean bias at order 1 | — |
| D7 | M1 × SOAP × 10 × O4 (CE only) | Thm 5 | OH1 v4 CE tie | 1.5× / 2.2× | none beyond D4's | — |
| D8 | OH1 line (order-k scale, cap every step) | O5 | OH1 v4 | 60× CE / 260× MSE | reference line, not cheap | — |
| D9 | low-rank GN (rank r) | O2.1 | none | ≈ (4.14 + 4r F)/4.14 | — | — |

## Ranking rule (provisional)
Predicted per-step order-1 decrease (tm column) ÷ cost with cap; until tm's numbers land, ordered by (i) F20's 0.954 memory share (CE, preliminary): memory rows before operator rows; (ii) cost ≤ 2× SOAP; (iii) facts at 3 seeds before 1-seed ones. (iv) rows waiting on an owner question go after those that do not. Provisional order: D1, D3, then D2 and D4 (waiting on the owner's answer on L23), D7, D5, D6; D8, D9 not cheap. Costs are unchanged from rev 1 (rev 1's "L=10" column already assumed the carry); only the owner-question rule moves D2 and D4 down.

## Recommended contracts (each starts with one-step measurements at saved states, charter §3 / R-H7)
1. **D1 — why:** how far is tuned Muon's fixed-rate step from the order-1 optimum along its own direction (O4's η*), and how much of the per-step decrease does that scale recover? Decision: whether the next design keeps the polar direction with a derived scale. First measurement: η*/(fixed rate) and Φ₁ decrease at saved MF3 states (states must be saved by one replay; none are saved now).
2. **D3 — why:** how far is tuned SOAP's fixed-rate step from O4's order-1 optimum along its own direction, and does that differ from D1's answer for Muon? Decision: whether a derived scale is operator-independent or the operator decides the gain from it. First measurement: η*/(fixed rate) and Φ₁ decrease at θ_150/θ_500 (saved, F20) and later SOAP states, with the carried R estimate's lag error.
3. **D2 (waits on the OWNER QUESTION, sent by the coordinator) — why:** is Muon's fixed momentum (1 − 0.95) near Thm 5W(b)'s g*_{G̃} for its own operator, on both losses? Decision: whether the memory direction's next gain is 5W-weighted. No contract until the owner answers on L23. First measurement then: the plug-in g*_{G̃} against 0.05 at D1's saved states, as a plug-in stand-in with its error.
4. **D4 (after MSEgap; adoption waits on the same owner question) — why:** at SOAP's operator, does g*_{G̃} differ from the pooled target where the small-λ directions carry low χ (5W §4(a))? Decision: M1 vs M2 for the SOAP-basis line, after MSEgap. First measurement: the two targets at θ_150/θ_500 and MSEgap arm B's saved states.

## Lookups
Theory: BEST_STEP §7, §8 L189/L191, L23; DESIGN M2, O1–O5; MEMORY_GAIN Thm 5, 5W (f7ce376); ESTIMATORS E10, E11; TOOLS T2. Facts: F1c, F5, F9, F10, F20, F21, AF2, AF3, MF1, MF3, P7 items 1–2 (RUNS 380, 382), OH1 v4. Tried before: OH1–OH6 (on hold), OH1 v5 (held), C6–C11. Movement: new item; stuck loop: no. Labels: every 1-seed fact preliminary; MSE gain results held behind MSEgap.

## CHANGES (rev 1.1)
1. R carry: the OWNER QUESTION is replaced by the allowance settled in the swarm (CHARTER L393, L401): a labelled lagged stand-in, lag error measured against the fresh estimate.
2. Cost: the cap's cost is stated for the carry only (+0.6–0.8× SOAP at L=10); the table's numbers are unchanged (rev 1's second column already assumed L=10).
3. D2 (and D4's adoption) marked as waiting on the per-mode-weight OWNER QUESTION (L23; Thm 5W §5); ranking rule (iv) added; order now D1, D3, D2, D4, … (was D2, D1, D4, D3, …); D3 added as recommended contract 2; D2 and D4 follow the owner's answer.
4. Theory master's gain column left empty for tm3.
