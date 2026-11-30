# Proposal OH1 v5 (rev 1): what sets the memory's late error, and does a full Gauss–Newton transport lower it? CE then MSE
rev 1, AUTHOR active_admin:am (fork, proposer), 2026-11-30. Unaudited; for the four-admin audit and the code audit.
RULES_AT: 1919c28 HEAD: 4bcbb31 FRAME_DIFF: read
**Why question.** OH1 v4's derived gain levels off late at about 0.1 instead of decaying (SCORED oh1v4_ce_a1_s5_gain: "DESIGN M4's second case (q > 0)"). By M4 the filter's late error is then set by q, the error its own propagation adds each step. Which truncation of the memory (DESIGN M2 transport: order 1, diagonal; M3 basis held fixed between refreshes; drift beyond order 1) supplies q, and does replacing the diagonal transport with the full Gauss–Newton product lower it?

## Premises checked (coordinator's why question, against the files)
- F20 memory share 0.92–0.97: holds as stated, but is preliminary (1 seed, 2 states, CE). It is measured against full-data corners, which are stand-ins and never d*. O at θ_150 is edge-bound, and corner c is a CG(250) iterate (F20 labels). So read "shortfall from the full-data corner d", not "from d*".
- P7 item 3: holds. K = 1 wins per flop only under the re-evaluation cost (K−1)·3F. dec_F rises with K (θ_500: 2.05e-3 at K = 1, 6.62e-3 at K = 32), and seen batches give about 0.4–0.5 of the fresh law (P7_theory L192–193; 1 seed, 2 states). More re-evaluated readings raise the one-step decrease, but not per flop.
- P7 item 2: holds only late, and under the contract's rule. L = 10 at k = 500/550 and L = 0 at k = 150/400 (e(L) < 0.2). The rule is limited by CG residuals of 0.12–0.21 (a stand-in solve), and e(L) drops the cap (P7_theory L245ff).
- Tie on CE: holds as a fact-based end-loss reading only. Paired arm 1 − arm 2 is −0.0229 / +0.0333 / +0.0026 (mean +0.0043, paired SE 0.016, 2 dof): branch (b). An end-loss tie says nothing about the per-step gain (BEST_STEP §8 L191).

## RULINGS
L9/L19 (the only cap is the edge of R): the cap is as OH1 v4: 0.999·ρ̂₃₂ on the xsep set, a labelled guard on the estimate (CH L391, L395). Obeyed. L13/L23 (uncertainty per true kernel mode; no distributional form; no per-mode trust levels): the gain is MEMORY_GAIN §7's ppool, distribution-free, one per tensor; Theorem 7's shrinkage is not used. Obeyed. L21 (no partial sum is a result): transport order ktr = 1 is a parameter and a labelled truncation. Obeyed. L191: end losses are fact-based only. Obeyed. CH L393 (lagged kernel allowed, labelled): not used. Every q̂, D̂ and N̂ is a plug-in estimate, never M4's q.

## Decision (R-H00)
- **Next decision:** which memory component the next memory task targets: (T) the transport, (B) the basis rotation at refresh, or (H) the rest (drift beyond order 1, the λ stand-in). Also whether the full-GN transport is carried into the interim memory design.
- **Rule (no new constant):**
  - The largest of the three late shares of q̂ (k 301–600), each with its SE over steps, picks the target. If the top two are within 2 SE: "not resolved", and both go forward.
  - Full-GN transport is carried as interim only if D̂ − N̂_T > 0 by more than 2 SE late on CE, and, on MSE, at ≥ 2 of 3 seeds.
- **Precision needed:** each share to about ±0.1 (the expected shares are 0.1–0.5). Per-step means over 300 late steps give that.
- **Expected effort: medium.** About 60 lines of oh1.py (the trans=gnf mode and the logs), a code audit, 1 CE run plus 3 MSE runs, and an analysis script on existing logs.
- **Stop condition:** the three shares per loss with SEs, D̂, N̂_T, late g_t for arm 5 against arm 1, and the reading. Nothing tightened.

