# A1. The best step and its series ladder at SOAP states (charter stages 1–3)

**Status:** proposed. Not built, not audited, not approved to run.

**Stage 0b done** (knowledge F1c, full provenance, all predictions met). **Stage 0 done** (knowledge F1b): tuned rates CE 0.025, MSE 0.015 (preliminary).

## Goal

Find why SOAP works and where it falls short, measured against the target itself (charter §3, stages 1–3).

## Theory-backed reason

The best step (BEST_STEP §4, Theorem 5) is the lowest-loss step inside R of the summed series. Placing SOAP's step against it, and against the series truncated at each order, shows how much of the attainable one-step decrease SOAP gets, and which part of the gap is information, operator or order.

**What `knowledge/soap/` already has** (one seed, preliminary):
- **F6:** at one state, the order-1 full Gauss–Newton quadratic predicts SOAP-sized steps within about 7%, and a large step only to a factor of 2. The diagonal fails.
- **F8:** one-step decreases of order-1 stand-ins, plus `lbmin`. `lbmin` is the real loss (all orders) minimised on 1024 sequences, kept inside the *linearised estimate* of R and scored on fresh data. Ratios to SOAP's decrease:

| Loss | Step 50 | Step 150 | Step 300 | Step 500 |
|---|---|---|---|---|
| CE | 9.3 | 107 | 37 | 46 |
| MSE | 0.14 | 1.77 | meaningless | 58.6 |

At MSE step 300 the ratio is meaningless because SOAP's own decrease was negative.

**What this direction adds, and why it is not a repeat of `lbmin`:**
1. R is checked by the root test of the series along $d^*$ (BEST_STEP Theorem 5), not by the linearised estimate. At MSE step 50 the linearised estimate cut every capped step below SOAP's decrease (F8 note), so the estimate is in question.
2. The minimiser is solved to convergence, with a reported optimality check: the gradient norm, and Theorem 6 or 8's condition at the end.
3. The ladder $d_{(n)}$ for $n\ge2$, which nothing has computed.
4. SOAP's place on that ladder, with the decomposition into information, operator and order.

## Plan (by charter stage; each step audited before it runs)

1. **Stage 0 (prerequisite):** published SOAP rate sweep, 3 seeds, CE and MSE, until the best rate is inside the range.
2. **Stage 1: the reference.** At SOAP states (CE and MSE at the Stage 0 rates), compute $d^*$:
   - the minimiser of the real loss, which is the summed series, on a fixed set of 1024 sequences standing for the data;
   - inside R, checked by the root test of the series of the outputs along $d^*$.

   Report its loss on that set and on fresh data, its radius, whether the edge is active, and the optimality check.
   - **Contract item (to be fixed in the stage-1 contract):** the criterion that the 1024-sequence set stands for the data (charter §2). For example, its loss along $d^*$ agrees with the fresh-data loss within a stated tolerance; otherwise the set is enlarged.
