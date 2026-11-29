# Theory audit: A1 stage 1a contract v5 (delta check, 2026-11-28)

Auditor: theory (charter §7). Item: `calib/proj/A1_stage1a_contract_v5.md`, diffed against v4. Read: my v4 verdict `active/audits/v4_theory.md`, AUDIT_RUBRIC, `tf_check.py` `radius` (l.172–180). No code run, no edits outside this file.

```
VERDICT: PASS
R-H1:  PASS — fix 1 met exactly (table below). Continuation clause deleted; order 32 at the exit check, reported
       as the outer point whatever its value, >5% disagreement there -> branch (e); order 32 at the last
       order-24-feasible check from saved theta, with step-back to the previous check or the start; the first point
       passing both orders is the inner point and the run's last feasible point; theta saved at every check; a run
       that never exits gets the same step-back at 300. Every point now labelled feasible satisfies item 4's
       definition. Since L_D is non-increasing along a run, the inner point is the run's lowest feasible point
       among checks, so "lowest found (stand-in)" is the right object
R-H2:  PASS — unchanged; lbmin wording now "capped at 0.999 of the linearised edge on D", which is the linearised
       edge labelled as such, not R
R-H3:  PASS — unchanged. Norm-vector validation is sound: radius's first line is nk = sqrt(sum(c.reshape(K,-1)**2, 1)),
       so a (K,1) array of nonnegative n_k returns n_k unchanged; the order-24 vector as a prefix of order 32 is exact
       mathematically (Taylor coefficients do not depend on truncation order) — see improvement 3
R-H6:  PASS — unchanged
R-H7:  PASS — unchanged; no new method
R-H8:  PASS — new cost row correct: 4 x 2.3e12 = 9.2e12; totals 2.16e14 + 9.2e12 = 2.25e14 (0.69–1.56 h) worst,
       1.45e14 + 9.2e12 = 1.54e14 (0.48–1.07 h) expected; matches my v4 recount. Upper bound (when the inner point
       is the start, its order 32 is already in the starts row). Step-backs noted as +1 each (~5% per run)
R-H11: PASS — unchanged
R-H14: PASS — v5 is new content answering specific findings; not a loop
R-S1:  PASS
R-S2:  PASS — "independent draws" is correct (disjoint sets of i.i.d. draws)
R-S3:  PASS
```

## v4 fix 1 and improvement 1: met or not

| v4 item, part | Met in v5? |
|---|---|
| Delete continuation clause | Yes |
| Stop at first rho_hat_D(24) <= 1; order 32 there, outer point, any value; >5% -> (e) | Yes |
| Order 32 at last rho_hat_D(24) > 1 check from saved theta; step back on failure; first passing = inner point | Yes |
| Save theta at every check (0.66 MB) | Yes |
| Add one order-32 evaluation per run to cost | Yes (9e12 row) |
| Improvement 1: max_eval set, n_iter and eval count logged | Yes |

**max_eval = 625 is right.** In torch's LBFGS, `current_evals` starts at 1 and each strong-Wolfe search adds at most `max_ls = 25`; the `current_evals >= max_eval` test runs after each iteration. After k <= 24 iterations, at most 1 + 25k <= 601 < 625, so the cap cannot end a block before iteration 25 (where `n_iter == max_iter` ends it anyway).

## Improvements (non-blocking)

1. **Early block end on a failed line search.** With `tolerance_change = 0`, the test `d.mul(t).abs().max() <= 0` fires when the search returns t = 0, ending the block early; the next `step()` restarts from the same point and history. Say: a block with n_iter < 25 and no decrease in L_D means the run has stalled; it ends there, with the same order-32 step-back. Log the per-block iteration count as the difference of `state['n_iter']` (torch's counter is cumulative across `step()` calls).
2. **Disagreement at the stepped-back checks.** Branch (e) is routed only at the outer point. A check with rho_hat(24) > 1 >= rho_hat(32) and a 24/32 gap over 5% should also go to (e).
3. **Points tested at order 24 only** have no order-32 norm vector; "the norm vector at order 32, of which order 24 is a prefix" should say "at the highest order evaluated". If the order-24 rho_hat is computed from a separate order-24 run rather than the prefix, save that vector too (under 1 KB), so validation compares like with like.

## Prediction changes

None. P1–P6 as in v4 (with my v4 revisions, which v5 adopts). P7 does not apply (max_eval set). Add: P8, a block ending before 25 iterations (improvement 1): ~10% of runs, mostly near the edge where the line search sees the loss blow up.
