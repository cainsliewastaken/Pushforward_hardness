# Proposal P11 (rev 1): what the cap costs at the precision the scale needs — the root-test estimate of ρ(u) at K = 16, 24, 32 against the LayerNorm source radius, at saved SOAP states (active admin as proposer, 2026-11-29)
Status: rev 1, for the four audits and the code audit. Computations at saved states of published SOAP; no training run, no OH1 code.

**Restatement.** The goal is the highest accuracy per flop the theory allows, with no bar (charter §1). The best step is the lowest-loss step inside R (BEST_STEP §4, Theorem 5); its only cap is the edge of R, so along a direction u the step's scale stays below ρ(u) by definition (ESTIMATORS E10, items 1–2). Whether the cap is present is not a question. What is open (E10, "What remains open and measurable") is the precision of the estimate of ρ(u) a step needs and the cost of computing it to that precision. Stage: charter §3 stage 4 (design), the operator direction's scale.

## Decision (R-H00)
- **Next decision this changes:** how the next design computes its estimate of the edge along u: (i) the root test at order K refreshed every step; (ii) refreshed every 10 steps and carried by the order-1 rescale, as OH1 v2; and at which K. Both are estimates of ρ(u), never ρ(u) itself.
- **Why it matters.** Where the cap binds, the step's scale is the estimate, so the estimate's error is the step's error along u (E10). Where it does not bind, the estimate only has to show that it does not.
- **Rule.**
  - For each K ∈ {16, 24, 32} and each (state, u), the relative error of ρ̂_K(u) against the source radius 1/m̂(u) of `theory/H1_removable_sources.md` (the exact radius where G′ holds at the attaining LayerNorm; a lower bound otherwise, labelled per point).
  - Choose the cheapest (K, refresh) whose error is within 10% at the points where the cap would bind (the unconstrained O4 or O5 minimiser ≥ 0.9·ρ̂), and which correctly reports "does not bind" at the others.
  - The carry's error is measured against fresh ρ̂_K and against 1/m̂ at steps 1–9 after a refresh, from saved consecutive states.
  - If no K meets 10% at binding points, the design uses 1/m̂ there (the exact method is needed; R-H2a), and its cost is reported.
