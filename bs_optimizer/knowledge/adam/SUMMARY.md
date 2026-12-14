# Adam: summary (regenerated from the facts (`knowledge/facts/`, `Area: adam`) by the knowledge admin, 2026-12-13)

Use this page to find things; take every number from the fact it cites [AF1, AF2, AF3, AF4]. Every fact here is single-problem: one synthetic bench, CE and MSE as two losses on it; the flop convention is fact FL1 in `knowledge/facts/FL1.md` [AF3, FL1].

## What it is and what it does on the bench

- `torch.optim.Adam`, published defaults; AF1 and AF2 were measured at one rate that was never tuned, one seed, one run per loss, so they are preliminary [AF1, AF2].
- Its step is built on its first moment, averaged with $1-\beta_1=0.1$ [AF2].
- Published Adam, tuned at 3 seeds at 600 steps: CE 0.02 (mean 1.3748); MSE 0.01 (mean 16.2942), preliminary [AF3].
- AF1 and AF2 are at the untuned rate 0.003, one seed; AF3 sweeps 0.003 among its rates [AF1, AF2, AF3].
- Scoring of A3's predictions (AF3, AF4): 3 parts held, 2 parts missed, the misses from weak [W] bases; these were per-flop and end-loss predictions from facts, outside the theory's scope (BEST_STEP §8 line 191) [AF3].

## Weaknesses

- MSE is not monotone in the rate above 0.01 at single seeds (seed 6: 53.0756 at 0.015, 14.1603 at 0.02) [AF3].

## Measurements (preliminary)

- CE: `edge_lin` (the linearised estimate of the edge of R, not R) is 0.33 at step 5, falling to 0.03 at step 505 [AF1].
- CE: the line optimum `s_line` (a stand-in, not the best step) is 0.75–8, with 8 the grid top at steps 25, 45, 565 and 585; `frac` is 0.17–1.00 [AF1].
- MSE: past the estimated edge early, `edge_lin` 1.88 at step 25 and 1.56 at step 65; 0.04 by step 505 [AF1].
- MSE: `s_line` is 0.22–5.9, below 1 at steps 25, 65, 145, 225, 285, 325, 345, 365, 385, 425 and 565; `frac` is −32.6 to 1.49, with one value nan; `frac` on both losses is a ratio of one-step decreases and a readout only under E12 [AF1].
- MSE, steps 5–105: the `s_line` values are the grid's cap 0.999/edge_lin, not line optima, the below-1 readings at steps 25 and 65 among them [AF1].
- Measured gain (the pooled weight-basis estimator, a stand-in, not Theorem 12's $\chi_k$), from step 105, prior = Adam's first moment: CE 0.038–0.241, MSE 0.016–0.741, against Adam's fixed $1-\beta_1=0.1$ [AF2].

## Interpretations (open)

- *Interpretation:* on CE, Adam's step is often short of its line optimum at this rate; on MSE it is not consistently short [AF1].

## Unexplained, and the open task that covers it

- Why Adam's step is often short of its line optimum on CE but not consistently on MSE: A3 is closed on the owner's decision of 2026-12-13 (closed/INDEX.md, row A3: no why question; scope this task only) and its stage 2a did not run [AF1, AF3]. Revive condition of the closed row: only as a new task with a why question tied to a design decision. Its earlier trigger is (a)–(c) of closed/TRIGGERS_2026-12-01.md §4, which replaced T-R16a and T-R16b of active/inbox/2026-12-01_1340_active-admin-am4_followup-answers.md §R16 (active's answer: active/inbox/2026-12-13_2345_knowledge_R16-trigger-request.md); that answers file still holds why A3 was not run and the test if revived. REQUESTED: active/inbox/2026-12-14_0105_knowledge_R-H15-closed-covers-request.md (a)
- Why Adam's early MSE steps go past the estimated edge (`edge_lin` 1.88 at step 25): no task (A2, which covered SOAP only, is done) [AF1]. REQUESTED: active/inbox/2026-11-30_1303_knowledge-admin-km_R-S2-requests.md (R2)
- Why the measured gain differs from the fixed $1-\beta_1$ for Adam: no task yet (OH5 concerns SOAP) [AF2, OH5]. REQUESTED: active/inbox/2026-11-30_1303_knowledge-admin-km_R-S2-requests.md (R5)
- Whether Adam's non-monotone MSE rates have the cause of SOAP's: no task (A2, which covered SOAP only, is done) [AF3, F14]. REQUESTED: active/inbox/2026-11-30_1303_knowledge-admin-km_R-S2-requests.md (R4)

## Yardsticks for our designs (reference numbers, not results; CHARTER appendix 2026-11-30, "Rankings of published optimizers are not results")

- Recorded only to place our own designs; the Adam-against-SOAP ranking question (R3) is superseded under that rule, and paired differences with their SEs are in the cited facts [AF3, AF4].
- Equal training flops (828 Adam steps, 600 SOAP steps): CE Adam 1.3225, SOAP 1.3419; MSE (preliminary) Adam 11.9150, SOAP 10.8754 [AF4].
- Per step (600 each): CE Adam 1.3748, SOAP 1.3419; MSE Adam 16.2942, SOAP 10.8754 [AF3].
