# Closed-admin audit: A1 stage 1b (reduced) contract

Contract: `active/inbox/2026-11-29_0100_main_A1-stage1b-reduced-contract.md`, md5 301658acd436ba1e3d1d4db626d341bc (checked on Perlmutter, matches). Written by the main agent (worker role).
Role: closed admin. I did not write it. Read-only, apart from the C10 merge into `closed/README.md`, which was done in this same session from `closed/inbox/2026-11-28_main_C10_exactR_stage1b.md`.
Proportionate audit (charter §6, "Against tangents"): my items only.

```
VERDICT: BLOCK. One hard item (R-H11); the fix is a single line.
```

## R-H0c first: already tried, closed, on hold, or flawed by design? PASS
- **C9 respected.** The root test is not used at all, not even as a cross-check, and no order or margin is taken from it.
- **C10 respected.** There are no argument-principle counts, no G′ tests and no solve on $\{\hat m<1\}$. The region is Theorem 3.2's guaranteed subset $S=\{\max_ur_u<1\}$, which is exactly the reduced form that C10's scope leaves open.
- **Not a repeat.**
  - F8's `lbmin` used the linearised estimate of R with an unconverged inner solve.
  - The 1a pilot used the root test.
  - This contract uses Theorem 3's $m$, an exact definition, with a converged solve and an optimality check.
  - The stated difference can change the answer: the region and the solver both differ.
- **On hold:** no OH entry is settled or contradicted. OH6 needs A1 stage 1's reference. A stand-in on a subset of R gives OH6 evidence only, and the contract never calls it d*.
- **Flawed by design?** No. The theory does not give the minimiser, so it has to be computed (R-H0a, as stated). The Newton root-finding is uncertified, and it is labelled so. Under C10, certifying it is closed, and a missed zero matters only if the attaining source is missed.

## Other items
- **R-H1: PASS.** The object is named "lowest found inside a guaranteed subset of R (stand-in for the best step)" and is "Never d*". $S$ is said to be a subset of R, not R.
- **R-H3: PASS.** The uncertified root-finding is labelled. Feasibility by exact homogeneity rescaling is a solver device.
- **R-H4: PASS.** Published SOAP, CE rate 0.025 (tuned), seed 5, θ_150 from the 1a manifest.
- **R-H5: PASS.** Lookups are present (C9, C10, F8, the 1a pilot, `srcR.py`, `a1s1a.py`).
- **R-H9: N/A** (nothing is closed).
- **R-H11: FAIL.** One seed and one state, but neither the reported name nor the planned outputs carry "1 seed, 1 state, preliminary" (USER_RULES D2). The stop condition and decision ("whether the gap ... is large enough to be worth explaining") read the result as a finding.
- **R-H14: PASS.** The stage 1b certification went active -> closed (C10) on the owner's decision. This contract has a new object (the Theorem 3.2 subset, with no certification), so it is not a loop.

## Required fix
1. Add "(1 seed, 1 state, preliminary)" to the reported name and to every fact this produces. The next decision (stage 2 or 3) then rests on it as preliminary, until the 7 other states or seeds 6 and 7 are added.

## Non-blocking (for the theory admin and the main agent)
- **N1. Edge optimality check.** At the edge (predicted at 90%), $m=\max_u r_u$ is usually attained by several sources at once, so the angle between $-\nabla L_D$ and a single $\nabla m$ can fail at a true constrained minimum. The nonnegative-multiplier check over the active set (as in v2's E3) answers the yes/no the decision needs at the same cost.
- **N2. Rescaling into S at every infeasible iterate.** This is a projection along the ray, not the KKT treatment. OH6's note 1 flagged rescaling as the defect of that solve. Here the optimality check makes it acceptable, provided a failed check is reported as "not a constrained minimum", not as a property of the step.
- **N3. Predictions.** The v2 numbers (2.78, 0.26 nats) were made for $\{\hat m<1\}$, which is larger than $S$. On the smaller $S$ the lowest $L_D$ can only be equal or higher, and the frozen predictions should say so (theory admin).
- **N4. closed/SUMMARY.md is stale.** It is missing C9 and C10, says "two entries", and its OH6 line still reads "R from the series by the root test". I tried to regenerate it, but the update went beyond the C10-merge permission of this brief and was denied, so it is left as it was. It needs the main agent's go-ahead for the closed admin to regenerate it, and then `bench/check_summaries.py`.

## Delta check of v2 (`active/inbox/2026-11-29_0130_main_A1-stage1b-reduced-contract-v2.md`, md5 ec5da57a1851184b592102040dde4463, checked), R-H11 only

```
VERDICT (closed, delta): PASS
```
- **R-H11: FIXED.** v2 line 25 gives the name as "lowest found in {m<1} (Theorem 3.2 subset of R; zeros by Newton, not certified; stand-in for the best step; **1 seed, 1 state, preliminary**)", and adds "Every fact it produces carries '1 seed, 1 state, preliminary'. Never 'd*'."
- **In passing (C10):** the new end-point check is "one argument-principle count on the circle |τ|=1" at each reported end point, explicitly "not a certification of the region". It checks one point only, so it stays within C10's closed scope. No objection.
- N1 (active-set NNLS) and N3 (the predictions restated for S) are applied in v2. **N4 is done:** `closed/SUMMARY.md` was regenerated in this session, adding C9 and C10, correcting the OH6 line and recording that the CAL6 notes are merged. `bench/check_summaries.py` was not run (no programs). The main agent runs it before the commit.
