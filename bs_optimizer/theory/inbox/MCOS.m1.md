# MCOS.m1: why the noise share of the error of SOAP's first moment rises along the CE trajectory

Drafted by the theory expert's dispatcher fork (job 20261214-054952_MCOS.m1_draft_1e9f, HEAD c9fce5ba). Opened by the miss `rhoE_585` (`bs_optimizer/records/scores/mcos_ce.json`). Derived from saved output: no run, no code. Unaudited. Revised by job 20261214-060837_MCOS.m1_revise_b8c9 (findings closed.1, knowledge.1, active.1–3).

RULINGS (BEST_STEP, verbatim, the one this task touches):
- "Anything about more than one step or about the final loss." (§8, not proved)

Labels: 1 seed (5), CE, published SOAP's trajectory (rate 0.025, decay $1-(k-1)/600$), 6 states, single problem, preliminary. Published SOAP is where the states come from; it is not a bar. Nothing here is about the cap, R or a step.

## Decision (R-H00)
Next decision: whether a second measurement (the change of the gradient age by age over the memory window) is run now, before any memory design takes a rule from this rise.
Precision: which of two parts carries most of the fall of $E/\sigma^2$ (the size of the current gradient against the noise, or the relative size of the lag), to a factor 2; and yes or no, does a signed contract read the age-by-age size.
Effort: small (arithmetic on one saved file; no run).
Result: **not run.** MCOS's reading was "not ordered", so no new contract follows from it, and no signed design takes a decay, a gain or a transport order from this rise.

## Needed? (R-H0a–c)
R-H0a theory: partly. Theorem 3.2 gives the transport term's form at one step (bs_optimizer/theory/THEORY.md:248); it gives no size at a state, and nothing is proved about the history of the gradient (bs_optimizer/theory/THEORY.md:900).
R-H0b knowledge: partly. The record of this run is bs_optimizer/knowledge/facts/DF81.md: it holds $S$, $c$, $\sigma^2$, $E/\sigma^2$, $\rho_Q$ (bs_optimizer/knowledge/facts/DF81.md:13), the derived $c/S$ (bs_optimizer/knowledge/facts/DF81.md:29), the reading that $m$ lacks the current gradient (bs_optimizer/knowledge/facts/DF81.md:34) and this question, why the noise share rises, as open (bs_optimizer/knowledge/facts/DF81.md:37), also REQUESTED R20 (bs_optimizer/knowledge/SUMMARY.md:123). Also recorded: the small cosine of the first moment with the gradient (bs_optimizer/knowledge/facts/F22.md:9) and the carried memory at θ_150 pointing against the gradient (bs_optimizer/knowledge/facts/DF21.md:5). New here: the identity $E=Q+(1-a)^2S$, the factoring of the lag's fall into $S/\sigma^2$ and $(1-a)^2$, and the lag set beside the rate factor. R20's other two questions (why $m$ holds so little of the gradient; F4) are not answered.
R-H0c closed: not tried. MCOS is the first measurement of this split.

