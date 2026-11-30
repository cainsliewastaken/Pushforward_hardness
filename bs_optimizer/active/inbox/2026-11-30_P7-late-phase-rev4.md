# Proposal P7 (rev 4, = T-c): L read by the lag error of the scaled step, with a converged solve at the late states (rev 4, AUTHOR active_admin:am (fork, proposer), 2026-11-30)
RULES_AT: 1919c28 HEAD: 4bcbb31 FRAME_DIFF: read
**Why question:** at the late states the realised one-step decrease barely moves with the lag up to L = 30 while e(L) grows from 0.037 to 2.30 (k = 500/550; P7_theory.md L223–235). The lagged directions are interior there, so the cap does not explain it. Why: (i) O4's line scale removes the low-curvature part of the excess, (ii) the 250-iteration CG stand-in hides the lag's effect, or (iii) noise?
Status: a revision of the signed P7 rev 3 (`active/inbox/2026-11-30_P7-late-phase-rev3.md`, md5 ecec34f603af61446a84ef417b4a3f8d), from routing proposals rev 3 T-c (d28a77f; checked CONFIRMED). It changes the signed rule for L (rev 3 L19), so it goes to all four admins. **What stays signed:** items 1–3 as run and scored (p7_item1, p7_item3, p7_item2; SCORED in P7_theory.md), the rules for T_avg and K, and everything in rev 3 not stated here.

## RULINGS (BEST_STEP read in full)
L9/L19: the cap is the edge of R, never an option; 0.999·ρ̂₃₂ is a labelled guard (CHARTER L391, L395). L21–L22 and CHARTER L393: the lagged operator G_{k−L} is a labelled stand-in, "its error measured against the current kernel at each lag; that error sets L". L191: one-step quantities only. Obeyed.

