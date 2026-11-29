# Theory audit: A1 stage 1a contract v4 (2026-11-28)

Auditor: theory (charter §7). Item: `calib/proj/A1_stage1a_contract_v4.md`. Read: CHARTER §2–3, §7; AUDIT_RUBRIC; BEST_STEP §4, §6 (Theorems 6, 7), §8; my v3 verdict `active/audits/v3_theory.md`. No code run, no edits outside this file, no sub-agents. Line numbers below are lines of the v4 contract.

```
VERDICT: BLOCK  (hard item failing: R-H1)
R-H1:  FAIL — the exit rule contradicts v4's own definition of "feasible point" (item 4, l.38: rho_hat_D > 1 at
       both K_rt = 24 and 32). (i) l.33: a check with rho_hat_D(24) <= 1 and rho_hat_D(32) > 1 "counts as feasible
       and the run continues"; it fails the definition. (ii) A check with rho_hat_D(24) > 1 is never evaluated at 32
       (l.32–33), yet it becomes the bracket's "last feasible check" (l.34) and can become the "lowest found
       (stand-in)" (l.42). So the points 1a labels feasible are not, by the text, what it says they are (finding 1).
       The naming itself (no d*, candidate wording, stand-in label, branch (a)) is met
R-H2:  PASS — R from the root test on D at 24/32; branch (c) now says "by the root-test estimate at K_rt = 24/32";
       lbmin and pcg2 caps are the linearised edge on D, labelled as such; R never questioned
R-H3:  PASS — "[truncation: finite-K_rt estimate of a limsup; K_rt a parameter]"; indexing (K_rt + 1 coefficients,
       arange(len//2, len)), window 8, floors, LN eps stated; homogeneity "approximately" for the estimator
R-H6:  PASS — Theorems 5, 6.1 (necessary only), 3.1, 3.2–3.3 (not used for F vs D), §4, §5.1, §8 cited; Theorem 6.3
       claim checked: 6.3 needs an invertible logit kernel; rank <= P = 82 144 < 1024·32·256 = 8 388 608, so it does
       not apply and does not exclude an interior optimum. Correct. Tolerances owner-approved (see improvement 1)
R-H7:  PASS — measurement answering F2's open question; no new method; MALA, 1b, N = 2048 deferred
R-H8:  PASS — predictions are numbers; recount verified (table below); exit rule stated; orders per check stated.
       Two small omissions (improvement 2), neither changes the gate decision
R-H11: PASS — "1 seed (5), 1 state, preliminary" on every number; stage-2 consequences provisional
R-H14: PASS — no movement history for A1; v4 is new content (T1, T2, K1–K4)
R-H4, R-H5, R-H9, R-H10, R-H12, R-H13: N/A (not scored by this auditor)
R-S1:  PASS — no misuse of "mode"; Gauss–Newton not called curvature
R-S2:  PASS — rho_hat_F <= rho_hat_D now "likely (extreme-value), not implied" (l.152, Predictions)
R-S3:  PASS — one state, one node, one run at a time
Required fixes (for BLOCK):
1. (R-H1) Make the exit rule use the feasibility definition. Minimal version:
   - delete "If the order-32 value is > 1, the check counts as feasible and the run continues";
   - a run stops at the first check with rho_hat_D(24) <= 1; order 32 is evaluated there (reported as the
     bracket's outer point, whatever its value; a 24/32 disagreement over 5% is branch (e));
   - after the stop, evaluate order 32 at the last check with rho_hat_D(24) > 1, from its saved tensor; if it is
     <= 1, that check is not feasible and the previous saved check (or the start) is tested the same way. The first
     one passing both orders is the run's last feasible point and the bracket's inner point;
   - save theta at every check (82 144 float64, 0.66 MB each), and add one order-32 evaluation per run to the cost.
```

## v3 required fixes: met or not

The rows are my v3 required fixes, split into their parts; the columns say whether v4 meets each part and where.

| v3 fix, part | Met in v4? | Where |
|---|---|---|
| 1. No point labelled d* in 1a | Yes | l.39 |
| 1. Candidate named "lowest interior stationary point found (candidate for d*; edge not searched)" | Yes | l.40; decision (a) |
| 1. Other passing points named "not the lowest found" | Yes | l.41 |
| 1. Every branch: lowest feasible point is "lowest found (stand-in)" | Yes | l.42; decision (b) |
| 1. Feasible point = start or checked iterate with rho_hat_D > 1 at 24 and 32 | Stated, but **contradicted by the exit rule** | l.38 vs l.32–34 (finding 1) |
| 1. Branch (a): 1a does not decide the closure; owner decides on 1b | Yes | decision (a) |
| 2. Rule when a run leaves R | Yes, with the contradicting continuation clause | l.33 |
| 2. Orders evaluated at each check | Yes: 24 at each check, 32 on exit, at the end, and at an interior pass | l.32–36; Cost note |
| 2. Recounted evaluations, flops, wall time | Yes, arithmetic verified | Cost table |

## Recount check

The rows are the contract's cost items; the columns give the contract's figure and my recomputation from its own unit costs (1.3e12 / 2.3e12 flops at order 24 / 32 on D, ×2 on F, 1.95e10 per L-BFGS iteration, 4–9e10 flop/s).

