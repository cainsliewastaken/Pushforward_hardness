# A1-T-asym: contract (worker submission, 2026-11-28 21:00, v2)

**Task:** `active/A1-T-asym.md` (theory gap M2 of `audits/a1s1a_theory_after.md`).
**Role:** worker (charter §7). This file is the contract only (charter §9, "Contract before work"). It contains no derivation results and no run. **No norm vector of the 1a pilot was seen or asked for.** The only pilot numbers used are those already in F10, F12, the theory admin's after-table and the v1 audits (the per-point top sources, the manifest's structure).
**Audit:** by all four admins before any step below starts. No step starts without PASS from all four.
**Supersedes:** v1 (`2026-11-28_2000_worker_A1-T-asym-contract.md`). v1 verdicts: theory BLOCK, knowledge BLOCK, closed PASS (`calib/asym_v1_*.md`).

## v2 changes (each fix, and where it is applied)

The rows are the audit items; the columns give the source and what changed where.

| Item | Source | Applied in |
|---|---|---|
| Fix 1: only last-block tanh poles give a clean pair; softmax and earlier-block poles give essential or accumulating singularities; $A\ne0$ is a generic hypothesis, not a consequence | theory, R-H6 | §2.2 L2 (restated, with the old argument dropped), the new L2′, the catalogue (row 2 split into 2a/2b, plus a row for $A=0$), T1 and T3 (not applicable where row 4 or 2b leads), §2.4 (coverage per class, with marks), §4 (cases per point) |
| Fix 2: the scale-by-2 rounding check is vacuous | theory, R-H3 | §5 check (ii): non-dyadic $s$ = 1.1 and 3, a prediction and a stated tolerance |
| Fix 3: "ρ̂<1 certifies outside R" holds only under an unverifiable convexity hypothesis | theory, R-H3, R-S2 | T2(c) (stated under the hypothesis H-lc, with the row-4 counter-case), C2 (now a consistency check only), §8 D1 and D2 |
| Fix A: provenance of the check run | knowledge, R-H12 | §3 "Protocol", §6 (`run_a1tasym_check.sh` outside the image), the pinned md5 of `results.json` (§3 C0) |
| Fix B: §5 follows `run_a1s1a.sh` (md5 68bfb046…) exactly; md5-check the `tensors/` inputs against the pilot manifest; an output manifest | knowledge, R-H12 | §5 "Provenance" (item list), §5 inputs |
| Fix C: D1's certificate holds only under H-lc beyond the measured orders | knowledge, R-S2 | §8 D1 and D2 |
| Closed NB1: OH6 wording | closed | Lookups ("covers part 1 of OH6's settle conditions only") |
| Closed NB2: label infeasibility "under H-lc" | closed | T2(c), C2, §8, §9 |
| Closed NB3: $K_{\rm rt}$ and δ hold at θ_150 only | closed (and knowledge impr. 3) | T3, §8 (D1, D2), §9 |
| Theory impr. 1: the α = 3/2 row (on the edge 1.159 / 1.098) | theory | §1 table; carried into δ (T3) |
| Theory impr. 2: the higher-order expectations become scored blind predictions | theory | §4, §5 "Scored blind predictions" (tolerance $\lvert\ln\text{error}\rvert\le1\%$) |
| Theory impr. 3: label C3 out-of-sample in $k$, with the ratios known | theory | §3 C3 |
| Theory impr. 4: what a flat pcg2 profile means | theory | §3 C2 |
| Theory impr. 5: the dtype question before §5; "8 root tests" against 7 points | theory | §5 "Before §5" (dtype); §5 points (7 points, 8 tests) |
| Theory: the Legendre log-convexity citation; the corollary that the inner induced zero is a Theorem 3 source | theory | L2, T2(d) |
| Knowledge impr. 1: cite `results.json` for the check-1 ratios | knowledge | §1 |
| Knowledge impr. 2: 11 norm vectors plus 1 full array; start_zero left out | knowledge | §3 "Protocol", C0 |
| Knowledge impr. 4: rename "F-est" | knowledge | now "Lemma E0" throughout |

---

## 0. Restatement (charter §6)

- **Goal (owner):** an optimizer derived from the theory's target $d^*$ (BEST_STEP Theorem 5: the lowest-loss step inside $R$, with $R$ the region where the expansion of the network in its weights converges). On the bench the reference is the full-data $d^*$ at a SOAP state, with $R$ checked by the root test along it (charter §2).
- **Reference used by this task:** the radius $\rho(u)$ of $\eta\mapsto\hat Y(\theta+\eta u)$, the read-out values (logits) on a fixed set, expanded in $\eta$. By BEST_STEP Theorem 1.1, $u\in R$ iff $\rho(u)>1$, or $\rho(u)=1$ and the series converges at $\eta=1$. By Theorem 5 (explicit $\mathcal D$) $\rho$ is read off the coefficients by Cauchy–Hadamard: $1/\rho=\limsup_k|c_k|^{1/k}$. **$R$ is the owner's definition and is not in question here. What is in question is the finite-order estimator $\hat\rho_K$ of $\rho$** [truncation: finite order $K_{\rm rt}$, a parameter].
- **The estimator** (`bench/rootR.py`, a port of `tf_check.py` `radius`): $n_k=\|c_k\|_2$ over all $N\times T\times V$ read-out entries, $k=0..K_{\rm rt}$; envelope $e_k=\max(n_{k-7},\dots,n_k)$ (window $W=8$); least-squares line through $(k,\log e_k)$ for $k\in[\lfloor(K_{\rm rt}+1)/2\rfloor,K_{\rm rt}]$; $\hat\rho=\exp(-\text{slope})$. For $K_{\rm rt}=24$ the fit uses $k=12..24$; for 32, $k=16..32$.
- **Stage (charter §3):** a theory task that blocks the A1 stage 1b contract (stage 1, the reference: the edge solves need $K_{\rm rt}$, the margin $\delta$ and an edge criterion). It is not itself a stage of §3 and builds no optimizer.
- **Scope (task file):** bench model, CE, published SOAP at rate 0.025, $\theta_{150}$, seed 5; the 1a points. Not in scope: the edge solves (1b), other states or seeds, MSE (A2 may reuse the result), the root-test-against-linearised ratio itself (A1-T-rootlin; see §2.3 for the overlap).

## 1. What is known, and a first finding from the estimator alone

**Measured (preliminary: 1 seed, 1 state; F10 and F12; the three check-1 ratios come from the pilot `results.json`, records `run_*_chk1`, and the after-table, not from a merged fact):** $\hat\rho_{32}/\hat\rho_{24}$ = 0.956 ($d_{\rm SOAP}$ on $D$, $\hat\rho_{24}$ = 2.560), 0.936 ($d_{\rm SOAP}$ on $F$, 2.618), 0.907 (`lbmin` start, 1.0125), 1.0006 (pcg2 start, 0.839), 0.970 / 0.983 / 0.963 (the check-1 points of the runs from 0, $d_{\rm SOAP}$, `lbmin`; $\hat\rho_{24}$ ≈ 0.207–0.210).