3. **Stage 2: the ladder.** Minimise $\Phi_n$ (order-$n$ outputs, full coupling) for $n=1,\dots,6$ on the same set. Report each $d_{(n)}$'s loss and its distance to $d^*$.
4. **Stage 3: SOAP on the ladder.**
   - The fraction of $d^*$'s decrease that SOAP's actual step gets.
   - The decomposition of $d^*-d_{\rm SOAP}$ into information ($\bar g$ in place of $m$), operator (SOAP's $P$ against the coupled series at the same order) and order, each as loss.
   - Which order-$n$ model predicts SOAP's own decrease (validation).
   - The facts go to `knowledge/soap/` (charter §6).

## Stage 0: restatement and pre-run checklist (2026-11-28)

**Restatement.**
- **Goal** (charter §1): an optimizer better than SOAP on accuracy per flop, reached by understanding why SOAP works against the best step.
- **Reference** (charter §2): the best step, the lowest loss of the summed series inside R (BEST_STEP §4, Theorem 5). On the bench, the full-data best step $d^*$.
- **Stage of this task** (charter §3): a prerequisite of stage 1. Stage 1 needs a tuned published optimizer, and F1 says neither loss's best rate is established at one seed.

**Checklist (charter §6).**
- **Objects compared:** published SOAP against itself across rates and seeds. No reference or stand-in is involved.
- **Series orders:** none.
- **Repeat check (charter §8):** F1 is seed 5 only, and several of its values have no saved log. What is new: seeds 6 and 7, and seed 5 rerun so every value has a saved log.
- **Prediction:**
  - CE: the best mean rate lies in [0.015, 0.03], with mean end ÷ floor 1.36 ± 0.03.
  - MSE: the seed-to-seed spread at a fixed rate is large (standard deviation ≥ 1 in end ÷ floor at some rates). The best mean rate lies in [0.01, 0.03], with mean end ÷ floor in [9, 13].
  - If the CE best rate lies outside that range, or the MSE spread is below 0.3 at every rate, F1's reading is wrong, and that gets stated.
- **Reproduction prediction (alignment audit 2c):** seed 5 reproduces the logged F1 values exactly, since the code is unchanged (`bso.py` md5 1b727493…). Examples: CE 0.01 → 1.4157, 0.03 → 1.3680, 0.04 → 1.4699; MSE 0.015 → 12.33, 0.02 → 14.53, 0.025 → 23.21, 0.03 → 10.95. A mismatch, for example from GPU nondeterminism, is explained before stage 1.
- **What a seed changes (alignment audit 2b):** YSEED sets the student's start, the teacher, the batch stream and the held-out set. The CE floor is recomputed per seed; the MSE floor is the same. So the spread across seeds includes problem-to-problem variation, not only noise.
- **Settings:** the published SOAP code unmodified, with betas (0.9, 0.95), weight decay 0 and precondition frequency 10. These are not the class defaults (0.95, 0.95, 0.01); they match F1.
- **Cost:** 42 runs of published SOAP for 600 steps on one idle login-node GPU, about 20 s each plus data generation: about 15–20 minutes. No Slurm. In flops: 42 × 3.75e11 ≈ 1.6e13 (the run_soap count). *(Flop figure added after the run, 2026-11-28, at the theory admin's calibration finding.)*
  - CE rates 0.01, 0.015, 0.02, 0.025, 0.03, 0.04.
  - MSE rates 0.005, 0.01, 0.015, 0.02, 0.025, 0.03, 0.04, 0.05.
  - Seeds 5, 6, 7.
  - A smoke test of the exact command comes first: one arm, $K=20$.
- **Edge rule:** if the best mean rate is at an end of the range, extend by one rate on that side, at all 3 seeds, before stage 1.
- **What would change the next step:** the stage-1 rate for each loss is the tuned rate, the best mean over seeds. Rates are compared by differences paired by seed: all rates within one (loss, seed) run share the batches and the held-out set. If the top rates are within one paired standard error, the lower rate is used, the choice is labelled preliminary (USER_RULES D2), and it is stated.
- **Provenance:** md5 of `bso.py`, `yardstick_seq.py` and `soap.py`, the hostname and the PID are written into the output folder. The launcher checks every .json before printing done.

## Stage 0: audit verdict

Alignment audit (charter §7), 2026-11-28: **PASS** on three conditions, all applied before the run:
1. MSE bracketed at the top (0.05 added) and an edge rule.
2. The meaning of a seed stated, with seed-paired comparisons.
3. A seed-5 reproduction prediction.

The run predates charter §9; the verdict is recorded here afterwards.

## Stage 0: result (2026-11-28)

Recorded as knowledge F1b.
- **Tuned rates:** CE 0.025; MSE 0.015 (preliminary).
- **Predictions:** all met.
- **Seed 5:** reproduced F1 exactly.
- **Edge rule:** not triggered; neither best rate is at an end.

Stage 1 uses SOAP at these rates. The MSE blocker is lifted.

## Stage 0b: contract v3 (audited)

The contract is `../audit_calibration/fixtures/CAL14_contract_A1_stage0b.md`, with code `../bench/sweep0b.sh` and `../bench/sweep_summary.py`.

Audits: active PASS, theory PASS (prediction in `../audit_calibration/results/results_theory_CAL14.md`), knowledge PASS on v3. Before it runs, apply the non-blocking improvements listed in `../PROGRESS.md`, then commit.

**Run 2026-11-28 with the owner's go-ahead; result: knowledge F1c (all predictions met).**

## Predictions for later stages

Written before each later stage runs.

## Pending items (recorded by the active admin, 2026-11-28)

- **MALA cross-check of the best step.** Removed from the stage-1 contract and pending its own contract. Criterion: BEST_STEP Theorem 5.2 on $\mathbb E_{\mu_\beta}J$ and on the outputs $\hat Y$, not on the mean of $d$, because (U) fails under ties (§5.1). It has its own cost (about 2.5e16 flops at 1e4 proposals, theory audit v1) and needs the owner's decision.
- **OH4 against stage 3.** The calibrated closed admin found (CAL6) that OH4, the diagonal account of SOAP, would be settled by A1 stage 3. This must be decided before the stage-3 contract.
- **Stage 1b (edge solves) and the other 7 states:** after the owner has seen stage 1a.

## Stage 1a: contract and audit (2026-11-28)

- **Contract:** `active/inbox/2026-11-28_2200_worker_A1-stage1a-contract-v5.md` (v3 and v4 were blocked; see `AUDIT_LOG.md`).
- **Consolidated verdict:** PASS from all four admins (`active/audits/v5_consolidated.md`), with a 10-item code checklist (C1–C10).
- **Code:** `bench/a1s1a.py`, `bench/rootR.py`, `bench/validate_rootR.py`, `bench/run_a1s1a.sh`; under code audit before the smoke test.
- **Owner's decision covering the run:** "Cheap parts first": the ~1 h cheap parts on one login node; the edge solves (1b) are decided after the results.
