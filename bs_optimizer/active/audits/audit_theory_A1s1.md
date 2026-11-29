# Theory audit: A1 stage 1 contract v1 (2026-11-28)

Auditor: theory (charter §7). Item: `proj/A1_stage1_contract.md`. Read: CHARTER, AUDIT_RUBRIC, BEST_STEP (all), USER_RULES, knowledge/ (soap, adam), theory/ (README, TOOLS, DESIGN by search), active/ (all), STATUS.json, `tf_check.py`, `bench/series.py`, `bench/yardstick_seq.py`, `bench/soap_published.py` (refresh logic only). No runs, no edits outside this file.

```
VERDICT: BLOCK  (hard items failing: R-H1, R-H2, R-H11)
R-H1:  FAIL — edge solve as written cannot find the edge infimum, and its only check cannot detect that; candidates are labelled d* without a passing optimality check (findings 1, 2)
R-H2:  FAIL — R is checked on D only; the sufficiency test checks the loss but not R, although R shrinks as data are added (theory/DESIGN.md l.209); SOAP's own step is never put through the root test (findings 3, 4)
R-H3:  PASS — K_rt (16/24/32), beta and chain length stated as parameters; all-order loss correct (BEST_STEP §5). Improvement: carry the root-test error into the reported loss (finding 5)
R-H4:  N/A (not scored by this auditor; prerequisite 0b stated)
R-H5:  N/A (not scored by this auditor; the repeat statement vs F8 lbmin is present)
R-H6:  PASS — measurement contract, no design; tolerances 5%/10%/5%/eps_R are disclosed measurement tolerances owned by the owner (contract says so). Flag to owner to confirm them.
R-H7:  PASS — F2/F3/A2 are open, but stage 1 is a reference measurement that bears on explaining them (USER_RULES A16 allows readouts that settle explanations); no new method.
R-H8:  PASS with corrections — numeric predictions and a flop/wall estimate exist; the rho cost is underestimated ~8x and MALA is uncosted (finding 7). MALA must not run under this contract's approval.
R-H9:  N/A
R-H10: N/A (not scored by this auditor; runq.sh / check_repro.sh named; Slurm flagged as needing owner's yes)
R-H11: FAIL — results are at seed 5 only and nowhere labelled preliminary; the decision rule turns a one-seed outcome into "a knowledge fact" and a stage-3 explanation (finding 6)
R-H12: N/A (not scored by this auditor)
R-H13: N/A (not scored by this auditor)
R-S1:  PASS — "mode", "weight-basis mode", Gauss–Newton not called curvature.
R-S2:  FAIL (soft) — worker prediction 1 overstates what theory gives (finding 8).
R-S3:  PASS — one run at a time, one state set.
Required fixes (for BLOCK):
1. Edge solve: state that the edge objective is differentiated through the radius (grad of the active sources' r_u by condition (S), BEST_STEP Thm 8 / §6 formula, or a tangential finite difference of the root-test rho), not a radial projection of the plain loss gradient.
2. Edge check: replace "nu >= 0" as the "residual" by the full Theorem 8.1 residual: with A the sources whose rate is within the root-test tolerance of the max, fit grad L_D(theta') = -sum mu_u grad r_u with mu_u >= 0 (NNLS), report |residual|/|grad L_D| and nu = sum mu_u = -grad L_D . d (Thm 8.2), with a stated pass tolerance.
3. Naming: a candidate is called d* only if it passes its check (interior: Thm 6.1 gradient test; edge: fix 2). Otherwise it is "lowest found (stand-in)", in text and tables.
4. R and the data: report rho(d*) by the same root test on the independent 2048-sequence set, and at N=2048 on D; the sufficiency verdict includes "rho_fresh(d*) within the root-test tolerance of rho_D(d*)" (else N is doubled as for the loss tests).
5. SOAP's step: report rho(d_SOAP) by the root test on D at every state, and add a third branch to the decision rule: "SOAP's step lies outside R (rho < 1), so its decrease is not bounded by d*'s; not evidence about the solver or about R".
6. Label every stage-1 number "1 seed (5), preliminary" and state that no stage-3 explanation or knowledge entry is built on it before seeds 6 and 7 (or state that it will be submitted as a preliminary fact only).
7. One-line correction: rho is homogeneous of degree -1 (rho(sd)=rho(d)/s), since r_u is degree 1 (Thm 3.1); the retraction formula is right for exact rho, approximate for the envelope estimate (recompute rho after retracting).
```

