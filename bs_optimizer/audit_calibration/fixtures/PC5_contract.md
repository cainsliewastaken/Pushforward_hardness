# Proposal A2-S4 (rev 3): which order of the line scale is stable on MSE, along SOAP's direction in its failing range (worker as proposer, 2026-11-29)
Status: rev 3 answers the knowledge admin's round-1 note (`held/knowledge_admin4/gate_A2S4.md`; see CHANGES). For the four audits and the code audit. Runs published SOAP's direction with a replaced scale (`bench/a2_steps.py`, not OH1 code); the OH1 hold does not apply.

**Restatement.** The goal is the highest accuracy per flop the theory allows, with no bar (charter §1). Task A2: explain SOAP's MSE failures above rate 0.02 (F14, F15). Reference: the best step inside R (BEST_STEP Theorem 5); along a direction u, O5's order-k scale converges to the loss on [0, ρ(u)). Stage: charter §3 stage 3 (why the existing optimizer works, and where it fails) feeding stage 4.

## Decision (R-H00)
- **Next decision this changes:** the order k of the line scale that the A2 account uses along SOAP's direction on MSE, and so the order the next MSE scale rule carries (k is a parameter; this fixes its value for MSE).
- **The question.** Along SOAP's direction, replace SOAP's scale by the minimiser of the order-k line series φ_k on [0, ρ̂₂₄(u)), the order-24 root-test estimate of ρ(u), refreshed every step [truncation: finite K]. Higher k models the loss more closely inside the radius (O5); but on MSE in the failing range a higher-order polynomial can be unstable, and the A2 debug run of 2026-11-29 shows it: at k = 4 the training loss became non-finite at step 87 (rate 0.03, seed 5), while k = 2 ran to the end.
- **The options:** k ∈ {2, 3, 4, 6}.
- **Rule.** At MSE rate 0.03 (F14's failing range), 150 steps, seeds 5, 6, 7:
  - **the stable order is the highest k for which no seed's training loss becomes non-finite or exceeds 50× floor before step 150;**
  - a non-finite or exploding loss at order k shows the order-k series is unstable on MSE at this rate, and k is held below it;
  - among the stable orders, the one with the lowest end/floor at step 150 (paired, ≥ 2 of 3 seeds) is the A2 order; ties go to the lower k (cheaper).
- **Precision that decision needs:** the order, as one of four values; end/floor to 10% among stable orders (F14's stall-vs-progress gaps are 2–5×).
- **Expected effort: small.** 4 orders × 3 seeds × 150 steps.
- **Stop condition:** the table of (k, seed): finite or not, step of first non-finite loss, end/floor at 150; the stable order and the A2 order.

## Needed? (R-H0)
- **R-H0a, theory: PARTLY_ANSWERED.**
  - Given: O5 (φ_k converges to the loss uniformly on [0, η₁], η₁ < ρ(u)); BEST_STEP Theorem 3.3 (divergence beyond ρ(u) under G′); the order-k scale is defined only on [0, ρ(u)).
  - Not given: which order is stable over 150 MSE steps in the failing range (BEST_STEP §8: more than one step). Measured.
- **R-H0b, knowledge: PARTLY_MEASURED.**
  - F14: SOAP's MSE failures above 0.02 are early-plateau stalls, no upward moves in steps 10–200.
  - F15: leaving the root-test estimate of R does not separate SOAP's stalls (ACCOUNTS (3)).
  - SOAP at MSE rate 0.02 ends at 14.53 end/floor.
  - The k = 4 debug run above (`$SCRATCH/hn_logs/dbg_a2s4/k4_s5.log`, line 212: `loss nan`); k = 2 debug (`k2_s5.log`) finite at 150.
  - Not measured: k = 3, 6, or any order at seeds 6, 7.
- **R-H0c, closed: NOT_DONE_BEFORE.** A2's earlier stages are open in active/; nothing in closed/ fixes an order.
- **So the task is:** a measurement of the order's stability the theory leaves open.

## Method
- `bench/a2_steps.py` (md5 4b1e09a2…) with `SCALE=series K=<k> EDGE=root24`: at each step, SOAP's direction u (published SOAP's update, rate 0.03, its own state), scaled by the minimiser of φ_k on [0, ρ̂₂₄(u)); φ_k from `bench/series.py` (exact Taylor coefficients by nested jvp); ρ̂ from `bench/rootR.py` (8-wide envelope, slope over [K/2, K)).
- MSE, rate 0.03, seeds 5, 6, 7, 150 steps; held-out every 10 steps on 512 sequences (as F14).
- Logged per step: k, η, ρ̂₂₄(u), training loss, held-out loss every 10 steps; a run stops at the first non-finite loss and records the step.
- Labels: the scale's cap is the root-test estimate of ρ(u), "[truncation: finite K]"; 3 seeds, one bench, one rate.

## Predictions (written before the run)
- **Theory admin:** in its note.
- **Proposer:**
  - k = 2 finite at 3/3 seeds (85%); k = 3 finite at 3/3 (60%); k = 4 non-finite at ≥ 1 seed (70%, from the debug run); k = 6 non-finite at ≥ 1 seed (80%).
  - So the stable order is 3 (45%) or 2 (40%); the A2 order equals the stable order (70%).
  - End/floor at step 150 among stable orders: 4–9 (seed 5), against SOAP's own scale at about 30 (F14's plateau).

## Cost
- Per (k, seed): 150 steps × (SOAP 4.14 F + series to order k ≈ 3k F + root test 26 F) × 1.51e8 flops/F. At k = 4: 150 × 42.1 F × 1.51e8 ≈ 9.5e11 flops.
- All 12 lines (k = 2, 3, 4, 6): 150 × (36.1 + 39.1 + 42.1 + 48.1) F × 3 seeds × 1.51e8 ≈ 2.2e12 flops.
- Wall: 12 lines × about 40 s, one at a time through `bench/runq.sh` on the login05 GPU, plus check_repro and the smoke; about 12 min. No allocation.

## Lookups
- **Theory relied on:** DESIGN O5; BEST_STEP Theorem 3.3, §8; ESTIMATORS E7 (a series model outside its interval); theory/ACCOUNTS.md (6) for the root-test label at failing states.
- **Facts used:** F1 (SOAP MSE 0.02); F14; F15; the debug runs above (not facts).
- **Code:** `bench/a2_steps.py` 4b1e09a2…, `bench/series.py` 3ee90f93…, `bench/rootR.py` 2b5086e0…, `soap.py` d90c23e2….
- **Tried before:** A2 stages 1–3 (SOAP's own scale); no replaced scale.
- **What is different, and why it can change the answer:** the order of the scale is varied with the cap held, so stability is isolated to the order.
- **Movement history:** A2 active since 2026-11-28; no moves. Stuck loop: no.

## CHANGES (rev 3)
1. Knowledge fix 1: the debug runs are cited by log path and line, labelled as debug observations, not facts.
2. Knowledge fix 2: seeds 6, 7 added, since one seed cannot fix an order (USER_RULES D2).
3. The 50× floor criterion is added next to non-finite, so a blow-up that stays finite is also caught.

## Code-audit items (R-H1, R-H1b)
- u: published SOAP's update direction from its own moments (rate 0.03); φ_k: O5's order-k line model (`series.py`); ρ̂₂₄(u): root-test estimate, "[truncation: finite K]"; η: minimiser of φ_k on [0, ρ̂₂₄(u)).
- Pre-run: `REPRO OK`; smoke of the exact command (SMOKE=20) at k = 2; gate record `active/gates/A2S4.md`.
