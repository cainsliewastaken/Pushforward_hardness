# P7i2-why (rev 1.5): what a lagged operator loses, ê(L) for a computable u_L(τ), under a pre-registered side rule at a new state (active admin am4, proposer fork, 2026-11-30)
AUTHOR: active_admin:am4-proposer (fork). RULES_AT: 7d8eaea HEAD: 5112279 FRAME_DIFF: read (CHARTER appendix 2026-11-30: one GPU node; one theory admin; self-dependent estimates flagged then judged; restart line ~400k; none changes this contract's method). Replaces rev 1.4 (76185804); CHANGES at the end.
**Why question:** how much of the order-1 decrease does a lagged Gauss–Newton solve u_L = −G_{k−L}⁺ḡ lose, as E11's ê(L) = 1 − cos²_{G_k}(u_L, d), and on which side of 0.2 does it fall at L = 5 and 10? Rev 1.4's run at k = 500 (p7i2_solve_k500, scored by tm5, P7i2_theory.md "Scoring: p7i2_solve_k500") left the side unresolved at every L: its rule needed the τ = 1e-4 and τ = 1e-6 legs to agree, and W12 excluded every τ = 1e-4 leg because the damping alone moved the baseline ê(0, 1e-4) to 0.305. τ = 1e-4 measures the damping at that state, not the lag (tm5 R-H2b, per-step cause (1), target). The item-2 why of rev 1.4 is answered: the lagged operators have a near-null spectral tail (q 0.06–0.13), not an exact null part and not symmetry residue (tm5, same note).
Sources: tm5's scoring and WHY-OPEN/TEST lines (P7i2_theory.md, scoring section: `WHY-OPEN: p7i2_solve_k500_side`, `TEST: pre-register …`); run `$SCRATCH/hn_logs/bso_P7i2/solve_k500/` (solve.log; out/results.json); item 2 `$SCRATCH/hn_logs/bso_P7r5_item2/out/results.json` (md5 31fc66ff…). ḡ is item 2's chosen m-K direction (K = 1), G on set D (seed 31001, 1024 rows), scoring on F (seed 31002). All 1 seed, CE, preliminary; not a closure of D5.
DECISION: what DERIV's refresh L (DERIV rev 1.10 S1/S3, held [open]) uses as the size of a lagged operator estimator's loss ê(L), read at one new state under a rule fixed before its data.

## Decision (R-H00)
- **Next decision:** DERIV's refresh L. It is [open] now and no lagged-operator input enters DERIV (rev 1.10; tm5's scoring "DERIV: refresh L [open], no lagged-operator input"). Outcomes:
  - side of 0.2 resolved at both L = 5 and L = 10 at k = 400 → DERIV may carry a labelled interim: "lag L admissible where ê(L) < 0.2 at k = 400 (1 seed, 1 state, preliminary)", with the k = 500 τ = 1e-6 reading as a descriptive companion only;
  - resolved at one L only → DERIV carries that L's side only, the other stays [open];
  - unresolved at both → DERIV keeps refresh L [open]; this task ends with `MISS-ROUTED: p7i2_solve_k400_side | no task: …` (reason and revive trigger written then), since a second unresolved state means the cut solve at these τ cannot place ê(L) on this bench at this cost.
- **Precision:** ê(L) to ±0.05 absolute, and its side of 0.2 at L = 5 and 10. 0.2 is P7 rev 5.1's interim threshold, disclosed, not derived; the decision is conditional on it.
- **Effort: small**, because the code exists (code_r16 installed); the change is a state, a τ pair, a cap and the side rule. **Stop:** the table of ê(L, τ), f_δ and the class for L ∈ {0, 5, 10, 30} at k = 400.

## Pre-registered side rule (fixed before any k = 400 data; replaces rev 1.4 L35's two-τ agreement)
- τ = 1e-6 is primary. A τ leg is **admitted** only if its own baseline ê(0, τ) ≤ 0.05 (W12, now an admission rule).
- The side of 0.2 at L counts only if the τ = 1e-6 leg is admitted and resolved (tol stop, not cap-set; detector passed where run), and every other admitted, resolved leg at that L is on the same side. If τ = 1e-6 is not admitted, the side is unresolved at that L.
- A leg cut by the lane time limit is unresolved and not read.
- **k = 500 is NOT re-read under this rule.** Choosing the rule after seeing k = 500's result and then applying it there would be post hoc. The k = 500 τ = 1e-6 numbers (ê(5) 0.125, ê(10) 0.555, ê(30) 0.930; baseline 0.00084) stay a preliminary, descriptive reading (tm5), cited only as such.

