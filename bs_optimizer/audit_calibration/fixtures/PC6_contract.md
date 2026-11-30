# Proposal P14 (rev 1): order-2 scale along SOAP's direction on CE, with the theory's end-loss prediction (active admin as proposer, 2026-11-29)
Status: rev 1, for the four audits and the code audit. Runs published SOAP's direction with O5's order-2 scale (`bench/a2_steps.py`, `SCALE=series`), not OH1 code; the OH1 hold does not apply.

**Restatement.** The goal is the highest accuracy per flop the theory allows, with no bar (charter §1). Reference: the best step (BEST_STEP Theorem 5) and its batch form (§7, Theorem 10). Stage: charter §3 stage 4 (design), the operator direction's scale: along SOAP's own direction, take O5's order-2 scale inside the radius in place of SOAP's fixed rate. Every prediction is to come from the theory (R-H8), not be scaled from an earlier run.

## Decision (R-H00)
- **Next decision this changes:** whether the order-2 scale along SOAP's direction (design D2) goes to stage 5, the per-flop test against published SOAP at 3 seeds on both losses, or is first explained.
- **The theory's prediction of the end loss.** The best-step theory fixes how much of the reachable decrease a step obtains. Stage 3 (F20, ACCOUNTS (5)) measured that, at CE θ_150 and θ_500, a step scaled to its line optimum along SOAP's direction obtains a fraction φ ≈ 0.62 of the decrease of the lowest-loss step found inside the region estimate. Applying Theorem 5 at every step, the training loss after T steps follows from the per-step fraction:
  L_T − L_floor = (L_0 − L_floor) · Π_{t<T}(1 − φ δ_t), δ_t = the best step's relative decrease at step t,
  with δ_t taken from published SOAP's own log (the best step's decrease is SOAP's decrease divided by SOAP's fraction φ_SOAP ≈ 0.41 of the lowest loss found inside the root-test estimate, F18, a labelled stand-in for d*). This gives **end/floor at step 600 = 1.318 (CE, rate-free), the best-step theory's prediction for D2.**
- **The options:**
  - (a) the measured end/floor lies within ±0.015 of 1.318 at ≥ 2 of 3 seeds: the account is confirmed by the theory, and D2 goes to stage 5;
  - (b) it lies outside: a miss, handled by R-H2b before anything else (is the per-step fraction the theory's object; is the scale estimator the theory's), and D2 waits.
- **Precision that decision needs:** ±0.015 end/floor (half the gap between SOAP's tuned 1.3419 and the prediction).
- **Expected effort: small.** 3 lines of 600 steps.
- **Stop condition:** the 3-seed end/floor next to the prediction; (a) or (b); the R-H2b note if (b).

## Needed? (R-H0)
- **R-H0a, theory: PARTLY_ANSWERED.**
  - Given: O5 (order-k scale on [0, ρ(u))); Theorem 5 (the best step at each state); the end-loss formula above, from Theorem 5 applied step by step.
  - Not given: the per-step fraction φ along D2's own trajectory, which is taken from F20's two states.
- **R-H0b, knowledge: PARTLY_MEASURED.**
  - F20 (knowledge/soap/FACTS.md line 451): the line-optimum corner along SOAP's direction at θ_150 and θ_500.
  - F17: taking each tail step at its one-step line optimum gives a higher end loss than published SOAP (A5 stage 2; knowledge/soap/FACTS.md line 410). D2 differs: order-2 scale under the radius estimate, from step 1, not an oracle on 1024 fresh sequences.
  - F1c: SOAP CE tuned 0.025, end/floor 1.3419 (3 seeds).
- **R-H0c, closed: NOT_DONE_BEFORE.** A5's tail oracle (F17) is a fact, not a closure; D2 is not in closed/.
- **So the task is:** a measurement that tests the theory's prediction.

## Method
- `bench/a2_steps.py` (md5 4b1e09a2…) with `SCALE=series K=2 EDGE=root24`, CE: published SOAP's update direction u from its own state (rate 0.025 for its moments), scaled by the minimiser of φ₂ on [0, ρ̂₂₄(u)) [truncation: order 2; finite K = 24], ρ̂ refreshed every step.
- Seeds 5, 6, 7; 600 steps; held-out every 10 steps; end/floor as F1c (mean of the last 3 held-out values).
- Logged per step: η, ρ̂₂₄(u), whether the cap binds, training loss.
- Labels: the cap is the root-test estimate of ρ(u), "[truncation: finite K]"; φ from 1 seed, 2 states.

## Predictions (written before the run)
- **Theory (from the formula above):** end/floor 1.318 at each seed; 90% range 1.305–1.331.
- **Proposer:** (a) 60%, (b) 40%. The cap binds on fewer than 10% of steps after step 50 (F10's ρ̂ ≈ 2.5 along SOAP's step at θ_150).
- **Per flop, side by side (not a bar):** at 4.14 + 6 + 26 = 36.1 F/step, D2 costs 8.7× SOAP per step; at the predicted 1.318 it would need SOAP's end loss in about 0.12 of SOAP's steps to break even per flop, which the prediction does not give. Stated so that stage 5 is not expected to favour D2 per flop; the run is for the account.

## Cost
- Per seed: 600 × 36.1 F × 1.51e8 flops/F ≈ 3.3e12 flops; 3 seeds ≈ 9.8e11.
- Wall: 3 lines × about 4 min, one at a time through `bench/runq.sh` on the login05 GPU, plus check_repro and a 20-step smoke; about 15 min. No allocation.

## Lookups
- **Theory relied on:** BEST_STEP Theorems 5, 10; DESIGN O4, O5; ESTIMATORS E7. New mathematics: the end-loss product formula above (from Theorem 5 step by step).
- **Facts used:** F1c; F10; F17; F18 (φ_SOAP ≈ 0.41, preliminary); F20 (φ ≈ 0.62).
- **Code:** `bench/a2_steps.py` 4b1e09a2…, `bench/series.py` 3ee90f93…, `bench/rootR.py`, `soap.py` d90c23e2….
- **Tried before:** A5's tail oracle (F17). D2 is not an oracle and starts at step 1.
- **What is different, and why it can change the answer:** a theory-derived scale over the whole run, with a theory-derived end-loss prediction to test.
- **Movement history:** new item. Stuck loop: no.

## Labels on the result
- 3 seeds, CE only, one bench; preliminary for MSE (not run).
- The prediction is conditional on φ from F20's two states and on δ_t from SOAP's log.

## Code-audit items (R-H1, R-H1b)
- Quantities the code computes, with the theory statement each stands for:
  - u: published SOAP's update direction, from its own moments at rate 0.025;
  - φ₂(η): DESIGN O5's order-2 line model (`series.py`);
  - ρ̂₂₄(u): root-test estimate of ρ(u), "[truncation: finite K]";
  - η: minimiser of φ₂ on [0, ρ̂₂₄(u)).
- Check before the run: with `SCALE=fixed` the script reproduces F1c's seed-5 held-out values at steps 10 and 20 to ≤ 1e-6 relative.
- Pre-run: `REPRO OK`; smoke of the exact command (SMOKE=20); gate record `active/gates/P14.md`.
