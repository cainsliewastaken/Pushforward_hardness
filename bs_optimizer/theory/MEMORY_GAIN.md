# The memory direction's gain estimator (P3): χ and its time averaging, distribution-free

Merged by theory admin instance t6, 2026-11-29, from `inbox/merged/2026-11-29_P3-worker_memory-gain-derivation-rev2.md` (md5 40f4edb71cadcb3b6a4463a3eb086494; worker for P3, contract `../active/inbox/merged/2026-11-29_active-admin_P3-memory-estimator-rev2.2.md`). Checks: `$SCRATCH/hn_logs/held/P3/p3_sim2.py` (md5 7fb84ed29b195b902af9bf2d98ba7c14), output `p3_sim2_output.txt` (md5 e0c8e238b99f4fe7bc9edb9bd2452d62). Its tables match the output, and `pi1_update` and `kurt` are taken from `bench/bso.py` by `ast`, so they are verbatim. Audit: `$SCRATCH/hn_logs/held/theory_admin6/P3_derivation_audit.md`.

**This header outranks the text below.** The admin corrections below are themselves to be checked by a separate calibrated theory instance (charter §9: the admin wrote them).

## What is merged, with its status
| Item (worker's numbering) | Status |
|---|---|
| §1 setting; $k_m=3+(\kappa_u-3)/m$; readings (a), (b) | merged [exact, w.r.]. **Correction A1:** §1's "χ is BEST_STEP Theorem 12's shrinkage" is read as "χ is DESIGN M3's per-direction gain, the weight-basis analogue of Theorem 12's shrinkage". It is not Theorem 12's per-kernel-mode χ_k (DESIGN.md line 3). Its affine form is the degree-1 truncation of Theorem 13. |
| Lemma 0 (i)–(iii) | merged [exact]; proofs checked |
| Theorem 1, (a), (c), unclipped remark | merged [exact; (a) at χ = 0, w.r.]; proofs checked (Hölder lower bound, Cauchy–Schwarz upper bound, $D=\nu_a\nu_b$, $\hat\chi=4t/(1+t)^2$) |
| Theorem 1 (b) | merged [exact, w.r.]. The three moment identities and $\mathbb ED^2/S^2=2(1+1/f)$ are checked. **Correction A2:** "Getting w < 0.05 needs $k_D>52$" should read $k_D>206$, since $\tfrac12\sqrt{2(1+1/f)/k_D}<0.05$ at f = 31 gives $k_D>206$. The worker's statement is true but not tight. |
| Proposition 2 | merged: the inequality is [exact] for the calls at `bench/bso.py` lines 264–265 ($r_n=\max(\mathrm{kurt}-1,0)\le N$); the regimes are [checked, not proved] |
| Theorem 3 (i), (ii), (iii) | merged: (i) [exact]; (ii) [truncation: first order in $T^{-1/2}$, finite 4th moments; readings uncorrelated across steps at 4th order]; (iii) clip inequality [exact], $T_{\min}$ [first order]. The law-free values at χ = 0 are checked for both readings. |
| Theorem 3 (iv), drift | merged [first order]; $\dot\chi=\chi(1-\chi)(\dot{\ln\sigma^2}-\dot{\ln\varsigma^2})$ checked |
| Drift condition (item 2) | **Correction A3:** "if and only if" is replaced by "it suffices that" with the budget split, $T\ge T_{\min}(\varepsilon/2)$ and $\frac{T+1}2|\dot\chi|\le\varepsilon/2$. The clip term is an upper bound, and the two biases add, so the worker's "iff" with ε on each part is not proved. The split condition can be met only if $|\dot\chi|\le\varepsilon/(T_{\min}(\varepsilon/2)+1)$. $T^*$ [first order] is merged. |
| Current-reading coupling | **Correction A4:** to first order it is $(1-\chi)\big((k_\nu-1)-c\big)a_0$, since the worker's formula drops the $\hat\varsigma^2_t$ term; at χ = 0 that is $2a_0$ for any law. The "+0.05 at T = 30" is not reproduced (EMA $a_0=2/31$ gives 0.13; $a_0=1/30$ gives 0.067) and is not merged. The conclusion stands: exclude the current reading. |
| Corollary 4 | merged [first order], with **Correction A5:** the criterion is "resolve χ to relative error 1" (sd $<\chi$) and lag $<\chi$; other criteria scale $N_{\rm eff}$ accordingly |
| Theorem 5 | merged [exact, second moments, predictable scalar g]. **Correction A6:** strike "and has no averaging lag". The target $g^*$ is per step, but its estimate is time-averaged (§7 lists the lag). Basis invariance holds for an orthogonal basis. |
| Proposition 6 | merged [first order]; $N_{\rm eff}:=v/v_{\rm pool}$ is a definition |
| Theorem 5W (§10, merged 2026-11-30 by theory_admin:tm) | merged [exact for the stated weighted objective; truncation: order 1, R dropped, kernel at θ; scalar gain per tensor]; the weighted pooled gain $g^*_W=\mathrm{tr}(WP)/\mathrm{tr}(WS)$, and the order-1 target $\mathrm{tr}(\Pi\tilde G^+P)/\mathrm{tr}(\tilde G^+G\tilde G^+S)$ for the design's preconditioner; source `inbox/merged/2026-11-30_1437_theory-admin-tm_weighted-pool-gain.md` (md5 8cf8999f13ac25fec7970b4a68f2e4c5), checked by a separate tm fork, CONFIRMED (`../active/gates/notes/MSEgap_theory.md`). Not χ_k; not a CE per-mode statement (BEST_STEP §8 L189); not an end-loss statement (L191); its bench claims (§10.4(b)) are hypotheses |
| BESTGAIN derivation (§11, merged 2026-11-30 by theory_admin:tm5, checked by theory_admin:tmB) | merged: BG1′ [exact, trivial]; per-realisation optimum g_r and its G-projection reading [exact for Φ₁, oracle scale, under H]; g° = argmax E[f], second-moment form [truncation: Jensen gap]; plug-in g_mf = g†·c/η*(a) [approximation, error not small]; two-sided-capped objective (cap2) [exact piecewise per realisation], J̄ kinked only at atoms of g_s; noisy-scale numerator [exact under H, ashr = 0]; zero-step bookkeeping; tmB corrections R1–R3 applied; source `inbox/merged/2026-11-30_1915_theory-admin-tm5_bestgain-derivation-rev2.md` (md5 6d0e2b56…). Not the best step; not χ_k; not L191/L189; §11.5 a reading (its k=100 reading and Net line contradicted at a shared prior by BESTGAIN rev 1.5; k=60 not supported; scope notes in §11.2 and §11.5, tm5 2026-12-01) |
| Theorem 7 | merged as [exact under: $\hat\chi_q=\chi_q+e_q$ with $\mathbb E[e_q\mid\chi_q]=0$, S-weighted moments; the plug-in $\hat\lambda$ is a truncation]. The worker's "any law" lacks these hypotheses. **OWNER QUESTION (deferred to any design that adopts it):** BEST_STEP §1 line 23, "No per-mode trust levels." λ is a computed per-tensor weight, not a tuned one. Whether a design may use it is the owner's reading, asked when a contract proposes it (R-H0p scope, 2026-11-29). |
| Degree m > 1; kernel modes | merged as stated ([open] parts, CE per-mode not proved) |
| §7 Recommendation for OH1 v4 | **design guidance, not theory:** it is for the OH1 v4 contract and its four audits. Its statements carry the marks of the items they rest on, as corrected above. |
| §8 summary; §9 scored predictions | merged as record; "Out of the theory" (§8, BEST_STEP §8 line 191) is kept |

**RULINGS (BEST_STEP) this file obeys:** line 23 "No distributional form (no Gaussian) is assumed." Every result is from moments; Gaussian numbers are only [illustration: Gaussian]. Line 21 "no partial sum is a result": m = 1 is labelled a truncation. Line 191: the end loss is excluded. Line 189: the per-mode CE form is excluded.

---

# P3 rev 2: the memory direction's gain estimator (χ and its time averaging), distribution-free

Worker for P3, 2026-11-29. Contract: `active/inbox/merged/2026-11-29_active-admin_P3-memory-estimator-rev2.2.md`, md5 d1e934449fb4b72b3765844ca0150507. For `theory/inbox/`; **nothing may rest on it until the theory admin has audited it**.

**Why rev 2.** BEST_STEP §1 (owner's ruling): "No distributional form (no Gaussian) is assumed. No per-mode trust levels."
- Rev 1, kept as `DERIVATION_rev1.md` (md5 fc5e309d9a45ed2e1f5506b1fd944cdd), rested several results on a Gaussian model.
- Rev 2 re-derives every item from moments of the per-point contributions $u_i$: BEST_STEP Theorem 11's exact batch moments, and Theorem 13's moment series.
- Gaussian numbers appear only in rows labelled **[illustration: Gaussian]**. They are not results.

**Marks.**
- **[exact]**: distribution-free, under the stated hypotheses only.
- **[exact, w.r.]**: distribution-free, for batches drawn with replacement (n → ∞). Sampling without replacement adds corrections of relative order |B|/n. These are given exactly by Theorem 11's falling factorials $(|B|)_r/(n)_r$, but are not written out here [truncation: |B|/n, parameter].
- **[truncation: first order in $T^{-1/2}$]**: a delta-method expansion. Its remainder order is stated. It needs finite moments of order 4.
- **[illustration: Gaussian]**: a number under a Gaussian law, for scale only.
- **[open]**.

**Scripts** (login05, CPU only; command `cd $SCRATCH/hn_logs/held/P3 && shifter --image=nersc/pytorch:26.01.01 python -u <script>`):
- `p3_sim.py`: the rev 1 Gaussian checks, now the illustration. md5 5a1437cee9ac3bdd460fd19528139c0c; output `p3_sim_output.txt` (md5 b597811faccecb76e26175fe91a197f1); 199 s.
- `p3_sim2.py`: the rev 2 non-Gaussian checks, 468 s, output `p3_sim2_output.txt`.
  - Finite populations of n = 4096 per-point values, from five laws: Gaussian, Laplace, Student-t3 (infinite 4th moment), sparse (97% zero, ±1 otherwise), and skewed (exponential − 1).
  - Batches of |B| = 32 drawn uniformly **without** replacement (Theorem 11's setting).
  - `pi1_update` and `kurt` taken verbatim from bench/bso.py (md5 567a977ac9d93cb6a6525179399a6761).

---

## 1. Setting, and what is a truncation

**One direction q** (DESIGN M3), step t:
- prior error $\tilde x=x-m^-$, with $\mathbb E[\tilde x\mid\mathcal I_{t-1}]=0$ and variance P;
- reading noise ξ, with mean zero given the targets and $\mathcal I_{t-1}$, and variance $\varsigma^2$;
- innovation $\nu=\tilde x+\xi$, with $S=\mathbb E[\nu^2\mid\mathcal I_{t-1}]=P+\varsigma^2$, and $\chi=P/S$;
- update $m^-+\hat\chi\nu$;
- effective weight $w=\mathbb E[\hat\chi\nu^2]/\mathbb E\nu^2$;
- excess error $\Delta=\mathbb E(\hat\chi\nu-\tilde x)^2-\mathbb E(\chi\nu-\tilde x)^2$.

**Per-point contributions.** For fixed targets, the reading is a batch mean $\frac1{|B|}\sum_{i\in B}u_i$ (Theorem 11, E1).
- $\sigma_u^2$ is the population variance of the $u_i$, and $\kappa_u=\mu_4/\sigma_u^4$ their kurtosis: a **measured input**, never a fixed value.
- Cumulants of independent sums add. So a mean of m iid values has kurtosis exactly $k_m=3+(\kappa_u-3)/m$ [exact, w.r.]. The "3" here is the identity $\mathbb EY^4=\kappa_4+3\sigma^4$, not a Gaussian assumption.

**Noise readings.** Both are unbiased for $\varsigma^2$ (M3a, E1).
- (a) Two halves (M3a): $\hat\varsigma^2=(r_a-r_b)^2/4$, so f = 1.
- (b) Within batch (Theorem 11 / E1): $\hat\varsigma^2=c_B\,s^2_B\,(n-1)/n$, so f = |B| − 1.

**The gain itself is a truncation.** χ is BEST_STEP Theorem 12's shrinkage under its hypothesis that the conditional mean is affine in the one reading. That is the **degree m = 1 truncation of Theorem 13's series** [truncation: degree m = 1].
- BEST_STEP §9 records "Theorem 13 exact at degree 3 (degrees 1–2 not enough)" in its verification. So m = 1 is a truncation of real consequence, not a formality.
- Also carried from the contract (M3, R-H3):
  - one scalar reading per direction;
  - off-diagonal covariance dropped (Theorem 5 does not need this);
  - basis fixed between refreshes (pf = 10);
  - pi1's persistence prior;
  - lamavg = pi1, which is not derived.
- No per-mode trust level is introduced. Every weight below is computed from moments, with no free constant.

**Hypothesis H_aff** (Theorem 12's affine hypothesis, used only where named): $\mathbb E[\tilde x\mid\nu,\hat\varsigma^2,\mathcal I_{t-1}]=\chi\nu$.

---

## 2. Lemma 0 [exact; second moments only]

**(i) Unclipped.** If $\hat\chi=1-\hat\varsigma^2/\nu^2$ and $\mathbb E[\hat\varsigma^2\mid\mathcal I_{t-1}]=\varsigma^2$, then $w=\chi$.
*Proof.* $\hat\chi\nu^2=\nu^2-\hat\varsigma^2$. ∎ This is the contract's reference result.

**(ii) Predictable gain.** If $\hat\chi_t$ is a function of $\mathcal I_{t-1}$ ("predictable"), then:
- $w=\mathbb E[\hat\chi_tS_t]/\mathbb ES_t$;
- $\mathbb E[(\hat\chi\nu-\tilde x)^2-(\chi\nu-\tilde x)^2\mid\mathcal I_{t-1}]=S(\hat\chi-\chi)^2$;
- clipping to [0, 1] never increases the excess.

*Proof.* For a fixed given $\mathcal I_{t-1}$, $\mathbb E[(a\nu-\tilde x)^2\mid\mathcal I_{t-1}]=a^2S-2aP+P$, because $\mathbb E[\nu\tilde x\mid\mathcal I_{t-1}]=P$ (M3). Clipping projects onto [0, 1], which contains χ. ∎

**(iii) Under H_aff, for any gain:** $\Delta=\mathbb E[(\hat\chi-\chi)^2\nu^2]$.

**Meaning.** M3's χ_t is predictable. E3's bias comes from replacing $\mathbb E[\nu_t^2\mid\mathcal I_{t-1}]$ by the current $\nu_t^2$, which couples the gain to the reading it multiplies. This holds for every law.

---

## 3. Item 1: the single-reading estimator (current reading; gain=pi1 as run)

**Theorem 1 [exact, any law, ς̂² unbiased].** For $\hat\chi=(1-\hat\varsigma^2/\nu^2)_+$, put $D=\nu^2-\hat\varsigma^2$. Then $\hat\chi\nu^2=D_+$, so
$$w=\tfrac12\Big(\chi+\frac{\mathbb E|D|}{S}\Big),\qquad\text{bias of }w=\tfrac12\Big(\frac{\mathbb E|D|}{S}-\chi\Big)\ge0\ \ (=0\text{ only if }D\ge0\text{ a.s.}),$$
$$\tfrac12\Big(\chi+\frac{(\mathbb ED^2)^{3/2}}{S\sqrt{\mathbb ED^4}}\Big)\le w\le\tfrac12\Big(\chi+\frac{\sqrt{\mathbb ED^2}}{S}\Big)$$
The lower bound is Hölder, the upper bound Cauchy–Schwarz.
- $\mathbb ED^2$ needs moments of order 4, and $\mathbb ED^4$ moments of order 8.
- Theorem 11 gives their noise part exactly.

*Proof.* $(1-\hat\varsigma^2/\nu^2)_+\nu^2=(\nu^2-\hat\varsigma^2)_+$; then use $x_+=(x+|x|)/2$ and $\mathbb ED=P$. ∎

**(a) Two halves [exact algebra].** $D=\nu_a\nu_b$, the product of the half-batch innovations. At χ = 0, with the halves iid given the targets [w.r.]:
$$w=\frac{(\mathbb E|\nu_a|)^2}{\mathbb E\nu_a^2}\in\Big[\frac1{k_a},1\Big],\qquad k_a=3+\frac{\kappa_u-3}{|B|/2}.$$
- So **w ≥ 0.05 at χ = 0 unless κ_u > 3 + 17|B|/2** (275 at |B| = 32). For every less heavy-tailed law, the decision's bound fails.

*Proof.* $\mathbb E|D|=(\mathbb E|\nu_a|)^2$ and $S=\mathbb E\nu_a^2/2$. Hölder gives $(\mathbb E|Y|)^2\ge(\mathbb EY^2)^3/\mathbb EY^4$. ∎

**(b) Within batch, at χ = 0 [exact, w.r., any law].** The three ingredients:
- $\mathrm{Var}\,\nu^2/S^2=2+(\kappa_u-3)/|B|$;
- $\mathrm{Var}\,\hat\varsigma^2/\varsigma^4=(\kappa_u-1)/|B|+2/(|B|(|B|-1))$;
- $\mathrm{Cov}(\nu^2,\hat\varsigma^2)/(S\varsigma^2)=(\kappa_u-3)/|B|$.

The $\kappa_u$ terms cancel:
$$\mathbb ED^2/S^2=2(1+1/f).$$
- So $w\le\frac12\sqrt{2(1+1/f)}=0.718$ at f = 31.
- Also $w\ge\frac12\sqrt{2(1+1/f)/k_D}$, with $k_D=\mathbb ED^4/(\mathbb ED^2)^2$ (an 8th-moment ratio, [open] as a number). Getting w < 0.05 needs $k_D>52$.

*Proof.* The first line is $k_m$. The second is the variance of the unbiased sample variance. For the third, $\mathrm{Cov}(\bar u^2,s^2)=(\mu_4-3\sigma^4)/m^2$, from $\mathrm{Cov}(\bar u^2,\sum u_i^2)=(\mu_4-\sigma^4)/m$ and $\mathrm{Var}\,\bar u^2=(\mu_4-3\sigma^4)/m^3+2\sigma^4/m^2$, with mean centred. ∎

**(c) The logged quantity, E χ̂ [exact, any law].** With halves, $\hat\chi=4t/(1+t)^2$ on $t=\nu_b/\nu_a>0$, and 0 otherwise. So $\mathbb E\hat\chi\le P(\nu_a\nu_b>0)$.
- This bound is ½ at χ = 0 for iid halves with $P(\nu_a>0)=\frac12$.
- Below the bound, E χ̂ is not fixed by finitely many moments.

**Unclipped.** w = χ [exact]. Δ contains $\mathbb E[\hat\varsigma^4/\nu^2]$, which no finite set of moments bounds [exact]:
- it is infinite when ν has a density positive at 0;
- with finite data it is finite, but set by the smallest |ν| over the batches.

**Checks** (§G1: without replacement, 1e5 batches; "identity" uses the sample $\mathbb E\hat\varsigma^2$):

| law | χ | reading | w | identity | bracket | k_a (1/k_a) | E χ̂ ≤ P(same sign) |
|---|---|---|---|---|---|---|---|
| Gaussian | 0 | halves | 0.635 | 0.632 | [0.34, 0.99] | 3.02 (0.33) | 0.366 ≤ 0.502 |
| Laplace | 0 | halves | 0.631 | 0.627 | [0.32, 1.00] | 3.16 (0.32) | 0.364 ≤ 0.500 |
| t3 | 0 | halves | 0.600 | 0.604 | [0.27, 0.99] | 3.75 (0.27) | 0.357 ≤ 0.497 |
| sparse | 0 | halves | **0.341** | 0.340 | [0.20, 0.99] | 5.05 (0.20) | **0.526** ≤ 0.705 |
| skewed | 0 | halves | 0.631 | 0.632 | [0.29, 1.00] | 3.26 (0.31) | 0.365 ≤ 0.499 |
| Gaussian | 0 | within | 0.490 | 0.490 | [0.19, 0.71] | | |
| sparse | 0 | within | 0.323 | 0.324 | [0.14, 0.72] | | |
| t3 | 0.3 | halves | 0.679 | 0.680 | [0.17, 1.33] | 4.61 | 0.403 ≤ 0.547 |
| sparse | 0.3 | within | 0.515 | 0.516 | [0.31, 1.24] | | |

- The unclipped w equals χ within ±0.008 for all five laws.
- **The Gaussian values (0.637 / 0.484) are not universal.** The sparse law gives w = 0.34 and E χ̂ = 0.53, because half-batches with no non-zero point share a sign.
- Every law exceeds the 0.05 bound by a factor of 6 or more.

**Proposition 2 (pi1's level-2 gain does not average) [exact inequality; which regime occurs depends on the law, checked, not proved].** In `pi1_update`, let $F_q=x_{q,t}/x_{q,t-1}$.
- **The κ = 1 regime.** If κ = 1 at step t−1 (the prior is the last reading, as at the first call), then
$$\kappa_t\ge1-\frac{N\,r_n}{\max_q(F_q-1)^2}\qquad(r_n\le N).$$
  - $F_q$ is a ratio of single readings at independent batches. Its mean, $\mathbb E\nu_t^2\,\mathbb E\nu_{t-1}^{-2}$, is large when a single reading has mass near 0.
  - Then κ stays at 1 and pi1 is Theorem 1's single-reading estimator.
- **The κ = 0 regime.** If instead the pooled kurtosis $r_n$ exceeds rel, κ = 0. The estimates then freeze at early readings, a fixed random gain per direction.
- **Proof** (κ = 1 inequality). rel is at least its largest term divided by N, and an uncentred sample kurtosis of N numbers is at most N. ∎
- **Checks with the code's function:**
  - Gaussian (§B), Laplace, t3 and skewed (§G3): κ = 1 at every step for every direction-count tested, with mean χ̂ 0.36–0.37 and flat.
  - **Sparse: κ = 0 at every step**, with mean χ̂ frozen near its first readings (0.111 → 0.074).
  - In neither regime is pi1 the window average that Theorem 3 needs.
- **Against the measurements.** The logged pi1 mean χ̂ is flat from k = 10 to 600 (0.41–0.58 on arm 1, s5–s7; 0.43–0.49 on arm 10, s5; RUNS.md 0.45–0.52; all preliminary). That is what either stuck regime gives.
  - The knowledge admin's pi1-vs-pool contrast (arm 9 pool 0.033–0.367; F5 0.046–0.224) compares two estimators, not an estimator against the true χ.
  - Theorem 1(c) caps E χ̂ at P(same sign) (½ for symmetric halves at χ = 0). So values of 0.58 need one of: χ > 0 directions, sparse or asymmetric per-sequence contributions (sparse gives 0.53 at χ = 0), or the unweighted mean over tensors.
  - [open]: $\kappa_u$, the per-direction χ̂ quantiles and pi1's κ are not logged.

---

## 4. Item 2: the predictable estimator, its horizon and drift condition (distribution-free)

**Definition.** Using only the past T readings ($j=1..T$, all in $\mathcal I_{t-1}$):
$$\hat\chi^{(T)}_t=1-\frac{\bar\varsigma^2_T}{\bar\nu^2_T(1+b_T)},\qquad b_T=\frac{(\hat k_\nu-1)-\hat c}T,$$
where $\hat k_\nu$ is the window's kurtosis of ν and $\hat c=\widehat{\mathrm{Cov}}(\nu^2,\hat\varsigma^2)/(\bar\nu^2\bar\varsigma^2)$, both plug-ins from the same window.
- EMA form: $\beta=(T-1)/(T+1)$ has the same $1/\sum a_j^2=T$ and the same lag (T+1)/2 [exact for the weights].

**Theorem 3.**

**(i) Target [exact, any law].**
$$\mathbb E\textstyle\sum_j\hat\varsigma^2_{t-j}\big/\mathbb E\sum_j\nu^2_{t-j}=1-\bar\chi^S,\qquad\bar\chi^S=\sum_jS_{t-j}\chi_{t-j}/\sum_jS_{t-j}.$$
- The estimator is predictable, so w = E[χ̂S]/ES, and its excess is exactly $S(\hat\chi-\chi)^2$ (Lemma 0(ii)).

**(ii) Bias and variance [truncation: first order in $T^{-1/2}$; bias remainder $O(T^{-2})$].** Hypotheses: finite 4th moments of ν and $\hat\varsigma^2$; readings at different steps uncorrelated at 4th order (otherwise replace T by $T_{\rm eff}$). Then the uncorrected ratio has
$$\text{bias}=-(1-\chi)\frac{(k_\nu-1)-c}T,\qquad\mathrm{Var}=(1-\chi)^2\frac vT,\qquad v=(k_\nu-1)+v_\varsigma-2c,$$
and the corrected estimator has bias $O(T^{-2})$.
- **At χ = 0 these are law-free** [exact, w.r.]: $(k_\nu-1)-c=2$ and $v=2(1+1/f)$, for both readings and any $\kappa_u$. This follows from §3(b), and for halves from $k_\nu-1=v_\varsigma=2+(\kappa_u-3)/|B|$ with $c=(\kappa_u-3)/|B|$.
- So $b_T=2/T$, and the sd is $\sqrt{2(1+1/f)/T}$ at χ = 0, for every law with a finite 4th moment.
- At χ > 0, $k_\nu$ and c involve the prior error's 4th moment. These are **measured inputs**.

*Proof.* The delta method for a ratio of means, with $\mathrm{Var}\,\bar\nu^2=S^2(k_\nu-1)/T$. ∎

**Checks (§G2, T = 100, 4000 windows):**

| law | χ | k_ν | raw bias (formula) | corrected bias | sd | clip bias ≤ sd/2 |
|---|---|---|---|---|---|---|
| Gaussian | 0 | 3.0 | −0.0205 (−0.0201) | −0.0010 | 0.151 | +0.057 ≤ 0.075 |
| sparse | 0 | 3.9 | −0.0208 (−0.0200) | −0.0024 | 0.151 | +0.058 ≤ 0.076 |
| skewed | 0 | 3.2 | −0.0200 (−0.0198) | −0.0013 | 0.148 | +0.057 ≤ 0.074 |
| t3 | 0 | 3.2 | −0.0203 (−0.0198) | −0.0013 | 0.149 | +0.056 ≤ 0.074 |
| Gaussian | 0.3 | 3.0 | −0.0137 (−0.0140) | −0.0001 | 0.103 | |
| sparse | 0.3 | 6.2 | −0.0323 (−0.0318) | −0.0052 | 0.164 | |
| skewed | 0.3 | 3.6 | −0.0176 (−0.0172) | −0.0022 | 0.117 | |
| **t3** | 0.3 | 10.9 | −0.0307 (**−0.068**) | **−0.0122** | 0.137 | |

- The first-order formula holds wherever its hypothesis holds.
- The **t3 prior error at χ = 0.3** has an infinite 4th moment. Its sample $k_\nu$ (10.9) is unstable, so the formula and the correction fail there, as the hypothesis says they may. The corrected bias is still −0.012.
- The χ = 0 sd is 0.148–0.151 for all laws, against $\sqrt{2.06/100}=0.144$ plus O(1/T).

**(iii) Clip [exact inequality].**
- Clipping never raises the excess.
- At χ ≈ 0 the clip bias is $\frac12(\mathbb E|\hat\chi|-\mathbb E\hat\chi)\le\frac12\mathrm{sd}$.
- **Sufficient horizon, any law with a finite 4th moment** [first order]:
$$T_{\min}=\frac{v}{4\varepsilon^2N_{\rm eff}}\overset{\chi\approx0}=\frac{1+1/f}{2\varepsilon^2N_{\rm eff}}$$
  At ε = 0.05 this is 400 (halves) or 206 (31 dof) per direction.
- [illustration: Gaussian] $\mathbb E|X|=\mathrm{sd}\sqrt{2/\pi}$ gives 255 / 131, which are rev 1's numbers. **These are not results.**

**(iv) Drift.** The target is exact by (i). The lag is first order:
- $\mathbb E\hat\chi-\chi_t=-L_S\dot\chi_t$, with $L_S=\sum jS_{t-j}/\sum S_{t-j}$.
- Only χ's drift enters: $\dot\chi=\chi(1-\chi)(\frac d{dt}\ln\sigma_k^2-\frac d{dt}\ln\varsigma_k^2)$.
- Check: §D of `p3_sim.py`. The law there is an illustration; the identity is law-free.

**Drift condition (item 2).** A bias in w of at most ε near χ = 0 holds, for any law at first order, ~~if and only if $T\ge T_{\min}$ and $\frac{T+1}2|\dot\chi|\le\varepsilon$ both hold~~ [struck, header A3: it suffices that $T\ge T_{\min}(\varepsilon/2)$ and $\frac{T+1}2|\dot\chi|\le\varepsilon/2$]. The worker's condition, kept for the record, was
$$|\dot\chi_t|\le\frac{2\varepsilon}{T_{\min}+1}.$$
- The kurtosis enters $T_{\min}$ through v at χ > 0, and through the cross-direction 4th moments in $N_{\rm eff}$ (§5).
- The MSE-optimal horizon is $T^*=(2a/\dot\chi^2)^{1/3}$, with $a=(1-\chi)^2v/N_{\rm eff}$.

**The current reading must be excluded.** Including it adds $w-\mathbb E\hat\chi\approx(1-\chi)\big((k_\nu-1)-c\big)a_0$ (corrected per header A4), where $a_0$ is its weight [first order]. ~~In the Gaussian illustration this is +0.05 at T = 30.~~ [struck, header A4: first order $(1-\chi)((k_\nu-1)-c)a_0$, $2a_0$ at χ = 0; the 0.05 is not reproduced]

**Corollary 4 (pooling is forced under M4's decay) [first order; law-free at χ ≈ 0].**
- With $\chi\approx1/t$, one needs $TN_{\rm eff}>v/\chi^2$ and $T<2t$. Together these give $N_{\rm eff}>(1+1/f)t$.
- At t = 600 that is 1200 (halves) or 620 (31 dof).
- A single direction never meets it.
- A per-direction $T_{\min}$ of 206–400 also spans 21–40 refreshes (pf = 10), so it rests on the transport truncation in DESIGN §8.

---

## 5. Item 3: the per-tensor pool [exact, second moments only]

**Theorem 5.** Let $\mathbf P=\mathrm{Cov}\tilde x$, $\boldsymbol\Sigma=\mathrm{Cov}\xi$ and $\mathbf S=\mathbf P+\boldsymbol\Sigma$. For any predictable scalar gain g:
- $\mathbb E|g\nu-\tilde x|^2=g^2\mathrm{tr}\mathbf S-2g\,\mathrm{tr}\mathbf P+\mathrm{tr}\mathbf P$, which is minimised at
$$g^*=\mathrm{tr}\mathbf P/\mathrm{tr}\mathbf S=1-\mathbb E\sum\hat\varsigma^2_q/\mathbb E\sum\nu^2_q .$$
  This is the pool's target. It needs no equal-SNR, diagonal or distributional assumption.
- Its excess over the best linear gain $K=\mathbf P\mathbf S^{-1}$ is $\mathrm{tr}[(g^*I-K)\mathbf S(g^*I-K)^\top]$, which equals $\sum_qS_q(\chi_q-g^*)^2$ in the diagonal case.
- It is basis-invariant. So it drops no basis rotation, needs no transport at a refresh, and has no averaging lag.

*Proof.* $\mathrm{Cov}(\nu,\tilde x)=\mathbf P$, and $K\mathbf S=\mathbf P$. ∎

**Proposition 6 (the code's per-step pool has a floor) [exact inequality; first order].**
- At $g^*\approx0$, the clip bias of $\hat g_t$ is at most $\frac12\sqrt{v_{\rm pool}}$, where $v_{\rm pool}=\mathrm{Var}(\sum\nu^2-\sum\hat\varsigma^2)/(\mathrm{tr}\mathbf S)^2$.
- If directions were uncorrelated at 4th order, $v_{\rm pool}=v/N_{\rm eff}$, with $N_{\rm eff}=(\mathrm{tr}\mathbf S)^2/\mathrm{tr}\mathbf S^2$ and v law-free at χ ≈ 0.
- Directions share the batch, so cross-direction 4th cumulants add to $v_{\rm pool}$ [measured input].
- Define $N_{\rm eff}:=v/v_{\rm pool}$, which can be estimated from the run's sums.
- This floor is the second term the pool drops. Rev 1's table of floor values is [illustration: Gaussian].
- [open] $N_{\rm eff}$ is not logged. So arm 9's late 0.15–0.27, and its 0.04 gap to v2, are not attributed.
  - Scope note (theory_admin:tm, 2026-11-30, from `../active/gates/notes/OH1v4_theory.md` SCORED: oh1v4_ce_a1_s5_Neff): $\hat N_{\rm eff}$ is now logged by OH1 v4 (gain=ppool, CE seed 5): late median 203 (q10 49, q90 923), a plug-in estimate, 1 seed, preliminary. The proposition is unchanged; arm 9's numbers remain unattributed (a different run).

---

## 6. Shrinkage (Theorem 7) and degree m > 1

**Theorem 7 [exact as the m = 1 best affine predictor; any law].** The best affine predictor of $\chi_q$ from the corrected predictable $\hat\chi_q$, with one common slope, is
$$g^*+\lambda(\hat\chi_q-g^*),\qquad\lambda=\tau^2/(\tau^2+\bar s^2),$$
where $\tau^2$ is the S-weighted variance of χ over the tensor and $\bar s^2$ the mean noise variance of $\hat\chi_q$.
- This is Theorem 12's algebra one level up.
- λ is computed from measured second moments ($\hat s_q^2=(1-\hat\chi_q)^2\hat v_q/T$, $\hat\tau^2=\mathrm{Var}_S\hat\chi-\overline{\hat s^2}$ clipped at 0). **It is not a tuned trust level.**
- A per-direction $\lambda_q$ would be a [truncation].
- Whether even a computed per-tensor weight conflicts with "no per-mode trust levels" is for the owner to read. §7's primary recommendation does not use it.
- Rev 1 §F's comparison is [illustration: Gaussian].

**Degree m > 1 (Theorem 13).** $\Pi_m$ on polynomials in the reading has coefficients fixed by joint moments up to order 2m.
- The noise part of those moments is exact from Theorem 11, for all orders.
- The prior part (higher moments of $\tilde x$, jointly with the targets) is what BEST_STEP §7 takes as known.
- M3's gain is m = 1, and BEST_STEP §9's verification case (a toy) needed degree 3. So H_aff can fail; in the project's setting it is not known.
- The single-reading clipped rule is not $\Pi_m$ for any m.
- **[open]:** estimators of the 2m-th prior moments, their horizon, and the size of the gain from m > 1.

**Kernel modes.** The same algebra holds per mode, with reading (b).
- Mode rotation enters the drift [truncation, not derived].
- Squared error only: the per-mode form for cross-entropy is not proved (BEST_STEP §8).

---

## 7. Recommendation for OH1 v4 (each piece checked distribution-free)

1. **Gain: the predictable, time-averaged pool.**
   - **Readings.** Per tensor and step, $\Sigma^\varsigma_t=\sum_q\hat\varsigma^2_{q,t}$ and $\Sigma^\nu_t=\sum_q\nu^2_{q,t}$. Both are basis-invariant.
   - **Averaging.** EMAs with $\beta=(T_{\rm avg}-1)/(T_{\rm avg}+1)$.
   - **Gain.** $g_t=\mathrm{clip}\big(1-\bar\Sigma^\varsigma_{t-1}/[\bar\Sigma^\nu_{t-1}(1+b)]\big)$, computed **before** this step's update, so the current reading is excluded.
   - **Target** [exact]: the window's S-weighted mean of the best common gain.
   - **Weight** [exact, Lemma 0(ii)]: $w=\mathbb E[g\,\mathrm{tr}\mathbf S]/\mathbb E\,\mathrm{tr}\mathbf S$; it equals E g only when tr S is constant over the window or uncorrelated with g (corrected by t6 after t7's check).
   - **Bias:** O(1/(T N_eff)²) after b. Here b = 2/(T N_eff) at g ≈ 0 for any law with a finite 4th moment **if directions are uncorrelated at 4th order** (Prop. 6's hypothesis) [first order]; otherwise b is computed with its own plug-in moments of $\Sigma^\nu$ and $\Sigma^\varsigma$, as Theorem 3's $b_T$ (corrected by t6 after t7's check).
   - **Clip bias:** at most ½√(v_pool/T).
   - **Lag:** $-\frac{T+1}2\dot g$.
2. **T_avg.**
   - Bounds (sufficient, with header A3's split): $T\ge v_{\rm pool}/\varepsilon^2$ and $T\le\varepsilon/|\dot g|-1$ (corrected by t6 after t7's check; the worker's $v_{\rm pool}/(4\varepsilon^2)\le T\le2\varepsilon/|\dot g|-1$ was the pre-A3 budget), or the MSE optimum $(2(1-g)^2v_{\rm pool}/\dot g^2)^{1/3}$.
   - $v_{\rm pool}$ carries the kurtosis and the cross-direction 4th moments. It and $\dot g$ are measured from the run's own sums [plug-in].
   - No value is fixed here.
3. **Optional:** Theorem 7's shrinkage, only if $\hat\tau^2$ is resolvably above 0, and subject to the owner's reading of the trust-level rule.
4. **Not to use:** any current-reading gain.
   - With halves at χ = 0 it has w ≥ 1/k_a, for any law short of κ_u ≈ 275 (Theorem 1).
   - pi1 is stuck at κ = 1 or κ = 0 (Proposition 2).
   - Including the current reading in the average adds a coupling (§4).
5. **Truncations to label:**
   - m = 1, i.e. Theorem 12 under H_aff (§9 needed degree 3);
   - one common gain per tensor, residual $\mathrm{tr}\mathbf S\,\mathrm{Var}_S(\chi)$;
   - first order in $T^{-1/2}$ and in the drift, with finite 4th moments (the t3 row shows the cost when that fails);
   - plug-in values of $v_{\rm pool}$ and $\dot g$;
   - the M3 list in §1.
6. **Log, at no cost:**
   - per-tensor $\Sigma\nu^2$, $\Sigma\nu^4$ and $\Sigma\hat\varsigma^2$;
   - $\kappa_u$ along a few directions;
   - pi1's κ;
   - per-direction χ̂ quantiles.

---

## 8. What is proved, and what stays out

**Distribution-free [exact]:**
- Lemma 0;
- Theorem 1 in full;
- the χ = 0 cancellations [w.r.];
- Proposition 2's inequality;
- Theorem 3 (i) and (iii);
- Theorem 5;
- Theorem 7.

**First order:**
- Theorem 3(ii) and its correction;
- $T_{\min}$;
- the drift lag;
- Corollary 4;
- $v_{\rm pool}$.

**Illustration only:** all Gaussian numbers. That covers rev 1 §§A–F, E3's 0.363, 2/π, 0.151 and 0.484, and 255/131.

**Open:**
- the 8th-moment numbers;
- the real $\kappa_u$, $N_{\rm eff}$ and per-direction χ;
- which pi1 regime occurs in the real runs;
- m > 1;
- the mode-rotation drift;
- the |B|/n terms, written out.

**Out of the theory.** How Δ, or any gain choice, maps to the end loss is not stated here. BEST_STEP §8 says "Anything about more than one step or about the final loss" is not proved. Δ is a one-step error of the filtered gradient, nothing more.

---

## 9. Predictions scored (rev 2)

**Theory admin 3**
- **Item-1 table:** held only as an [illustration: Gaussian].
  - Distribution-free, w at χ = 0 is at least 1/k_a with halves, and at most 0.718 within batch.
  - The value depends on the law: sparse gives 0.34 / 0.32.
- **T ≳ 130:** Gaussian-dependent. The distribution-free sufficient values are 206 (31 dof) and 400 (halves).
- **Pooling forced:** held under M4 decay (Corollary 4).
- **Item 3:** held, and strengthened (Theorem 5).

**t5**
- **Unclipped w = χ:** held, exactly.
- **Unbounded variance:** holds when ν has a density at 0. With finite data the variance is finite but not bounded by moments.
- **O(1/T_avg) bias under a drift condition:** held at first order, for the predictable corrected estimator and any law with a finite 4th moment.
  - It does not hold for the clipped estimator at χ ≈ 0.
  - It needs the current reading excluded, a condition I added.
- **Per-direction T_avg longer than the refresh interval:** held.
- **A second dropped term, rotation or σ² drift:** missed on both named candidates. The term found is the estimation floor $v_{\rm pool}$.

**Proposer**
- **E χ̂ in 0.3–0.5:** not a distribution-free result. The bound is P(same sign). Four laws give 0.357–0.366 and the sparse law 0.526.
- **Pooling forced, and the pool exact:** held.
- **Second dropped term:** as for t5.

**Active admin.** "T ≳ 1/(1−χ)²" missed: T_min falls as χ grows.

**Knowledge admin's note.** Cited in §3.

---

## 10. Theorem 5W: the weighted pooled gain (merged 2026-11-30, theory_admin:tm)

**Placement.** This sits in MEMORY_GAIN, not in ESTIMATORS. It is a statement about the memory's gain target: Theorem 5 with a weight matrix. It is not an estimator of a theory quantity.

**Source.** `inbox/merged/2026-11-30_1437_theory-admin-tm_weighted-pool-gain.md`, md5 8cf8999f13ac25fec7970b4a68f2e4c5.
- Writer: theory_admin:tm (fork).
- Checked by a separate tm fork: CONFIRMED (`../active/gates/notes/MSEgap_theory.md`, GSTAR_W CHECK, then the confirmation of the three text fixes).
- Numerical checks: the writer's script md5 46559f35…; the checker's md5 5feda7c3….

**Mark.** [exact for the stated weighted objective; truncation: order 1, R dropped, kernel at θ; scalar gain per tensor].
- Item 3(c) is [truncation: first order in the estimation error], and [open] beyond it.

**What it is NOT:**
- It is not BEST_STEP Theorem 12's χ_k. The gain is one scalar per tensor, DESIGN M3's weight-basis memory (header A1).
- It is not a per-kernel-mode statement for cross-entropy (BEST_STEP §8 L189).
- It is not an end-loss statement (L191).
- It is not about the best step. Φ₁, with R dropped and the kernel at θ, is a truncation (L21, L22).
- The bench claims in 4(b) are hypotheses.

### 1. Setting
As Theorem 5.
- x is the full-data gradient on the tensor, and m⁻ its prior mean given 𝓘_{t−1}.
- x̃ = x − m⁻, the reading is x̂ = x + ξ, and the innovation is ν = x̃ + ξ.
- x̃ and ξ are mean zero given 𝓘_{t−1} and uncorrelated (DESIGN M3). Hence E[ν x̃ᵀ] = P.
- P = Cov x̃, Σ = Cov ξ, S = P + Σ, all conditional on 𝓘_{t−1}.
- A predictable scalar gain g gives m = m⁻ + gν, with error e = gν − x̃.

### 2. Statement
**(a) [exact].** For W ⪰ 0 predictable,
E[eᵀWe] = g² tr(WS) − 2g tr(WP) + tr(WP).
If tr(WS) > 0, this is minimised at **g\*_W = tr(WP)/tr(WS)**.

**(b) [exact; S invertible].** For K = PS⁻¹, the best matrix gain for every W ⪰ 0,
E[eᵀWe](g) − E[eᵀWe](K) = tr[W(gI − K)S(gI − K)ᵀ].

**(c) [exact].** With several tensors, D(g) = blockdiag(g_i I) and W in blocks W_ij, the gains solve
Σ_j g_j tr(W_ij S_ji) = Σ_j tr(W_ij P_ji).
This decouples to (a) when W is block-diagonal [truncation: cross-tensor blocks dropped, when a block-diagonal stand-in is used].

**(d)** At W = I, (a) gives Theorem 5's target tr P/tr S, and (b) gives Theorem 5's excess.

*Proof.*
- (a): expand E[(gν − x̃)ᵀW(gν − x̃)] using E[ννᵀ] = S, E[ν x̃ᵀ] = P and E[x̃ x̃ᵀ] = P. It is a convex quadratic in g.
- (b): for a matrix gain A, ASAᵀ − AP − PAᵀ + P = (A − K)S(A − K)ᵀ + P − PS⁻¹P, using KS = P. Put A = gI.
- (c): the same expansion per block pair.
- (d): substitution.
∎

### 3. The weight this design needs (DESIGN O1, O3, O4; ESTIMATORS E11)
- G = ΨᵀΨ/n. For cross-entropy, G = ΨᵀH_ℓΨ/n [truncation: the loss to order 2].
- Φ₁(d) = (1/2n)|E + Ψd|², with x = ΨᵀE/n ∈ range(G) and d_GN = −G⁺x.
- Hypotheses: order 1; R dropped; the kernel at θ_t; x ∈ range(G); one tensor block, or G block-diagonal [truncation].

**(a) [exact].** For d̃ = −G⁺m and δ = m − x,
Φ₁(d̃) − Φ₁(d_GN) = ½ δᵀG⁺δ
(O3, and G⁺GG⁺ = G⁺). So the order-1 target is 2(a) with **W = G⁺**: tr(G⁺P)/tr(G⁺S).

**(b) [exact].** For the design's preconditioner G̃ (d̃ = −G̃⁺m, predictable scale), put A = G̃⁺, B = G⁺ and Π = GG⁺. Then
E[Φ₁(d̃) − Φ₁(d_GN)] = ½(A − B)m⁻ᵀG(A − B)m⁻ + ½[g² tr(AGAS) − 2g tr(ΠAP) + tr(BP)],
minimised at
**g\*_{G̃} = tr(ΠG̃⁺P)/tr(G̃⁺GG̃⁺S).**
- This is NOT tr(WP)/tr(WS) with W = G̃⁺GG̃⁺: the operator error couples to x̃. At G̃ = G it reduces to (a).
- *Proof:* a = (A − B)m⁻ + (gA − B)x̃ + gAξ, with x̃ and ξ mean zero and uncorrelated. Only second moments enter: E[aᵀGa] = μᵀGμ + tr(G[(gA − B)P(gA − B)ᵀ + g²AΣA]) with μ = (A − B)m⁻. The linear coefficient is −2tr(GAPB) = −2tr(ΠAP). ∎

**(c) [truncation: first order in e; open beyond].**
- O4's η\* read on the batch, or the cap 0.999·ρ̂(u) when it binds, depends on m, so (a) and (b) are exact only for a predictable scale c. With c, g\* = tr(ΠG̃⁺P)/(c·tr(G̃⁺GG̃⁺S)).
- With G̃ = G and η\* computed with the same G, η\* = 1 exactly (O4's identity).
- Cap-set steps, about 90% at k ≤ 100 on MSE, are the open case.

### 4. When it differs from Theorem 5's target
**(a) [exact].** In an orthonormal basis where W is diagonal with weights w_q, let χ_q := P_qq/S_qq, defined where S_qq > 0; this is a definition, not Theorem 12's χ_k. Let E_S be the S-weighted mean over q, E_S[f] = Σ_q S_qq f_q / Σ_q S_qq. Then
g\*_W = E_S[wχ]/E_S[w] and g\*_I = E_S[χ],
so **g\*_W < g\*_I ⟺ Cov_S(w, χ) < 0.**
For W = G⁺, w_q = 1/λ_q on λ_q > 0 and w_q = 0 on null(G). So g\*_{G⁺} < g\*_I exactly when the small-λ directions carry the low χ.

**(b) [hypothesis, not a result].**
- The MSE operator's larger conditioning spread would amplify such a correlation (DESIGN O3; ACCOUNTS (1), a facts-based account). If on MSE the noisy directions lie at small λ, g\*_{G⁺} can sit far below the S-weighted target that ppool estimates, even with no heterogeneity visible under S-weighting.
- For squared error, the signal and the noise of a mode's gradient component both scale with √λ_k, so the theory does not imply the correlation.
- It is to be measured at MSEgap arm B's saved states, from per-direction ν² and ς̂² in SOAP's basis and λ̂.

**(c) Cross-entropy.** The statement covers the weight-basis pooled gain with the order-2 Gauss–Newton G, from second moments only. It makes no per-mode claim (L189).

### 5. Use in a design
- **Plug-in:** g\*_W ≈ Σ_q(ν_q² − ς̂_q²)/λ̂_q ÷ Σ_q ν_q²/λ̂_q, a ratio of sums [truncation: plug-in; G̃'s λ̂ for G; W diagonal in SOAP's basis].
- **G̃ ≠ G:** with G̃ ≠ G, 3(b)'s form is the target.
- **Error structure:** that the plug-in has Theorem 3(ii)'s first-order error structure, with S replaced by WS, is [not derived here].
- **Current reading:** exclude it (§4).
- **Owner question:** a design adopting a W-weighted gain raises the same owner question under L23 as Theorem 7.

---

## 11. BESTGAIN derivation: the per-step best gain for the design's actual step (merged 2026-11-30, theory_admin:tm5; checked by theory_admin:tmB)

**Merge record.**
- Source: `inbox/merged/2026-11-30_1915_theory-admin-tm5_bestgain-derivation-rev2.md` (md5 6d0e2b5614469013698f370b5d2c9e93), revising `inbox/merged/2026-11-30_1905_theory-admin-tm5_bestgain-derivation.md` (md5 7a7bb96e5ef285e8a4f78302551c7b6e). Writer: theory_admin:tm5 (fork, as BESTGAIN's proposer).
- Check: theory_admin:tmB (the separate theory instance; charter §9, signer ≠ author), `$SCRATCH/hn_logs/held/admins/theoryB/bestgain_check/VERDICT_bestgain-derivation.md` (md5 2a0bb61604cbf33b145360ee10c3bb87): rev 1 CONFIRMED WITH CORRECTIONS (7 items, all applied in rev 2); rev 2 CONFIRMED WITH CORRECTIONS R1–R3, "mergeable once R1–R3 are applied, with no new check needed".
- Corrections applied here, worded as tmB stated them: R1 (§11.2, which root is g°), R2 (§11.3, when J̄′(g°) = 0; the boundary case), R3 (§11.4, Σ_F's dependence on the targets; plug-in replacement by E[Σ_F | 𝓘_{t−1}]; E[s₀] in the sign condition). No derived form changed.
- Cap: the design's scale uses the TWO-SIDED cap cap2 (oh1.py L1075–1078). Ruling that BESTGAIN rev 1.4's min(η*, cap) text is a wording fix plus a code instruction, confirmed by tmB: `$SCRATCH/hn_logs/held/admins/theory5/cap2_ruling.md`.
- Used by: BESTGAIN (`../active/inbox/2026-11-30_1832_theory-admin_BESTGAIN-rev1.4.md`, md5 823d8b5f…).

**What it is NOT.**
- Not BEST_STEP's best step (§4, Th 5): the step is the design's direction and scale, at order 1 with R dropped and the kernel at θ_t (L21–22 truncations); "best" here means the best memory gain for that design's step only.
- Not BEST_STEP Theorem 12's χ_k: one scalar gain per tensor (DESIGN M3's weight-basis memory; header A1).
- Not about more than one step or the final loss (§8 L191): BG1′ is a conditional-expectation statement at one state; the realised loss and training are not covered.
- No per-mode cross-entropy statement (§8 L189).
- The plug-in g_mf = g†·c/η*(a) is an approximation (zeroth order in the fluctuations): its error is not small in general (tmB's illustration 0.091 vs 0.174 vs 0.176); the theorem's object is g° = argmax E[f], whose second-moment form is exact only up to the Jensen gap; a first-order variance correction is [open].
- §11.5 is a reading of facts (1 seed, 1 batch per state, preliminary), not a theory result.
- Numbering: inside §11, references "§0"–"§6" mean §11.0–§11.6.

### 11.0. Setting, objects, hypotheses
- Memory as OH1 v4 (DESIGN M3, MEMORY_GAIN Th 5/§10): predictable prior mean m⁻; reading x̂ = x + ξ; ν = x̂ − m⁻ = x̃ + ξ; P = Cov(x̃ | 𝓘_{t−1}), Σ = Cov ξ, S = P + Σ; x, m⁻, x̃ ∈ range(G) (E9 after projection), so Πm⁻ = m⁻ and PΠ = P.
- u(g) = −G̃⁺(m⁻ + gν) = a + g b, a = −G̃⁺m⁻, b = −G̃⁺ν.
- **H (hypotheses for everything below):** (H-pred) g, a, G̃ predictable (functions of 𝓘_{t−1}); (H3) uᵀGu > 0 (E11 (H3)); (H-span) span{a, b} not G-degenerate; (H-ρ) ρ̂ continuous in the direction û (needed for §3; (O) lists continuity only for the exact r_u, so for the finite-order root test it is an assumption); (H-ashr) ashr = 0 (as in the OH1 v4 and msegap_B runs: no ashr in their ARM lines; default 0, oh1.py L64).
- **The design's scale and cap** (bench/oh1.py md5 d627076d…, L1044–1080, eta=jvp, xfit=1, the runs' cap2=1, rcap=0.999): es = num/den if den > 0 else 0 (L1069), num = −â₁ on the step's fresh xsep sequences F, den = uᵀĜu on the batch subset; η = c·es·dec (c, dec the run's constants; 1 in the runs read here); then the **two-sided cap** (cap2, L1075–1078): if |η| > top = r·ρ̂(u) then η = sign(η)·top. So c(g)·u(g) = sign(η̂)·min(|η̂|, rρ̂(u))·u, and 0 when den ≤ 0. ρ̂ is the design cap (MSE pool ∪ xsep, capset=pool; CE xsep rows, L136, L995) and is homogeneous: ρ̂(su) = ρ̂(u)/s, s > 0 (Th 3.1; [truncation: finite order kR] as computed).

### 11.1. Target theorem BG1′ [exact, trivial; one step]
J̄_t(g) = E[J(θ_t + c(g)u(g)) | 𝓘_{t−1}] for predictable g. If g° minimises J̄_t over admissible g, then J̄_t(g°) ≤ J̄_t(g₀) for every fixed g₀ at every step (g₀ is admissible). ∎ A conditional-expectation statement at one state (Th 10 likewise; §8 L191): not about the realised loss or training; an estimate ĝ of g° can lose. The content is the form of g°. It replaces MEMORY_GAIN §10.3(b)'s fixed-predictable-c g† whenever c depends on g.

### 11.2. Order 1, uncapped, oracle (noiseless) scale [exact for Φ₁ given u; truncation: order 1, R dropped, kernel at θ_t]
η*(u) = −x·u/(uᵀGu) (DESIGN O4); per realisation Φ₁(η*u) = −½ f(g), f(g) = (α + gβ)²/(A + 2gB + g²C), α = x·a, β = x·b, A = aᵀGa, B = aᵀGb, C = bᵀGb.
- **Per realisation [exact; tmB confirmed]:** f′ ∝ (α + gβ)[(βA − αB) + g(βB − αC)], stationary point g_r = (αB − βA)/(βB − αC). With x = −G d_GN, f = ⟨d_GN, u⟩_G²/‖u‖_G², maximised over span{a, b} by the G-projection of d_GN; g_r is its coefficient ratio (exact under H3, H-span). If βB − αC = 0 the supremum is at g → ∞ (direction b alone). With the scale optimised, g only picks the direction.
  - *Scope note (theory_admin:tm5, expert fork theory2, 2026-12-01; to be checked by a separate theory fork, charter §9).* "g only picks the direction" holds for this subsection's object only: the oracle scale η*(u) (true x, exact G, signed, no cap), for which f(g) is invariant to the sign and length of u(g). The design's scale (§0: numerator −â₁ on the step's 32 xsep sequences, denominator uᵀĜu on the batch, two-sided cap at 0.999·ρ̂₃₂) is outside these assumptions in two ways, and both were present in BESTGAIN rev 1.5's grids (grid_{mse,ce}/grid_k*.json, info[g].es = per-batch scale before the cap; seed 5, 8 batches per state, preliminary):
    - **noise in the scale:** by §4 the realised Φ₁ gains +½(ε_F·u)²/uᵀGu, whose size depends on g through b = −G̃⁺ν, so g also sets a noise term, not only the direction. Measured size: the sign of the per-batch scale is mixed at 2/15, 3/15 and 6/15 gains (CE k = 60, 100, 300), i.e. the numerator's noise there is as large as its mean; 0/22 and 0/19 gains on MSE (k = 100, 300; no negative scale in 176 and 152 cells).
    - **the cap:** at cap-set cells the step length is rρ̂(û(g)), set by the radius along the direction (§3), so g sets the length too. Cap-set cells: MSE k=100 81/176, MSE k=300 0/152, CE k=60 23/120, CE k=100 0/120, CE k=300 0/120.
  - So the design's J̄(g) is §3's capped form with §4's noisy numerator (MSE k=100, CE k=60), or §4's uncapped noisy form (MSE k=300, CE k=100, 300). It is not §2's f. §2 stays exact for its own object. [exact for the statement of scope; the counts are facts, 1 seed, preliminary]
  - What this scope note does not change: the reachable set of the design family (one signed scale on a + g·b, g ∈ [0, 1]: {c_a·c_b ≥ 0, |c_b| ≤ |c_a|}) is a statement about directions only and holds whatever the scale, so BGPRIOR's use of §2 for the shape of the reachable set (BGPRIOR_theory.md L16, L51) is unaffected; its contrasts are measured at the design's noisy xsep scale and cap, i.e. in this note's regime, not §2's (§9 check fork, 2026-12-01).
  - *Consequence of §2 and §4 [exact for Φ₁ given u, by substitution; truncation: order 1, R dropped, kernel at θ_t].* Assumptions: x the full-data gradient, Φ₁ with the true G, (H3) uᵀGu > 0; any scale s that the step uses (oracle, noisy numerator of §4, batch Ĝ in the denominator, capped or not). Per realisation, f(g) = 0 at g₀ = −α/β (β ≠ 0; the first factor of f′), where x·u(g₀) = 0; this is f's minimum (f ≥ 0). There Φ₁(s·u(g₀)) = s·(x·u) + ½s²uᵀGu = ½s²uᵀGu ≥ 0, = 0 only for s = 0. With §4's noisy numerator s = −(x + ε_F)·u/uᵀGu this is +½(ε_F·u)²/uᵀGu; at a cap-set step s = ±rρ̂(u) it is ½(rρ̂)²uᵀGu. So a realised step at its own g₀ cannot lower Φ₁. g₀ = −α/β is random (β = x·b depends on ν), so this says nothing about J̄ at a fixed g, and it does not say on which side of g₀ the best gain lies (|α + gβ| grows on both sides of g₀). *Reading, not shown:* at CE k=100, g = 0.1 has per-batch scales of both signs (6 of 8 negative; grid_ce/grid_k100.json info["0.100000"].es) and J̄(0.1) = +2.5e-4 with no saved SE (BESTGAIN_theory.md L419, readout caution 540c945), which is consistent with g = 0.1 lying near g₀ in several realisations there. The level's sign is a readout, and α, β are not saved. (Corrected by the §9 check fork, 2026-12-01: the earlier text said "the best gain lies on the side of g₀ where |α + gβ| grows", which holds on both sides and so decides nothing, and "a gain near g₀ gives an expected change ≥ 0", which is shown per realisation only.)
- **The theorem's object:** g° = argmax_g E[f(g)] (J̄ = −½E[f] here). No closed form in general [open].
- **Second-moment form [truncation: E[f] replaced by E[N]/E[Q], N = (α + gβ)², Q = A + 2gB + g²C; the Jensen gap dropped]:** with E[B] = 0 [exact under H-pred: E[ν | 𝓘_{t−1}] = 0], A deterministic, argmax E[N]/E[Q] solves
  (correction R1, tmB) g° (second-moment form) is the root that maximises E[N]/E[Q] (for E[αβ]·E[C] > 0, the positive root). The other root is a minimum. The quadratic is
  E[αβ]·E[C]·g² − (E[β²]A − E[α²]E[C])·g − E[αβ]A = 0
  (tmB's quadratic). It involves Var α, Var β and Cov(α, β); Var β contains m⁻ᵀG̃⁺SG̃⁺m⁻ and fourth-moment terms.
- **Plug-in (mean-field) form [truncation: means of α, β, B, C plugged into g_r; second moments Var α, Var β, Cov(α, β) AND the Jensen gap dropped — zeroth order in the fluctuations]:** E[α] = −m⁻ᵀG̃⁺m⁻ (Π drops by range), E[β] = −tr(G̃⁺P), E[C] = tr(G̃⁺GG̃⁺S) (placement as 5W §3(b), tmB confirmed),
  g_mf = E[β]A/(E[α]E[C]) = g†(c)·c/η*(a), η*(a) = m⁻ᵀG̃⁺m⁻/(m⁻ᵀG̃⁺GG̃⁺m⁻) [the identity is exact algebra for the plug-in object; g†(c) is 5W §3(c)'s fixed-c target].
  Valid only when Var β ≪ (E β)² and Var α ≪ (E α)². **Its error is not small in general:** tmB's check (random PSD G, G̃, P = 12, rank-8 G, MC 2e5; illustration of size, not a law): plug-in 0.091, argmax E[N]/E[Q] 0.174, argmax E[f] 0.176 — the dropped second moments double the target, while the Jensen gap is small (0.174 → 0.176). So "g = g†·c/η*(a)" describes the plug-in only; the order-1 g° is the second-moment form above (to its Jensen gap), and a first-order variance correction to the plug-in is [open].
- **Where the forms break:** E[α] → 0 (prior mean G̃⁺-orthogonal to the gradient; cos(m⁻, x) ≈ −0.12 at CE k=150, D4 reading, is near it); E[C] noise-dominated; Var Q/E[Q]² not small; βB − αC → 0 (g_r → ∞); uᵀGu → 0 (b = −G̃⁺ν can have near-null(G) parts; H3 fails); η*(u) < 0 when x·u > 0 (a backward step; with cap2 it is clipped two-sidedly, §3).

### 11.3. With the two-sided cap [per realisation: exact piecewise; J̄: expectation; truncation: order 1 inside, Φ₁ is not the loss beyond ρ (E7)]
- **Per realisation [exact; tmB confirmed in form, cap corrected]:** the step is s(g)u(g) with s = η*(u) if |η*(u)| ≤ rρ̂(u), else sign(η*)·rρ̂(u). By homogeneity the capped step is sign(η*)·rρ̂(û)û, û = u/‖u‖: its length is set by the radius along the direction, so only û(g) matters there. The realised objective
  j(g) = −½f(g) on {|η*(u(g))| ≤ rρ̂(u(g))};  j(g) = sign(η*)rρ̂(û)(x·û) + ½r²ρ̂(û)²ûᵀGû otherwise,
  is continuous (the branches agree at |η*| = rρ̂) and, under H-ρ, has a kink at the realisation's switch point(s) g_s(ω).
- **J̄ [corrected]:** J̄(g) = E[1{uncapped}·(−½f) + 1{capped}·j_cap] — the uncapped set depends on the realisation (ν; η̂ in §4), so J̄ is not piecewise on one deterministic set. J̄ is continuous; it has a kink at g only where the distribution of g_s has an atom at g. (correction R2, tmB) "J̄′(g°) = 0" holds when g° is interior to the admissible set and J̄ is differentiable there. That needs P(g_s = g°) = 0 AND locally dominated one-sided derivatives of j (dominated convergence; it fails near u → null(G) or den → 0). If g is restricted (for example clipped to [0, 1] like ppool's gain), a boundary minimiser satisfies only the one-sided condition. The one-batch realised objective (the bench's single-batch readout) is a case with an atom: there the one-sided condition D⁻j ≤ 0 ≤ D⁺j applies at a kink minimiser [exact as a necessary condition] — the same one-sided condition as ESTIMATORS E10 item 2 (which is in η), here in g.
- **Mechanism [reading, not proved]:** increasing g mixes in b = −G̃⁺ν (reading noise in all directions, incl. those that move sources fast); if ρ̂(û(g)) falls with g, the capped step shortens with g. On the bench Th 3.2 gives only a lower bound (G′ fails at tanh/softmax; H1's 1/m̂), so "the radius falls" stays a reading.
- **Computable at a saved state** given x (pool gradient), G products, m⁻ and signed ν (K3; M1 saves them), and ρ̂ recomputed per (g, b) (rev 1.4 S3).

### 11.4. The design's noisy scale [numerator: exact under H; denominator: truncation, first order]
- With η̂ = −x_F·u/(uᵀGu), x_F = x + ε_F (exact G in the denominator): Φ₁(η̂u) = −½(x·u)²/Q + ½(ε_F·u)²/Q per realisation [exact algebra]. **Hypotheses [corrected]:** E[ε_F | x, u, targets] = 0 (F = xsep, drawn independently of B_t and never trained on: E2 remedy; Th 11 "for fixed targets"); Σ_F = Cov(ε_F | targets, B_t) — it shares the targets with x and stays inside the expectation (not "independent of (x, u)"); H-ashr (with ashr ≠ 0 the numerator is shrunk by chi1, oh1.py L1046–1059, and this form does not apply). Then
  J̄_unc(g) = −½ E[((x·u)² − uᵀΣ_F u)/(uᵀGu)]  on the uncapped event [exact, second moments].
- **Zero-step event [added]:** when den ≤ 0 the code sets es = 0 (L1069): the step is zero, j = 0 (Φ₁(0) = 0). J̄ = E[1{den > 0}·j(g)] + P(den ≤ 0)·0, so the event enters J̄ with weight P(den ≤ 0 | g) and value 0 [exact as bookkeeping; P(den ≤ 0) is [open] as a number, rises as u approaches null(G)]. With exact G and H3 it has probability 0; it is non-zero only through the batch Ĝ.
- **Direction of the plug-in shift [corrected; sign not determined]:** with s₀ = aᵀΣ_F a, s₁ = aᵀΣ_F b, s₂ = bᵀΣ_F b, the numerator loses s₀ + 2g s₁ + g² s₂. (correction R3, tmB) Σ_F = Cov(ε_F | targets, B_t) depends on the targets, as do x̃ and hence ν. E[s₁] = −E[aᵀΣ_F G̃⁺ν] = 0 and the E[s₂] trace form E[s₂] = tr(G̃⁺Σ_F G̃⁺S) need Σ_F uncorrelated with ν (resp. with ννᵀ), or Σ_F replaced by its conditional mean E[Σ_F | 𝓘_{t−1}] — that replacement is part of the plug-in truncation [truncation: plug-in, Σ_F → E[Σ_F | 𝓘_{t−1}]]. In that plug-in form the stationary point moves by a term with the sign of −(E[s₂]·A − E[s₀]·E[C]): it shifts DOWN iff E[s₂]/E[C] > E[s₀]/A, i.e. the scale noise relative to curvature is larger along b than along a [truncation: plug-in; the size is [open]].
- **Denominator noise:** Q̂ = uᵀĜu (batch subset): E[1/Q̂] ≈ (1/Q)(1 + Var Q̂/Q²) [truncation: delta method, first order]; breaks as Q̂ → 0, where the zero-step event takes over.

### 11.5. Sign reproduction [reading: facts, 1 seed, 1 batch per state, preliminary]
Facts (MSEgap_theory.md L858–872, msegap_B_s5, cap2=1, rcap 0.999, ashr 0): u_c (g = 0.10) − u1 (ppool) one-step real-loss difference: k=60 −1.0626 (both cap-set), k=100 −1.8044 (u_c cap-set, η 0.0475 vs η* 0.0773; u1 not cap-set, η = η* = 0.00751), k=300 +0.0156, k=500 +0.0093; radius 2.4–3.8× and η* 4–10× larger under g = 0.10 early. gaincheck: fixed-c g† 0.225 at k=300 [estimate]. Note the comparison is one batch per state, i.e. the realised objective j(g) of §3, with its kinks.
- **k=100 [reading CONTRADICTED at a shared prior, 2026-12-01; kept for the record; see the scope note at the end of this subsection]:** the derived-gain step is uncapped (η > 0, so cap2 = one-sided here) yet its scale is 10× smaller than the fixed-gain step's capped scale: f(g) at the large g is far below its value at g = 0.10 (noise in b inflates C and uᵀΣ_F u). The uncapped c(g) objective itself favours the small gain. This uses §2's per-realisation form and §4's exact numerator, not the plug-in, so tmB's C2 correction does not change it. Consistent with BG1′ with c(g) [qualitative].
- **k=60 [reading NOT SUPPORTED, 2026-12-01: its pair differs in m⁻; k=60 untested at a shared prior; see the scope note]:** both cap-set with η > 0; §3's cap mechanism (radius along û(g) 2.4–3.8× smaller at the derived gain) gives the shorter step [qualitative; the falling radius is a reading].
- **k=300, 500 [restated, conditional]:** both uncapped; the derived gain wins slightly. Under the PLUG-IN form only, the reading would need c/η*(a) ≳ 1.5–2. After C2 that condition is not the theory's: the second-moment form can by itself move the target by ~2× (tmB's illustration), so k=300/500 is compatible with BG1′ without any condition on c/η*(a) being established — [open: needs α, β, C and their second moments at the state, i.e. m⁻, signed ν, x and G products; M1 saves them].
- Net [CONTRADICTED for k=100, 2026-12-01; see the scope note below]: c(g) + the two-sided cap explains k=60 and k=100 qualitatively (per-realisation forms); k=300/500 is untested, now without a stated condition. Fixed-c g† cannot explain k=100 or k=300 (BESTGAIN S3; MSEgap L866–870). No quantitative J̄(g) computed here.
- **Scope note (theory_admin:tm5, expert fork theory2, 2026-12-01; follow-up request entry 2, active/inbox/2026-12-01_1301_theory-admin_followup-requests.md; to be checked by a separate theory fork, charter §9).** [facts: BESTGAIN rev 1.5, seed 5, 1 seed, 8 batches per state, F 2048, preliminary; order-1 parts as marked]
  - **What §11 says about the per-step best gain at a shared prior.** BG1′ (§1) defines g° as the minimiser of J̄_t(g) = E[J(θ_t + c(g)u(g)) | 𝓘_{t−1}] at ONE predictable prior m⁻. Only g varies. §2–§4 give its form (per-realisation optimum, second-moment quadratic, capped piecewise form, noisy numerator) and no location: "a closed form of g°" is not claimed (§6). So §11 makes no prediction of where g° lies on the bench. A comparison of two steps built on different priors is not a reading of J̄_t(g) at all.
  - **Which sentence the grids contradict.** The k=100 bullet's "The uncapped c(g) objective itself favours the small gain", and the Net line's "c(g) + the two-sided cap explains … k=100". msegap_B's u_c is the step of a separate shadow const memory, so u_c and u1 differ in m⁻ as well as in g (MSEgap_theory.md L855, L878). BESTGAIN rev 1.5 measures J̄(g) at the SHARED prior of this same MSE trajectory (replay exact, worst rel 0; BESTGAIN_theory.md L381) at the design's own scale and two-sided cap:
    - **MSE k=100:** argmin 0.62, bracket [0.595, 0.645], 2-SE union [0.52, 0.72], so unresolved. J̄(0.1) = −0.274, J̄(ĝ) = −0.932, J̄(0.62) = −1.006, J̄(1) = −0.751. J̄(ĝ) − J̄(0.1) = −0.658 (SE 0.065, crossed E12 (b), 7 dof): more gain is better, not the small gain. Cap-set cells 81/176, so this holds with the cap active (§3).
    - **MSE k=300:** g†_step in [0.45, 0.55], resolved. J̄(ĝ) − J̄(0.1) = −0.0171 (SE 0.0020). Cap-set cells 0/152. This is consistent with the k=300 bullet's "the derived gain wins slightly". That bullet's open part (α, β, C at the state) is not needed for the sign, which is now measured.
    - **CE (not in §11.5's MSE facts; for the same statement).** ĝ beats 0.1 at k=60, 100, 300: −0.00792 (SE 0.00076), −0.00304 (SE 0.00066), −0.000132 (SE 2.6e-5). The argmin is at the grid's top g = 1 at all three states, so the CE best gain is CENSORED at 1, not located (the grid ends at 1). The level J̄(0.1) = +5.3e-5 / +2.5e-4 / +1.5e-4 has no saved SE, so its sign is a READOUT, not a result (BESTGAIN_theory.md L419, readout caution 540c945).
  - **k=60 bullet.** No MSE k=60 state was gridded, so that bullet is not contradicted by measurement. It is also not supported: its pair differs in m⁻ in the same way, and the radius mechanism it cites (§3, "the radius falls", a reading) did not stop ĝ from beating 0.1 at k=100 with 81/176 cells cap-set. Its test is follow-up entry 1 (a k=60 save and grid, request to the active administrator).
  - **What replaces the reading.** The leading per-step candidate for the msegap_B / OH1 v4 MSE signs is the prior m⁻ each arm carries (estimator, not the gain target). It is [open] and tested by BGPRIOR (active/inbox/2026-12-01_1227_theory-admin_bestgain-prior-why.md → its contract; rev 3, md5 99d99ab2…, theory row BLOCK on M7 with M1–M6 met, BGPRIOR_theory.md L131; rev 4 filed 2026-12-01_1330, not yet audited at this check; corrected by the §9 check fork, 2026-12-01: it said "BLOCK at rev 2"). Nothing here is about more than one step or the end loss (BEST_STEP §8 L191).
  - **For citing contracts (D4, D6, DERIV S2).** Do not cite §11.5's k=100 or k=60 bullets, or its Net line, as the gain's per-step account. Cite this note's measured J̄(g) contrasts (preliminary, 1 seed) and §2–§4 for the form. §2's "g only picks the direction" does not describe the design's scale (scope note under §2).

### 11.6. Claims
- Claims: BG1′ [exact, trivial]; §2 per-realisation optimum and geometric reading [exact for Φ₁, oracle scale, under H]; the second-moment quadratic [truncation: Jensen gap]; the plug-in identity [exact algebra, truncation as an approximation, error shown non-small]; §3 per-realisation capped form with cap2 [exact piecewise], J̄'s kink only at atoms of g_s; §4 noisy numerator [exact under H] and the zero-step bookkeeping.
- Does not claim: a closed form of g°; the sign or size of the plug-in shift; that ρ̂(û(g)) falls with g; anything about training or end loss (L191); CE per-mode statements (L189).


OWED: rewrite the k_D > 52 bound in §3 (Theorem 1(b)) with correction A2 (k_D > 206) after checking it against the proof, moving the old version to theory/history/ | theory | none
OWED: rewrite §5's "has no averaging lag" with correction A6 after checking it against Theorem 5's proof, moving the old version to theory/history/ | theory | none
OWED: check corrections A1, A3, A4 and A5 against their proofs and write each into the statement it corrects, then move the status table and struck text to theory/history/ | theory | none
OWED: turn §7 (recommendation for OH1 v4) into a theory statement or drop it | theory | none
OWED: turn §9 (predictions scored) into a theory statement or drop it | theory | none
OWED: turn §11.5 (sign reproduction readings) into a theory statement or drop it | theory | none
