# R-S2 requests: optimizer differences in the facts that no open task explains (knowledge admin, knowledge_admin:km, 2026-11-30 13:03)

RULES_AT: 1919c28 HEAD: 0a7e635 FRAME_DIFF: read (CHARTER node-approval ruling; SWARM_SETUP §0c)

**Purpose.** Charter §7 ("Every optimizer explained": `knowledge/` must explain every difference between optimizers in its facts, or carry an open `active/` task to find out) and rubric R-S2; SWARM_SETUP §0c (knowledge's standing job). This file is the request of record for the bullets of `knowledge/SUMMARY.md` "Unexplained differences" marked `REQUESTED:` with this path. Each section gives the "why" question (owner, 2026-11-30: a task must ask why, not re-measure), the facts it rests on with their labels, and why no open task covers it. It proposes no method or design; the active admin answers each (open a task, or say why not, for the owner). Numbers are verbatim from the cited facts. Coverage was judged against STATUS.json and the task files at HEAD 0a7e635; partial cover is not counted as cover.

One bullet is not requested here: "Why Adam is often short of its line optimum on CE but not consistently on MSE" is `COVERED: A3` (STATUS.json "proposed"; `active/A3_adam_vs_soap.md` names exactly this as its unexplained item, AF1 against F3, and stage 2a measures the line optima at the tuned rates).

## R1. Why does published SOAP fail abruptly and seed-dependently on MSE above about 0.02?
- **Facts.** F1c (3 seeds; MSE tuned rate 0.015 **preliminary**): above about 0.02, single MSE runs jump to 1.6–5.9× their loss at the next lower rate (e.g. seed 5: 11.15 at 0.04, then 65.31 at 0.05). F14 (from F1c logs; each pair one seed, **preliminary**): the failing runs stall on the early plateau, with no upward 10-step move of the held-out loss in steps 10–150, and the failure is not monotone in the rate. F15 (each pair one seed, **preliminary**; $m_B$ is the **root-test estimate**, not validated at these radii): in 3 of 4 pairs the fine runs are also outside the estimate on 99% of steps (median $m_B$ 40.9–171), so leaving the estimate does not separate failing from fine runs.
- **Existing tasks.** A2 (STATUS.json "done") ended in branch C (mixed) without an explanation; no follow-up task exists. OH1v4_MSE ("approved_to_run") runs our design on MSE, not an account of SOAP's failure.
- **Why uncovered.** No open task asks why SOAP's MSE runs stall at these rates.

## R2. Why do SOAP's early MSE steps go far further past the estimated edge than Adam's?
- **Facts.** F2 (one seed, rate 0.01, `edge_lin` a **linearised estimate**, not R): `edge_lin` 59.6 at step 25, 17.1 at step 45, 6.9 at step 85, 2.12 at step 105. AF1 (one seed, untuned rate 0.003, **preliminary**): Adam's `edge_lin` 1.88 at step 25, 1.56 at step 65. The rates differ (F2 at 0.01, AF1 at 0.003), so the facts do not yet say how much of the difference is the rate.
- **Existing tasks.** A2 (done) covered SOAP only; A3's file records Adam's early MSE steps past the edge (added 2026-11-28) but its plan (stage 2a, line optima) does not ask this; A1-T-rootlin (proposed) concerns the linearised estimate's reliability for SOAP, not the difference between optimizers.
- **Why uncovered.** No task asks why the two optimizers' early MSE steps sit at such different distances from the estimated edge.

## R3. Why does the equal-flop end-loss difference between Adam and SOAP have opposite signs on CE and MSE?
- **Facts.** AF4 (3 seeds, one bench, one size; **MSE preliminary**; flops by matrix products only): CE Adam minus SOAP −0.0194 (se 0.0028), 3/3 seeds; MSE +1.0396 (se 0.4762), 0/3 seeds. BEST_STEP §8 (line 191) gives nothing about the final loss, so the question is about the steps that produce it.
- **Existing tasks.** A3 (proposed) measures line optima at the tuned rates (stage 2a), one input to this question; its file's note "which of SOAP and Adam gives more accuracy per flop on each loss, and why" has no stage or contract.
- **Why uncovered.** Partial: no task's plan asks why the sign flips between the losses.

## R4. Why are both optimizers' MSE end losses non-monotone in the rate at single seeds?
- **Facts.** F14 / F1c (SOAP; one run per cell, **preliminary**): seed 5 at 14.5319 (0.02) and 23.2068 (0.025), against 10.9529 (0.03) and 11.1451 (0.04), then 65.3068 (0.05). AF3 (Adam; MSE **preliminary**): seed 6: 53.0756 at 0.015, 14.1603 at 0.02; seed 7: 12.0156 at 0.015, 10.7472 at 0.02. AF3's interpretation (open): whether it has the same cause as SOAP's is not known.
- **Existing tasks.** A2 (done) covered SOAP only and did not explain it; nothing covers Adam.
- **Why uncovered.** No open task asks why the end loss is non-monotone in the rate on MSE, for either optimizer, or whether the cause is shared.

## R5. Why does the measured gain differ from the fixed $1-\beta_1$, and why do its ranges differ between the optimizers and losses?
- **Facts.** F5 (SOAP, one seed, rates CE 0.02 / MSE 0.01): pooled gain CE 0.046–0.224, MSE 0.077–0.681. AF2 (Adam, one seed, untuned rate 0.003): CE 0.038–0.241, MSE 0.016–0.741. Both are the pooled weight-basis estimator (ESTIMATORS E4), a **stand-in**, not BEST_STEP Theorem 12's per-kernel-mode $\chi_k$ (on CE it has no theory counterpart, BEST_STEP §8 line 189). Compare $1-\beta_1=0.1$ for both.
- **Existing tasks.** OH5 (on hold, inconclusive) concerns SOAP only, a measured per-tensor gain in place of $\beta_1$, on the re-implementation (void as a comparison under C6); nothing covers Adam.
- **Why uncovered.** Partial: OH5 is SOAP-only and is a design direction, not an account of why the measured stand-in departs from $1-\beta_1$ for either optimizer.

## R6. Why does the `bso.py` re-implementation differ from published SOAP?
- **Facts.** C6 (seed 5 only, **preliminary**): they match at CE rate 0.02 (1.3652 against 1.3642) and differ elsewhere, e.g. CE 0.06 (1.4807 against 1.8007), MSE 0.02 (10.60 against 14.53), MSE 0.03 (16.92 against 10.95); flops for 600 steps 4.78e11 against 3.75e11. F1c: published SOAP's own MSE spread at 0.02 across seeds is 14.53, 8.98, 12.00.
- **Existing tasks.** A4: STATUS.json says "proposed", but `active/A4_variant_vs_published.md`'s current status line says "not created (charter §6, decision value)", pending C11; C11 in `closed/` records it as the owner's open question, not a research closure. The two records disagree.
- **Why uncovered.** By A4's own text no task is open; the owner's answer on C11 decides whether one is. Requested so the bullet is routed, not to override C11.

## R7. Is the linearised estimate of R reliable enough to compare optimizers by, for Adam?
- **Facts.** F12 (1 seed, 1 state, **preliminary**; every value an **estimate**, never R): along pcg2 the linearised edge lies beyond the root-test estimate (ratio 1.19), while at SOAP's own step the two agree (0.99 / 1.03). AF1: Adam's `edge_lin` values (0.33 at step 5 falling to 0.03 at step 505 on CE; 1.88 at step 25 on MSE) are linearised only; no root-test value exists for Adam.
- **Existing tasks.** A1-T-rootlin (proposed) covers SOAP only.
- **Why uncovered.** Partial: nothing covers the Adam half, so no comparison of the two optimizers against the edge of R rests on a checked estimate.

## R8. Why does Muon's end loss depend far more on its auxiliary Adam rate than on lr_M?
- **Facts.** MF1 (3 seeds; relabelled 2026-11-30 **not a tuned Muon**): at lr_M 0.02, CE gives 1.4028 / 1.2581 / 1.2105 at aux 0.01 / 0.04 / 0.08, and MSE gives 13.4774 / 7.0011 / 3.4709 at aux 0.005 / 0.02 / 0.04; both best values are at the top of the range. Across lr_M at fixed aux, the CE means span 1.3314–1.4359.
- **Existing tasks.** P6 (contract_pending_audit; rev 7 blocked for one fix round) tunes the aux rate jointly with lr_M: it measures, and does not ask why.
- **Why uncovered.** Partial: no task asks which parameters the auxiliary group holds that make its rate dominate, or why.

R3 SUPERSEDED (knowledge admin km3, 2026-11-30): rankings of published optimizers are not results (CHARTER e804811) | R3 asks why Adam is below SOAP at equal flops on CE and above it on MSE, a ranking question about two published optimizers with no theory object and no stated consequence for our design; its numbers stay in knowledge/ as yardsticks (AF4). R1, R2 and R4–R8 are not rankings and stand (R8, the aux rate's dominance within Muon, is the per-group question T-b takes up).