**Lemma E0 (exact arithmetic on the estimator's definition; no data; to be included, with proof, in the derivation).** The 1a prediction ("about 0.8%") applied the line fit to $n_k$ itself. The envelope changes that, and how depends on whether $n_k$ grows or decays:
- If $n_k$ decays monotonically ($\rho>1$), $e_k=n_{k-7}$: the fit at order 24 actually uses $n_5..n_{17}$, and at order 32 uses $n_9..n_{25}$. These are low, pre-asymptotic orders.
- If $n_k$ grows ($\rho<1$), $e_k=n_k$.

For the model sequence $n_k=k^{-\alpha}r^k$ (an isolated singularity whose prefactor exponent is $\alpha$), $\log\hat\rho_K=\log\rho+\alpha\,s_K$. Here $s_K$ is the least-squares slope of $\log j_k$ over the fit range, with $j_k=k-7$ for a decaying sequence and $j_k=k$ for a growing one:

The rows are the envelope regime and the type ($\alpha$ = 1/2: a −1/2 branch point; $\alpha$ = 3/2: a +1/2-type point, catalogue row 3). The columns give $s_K$, the predicted ratio $\hat\rho_{32}/\hat\rho_{24}$, and $\hat\rho_{24}$, $\hat\rho_{32}$ of a point exactly on the edge ($\rho=1$; at $\rho=1$ the sequence decays when $\alpha>0$, so only the decaying rows apply).

| Case | $s_{24}$ | $s_{32}$ | ratio 32/24 | $\hat\rho_{24}$, $\hat\rho_{32}$ at $\rho=1$ |
|---|---|---|---|---|
| growing, $e_k=n_k$, $\alpha=\tfrac12$ | 0.05707 | 0.04276 | 0.9929 | not applicable |
| growing, $\alpha=\tfrac32$ | 0.05707 | 0.04276 | 0.9788 | not applicable |
| decaying, $e_k=n_{k-7}$, $\alpha=\tfrac12$ | 0.09831 | 0.06210 | 0.9821 | 1.0504, 1.0315 |
| decaying, $\alpha=\tfrac32$ | 0.09831 | 0.06210 | 0.9472 | 1.1589, 1.0977 |

- The general ratio is $\exp(-0.01430\,\alpha)$ for a growing sequence and $\exp(-0.03621\,\alpha)$ for a decaying one.
- **What the measured ratios imply under this model:** $\alpha$ = 1.25 ($d_{\rm SOAP}$, $D$), 1.82 ($d_{\rm SOAP}$, $F$), 2.1 / 1.2 / 2.6 (check-1), −0.04 (pcg2). For `lbmin`, near $\rho=1$, the implied value is 2.7 if the sequence decays and 6.8 if it grows. The after-table's 1.2–7 assumed a growing sequence at every point.
- **Conclusion:** part of the 1a miss lies in the estimator's response, not the singularities. That part is a factor of 2.5 for $d_{\rm SOAP}$: the predicted drop is 1.8%, not 0.7%. Still, no single fixed type reproduces all seven ratios. The rest needs the derivation below.
- **Consequence for 1b, already from Lemma E0:** at an isolated −1/2 branch point exactly on the edge, $\hat\rho$ reads 1.050 at order 24 and 1.032 at order 32. So the 1a acceptance test "$\hat\rho\ge1$ at 24 and 32" accepts points up to about 3–5% beyond the edge in step size. At a +1/2-type point ($\alpha=\tfrac32$) it reads 1.159 and 1.098, so the test can accept points up to about 10–16% beyond the edge. Both numbers enter $\delta$ (T3).

## 2. The planned derivation

### 2.1 Setting and standing hypotheses
- **Model class (general, labelled):** pre-LayerNorm transformer blocks. Each block is LN → single-head causal softmax attention → residual add → LN → MLP with tanh → residual add, followed by a final LN and a linear read-out. Real weights $\theta$ and real direction $u$; LayerNorm with $\epsilon>0$ (here $10^{-6}$). Everything below holds for any width, depth, sequence length and vocabulary of this class. Where a statement uses the bench's numbers (D = 48, MLP width 192, T = 32, V = 256, 2 blocks), it is labelled **[bench]**.
- **Sources:** as BEST_STEP Theorem 3: tanh poles, softmax-denominator zeros and LayerNorm-variance zeros, one per operation per data point. I use Theorem 3.1 (homogeneity) and 3.2 (radius $\ge1/\max_ur_u$). I do **not** assume G′ (Theorem 3.3). Lemma L2 below shows G′ can fail for last-block tanh sources in this class.
- **The coefficients' norm aggregates independent functions.** Sequences do not interact in the forward pass, so $n_k^2=\sum_{s\le N}\sum_{t,v}c_{k,s,t,v}^2$ is a sum over $N$ sequences of the squared coefficient norms of separate real-analytic functions. Each sequence has its own singularities.

### 2.2 Statements to prove (with planned marks)

**L1 [exact] Conjugate symmetry; no real singularity.**
- Each read-out entry is real on the real segment. Its continuation has no real singularity: LN variances are $\ge\epsilon>0$ on reals, softmax denominators are $>0$, and tanh is entire on $\mathbb R$.
- So every singularity is non-real and comes with its conjugate, and $c_{k,i}=2\,\mathrm{Re}\sum_\sigma(\dots)$.
- For one conjugate pair $(\eta_\sigma,\bar\eta_\sigma)$ of type $\gamma$ with amplitudes $a_{i\sigma}$: $\sum_ic_{k,i}^2\propto k^{2\gamma-2}|\eta_\sigma|^{-2k}\,\big(S_\sigma+\mathrm{Re}(Q_\sigma e^{-2ik\theta_\sigma})\big)$, with $S_\sigma=\sum_i|a_{i\sigma}|^2$ and $Q_\sigma=\sum_ia_{i\sigma}^2$.
- The **coherence** $\kappa_\sigma=|Q_\sigma|/S_\sigma\in[0,1]$ sets the depth of an oscillation of period $\pi/\theta'_\sigma$ in $k$, where $\theta'_\sigma$ is the angle of $\eta_\sigma$ to the real axis, taken in $(0,\pi/2]$.
- At $\kappa=1$, $n_k$ has zeros ("dips").

**L2 [exact under the hypothesis H-A] A LayerNorm after a residual-stream pole: the local form.**
- **Setting.** Let the residual stream have a simple pole, $h(\eta)=h_{\rm reg}(\eta)+a/(\eta-\eta_0)$ with $a\in\mathbb C^{D}$. A tanh pole of an MLP and a softmax-denominator zero of attention both put such a pole into $h$.
  - For a tanh pole of unit $j$, $a=(W_2+\eta_0U_2)_{:,j}/z_j'(\eta_0)$. This is complex in general, since the step moves $W_2$ and $z_j'(\eta_0)$ is complex.
  - Let $\tilde a$ be $a$ centred over features, $\varepsilon=\eta-\eta_0$, and $c_{\rm reg}$ the centred $h_{\rm reg}$.
- **Local form.** $\mathrm{LN}(h)=(\tilde a+\varepsilon c_{\rm reg})/\sqrt{Q(\varepsilon)}$, with $Q(\varepsilon)=A+2B\varepsilon+C\varepsilon^2+O(\varepsilon^3)$, $A=\mathrm{mean}(\tilde a^2)$, $B=\mathrm{mean}(\tilde a\,c_{\rm reg})$ and $C=\mathrm{mean}(c_{\rm reg}^2)+\epsilon$, all taken at $\eta_0$. This matches `series.py` `sln`: centring, variance $+10^{-6}$, power −1/2, no affine.
- **Hypothesis H-A:** $A\neq0$ at the pole considered.
  - $\tilde a$ is complex, so $\mathrm{mean}(\tilde a^2)$ can vanish with $\tilde a\neq0$. H-A is generic (one complex equation would have to hold), but **it is a hypothesis, not a consequence**.
  - v1's argument ("a real vector times one complex scalar") was wrong and is dropped.
- **Under H-A:**
  - the LN output is **analytic at $\eta_0$** (the pole is removed);
  - its singularities near $\eta_0$ are the zeros $\eta_\pm=\eta_0+\varepsilon_\pm$ of $Q$. These are −1/2 branch points at distance about $|A/C|^{1/2}$ from $\eta_0$;
  - leading local form: $[(1-\eta/\eta_+)(1-\eta/\eta_-)]^{-1/2}$. Its coefficients are exactly $P_k(x)(\eta_+\eta_-)^{-k/2}$ (the Legendre generating function), with $x=(\eta_++\eta_-)/(2\sqrt{\eta_+\eta_-})=\cosh\zeta$;
  - **crossover order** $k^*:=1/|\zeta|$, about $2|\eta_0|/|\eta_+-\eta_-|$:
    - for $k\ll k^*$ the pair acts like a simple pole at the geometric-mean modulus ($\alpha_{\rm eff}=0$);
    - for $k\gg k^*$ it acts like the nearer branch point ($\alpha=1/2$), with beats when the two moduli are close (complex $\zeta$).
  - For real $x>1$, $P_k(x)$ is log-convex in $k$ (the reverse Turán inequality; quoted). This is the H-lc input for T2(d).
- **If H-A fails** ($A=0$, $B\ne0$): one zero of $Q$ sits at $\eta_0$, so $\mathrm{LN}(h)\sim\tilde a/\sqrt{2B\varepsilon}$, a −1/2 point at $\eta_0$ itself ($\alpha=1/2$, exact local form). Further degenerate cases ($A=B=0$) are listed and marked [open].
- **Corollary (Theorem 3).** An induced zero with $|\eta_\pm|<|\eta_0|$ lies in the disc of its upstream sources, so it is itself a Theorem 3 LN source. Theorem 3.2's bound $\rho\ge1/\max_ur_u$ therefore stands.
  - G′ fails at a $d$ whose maximal source is such a pole with both induced zeros outside $|\eta_0|$, because the pole is not a read-out singularity.
  - This is consistent with BEST_STEP §8, which lists G′ beyond one hidden layer as not proved.

**L2′ [the split, by the path from the pole to the read-out].** The local form is the same for every pole. What reaches the read-out depends on the path. In `series.py` `taylor` every attention output enters the residual stream before the same block's MLP LN and tanh, and every MLP output of a block that is not last enters before the next block's LN and softmax.
- **(2a) The pole's only path to the read-out is the final LN: the MLP tanh poles of the last block** (tanh1 on the bench).
  - Under H-A, the read-out has the clean L2 pair at $\eta_\pm$ (the final LN's zeros), and no singularity at $\eta_0$.
  - Mark: [exact under H-A]. T1 and T3 apply.
- **(2b) The pole also feeds a later sub-block: every softmax pole (any block) and the tanh poles of every block that is not last** (smx0, smx1, tanh0 on the bench).
  - The next LN's output behaves like $Q^{-1/2}$ at its induced zeros $\eta'_\pm$, so the scores (via $q\cdot k$) or the tanh pre-activations are singular there. Then exp or tanh of them gives an essential singularity, or poles accumulating at $\eta'_\pm$, **at the same modulus as the pair, up to $O(|A/C|^{1/2})$**.
  - The first of the accumulating poles may lie nearer the origin than $\eta'_\pm$.
  - The same pole also reaches the final LN through the residual stream, which adds a 2a-type pair near $\eta_0$.
  - **What is covered:** the location of the induced zeros (from $Q$; [exact under H-A]); the statement that the read-out's radius is at most about $\min|\eta'_\pm|$ and may be set by the first accumulating pole ([exact for the existence of the singularity; open for its exact modulus]).
  - **What is not covered:** the coefficient asymptotics. No transfer theorem applies [open]. **H-far fails by construction here**, so it is not offered as a hypothesis for 2b. T1 and T3's bias bound are **not applicable** where a 2b source leads or lies within the gap $g$ of the leader.
  - **Counter-case to H-lc:** a factor of the form $\exp(c(\eta-\eta_\pm)^{-1/2})$ contributes a sub-exponential factor to the coefficients that is concave in $\log$, under which $\hat\rho_K$ **underestimates** $\rho$.
- **Restated consequence (replaces v1's "no tanh or softmax pole is a read-out singularity").** Under H-A, a last-block tanh pole is not a read-out singularity, and the read-out is singular at its final-LN pair instead. The poles of every other block, and every softmax pole, are not read-out singularities either, but they produce essential-type singularities at the induced zeros of the next LN (2b), near the pole's modulus.
- **[bench] order of magnitude, an estimate only:** with init-scale weights, $|\varepsilon_\pm|/|\eta_0|\approx\mathrm{rms}(\tilde w_{2,j})/(\sigma_h\kappa_j)$, about 0.03–0.04, so $k^*\approx30$, the range where 24→32 was measured. It is not computed from θ_150 in this task.

**L3 [exact for the local form; open downstream] An inner-LN branch point (a genuine variance zero, not one induced by a pole).**
- *Through the residual stream into the final LN:* $h=b(\eta-\eta_1)^{-1/2}+$ analytic. $\mathrm{LN}_f(h)$ is analytic in $(\eta-\eta_1)^{1/2}$ and bounded: a **+1/2-type** point, with coefficients of order $k^{-3/2}$ ($\alpha=3/2$).
- *Through a later softmax or tanh:* the same mechanism as 2b, with accumulation at $\eta_1$. Marked [open]. The derivation states **H-far** (no such point within a factor $e^{g}$ of the nearest modulus) for this row only. It is checkable only against the logged linearised LN rates (an estimate) and C2.

**Catalogue (the derivation fills in the proofs).** The rows are the source types; the columns are what each becomes at the read-out, its coefficient exponent $\alpha$ in $n_k\sim k^{-\alpha}\rho^{-k}$, the mark, and whether T1 and T3 apply.

| Source (Theorem 3) | At the read-out | $\alpha$ | Mark | T1/T3 |
|---|---|---|---|---|
| 1. final-LN variance zero, simple | −1/2 branch point | 1/2 | exact | yes |
| 2a. last-block MLP tanh pole | L2 pair at the final-LN zeros, Legendre form | 0 → 1/2 across $k^*$ | exact under H-A | yes |
| 2a′. as 2a with $A=0$, $B\ne0$ | −1/2 point at $\eta_0$ | 1/2 | exact (local form) | yes |
| 2b. any softmax pole; tanh pole of a block that is not last | essential or accumulating singularities at the next LN's induced zeros, plus a pair via the final LN | none | open (location exact under H-A) | **no** |
| 3. inner-LN variance zero, through the residual stream into the final LN | +1/2 point | 3/2 | exact (local form) | yes |
| 4. inner-LN variance zero, through a later softmax or tanh | accumulation point | none | open (H-far) | no |
| 5. two LN zeros coalescing | pole-like | 0 | exact (limit of L2) | yes |

**T1 [exact given the quoted transfer theorem; hypotheses H-iso and H-A]** Under H-iso and H-A the leading asymptotics are
$$c_{k,i}=\sum_{\sigma}a_{i\sigma}\frac{k^{\gamma_\sigma-1}}{\Gamma(\gamma_\sigma)}\eta_\sigma^{-k}\big(1+O(1/k)\big)+O\big((\rho e^{g})^{-k}\big),$$
and hence a closed form for $n_k^2$ as non-oscillating terms, L1 oscillation terms and cross terms.
- **H-iso:** within $|\eta|<\rho e^{g}$ every singularity comes from catalogue rows 1, 2a, 2a′, 3 or 5. It therefore excludes 2b and 4 within the gap.
- The transfer theorem (Darboux / Flajolet–Odlyzko) is quoted, as BEST_STEP quotes Cauchy–Hadamard.
- [truncation: leading terms; parameters: the gap $g$ and the $O(1/k)$ corrections].
- **Not applicable** at a point whose leading source, or a source within $e^{g}$ of it, is of type 2b or 4.

**T2 How the estimator responds (no asymptotics needed):**
- (a) [exact] The least-squares slope over integer points $[a,b]$ is $\sum_{j=a+1}^b\omega_j\,\Delta y_j$, with $\omega_j\propto(j-a)(b-j+1)\ge0$.
- (b) [exact] If $y_k=\log n_k$ is convex, then $\log e_k=\max(y_{k-7},y_k)$, which is again convex.
- (c) [exact **under the hypothesis H-lc**]
  - **H-lc:** $\log e_k$ is convex on $[\lfloor(K_1+1)/2\rfloor-7,\infty)$. It is a hypothesis. No finite order can verify it, and C2 (orders 20–32), or §5 (to order 128), is only a consistency check.
  - Under H-lc on $[\cdot,K_2]$: $\hat\rho_{K_2}\le\hat\rho_{K_1}$ for $K_2>K_1$ (the window weights have a monotone likelihood ratio, so the larger window's weights dominate stochastically).
  - Under H-lc to $\infty$: $\hat\rho_K\ge\rho$. So **under H-lc**, $\hat\rho_K<1$ implies the point is outside $R$, and $\hat\rho_K>1$ does not imply it is inside.
  - **This is not a certificate.** It is a labelled conditional statement: "outside $R$ under H-lc (consistent with H-lc to order $K$)".
  - Under the 2b and 4 counter-case (L2′), the inequality can reverse.
- (d) [exact] Membership in H-lc. $n_k^2=\sum_jW_jr_j^{2k}k^{-2\alpha_j}$ with $W_j\ge0$ and $\alpha_j\ge0$ is log-convex, and so are Legendre factors $|P_k(x)|^2$ with real $x>1$ (reverse Turán). Catalogue rows 1, 2a with real $x$, 2a′, 3 and 5, without oscillation, give sequences in H-lc **asymptotically**. Rows 2b and 4 have no such statement.
- (e) [exact] Bias for the single-term model: the Lemma E0 table ($\alpha$ = 1/2 and 3/2), extended to $K_{\rm rt}$ = 48, 64, 96, 128.
- (f) Oscillation (L1, $\kappa>0$; complex $\zeta$): a bound on the envelope's residual modulation as a function of $\theta'$ and $W$. The envelope covers the dips when $\pi/\theta'\le W$. For a tanh pole, $\theta'\approx\arctan(\pi/(2|z_0|))$, so $|z_0|\lesssim3.8$ at $W=8$. The slope error is of order (amplitude of the modulation)/(fit length), with either sign. This and 2b are the only mechanisms in the catalogue that can give a ratio above 1.
- (g) [exact on the two-term model] Two competing terms: the drift from the weighted-mean rate to the nearest one. The crossover is at $K\approx\ln w/(2g)$, and the drift is at most $g$. When the term with the larger rate carries less weight, $\ln w$ grows like $\ln N$, which requires more drift on $F$ than on $D$ (measured 6.4% against 4.4%; known, so a consistency requirement, not a prediction).

**T3: $K_{\rm rt}$, window and fit range as stated parameters (only where T1 applies).**
- The estimator family is $E(K_{\rm rt};W,f,M)$: window $W$; fit range $[\lfloor f(K_{\rm rt}+1)\rfloor,K_{\rm rt}]$; model $M$, one of:
  - **E1** the current linear fit;
  - **E2** a fit with $(1,k,\log j_k)$ through the envelope-selected points $(j_k,\log n_{j_k})$, with $\alpha$ free;
  - **E3** two-order extrapolation, $\log\rho\approx(s_{K_2}\log\hat\rho_{K_1}-s_{K_1}\log\hat\rho_{K_2})/(s_{K_2}-s_{K_1})$.
- The current choice is $E(\cdot;8,\tfrac12,\mathrm{E1})$.
- **At a point where T1 applies:** a bias bound $\beta(K_{\rm rt};W,f,M)$ on $|\log\hat\rho-\log\rho|$, including the $\alpha=\tfrac32$ case (row 3), and a stability bound. $K_{\rm rt}$ is the least order with $\beta\le\ln1.01$. It is reported with $W\ge\pi/\theta'_{\min}$, $f$, and **the stage 1b margin** $\delta(K_{\rm rt})=\beta+$ the measured stability spread.
- **At a point where T1 does not apply** (a 2b or 4 leader): no derived $K_{\rm rt}$ or $\delta$. Only the measured stability spread from §5 is reported, labelled "measured, not derived".
- **Scope:** $K_{\rm rt}$ and $\delta$ hold at θ_150 (seed 5) only, and are preliminary. They must be re-checked (at least by the C2/§5 profile) before use at any other state, seed or loss (A2).
- Mark: [truncation: finite $K_{\rm rt}$; parameters $K_{\rm rt},W,f$; valid under H-iso, H-A and H-lc].

### 2.3 What is not claimed, and the overlap with A1-T-rootlin
- Nothing here questions $R$. Every statement is about $\hat\rho$ as an estimator of the Cauchy–Hadamard limsup.
- L2, its corollary and L2′ bear on A1-T-rootlin: induced zeros inside or outside $|\eta_0|$ give either sign of the root-test-to-linearised ratio, and 2b singularities can lie nearer than the induced pair. I do not do that task's measurements. The lemmas go to `theory/inbox/`, and the main agent tells A1-T-rootlin's worker.
- BEST_STEP §8 (membership at $\rho=1$ with a branch point or essential singularity is undecided) stays as it is. 1b must therefore stay strictly inside, $\hat\rho\ge1+\delta$.

### 2.4 What the derivation will and will not cover (summary, with marks)
- **Will prove:**
  - L1 [exact];
  - L2 local form, its corollary and the H-A-fails case [exact under H-A];
  - the 2a pair and its Legendre coefficients [exact under H-A];
  - L3 local form [exact];
  - T1 for rows 1, 2a, 2a′, 3 and 5 [exact given the quoted transfer theorem, under H-iso; truncation as stated];
  - T2(a), (b), (d), (e), (g) [exact];
  - T2(c) [exact under H-lc];
  - T3 where T1 applies [truncation, parameters stated].
- **Will state, not prove:**
  - the location of 2b and 4 singularities and the upper bound they put on $\rho$ [exact for existence; open for the modulus];
  - their coefficient asymptotics [open];
  - H-A, H-iso, H-far (row 4 only) and H-lc, as hypotheses.
- **Will not cover:** a bias bound or $K_{\rm rt}$ at 2b- or 4-led points; any state other than θ_150; MSE.


### 2.5 Deliverables of the derivation step (when asked)
1. `theory/inbox/2026-11-28_HHMM_worker_A1-T-asym-derivation.md`: L1, L2, L2′, L3, T1–T3, with statements, proofs, hypotheses and marks; the catalogue; and the exact $s_K$ table for $K_{\rm rt}$ = 16…128.
2. `active/inbox/…_worker_A1-T-asym-predictions.md`: the per-point predictions in §3 and §5, written **before** the check runs. Its md5 is recorded in the check log.
3. `bench/a1tasym_check.py` (numpy only) with its wrapper `bench/run_a1tasym_check.sh` (§3), and, only if §5 is triggered, `bench/a1tasym_hi.py` with `bench/run_a1tasym_hi.sh`. Each gets a full independent audit before it runs (USER_RULES A2).

## 3. The check against the saved 1a coefficients (rules fixed now, before any data are seen)

**Inputs, by the pilot manifest (knowledge audit):** 11 norm vectors plus 1 full array.
- 8 norm vectors of length 33: `d_soap` on $D$ and on $F$; `start_zero`, `start_lbmin`, `start_pcg2`; the three check-1 points.
- 3 of length 25: the three check-1 points.
- The full array `d_soap_D_K32_full.npy` (used only in C4).

**"The 7 points"** are the length-33 vectors other than `start_zero`. `start_zero` is the zero direction ($n_k=0$ for $k\ge1$, $\hat\rho=\infty$) and is checked only in C0.

**Protocol and provenance (fix A).**
- The main agent runs `bench/run_a1tasym_check.sh` once, through `bench/runq.sh` (command in §6).
- The wrapper runs outside the image, modelled on `run_a1s1a.sh` (md5 68bfb046…). It:
  - aborts if `bs_optimizer/` has uncommitted changes, or if the predictions file is not committed at HEAD;
  - aborts if the output directory is not empty;
  - aborts if the md5 of the pilot `results.json` differs from the pinned value;
  - writes `provenance.txt` with host, the image digest, the git commit and branch, the clean-tree listing, and a START block with the md5s of `run_a1tasym_check.sh`, `a1tasym_check.py`, `rootR.py`, every other bench file the script imports, the predictions file and the pilot `results.json`;
  - runs `shifter … python -u a1tasym_check.py` and then an import subset check (every imported bench file is in the md5 list, as in `run_a1s1a.sh`);
  - writes an END block, which must be identical to START.
- **Pinned md5 of the pilot `results.json`:** **b4d0304246309797baa13dc571fe59bc** (read by the main agent with `md5sum` on Perlmutter, 2026-11-28; it matches the local copy fetched for the admins). It also goes into the predictions file header before that file is committed. Any later change aborts the check.
- The script reads the vectors itself and writes `check.json` (every number of C0–C4) with a manifest (md5) of its own outputs.
- I see no vector before the predictions file (item 2 of §2.5) is committed. After the run I see the check log and `check.json`.

**C0. Integrity (must pass, or stop and report to the knowledge admin).**
- The md5 of every norm vector, and of the full array if C4 runs (manifest md5 4e19aff1…), equals the pilot manifest.
- Every length-25 vector equals the first 25 entries of the length-33 vector of the same point to relative $10^{-12}$.
- `start_zero` has $n_k=0$ for $k\ge1$.
- `rootR.radius_from_norms` on each vector reproduces the logged $\hat\rho_{24}$ and $\hat\rho_{32}$ to $10^{-10}$.

**C1. Envelope regime (tests Lemma E0 and T2(b); exact prediction).**
- For each point and each $k$ in the two fit ranges, the script reports which index $j_k$ the envelope selects.
- **Prediction:**
  - $d_{\rm SOAP}$ ($D$, $F$): $j_k=k-7$ at every $k$, unless a dip falls in the window (L1, $\kappa>0$);
  - check-1 points: $j_k=k$ at every $k$;
  - `lbmin` and pcg2: mixed.
- **Pass:** $j_k=k-7$ (or $j_k=k$) at $\ge$90% of the $k$ in the fit range for each of the 5 points named. A miss is reported per point. It is not fatal for C3.

**C2. Profile in $K_{\rm rt}$ (a consistency check of H-lc and the L1 split; not a verification of H-lc).**
- For each point the script computes $\hat\rho_{K'}$ for $K'$ = 20, 21, …, 32 (13 values, all from prefixes of the same vector), and the second differences of $\log e_k$ for $k$ = 3…32.
- **Classes (fixed now):**
  - *H-lc-consistent:* $\hat\rho_{K'+1}\le\hat\rho_{K'}(1+10^{-3})$ at all 12 steps, with a total change $\ge10^{-3}$;
  - *flat:* every step and the total within $\pm10^{-3}$;
  - *oscillating:* at least one rise above $10^{-3}$.
- **Assignment:** the predictions file assigns each point to one class before the data, from the derivation. My expectation now:
  - H-lc-consistent: $d_{\rm SOAP}$ $D$/$F$, the `lbmin` start, and the check-1 points from 0 and from $d_{\rm SOAP}$;
  - oscillating: the `lbmin`-run check-1 point (a 2b leader, tanh0) and pcg2.
- **What a flat pcg2 means** (its total 24→32 change is only +0.06%, so flat is as likely as oscillating): it is scored as a miss of the assignment. It is read as the pole-like regime ($k\ll k^*$ of a 2a pair, or row 5): $\alpha_{\rm eff}\approx0$, so E1 has no prefactor bias there. That reading is to be confirmed at higher order (§5), where a 2a pair must leave the flat regime once $k\gtrsim k^*$.
- **Pass:** $\ge$6 of 7 points in their assigned class.
- **Scope of the result:** an H-lc-consistent profile to order 32 does not establish H-lc beyond order 32 (T2(c)).

**C3. The 24→32 ratios: out-of-sample in $k$ (the task file's item 2).**
- **Label:** the target ratios were known when this model menu was chosen (M3 especially), so C3 is not a blind prediction of unknown numbers. It is a fixed-procedure test: orders ≤ 24 predict orders 25–32. The only blind numbers in this task are the higher-order predictions of §5.
- *Fit (fully fixed now).* For each point, use only $n_0..n_{24}$. Fit $y_k=\log n_k$ on $k$ = 8…24 (17 values) by least squares in $y$, with each of:
  - **M0** (the 1a assumption): $a+bk-\tfrac12\log k$;
  - **M1** (one singularity of unknown type, T1): $a+bk-\alpha\log k$, with $\alpha$ clipped to $[0,\tfrac32]$ (the range of catalogue rows 1–3 and 5);
  - **M2** (an L2 pair, incoherent): $\log A+\log|P_k(\cosh\zeta)|-k\log R$. $\zeta=u+iv$ on the grid $u\in[0,0.30]$, $v\in[0,0.50]$, step 0.005. $(\log A,\log R)$ by linear least squares at each grid point. $P_k$ by the three-term recurrence;
  - **M3** (two competing −1/2 terms, T2(g)): $n_k^2=k^{-1}(A_1e^{2b_1k}+A_2e^{2b_2k})$. $(b_1,b_2)$ on the grid $b_{\rm M0}\pm0.30$, step 0.002. $(A_1,A_2)\ge0$ by non-negative least squares on $n_k^2$ with weights $n_k^{-4}$.
- *Selection:* BIC $=17\ln(\mathrm{RSS}/17)+p\ln17$, with $p$ = 2, 3, 4, 4. M0 is always reported as the baseline.
- *Predict:* $\hat n_{25..32}$ from the selected model, and $\hat\rho_{32}^{\rm pred}$ = `radius_from_norms`(measured $n_0..n_{24}$, predicted $\hat n_{25..32}$). The predicted ratio is $\hat\rho_{32}^{\rm pred}/\hat\rho_{24}$, with $\hat\rho_{24}$ measured.
- **Pass rule:**
  - *per point:* $|\ln(\text{ratio}^{\rm pred})-\ln(\text{ratio}^{\rm meas})|\le\max(0.30\,|\ln\text{ratio}^{\rm meas}|,\ 0.004)$;
  - *overall:* pass at $\ge$6 of the 7 points, **and** the selected model's $\sum(\ln\text{error})^2$ is below half of M0's.
  - Also reported: per-point RMS error of $\log\hat n_{25..32}$, the selected model and its parameters ($\alpha$; $k^*=1/|\zeta|$; the gap $b_1-b_2$ and the weight ratio).
- *What C3 tests:* that the forms the theory allows, identified from orders ≤ 24, carry the drift to order 32. A drift whose crossover lies beyond order 24 is invisible in $n_{\le24}$, and C3 then fails. That is a correct outcome; it is decision branch D3.
- *At a 2b-led point* (the `lbmin`-run check-1 point), no model in the menu is derived. Its C3 result is reported but read as uninformative about T1. The overall count stays "of 7" as fixed.

**C4 (optional; needs the main agent's agreement, since this input is not in the brief).**
- **Input:** the 1a full coefficient array for $d_{\rm SOAP}$ on $D$ at order 32 (`coeffs/d_soap_D_K32_full.npy`, about 2.2 GB).
- **Computed:** per-sequence and per-(sequence, position) shares of $n_{32}^2$; per-sequence $\hat\rho_{32}$; the coherence $\kappa$ of L1 at the top (sequence, position).
- **Distinguishes** "one L2 pair dominates" (top-1 (sequence, position) share $\ge$0.5, and per-sequence $\hat\rho$ of the top sequence within 1% of the aggregate) from "competing sequences" (top-1 share < 0.2). Prediction to be written in the predictions file.
- **Cost:** numpy on the login node CPU, about 1–2 min (reading 2.2 GB).

## 4. Numeric expectations now (charter §9; the scored predictions come from the derivation, §2.5 item 2)
- **Lemma E0 (exact, already derived):** see the table in §1. For $\alpha=\tfrac12$ the approximate $s_K$ at higher orders are:
  - $K_{\rm rt}$ = 48: 0.0286 (growing) / 0.0361 (decaying);
  - 64: 0.0215 / 0.0254;
  - 96: 0.0143 / 0.0160;
  - 128: 0.0107 / 0.0116.

  So with E1, an isolated −1/2 point needs $K_{\rm rt}\approx$ 70–80 for a 1% bias, and an $\alpha=\tfrac32$ point needs above 128. The exact values will be in the derivation.
- **Expected case per point** (by the logged top linearised source, an estimate, as listed in the theory audit of v1; my expectation about 60% each):
  - $d_{\rm SOAP}$ ($D$, $F$), leader tanh1 (**2a**): an L2 pair near crossover ($k^*$ about 20–60), plus competing sequences on $F$ (larger $\ln N$). The second sources (tanh0 0.258, smx1 0.247 on $D$ [F10]) are **2b**, at about 0.65 of the leader's rate. That puts them outside a gap of $g\approx0.4$, so T1 is expected to apply;
  - the `lbmin` start, leader tanh1 (**2a**): competing terms, crossover in 24–32. The second sources are not logged in F12, so whether a 2b source lies within the gap is to be read from `results.json` top-3 (source tags only) before the predictions file;
  - pcg2, leader tanh1 (**2a**): oscillating or flat (C2), ratio within ±1% of 1;
  - check-1 points from 0 and from $d_{\rm SOAP}$, leader tanh1 (**2a**), $\hat\rho\approx0.2$: many active sources, competing terms;
  - the check-1 point of the `lbmin` run, leader tanh0 (**2b**): T1 and T3 do not apply. Only measured spreads are reported.
- **C3:** expected to pass at 4–6 of 7 points (I put about 35–40% on an overall pass, in line with the theory admin's 35%). The likeliest failures are the `lbmin` start (crossover beyond order 24) and the 2b-led check-1 point.
- **$K_{\rm rt}$:** expected above 32 for 1% at the 1a points. My expectation: 64–128 with E1; 48–64 with E2 or E3 (except pcg2, already stable). $\delta$ at that order: about 1–3%.
- **Higher order, if run (§5):**
  - these become **scored blind predictions** in the predictions file (§5, "Scored blind predictions");
  - my expectations now for $\hat\rho_{128}$ (E1): $d_{\rm SOAP}$ $D$ 2.33–2.43, $F$ 2.30–2.43; `lbmin` start 0.84–0.91; pcg2 0.83–0.85; check-1 points 0.19–0.20;
  - $\hat\rho_K$ nonincreasing from 32 to 128 at the H-lc-consistent points;
  - $|\hat\rho_{96}/\hat\rho_{128}-1|\le1\%$ with E2 at $\ge$6 of 7 points.

## 5. Conditional higher-order confirming measurement (only if the derived $K_{\rm rt}>32$, or the owner approves it as a diagnostic under D3)

**Purpose.** Check the derived $K_{\rm rt}$, $W$, $f$ and estimator at the 1a points, at orders never measured. It is a diagnostic readout that changes nothing in a method (USER_RULES A16).

**Points: 7 points, 8 root tests** ($d_{\rm SOAP}$ is tested on both sets), all along saved directions at $\theta_{150}$.
1. `d_soap` on $D$ (1024 sequences, seed 31001);
2. `d_soap` on $F$ (2048 sequences, seed 31002);
3. `start_lbmin` on $D$;
4. `start_pcg2` on $D$;
5–7. the three check-1 points on $D$ (`run_<name>_chk1`, with the names exactly as in `results.json`).

`start_zero` is not tested ($\hat\rho=\infty$).

**Inputs, md5-checked (fix B).**
- $\theta$ is `tensors/theta_150.pt` (the float64 cast); the directions are `tensors/d_soap.pt`, `tensors/start_lbmin.pt`, `tensors/start_pcg2.pt` and `tensors/run_<name>_chk1.pt`, all under `$SCRATCH/hn_logs/bso_A1s1a_pilot/`.
- Before anything is computed, the wrapper checks the md5 of each against the pilot `results.json` manifest, and the md5 of `results.json` against the pinned value (§3). Any mismatch aborts.
- The sets are redrawn with the 1a draw and seeds. Check (i) shows they are the same sets.

**Orders.** One series per point to $K_{\max}=\max(128,K_{\rm rt}^{\rm derived})$. The coefficients do not depend on the truncation, so every lower $K_{\rm rt}$ (24, 32, 48, 64, 96, 128) is read from prefixes. If the derived $K_{\rm rt}>128$, $K_{\max}$ is re-projected and audited as a delta before the run.

**Saved:** the norm vectors, and per-(sequence, position) squared norms per order ($(K_{\max}+1)\times N\times T$ float64: 34 MB per $D$ test, 68 MB for $F$, about 0.3 GB in all). No full arrays. Output: `results.json` with a manifest (md5) of every output file.

**Built-in checks.**
- (i) **Reproduction:** the first 33 entries of each new vector equal the saved 1a order-32 vector to relative $10^{-12}$.
  - This relies on the 1a series having run in float64. The F10–F13 common provenance states that they did, and that the logged `default_dtype` float32 is only torch's global default.
  - Before §5 the knowledge admin confirms this from `run.log` and the code at commit dccb369 (theory improvement 5). If it is not confirmed, a failure of (i) is read as a provenance issue, not a theory one.
- (ii) **Rounding floor, non-dyadic (fix 2).** On the first chunk of 256 sequences of $D$, along $d_{\rm SOAP}$, with $s\in\{1.1,\ 3\}$: $\max_{k\le K_{\max}}|n_k(s\,d)/(s^kn_k(d))-1|$.
  - $c_k(sd)=s^kc_k(d)$ exactly (BEST_STEP Theorem 3.1). Scaling by a power of 2 is exact in binary floating point and would test nothing, so non-dyadic scales are used.
  - **Prediction:** $\lesssim10^{-13}$ times the cancellation factor, which is at most about $(1+\delta_{\rm pair})^{k}\approx1.03^{128}\approx44$ (theory audit). So about $10^{-14}$ at low orders, rising to at most about $5\times10^{-12}$ at order 128.
  - **Tolerance (a stated parameter):** $10^{-9}$. Above it, orders where the deviation exceeds $10^{-9}$ are excluded from every fit, and the result is reported.
- (iii) Every $\hat\rho$ is reported both by `rootR.radius_from_norms` (E1) and by the derived estimator.

**Scored blind predictions (theory improvement 2).**
- The predictions file gives, per point, $\hat\rho_{48}$, $\hat\rho_{64}$, $\hat\rho_{96}$ and $\hat\rho_{128}$ under E1 and under the derived estimator. These are the only predictions in this task made without knowing the answer.
- **Score:** a hit when $|\ln(\text{pred}/\text{meas})|\le0.01$. Reported as hits out of 28 per estimator (7 points × 4 orders).
- **Pre-registered pass:** at least 21 of 28 (75%) for the derived estimator.
- The theory admin records the result after the run (charter §9).

**Cost.**
- Time per test, from the pilot's 1.4 s (order 24) and 2.1 s (order 32) at $N$ = 1024, fitted as $a+b(K+1)^2$ ($a$ = 0.457 s, $b$ = 1.51e-3 s): 25.6 s at order 128 ($N$ = 1024) and 51 s on $F$.
- Total: 6 × 25.6 + 51 + about 26 for check (ii) (four chunk series) + about 30 for start-up ≈ 4.4 min. Range 3–15 min.
- Smoke (USER_RULES A9: the exact command with YSMOKE=1): one chunk at order 128, plus check (i) on `d_soap` $D$. About 40 s.

**Memory.**
- Estimate at chunk 256, float64: about 90 MB of live series per order, so about 12 GB at order 128, or 15–25 GB with temporaries.
- The smoke logs `torch.cuda.max_memory_allocated`. If the peak exceeds 60 GB, the chunk is halved to 128 and the smoke is repeated.
- Disk: about 0.3 GB on `$SCRATCH`.

**Where:** one login node with an A100 (the pilot used login39, A100 80GB PCIe), through `bench/runq.sh`, after `bench/check_repro.sh` prints REPRO OK on that node (charter §9). The main agent runs it under the owner's compute rules, asking first as those rules require. I never run anything.

**Provenance (fix B): `run_a1tasym_hi.sh` follows `run_a1s1a.sh` (md5 68bfb046…) item by item.**
- It runs outside the image and works in `~/Pushforward_hardness/bs_optimizer/bench`. It requires YOUT, YIN and YKMAX.
- It aborts if `$YOUT` already holds outputs (never mix runs).
- `provenance.txt` records:
  - host, pid and start time;
  - the GPU name, uuid and driver;
  - the image digest (`shifterimg lookup`);
  - every Y* variable;
  - the data seeds (D 31001, F 31002);
  - the node's check_repro log and its ARM line.
- **START block:** git commit and branch; `git status --porcelain bs_optimizer` (must be empty); md5sum of `run_a1tasym_hi.sh`, `a1tasym_hi.py`, `rootR.py`, `series.py`, `yardstick_seq.py`, every other imported bench file, the predictions file and the pilot `results.json`.
- **Aborts:**
  - a dirty tree;
  - a check_repro log on this node that does not show end/floor 1.3642;
  - a predictions file not committed at HEAD;
  - an md5 mismatch of any pilot `tensors/` input against the pilot manifest, or of `results.json` against the pinned value.
- **Runs:** `shifter --image=nersc/pytorch:26.01.01 python -u a1tasym_hi.py > $YOUT/run.log`, then the import subset check: every imported file is in the md5 list, with the same md5, by absolute path.
- **END block:** identical to START (`PROVENANCE UNCHANGED`).
- Output: `results.json` with the manifest of `$YOUT`.

## 6. Commands (for the main agent; scripts written in the derivation step and audited first)

Check (C0–C3, numpy on CPU, seconds; C4 only if agreed). The wrapper runs outside the image (fix A):
```
cd ~/Pushforward_hardness/bs_optimizer/bench
YOUT=$SCRATCH/hn_logs/bso_A1Tasym_check YIN=$SCRATCH/hn_logs/bso_A1s1a_pilot \
YPRED=../active/inbox/<predictions file> YRESMD5=b4d0304246309797baa13dc571fe59bc \
  ./runq.sh A1Tasym_check bash run_a1tasym_check.sh
```
Higher order (only if §5 is triggered; smoke first, then the run into a new, empty directory):
```
cd ~/Pushforward_hardness/bs_optimizer/bench
YOUT=$SCRATCH/hn_logs/bso_A1Tasym_hi_smoke YIN=$SCRATCH/hn_logs/bso_A1s1a_pilot YKMAX=128 YCHUNK=256 YSMOKE=1 \
YPRED=../active/inbox/<predictions file> YRESMD5=b4d0304246309797baa13dc571fe59bc ./runq.sh A1Tasym_hi_smoke bash run_a1tasym_hi.sh
YOUT=$SCRATCH/hn_logs/bso_A1Tasym_hi YIN=$SCRATCH/hn_logs/bso_A1s1a_pilot YKMAX=128 YCHUNK=256 YSMOKE=0 \
YPRED=../active/inbox/<predictions file> YRESMD5=b4d0304246309797baa13dc571fe59bc ./runq.sh A1Tasym_hi bash run_a1tasym_hi.sh
```

## 7. Pre-run checklist (charter §6)
- **Objects compared:** $\hat\rho_K$ (an estimator, a truncation) against itself at other orders and against the derived asymptotic forms. The reference ($\rho$, the Cauchy–Hadamard limsup) is never computed exactly. It is bounded only under the hypothesis H-lc (T2(c)), and estimated at higher order. No stand-in is given a theory name.
- **Series orders:** read-out coefficients of orders 0–32 (check) and 0–128 (§5). Every order is a parameter.
- **Predicted results:** §4 and the predictions file (written before the check). The §5 numbers are scored blind.
- **Cost:** check, seconds; C4, about 2 min of CPU; §5, about 4.4 min on a GPU (range 3–15 min) plus a 40 s smoke.
- **What would change the next step:** the decision rule (§8).

## 8. Decision rule: what each outcome means for the stage 1b contract

All $K_{\rm rt}$ and $\delta$ handed on hold at θ_150 (seed 5) only, are preliminary, and must be re-checked (at least by the C2/§5 profile) before use at any other state, seed or loss (closed NB3, knowledge improvement 3).

- **D1. C0–C3 pass and the derived $K_{\rm rt}\le32$ at every point where T1 applies.**
  - 1b uses $K_{\rm rt}$, $(W,f,M)$ and $\delta$ from T3 as stated parameters. Feasibility is $\hat\rho\ge1+\delta$.
  - **Infeasibility:** $\hat\rho_K<1$ means "outside $R$ **under H-lc**". H-lc is checked by C2 up to the measured order and assumed beyond it, so 1b may use it only as a labelled hypothesis, never as a certificate (fix 3, fix C, closed NB2).
  - At 2b-led points (the `lbmin`-run check-1 point) there is no derived $K_{\rm rt}$ or $\delta$. 1b must treat such points as undetermined unless §5 shows a measured spread below 1%, and must label that spread "measured, not derived".
- **D2. C0–C3 pass, the derived $K_{\rm rt}>32$, and §5 confirms** (with the derived estimator, $|\hat\rho_{K_{\rm rt}}/\hat\rho_{K_{\max}}-1|\le1\%$ at $\ge$6 of 7 points; the H-lc-consistent points nonincreasing in $K$; the blind-prediction pass):
  - as D1, at the confirmed $K_{\rm rt}$, with the same "under H-lc (checked to order $K_{\max}$)" label on infeasibility;
  - 1b re-projects its cost: about $a+b(K_{\rm rt}+1)^2$ s per root test, about 6.8 s at $K_{\rm rt}$ = 64 with $N$ = 1024;
  - the edge along a ray uses Theorem 3.1 rescaling plus one confirming test.
- **D2′. §5 does not confirm** (a drift above 1% persists between orders 96 and 128 at some point, or the blind-prediction pass fails): no order up to 128 gives 1% there with the root test alone. The owner gets the measured spreads and three options: (i) a larger $\delta$, as a number; (ii) an independent lower bound on $\rho$ from BEST_STEP Theorem 3.2 with exact (not linearised) source roots, which would be a new theory task; (iii) higher orders. The owner decides.
- **D3. C3 fails, or C1 or C2 contradict the assigned cases:** M2 stays open, and charter §6 applies: the miss is explained first. A revised derivation (contract v3, a delta audit) comes next. §5 runs only with the owner's approval as a diagnostic. 1b takes no $K_{\rm rt}$ from this task.
- **D4. C0 fails:** stop. The knowledge admin checks the pilot's files.
- **In every branch,** where results go:
  - $\hat\rho$ of $d_{\rm SOAP}$ at higher order (on $D$ and $F$) goes to `knowledge/inbox/` as a fact, labelled 1 seed, 1 state, preliminary;
  - estimator and catalogue statements go to `theory/inbox/`;
  - the rest goes to `active/inbox/`.

## 9. What "done" means, and how it is verified (charter §9)
- **Done:**
  - the derivation is submitted to `theory/inbox/` with marks, covering what §2.4 says it will cover;
  - the predictions file is committed (with the pinned `results.json` md5) before the check;
  - C0–C3 (and C4 if agreed) have run through the provenance wrapper, with the verdict written;
  - $K_{\rm rt}$, $W$, $f$, $M$ and $\delta$ are stated as parameters with their bounds where T1 applies, scoped to θ_150;
  - §5 has run if triggered, with the blind predictions scored;
  - the decision branch is named.
- **Verified by:**
  - the theory admin's audit of the derivation;
  - the pre-registered C1–C3 rules and the §5 scores, applied by scripts audited before they run, with provenance;
  - §5's reproduction and non-dyadic rounding checks;
  - the four-admin audit of this contract.

  I do not grade my own work.

## Lookups
- **Theory relied on:**
  - BEST_STEP Theorem 1.1: $R$ iff radius >1, or =1 with convergence. The network is analytic: tanh, softmax, and LN with $\epsilon>0$.
  - Theorem 3.1: homogeneity, for the rounding check and for rescaling along a ray.
  - Theorem 3.2: radius $\ge1/\max_ur_u$. It holds as stated, and the inner induced zeros of L2 are themselves Theorem 3 sources.
  - Theorem 3.3: not used. G′ is not assumed, and L2 shows it can fail for 2a sources, consistent with §8.
  - Theorem 5: the explicit $\mathcal D$ by Cauchy–Hadamard, the object $\hat\rho$ estimates.
  - §8: membership at $\rho=1$ is undecided at a branch point or an essential singularity, hence the strict margin $\delta$.
  - DESIGN O5 and `series.py`: the linearised per-source rates, used only as labelled estimates for naming leaders, never as $R$ [truncation: source inputs linearised].
  - TOOLS: nothing used.
  - Quoted standard results:
    - the Darboux / Flajolet–Odlyzko transfer theorem;
    - log-convexity of sums of log-convex sequences;
    - the reverse Turán inequality for Legendre polynomials at real $x>1$;
    - least squares as a weighted mean of differences.
  - **New mathematics to submit:** `theory/inbox/2026-11-28_HHMM_worker_A1-T-asym-derivation.md` (L1, L2, L2′, L3, T1–T3). Until it is audited and merged, nothing in 1b rests on it. The 1b dependency is marked.
- **Facts used:**
  - F10 and F12 (measured; 1 seed, 1 state, preliminary), used only as known numbers to be explained, never fitted. The check-1 ratios come from the pilot `results.json` (records `run_*_chk1`), not from a merged fact;
  - the common provenance of F10–F13 (md5s, seeds, float64);
  - F2 (history only; not comparable).

  **Facts this task will produce:** a SOAP fact ($\hat\rho$ of $d_{\rm SOAP}$ to order 128 on $D$ and $F$, θ_150; preliminary) if §5 runs. Estimator and catalogue statements go to `theory/`. Case assignments, the C1–C3 verdicts and the blind scores go to `active/inbox/`.
- **Tried before:**
  - `closed/SUMMARY.md`: nothing on coefficient asymptotics or on the root-test order;
  - **OH6:** this task covers part 1 of OH6's settle conditions only (R from the series by the root test), and only one ingredient of it ($K_{\rm rt}$, the estimator and δ, at one state and one seed). OH6 still needs the constrained solve, the owner's view, and 3 seeds × several states;
  - the A1 stage 1a contract v5 and its result (the single-branch-point assumption, M2);
  - A1-T-rootlin: an overlap through L2 and L2′, shared through `theory/inbox/`; no takeover;
  - F2: order 8 only.

  **What is different:** the first derivation of the coefficients' asymptotic form for this model class. The saved data are reused, not rerun (R-H5), and orders above 32 are new. **Why it can change the answer:** Lemma E0 alone changes the 1a prediction by a factor of 2.5 for $d_{\rm SOAP}$. It also shows that the 1a acceptance test reads an on-edge point as 3–5% inside (at a −1/2 point) or as 10–16% inside (at a +1/2-type point).
- **Movement history checked:** `STATUS.json` A1-T-asym (proposed 2026-11-28, no moves; v1 audited, blocked by theory and knowledge; this v2 is new content), A1 (next: "A1-T-asym first; then 1b contract"), A1-T-rootlin (proposed, no moves). **Stuck loop: no.**
