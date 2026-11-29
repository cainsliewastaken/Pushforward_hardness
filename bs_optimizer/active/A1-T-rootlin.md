# A1-T-rootlin. The linearised edge against R from the exact source zeros, at F2's state and F8's capped points (weak fact M3; F8 depends on it)

**Status:** proposed (raised by the theory admin after A1 stage 1a, 2026-11-28; recorded by the active admin; retitled and rescoped by the active admin, 2026-11-28, after the owner's decision "Yes, use source zeros"). Not audited, not approved to run. **Audited by all four admins before it runs.**

**Previous title (superseded 2026-11-28):** "Root-test R against the linearised R (weak fact M3; F8 depends on it)". Its scope compared the root test with the linearised estimate. Under charter §2, R is computed from the exact source zeros, and the root test is a cross-check only. That comparison was between two estimators, so the task is rescoped to compare the linearised edge with the exact one.

## Scope
- **Question:** do the linearised source rates (the cap of F2, F8 and `stepgap.py` `ceiling`) put the edge inside or outside R?
- **R** is computed exactly: $\hat m$ from the source zeros of BEST_STEP Theorem 3, as refined by H1 v2 (`theory/inbox/2026-11-28_2345_worker_A1-1b-H1-removable-sources-v2.md`; E1: $\{\hat m<1\}\subseteq R$), certified by argument-principle counts, with G′ checked by residue and monodromy.
- **Where:**
  - (a) at F2's own state (step 105, rate 0.02), along F2's steps;
  - (b) at F8's capped points, at their own states;
  - (c) at the A1 1a points at θ_150 (SOAP's step and the pcg2/`lbmin` starts), where the 1a pilot logged the linearised rates.
- **Report:** at each point, the ratio of the top linearised rate to $\hat m$, and whether the capped step lies in $\{\hat m<1\}$.
- **The data difference** (a 32-sequence batch against $D$ of 1024) is kept as a parameter.
- **The root test** (orders 8, 24, 32) is reported only as a cross-check. A disagreement with $\hat m$ is a property of the estimator (C9) and blocks nothing.
- **Not in scope:** re-measuring F8's decreases (that is A6); the edge solves (A1 1b); any study of the root-test estimator (closed, C9).

## Why the theory missed (`audits/a1s1a_theory_after.md`, M3)
- The prediction used F2's ratio as a constant. Measured, the ratio of $1/\hat\rho_{\rm root}$ to the top linearised rate is 0.99–1.03 at SOAP's step, 0.99–1.09 at the `lbmin` start and 1.19 at pcg2 [F10, F12]: the opposite sign to F2's.
- **Restated 2026-11-28 (R-H2b cause (1)):** both sides of that ratio are estimates: the root test at finite order, and the source inputs linearised. The theory gives the edge exactly (Theorem 3 source zeros). So the question the theory leaves open is not a ratio of estimators. It is how far the linearised cap lies from the exact edge, which is a computation.
- It matters because F8 and `stepgap.py` `ceiling` both cap steps at the linearised edge. If that edge is outside R, F8's ratios may include steps beyond R (F8 note, knowledge admin).

## What would settle it
1. A written prediction, before any run (theory admin), of the ratio of the top linearised rate to $\hat m$ and of the in/out status of each capped step. It covers F2's state, F8's points and the 1a points, on the batch and on $D$.
2. $\hat m$, with certified counts and G′ at the attaining source, along:
   - F2's steps at its state;
   - SOAP's step and the pcg2/`lbmin` points at θ_150 (saved in the 1a `tensors/`);
   - each on a 32-sequence batch and on $D$.

   The linearised rates are reported next to $\hat m$, and the root test at orders 8/24/32 as a cross-check only.
3. $\hat m$ at F8's capped points at their states, if they can be rebuilt from logged inputs (F8's provenance decides; otherwise rebuilt under A6's definitions).
4. **Labels:** 1 seed, preliminary, unless repeated at seeds 6 and 7. The result goes to `knowledge/inbox/` as a fact, with notes on F2 and F8. A G′-inconclusive point is labelled "in $\{\hat m<1\}$ (a subset of R)", not "inside R".

## Compute
- **Per point:** $\hat m$ evaluations with certified counts, using the 1b code (`srcR.py`), whose projected cost is in the A1 stage 1b contract v2 §9: about 4 s per $\hat m$ evaluation and about 90 s per certified count on $D$, expected. The cost is less on 32 sequences.
- **Points:** on the order of 10–40, plus the states to rebuild (published SOAP runs of 150 steps, about 20 s each).
- **Where and how:** on one login node, through `bench/runq.sh`, under the owner's compute rules. The cost is re-projected from a smoke test in the contract, and stated in flops and wall time.

## Depends on / blocks
- **Uses:**
  - F2, F8 (preliminary), F10, F12;
  - BEST_STEP Theorem 3 and condition (S), and H1 v2 (it must be merged first);
  - the 1b code (`srcR.py`, `validate_srcR.py`). That code must have passed its exact-side checks in A1 1b Phase A (outcome O3 not triggered);
  - `rootR.py` for the cross-check only.
- **Order of work:** it runs after the A1 1b code is validated. The earlier dependence on A1-T-asym is void, since A1-T-asym is closed (`closed/README.md#c9`).
- **Blocks reuse of F8's numbers** (A6, A5), and the use of `ceiling`'s linearised cap as a stand-in for R anywhere.
- **Coordinate with A6** (the F2 and F8 re-measurement at the tuned rates): this task tests R only, and A6 must not repeat the same $\hat m$ evaluations.
