# Theory accounts of measured results [open: interpretations, not theorems]

Theory admin, 2026-11-29. Each account says which statement of BEST_STEP or `DESIGN.md` bears on a result, and what the statement predicts. Each account is **[open]** until a validated prediction holds.

The results are facts with their labels (preliminary unless stated). Numbers are from the cited logs.

**Merged from:**
- `inbox/merged/2026-11-29_theory-admin_accounts-A2-A3-A5.md` (accounts 1–3);
- the theory admin's after-run notes in `$SCRATCH/hn_logs/held/theory_admin3/` (accounts 4–5).

## (1) A3: SOAP is ahead of Adam per step; on CE Adam is ahead per flop; on MSE SOAP is ahead (AF3, AF4)
- **Account.** BEST_STEP decides one step, not training (§8). The per-step lead is an operator effect: SOAP's Kronecker eigenbasis is a closer stand-in for the Gauss–Newton operator than a diagonal (DESIGN O1–O3). SOAP costs about 1.38× Adam per step.
  - **On CE**, late steps are limited by information. With batch 32, the batch best step follows conditional means, and Theorem 12 shrinks noisy modes. A better operator on a noisy gradient gains less than its cost.
  - **On MSE**, the residual is ill-conditioned across kernel modes. Errors cost in proportion to the eigenvalue (DESIGN O3), so the operator matters more.
- **Status.** [open]. The direction was not predicted from the theory: the prediction rested on weak facts, which is R-H2b cause (1), not a theory gap.
- **Consistent with:** A1 stage 3 (P2) on CE, with information about 0.95 of the order-averaged one-step split at θ_150 and θ_500 (1 seed, preliminary).

## (2) A5: line-optimal tail steps raise the end loss (F16, F17)
- **Account.** The line optimum is a one-step quantity (Theorems 5 and 9 at fixed $\mathcal I$). The end loss involves every later step (§8).
  - SOAP's direction carries batch noise. Scaling it scales signal and noise together. The noise deposited in the weights accumulates, and the decay of the schedule is what damps it.
  - Fresh sequences that inform only the scale cannot remove the direction's noise.
- **Status.** [open]. R-H2b cause (1): a one-step truncation was used for a multi-step quantity.
- **What it points to:** BEST_STEP §7's remedy. Minimise the expected objective given the batch (Theorem 9), with the conditional mean per mode $\bar e_k=m_k+\chi_k(\hat e_k-m_k)$ (Theorem 12) in place of the raw batch residual.

## (3) A2: leaving the root-test estimate of R does not separate SOAP's MSE stalls (F15)
- **Account.** R bounds where the best step is sought (Theorem 5). No theorem says that a step outside R raises the loss. The stall is a multi-step plateau (§8).
  - Fine and failing runs are both far outside the estimate at almost every step. The estimator is also not validated at $m\gg1$.
- **Status.** [open]. The prediction (branch C at 20%, with B the most likely) held in its mixed outcome.
- **For designs:** do not cap steps at an estimate of R. R matters where a truncated series stands in for the loss, and there only inside the radius (ESTIMATORS E7).

## (4) OH1-r3 step 1: the per-direction clipped gain made the design worse than v2 (CE, 3 seeds; diagnostics at seed 5)
- **Account.** The gain estimator `gain=pi1` is a stand-in for M3's χ: one reading per direction per step, clipped at 0 (ESTIMATORS E3).
  - It made the step follow batch noise with weight about 0.5, where the true gain is about 0.
  - Noise in the direction lowers O4's $\eta^*$, because noise adds to $u^\top Gu$ and not to $\bar g\cdot u$. The measured η was 3–10× below v2's from step 50.
  - The descent slowed once the signal stopped dominating.
- **Status.** [open], with the diagnostic held in direction:
  - pooled gain 1.3741 against pi1's 1.4971 and v2's 1.3320 (seed 5);
  - reading the scale on separate sequences changed nothing (1.4987);
  - the cap was ruled out by the per-step curves.
- **The remaining gap** (pool +0.04 against v2's fixed 0.1, opening after step 100) matches DESIGN M4: the gain should decay as the prior sharpens. The pooled ratio stays at 0.15–0.27 (ESTIMATORS E4). [open: it is tested by control arm 3 of the OH1-r3 main run.]

## (5) A1 stage 3 (P2): the operator effect at CE θ_150 is small because the region binds and one corner is not the operator
- **Account.**
  - At θ_150, three of the four corners sit on the edge of the root-test estimate of R, so they compare rays inside a region (ESTIMATORS E8).
  - The corner −G⁺m was not a G⁺ solve (CG residual 3.41 after 250 iterations): a stand-in.
  - At θ_500, where the full-data SOAP corner is inside the region, the operator effect shows (+0.006).
- **Status.** [open]. The memory share was predicted at 0.80 (0.60–0.95) and measured at 0.954 (nats reading), a narrow miss. The miss came from those two causes, not from a theory gap.