## Needed? (R-H0)
- **R-H0a: PARTLY_ANSWERED.** Given by the theory:
  - M4's fixed point: P⁻ = (q + √(q² + 4qς²))/2, g = P⁻/(P⁻ + ς²) [exact under constant q ≥ 0 and ς²]. So for q ≪ ς² the posterior error is about √(qς²).
  - M2's exact transport and its order-k / diagonal truncations.
  - O3: the order-1 information excess is ½eᵀG⁺e for a gradient error e.
  - MEMORY_GAIN Theorem 5: the pool's excess over the best linear gain is Σ_q S_q(χ_q − g*)².
  - Not given: the sizes of q's parts at these states. Measured.
- **R-H0b: PARTLY_MEASURED.**
  - OH1 v4 logs per tensor and step Snu_bar, Ssig_bar, nu2, sig2, g, χ̂ quantiles and N̂_eff (ce_s{5,6,7}_a1.json; RUNS L370–378).
  - Late g_ew 0.096 / 0.120 / 0.095 (s5/6/7); N̂_eff late median 203 (s5).
  - Not measured: D̂ (the diagonal-transport defect), N̂_T, the refresh share.
- **R-H0c: NOT_DONE_BEFORE.** OH1 v1–v4 all used gnd, the diagonal GN transport. OH2/OH3 (transport added to SOAP's momentum, with a bug; on hold) are a different object, and this task does not settle them. P7 item 3 is the stored-readings route, not used here. T-a/T-b/T-c: no overlap.
- **So the task is:** a computation on existing logs (item 0) plus a measurement of what the theory leaves open (item 1).

## Method
- **Item 0** (CPU, seconds; no run). From the OH1 v4 arm 1 jsons, seeds 5–7, per tensor, late:
  - P̂⁻ = Snu_bar − Ssig_bar;
  - q̂_t = P̂⁻_{t+1} − (1 − g_t)·P̂⁻_t;
  - the refresh share: the mean of (nu2 − sig2) at the step after a basis refresh minus its mean elsewhere, over the late mean q̂;
  - the Theorem 5 excess from the χ̂ quantiles, as a diagnostic only.
- **Item 1, arm 5 (OH1 v5-T):** OH1 v4 arm 1 exactly, except trans = gnf. The transport is the full GN product Ĝd = Ψ_xᵀH_ℓΨ_x d/|x| on the 32 xsep sequences [truncation: order 1, GN part, residual curvature dropped; ktr a parameter; batch estimate of G]. It is target-free, so the prior stays a function of 𝓘_{t−1} and M3's setting holds.
  - Logged per step and tensor: D̂ = |T_full − T_diag|² in SOAP's basis; N̂_T = (1/32)·the per-sequence variance of Ĝ_s d (E1 applied to a batch mean); q̂ and the shares as item 0.
  - Constants: all of OH1 v4 arm 1's, disclosed there and held equal.
- **Arm 1 is not rerun.** Its CE seed-5 log is reused, after a 20-step reproduction smoke at the new bench tree (c5dd2e7a) that must match ce_s5_a1.json exactly, as T3c did.
- **Runs:**
  - CE seed 5 (1 seed: the decision reads per-step means; preliminary).
  - MSE seeds 5–7 (MSE variance is large, F1c), with OH1v4_MSE's cap setting.
- **OH1v4 MSE leg (running):** an input, not a precondition.
  - If its arm 1 shows a class (ii) non-finite value (a bug), the MSE runs here wait for the fix.
  - If its late MSE gain is not level (M4's first case), item 0 on MSE reads q̂ ≈ 0 and the MSE question becomes the gain's decay, not q.
- Divergence classes per E10 item 5; "inside the estimates" is never "inside R".

## Predictions (written before the run)
- **Theory admin:** in its note.
- **Proposer** (estimates; no fact measures D̂):
  - Item 0: q̂/ς² late ≈ g²/(1 − g) = 0.010–0.016 (CE, from M4 and the logged g); refresh share 0.2–0.5 (50%).
  - Arm 5, CE: D̂/q̂ 0.1–0.5 (50%), N̂_T/q̂ < 0.1 (60%). Late g_t then 0.096·√(1 − D̂/q̂ + N̂_T/q̂) ≈ 0.07–0.09 [first order, M4]. The posterior error falls by the same factor, 5–30%.
  - End/floor CE s5, fact-based: arm 5 − arm 1 within ±0.03 (70%), which is not read at 1 seed.
  - MSE: no number (v4 MSE not yet run).

## Cost
- CE: about +6–10F/step over arm 1's 253F (one jvp and one vjp on the 32 xsep sequences, plus per-sequence vjps for N̂_T; exact by series_flops in the smoke). 600 × ~262F × 1.51e8 ≈ 2.4e13 flops, about 7.7 min (arm 1: 446 s).
- MSE: OH1v4_MSE's about 1073F/step +10F: 600 × 1083F × 1.51e8 ≈ 9.8e13 per seed, 2.9e14 for 3. About 30 min per seed (T6-based 3 s/step), 3 lanes in parallel.
- Item 0: CPU seconds. Total ≈ 3.2e14 flops.
- **Compute:** CE on the login05 GPU via runq (one lane, about 8 min). The MSE runs need a node: the owner's explicit yes for that allocation (CH appendix, 2026-11-30).

## Pre-run checks (R-H10, R-H13)
REPRO OK in the session. The arm-1 reproduction smoke (exact). A 20-step smoke of arm 5 printing D̂, N̂_T, q̂ and F/step against the predictions above. Gate notes active/gates/notes/OH1v5_<role>.md from all four admins and the code auditor, with RUN lines from the code audit.

## Labels
1 CE seed (preliminary), 3 MSE seeds, one bench. Conditional on OH1 v4's disclosed constants (b2 0.95, pf 10, gne 2, lamavg pi1, jsub 32, the 0.999 guard, the ppool re-set span 50, ε 0.05). q̂, D̂ and N̂_T are plug-in estimates.

## Code-audit items (R-H1, R-H1b)
- T_full: DESIGN M2's order-1 GN transport Gd, a batch estimate on xsep inputs (unbiased for Gd at fixed θ). T_diag: the existing gnd.
- D̂: the diagonal-truncation defect along d. N̂_T: E1's variance of a batch mean, for Ĝd.
- q̂: a plug-in for M4's q, from Theorem 3's window sums (MEMORY_GAIN §4).
- The refresh share: a stand-in for the basis-rotation part of q (M3 "basis held fixed" truncation).

## Lookups
- **Theory:** DESIGN M2–M4, O3; MEMORY_GAIN Theorems 3 and 5, §7; ESTIMATORS E1, E2, E5, E10; BEST_STEP §7, §8. New mathematics: none (the item-0 identities are M4 and Theorem 5 read on the logs).
- **Facts:** F20 (preliminary); OH1v4 SCORED lines (OH1v4_theory L219–233); P7_theory L192–199 and L245; RUNS L370–381.
- **Tried before:** OH1 v1–v4 (diagonal transport only); OH2/OH3 (on hold).
- **What is different, and why it can change the answer:** the transport's diagonal truncation is removed and its defect measured. M4 says the late error scales with q, so any part of q it removes shows up in g_t and the posterior error.
- **Movement:** new item; OH1 in active since the 11-29 revival. Stuck loop: no.
- **For the coordinator:** DESIGN §7 "test both transport estimators". Estimator (b) breaks M3 (DESIGN §4) and is not used here. Whether the owner still wants (b) is an owner question, not decided by this task.
