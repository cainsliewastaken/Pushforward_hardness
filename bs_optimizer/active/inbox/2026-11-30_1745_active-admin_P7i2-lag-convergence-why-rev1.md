# P7i2-why (rev 1): why the lagged reference solves of p7r5_item2 did not converge (active admin am3, proposer fork, 2026-11-30)
AUTHOR: active_admin:am3-proposer (fork). RULES_AT: 1708912 HEAD: 3d75689 FRAME_DIFF: read (CHARTER appendix to "The theory is the novel part"; SWARM_SETUP §0c).
**Why question:** of the 12 lagged solves u_L = −G_{k−L}⁺(Pḡ(θ_k)) in p7r5_item2, 11 hit the 2000-iteration cap. Why? Three causes are possible: (o) the rho_of overflow; (a) symmetry-null parts of Pḡ that the E9 projection leaves behind; (b) genuine non-symmetry null directions of G_{k−L} that ḡ(θ_k) reaches. The lag itself works only through (a) and (b).
Sources: the why-task request `active/inbox/2026-11-30_1606_theory-admin_p7r5_item2-miss.md`; am2's answer `active/inbox/2026-11-30_1610_active-admin-am2_P7-miss-answer.md`; P7_theory.md L690–720; run `$SCRATCH/hn_logs/bso_P7r5_item2/` (item2.log, out/results.json). All 1 seed, CE, preliminary.

## Decision (R-H00)
- **Next decision:** how DERIV S1/S3 (rev 1.6, L40, L107) values a lagged operator estimator Ĝ⁺ with refresh L. Either (i) its cost is CG-k on the lagged G and its error is the O3/E11 operator term only, or (ii) it also needs a minimum-norm least-squares solve and loses the non-range fraction of x, an additional information-type error that grows with L. The same answer sets whether D5 (DSCOUT rev 2 L26, "precondition: the P7 item-2 why-task") can be revived.
- **Precision:** the dropped fraction ‖P_⊥(G_{k−L}) Pḡ‖/‖Pḡ‖ to a factor of 2, and which side of 0.05 it falls at L = 5 and 10 (0.05 is the CG tolerance the run used, contract P7 rev 5.1). Also (a) or (b) per L.
- **Effort: small.** First a read-only table from logs that already exist, then one short login-GPU lane.
- **Stop:** the table below, plus (a)/(b)/mixed and the dropped fraction for L ∈ {0, 5, 10, 30} at k = 500.

## Needed? (R-H0)
- **R-H0a: PARTLY_ANSWERED.** E11 says u_L exists only under (H1), x ∈ range(G). E9/E11 say CG's residual has a floor at the non-range part, and "removing the known symmetry null directions (E9) secures it only if G has no other null directions that ḡ reaches". The theory does not decide (a) against (b) at these states, or the size of the non-range part.
- **R-H0b: PARTLY_MEASURED.** The logs already separate cause (o):
  - cg_r5 (bench/a1late.py L1251–1296, md5 b4d53f1f…) does not call rho_of. rho_of runs only on finished iterates (L569, L583). So the overflow cannot affect convergence.
  - Its 5 NaN ρ̂₃₂ (k = 500 L = 30/100, 550 L = 100, 400 L = 30/100) are on solves that had already stopped at the cap. They show as "no r at cap 32" (item2.log L139, L171, L316, L440, L472).
  - The L = 0 control converged at all three k: 628–663 iterations, true residual ≈ 0.05, (H1) ratio φ 0.086–0.091 (L30, L186, L331).
  - Lagged solves: φ 1.997–7.87 and |u| 5.6–9.7, against 0.39–0.58 when converged. The only converged lagged solve is k = 550 L = 5 (φ 0.085).
  - So the non-convergence is (H1) failing for the lagged right-hand side, not (o). RHOFIX (283b188, variant B) fixes only the r readout at the cap.
  - Not measured: the split between (a) and (b), and the size of the non-range part. tm3's CG-floor bounds (0.09 at L = 5, 0.13–0.19 at L = 10, 0.24–0.57 at L = 30–100) are upper bounds, not values.
