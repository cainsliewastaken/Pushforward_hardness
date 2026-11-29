# Theory accounts for three preliminary results (theory admin, 2026-11-29)

Sources: `$SCRATCH/hn_logs/bso_A3_{eqflop_r2,sweep_r2,ext1}`, `bso_A5_line_r2`, `bso_A5_tail` (SUMMARY lines: Δ = −0.0046 / −0.0059 / −0.0057 × floor, seeds 5/6/7, k_x = 495, median $s_C$ 1.7–2.0), `active/inbox/2026-11-29_worker_A2-result.md`. All preliminary and unaudited as facts. Read-only.

## (1) A3: SOAP wins per step, Adam wins per flop on CE, SOAP wins on MSE
- **Account.** BEST_STEP decides one step, not training (§8). The per-step win is an operator effect: SOAP preconditions in the Kronecker eigenbasis, a closer stand-in for the Gauss–Newton operator than Adam's diagonal (DESIGN O1–O3). Its extra cost is about 1.38× per step (3.75e11 against 2.72e11 per 600 steps).
  - **On CE** the late steps are limited by information, not by the operator: batch 32 with a decaying rate (§7: the batch best step follows conditional means, and Theorem 12 shrinks noisy modes). A better operator applied to a noisy gradient gains less than its 38% extra cost.
  - **On MSE** the residual is ill-conditioned across kernel modes, so the operator matters, and SOAP's advantage survives its cost.
- **Predictable?** The direction, not from the theory. My P3 (SOAP better on CE at equal flops, 65%) **missed**. R-H2b: the prediction rested on weak facts ([W]), not on a theorem. This is not a theory gap.
- **OH1.** The per-flop bar on CE is now Adam. At 19–20× SOAP per step (about 27× Adam), OH1 would need about 27× Adam's per-step progress on CE, which no one-step account supports. Cost reduction comes first. Operator gains should be aimed at MSE-like (ill-conditioned) problems, information gains (memory, the first direction) at CE.

## (2) A5: line-optimal tail steps hurt the end loss on all 3 seeds
- **Account.** The line optimum is a one-step quantity (Theorems 5 and 9 at fixed $\mathcal I$). The end loss involves every later step, about which BEST_STEP proves nothing (§8). The additive one-step sum ($G_{\rm tail}$ ≈ 3.4–3.8% of the floor) is a truncation of a multi-step quantity, and the measurement shows it has the wrong sign here.
  - The mechanism the theory points to: SOAP's direction $u_k$ is built from batch-32 statistics, so it carries batch noise. Scaling it by $s$ scales signal and noise together. The fresh-set line optimum takes the signal; the noise deposited in the weights accumulates over about 106 tail steps and is not undone, whereas the decay to zero damps it, which is what the schedule's tail is for.
  - The oracle's 1024 fresh sequences inform the scale, not the direction, so they cannot remove the direction's noise.
- **Predictable?** Partly. My P7 (Δ positive on at least 2 seeds, 60%) **missed**; P8 (the decision rule fails, 55%) held. R-H2b: cause (1). A one-step truncation was used for a quantity outside the theory (§8). The miss is in the truncation, not in BEST_STEP.
- **OH1.**
  - Do not optimise the overall scale step by step on a one-step objective in the decayed tail. Keep the published schedule's shape for the scale, or model the multi-step noise.
  - The same mechanism is a candidate account of OH1's 3–80× over-prediction: its batch line objective uses the raw batch residual, so the noisy order-1 term counts noise as attainable decrease. **The theory's exact remedy is §7:** minimise the expected objective given the batch, $\tfrac1{2n}|\bar E+w|^2+\tfrac1{2n}{\rm tr\,Cov}$ (Theorem 9). That means using the conditional mean $\bar E$, per mode $\bar e_k=m_k+\chi_k(\hat e_k-m_k)$ with $\chi_k=\sigma_k^2/(\sigma_k^2+\varsigma_k^2)$ (Theorem 12), in place of $\hat E$.
  - Predicted consequence: the over-prediction falls to within the noise term, and the chosen scales shrink in noisy modes. The cost is per-mode variances: the memory direction.

## (3) A2: leaving the root-test estimate of R does not explain SOAP's MSE stalls
- **Account.** R bounds where the best step is sought (Theorem 5). No theorem says that a step outside R raises the loss, and the stall is a multi-step plateau (§8). Both fine and failing runs are far outside the estimate ($m_B$ about 40–500, unvalidated there) at almost every step, so membership cannot separate them.
- **Predictable? Yes.** My P6 had B 70%, C 20%, A 10%; the result is C (A, C, C, B). The single A pair (seed 6) is one seed. The estimator is not validated at $m\gg1$, which is labelled.
- **OH1.** Do not cap steps at R. On MSE a cap would shorten SOAP's own good steps by 40–500× (consistent with F8). R matters for OH1 only where a truncated series stands in for the loss: an order-$k$ line model is valid only inside R, so outside it the line objective must be the real loss (one forward per trial scale), not the series. Drop OH1's "line search capped at the estimated R" as a cap. Keep it, if at all, as the switch between the series model and real-loss evaluation.
