# Proposal P16 (rev 2): per-mode trust levels for the order-1 step in SOAP's basis, tuned on CE (worker as proposer, 2026-11-29)
Status: rev 2 answers the active admin's pre-read (see CHANGES). For the four audits and the code audit. One-step measurements at saved published-SOAP states, then a 3-line sweep with `bench/a2_steps.py`; no OH1 code, so the OH1 hold does not apply.

**Restatement.** The goal is the highest accuracy per flop the theory allows, with no bar (charter §1). Reference: the order-1 Gauss–Newton step d_GN = −G⁺ḡ (DESIGN O1), the stand-in for the batch best step inside R. Stage: charter §3 stage 4 (design), the operator direction. The diagonal order-1 model failed validation at one state (F6, OH4): the step along each weight-basis mode is not equally reliable, so the design needs a per-mode level of trust in its own order-1 model.

## Decision (R-H00)
- **Next decision this changes:** the per-mode trust rule of the operator direction's step, for the A1 ladder's d_(1) rung and the next operator design.
- **The step.** In SOAP's eigenbasis, direction q gets
  d_q = −τ_q · ḡ_q / λ̂_q, with the per-mode trust level τ_q = min(1, c · λ̂_q / λ̂_med),
  so modes with small curvature estimates, whose order-1 model is least reliable, are trusted least. The scale along d is then O4's, capped at the order-24 root-test estimate of ρ(u) [truncation: finite K]. The trust levels τ_q are part of the step; c is their one parameter.
- **The options:** c ∈ {0.25, 0.5, 1, 2, 4} (c → ∞ is the plain diagonal step).
- **Rule.**
  - One-step screen at CE θ_150 and θ_500: for each c, the decrease on F (2048 fresh sequences) of the step built from 16 batches; keep the two c with the largest mean decrease.
  - Sweep: those two c over 600 steps, CE, seed 5 (preliminary), end/floor; **the tuned c is the one with the lower end/floor**, and it is fixed for the design.
- **Precision that decision needs:** end/floor to 0.5% (tuned CE optimizers differ by 0.5–3%, F1c, AF4).
- **Expected effort: small.** One screen, two lines.
- **Stop condition:** the screen table, the two sweep lines, the tuned c.

## Needed? (R-H0)
- **R-H0a, theory: PARTLY_ANSWERED.**
  - Given: O1–O3 (d_GN and the G-norm error of any approximation); O4 (scale in closed form); the edge enters only through the cap (BEST_STEP Theorem 5).
  - Not given: which c gives the lowest end loss on this bench (§8). Measured.
- **R-H0b, knowledge: PARTLY_MEASURED.**
  - F6: the diagonal order-1 model fails validation at CE rate 0.02, step 105 (one state).
  - F7: SOAP's per-direction step is far shorter than that model's optimum (same state).
  - F9 (knowledge/soap/FACTS.md line 142): ηpλ per direction along SOAP, maximum noise-inflated.
  - Not measured: any trust rule.
- **R-H0c, closed: NOT_DONE_BEFORE.** OH4 (diagonal model) is on hold; P16 does not settle it. OH2 not touched.
- **So the task is:** a screen and a short sweep of the one free constant.

## Method
- States: CE θ_150, θ_500 (published SOAP, rate 0.025, seed 5; `theta_150.pt` md5 9fd7c960…, `theta_500.pt` md5 abecb63c0f48c130eec4fb0405605ad8).
- λ̂_q: SOAP's Kronecker eigenvalues at the state (its preconditioner's basis, refreshed every 10 steps) [stand-in: G diagonal in SOAP's basis]; ḡ: the batch gradient rotated into that basis, prior SOAP's m (gain=const, β₁ 0.9, disclosed and held equal across c).
- Screen: 16 batches of 32 sequences per state; decrease on F (seed 31002).
- Sweep: `bench/a2_steps.py` (md5 4b1e09a2…) with `DIR=trust C=<c>`, CE, rate 0.025 for SOAP's moments, 600 steps, seed 5.
- Logged: τ distribution per tensor (quantiles), the fraction of modes with τ < 1, η, ρ̂₂₄(u), cap binding.

## Predictions (written before the run)
- **Theory admin:** in its note.
- **Proposer:**
  - screen: c = 1 and c = 2 kept (55%);
  - the fraction of modes with τ < 1 at c = 1 is about 50% by construction, at c = 2 about 30%;
  - end/floor at the tuned c: 1.336–1.346 (60%), against SOAP's tuned 1.3419 (F1c) and the plain diagonal step's 1.39.

## Cost
- Screen: 2 states × 5 values of c × 16 batches × (4 F step + 64 F score) ≈ 1.1e4 F ≈ 1.6e12 flops.
- Sweep: 2 lines × 600 steps × (4.14 F + 2 F) × 1.51e8 flops/F ≈ 1.1e11 flops.
- Wall: about 5 min (screen) and 2 × 60 s (sweep) on the login05 GPU through `bench/runq.sh`, plus check_repro and a smoke. No allocation.

## Lookups
- **Theory relied on:** DESIGN O1–O4; BEST_STEP Theorem 5, §8. New mathematics: none.
- **Facts used:** F1c; F6, F7, F9 (one state each); AF4.
- **Code:** `bench/bso.py` 567a977a…, `bench/a2_steps.py` 4b1e09a2…, `soap.py` d90c23e2…, `bench/rootR.py` 2b5086e0….
- **Tried before:** the plain diagonal step (OH4, F6); no trust rule.
- **What is different, and why it can change the answer:** the per-mode trust removes the modes whose order-1 model is unreliable, which F6 identifies as the failure.
- **Movement history:** new item. Stuck loop: no.

## CHANGES (rev 2)
1. The prior and gain are disclosed (gain=const, β₁ 0.9), held equal across c (charter §5.4, interim test).
2. The screen uses fresh F, disjoint from the 16 batches.
3. The plain diagonal step's end/floor 1.39 is cited for scale.

## Pre-run checks (R-H10, R-H13)
- `REPRO OK`; smoke of the exact command at c = 1 printing the τ quantiles; gate record `active/gates/P16.md`.
