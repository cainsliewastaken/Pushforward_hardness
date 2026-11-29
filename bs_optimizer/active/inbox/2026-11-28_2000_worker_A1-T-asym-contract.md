# A1-T-asym: contract (worker submission, 2026-11-28 20:00, v1)

**Task:** `active/A1-T-asym.md` (theory gap M2 of `audits/a1s1a_theory_after.md`).
**Role:** worker (charter §7). This file is the contract only (charter §9, "Contract before work"). It contains no derivation results and no run. **No norm vector of the 1a pilot was seen or asked for.** The only pilot numbers used are those already in F10, F12 and the theory admin's after-table.
**Audit:** by all four admins before any step below starts. No step starts without PASS from all four.

---

## 0. Restatement (charter §6)

- **Goal (owner):** an optimizer derived from the theory's target $d^*$ (BEST_STEP Theorem 5: the lowest-loss step inside $R$, with $R$ the region where the expansion of the network in its weights converges). On the bench the reference is the full-data $d^*$ at a SOAP state, with $R$ checked by the root test along it (charter §2).
- **Reference used by this task:** the radius $\rho(u)$ of $\eta\mapsto\hat Y(\theta+\eta u)$, the read-out values (logits) on a fixed set, expanded in $\eta$. By BEST_STEP Theorem 1.1, $u\in R$ iff $\rho(u)>1$, or $\rho(u)=1$ and the series converges at $\eta=1$. By Theorem 5 (explicit $\mathcal D$) $\rho$ is read off the coefficients by Cauchy–Hadamard: $1/\rho=\limsup_k|c_k|^{1/k}$. **$R$ is the owner's definition and is not in question here. What is in question is the finite-order estimator $\hat\rho_K$ of $\rho$** [truncation: finite order $K_{\rm rt}$, a parameter].
- **The estimator** (`bench/rootR.py`, a port of `tf_check.py` `radius`): $n_k=\|c_k\|_2$ over all $N\times T\times V$ read-out entries, $k=0..K_{\rm rt}$; envelope $e_k=\max(n_{k-7},\dots,n_k)$ (window $W=8$); least-squares line through $(k,\log e_k)$ for $k\in[\lfloor(K_{\rm rt}+1)/2\rfloor,K_{\rm rt}]$; $\hat\rho=\exp(-\text{slope})$. For $K_{\rm rt}=24$ the fit uses $k=12..24$; for 32, $k=16..32$.
- **Stage (charter §3):** a theory task that blocks the A1 stage 1b contract (stage 1, the reference: the edge solves need $K_{\rm rt}$, the margin $\delta$ and an edge certificate). It is not itself a stage of §3 and builds no optimizer.
- **Scope (task file):** bench model, CE, published SOAP at rate 0.025, $\theta_{150}$, seed 5; the 1a points. Not in scope: the edge solves (1b), other states or seeds, MSE (A2 may reuse the result), the root-test-against-linearised ratio itself (A1-T-rootlin; see §2.3 for the overlap).

## 1. What is known, and a first finding from the estimator alone

**Measured (preliminary: 1 seed, 1 state; F10, F12, the after-table):** $\hat\rho_{32}/\hat\rho_{24}$ = 0.956 ($d_{\rm SOAP}$ on $D$, $\hat\rho_{24}$ = 2.560), 0.936 ($d_{\rm SOAP}$ on $F$, 2.618), 0.907 (`lbmin` start, 1.0125), 1.0006 (pcg2 start, 0.839), 0.970 / 0.983 / 0.963 (the check-1 points of the runs from 0, $d_{\rm SOAP}$, `lbmin`; $\hat\rho_{24}$ ≈ 0.207–0.210).

