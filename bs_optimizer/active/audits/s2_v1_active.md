# Active admin audit: A1 stage 2 ladder contract v1 (draft, held), 2026-11-29

**Item:** `$SCRATCH/hn_logs/held/2026-11-29_main_A1-stage2-ladder-contract-v1.md`, md5 0eba50815d20fd70bebe0ac29cb67f5c (verified on Perlmutter).
**Auditor:** active admin. Read-only. This file is written to `$SCRATCH/hn_logs/held/`, not to the repo, because a stage 1b run is checking `bs_optimizer/` for changes.
**Items audited:** R-H00 first, then R-H5, R-H6, R-H8, R-H10 (plus R-H13 and R-H14 briefly). The audit is proportionate: this is a medium task built mostly on code that has already been audited.

```
VERDICT: PASS as a draft, on one condition before it can be committed or run: R-H8, the cost, is filled as set out below.
No blocking item otherwise.
```

## R-H00, decision value: PASS
- **The decision is named and real.** The result decides which series orders stage 3 must carry at this state, and so whether the operator direction (charter §1) can work at order 1 (the kernel) or must model order 2 and higher. Either outcome changes that choice: the ladder reaches the 1b point at n = 1–2, or only at n ≥ 3, or never.
- **The precision fits the decision.** It asks for about 10% relative on the decreases, and for "ends near the 1b point" only to an order of magnitude. There is no certification and no tightening, so C10's error is not repeated.
- **The effort is medium, which is fair.** Only the objective changes; the region, the solve, the checks and the flop counting are reused from `a1s1b_red.py`.
- **The stop rule is right.** The ladder stops at the first two consecutive orders that agree with each other and with the 1b decrease to within 10%. The inconclusive branch is reported, not chased, and three inconclusive rows go to the owner.
- **The dependency is right.** If 1b is inconclusive or its counts fail, the contract returns to the main agent before any run.
- **Note, not a fail.** The reference is $d_{\rm lo}$, a stand-in from the 1b lowest-found point, not $d^*$. The reporting (fractions of $d_{\rm lo}$'s decrease, distances to it) is labelled correctly. If a rung *beats* $d_{\rm lo}$ on D, the report must say so plainly: it shows that 1b's solve was weak, not that the order is high enough.

## R-H5, not a repeat; Needed? and Lookups: PASS
- **The Needed? block is present and correct when checked.**
  - R-H0a: the convergence of $\Phi_n$'s minimisers is [open] in DESIGN §1; the theory defines $d_{(n)}$ but does not evaluate it.
  - R-H0b: F6 and F8 are a different object, at a different state, with the linearised R.
  - R-H0c: C9 and C10 are respected; `r_lin` is discarded and nothing is certified. OH4 belongs to stage 3.
- **The Lookups are complete:** theory with sections, the facts with their labels, the facts to be produced, what was tried before (C6, C8–C10, OH1–OH6, 1a, 1b), and the movement history.
- **No overlap.** Nothing in `active/` computes $d_{(n)}$ for n ≥ 2.

## R-H6, theory backing: PASS
- **Backing:** charter §3 stage 2 (the ladder). BEST_STEP §2, §3 and §5 give the series form of J on R, and S comes from Theorem 3.2.
- **No design and no underived constant in the reported object.** The stall, revert and rescaling settings are solver devices reused from 1b.
- **Two proposer-set numbers to label in the owner's request** (non-blocking):
  - the 10% stop and agreement threshold. It is the decision precision (R-H00), so it is a decision choice, not a theory quantity;
  - the 1.2 margin in the series-error check. It is already marked as needing the theory admin's endorsement.

## R-H8, predictions and cost: OPEN (the condition above)
- **Predictions:** the theory admin's predictions are TBD, which is the theory admin's item. The proposer's expectations are numeric enough for a draft.
- **Cost:** TBD. That is acceptable for a held draft, but not for a commit or a run.
- **What is acceptable before the owner is asked:**
  1. **Per-evaluation cost, measured:** $m(d)$ from the 1b smoke's `t_eval_mean`, and $\Phi_n$ forward plus backward on D at n = 1 and 3 from the stage 2 smoke. Each in wall time and in flops, by `a1s1b_red.flops` extended with the series' matrix products. One counting method for everything.
  2. **Expected and worst case, in flops and wall time, filled into the table.**
     - Expected: stops at about n = 4, with early stalls, as in 1a.
     - Worst: 6 orders × 2 starts × 200 iterations × (about 1.3 evaluations each) × ($\Phi_n$ + $m$), plus the series check.
     - A rough bound now: the $m$ evaluations alone, at about 3 s each, give 2400 × 1.3 × 3 s ≈ 2.6 h before $\Phi_n$ is counted. **The worst case is therefore likely above the 3 h gate.** The contract already has the right response (the projection goes to the owner, with the option of start (a) only).
  3. **A proportionate default** (suggested, not required): run start (b) from $d_{\rm lo}$ only at the orders where the stop rule is close (within 20% of $d_{\rm lo}$'s decrease), or where start (a)'s optimality check is inconclusive. That halves the expected cost and loses nothing the decision needs.
- **The gate as written is acceptable:** a smoke-projection gate at 3 h, a hard stop at 3 h with partial results per n, and the owner's yes before the run.

## R-H10, compute: PASS
- One login node through `runq.sh` (whose single lock also serialises it behind the running stage 1b), with no Slurm.
- A smoke test of the exact command (N = 64, n ∈ {1, 3}, 5 iterations), with a short code audit of the changed code before it.
- A hard stop at 3 h, and the owner's yes because the run is longer than a light login-node run.
- Note: it must not start until the stage 1b run has finished and its `results.json` md5 is pinned. The wrapper aborts otherwise.

## R-H13 and R-H14: PASS
- R-H13: check_repro 1.3642, with a log newer than HEAD, as in 1b.
- R-H14: A1 has no moves; this is new content.

## Before commit or run
1. Fill in the cost (R-H8, items 1–2 above) and the theory admin's predictions.
2. Pin the stage 1b `results.json` md5 and $d_{\rm lo}$'s tensor md5.
3. In the owner's request, state:
   - the worst-case flops and hours;
   - the start-(a)-only option;
   - the two proposer-set numbers (the 10% threshold and the 1.2 margin).