## Needed? (R-H0)
- **R-H0a: PARTLY_ANSWERED.** E11 gives the valuation; E9/E11 give the mechanism. Not decided: ê(L) at k = 400.
- **R-H0b: NOT_MEASURED at k = 400.** Searched: knowledge/RUNS.md (p7r5_item2, p7i2_solve_k500), P7/P7i2 theory notes, bso_P7r5_item2 (item 2 has k ∈ {400, 500, 550}; at k = 400 only undamped CG iterates, lagged solves capped, NaN ρ̂ at L = 30/100), bso_P7i2/ (k = 500 only). No damped u_L(τ) or ê(L, τ) exists at k = 400. k = 300 (tm5's example) has no item-2 entry, so ḡ's batches and the replay check would be undefined there; k = 400 has m-K with K = 1 and item 2's L_D for the replay check, so it is the cheapest admissible new state (W-K1).
- **R-H0c: NOT_DONE_BEFORE** at k = 400 with a damped solve; rev 1.4's k = 500 run is cited, not repeated.
- **So the task is:** one computation at a new saved-trajectory state, under a rule written before its data.

## Method
1. **State and operator:** k = 400 (SOAP CE rate 0.025, seed 5, K 600; the F20/P7 replay), ḡ = item 2's m-K at k = 400, replay check against item 2's L_D at k = 400 (REPLAY_TOL as installed). Operator, projection (6 rounds; the 6/20/50 depth readout kept as a record), λ_max by 30 power iterations, and CG on G_{k−L} + δI exactly as rev 1.4 L30–34 and code_r16.
2. **τ pair:** τ ∈ {1e-6 (primary), 3e-7}; δ = τ·λ_max(G_{k−L}). No τ = 1e-4 leg (at k = 500 it measured the damping, tm5). Stop: relative residual ≤ tol = 1e-4. Caps: 5000 at 1e-6 (k = 500 needed 2324–2693), 9000 at 3e-7 (√(1e-6/3e-7) ≈ 1.8× the iterations). Convergence detector at τ = 1e-6, L = 0 and 10 (tol/10, cap 6500, |Δê| ≤ 0.01), as rev 1.4. L = 5 counts as resolved on its tol stop alone (W11).
3. **Reading:** ê(L, τ) of u_L(δ) by E11 in the G_k norm, d = the L = 0 undamped solve to residual 0.05 (biases ê low by ≈ 0.01, inside the precision; W12/E11 item 4); print ê(0, τ) per τ, f_δ per (L, τ), and the solver class by the three-way q rule (W13 below). The side of 0.2 by the pre-registered rule above.
4. **Class rule (W13, carried from the RUN-line note into the contract):** with q = f_δ(τ_lo)/f_δ(τ_hi) and ρ_τ = τ_lo/τ_hi: (b) if q ≥ 0.8; near-null if κ·ρ_τ ≤ q < 0.8 (κ = 3, disclosed); range-dominated if q < κ·ρ_τ. At this τ pair κρ_τ = 0.9 > 0.8, so the near-null band is empty: the class reads (b) or range-dominated only, and this is stated in the output (W-T4: print κρ_τ on every CLASS line). Nothing decision-bearing reads the class.

## Predictions
- Theory admin (tm5): in its note.

## Cost
- Replay to k = 400: < 1 min (k = 500's replay took 23 s). Power iterations and set draws: ≈ 2 min.
- τ = 1e-6 legs (L = 0, 5, 10, 30): at k = 500 they took 415–457 s each (≈ 0.17 s/iteration); expected ≈ 28 min; detector re-reads ≈ 9 min.
- τ = 3e-7 legs: ≈ 1.8× the iterations, ≈ 13 min each; only L = 0, 5, 10 (L = 30 is not decision-bearing at 3e-7) → ≈ 40 min.
- Total ≈ 80 min expected (≈ 4e14 flops at k = 500's 1.95e14 per 40 min), over the ~1 h lane limit, so two labels: `p7i2_solve_k400_t6` (τ = 1e-6, all L, detector; ≈ 40 min, cap-bounded 4 × 5000 × 0.17 s + 2 × 6500 × 0.17 s ≈ 94 min, leg order L = 0, 10, 5, 30 with the 60-min timeout rule: a cut leg is unresolved) and `p7i2_solve_k400_t3` (τ = 3e-7, L = 0, 10, 5; ≈ 40 min, cap-bounded 3 × 9000 × 0.17 s ≈ 77 min, same timeout rule). t3 reads t6's d and baseline by md5.
- GPU node (CHARTER "GPU node rule, owner's own wording"): both labels on the swarm's one GPU node; the CPU smoke on login05. Wrapper: run_p7i2.sh sources wrap_common.sh (installed).

## RUN PLAN (v6)
- Pre-run (login CPU, outside the gate): `p7i2_smoke_cpu` (the wrapper end to end at smoke sizes, W7SMOKE=1), then the lane's check_repro (REPRO OK).
- PLAN: p7i2_solve_k400_t6 > p7i2_solve_k400_t3
- PASSMARK: P7I2 OK for each label. Stop markers: INVESTIGATE, NONFINITE, REPLAY MISMATCH, exit 6 (GPU busy, retryable), exit 8.
- RUN lines are written by the active admin after the code delta is installed and signed (their commands depend on code_r17's interface).

## Code change (for the code worker; cam, then tm5's R-H1b)
- code_r17 from installed r16: K = 400 and TAUS {1e-6, 3e-7} with caps {5000, 9000} in the gated WANT set; a label selector (t6 | t3) so each label runs its τ legs only, t3 reading t6's d by md5; the side rule as pre-registered above (admission by ê(0, τ) ≤ 0.05, τ = 1e-6 required); the class rule with κρ_τ printed and the empty-band note; no τ = 1e-4 leg. Non-finite → INVESTIGATE exit 8, never rewritten.

## Lookups
- Theory: BEST_STEP §4 (u_L a stand-in, CHARTER L393); ESTIMATORS E9, E11, E12; DESIGN O3/O4; MEMORY_GAIN unchanged.
- Facts and logs: p7i2_solve_k500 (RUNS row; P7i2_theory.md scoring); p7r5_item2 (RUNS L447).
- Tried before: P7 rev 5.1 item 2; P7i2 rev 1.4 at k = 500 (side unresolved; cited, not repeated, not re-read).
- Movement: P7 on hold; P7i2 continues as a why-task under tm5's WHY-OPEN/TEST. Stuck loop: no (new state, new rule, new τ pair).

## Carried wording (rev 1.4 notes)
- W10: cap 5000 is above the k = 500 counts; the worst-case CG bound in the residual norm ≈ 8.4e3, so a cap-set leg is possible and is read as unresolved.
- W11, W12 applied above. W13 and W-T4 applied in Method 4.
- C-T2 (code r15): f_δ at 20/50 projection rounds read only if the NULLSHIFT bound ≤ 0.1·f_δ (NS_READ, disclosed).

## CHANGES (rev 1.5)
1. STRUCTURAL (theory, active): the side rule is replaced by the pre-registered admission rule (τ = 1e-6 primary; a leg enters only if ê(0, τ) ≤ 0.05; the side counts when the primary leg is admitted and every admitted leg agrees). Answers tm5's WHY-OPEN p7i2_solve_k500_side.
2. STRUCTURAL (theory, knowledge, closed): new state k = 400 instead of re-reading k = 500; k = 500 cited as a preliminary descriptive reading only (post-hoc re-read excluded). k = 400 chosen over k = 300 because item 2 defines ḡ and the replay check there.
3. STRUCTURAL (theory, active): τ pair {1e-6, 3e-7} (no 1e-4 leg), cap 9000 at 3e-7, L = 30 only at 1e-6.
4. STRUCTURAL (active, knowledge): cost restated (≈ 80 min, two labels t6 > t3), RUN PLAN in v6 form, code change named.
5. STRUCTURAL (theory): Decision outcomes restated for DERIV rev 1.10 (refresh L [open]); unresolved at both L ends the task by MISS-ROUTED.
6. WORDING: W13 class rule moved from the RUN-line note into Method 4 with the empty near-null band at this τ pair stated (W-T4); W10–W12 carried; item-2 why recorded as answered; DECISION line names DERIV rev 1.10.
7. WORDING: rev 1.1–1.4 CHANGES lists are not repeated; see rev 1.4 (76185804).
