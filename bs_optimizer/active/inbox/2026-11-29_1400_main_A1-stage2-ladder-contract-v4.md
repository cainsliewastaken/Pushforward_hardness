# A1 stage 2 ladder — contract v4 (delta on v3): reference-free run

Main agent, 2026-11-29 ~14:00 PT. Delta on `active/inbox/2026-11-29_1900_main_A1-stage2-ladder-contract-v3.md`; everything not stated here is v3.

## Why
Stage 1b (`$SCRATCH/hn_logs/bso_A1s1b_rt`, results.json md5 bf58409fcc9263e3613557a8d301bd2b) ended **INCONCLUSIVE**: starts in S 4/4, dec_D spread 0.251 (> 0.10), lowest start `lbmin` check fail (no step accepted after its rescale into S). By v3's dependency clause the contract returned to the main agent, who took it to the owner. **Owner decision (2026-11-29, option 2):** run stage 2 without the 1b reference.

## Decision (R-H00), replacing v3's
- **Next decision this changes:** as v3 — which series orders the stage 3 decomposition must carry at this state (can the operator direction work at order 1, or must it model order 2+).
- **Read as:** the smallest $n_0$ with $d_{(n_0)}$ and $d_{(n_0+1)}$ within 10% of each other in true decrease on D (the ladder has stopped changing). If orders 1–3 never agree, the answer is "≥ 3 needed" and is reported so.
- **Precision:** each rung's true decrease on D and F to ~10% relative to the neighbouring rung. No finer.

## Changes to v3
1. `YNOREF=1`: the wrapper accepts the 1b verdict INCONCLUSIVE (still pins its results.json and d_lo md5s); missing verdict still aborts.
2. Stop rule: two consecutive **eligible** orders within 10% of each other on D (no condition relative to d_lo). A rung is eligible only if its dec_D is finite and > 0, its solve accepted at least one step (best_iter > 0), and it was not cut by the soft deadline (audit H1/H2/S5: a rung that did not move would otherwise "agree" with its start). `stop_eligible` is stored per row.
   - **Known bias:** start (a) begins at $d_{(n-1)}$, so consecutive rungs are biased towards agreeing (the bias closed N1 raised for start (b)). An early stop is therefore read as "the ladder stopped changing from its chain start", not as independent agreement.
3. Start (b) (d_lo) is off.
4. d_lo remains a series-check gate point (a point in S; the gate is a code check of the series, not a comparison) and the distance/ratio columns to d_lo are reported **for orientation only**, flagged in results.json.
5. Orders 1 2 3 (v3's interactive-node default); smoke r4 projection worst 1815 s.

## Labels
Every stage 2 fact: "1 seed, 1 state, preliminary; no 1b reference (1b inconclusive)". Never "d*".

## Predictions
The theory admin's v3 note n1/n2 readings (truncation error barely falling for n ≤ 6 on the edge of S; $\Phi_n(d_{(n)})-L_D$ as the main reading) do not use d_lo and stand. v3's proposer expectations stand where they do not reference d_lo: $d_{(1)}$ on the edge of S with $\Phi_1(d_{(1)})<L_D(\theta+d_{(1)})$ (70%); SOAP's dec_F below 1% of every rung's (80%). Main agent, new: orders 2 and 3 agree within 10% (50%).
