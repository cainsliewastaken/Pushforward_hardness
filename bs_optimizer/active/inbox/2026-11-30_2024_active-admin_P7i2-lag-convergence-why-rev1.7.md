# P7i2-why (rev 1.7): what a lagged operator loses, ê(L) for a computable u_L(τ), under a pre-registered side rule at a new state (active admin am4, proposer fork, 2026-11-30)
AUTHOR: active_admin:am4-proposer (fork). RULES_AT: 7d8eaea HEAD: 2c733c8 FRAME_DIFF: read (CHARTER appendix 2026-11-30: one GPU node; one theory admin; self-dependent estimates flagged then judged; restart line ~400k; none changes this contract's method). Replaces rev 1.6 (1d406bff); CHANGES at the end.
**Why question:** how much of the order-1 decrease does a lagged Gauss–Newton solve u_L = −G_{k−L}⁺ḡ lose, as E11's ê(L) = 1 − cos²_{G_k}(u_L, d), at L = 5 and 10, read with its τ-spread (not an error bound) and d's bias stated separately? Rev 1.4's run at k = 500 (p7i2_solve_k500, scored by tm5, P7i2_theory.md "Scoring: p7i2_solve_k500") left the side unresolved at every L: its rule needed the τ = 1e-4 and τ = 1e-6 legs to agree, and W12 excluded every τ = 1e-4 leg because the damping alone moved the baseline ê(0, 1e-4) to 0.305. τ = 1e-4 measures the damping at that state, not the lag (tm5 R-H2b, per-step cause (1), target). The item-2 why of rev 1.4 is answered: the lagged operators have a near-null spectral tail (q 0.06–0.13), not an exact null part and not symmetry residue (tm5, same note).
Sources: tm5's scoring and WHY-OPEN/TEST lines (P7i2_theory.md, scoring section); run `$SCRATCH/hn_logs/bso_P7i2/solve_k500/` (solve.log md5 a5b1f310…, out/results.json md5 a601192a…; L63/96/129/202/214) (K-W17); item 2 `$SCRATCH/hn_logs/bso_P7r5_item2/out/results.json` (md5 31fc66ff…; item2/400 gbar and replay_check) and item2.log L318/L321 (K-W18). ḡ is item 2's chosen m-K direction (K = 1), G on set D (seed 31001, 1024 rows), scoring on F (seed 31002). All 1 seed, CE, preliminary; not a closure of D5.
DECISION: what DERIV's refresh L (DERIV rev 1.10 S1/S3, held [open]) uses as the size of a lagged operator estimator's loss ê(L), with its τ-spread (not an error bound) and d's bias stated separately, read at one new state under a rule fixed before its data.

## Decision (R-H00)
- **Next decision:** DERIV's refresh L. It is [open] now and no lagged-operator input enters DERIV (rev 1.10; tm5's scoring "DERIV: refresh L [open], no lagged-operator input"). DERIV values a lag by E11 from ê(L) (E11 valuation per tm5's P7i2 R-H0a; per-flop use per DERIV rev 1.10 / PERFLOP Prop. 1.3) (W17); no fixed threshold decides admission (F-K1). Outcomes:
  - ê(L) resolved (admitted, unclipped, τ-spread ≤ 0.05) at both L = 5 and L = 10 at k = 400 → DERIV may carry them as a labelled interim input, in the form of "What DERIV receives" below, valued by E11; the k = 500 τ = 1e-6 reading is a descriptive companion only;
  - resolved at one L only → DERIV carries that L only; the other stays [open];
  - unresolved at both → DERIV keeps refresh L [open]; this task ends with `MISS-ROUTED: p7i2_solve_k400_side | no task: a second state where the damped solve at τ ∈ {1e-6, 3e-7} does not resolve ê(L) within ±0.05 shows the cut solve cannot place ê(L) on this bench at this cost; DERIV keeps refresh L [open], the lag avenue is not closed`, revive trigger: a solver that resolves the near-null lagged tail at lower cost (e.g. deflation of the near-null space, or a preconditioned CG), or a design contract that needs L (W-a).
- **0.2:** printed as a label only ("below/above P7 rev 5.1's interim 0.2"); nothing reads it. A reading in [0.184, 0.2) is labelled "below, within d's bias of 0.2" (W15).
- **What DERIV receives (F-L1, W16):** per resolved L, the four items, each named: (i) ê(L) at τ = 1e-6; (ii) its τ-spread, the larger of 0.05 (the stated precision floor) and the spread to every other admitted, resolved τ leg at that L, labelled "τ-spread (not an error bound)"; (iii) d's bias, listed separately: ê is biased low by ≈ 0.01–0.016 because d is the L = 0 undamped solve to residual 0.05 (Method 3); (iv) the CG tolerance 0.01 (|Δê| detector). The whole is labelled "numerical/readout, not a sampling interval; no seed or state spread; 1 seed, 1 state, preliminary". Nothing here is a confidence interval; DERIV's use of ê(L) is otherwise unchanged.
- **Precision:** ê(L) to ±0.05 absolute at L = 5 and 10 (a stated precision, not an error bound).
- **Effort: medium** (≈ 80 GPU-min in two labels; the code exists, code_r16 installed; the change is a state, a τ pair, a cap and the reading rule) (W-K2). **Stop:** the table of ê(L, τ) with τ-spreads, f_δ and raw q for L ∈ {0, 5, 10, 30} at k = 400.

## Pre-registered reading rule (fixed before any k = 400 data; replaces rev 1.4 L35's two-τ agreement)
- τ = 1e-6 is primary. A τ leg is **admitted** only if its own baseline ê(0, τ) ≤ 0.05 (W12, now an admission rule; 0.05 is the stated precision). The admission baseline and ê(L) share d and ḡ by design; admission can only withhold a reading, never add one (tm5 flag).
- ê(L) counts as resolved at L only if the τ = 1e-6 leg is admitted and resolved (tol stop, not cap-set; detector passed where run). Its τ-spread (not an error bound) is the larger of 0.05 and the spread to every other admitted, resolved leg at that L; d's bias is reported separately (see "What DERIV receives"). If τ = 1e-6 is not admitted, L is unresolved.
- A leg cut by the 60-min lane timeout is unresolved and not read.
- **k = 500 is NOT re-read under this rule.** The k = 500 τ = 1e-6 numbers (ê(5) 0.125, ê(10) 0.555, ê(30) 0.930; baseline 0.00084) stay a preliminary, descriptive reading (tm5), cited only as such.

## Needed? (R-H0)
- **R-H0a: PARTLY_ANSWERED.** E11 gives the valuation; E9/E11 give the mechanism. Not decided: ê(L) at k = 400.
- **R-H0b: NOT_MEASURED at k = 400.** Searched: knowledge/RUNS.md (p7r5_item2; p7i2_solve_k500, whose L512 auto row has no numbers and a stale "pending" SCORED, so the log is cited instead (K-W19, W-b)), P7/P7i2 theory notes, bso_P7r5_item2 (at k = 400 only undamped CG iterates, lagged solves capped, NaN ρ̂ at L = 30/100), bso_P7i2/ (k = 500 only). No damped u_L(τ) or ê(L, τ) exists at k = 400. k = 300 has no item-2 entry, so ḡ's batches and the replay check would be undefined there; k = 400 has m-K with K = 1 and item 2's L_D, so it is the cheapest admissible new state.
- **R-H0c: NOT_DONE_BEFORE** at k = 400 with a damped solve; rev 1.4's k = 500 run is cited, not repeated.
- **So the task is:** one computation at a new saved-trajectory state, under a rule written before its data.

## Method
1. **State and operator:** k = 400 (SOAP CE rate 0.025, seed 5, K 600; the F20/P7 replay), ḡ = item 2's m-K at k = 400; replay check against item 2's L_D = 2.6399560149 at k = 400 (item2.log L318; there is no saved state file, so the replay target is this value) (W-c), REPLAY_TOL as installed. Operator, projection (6 rounds; the 6/20/50 depth readout kept as a record), λ_max by 30 power iterations, and CG on G_{k−L} + δI exactly as rev 1.4 L30–34 and code_r16.
2. **τ pair:** τ ∈ {1e-6 (primary), 3e-7}; δ = τ·λ_max(G_{k−L}). No τ = 1e-4 leg. Stop: relative residual ≤ tol = 1e-4. Caps: 5000 at 1e-6 (k = 500 needed 2324–2693), 9000 at 3e-7. Convergence detector at τ = 1e-6, L = 0 and 10 (tol/10, cap 6500, |Δê| ≤ 0.01). L = 5 counts as resolved on its tol stop alone (W11).
3. **Reading:** ê(L, τ) of u_L(δ) by E11 in the G_k norm, d = the L = 0 undamped solve to residual 0.05 (biases ê low by ≈ 0.01–0.016, inside the precision; W12/E11 item 4); print ê(0, τ) per τ, f_δ per (L, τ), the τ-spread by the rule above (labelled "not an error bound"), and d's bias range on its own line.
4. **Class (W13, W14):** at this τ pair κρ_τ = 3 × 0.3 = 0.9 > 0.8, so the near-null band of the three-way rule is empty and a near-null tail would read "range-dominated". The output prints the raw q = f_δ(τ_lo)/f_δ(τ_hi) per L with "class not interpretable at this τ pair" instead of a class name (W14). Nothing decision-bearing reads it.

## Predictions
- Theory admin (tm5): in its note.

## Cost
- Replay to k = 400: < 1 min. Power iterations and set draws: ≈ 2 min.
- τ = 1e-6 legs (L = 0, 5, 10, 30): ≈ 0.17 s/iteration at k = 500; expected ≈ 28 min plus detector ≈ 9 min.
- τ = 3e-7 legs (L = 0, 10, 5): ≈ 13 min each → ≈ 40 min.
- Total ≈ 80 GPU-min (≈ 4e14 flops), two labels: `p7i2_solve_k400_t6` (τ = 1e-6, all L, detector; ≈ 40 min) and `p7i2_solve_k400_t3` (τ = 3e-7, legs in order L = 0, 10, 5, so L = 5 runs last (W-K3); ≈ 40 min). Each label is bounded at 60 min by the lane timeout rule (a cut leg is unresolved) (W-K1). t3 reads t6's d and baseline by md5.
- GPU node (CHARTER "GPU node rule, owner's own wording"): both labels on the swarm's one GPU node; the CPU smoke on login05. Wrapper: run_p7i2.sh sources wrap_common.sh.

## RUN PLAN (v6)
- Pre-run (login CPU, outside the gate): `p7i2_smoke_cpu` (the wrapper end to end at smoke sizes, W7SMOKE=1), then the lane's check_repro (REPRO OK).
- PLAN: p7i2_solve_k400_t6 > p7i2_solve_k400_t3
- PASSMARK: P7I2 OK for each label. Stop markers: INVESTIGATE, NONFINITE, REPLAY MISMATCH, exit 6 (GPU busy, retryable), exit 8.
- RUN lines are written by the active admin after the code delta is installed and signed.

## Code change (for the code worker; cam, then tm5's R-H1b)
- code_r17 from installed r16: K = 400 and TAUS {1e-6, 3e-7} with caps {5000, 9000}; a label selector (t6 | t3), t3 reading t6's d by md5; the reading rule above (admission by ê(0, τ) ≤ 0.05, τ = 1e-6 required, τ-spread = max(0.05, spread to other admitted legs), printed "not an error bound", with d's bias on its own line); 0.2 printed as a label only, with the [0.184, 0.2) label; raw q printed with "class not interpretable at this τ pair"; no τ = 1e-4 leg; the replay target L_D = 2.6399560149. Non-finite → INVESTIGATE exit 8, never rewritten.

