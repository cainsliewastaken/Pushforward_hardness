# Theory check before the real run: a1s1b_red.py v3, stage 1b reduced v3, stage 2 v3 (2026-11-29)

Files (md5 verified): `a1s1b_red.py` cb81eb88afce89cdb856e3b6604e3f52; `2026-11-29_1900_main_A1-stage1b-reduced-contract-v3.md` f69c1ec1949d7ad6001dff4d1caeb80c; `2026-11-29_1900_main_A1-stage2-ladder-contract-v3.md` ba2bb1a613134794a42394200c18c8f7. Rules as rewritten 2026-11-29: charter §2, R-H2a (the simplest method that meets the decision's precision; the root test is the default for R). Read-only. Audited proportionately: an item blocks only if it would make the result wrong for its decision (the decrease to about 10%; edge yes or no).

```
Stage 1b v3 + a1s1b_red.py: PASS (no blocking item; two notes). Stage 2 v3: FIX (one item, S2: its interior threshold must be 0.97, as in 1b).
```

## 1. Edge threshold m ≥ 0.97: PASS
- The true R is exactly homogeneous (Theorem 3.1). The root-test estimate is not: $n_k(sd)=s^kn_k(d)$ exactly, but the 8-wide envelope maximum and the fit do not commute with $s^k$. So a rescale aimed at $m=0.999$ landing at 0.98–0.997 is expected, and counting $m\ge0.97$ as "edge" is consistent with the estimate's own error (2–9%).
- It cannot produce a false "edge binds". A truly interior minimiser with $m\in[0.97,1)$ has $\nabla L_D\approx0$, so the line check returns "inconclusive" or "fail", never "pass".
- Note n1: the `a1s1b_red.py` docstring (l.12) still says "interior (m < 0.999)", while `TOL["interior_m"]` is 0.97. The code is right; fix the docstring.

## 2. Line check at the edge, cos(∇L_D, d) ≤ −1e-3: PASS for the decision (not KKT, correctly labelled)
- $\nabla L_D\cdot d<0$ at the end point means the loss still falls outward along the ray, so the estimated edge binds on that line. That answers "edge, yes or no".
- It is not Theorem 8's condition: the tangential gradient may be large, i.e. the solve may not have converged along the edge. For the other half of the decision (the decrease to 10%), the protection is the four starts agreeing to 10% (the stop rule), not this check.
- Note n2: with the tangential $|\nabla L_D|$ already reported, add a reading rule. If tangential $|\nabla L_D|$ ÷ its start value exceeds 1e-2, the point is labelled "edge binds on the line; not converged along the edge". This is not a gate.

## 3. Labels: PASS, with one precision (n3)
- NAME, EDGE_LABEL and the stage-2 name all say "root-test estimate of R at order 32, error 2–9%", "stand-in" and "1 seed, 1 state, preliminary", and never "d*". Correct under the rewritten R-H2.
- n3: the direction of the error is known. Near the edge ($m\approx1$, decaying coefficients) the envelope bias makes $\hat\rho_{32}$ **overstate** the radius: by about 3% at a −1/2 branch point and about 10% at a +1/2-type point (Lemma E0, A1-T-asym v2 §1). So $\{\hat\rho_{32}>1\}$ likely reaches a few percent past R at the edge. Add "(likely past R by up to about 3–10% in step size at the edge)" to the edge label.
- This does not change the decision: the effect on the decrease is of order $|\nabla L_D\cdot d|$ times 3–10% of the step, i.e. a few percent of the decrease, within the 10%.
- On the plus side, the root test reads the outputs' actual singularities, so the removable tanh and softmax poles that made Theorem 3's $m$ only a lower bound (H1 Corollary) do not shrink this region.

## 4. Stage 2 v3: FIX (S2)
- **S2 (required):** l.26 says "Interior ($m<0.999$)". With rescales landing at 0.98–0.997, edge points would be read as interior and get the gradient test, which fails at an edge point. That is a wrong edge/interior verdict, which bears on the ladder's reading. Use $m<0.97$, as stage 1b v3 and the code do.
- Everything else for my items is unchanged and passes: $\Phi_n$; the series gate at $m(s\,d)\approx0.5$, re-measured because homogeneity is approximate, with rate ≤ 0.6 and ${\rm err}_{12}\le2.4\times10^{-3}{\rm err}_0$; the line check; the labels.

## Predictions for stage 1b v3, restated for this region (written before the run; 1 seed, 1 state, preliminary)
The region is now about R itself (slightly beyond it at the edge, n3), not the smaller $S$ of Theorem 3's $m$.

| Quantity | Prediction | Basis |
|---|---|---|
| Edge, at the lowest point | yes, $m\ge0.97$ (95%) | [T] unchanged: Theorem 6.1 is not met inside; 1a's unconstrained descent |
| Line check | passes at 3 or more of 4 starts (75%) | [T] the loss still falls outward at an edge-limited point |
| Tangential $\lvert\nabla L_D\rvert$ ÷ start | above 1e-2 at 2 or more starts (60%) | [F] 1a: L-BFGS left the region in its first block; radial rescaling stalls tangential progress |
| Lowest $L_D$ | 2.77 (2.68–2.87), a decrease of 0.27 nats | [T] the region is slightly larger than my $\{m<1\}$ case (2.78), by n3 and because no removable poles shrink it |
| Decrease on F | 0.11 (0.06–0.16); F/D ratio 0.42 (0.30–0.55) | [F] F11/F12 |
| SOAP's decrease on F as a fraction of the lowest | about 0.3% (0.2–0.6%) | [F] F13 |
| Starts agree on $L_D$ to 10% of the decrease | 55% | [F] 1a spread; non-convex edge |
| $\hat\rho_{24}$ against $\hat\rho_{32}$ at the end points | $\hat\rho_{24}$ is 2–9% above $\hat\rho_{32}$ at 3 or more of 4 starts (70%) | [E] Lemma E0, decaying regime at $m\approx1$; [F] F10/F12 |

Stage 2's prediction rows stand as quoted in its v3. A miss is first answered with "does this change what we do next?" (charter §6), then diagnosed under R-H2b.