## Decision (R-H00)
- **Next decision:** L for the late-phase design. Rev 3's rule: L = the largest lag with e(L) < 0.2, e(L) = ½(u_L − u_0)ᵀG_k(u_L − u_0) / (L = 0 order-1 decrease) [O3; Φ₁, R dropped], which gave L = 10 late.
- **Rev 4's rule:** L = the largest grid lag with ê(L) < 0.2, where ê(L) = [Φ₁(η*_L u_L) − Φ₁(u_0)] / (−Φ₁(u_0)), η*_L O4's scale along u_L, Φ₁ the order-1 objective at θ_k under the current G_k with the memory gradient ḡ (rev 3 item 2's). By O3 applied to the approximation η*_L u_L, ê(L) is the G_k-norm error of the scaled lagged step, i.e. the lagged operator's error as the step uses it, measured against the current kernel (L393). e(L) is reported beside it. 0.2 is rev 3's disclosed ±20% precision.
- **Precision:** ±20% in ê at the deciding lags.
- **Effort: small to medium.** Recomputing u_L at 3 saved states by a converged solve (15–35 min of one lane); no training run.
- **Stop condition:** on the grid k ∈ {400, 500, 550} × L ∈ {0, 5, 10, 30}: ê(L) and e(L) at each (k, L) whose solves reached relative residual < 0.05; the L each rule gives; whether they differ beyond ±20% at 500 and 550. A (k, L) whose solve hits 2000 iterations first is "not resolved"; if the rule cannot be read at a k, **L = 10 stands** there (rev 3's result, preliminary, conservative). Nothing is tightened past the cap.

## Needed? (R-H0)
- **R-H0a: PARTLY_ANSWERED.** ê(L) is a computation of what DESIGN O3 (the G-norm error of an approximation equals the excess of Φ₁) and O4 (the scale along u in closed form) give; not an experiment. The theory master's held identity for the scaled excess (`held/masters/theory/housekeeping_2026-11-30.md` L44) is **not** relied on: it is not merged into theory/ (WORKER_GUIDE §1(b)). Not decided: which of (i)–(iii) holds, hence L.
- **R-H0b: PARTLY_MEASURED.** Item 2 (`bso_P7_item2/out/results.json`, RUNS.md L382; 1 seed, preliminary): e(L), dec_F, s, m32, cap_set and CG residuals at 64/250 iterations; not Φ₁ at the scaled point. `out/tensors/` is empty, so u_L is recomputed.
- **R-H0c: NOT_DONE_BEFORE.** Predecessors: P7 items 1–3 (signed, scored). Nothing closed or on hold.
- **So the task is:** a computation of what O3/O4 give, with a converged solver, as a P7 revision.

## Method
- States θ_{k−L} and θ_k replayed bit-exact as item 2 (`a1late_state.py` c823921c…), checked against item 2's logged L_D to 1e-6.
- u_L = −G_{k−L}⁺ḡ **[stand-in: kernel lag L]**, ḡ projected onto range(G_{k−L}) (E9), CGLS to relative residual < 0.05, hard cap 2000 iterations; residuals logged at 64, 250, 1000, final. u_0 likewise under G_k.
- η*_L by O4 under G_k; Φ₁ at η*_L u_L; ê(L). **k = 400:** (o) is cap-set at L = 0, 5, 10 (m32 0.989/0.981/0.983, item 2); ê there is computed at the capped scale min(η*, 0.999·ρ̂₃₂) [cap-set], reported separately, and kept out of the cap-free reading (k = 500, 550).
- Beside it: dec_F at the scaled point (rev 3's scoring), cap_set, m32. The solve's error in ê is not bounded by its residual (G is ill-conditioned); readings are labelled "solver-limited at residual r".

## Predictions (Theory admin: in its note. Proposer, fact-based)
- ê(10) < 0.2 at 500 and 550 (70%); ê(30) < 0.2 at 550 (55%) and at 500 (45%); so rev 4's L ≥ 30 at 550 (55%).
- At least 8 of 12 solves reach 0.05 before 2000 iterations (50%).
- ê(L) ≤ e(L) at every interior (k, L): by O3, Φ₁(η*u_L) − Φ₁(u_0) is the minimum over η of ½‖ηu_L − u_0‖²_{G_k}, which includes η = 1 (exact when u_0 is the exact minimiser; up to the solve's residual here). A violation beyond the residual is a code check (R-H7).

## Cost (series_flops; FLOP_RULING 2026-11-30)
- Per CG iteration 1.44e10 flops (rev 3 L138: 1.8e13 for 5 × 250 products), about 0.08 s; fixed per direction (line search, three root tests) 1.77e12, so 2.1e13 for 12.
- At 800 iterations per solve (geometric fit to item 2's 64/250 residuals: 630–800): 12 × 800 × 1.44e10 + 2.1e13 ≈ **1.6e14 flops, ≈ 15 min**. At the 2000 cap (a power-law fit gives 4000–12000): ≈ **3.7e14, ≈ 35 min** (upper bound). Timeout 60 min.
- **Compute:** one lane; under the owner's OH1v4_MSE allocation if signed while it runs (CHARTER, node for OH1v4_MSE: "T-c or P6 may use idle GPUs within the same node time if signed by then"), else a new request to the owner.

## Pre-run checks
REPRO OK; a smoke of the exact command at k = 500, L = 10 printing the residual every 100 iterations, ê and e; the replay check; code audit of the item-2 path's change (`a1late.py`, CG cap and residual target, Φ₁ at the scaled point) and the theory master's R-H1b trace; gate record in `active/gates/notes/P7_*.md`.

## Lookups
- **Theory:** DESIGN O3, O4, O1; ESTIMATORS E8, E9, E10; CHARTER L393. New mathematics: none (the held identity is not used).
- **Facts:** item 2's results (RUNS.md L382, SCORED 71664c4, missed); F20. Produced: "ê(L) and e(L) at late CE states with converged solves (1 seed, preliminary)", to `active/inbox/`.
- **Tried before:** P7 rev 3 item 2 (CG 250, e(L) only). **Different:** a converged solve, and the error of the scaled step. **Why it can change the answer:** at 500 the per-flop figure of L = 30 is 2.86× that of L = 10 (item 2's cost model), and rev 3's rule may be reading the unscaled object.
- **Movement:** P7 active, no move. Stuck loop: no.

## CHANGES (rev 3 → rev 4)
1. L's rule reads ê(L) (scaled step, O3 + O4), e(L) beside it. 2. A converged CG (residual < 0.05, cap 2000) at k ∈ {400, 500, 550} × L ∈ {0, 5, 10, 30}. 3. k = 400 at the capped scale, reported separately. 4. "L = 10 stands" where unresolved. 5. Items 1–3, T_avg and K unchanged.