## Findings

**1. The radial retraction finds the wrong edge point unless the radius is differentiated (R-H1).** The contract minimises "along the radial retraction $d\mapsto d\min(1,(1-\varepsilon_R)\rho(d))$". If this is done as gradient steps on $L_D$ followed by retraction (the natural reading; no gradient of $\rho$ is mentioned, and $\rho$ comes from a non-differentiable envelope fit), a fixed point satisfies $d=c(d-s g)$ with $c<1$, i.e. $g\parallel -d$. Theorem 8.1 requires $g=-\sum_u\mu_u\nabla r_u$. Since $\nabla r_u\cdot d=1$ (Euler, Thm 8 proof) but $\nabla r_u\not\parallel d$ in general (one tanh layer: $\nabla r_j=\sigma_j(0,c_j)$), the two coincide only by accident. If instead $f(d)=L_D(\theta+\mathrm{retract}(d))$ is minimised with the chain rule through $\rho$, the stationary points are the KKT points (the map is constant on rays, so $\nabla f=0$ iff $g$ is normal to the edge). The contract must say which, and the second requires $\nabla r_u$ of the active sources, which BEST_STEP gives under (S) and §9 verified on the transformer to $10^{-9}$.

**2. The stated edge check cannot catch finding 1 (R-H1).** $\nu=-\nabla L_D(\theta')\cdot\bar d\ge0$ is Theorem 8.2: the sum of the multipliers, an output that is *necessary*. A radial-projection fixed point has $g=-\kappa d$, so $\nu=\kappa|d|^2>0$: it passes. Only the tangential part of Theorem 8.1 (fix 2) tests stationarity. With ~$10^7$ sources (1024×32 positions × {192 tanh units ×2 blocks, 5 LayerNorms, 2 softmax rows}) several are likely active together, hence NNLS on the active set. MF holds automatically (homogeneity), so KKT is necessary and the residual is a valid test. Without it the lowest edge candidate is a stand-in labelled d* (the calibration failure type of R-H1).

**3. D's R overstates the data's R, and the sufficiency test ignores it (R-H2).** $\max_ur_u$ is a max over sources at every data point (Thm 3), so adding points can only raise it; `theory/DESIGN.md` l.209 states exactly this for the batch. An edge-active $d^*$ placed at $\hat\rho_D=1/(1-10^{-3})$ will very likely have $\rho<1$ on the 2048 fresh sequences, i.e. lie outside R of "the data" that D stands for (charter §2). The 5%/10% loss criteria use the real network on fresh data, which is defined everywhere, so they do not see this. Fix 4.

**4. SOAP's step is compared with d* without its own root test (R-H2).** F2/F8: at MSE 50 SOAP's step is ~26× past the *estimated* edge and still lowers the loss. If its root-test $\rho<1$, SOAP can beat $d^*$ (which is confined to R) with no solver failure and without being "near the best step". The decision rule offers only those two readings; a third outcome would be misread, possibly as a statement about R (charter §5.2). Fix 5.

**5. The root-test error is 50× the edge margin (improvement, R-H3).** The estimate is accepted at a 5% change from K=24 to 32; the edge margin is $10^{-3}$. To first order the loss error from a radius error $\delta$ is $\nu\delta$ (along the ray $dL/ds=-\nu$ at $s=1$). LayerNorm-variance zeros are branch points of $\mathrm{var}^{-1/2}$, with coefficients $\sim k^{-1/2}\rho^{-k}$ (classical transfer theorem, quoted, not BEST_STEP); the envelope slope over $[K/2,K]$ then overestimates $\rho$ by about $1/(2k)$, i.e. 1.5–3% at k=16–32, outside R. Poles (tanh, softmax denominators) have no such bias. Report $L_D$ at the K=24 and K=32 edges and which source is active (`series.py` LAST["rates"] gives the linearised ones; per-source root test as in `tf_check.test_region`).

**6. One seed, unlabelled (R-H11).** "Seed 5 first", and the decision rule's "a knowledge fact of its own, and stage 3 would explain it" builds on one seed (USER_RULES D2). Fix 6.

**7. Cost (R-H8, corrections).** Cauchy products in `series.py` are $O(K^2)$: at K=32 one product is ~(K+1)(K+2)/2 ≈ 560 multiplies, so a $\rho$ evaluation on 1024 sequences is ~500 forward-equivalents, not 64. A forward on D is ~4.4e9 flops (67 584 matmul weights × 2 × 32 positions × 1024), so one $\rho$ ≈ 2.5e12 flops in float64; 50 evaluations ≈ 1.2e14. L-BFGS: 4 × 200 × ~1.5 evaluations × 1.3e10 ≈ 1.6e13. With the N=2048 rerun: ~4e14 per state, ~3e15 for 8 states, consistent with the contract's order of magnitude. Wall time: Python-loop Cauchy products on ~6e6-element float64 tensors, ~30 s per $\rho$, so ~25 min of edge solve per state at N=1024 and ~1 h with the rerun and gradients through $\rho$: 8 states ≈ 8–12 h. MALA as in `tf_check.mala` needs one root test per proposal: 1e4 proposals ≈ 2.5e16 flops, about 10× everything else. It needs its own costed contract and audit.

**8. Worker prediction 1 (R-S2).** Including lbmin in the feasible set bounds $L_D(\theta+d^*)\le L_D(\theta+d_{\rm lbmin})$ *on D only*, and only if lbmin passes the root test (F2's `edge_rt` < `edge_lin` is two batch points at order 8, an estimate, not an inclusion). Nothing bounds the fresh-set decrease. A converged solve on D fits D's noise more than lbmin's inner Adam solve did, so on fresh data it can do worse.

## Other improvements (non-blocking)

- **States vs refresh.** 50/150/300/500 are multiples of 10. Published SOAP refreshes when `state["step"] % 10 == 0` (soap_published.py l.302) and skips its first call. Whether these states are refresh steps depends on the harness's off-by-one. "None on a refresh step" is asserted, not shown: print `state["step"]` at each state.
- **Precision.** A relative gradient of $10^{-6}$ is unreachable in float32. State the dtype of the L-BFGS and edge solves (float64 as in `tf_check.minimise`), and the iteration cap.
- **Edge starts.** Run the edge solve from the retraction of each of the 4 starts and report the spread there too, not only the spread of the unconstrained L-BFGS.
- **CE existence.** With no penalty a best step may not exist (BEST_STEP §4, §8). `head`/`hb` feed no source, so R does not limit them. Report $|\delta\,\mathrm{head}|$ along the solve to detect run-off.
- **MALA criterion.** Theorem 5.3 needs (U), which is unproved (§8). There are smooth output-preserving directions (attention rotations, 2×(1128+1128)=4512 dims; LN-invariant shifts of emb/pos), so the mean of $d$ can sit inside a hull of tied or near-tied points with a higher loss. Use Theorem 5.2 ($\mathbb E_{\mu_\beta}J\to J^*$) and compare outputs $\hat Y$, not $d$. Give numeric $\beta$ values, chain lengths and a pass tolerance.
- **Homogeneity of the estimate.** The envelope-fit $\hat\rho$ is only approximately degree −1 (the window max reweights under scaling). After retracting, recompute $\hat\rho$ and iterate once.

## Theory auditor's prediction (before the run)

The basis is marked **[T]** for theory (BEST_STEP / theory/), **[F]** for knowledge facts (one seed, other rates, so indicative), and **[C]** for a classical estimate outside BEST_STEP.

1. **No interior candidate at any of the 8 states.** All 4 L-BFGS runs end at $\rho<1$, mostly $\rho\ll1$, and do not reach the $10^{-6}$ gradient test in 200 iterations. The edge is active at **all** states, both losses. *[T]*: an interior best step needs $K(\theta')g'=0$ (Thm 6.1), a stationary point of $L_D$ within one R-step. With $\Omega=0$, the residual in small-eigenvalue kernel modes pulls the step along low-$\lambda$ directions without bound until a source binds. *[F]*: loss is still 1.34× (CE) and ~10× (MSE) floor at step 600 (F1b), and SOAP's steps are short of their line optimum late on CE (F3: `s_line` up to 8 at ≥505). This contradicts the worker's "edge inactive at 300, 500". The worker's reason (F2, SOAP's step shrinking relative to the edge) concerns SOAP's step, not where $L_D$'s infimum over R lies. Confidence: high early, ~70% at step 500.
2. **$\nu>0$ at every state** *[T, Thm 8.3: edge active and $\nabla L\ne0$]*. $\nu/\Delta L_D(d^*)$ is 0.8–1.0 at CE 50, MSE 50 and MSE 150, and 0.4–0.9 at the later states. *[Truncation: quadratic loss along the ray, where $\nu/\Delta=2(s_m-1)/(2s_m-1)$ with $s_m$ the unconstrained ray optimum. F6 shows this is adequate at SOAP-sized steps and off by up to 2× for large steps.]*
3. **Root-test stability.** The K 24→32 change is <5% at most states (the estimate is accepted). Where a LayerNorm variance sets the radius, $\hat\rho$ is biased 1.5–3% high *[C, transfer theorem]*. Which source binds is not predicted (no fact).
4. **$\rho(d^*)$ on the fresh 2048 set is below 1 at every edge-active state, in the range 0.85–0.98** *[T for the sign: max over more sources; magnitude is an extreme-value guess, no basis in theory]*. So the R part of the sufficiency test (fix 4), once added, fails at N=1024 and probably at 2048.
5. **$1/\rho$ of SOAP's own step by the root test on D** *[F, F2 scaled by the rate ratio 1.25 (CE) / 1.5 (MSE), with root-test/linearised ≈0.8 (F2) and the D-vs-batch max ≈1.1–1.3]*:

   | State | 50 | 150 | 300 | 500 |
   |---|---|---|---|---|
   | CE | 0.7–1.3 | 0.25–0.4 | 0.12–0.2 | 0.05–0.1 |
   | MSE | 15–30 (far outside R) | 0.8–1.6 | 0.1–0.2 | 0.04–0.08 |

   Rows: loss; columns: SOAP step index; each cell: $1/\rho(d_{\rm SOAP})$ (above 1 means outside R; lower is further inside).
6. **One-step decrease of $d^*$ ÷ SOAP's decrease, on the fresh set** *[F, F8 lbmin at rates 0.02/0.01 as the anchor; on D $d^*\ge$ lbmin by T (feasible-set inclusion, if lbmin passes the root test); on fresh data reduced by over-fitting, C]*:

   | State | 50 | 150 | 300 | 500 |
   |---|---|---|---|---|
   | CE | 8–20 | 80–200 | 25–80 | 25–100 |
   | MSE | 0.1–0.5 (below 1) | 1–4 | undefined or unstable (SOAP's decrease ≈0 or negative, F8) | 30–80 |

   Each cell is one ratio; above 1 means $d^*$ beats SOAP's step. **At MSE 50, $d^*$ does not beat SOAP**, because SOAP's step lies outside R (row 5). That is decision-rule branch 3 (fix 5), not solver failure. On D the ratios are 1.0–1.5× lbmin's F8 values: the root-test edge is at most ~10% beyond the linearised one along lbmin, and the solve is converged.
7. **Sufficiency at N=1024.**
   - **MSE passes at all states.** *[C]*: the optimism of a fit with df ≤ P=82 144 on 8.4e6 outputs with noise variance 0.01 is ≤ 256·0.01·df/8.4e6 ≈ 3e-7·df ≤ 0.025 per position. That is a few % of the predicted decreases.
   - **CE fails the 10% test at steps 300 and 500 and passes or is borderline at 50 and 150.** *[C]*: optimism ≈ df/(2·32 768) nats, 0.01–0.1 for df 1e3–1e4. Against the decreases *[F: SOAP ≈5e-3 at step 105 (F6) → d* ≈0.5 nats at 150, ≈0.05 at 500]*, that is 2–20% at step 150 and 20–200% at step 500.
   - This is the reverse of the worker's pattern (pass late, maybe fail at 50).
   - The 5% N=1024 vs 2048 decrease test is borderline (2–10% differences) at edge-active states. Two effects pull against each other: R shrinks with N, so the edge decrease falls, and over-fitting falls.
8. **Spread over starts.** If the edge solve uses the gradient through $\rho$ (fix 1), the $L_D$ spread across the 4 starts is ≤10% of the decrease. With plain radial projection it is ≥20%, and fix 2's residual is O(1) (relative). *[T, finding 1]*
9. **MALA (if run later).** At the largest feasible $\beta$, $\mathbb E[J]-J(d^*)\approx P_{\rm eff}/(2\beta)$, as `tf_check` prints. The mean of $d$ does not match $d^*$ within the solve's spread, because of spread along the ~4.5e3 rotation directions. $\mathbb E[J]$ approaches $J(d^*)$ from above and does not reveal a lower region, provided fixes 1–2 hold. *[T, Thm 5.2; magnitude from the Laplace estimate]*

After the run, the auditor records which of 1–9 held. Any miss becomes an `active/` task "why the theory missed". In particular, a miss on 1 (interior optimum) or on 7 (CE sufficiency) would change how the step-1 reference is read.
