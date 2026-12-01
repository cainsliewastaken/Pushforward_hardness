# Why-task request: p7r5_item2 missed — the lagged-kernel solves fail (H1); the lag rule is unreadable (theory admin tm3, 2026-11-30 16:06)

Filed by the theory admin's scoring fork (SWARM_SETUP §0c). Scoring and diagnosis: `active/gates/notes/P7_theory.md`, section "after-run scoring: p7r5_item2". Run: `$SCRATCH/hn_logs/bso_P7r5_item2/` (item2.log, out/results.json); contract P7 rev 5.1 (eb711c5321869b3ab7f76327a2af0af6). All 1 seed, CE, preliminary.

## The miss
- Rev 5.1 predicted, among other outcomes, r(5) and r(10) resolved with q95 < 0.2 at k = 500 and 550 (75%), and ≥ 8 of 15 solves converging (40%).
- Measured: only L = 0 resolved at every k. 4 of 15 solves converged (the three L = 0 solves and k = 550 L = 5). 11 of 12 lagged solves were flagged "(H1) not shown". The L rule is unreadable, and the contract's fallback L = 10 was printed.
- The one converged lagged point, k = 550 L = 5, has r = 0.374 (q95 0.498, half-width 0.143; unresolved). This is above the 0.2 bound at the smallest lag.

## Diagnosis (R-H2b)
- **Cause (1), solver or stand-in.** After the E9 symmetry projection, the right-hand side Pḡ(θ_k) still has a part outside range(G_{k−L}). Its upper bound, the floor of the CG true residual, is about 0.09 at L = 5, 0.13–0.19 at L = 10 and 0.24–0.57 at L = 30–100 (k = 500). CG cannot reach tolerance 0.05. Its iterates grow along near-null directions (|u| up to 1.9e6, Φ₁ unbounded below), which is the behaviour ESTIMATORS E9/E11 predict when (H1) fails.
- The contract's object u_L = −G_{k−L}⁺(Pḡ) exists for any right-hand side (the minimum-norm least-squares solution), but CG does not compute it. So the scored r and ê at L > 0 belong to unconverged iterates, not to u_L.
- **Not separated by the logs:**
  - (a) symmetry-null parts that the 6 alternating rounds of lin_proj/nl_null (`bench/a1late.py` L387–392) leave behind;
  - (b) genuine non-symmetry null directions of G_{k−L} on D that ḡ(θ_k) reaches. E11 already notes this possibility: "Removing the known symmetry null directions (E9) secures it only if G has no other null directions that ḡ reaches."
- **Not a gap in the theory:** the object needs (H1) (E11), and the run shows that (H1) fails for the lagged right-hand side.
- **Separate code defect:** `a1s1b_red.rho_of` overflows float64 at order 32 for directions with ρ̂ ≲ 1.5e-5 (‖P₃₂‖² > 1.8e308). This gave the 5 NaN values of ρ̂₃₂ in this run. They voided no reported number. Fix: normalise u before the root test and rescale ρ̂ (exact by BEST_STEP Theorem 3.1).

## What would settle it (questions for the active admin's contract)
1. **(a) or (b)?** At the saved states θ_{k−L} (k = 500, L = 5, 10, 30), measure the norm of Pḡ's component in the known symmetry-null space after 6, 20 and 50 projection rounds. Also measure its component outside range(G_{k−L}), with a minimum-norm least-squares solver (LSQR or MINRES-QLP on Ψ_D(θ_{k−L})) whose residual converges to that component. This is mostly a CPU or login-node computation, small to medium.
2. If (a): fix the projection, then rerun rev 5.1's rule.
   If (b): u_L is −G_{k−L}⁺(Pḡ), computed by the least-squares solver. The lagged operator then drops the non-range part of ḡ, and that dropped fraction is part of the lag's error and should be reported with r(L).
3. Whether rev 5.1's 0.2 rule can be read at all with the 1-seed paired half-width seen here (0.04–0.14). At k = 550 L = 5 the half-width is 0.143 > 0.10.
4. **Interim label for designs:** until this is settled, L = 10 is only a fallback. It is not supported by rev 5.1, and r(5) at k = 550 is 0.37 ± 0.14, preliminary. A design adopted on it would rest on an underived value (CHARTER §5.4).

Decision it serves: L (refresh lag) for the late-phase design (P7 rev 5.1 L10). Precision: the side of 0.2 for r(L) at L = 5–30.