- **Precision that decision needs:** 10% in the scale where the cap binds (the gaps between scale rules in P1's data are 13–52%).
- **Expected effort: small to medium.** Saved states, one script, the existing `rootR.py` and `srcR.py`.
- **Stop condition:** the table of error and cost per (K, refresh), the chosen rule, and the per-point G′ label.

## Needed? (R-H0)
- **R-H0a, theory: PARTLY_ANSWERED.**
  - Given: the definition of the edge (BEST_STEP Theorems 1, 3); on the pre-LN bench model the radius 1/m̂ from the LayerNorm sources (charter §2; `H1_removable_sources.md`); that the cap is part of the target (ESTIMATORS E10, line 92).
  - Not given: the root test's error against 1/m̂ at binding points on this bench, and its cost. Measured.
- **R-H0b, knowledge: PARTLY_MEASURED.**
  - F10, F12: at the stage-1a points (ρ̂ ≈ 2.5) the 24→32 change is 2–9%.
  - ACCOUNTS (7): at solver and edge points the 24→32 change is +1.1% to +12.5%, "a self-consistency spread, not an error bound against R"; no error bound against R exists there. This task measures one, against 1/m̂.
  - OH1 v2 debug: the 10-step carry was 0.4–2.6× off the fresh estimate.
- **R-H0c, closed: NOT_DONE_BEFORE.** Stage 1b (C10) certified the edge to fractions of a percent where the decision did not need it; P11 asks only for 10%, and only where the cap binds. Not a repeat of C10: different precision, different points, and a cost comparison.
- **So the task is:** a measurement of an estimator's error against the radius the theory defines, and of its cost.

## Method
- States: CE θ_150 and θ_500 (published SOAP, rate 0.025, seed 5; `theta_150.pt` md5 9fd7c960…, `theta_500.pt` md5 abecb63c0f48c130eec4fb0405605ad8), and MSE θ_100 at rate 0.02, seed 5 (from A2's saved states, `bso_A2_steps/mse_s5_k100.pt`, md5 c1f07e3a…).
- Directions u: SOAP's own step; F20's corner d (projected, ESTIMATORS E9); the batch gradient; each scaled to its O4 minimiser to classify binding.
- ρ̂_K: `bench/rootR.py` (8-wide envelope, slope over [K/2, K)), K ∈ {16, 24, 32}. 1/m̂: `bench/srcR.py`, LayerNorm sources, with the G′ check per point.
- Carry: at θ_150 + j steps, j = 1…9, from SOAP's saved consecutive states of the F20 run.
- Timing: wall per evaluation on the login05 GPU, and flops counted as `bso.py` does.
- Labels: every ρ̂_K is "[truncation: finite K] root-test estimate of ρ(u)"; where G′ is not shown at the attaining LayerNorm, 1/m̂ is "lower bound on ρ(u)", and the error there is "against a lower bound".

## Predictions (written before the run)
- **Theory admin:** in its note.
- **Proposer:**
  - at non-binding points (SOAP's own step), every K reports "does not bind" (90%);
  - at binding points, ρ̂₂₄'s error against 1/m̂ is 4–15% (70%), ρ̂₃₂'s 3–10% (65%); so K = 32 fresh every step is chosen (45%), or 1/m̂ at binding points (30%);
  - the 10-step carry's error exceeds 10% at ≥ 3 of 9 steps (75%), so (ii) is not chosen.

## Cost
- Per (state, u): root test at K = 16, 24, 32 ≈ 18 + 26 + 34 = 78 F; srcR ≈ 40 F; carry 9 × 26 F = 234 F; ≈ 352 F.
- 3 states × 3 directions × 352 F ≈ 3.2e3 F × 1.51e8 flops/F ≈ 4.8e10 flops; about 5 min on the login05 GPU through `bench/runq.sh`, plus check_repro and a one-point smoke. No allocation.

## Lookups
- **Theory relied on:** BEST_STEP Theorems 1, 3, 5, 8; charter §2; `theory/H1_removable_sources.md`; ESTIMATORS E7, E9, E10; ACCOUNTS (7). New mathematics: none.
- **Facts used:** F10, F12 (stage-1a points); F18–F20 (solver and edge points, 1 seed, preliminary); ACCOUNTS (7) labels.
- **Code:** `bench/rootR.py` 2b5086e0…, `bench/srcR.py`, `bench/series.py` 3ee90f93…, new `bench/p11_capcost.py` (md5 at commit).
- **Tried before:** C10 (stage 1b certification; different precision); ACCOUNTS (7) (24→32 spread only, no reference radius).
- **What is different, and why it can change the answer:** the estimate is compared with the radius the theory defines, at the points where the cap binds, with its cost.
- **Movement history:** new item. Stuck loop: no.

## Code-audit items (R-H1, R-H1b)
- ρ̂_K(u): `rootR.py`'s envelope-and-slope estimate, whose bias at finite K is derived for that estimator (CAL26), not for the plain k-th root.
- 1/m̂(u): `srcR.py`'s LayerNorm source radius, with the G′ check printed per point.
- The binding flag: the unconstrained minimiser against 0.9·ρ̂, recorded with both values.
- Pre-run: `REPRO OK`; one-point smoke printing ρ̂₁₆, ρ̂₂₄, ρ̂₃₂ and 1/m̂; gate record `active/gates/P11.md`.

## Labels on the result
- 1 seed, 3 states, both losses: preliminary.
- Errors against 1/m̂ are labelled "against a lower bound" wherever G′ is not shown at the attaining LayerNorm.
