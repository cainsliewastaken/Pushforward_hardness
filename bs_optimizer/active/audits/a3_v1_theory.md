# Theory audit: A3 contract v1 (2026-11-29)

Item: `active/inbox/2026-11-29_worker_A3-contract-v1.md`, md5 12f81ad0a159b9a6b9e4386f5c916a2a (verified). Auditor: theory admin. Read-only, nothing run. Audited proportionately (charter §6): an item blocks only if it would make the result wrong for its decision.

```
VERDICT: FIX (one required wording fix, F1: the identity is right for s_line, wrong for frac). Answers: O5 valid on CE (on a closed sub-interval); the s_line identity is right. P1–P6 below.
```

## R-H0a (first): PASS, with F1
- Stage 1 (tuned rates, end losses, the per-flop comparison) is many-step training, which the theory does not decide (BEST_STEP §8). It is measured.
- Stage 2a's `s_line` and `frac` at the tuned states are measured. The theory gives their relations across rates exactly, at one state (below); that part must be computed, not measured.
- Stage 2b computes O4 and O5, which is correct.
- The guaranteed segment $1/m(d)$ comes from Theorem 3.2 with uncertified Newton, labelled as in reduced 1b (C10). No linearised cap, no root test (C9).

## Question 2: is the `s_line` homogeneity identity right? Yes for `s_line`; **no for `frac`** (F1)
- **Right:** the line $\{p+s\,c\,d\}$ is the line $\{p+s'd\}$ with $s'=cs$. So $s_{\rm line}(c\,d)=s_{\rm line}(d)/c$ [exact]. Adam's and SOAP's directions are independent of the rate and of the schedule factor at a given state (both enter only as a multiplier; Adam's $\epsilon$ is inside the normalisation, not scaled by the rate) [exact]. Hence $s_{\rm line}\propto1/(\eta(1-(k-1)/K))$ at one state.
- **Wrong:** "and `frac` is unchanged". Only the denominator, the decrease at the line optimum, is unchanged. The numerator is the decrease of the step actually taken, $L_F(p)-L_F(p+c\,d)$, which changes with $c$. So $\text{frac}(c)=\big(L_F(p)-L_F(p+c\,d)\big)/\big(L_F(p)-L_F(p+s_{\rm line}d)\big)$ [exact].
- **F1 (required; it bears on the AF1 reading and the decision rule):** replace the sentence with this exact statement. **At one state, the measured line profile $L_F(p+s\,d)$ gives `frac` for every rate multiplier and schedule position.** So stage 2a's grid already yields, at each checkpoint, the `frac` the same direction would have at any other rate. Report `frac` at $c=1$, and $c^\star=s_{\rm line}$ for reference.
- Under a quadratic line profile (O4's model), $\text{frac}=(2x-1)/x^2$ with $x=s_{\rm line}$. So `frac` ≥ 0.9 exactly when $x\in[0.76,1.46]$, and $x=2$ gives 0.75 [exact for the quadratic; a model, to be checked against the grid].
- **Also exact, and useful for P5:** $m(c\,d)=c\,m(d)$ (Theorem 3.1), so $s_{\rm line}\cdot m(d)$ is invariant under the rate and the schedule factor at a fixed state. Whether the line optimum lies inside the guaranteed segment depends on the state and direction only.

## Question 1: is O5 valid on CE? Yes, on a closed sub-interval of $[0,1/m(d))$
- O5's argument does not use the squared error. The partial sums $\sum_{j\le k}s^jP_j(d)$ converge uniformly on every compact $[0,s_1]$ with $s_1<\rho(d)$, where $\rho(d)\ge1/m(d)$ (Theorem 3.2; power series inside the radius). CE is continuous in the outputs.
- So $\phi_k\to L$ uniformly on $[0,s_1]$, and every limit point of the minimisers of $\phi_k$ on $[0,s_1]$ minimises $L$ there; it converges when the minimiser is unique [exact; standard uniform-convergence argument].
- **Note (n1):** state it on $[0,(1-\delta)/m(d)]$ for some fixed $\delta>0$, not on the open $[0,1/m(d))$: uniformity can fail at the endpoint. O5 then carries over to CE, and the theory admin can add the one-line remark to DESIGN O5.
- O4 for CE: $\eta^*=-\bar g\cdot u/u^\top Gu$ is the minimiser of the order-1 output model with the loss expanded to order 2 (Gauss–Newton with the softmax Hessian). It is not exact for $\Phi_1$ itself on CE; the contract's label says so.

## Other theory items
- **The 2b split** ($\eta^*=\bar g\cdot Pm/(\eta(Pm)^\top G(Pm))$): the algebra is right, $u=-\eta Pm$. Calling the numerator "information" and the denominator "operator" is a reading, not a theorem: both depend on $Pm$ (note n2). Label it so.
- **Decision rule and the tail (note n3):** in 505–585 the schedule factor (0.16 down to 0.027) makes every step short by an exact factor. A low tail `frac` is therefore predicted by F1 from the line profile, not by any property of the optimizer, and it would trigger 2b by itself. Read the tail through F1, i.e. compare $s_{\rm line}\times(1-(k-1)/K)$ across optimizers. Also keep in mind that a one-step line optimum on F ignores later steps; the decayed tail may be right for training (BEST_STEP §8: nothing about more than one step).
- R-H1: PASS (`s_line` a stand-in, never "best"). R-H2: PASS (S labelled; real loss with no cap; "inside the guaranteed subset of R"). R-H3: PASS (O4/O5 orders labelled; k as a parameter). R-H6: N/A. R-H8: PASS with P1–P6 below. R-H11: PASS.

## Theory admin's predictions (written before any run; [T] theory, [F] facts, [W] weak: facts at other rates, no theory)

| Id | Prediction | Basis |
|---|---|---|
| P1 | Adam's tuned CE rate is 0.005–0.01 (60%); 3-seed mean end ÷ floor 1.36–1.42, worse than SOAP's 1.3419 (75%) | [W] AF1 at 0.003 with long line optima mid-run, so the tuned rate is above 0.003; the shared harness. The theory does not decide multi-step training (§8) |
| P2 | Adam's tuned MSE rate is 0.003–0.01 (55%); mean 11–16. Abrupt failure above some rate: yes, a sharp rise within one or two grid steps above the tuned rate (60%) | [W] F1c's MSE instability for SOAP; Adam's per-coordinate normalisation behaves similarly |
| P3 | Equal flops ($K_A\approx827$ against 600): on CE, SOAP better by 0.01–0.05 in end ÷ floor at 2 SE (65%); on MSE, not decided at 2 SE (60%) | [W] |
| P4 | Per phase at the tuned rates (both optimizers, both losses unless stated). **Early 5–85:** median `s_line` 1–3, mean `frac` 0.6–0.95. **Mid 105–485:** median `s_line` 0.6–1.4, mean `frac` 0.8–0.95; tuned rates sit near or past the one-step line optimum mid-run (60%). **Tail 505–585:** median `s_line` 2–8, rising toward the end; mean `frac` 0.3–0.8, as F1 predicts from the schedule. MSE early SOAP `frac` lowest of the four (55%, with E5). The quadratic relation $\text{frac}\approx(2x-1)/x^2$ holds within 0.1 at 70% or more of mid-run checkpoints | [T] F1 exact scaling: AF1's 0.745–2.32 at 0.003, rescaled by $0.003/\eta_{\rm tuned}$, gives about 0.3–1.4 mid-run; [T] quadratic line model (O4); [F] AF1, F3 |
| P5 | `s_line` inside the guaranteed segment ($s_{\rm line}\,m(d)<1$) at steps 105, 305 and 505 (75% each); at step 25, 50%. The answer is the same at any rate at that state ($s_{\rm line}m$ is invariant) | [T] invariance (F1); [F] reduced 1b P2: $1/m(d_{\rm SOAP})\approx2.34$ at CE θ_150, against mid-run `s_line` near 1 |
| P6 | (2b) O4's $\eta^*$ within 20% of `s_line` at 60% or more of the mid-run gap checkpoints, so the lowest $k$ is 1 there (65%). Where $s_{\rm line}>2$ (early, tail), the lowest $k$ is 2–3 (60%); not reached by $k=8$ at 10% or fewer of checkpoints | [F] F6: the order-1 GN quadratic is within 7% at SOAP-size steps, 2× off for large ones; [T] O5 on CE (Question 1), $s_{\rm line}m<1$ (P5) so the series converges on the segment |
| Decision | The frac ≥ 0.9 criterion is **not** met in every phase (85%), because of the tail (n3). Mid-run alone it is met for SOAP on CE (55%) | [T] F1 and the schedule |

A miss is diagnosed under R-H2b (estimator or stand-in, object, bug) before any theory gap is named. Per charter §6, the main agent first asks whether the miss changes the next decision.