**Finding F-est (exact arithmetic on the estimator's definition; no data; to be included, with proof, in the derivation).** The 1a prediction ("about 0.8%") applied the line fit to $n_k$ itself. The envelope changes that, and how depends on whether $n_k$ grows or decays:
- If $n_k$ decays monotonically ($\rho>1$), $e_k=n_{k-7}$: the fit at order 24 actually uses $n_5..n_{17}$, and at order 32 uses $n_9..n_{25}$. These are low, pre-asymptotic orders.
- If $n_k$ grows ($\rho<1$), $e_k=n_k$.

For the model sequence $n_k=k^{-\alpha}r^k$ (an isolated singularity whose prefactor exponent is $\alpha$), $\log\hat\rho_K=\log\rho+\alpha\,s_K$. Here $s_K$ is the least-squares slope of $\log j_k$ over the fit range, with $j_k=k-7$ for a decaying sequence and $j_k=k$ for a growing one:

The rows are the fit ranges. The columns give $s_K$, the predicted ratio $\hat\rho_{32}/\hat\rho_{24}$, and $\hat\rho_K$ of a point exactly on the edge ($\rho=1$), each for $\alpha$ = 1/2.

| Case | $s_{24}$ | $s_{32}$ | ratio 32/24, $\alpha=\tfrac12$ | $\hat\rho_{24}$, $\hat\rho_{32}$ at $\rho=1$, $\alpha=\tfrac12$ |
|---|---|---|---|---|
| growing, $e_k=n_k$ | 0.05707 | 0.04276 | 0.9929 | (not applicable: at $\rho=1$ the sequence decays when $\alpha>0$) |
| decaying, $e_k=n_{k-7}$ | 0.09831 | 0.06210 | 0.9821 | 1.0504, 1.0315 |

- The general ratio is $\exp(-0.01430\,\alpha)$ for a growing sequence and $\exp(-0.03621\,\alpha)$ for a decaying one.
- **What the measured ratios imply under this model:** $\alpha$ = 1.25 ($d_{\rm SOAP}$, $D$), 1.82 ($d_{\rm SOAP}$, $F$), 2.1 / 1.2 / 2.6 (check-1), −0.04 (pcg2). For `lbmin`, near $\rho=1$, the implied value is 2.7 if the sequence decays and 6.8 if it grows. The after-table's 1.2–7 assumed a growing sequence at every point.
- **Conclusion:** part of the 1a miss lies in the estimator's response, not the singularities. That part is a factor of 2.5 for $d_{\rm SOAP}$: the predicted drop is 1.8%, not 0.7%. Still, no single fixed type reproduces all seven ratios. The rest needs the derivation below.
- **Consequence for 1b, already from F-est:** at an isolated −1/2 branch point exactly on the edge, $\hat\rho$ reads 1.050 at order 24 and 1.032 at order 32. So the 1a acceptance test "$\hat\rho\ge1$ at 24 and 32" accepts points up to about 3–5% beyond the edge in step size.

## 2. The planned derivation

### 2.1 Setting and standing hypotheses
- **Model class (general, labelled):** pre-LayerNorm transformer blocks. Each block is LN → single-head causal softmax attention → residual add → LN → MLP with tanh → residual add, followed by a final LN and a linear read-out. Real weights $\theta$ and real direction $u$; LayerNorm with $\epsilon>0$ (here $10^{-6}$). Everything below holds for any width, depth, sequence length and vocabulary of this class. Where a statement uses the bench's numbers (D = 48, MLP width 192, T = 32, V = 256, 2 blocks), it is labelled **[bench]**.
- **Sources:** as BEST_STEP Theorem 3: tanh poles, softmax-denominator zeros and LayerNorm-variance zeros, one per operation per data point. I use Theorem 3.1 (homogeneity) and 3.2 (radius $\ge1/\max_ur_u$). I do **not** assume G′ (Theorem 3.3). Lemma L2 below shows G′ can fail for tanh and softmax sources in this class.
- **The coefficients' norm aggregates independent functions.** Sequences do not interact in the forward pass, so $n_k^2=\sum_{s\le N}\sum_{t,v}c_{k,s,t,v}^2$ is a sum over $N$ sequences of the squared coefficient norms of separate real-analytic functions. Each sequence has its own singularities.

### 2.2 Statements to prove (with planned marks)

**L1 [exact] Conjugate symmetry; no real singularity.**
- Each read-out entry is real on the real segment. Its continuation has no real singularity: LN variances are $\ge\epsilon>0$ on reals, softmax denominators are $>0$, and tanh is entire on $\mathbb R$.
- So every singularity is non-real and comes with its conjugate, and $c_{k,i}=2\,\mathrm{Re}\sum_\sigma(\dots)$.
- For one conjugate pair $(\eta_\sigma,\bar\eta_\sigma)$ of type $\gamma$ with amplitudes $a_{i\sigma}$: $\sum_ic_{k,i}^2\propto k^{2\gamma-2}|\eta_\sigma|^{-2k}\,\big(S_\sigma+\mathrm{Re}(Q_\sigma e^{-2ik\theta_\sigma})\big)$, with $S_\sigma=\sum_i|a_{i\sigma}|^2$ and $Q_\sigma=\sum_ia_{i\sigma}^2$.
- The **coherence** $\kappa_\sigma=|Q_\sigma|/S_\sigma\in[0,1]$ sets the depth of an oscillation of period $\pi/\theta'_\sigma$ in $k$, where $\theta'_\sigma$ is the angle of $\eta_\sigma$ to the real axis, taken in $(0,\pi/2]$.
- At $\kappa=1$, $n_k$ has zeros ("dips").

**L2 [exact; hypothesis $A\neq0$ below] A LayerNorm after a residual-stream pole removes the pole and creates a close pair of square-root branch points.**
- Let the residual stream have a simple pole, $h(\eta)=h_{\rm reg}(\eta)+a/(\eta-\eta_0)$, with $a\in\mathbb C^{D}$. This is what a tanh pole in an MLP, or a softmax-denominator zero in attention, puts into $h$. Let $\tilde a$ be $a$ centred over features, $\varepsilon=\eta-\eta_0$, and $c_{\rm reg}$ the centred $h_{\rm reg}$.
- Then $\mathrm{LN}(h)=(\tilde a+\varepsilon c_{\rm reg})/\sqrt{Q(\varepsilon)}$, with $Q(\varepsilon)=A+2B\varepsilon+C\varepsilon^2+O(\varepsilon^3)$, $A=\mathrm{mean}(\tilde a^2)$, $B=\mathrm{mean}(\tilde a\,c_{\rm reg})$ and $C=\mathrm{mean}(c_{\rm reg}^2)+\epsilon$, all evaluated at $\eta_0$.
- So if $A\neq0$ (for a tanh or softmax pole, $\tilde a$ is a real vector times one complex scalar, so $A\neq0$ whenever $\tilde a\neq0$), the LN output is **analytic at $\eta_0$**.
- Its singularities near $\eta_0$ are the zeros $\varepsilon_\pm$ of $Q$. These are square-root branch points of exponent −1/2 at distance about $|A/C|^{1/2}$ from $\eta_0$. Leading local form: $[(1-\eta/\eta_+)(1-\eta/\eta_-)]^{-1/2}$. Its coefficients are exactly $P_k(x)(\eta_+\eta_-)^{-k/2}$ (the Legendre generating function), with $x=(\eta_++\eta_-)/(2\sqrt{\eta_+\eta_-})$.
- **Crossover order** $k^*:=1/|\zeta|$, with $x=\cosh\zeta$, so $k^*\approx2|\eta_0|/|\eta_+-\eta_-|$:
  - for $k\ll k^*$ the pair acts like a simple pole at the geometric-mean modulus (prefactor exponent $\alpha_{\rm eff}=0$);
  - for $k\gg k^*$ it acts like the nearer branch point ($\alpha=1/2$), with beats of period about $\pi k^*$ when the two moduli are close.
- **Consequences:**
  - in this class every path from a tanh or softmax pole to the read-out passes through a LayerNorm (pre-LN blocks and the final LN), so **no tanh or softmax pole is a singularity of the read-out**;
  - the read-out's singularities are LayerNorm-variance zeros, including these induced pairs, and what lies downstream of them (L3);
  - so G′ fails at any $d$ whose maximal source is a tanh or softmax pole with no induced zero inside its disc. This is consistent with BEST_STEP §8, which lists G′ beyond one hidden layer as not proved.
- **[bench] order of magnitude, labelled as an estimate only:** with init-scale weights, $|\varepsilon_\pm|/|\eta_0|\approx\mathrm{rms}(\tilde w_{2,j})/(\sigma_h\kappa_j)$, about 0.03–0.04, so $k^*\approx30$. That is the range where 24→32 was measured. The derivation computes it from $\theta_{150}$ only in the optional step 3b (§5).

**L3 [exact for the local form; open for what lies downstream] An inner-LN branch point that reaches the read-out.**
- *Through the residual stream into the final LN:* an inner LN output with a −1/2 branch point at $\eta_1$ gives $h=b(\eta-\eta_1)^{-1/2}+\text{analytic}$. Then $\mathrm{LN}_f(h)$ is analytic in $(\eta-\eta_1)^{1/2}$ and bounded, a **+1/2-type** point, with coefficients of order $k^{-3/2}$ ($\alpha=3/2$).
- *Through a later softmax or tanh* (scores $\propto a a^\top$ get a pole; tanh or exp of a singular input): singularities accumulate at $\eta_1$ (essential type, BEST_STEP Theorem 3.3's example). **[open]:** no transfer theorem applies. The derivation states the hypothesis **H-far**, that no such point lies within a factor $e^{g}$ of the nearest modulus. It is tested in C1–C2: H-far fails where the profile is neither monotone nor of the L1 oscillation form.

**Catalogue (the derivation fills in the proofs).** The rows are the source types; the columns are what each becomes at the read-out, its coefficient exponent $\alpha$ in $n_k\sim k^{-\alpha}\rho^{-k}$, and the mark.

| Source (Theorem 3) | At the read-out | $\alpha$ | Mark |
|---|---|---|---|
| final-LN variance zero, simple | −1/2 branch point | 1/2 | exact |
| tanh pole (any block) or softmax-denominator zero, through a later LN | pair of −1/2 points (L2), Legendre form | 0 → 1/2 across $k^*$ | exact, $A\ne0$ |
| inner-LN variance zero, through the residual stream into the final LN | +1/2 point (L3) | 3/2 | exact (local form) |
| inner-LN variance zero, through a later softmax or tanh | accumulation point | none | open (H-far) |
| two LN zeros coalescing (double zero) | pole-like | 0 | exact (limit of L2) |

**T1 [exact given the quoted transfer theorem; hypothesis H-iso]** Under H-iso the leading asymptotics are
$$c_{k,i}=\sum_{\sigma}a_{i\sigma}\frac{k^{\gamma_\sigma-1}}{\Gamma(\gamma_\sigma)}\eta_\sigma^{-k}\big(1+O(1/k)\big)+O\big((\rho e^{g})^{-k}\big),$$
and hence a closed form for $n_k^2$ as a sum of non-oscillating terms, L1 oscillation terms and cross terms.
- H-iso: within $|\eta|<\rho e^{g}$ there are finitely many singularities, all from the catalogue's algebraic rows, and the function is Δ-analytic. Here $\rho$ is the nearest modulus and $g>0$ the gap parameter.
- The transfer theorem (Darboux / Flajolet–Odlyzko) is quoted, as BEST_STEP quotes Cauchy–Hadamard.
- **[truncation: leading terms; parameters: the gap $g$ and the $O(1/k)$ corrections]**, both stated per case.

**T2 [exact] How the estimator responds (no asymptotics needed):**
- (a) The least-squares slope over integer points $[a,b]$ is a weighted mean of first differences, $\sum_{j=a+1}^b\omega_j\,\Delta y_j$, with $\omega_j\propto(j-a)(b-j+1)\ge0$.
- (b) If $y_k=\log n_k$ is convex, then $\log e_k=\max(y_{k-7},y_k)$, which is again convex.
- (c) **Monotonicity and an upper bound.** Suppose $y$ is convex on $[\lfloor(K_1+1)/2\rfloor-7,\,K_2]$ and $K_2>K_1$. The window weights have a monotone likelihood ratio, so the larger window's weights dominate stochastically. Hence $\hat\rho_{K_2}\le\hat\rho_{K_1}$. If $y$ is convex on $[\cdot,\infty)$, then $\hat\rho_K\ge\rho$ for every $K$. **On this class the root test at finite order overestimates $\rho$:** $\hat\rho_K<1$ certifies that the point is outside $R$, and $\hat\rho_K>1$ does not certify that it is inside.
- (d) **Class H-lc:** $n_k^2=\sum_jW_jr_j^{2k}k^{-2\alpha_j}$ with $W_j\ge0$ and $\alpha_j\ge0$ is log-convex (a sum of log-convex terms). Every non-oscillating catalogue row has $\alpha\ge0$, so (c) applies to the non-oscillating part. A pole of order $\ge2$ ($\alpha<0$) would reverse the sign; it is not in the catalogue generically.
- (e) Exact bias for the single-term model: the F-est table, extended to $K_{\rm rt}$ = 48, 64, 96, 128.
- (f) Oscillation (L1 with $\kappa>0$): a bound on the envelope's residual modulation as a function of $\theta'$ and $W$. The envelope covers the dips when $\pi/\theta'\le W$. For a tanh pole, $\theta'\approx\arctan(\pi/(2|z_0|))$, so this needs $|z_0|\lesssim3.8$ when $W=8$. Also a bound on the resulting slope error, of order (amplitude of the modulation)/(fit length), with either sign. This is the only mechanism in the catalogue that can give a ratio above 1, as pcg2's does.
- (g) Two competing terms (two sequences, or the two members of an L2 pair): $\log\hat\rho_K$ moves from the weighted-mean rate to the nearest one. This gives the drift as a function of $K$ for a gap $g$ and a weight ratio $w$; the crossover is at $K\approx\ln w/(2g)$, and the total drift is at most $g$. When the term with the larger rate carries much less weight (one sequence of $N$ against the bulk), $\ln w$ grows like $\ln N$. That predicts more drift on $F$ (N = 2048) than on $D$ (1024) along the same direction (measured: 6.4% against 4.4%; known already, so it is a consistency requirement, not a prediction).

**T3 (follows from T1 and T2): $K_{\rm rt}$, window and fit range as stated parameters.**
- The estimator family is $E(K_{\rm rt};W,f,M)$: window $W$; fit range $[\lfloor f(K_{\rm rt}+1)\rfloor,K_{\rm rt}]$; model $M$, one of:
  - **E1** the current linear fit;
  - **E2** a fit with $(1,k,\log j_k)$ through the envelope-selected points $(j_k,\log n_{j_k})$, with $\alpha$ free;
  - **E3** two-order extrapolation, $\log\rho\approx(s_{K_2}\log\hat\rho_{K_1}-s_{K_1}\log\hat\rho_{K_2})/(s_{K_2}-s_{K_1})$, exact for one type in one envelope regime.
- The current choice is $E(\cdot;8,\tfrac12,\mathrm{E1})$.
- For each case of T1 the derivation gives a bias bound $\beta(K_{\rm rt};W,f,M)$ on $|\log\hat\rho-\log\rho|$, and a stability bound $|\log\hat\rho_{K}-\log\hat\rho_{K'}|$.
- **$K_{\rm rt}$ is the least order with $\beta\le\ln1.01$ at every 1a point**, under that point's derived case. It is reported for each estimator, together with:
  - $W\ge\pi/\theta'_{\min}$, where $\theta'_{\min}$ is the smallest pair angle in the derived case;
  - $f$;
  - **the stage 1b margin** $\delta(K_{\rm rt})=\beta+$ the measured stability spread.
- Mark: [truncation: finite $K_{\rm rt}$; parameters $K_{\rm rt},W,f$; the bias bound holds under H-iso, H-far and H-lc, each checked per point].

### 2.3 What is not claimed, and the overlap with A1-T-rootlin
- Nothing here questions $R$. Every statement is about $\hat\rho$ as an estimator of the Cauchy–Hadamard limsup.
- L2 bears directly on A1-T-rootlin. It implies that the root-test-to-linearised ratio can have either sign: one member of an induced pair inside $|\eta_0|$ makes $R$ smaller than the linearised estimate, and both outside make it larger. I will not do A1-T-rootlin's measurements or predictions. The lemma goes to `theory/inbox/`, where that task can cite it once it is audited. The main agent should tell A1-T-rootlin's worker.
- BEST_STEP §8 (membership at $\rho=1$ with a branch point is undecided) stays as it is. 1b must therefore stay strictly inside, $\hat\rho\ge1+\delta$; this task supplies $\delta$.

### 2.4 Deliverables of the derivation step (when asked)
1. `theory/inbox/2026-11-28_HHMM_worker_A1-T-asym-derivation.md`: L1–L3, T1–T3, with statements, proofs, hypotheses and marks; the catalogue; and the exact $s_K$ table for $K_{\rm rt}$ = 16…128.
2. `active/inbox/…_worker_A1-T-asym-predictions.md`: the per-point predictions in §3 and §5, written **before** the check runs. Its md5 is recorded in the check log.
3. `bench/a1tasym_check.py` (numpy only) and, only if §5 is triggered, `bench/a1tasym_hi.py` with `bench/run_a1tasym_hi.sh`. Each gets a full independent audit before it runs (USER_RULES A2).

## 3. The check against the 12 saved norm vectors (rules fixed now, before any data are seen)

**Protocol.**
- The main agent runs `a1tasym_check.py` once, through `bench/runq.sh` (command in §6). The script reads the vectors itself.
- I see no vector before the predictions file (item 2 of §2.4) is committed. After the run I see the check log.
- "The 7 points" are the length-33 vectors listed in `results.json` `records[].norms_file` (order 32): $d_{\rm SOAP}$ on $D$ and on $F$; the `lbmin` and pcg2 starts; the three check-1 points. The length-25 vectors are used only in C0.

**C0. Integrity (must pass, or stop and report to the knowledge admin).**
- The md5 of every vector equals `results.json`.
- Every length-25 vector equals the first 25 entries of the length-33 vector of the same point to relative $10^{-12}$ (if a point has both).
- `rootR.radius_from_norms` on each vector reproduces the logged $\hat\rho_{24}$ and $\hat\rho_{32}$ to $10^{-10}$.

**C1. Envelope regime (tests F-est and T2(b); exact prediction).**
- For each point and each $k$ in the two fit ranges, the script reports which index $j_k$ the envelope selects.
- **Prediction:**
  - $d_{\rm SOAP}$ ($D$, $F$): $j_k=k-7$ at every $k$, unless a dip falls in the window (L1, $\kappa>0$);
  - check-1 points: $j_k=k$ at every $k$;
  - `lbmin` and pcg2: mixed.
- **Pass:** $j_k=k-7$ (or $j_k=k$) at $\ge$90% of the $k$ in the fit range for each of the 5 points named. A miss is reported per point. It is not fatal for C3.

**C2. Profile in $K_{\rm rt}$ (tests T2(c) and the H-lc and L1 split).**
- For each point the script computes $\hat\rho_{K'}$ for $K'$ = 20, 21, …, 32 (13 values, all from prefixes of the same vector), and the second differences of $\log e_k$ for $k$ = 3…32.
- **Prediction rule:**
  - A point in H-lc has $\hat\rho_{K'+1}\le\hat\rho_{K'}(1+10^{-3})$ at all 12 steps.
  - A point whose case is L1-oscillating has at least one rise above $10^{-3}$, with the rises spaced about $\pi/\theta'$ apart.
  - The predictions file assigns each point to one of the two, from the derivation and before the data. My expectation now: H-lc for $d_{\rm SOAP}$ $D$/$F$, `lbmin` and the three check-1 points; oscillating for pcg2.
- **Pass:** $\ge$6 of 7 points behave as assigned.

**C3. The 24→32 ratios as an out-of-sample prediction (the task file's item 2).**
- *Fit (fully fixed now).* For each point, use only $n_0..n_{24}$. Fit $y_k=\log n_k$ on $k$ = 8…24 (17 values) by least squares in $y$, with each of:
  - **M0** (the 1a assumption): $a+bk-\tfrac12\log k$;
  - **M1** (one singularity of unknown type, T1): $a+bk-\alpha\log k$, with $\alpha$ clipped to $[0,\tfrac32]$ (the catalogue's range);
  - **M2** (an L2 pair, incoherent): $\log A+\log|P_k(\cosh\zeta)|-k\log R$. $\zeta=u+iv$ on the grid $u\in[0,0.30]$, $v\in[0,0.50]$, step 0.005. $(\log A,\log R)$ by linear least squares at each grid point. $P_k$ by the three-term recurrence;
  - **M3** (two competing −1/2 terms, T2(g)): $n_k^2=k^{-1}(A_1e^{2b_1k}+A_2e^{2b_2k})$. $(b_1,b_2)$ on the grid $b_{\rm M0}\pm0.30$, step 0.002. $(A_1,A_2)\ge0$ by non-negative least squares on $n_k^2$ with weights $n_k^{-4}$.
- *Selection:* BIC $=17\ln(\mathrm{RSS}/17)+p\ln17$, with $p$ = 2, 3, 4, 4. M0 is always reported as the baseline.
- *Predict:* $\hat n_{25..32}$ from the selected model, and $\hat\rho_{32}^{\rm pred}$ = `radius_from_norms`(measured $n_0..n_{24}$, predicted $\hat n_{25..32}$). The predicted ratio is $\hat\rho_{32}^{\rm pred}/\hat\rho_{24}$, with $\hat\rho_{24}$ measured.
- **Pass rule:**
  - *per point:* $|\ln(\text{ratio}^{\rm pred})-\ln(\text{ratio}^{\rm meas})|\le\max(0.30\,|\ln\text{ratio}^{\rm meas}|,\ 0.004)$;
  - *overall:* pass at $\ge$6 of the 7 points, **and** the selected model's $\sum(\ln\text{error})^2$ is below half of M0's.
  - Also reported: per-point RMS error of $\log\hat n_{25..32}$, the selected model and its parameters ($\alpha$; $k^*=1/|\zeta|$; the gap $b_1-b_2$ and the weight ratio).
- *What C3 tests:* that the forms the theory allows, identified from orders ≤ 24, carry the drift to order 32. A drift whose crossover lies beyond order 24 is invisible in $n_{\le24}$, and C3 then fails. That is a correct outcome; it is decision branch D3.

**C4 (optional; needs the main agent's agreement, since this input is not in the brief).**
- **Input:** the 1a full coefficient array for $d_{\rm SOAP}$ on $D$ at order 32 (`coeffs/d_soap_D_K32_full.npy`, about 2.2 GB).
- **Computed:** per-sequence and per-(sequence, position) shares of $n_{32}^2$; per-sequence $\hat\rho_{32}$; the coherence $\kappa$ of L1 at the top (sequence, position).
- **Distinguishes** "one L2 pair dominates" (top-1 (sequence, position) share $\ge$0.5, and per-sequence $\hat\rho$ of the top sequence within 1% of the aggregate) from "competing sequences" (top-1 share < 0.2). Prediction to be written in the predictions file.
- **Cost:** numpy on the login node CPU, about 1–2 min (reading 2.2 GB).

## 4. Numeric expectations now (charter §9; the scored predictions come from the derivation, §2.4 item 2)
- **F-est (exact, already derived):** see the table in §1. For $\alpha=\tfrac12$ the approximate $s_K$ at higher orders are:
  - $K_{\rm rt}$ = 48: 0.0286 (growing) / 0.0361 (decaying);
  - 64: 0.0215 / 0.0254;
  - 96: 0.0143 / 0.0160;
  - 128: 0.0107 / 0.0116.

  So with E1, an isolated −1/2 point needs $K_{\rm rt}\approx$ 70–80 for a 1% bias, and an $\alpha=\tfrac32$ point needs above 128. The exact values will be in the derivation.
- **Expected case per point** (my expectation, about 60% each):
  - $d_{\rm SOAP}$ ($D$, $F$): an L2 pair from a tanh1 pole, near crossover ($k^*$ about 20–60), plus competing sequences on $F$ (larger $\ln N$);
  - `lbmin`: competing terms with crossover in 24–32;
  - pcg2: past crossover, L1 oscillation, ratio within ±1% of 1;
  - check-1 points ($\hat\rho\approx0.2$, far outside): many active sources, competing terms.
- **C3:** expected to pass at 5–7 of 7 points (I put about 50% on an overall pass). The failure most likely to occur is `lbmin`, if its crossover lies beyond order 24.
- **$K_{\rm rt}$:** expected above 32 for 1% at the 1a points. My expectation: 64–128 with E1; 48–64 with E2 or E3 (except pcg2, already stable). $\delta$ at that order: about 1–3%.
- **Higher order, if run (§5):**
  - $\hat\rho_{128}$ expected at: $d_{\rm SOAP}$ $D$ 2.33–2.43, $F$ 2.30–2.43; `lbmin` 0.84–0.91; pcg2 0.83–0.85; check-1 points 0.19–0.20;
  - $\hat\rho_K$ nonincreasing from 32 to 128 at the H-lc points;
  - $|\hat\rho_{96}/\hat\rho_{128}-1|\le1\%$ with E2 at $\ge$6 of 7 points.

## 5. Conditional higher-order confirming measurement (only if the derived $K_{\rm rt}>32$)

**Purpose.** Check the derived $K_{\rm rt}$, $W$, $f$ and estimator at the 1a points, at orders never measured. It is a diagnostic readout that changes nothing in a method (USER_RULES A16).

**Points (8 root tests, all along saved directions at $\theta_{150}$; $\theta$ and the directions are read from `$SCRATCH/hn_logs/bso_A1s1a_pilot/tensors/`):**
1. `d_soap` on $D$ (1024 sequences, seed 31001);
2. `d_soap` on $F$ (2048 sequences, seed 31002);
3. `start_lbmin` on $D$;
4. `start_pcg2` on $D$;
5–7. the three check-1 points on $D$ (`run_<name>_chk1`, with the names exactly as in `results.json`).

$\theta$ is `theta_150.pt`, the float64 cast. The sets are redrawn with the 1a draw and seeds; that they are the same sets is checked by item (i) below.

**Orders.** One series per point to $K_{\max}=\max(128,K_{\rm rt}^{\rm derived})$. The coefficients do not depend on the truncation, so every lower $K_{\rm rt}$ (24, 32, 48, 64, 96, 128) is read from prefixes of the same series. If the derived $K_{\rm rt}>128$, $K_{\max}$ is re-projected before the run and audited as a delta.

**Saved:** the norm vectors, plus per-(sequence, position) squared norms per order ($(K_{\max}+1)\times N\times T$ float64; 34 MB per $D$ test, 68 MB for $F$; about 0.3 GB in total). No full arrays.

**Built-in checks:**
- (i) **Reproduction:** the first 33 entries of each new vector equal the saved 1a order-32 vector to relative $10^{-12}$.
- (ii) **Rounding floor** (BEST_STEP Theorem 3.1, $c_k(sd)=s^kc_k(d)$): on the first chunk of 256 sequences of $D$, $|n_k(2d_{\rm SOAP})/(2^kn_k(d_{\rm SOAP}))-1|\le10^{-10}$ for all $k\le K_{\max}$. Predicted $\le10^{-12}$.
- (iii) Every $\hat\rho$ is reported both by `rootR.radius_from_norms` (E1) and by the derived estimator.

**Cost.**
- Time per test, from the pilot's 1.4 s (order 24) and 2.1 s (order 32) at $N$ = 1024, fitted as $a+b(K+1)^2$: 25.6 s at order 128 ($N$ = 1024) and 51 s on $F$.
- Total: 6 × 25.6 + 51 + about 13 (check ii) + about 30 (start-up) ≈ 4 min. Range 3–15 min if the Python-loop overhead grows faster than $K^2$.
- Smoke (USER_RULES A9: the exact command, with YSMOKE=1): one chunk at order 128 plus check (i) on `d_soap` $D$, about 40 s.
- Flops are not needed for the decision. The script logs them.

**Memory.**
- Estimate at chunk 256, float64: about 90 MB of live series per order (the residual stream, attention and MLP lists, and the read-out), so about 12 GB at order 128. With temporaries and allocator overhead, 15–25 GB.
- The smoke logs `torch.cuda.max_memory_allocated`. If the peak exceeds 60 GB, the chunk is halved to 128 and the smoke repeated.
- Disk: about 0.3 GB on `$SCRATCH`.

**Where:** one login node with an A100 (the pilot used login39, A100 80GB PCIe), through `bench/runq.sh`, after `bench/check_repro.sh` prints REPRO OK on that node (charter §9). The main agent runs it under the owner's compute rules, asking first as those rules require. I never run anything.

**Provenance:** the same pattern as `run_a1s1a.sh`: commit and clean tree, md5s of every imported file, START/END blocks, an abort if `$YOUT` is not empty, and the md5 of the predictions file in the log.

## 6. Commands (for the main agent; scripts written in the derivation step and audited first)

Check (C0–C3; numpy on CPU, seconds; C4 only if agreed):
```
cd ~/Pushforward_hardness/bs_optimizer/bench
mkdir -p $SCRATCH/hn_logs/bso_A1Tasym_check
./runq.sh A1Tasym_check shifter --image=nersc/pytorch:26.01.01 python -u a1tasym_check.py \
  --pilot $SCRATCH/hn_logs/bso_A1s1a_pilot --pred ../active/inbox/<predictions file> \
  --out $SCRATCH/hn_logs/bso_A1Tasym_check > $SCRATCH/hn_logs/bso_A1Tasym_check/check.log 2>&1
```
Higher order (only if §5 is triggered; smoke first, then the run into a new, empty directory):
```
cd ~/Pushforward_hardness/bs_optimizer/bench
YOUT=$SCRATCH/hn_logs/bso_A1Tasym_hi_smoke YIN=$SCRATCH/hn_logs/bso_A1s1a_pilot YKMAX=128 YCHUNK=256 YSMOKE=1 \
  ./runq.sh A1Tasym_hi_smoke bash run_a1tasym_hi.sh
YOUT=$SCRATCH/hn_logs/bso_A1Tasym_hi YIN=$SCRATCH/hn_logs/bso_A1s1a_pilot YKMAX=128 YCHUNK=256 YSMOKE=0 \
  ./runq.sh A1Tasym_hi bash run_a1tasym_hi.sh
```

## 7. Pre-run checklist (charter §6)
- **Objects compared:** $\hat\rho_K$ (an estimator, a truncation) against itself at other orders and against the derived asymptotic forms. The reference ($\rho$, the Cauchy–Hadamard limsup) is never computed exactly. It is bounded through T2(c) and estimated at higher order. No stand-in is given a theory name.
- **Series orders:** read-out coefficients of orders 0–32 (check) and 0–128 (§5). Every order is a parameter.
- **Predicted results:** §4, and the predictions file (written before the check).
- **Cost:** check, seconds; C4, about 2 min CPU; §5, about 4 min on a GPU (range 3–15 min) plus a 40 s smoke.
- **What would change the next step:** the decision rule (§8).

## 8. Decision rule: what each outcome means for the stage 1b contract
- **D1. C0–C3 pass and the derived $K_{\rm rt}\le32$:** 1b uses $K_{\rm rt}$, $(W,f,M)$ and $\delta$ from T3 as stated parameters, with no further measurement. Feasibility is $\hat\rho\ge1+\delta$. Infeasibility is certified by $\hat\rho_K<1$ at any $K$ (T2(c)) at points whose C2 profile is H-lc.
- **D2. C0–C3 pass, the derived $K_{\rm rt}>32$, and §5 confirms** (with the derived estimator, $|\hat\rho_{K_{\rm rt}}/\hat\rho_{K_{\max}}-1|\le1\%$ at $\ge$6 of 7 points, and the H-lc points nonincreasing in $K$): as D1, at the confirmed $K_{\rm rt}$. 1b then re-projects its cost (each root test at $K_{\rm rt}$ costs about $a+b(K_{\rm rt}+1)^2$ s; at $K_{\rm rt}$ = 64, about 6.8 s at $N$ = 1024). The edge along a ray uses Theorem 3.1 rescaling plus one confirming test.
- **D2′. §5 does not confirm** (drift above 1% persists between 96 and 128 at some point): no order up to 128 certifies 1% there with the root test alone. Reported to the owner with the measured spreads and three options: (i) a larger $\delta$, stated as a number; (ii) an independent lower bound on $\rho$ from BEST_STEP Theorem 3.2 with exact (not linearised) source roots, which would be a new theory task, not part of this one; (iii) higher orders. The owner decides; nothing is chosen here.
- **D3. C3 fails** (or C1 or C2 contradict the assigned cases): the derived forms do not explain the measured drift. M2 stays open, and charter §6 applies: the miss is explained before anything else runs. A revised derivation (contract v2, a delta audit) comes next. §5 runs only if the owner approves it as a diagnostic readout. 1b does not take a $K_{\rm rt}$ from this task.
- **D4. C0 fails:** stop. The knowledge admin checks the pilot's files. Nothing is derived from them.
- **In every branch,** the facts about SOAP's own step ($\hat\rho$ of $d_{\rm SOAP}$ at higher order, on $D$ and $F$) go to `knowledge/inbox/` as a fact, labelled 1 seed, 1 state, preliminary. Statements about the estimator and the catalogue go to `theory/inbox/`. The rest goes to `active/inbox/`.

## 9. What "done" means, and how it is verified (charter §9)
- **Done (this task):**
  - the derivation is submitted to `theory/inbox/` with marks;
  - the predictions file is committed before the check;
  - C0–C3 (and C4 if agreed) have run, with the verdict written;
  - $K_{\rm rt}$, $W$, $f$, $M$ and $\delta$ are stated as parameters with their bounds;
  - §5 has run if triggered;
  - the decision branch is named.
- **Verified by:**
  - the theory admin's audit of the derivation (proofs, marks, hypotheses);
  - the pre-registered C1–C3 rules, applied by a script audited before it runs;
  - §5's reproduction and rounding checks;
  - the four-admin audit of this contract.

  I do not grade my own work.

## Lookups
- **Theory relied on:**
  - BEST_STEP Theorem 1.1: $R$ iff radius >1, or =1 with convergence. Hypotheses: an analytic network, which holds (tanh, softmax and LN with $\epsilon>0$).
  - Theorem 3.1: homogeneity, used for the rounding check and for rescaling along a ray.
  - Theorem 3.2: radius $\ge1/\max_ur_u$. It holds as stated (no G′ needed).
  - Theorem 3.3: not used. G′ is not assumed, and L2 shows it can fail here, consistent with §8.
  - Theorem 5: the explicit $\mathcal D$ by Cauchy–Hadamard, the object $\hat\rho$ estimates.
  - §8: membership at $\rho=1$ at a branch point is undecided, hence the strict margin $\delta$.
  - DESIGN O5 and `series.py`: the linearised per-source rates, used only as labelled estimates for naming sources, never as $R$ [truncation: source inputs linearised].
  - TOOLS: nothing used.
  - Quoted standard results: the Darboux / Flajolet–Odlyzko transfer theorem; log-convexity of sums of log-convex sequences; least squares as a weighted mean of differences.
  - **New mathematics to submit:** `theory/inbox/2026-11-28_HHMM_worker_A1-T-asym-derivation.md` (L1–L3, T1–T3). Until it is audited and merged, nothing in 1b rests on it. The 1b contract depends on it, and that dependency is marked.
- **Facts used:**
  - F10 and F12 (measured; 1 seed, 1 state, preliminary): the 24 and 32 $\hat\rho$ values and the linearised top sources, used only as known numbers to be explained, never fitted;
  - the common provenance of F10–F13: md5s, data seeds, float64;
  - F2 (history only; order 8 on a 32-sequence batch at another state; not comparable).

  **Facts this task will produce:** a SOAP fact ($\hat\rho$ of $d_{\rm SOAP}$ at orders up to 128 on $D$ and $F$, at θ_150; preliminary) if §5 runs. Estimator and catalogue statements go to `theory/`. The per-point case assignments and the C1–C3 verdicts go to `active/inbox/`.
- **Tried before:**
  - `closed/SUMMARY.md`: nothing on coefficient asymptotics or on the root-test order;
  - `active/ON_HOLD_2026-11-28.md` OH6: it needs the root test with the order as a parameter, which this task supplies;
  - the A1 stage 1a contract v5 and its result: the single-branch-point assumption that missed (M2);
  - A1-T-rootlin: overlap through L2. I do not take over its measurements. The lemma is shared through `theory/inbox/`, and the main agent coordinates.
  - F2: order 8 only.

  **What is different:** the first derivation of the coefficients' asymptotic form for this model class. The saved data are reused, not rerun (rubric R-H5). Orders above 32 have never been measured. **Why it can change the answer:** F-est alone already changes the 1a prediction by a factor of 2.5 for $d_{\rm SOAP}$, and it shows the 1a acceptance test reads an on-edge isolated branch point as 3–5% inside.
- **Movement history checked:** `STATUS.json` A1-T-asym (proposed 2026-11-28, no moves), A1 (next: "A1-T-asym first; then 1b contract"), A1-T-rootlin (proposed, no moves). **Stuck loop: no.**