## The identity used
At state $k$: $m$ is the bias-corrected first moment, $\bar g(\theta)$ the true mean loss gradient at $\theta$ (in this note only; not THEORY §0's conditional-mean gradient), $w_i$ the memory's weights, and $\ell=\sum_iw_i\bar g(\theta_i)-\bar g(\theta_k)$ the lag. By the fundamental theorem of calculus on the true mean loss $L$, with $d_j=\theta_{j+1}-\theta_j$ and $H$ the Hessian of $L$: $\bar g(\theta_i)-\bar g(\theta_k)=-\sum_{j=i}^{k-1}\int_0^1H(\theta_j+\tau d_j)\,d\tau\,d_j$ **[exact; $L$ twice continuously differentiable on each segment]**. So **$\ell$ is the change of the true gradient along the steps taken, weighted by the memory** (no series is cut). Theorem 3.2's transport term is the prior's counterpart (the change of the gradient of the prior's loss, whose residual is the posterior mean, which also moves by learning); $\ell$ is not a sum of those terms.

With the run's estimators $S$ (of $|\bar g|^2$), $c$ (of $m\cdot\bar g$), $E=|m|^2-2c+S$, $Q=|m|^2-c^2/S$ and $a=c/S$:
$$E=Q+(1-a)^2S\qquad\text{[exact, algebra; }S>0\text{]}.$$
$Q$ is the energy of $m$ off $\bar g$ and $(1-a)^2S$ the lag along $\bar g$. With $V=S_2\sigma^2$, $S_2=1/19$, and $q=Q/V$:
$$\rho_E=\frac VE=\frac{V}{qV+(1-a)^2S},\qquad \frac E{\sigma^2}=qS_2+(1-a)^2\frac{S}{\sigma^2}.$$

## The numbers (Euclidean; from `results.json`, md5 cf4f5dce)
$\varphi=1-(k-1)/600$ is the rate factor. $a_{\rm past}=(a-0.1)/0.9$ is the past gradients' share: the current batch has weight 0.1 in $m$. The SE of $a$ is from the SEs of $c$ and $S$ in quadrature, their covariance not carried.

| k | φ | q = Q/V | S/σ² | a (SE) | a_past | (1−a)² | lag/σ² | E/σ² | ρ_E |
|---|---|---|---|---|---|---|---|---|---|
| 105 | 0.827 | 1.04 | 0.228 | 0.020 (0.002) | −0.09 | 0.960 | 0.219 | 0.274 | 0.19 |
| 150 | 0.752 | 0.98 | 0.182 | 0.030 (0.004) | −0.08 | 0.941 | 0.171 | 0.223 | 0.24 |
| 305 | 0.493 | 0.98 | 0.097 | 0.019 (0.006) | −0.09 | 0.962 | 0.094 | 0.145 | 0.36 |
| 500 | 0.168 | 1.02 | 0.040 | 0.125 (0.014) | 0.03 | 0.766 | 0.031 | 0.084 | 0.63 |
| 545 | 0.093 | 1.04 | 0.032 | 0.240 (0.027) | 0.16 | 0.577 | 0.019 | 0.073 | 0.72 |
| 585 | 0.027 | 1.00 | 0.0138 | 0.484 (0.059) | 0.43 | 0.266 | 0.0037 | 0.056 | 0.93 |

## Answer
1. **The rise is the fall of the lag against the batch noise.** $q$ stays at 0.98–1.04 and $V/\sigma^2$ is fixed, so the noise part of $E/\sigma^2$ does not move. The lag part falls 60 times from $k=105$ to 585.
2. **Most of that fall is the current gradient getting small against the noise.** Of the factor 60, $S/\sigma^2=|\bar g|^2/\sigma^2$ gives 16.5 and $(1-a)^2$ gives 3.6. From 105 to 305 it is all $S/\sigma^2$ (2.3 times; $(1-a)^2$ unchanged). $\sigma^2$ itself is nearly flat (0.115–0.123), so it is $|\bar g|^2$ that falls.
3. **Whether the lag goes with the rate is not decided.** The lag along $\bar g$ is $(1-a)|\bar g|$: 0.160, 0.140, 0.104, 0.061, 0.048, 0.021; divided by $\varphi$: 0.19, 0.19, 0.21, 0.36, 0.51, 0.79. At $k=105$–305 $(1-a)$ is 0.97–0.98, the past gradients' share is $a_{\rm past}\approx-0.09$, and the lag is as large as the gradient: it tracks the gradient and, over the same states, the rate ($|\ell|/\varphi$ nearly constant while $\varphi$ falls from 0.83 to 0.49), so the two readings are not separated there. At $k=500$–585 the part along $\bar g$ falls more slowly than the rate, but the lag is weakly resolved there (off $\bar g$: under about half of the part along it at 500 and 545, not bounded at 585; $S$ has no recorded SE). 1 seed, one schedule.
4. **A second, late part.** From $k=500$ the past share turns positive (0.03, 0.16, 0.43), which shrinks the lag along $\bar g$ beyond what the gradient's fall does. That smaller steps at a decayed rate change the gradient less over the window is a **[reading, not proved]** that fits this sign; no saved number tests it.
5. **The step's metric gives the same split.** $S/\sigma^2$ falls 19 times (0.461 to 0.024) and $(1-a)^2$ 2.4 times (0.955 to 0.394). There $q$ is 0.77–0.96, and the metric itself changes with the state, so the sizes are read within a state only.
6. **The note at MCOS's scoring** (bs_optimizer/knowledge/facts/DF81.md:37: the transport term is proportional to the past steps, which the decay shrinks) is neither supported nor rejected by these numbers. The change of the gradient is a path-averaged Hessian times a step (above), so its size depends on both, and this file does not separate them.

## Truncations and limits
- $V$ takes $\sigma^2$ at $\theta_k$ for all past states and treats the batch noises as uncorrelated with later states **[truncation]**.
- $q\approx1$ says no lag off $\bar g$ is resolved. One realisation of $m$'s noise scatters about $V$ by roughly $\sqrt{2/r_{\rm eff}}\approx0.15$ ($r_{\rm eff}\approx88$) **[reading]**; on that scale a lag off $\bar g$ is under about a twentieth of the lag along it at 105–305, under about a half at 500 and 545, and not bounded at 585.
- $(1-a)\approx1$ says the past gradients' weighted mean is near zero along $\bar g$. It does not say which ages cancel.
- 1 seed, one optimizer's trajectory, one problem.

## What stays open, and what a measurement would need
**[open]**: why $|\bar g|^2/\sigma^2$ falls along the trajectory (nothing is proved about training, BS §8); whether the lag's size is set by the step length; why the past gradients cancel up to $k=305$ and why they stop doing so late.

To answer the last two: replay the same run (deterministic, pinned to F1c as in MCOS) and, at each of the six states, take the mean gradient on D and F at the states $j$ calls back (for example $j$ = 1, 2, 3, 5, 10, 20), with the step taken at each. That gives the gradient's change age by age, whether it alternates from step to step or drifts, and whether it scales with the step length. It needs a new script and a code audit; at MCOS's rate it is about a minute of login-node GPU. It is not run now.

Revive: (T1) a signed design contract sets a memory decay, a gain or a transport order from the rate schedule or from this rise; or (T2) D6 reads its outcome (A) and the transport design that follows needs the size by age.

## Merge text for THEORY.md (after Theorem 3.2's bullets, when this note is signed)
- Task MCOS.m1 (signed derivation `theory/inbox/MCOS.m1.md`; decided from saved output, no run): with $a=c/S$, the estimated memory error splits exactly as $E=Q+(1-a)^2S$, the second term the lag along $\bar g$ (the change of the true gradient over the steps in the memory window; Theorem 3.2's term is the prior's counterpart). On published SOAP's CE states (1 seed, one schedule, preliminary; knowledge DF81) the noise share rises because this lag falls against the batch noise, mostly with $|\bar g|^2$. Whether the lag goes with the rate is not decided: at $k=105$–305 it tracks both the gradient and the rate; at $k\ge500$ its part along $\bar g$ falls more slowly than the rate, where the lag is weakly resolved. Why the gradient falls and why past gradients cancel stay **[open]**.

## Done means
This note is signed; MCOS.m1 closes as decided from the saved output. No prediction is owed (no run).

## Lookups
Theory relied on: Theorem 3.2 (counterpart only); Theorem 3.3 (reading minus truth); Proposition 5.3 (metric). Facts: DF81 (the record of this run; 1 seed, preliminary), F22, DF21 (preliminary). Output read: `$SCRATCH/hn_logs/bso_MCOS/ce/results.json`, `$SCRATCH/hn_logs/node/mcos_ce.log`. Run's code (DF81): `bench/mcos.py`, HEAD start c46dfa9c, end b61b151a. Code read: `bench/mcos.py`. Movement history: first task on this miss.