| Item | Contract, worst | Mine, worst | Contract, expected | Mine, expected |
|---|---|---|---|---|
| Starts, 4 × (24 + 32) on D | 1.4e13 | 1.44e13 | 1.4e13 | 1.44e13 |
| SOAP's step on F, 24 + 32 | 7e12 | 7.2e12 | 7e12 | 7.2e12 |
| Run checks | 7.2e13 | 7.16e13 | 2e13 | 1.96e13 |
| L-BFGS | 2.3e13 | 2.34e13 | 4e12 | 3.9e12 |
| lbmin | 1e14 | 1e14 (not re-derived) | 1e14 | 1e14 |
| Total flops | 2.2e14 | 2.16e14 | 1.45e14 | 1.45e14 |
| Wall time, h | 0.7–1.5 | 0.67–1.50 | 0.45–1.0 | 0.45–1.01 |

With fix 1 the totals rise by about 9.2e12 (one order-32 evaluation per run): about 2.25e14 worst and 1.54e14 expected, 0.48–1.07 h expected. Under the v4 text as written, the true worst case is every check landing in rho_hat(24) <= 1 < rho_hat(32): 4 × 12 × 3.6e12 = 1.73e14 for the checks, about 3.2e14 total, 1.0–2.2 h. Fix 1 removes that case.

## Findings

**1. The exit rule labels points feasible that the definition does not (R-H1).** v4 adopted my definition (both orders > 1) but evaluates order 32 only when order 24 already says ≤ 1. So:
- the "last feasible check" in every bracket, and hence each run's lowest feasible point (L_D is non-increasing along a run, so it is the last one), is tested at order 24 only, while the bracket line itself (l.34) asks for ρ̂_D at both orders there, with no evaluation scheduled for it;
- a check with ρ̂(24) ≤ 1 < ρ̂(32) is called feasible outright, against l.38. A 24/32 disagreement across 1 is also not routed to branch (e) when it exceeds 5%.

The first point is likely to bite occasionally: by P1/P4 ρ̂(32) ≤ ρ̂(24) by about 0–1% at this state, so a last check with ρ̂(24) just above 1 can fail at 32. My v3 fix 2 recommended "confirmed at 32" without saying what an unconfirmed check is, which invited the continuation clause; the minimal fix above settles it without new compute beyond one evaluation per run.

## Improvements (non-blocking)

1. **L-BFGS `max_eval`.** Torch's default is `max_eval = max_iter·5//4 = 31` per `step()`. At the contract's own 1.5 evaluations per iteration, a block ends after about 20 iterations, not 25, and 12 blocks give about 250 iterations, not the owner-approved cap of 300. Set `max_eval` explicitly (e.g. 25·25) and log `n_iter` and the evaluation count per block. Apply with fix 1.
2. **Cost omissions.** (a) The order-32 evaluation at each run's inner bracket point (fix 1). (b) The order-32 evaluation at the end of a run that meets the interior check is mentioned (l.135) but not in the table. Both are under 5% of the total.
3. **"Strong-Wolfe descent makes L_D non-increasing."** True for torch's implementation also when the search fails (it returns the lowest bracket point, which includes t = 0), but the reason is the implementation, not the Wolfe conditions. Say so, or check `L_D` is non-increasing in the log.
4. **Validation scope.** `validate_rootR.py` checks the port of `radius` on saved coefficients. It does not check the coefficients (`series.py`). State that, and that the exit decisions taken in the run are void if validation fails (the run's points, not only its radii, are then unaccepted).
5. **The 0 start** gives ρ̂ = ∞ by the envelope rule; its run's first check is the first finite ρ̂. Fine as written; log it as `inf`, not as a fit.

## Prediction changes (P1, P2, P4, P6 kept as in v3)

**P3 (restated in blocks; content kept).**
- No interior candidate: ~90% (kept).
- First check with ρ̂_D(24) ≤ 1: block 1 for lbmin and pcg2 (~80%); blocks 1–3 for 0 and d_SOAP (~75%). If `max_eval` is left at 31, blocks are 20–25 iterations (improvement 1).
- Order-32 confirmation at the exit check holds (ρ̂_D(32) ≤ 1): ~95% per run, since ρ̂(32)/ρ̂(24) is 0.99–1.00 (P4). Under the v4 text the continuation clause fires in ≤ 5% of runs.
- Under fix 1, the inner bracket point fails at order 32 and the walk-back moves one check: ~5% per run.
- Lowest feasible point found: the lbmin start ~55%, a checked iterate of the 0 or d_SOAP run ~40%, an interior stationary point ~5% (kept). The exit rule does not change this, because L_D is non-increasing along each run.

**P5 (projection revised to the v4 rule).**
- Expected pilot time 0.5–1.1 h with fix 1 (was 0.5–1.0 h); worst case 0.7–1.6 h with fix 1. Under the v4 text as written, worst case 1.0–2.2 h.
- Under the 3-hour gate: ~95% (was ~85%, which allowed for runs continuing to 300 iterations with both orders at every check).

**New P7 (only if `max_eval` is not set).** At least one block per run with fewer than 25 iterations: ~60%.