## Lookups
- Theory: BEST_STEP §4 (u_L a stand-in, CHARTER L393); ESTIMATORS E9, E11, E12; DESIGN O3/O4; MEMORY_GAIN unchanged.
- Facts and logs: p7i2_solve_k500 (solve.log a5b1f310…, results.json a601192a…; P7i2_theory.md scoring); p7r5_item2 (RUNS L447; results.json 31fc66ff…).
- Tried before: P7 rev 5.1 item 2; P7i2 rev 1.4 at k = 500 (side unresolved; cited, not repeated, not re-read).
- Movement: P7 on hold; P7i2 continues as a why-task under tm5's WHY-OPEN/TEST. Stuck loop: no.

## Carried wording (rev 1.4 notes)
- W10: cap 5000 is above the k = 500 counts; the worst-case CG bound ≈ 8.4e3, so a cap-set leg is possible and is read as unresolved.
- C-T2 (code r15): f_δ at 20/50 projection rounds read only if the NULLSHIFT bound ≤ 0.1·f_δ (NS_READ, disclosed).

## CHANGES (rev 1.7)
1. STRUCTURAL (active; theory confirmed via W16): F-L1. What DERIV receives is named exactly: ê(L), its τ-spread labelled "τ-spread (not an error bound)" (precision floor 0.05 or the spread between admitted τ legs, a self-consistency spread, not an error bound), d's low bias ≈ 0.01–0.016 listed separately, the 0.01 tolerance, and the label "numerical/readout, not a sampling interval; no seed or state spread; 1 seed, 1 state, preliminary". The word "interval" is replaced throughout (Why question, DECISION, Decision outcomes, reading rule, Method 3, code change). How DERIV uses ê(L) is unchanged. Knowledge's and closed's PASS carry (no new number, state, repeat, closure or hold).
2. WORDING: W16 (tm5) the readout label above, applied with F-L1. W17 (tm5) citation "E11 valuation per tm5's P7i2 R-H0a; per-flop use per DERIV rev 1.10 / PERFLOP Prop. 1.3" in the Decision.
3. WORDING: "Precision" marked a stated precision, not an error bound.
4. WORDING: rev 1.6's CHANGES (F-K1 and its wording) are not repeated; see rev 1.6 (1d406bff).
