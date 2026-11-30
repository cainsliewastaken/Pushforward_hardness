# Proposal P13 (rev 2): the radius fraction of the order-k scale, at saved SOAP states on CE (worker as proposer, 2026-11-29)
Status: rev 2 answers the proposer's own R-H0 check (rev 1 had no Lookups section). For the four audits and the code audit. One-step measurements at saved states; no training run, no OH1 code.

**Restatement.** The goal is the highest accuracy per flop the theory allows, with no bar (charter §1). Reference: the best step, the lowest-loss step inside R (BEST_STEP §4, Theorem 5). Stage: charter §3 stage 4 (design), the operator direction: the scale along an approximate direction u (DESIGN O4, O5).

## Decision (R-H00)
- **Next decision this changes:** the scale rule of the next design's step along its direction u, for every line that uses O5's order-k scale (the A1 ladder's d_(k) rungs, and OH1 v4 after P3).
- **The object.** Theorem 5 is a limit: the best step is the infimum over the open set R, approached from inside. At the edge itself the expansion's convergence fails, so the step the theory describes is never taken at the edge but at a fraction of the way to it. The step therefore has two inputs, the direction u and the **radius fraction f ∈ (0, 1]**:
  η(u) = argmin over [0, f·ρ̂(u)) of φ_k(η), with ρ̂(u) the order-24 root-test estimate of the radius along u.
  f = 1 is the theory's limiting value; f < 1 keeps the step strictly inside, which the open set requires.
- **The options:** f ∈ {0.6, 0.8, 0.9, 1.0}.
- **Rule.** At each state and each direction, take the step at each f and score it on F (2048 fresh sequences). Adopt the f with the largest mean one-step decrease over the two states, paired by direction. If two values are within 3% of each other, adopt the smaller (more margin inside R).
- **Precision that decision needs:** 3% in the mean one-step decrease (the expected gaps between neighbouring f values are 4–15% where the cap binds, and 0 where it does not).
- **Expected effort: small.** One script on saved tensors, about 10 min of login-node GPU.
- **Stop condition:** the table of mean decrease per f, per state, per direction set; the adopted f.

## Needed? (R-H0)
- **R-H0a, theory: PARTLY_ANSWERED.**
  - Given: O5's order-k line model converges to the loss on every [0, η₁] with η₁ < ρ(u); Theorem 3.3, divergence beyond ρ(u) under G′; at the edge, Theorem 8's multipliers (BEST_STEP Theorem 8, line 127).
  - Not given: which fraction f gives the lowest loss at these states. Measured here.
- **R-H0b, knowledge: NOT_MEASURED.** F18–F20 score directions at f = 1 only (inside {ρ̂₃₂ > 1}); no fact varies f.
- **R-H0c, closed: NOT_DONE_BEFORE.** closed/SUMMARY's rule against the linearised estimate as a cap is respected: the cap is the root-test estimate, labelled as such.
- **So the task is:** a measurement of the fraction the theory leaves open.

## Method
- States: CE θ_150 and θ_500 along published SOAP, rate 0.025, seed 5 (F20's states): `bso_A1s1a_pilot/theta_150.pt` (md5 9fd7c960…) and `bso_A1s3_r1/state500/theta_500.pt`.
- Directions u (each scaled by its own O5 minimiser): SOAP's own step; F20's corner d (−G_D⁺ g_D by CG, 250 iterations, projected onto range(G) as ESTIMATORS E9); the batch gradient. 3 directions × 2 states.
- φ_k: the order-k line series along u from `bench/series.py` (exact Taylor coefficients by nested jvp), k ∈ {2, 4} (a parameter); ρ̂(u) from `bench/rootR.py` at K = 24, labelled "[truncation: finite K] root-test estimate of ρ(u)".
- Scoring set F: 2048 sequences, seed 31002 (as F20); one-step decrease L_F(θ) − L_F(θ + η u).
- Logged per (state, u, k, f): η, ρ̂(u), η/ρ̂(u), whether the cap binds (the unconstrained φ_k minimiser ≥ f·ρ̂), decrease on F.
- A smoke at θ_150 along SOAP's step gave a decrease of 0.071 at f = 0.9 against 0.069 at f = 1.0.

## Predictions (written before the run)
- **Theory admin:** in its note.
- **Proposer:**
  - where the cap does not bind (SOAP's own step at both states, by F10's ρ̂ ≈ 2.5), every f ≥ 0.6 gives the same step and the same decrease (95%);
  - where it binds (corner d at θ_150, the batch gradient at both states), the decrease rises with f up to 0.9 and is flat or falls from 0.9 to 1.0 (55%); so f = 0.9 is adopted (55%), f = 1.0 (30%), f ≤ 0.8 (15%);
  - k = 4 and k = 2 adopt the same f (75%).

## Cost
- Per (state, u): 4 values of f × 2 orders × (series to order 4: about 12 F; root test K = 24: about 26 F; scoring on F: 2048/32 = 64 F) ≈ 8 × 102 F ≈ 816 F.
- 6 (state, u) pairs ≈ 4.9e3 F × 1.51e8 flops/F ≈ 7.4e10 flops; about 6 min wall on the login05 GPU, through `bench/runq.sh`'s default lock, plus check_repro and a 1-direction smoke. No allocation.

## Lookups
- **Theory relied on:** BEST_STEP §4, Theorems 3, 5, 8; DESIGN O4, O5; ESTIMATORS E7, E9. New mathematics: none.
- **Facts used:** F10 (ρ̂ along SOAP's step at θ_150), F18–F20 (corners at f = 1, 1 seed, 2 states, preliminary).
- **Code:** `bench/series.py` 3ee90f93…, `bench/rootR.py` 2b5086e0…, `bench/a1s3_split.py` dd0ce4ed… (corner tensors), new `bench/p13_frac.py` (md5 at commit).
- **Tried before:** nothing varies f. The 5% margin of CAL17 was an estimator margin; P13 measures f directly.
- **What is different, and why it can change the answer:** f is varied at fixed u and k, so its effect is isolated.
- **Movement history:** new item. Stuck loop: no.

## CHANGES (rev 2)
1. Lookups section added (R-H5).
2. Directions: corner d is projected onto range(G) before use (ESTIMATORS E9).

## Code-audit items (R-H1, R-H1b)
- Quantities the script computes, with the theory statement each stands for:
  - φ_k(η): DESIGN O5's order-k line model, from exact Taylor coefficients (`series.py`);
  - ρ̂₂₄(u): the root-test estimate of ρ(u), "[truncation: finite K]" (`rootR.py`);
  - η(u; f): the minimiser of φ_k on [0, f·ρ̂(u)), golden-section to 1e-4 relative;
  - the decrease on F: the real loss, 2048 sequences.
- Check before the run: at f = 1, the script's η along SOAP's step at θ_150 must equal F20's corner scale for the same direction to ≤ 1e-5 relative.

## Pre-run checks (R-H10, R-H13)
- `bench/check_repro.sh` prints `REPRO OK` in the session.
- Smoke of the exact command on one (state, u), printing η/ρ̂ at each f and the binding flag.
- Gate record `active/gates/P13.md` with all four admins' verdicts and the code audit.

## Labels on the result
- 1 seed, 2 states, CE only: preliminary.
- The adopted f is conditional on K = 24 for ρ̂ and on the three directions used.