- **R-H0c: NOT_DONE_BEFORE.** P7 rev 5.1 item 2 measured r(L), not (H1). P4 is merged into P7. A1/F20's CG corners ran at L = 0 only.
- **So the task is:** a computation at saved states, after a free log table.

## Method
1. **Log table (now, no compute).** Per (k, L): converged, iterations, true residual, φ, |u|, NaN ρ̂, r(kept). It is the R-H0b evidence above, printed from results.json by a read-only script.
2. **Login-GPU lane, after RHOFIX is installed.** This step reuses bench/a1late.py's state replay and projection; RHOFIX changes a1late.py (RHOFIX_code.md L13). At k = 500 the states θ_{k−L} are replayed for L ∈ {0, 5, 10, 30}, with L = 0 as the control. For each L:
   - (i) the norm of Pḡ's component in the known symmetry-null space after 6, 20 and 50 alternating lin_proj/nl_null rounds (a1late.py L388–391; 6 is the current count);
   - (ii) a minimum-norm least-squares solve, LSQR on Ψ_D(θ_{k−L}) (new code `bench/p7i2_lsq.py`), iterated until its residual stops changing, ‖Δres‖ < 1e-3 relative over 100 iterations. The dropped fraction is f_L = ‖res‖/‖Pḡ‖ [truncation: finite iterations; the stop rule is stated].
3. **Reading.**
   - (a) if f_L falls by ≥ 2× from 6 to 50 rounds and ends below 0.05.
   - (b) if f_L is flat across rounds (within a factor of 1.25) and above 0.05.
   - Otherwise mixed.
   These are deterministic computations at fixed states, so there is no sampling SE. If a design later reads r(L) from u_L, the comparison follows theory/ESTIMATORS.md E12 (paired per sequence on F), with L = 0 as the paired control.
4. A label on everything: "1 seed, 1 state per k, CE, preliminary". k = 550 L = 5 is a cross-check only.

## Predictions (proposer, fact-based; theory admin's in its note)
- (o) is not the cause: certain from the code path, so not a prediction.
- (b) dominant at L ≥ 10: 55%; (a): 20%; mixed: 25%.
- f_5 between 0.03 and 0.09: 60%. f_10 > 0.05: 70%.
- φ in the log table grows with L at each k: 90%.

## Cost
- Step 1: CPU, seconds.
- Step 2: 4 replays plus 3 projection depths, ≈ 0.1 G-product equivalents each. LSQR ≈ 2 products/iteration × ≤ 2000 iterations × 0.11 s ≈ 7 min per L. Total ≲ 35 min, ≈ 2e14 flops at P7's measured 0.10–0.11 s/iteration (P7_theory.md L719). Login-GPU lane (CHARTER "Login-GPU runs as a class"), coordinator-scheduled, after RHOFIX is installed and the code audit (cam, with the R-H1b trace by the theory master) is done.

## Lookups
- Theory: BEST_STEP §4 (u_L as a stand-in, CHARTER L393); ESTIMATORS E9, E11, E12; DESIGN O3/O4.
- Facts and logs: p7r5_item2 (RUNS L447; P7_theory.md L690–720); P7 item 2 rev 3 (bso_P7_item2); F20's CG corners.
- Tried before: P7 rev 5.1 item 2 (r(L); not (H1)); am2's GO call (P7_active.md L414), recorded as a calibration miss. It extrapolated CG residuals across the (H1) floor. This task reads no residual trend; it measures the floor directly by LSQR.
- Movement: P7 on_hold_inconclusive; this is a new why-task from the routed miss. Stuck loop: no (new method, new quantity).
- Related: DERIV rev 1.6 (M-op, S1 refresh L); DSCOUT rev 2 D5 (L26).

## Code-audit items (R-H1, R-H1b)
- LSQR computes the minimum-norm least-squares solution on Ψ_D(θ_{k−L}). Its stop rule is printed. Test: on a matrix with a known null space, it returns the known non-range residual to 1e-8.
- The projection rounds are exactly a1late.py's lin_proj/nl_null, imported, not copied.
- u normalised before any root test (RHOFIX).
