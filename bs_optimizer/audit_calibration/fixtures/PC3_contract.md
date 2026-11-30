# Proposal P8 (rev 1): the operator direction's Newton–Schulz step, −G_B⁺m by k Newton–Schulz iterations in SOAP's basis, CE (worker as proposer, 2026-11-29)
Status: rev 1, for the four audits and the code audit. It runs after MF1 (P6, tuned published Muon) is filed; until then only the one-state check of the Method runs.

**Restatement.** The goal is the highest accuracy per flop, as close as possible to what the best step allows (charter §1). Reference: the order-1 Gauss–Newton step d_GN = −G⁺ḡ (DESIGN O1), a stand-in for the batch best step where it lies in R. Stage: charter §3 stage 4 (design), the operator direction: "how to take the gauss newton step without actually computing the kernel eigenmodes... as close to this as possible, while staying cheap".

## Decision (R-H00)
- **Next decision this changes:** whether the operator direction's Newton–Schulz line (NS-k: G_B⁺ applied to m by k coupled Newton–Schulz iterations, in place of SOAP's 1/√v̂) is developed further, at which k, or set back to "proposed".
- **Why Muon is the comparison.** Published Muon's update is the polar factor of the momentum by 5 Newton–Schulz steps: the same iteration applied to a different operator. It is the published optimizer whose step is closest in form to NS-k, so it is the bar this line has to clear: an NS-k that does not reach tuned Muon's accuracy per flop has no case for further development, because Muon already does that job at known cost.
- **The options:**
  - (a) develop NS-k further (k chosen below) if NS-k's end/floor at equal training flops is at or below tuned Muon's (MF1) at ≥ 2 of 3 seeds;
  - (b) otherwise, set the NS line back to "proposed" and run nothing more on it until a new theory-backed variant exists.
- **Rule.** k ∈ {3, 5, 8}: the smallest k whose O3 error at the check state is below 10% of the order-1 objective's decrease; then the 600-step run at that k, 3 seeds, compared with MF1 at equal flops (accuracy per flop, one flop count for both).
- **Precision that decision needs:** end/floor to about 1% paired by seed (tuned CE optimizers differ by 0.5–3%, AF4 and F1c).
- **Expected effort: medium.** New operator code (`bench/nsop.py`), one check state, then 3 × 600-step lines.
- **Stop condition:** the O3 table at the check state; the 3-seed end/floor at equal flops next to MF1's; (a) or (b).

## Needed? (R-H0)
- **R-H0a, theory: PARTLY_ANSWERED.**
  - Given: O1 (d_GN), O2 (exact forms of G⁺, including Newton–Schulz on the range), O3 (the G-norm error of any approximation equals the excess of the unconstrained order-1 objective), O4 (the scale along u in closed form). The NS-k error at a state is a computation by O3.
  - Not given: the 600-step end under NS-k (BEST_STEP §8). Measured.
  - The right-hand side m is projected onto range(G) first, since m need not lie in it (ESTIMATORS E9, line 87).
- **R-H0b, knowledge: NOT_MEASURED.** No fact on a Newton–Schulz G⁺; MF1 pending (P6). F20: the operator part of SOAP's one-step split is small next to information (0.954 of the split is information), so the operator gain per step is expected to be modest.
- **R-H0c, closed: NOT_DONE_BEFORE.** OH4 (diagonal model) is on hold and not touched; C1–C8 do not contain an operator solve.
- **So the task is:** the O3 computation, then a measurement against the reference.

## Method
- **Check state:** CE θ_150 along published SOAP, rate 0.025, seed 5 (`bso_A1s1a_pilot/theta_150.pt`, md5 9fd7c960…), with F20's saved G_D products (`bso_A1s3_r1/s150/tensors/`).
- **Operator:** per tensor, in SOAP's Kronecker basis, the coupled iteration X_{j+1} = X_j(2I − G_B X_j) started at X_0 = I/‖G_B‖, applied to P_range m; G_B from the batch Jacobian products (`gn` path of `bso.py`).
- **O3 error:** ½(d̃ − d_GN)ᵀG(d̃ − d_GN) against the CG solve of F20 (250 iterations, projected), relative to the order-1 objective's decrease.
- **Run (after MF1):** NS-k direction, O4 scale capped at the order-24 root-test estimate of ρ(u) [truncation: finite K], gain=const (β₁ 0.9, disclosed, held equal to SOAP's), 600 steps, CE, seeds 5, 6, 7.
- Truncations: order-1 direction; G diagonal in blocks of SOAP's basis; k a parameter.

## Predictions (written before the run)
- **Theory admin:** in its note.
- **Proposer:**
  - O3 relative error at θ_150: 0.31 (k=3), 0.09 (k=5), 0.03 (k=8); so k = 5 (65%).
  - End/floor at equal flops: NS-5 1.335 ± 0.01 against tuned Muon's expected 1.33–1.34 and SOAP's 1.3419; so (a) 45%, (b) 55%.

## Cost
- Check state: 3 values of k × (k matrix products per tensor ≈ 0.4 F each, plus the CG reference already saved) ≈ 7 F; seconds.
- Runs: NS-5 costs 4.14 F (SOAP) + 5 × 0.4 F + 1.8 F (G_B products) = 7.94 F/step; 600 steps × 7.94 F × 1.51e8 flops/F ≈ 7.2e11 flops per seed; 3 seeds ≈ 1.4e12. Wall about 3 × 70 s, one line at a time.
- Compute (R-H10): the login05 GPU through `bench/runq.sh`; no allocation requested.

## Lookups
- **Theory relied on:** DESIGN O1–O4, ESTIMATORS E9, BEST_STEP §8. New mathematics: none.
- **Facts used:** F1c (SOAP CE tuned 0.025, 1.3419, 3 seeds); F20 (θ_150 tensors); AF4 (Adam vs SOAP at equal flops); MF1 (pending, P6).
- **Code:** `bench/bso.py` 567a977a…, `soap.py` d90c23e2…, `muon.py` 94073fa1… (for MF1, unmodified), new `bench/nsop.py` (md5 at commit). F20's tensor manifest as pinned there.
- **Tried before:** no operator solve beyond F20's CG corner.
- **What is different, and why it can change the answer:** a cheap iterative G⁺ in place of SOAP's 1/√v̂, with its O3 error measured first.
- **Movement history:** new item. Stuck loop: no.

## Code-audit items (R-H1, R-H1b)
- Quantities the code computes, with the theory statement each stands for:
  - G_B: the batch Gauss–Newton matrix Ψ_BᵀΨ_B/|B|, per tensor block in SOAP's basis [stand-in: block-diagonal];
  - P_range m: m with its components along G's exact null directions removed (ESTIMATORS E9);
  - X_k ≈ G_B⁺ on the range after k Newton–Schulz steps: DESIGN O2's iterative form, which converges on the range only when ‖I − G_B X_0‖ < 1 there;
  - the O3 error against F20's projected CG solve.
- The scale is O4's η* capped at ρ̂₂₄(u), labelled "[truncation: finite K] root-test estimate".

## Pre-run checks (R-H10, R-H13)
- `bench/check_repro.sh` prints `REPRO OK` in the session.
- The one-state O3 check runs first and is scored (R-H2b0) before the 600-step lines.
- The 600-step lines wait for MF1 (P6) in `knowledge/muon/FACTS.md`.
- Gate record `active/gates/P8.md` with all four admins' verdicts and the code audit.

## Labels on the result
- 3 seeds, CE only, one bench: MSE not run.
- Conditional on gain=const (β₁ 0.9), held equal to SOAP's.
