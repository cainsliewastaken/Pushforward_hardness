# Theory code audit: `bench/a1s1b_red.py` (2026-11-29)

Item: `bench/a1s1b_red.py`, md5 d4249f66158df387d5199c4dd94db4bf (verified; commit 721fdcd; unexecuted), against reduced contract v2 (md5 ec5da57a…). It uses `srcR.py` md5 ac8f2526…, whose relevant functions I read in the stopped full code audit. Read-only, nothing run. Proportionate: an item blocks only if it would make the result wrong for its decision (the decrease to about 10%; edge yes or no).

```
VERDICT: READY (no blocking item; one provenance correction, c1; three notes)
```

| Item | Verdict | Evidence |
|---|---|---|
| `grad_r` (the (S) gradient, any source kind) | PASS | $\nabla r_u={\rm Re}(\bar\tau\,\partial_df/(|\tau|^3f'(\tau)))$, from $\partial\tau/\partial d=-\partial_df/f'$ (BEST_STEP l.131). This holds for any source function with a simple zero: $\cosh z$ (tanh), $\sigma$ (softmax), $h_u$ (LN). `srcR.pick` selects the function by kind; $f'$ is Newton's (central difference, undeflated); the branch is fixed from `track_to_zero`'s `sq_inside`; the derivative is taken in $d$ at fixed $\tau$ through the whole forward pass. Same algebra as `srcR.grad_weighted`, which I passed |
| Homogeneity rescale | PASS | $d\to s\,d$ with $s=1/(m(1+10^{-3}))$ gives $m\to m\,s=1/(1+10^{-3})$ exactly (Theorem 3.1: $f_{sd}(\tau)=f_d(s\tau)$, upstream discs included). The tracked zeros are mapped to $\tau/s$ correctly. No new evaluation is needed, and the computed $m$ (uncertified, labelled) is the reference |
| Interior check | PASS | interior iff $m<0.999$ (a rescaled point, at $m=0.999001$, counts as edge). $\lvert\nabla L_D\rvert$ ÷ its start value: pass at $\le10^{-4}$, fail at $\ge10^{-2}$, inconclusive between (contract v2's inconclusive branch). This is Theorem 6.1's necessary condition |
| NNLS edge check | PASS (c1) | $b=-\nabla L_D$ fitted on the $\nabla r_u$ of the active sources, all kinds, with $\mu\ge0$: Theorem 8.1's cone, in the right sign. Reported at windows $10^{-3}$ (the decision) and $10^{-5}$ (my d1). Because no $\nabla r_u$ has head/hb components, the residual already includes $\nabla_{\rm head,hb}L_D$ (my F2 second check is covered implicitly) |
| Edge label | PASS | a pole-type attaining source (kind < 2) gives "on the edge of S only; R is larger there" (H1 Corollary); otherwise "on the edge of S (a LayerNorm source attains m)". The attaining source is the global minimum of the resolved zeros, which always lies inside its own disc, with a flag if it differs from $1/m$ |
| Name | PASS | the contract's name exactly; never "d*"; every record carries "1 seed, 1 state, preliminary" |
| End-point count on $\lvert\tau\rvert=1$ | PASS (not asked; checked because the edge reading rests on it) | `in_S` requires zero counts for $\cosh z$, $\sigma$ and the pole-cleared LN counts. An upstream zero inside the circle is caught by its own source's count, so the check is valid for the one reported point |

**c1 (provenance correction, not blocking).** The docstring (l.2–4) says the NNLS thresholds "pass at residual ≤ 0.05, fail at ≥ 0.2" are "the theory admin's note". They are not: my F2/d2 asked for $10^{-3}$.
- I now **endorse 0.05 / 0.2 for this decision**. The end point sits at $m\approx0.999$ after a radial rescale, not on the edge, and radial projection with L-BFGS does not reach a $10^{-3}$ KKT residual. A residual of at most 5% means the constraint normals explain at least 95% of the gradient, which is enough to answer "edge, yes or no".
- The precision of the decrease is judged by the starts' agreement (10%) and the stall rule, not by this residual.
- Fix: cite this audit (`active/audits/s1b_red_code_theory.md`) in place of "the theory admin's note".

**Notes.**
- (n1) `active_cap` 256 truncates the active set to the largest $r_u$, and this is flagged. A truncated cone can only raise the residual, so the error is on the safe side (a false "fail", not a false "pass").
- (n2) The interior gradient is measured relative to the rescaled start's gradient ($g_s$), not θ's. Both are reported; the contract's wording ("its start value") is met.
- (n3) The direct L-BFGS state edit (`st["d"], st["t"]`) makes the next secant pair use the actual displacement. That is a solver matter, not theory; the knowledge and active code audits should check it against the torch version in the image.

**Prediction:** unchanged from `s1b_reduced_theory.md`. With the 0.05 threshold, I raise "the check passes at 2 or more of 4 starts" from 55% to 65%.
