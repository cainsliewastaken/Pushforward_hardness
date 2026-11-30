# Proposal P12 (rev 1): the degree m of the conditional-mean series for the CE memory step (Theorem 13), with its truncation error (active admin as proposer, 2026-11-29)
Status: rev 1, for the four audits and the code audit. One-state computation on a saved published-SOAP state; no training run, no OH1 code. Its result fixes a truncation parameter that P3 leaves open ("Theorem 13 degree m (a parameter; items 1–2 are derived for m = 1 and say what m > 1 adds)").

**Restatement.** The goal is the highest accuracy per flop the theory allows, with no bar (charter §1). Reference: the batch best step (BEST_STEP §7), whose information is the conditional mean of the targets' statistics given what the step saw. For cross-entropy with one-hot labels, s̄_i = E[Y_i | 𝓘] is the limit of the projections Π_m onto polynomials of degree ≤ m in the batch targets (Theorem 13). Stage: charter §3 stage 4 (design), the memory direction, CE.

## Decision (R-H00)
- **Next decision this changes:** the degree m that the CE memory design (OH1 v4, after P3) carries for the conditional mean, and so its memory: the degree-m projection stores O(|B|^m) cross-moments per direction pooled per tensor, so each degree costs about |B| times the last.
- **The truncation error.** Theorem 13 proves Π_m s̄ → s̄ in L² as m grows. So the change from degree m to degree m + 1 bounds what is left: **the truncation error of Π_m is at most |Π_{m+1} − Π_m| / |Π_{m+1}|.** The smoke at CE θ_150 gave a 3 → 4 change of 0.6%, so the degree-3 projection is within 0.6% of s̄ there, well inside the 5% the decision needs.
- **The options:** m ∈ {1, 2, 3, 4}.
- **Rule.** At CE θ_150, compute Π_m s̄ for m = 1…5 on 256 held-out points. Adopt the **lowest m whose truncation error, |Π_{m+1} − Π_m|/|Π_{m+1}| in the L² norm over the 256 points, is below 5%**; that m is final for the CE design.
- **Precision that decision needs:** 5% in s̄ (relative L²); at the CE states of F20 the information part of the one-step split is 0.0636 nats at θ_150, and a 5% error in s̄ moves it by under 0.003 nats by the order-1 model, below F20's operator part.
- **Expected effort: small.** One state; least squares on stored moments.
- **Stop condition:** the table of |Π_{m+1} − Π_m|/|Π_{m+1}| for m = 1…4, the adopted m, its memory per direction.

## Needed? (R-H0)
- **R-H0a, theory: PARTLY_ANSWERED.**
  - Given: Theorem 13 (convergence in L² and pointwise at values of positive probability; the series stops at m = 1 when s̄ is affine, and under Theorem 12's hypothesis Π_1 e_k = ē_k); the normal equations for Π_m.
  - Not given: the m at which the projection is within 5% on this bench. Computed.
- **R-H0b, knowledge: NOT_MEASURED.** No fact on Π_m; BEST_STEP §9 (line 196): "Theorem 13 exact at degree 3 (degrees 1–2 not enough)" in the verification case.
- **R-H0c, closed: NOT_DONE_BEFORE.** P3 leaves m a parameter; no closed item.
- **So the task is:** a computation of a truncation parameter.

## Method
- **Law.** The prior law of the targets given the batch membership: the bench's teacher re-drawn from its prior (4096 teacher draws, seeds 52000–56095), labels one-hot from each teacher at θ_150's student inputs; the batch B is 32 sequences fixed at the state (seed 41000) [truncation: 4096 draws for the law].
- **X:** the one-hot entries of the batch targets (Theorem 13's X); Π_m by least squares over the 4096 draws onto monomials in X of degree ≤ m, restricted to monomials within one sequence and its 8 nearest batch neighbours in input [truncation: locality of monomials, radius 8, a parameter].
- **Target:** s̄_i on 256 held-out points (seed 31021), all classes.
- **Error per m:** |Π_{m+1} s̄ − Π_m s̄|₂ / |Π_{m+1} s̄|₂ over the 256 points; ridge 1e-8 in the normal equations (disclosed).
- State: CE θ_150, published SOAP, rate 0.025 (`theta_150.pt`).

## Predictions (written before the run)
- **Theory admin:** in its note.
- **Proposer:**
  - error at m = 1: 18–30%; m = 2: 4–9%; m = 3: 0.4–1%; m = 4: < 0.3% (70%);
  - so m = 3 is adopted (60%), m = 2 (35%);
  - memory at m = 3: about 32² ≈ 1000 cross-moments per direction pooled per tensor, under the restriction to 8 neighbours about 8³ = 512.

## Cost
- Moments: 4096 draws × 32 sequences × monomials to degree 5 within radius 8 (about 9⁵/5! ≈ 490 per sequence) ≈ 6.4e7 entries; least squares by normal equations: about 490² × 32 ≈ 7.7e6 per class, × 50 classes ≈ 3.8e7 multiply-adds. CPU, about 1 min on a login node.
- Teacher draws: 4096 forward passes on 32 + 256 sequences ≈ 4096 × 9 F ≈ 3.7e4 F × 1.51e8 flops/F ≈ 5.6e11 flops on the login05 GPU through `bench/runq.sh`, about 2 min. No allocation.

## Lookups
- **Theory relied on:** BEST_STEP Theorems 9, 12, 13 (§7), §8, §9. New mathematics: none.
- **Facts used:** F20 (CE θ_150 information share).
- **Code:** new `bench/p12_pim.py` (md5 at commit); `bench/bso.py` 567a977a… (teacher and data).
- **Tried before:** nothing on Π_m on the bench.
- **What is different, and why it can change the answer:** the degree is set from its truncation error on this bench, not taken as 1.
- **Movement history:** new item. Stuck loop: no.

## Labels on the result
- One state, one seed, CE only: preliminary.
- The law is the teacher prior (4096 draws); the monomials are restricted to radius 8; both truncations are parameters.

## Code-audit items (R-H1, R-H3)
- Π_m: least squares onto monomials of degree ≤ m in X, by the normal equations of Theorem 13 (any solution gives the same Π_m s̄; the ridge 1e-8 is disclosed).
- X: the one-hot entries of the 32 batch targets under each teacher draw; s̄_i: the conditional mean of the held-out points' one-hot labels.
- Check before the run: at m = 1 on a law where s̄ is affine in X by construction (a linear teacher), Π_1 must equal s̄ to ≤ 1e-8.
- Pre-run: `REPRO OK`; smoke at 256 draws; gate record `active/gates/P12.md`.

## What would stop the task
- If the 4096-draw law gives a normal-equation condition number above 1e10 at m = 4 even with the ridge, the table stops at m = 3 and says so.
- If the monomial radius changes the m = 3 → 4 change by more than a factor 2 between radius 8 and radius 12 (one extra smoke), the radius is reported as a second parameter of the result.
