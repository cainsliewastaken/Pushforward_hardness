# H1: removable sources in the bench transformer, and the exact radius past them

**Canonical (merged by the theory admin, 2026-11-28).**
- Source: `theory/inbox/merged/2026-11-28_2345_worker_A1-1b-H1-removable-sources-v3.md` (md5 644f929fc744f3643f58da00624099a7).
- Audits: `active/audits/s1b_H1_theory.md` (v1), `s1b_v2_theory.md` (v2) and `s1b_v3_theory.md` (v3: MERGEABLE).
- The text below is v3 unchanged, apart from this header, the status line, and the mark [open] on the inner-LN G′ conjecture (§3.5).
- Builds on BEST_STEP Theorems 1, 3, 8 and (S), and never contradicts them. Theorem 3.2's bound stands. The Corollary is a statement about Theorem 3.3's hypothesis G′, consistent with BEST_STEP §8.

**Admin notes (non-blocking, from `s1b_v3_theory.md`):**
- (n1) §4's dropped-share bound counts zeros only up to $2/\hat m$. Each zero farther out contributes at most $2^{-2k}$ relative. The bound is evaluated at the indices the envelope selects (down to $k=K/2-7$).
- (n2) The derivative acceptance uses the same finite difference as Newton. In contract v3 that is a central difference, not a forward one.

**For:** A1 stage 1b (contract v3).

**History:** v1 and v2 are in `theory/inbox/merged/`.

**v3 applies `active/audits/s1b_v2_theory.md`:**
- a1: $\Pi_t$ is defined inside the source's own search disc, and the clash with the softmax $s$ is removed;
- a2: the sampling caveat is stated, and a derivative-based acceptance is added;
- a3: the $C_q$ exponent stays $1/2$, and each conjugate pair is counted once;
- a4: the Darboux prediction covers every order the envelope reaches; measured low orders are compared, never spliced in;
- a5: the truncation is bounded from the certified list of zeros, with its multiplicity;
- a6: rootR's bias factors are those of Lemma E0;
- E3 states $C_q\ne0$ as a hypothesis, and the inner-LN monodromy test is read as in N-b1.

§§0–3 are otherwise as in v2, which the audit found mergeable. §4 and its predictions are re-derived.

**Status:** audited and merged (theory admin, 2026-11-28). Nothing in it was computed or run.

**Marks:** [exact] proved here under the stated hypotheses; [quoted]; [open] (a conjecture, not proved); [truncation: …].

## 0. The model and the facts used

The model is `bench/yardstick_seq.py`, imported unchanged by `bench/bso.py` (line 4) and `bench/xmodel.py` (`import yardstick_seq as ys`, line 38).

- **(A1) Updates by addition only.** $h\leftarrow h+{\rm mix}$ (line 67), $h\leftarrow h+\tanh(\cdot)W_2^\top+c_2$ (line 69). The stream starts as `emb[x] + pos` (line 63), affine in $\tau$.
- **(A2) Reads only through the LayerNorm with no parameters,** $LN(h)=c/\sqrt{{\rm mean}(c^2)+\epsilon}$, $\epsilon=10^{-6}$ (lines 56–58).
  - The reads: $a$ for $q,k,v$ (lines 65–67), $m$ (line 68), the read-out (line 70).
  - No other operation takes $h$.
- **(A3)** The outputs are $LN(h_{\rm final})\,{\rm head}^\top+{\rm hb}$ (line 70).
- **(A4)** The weights are affine along a step. The only non-polynomial maps are tanh, exp, the softmax division and LN.
- **(A5)** Other positions see $h_t$ only through $LN(h_t)$ (lines 66–67; mask line 40).

**Notation:**
- $\delta=\tau-\tau_*$; $\bar x$ is the centring over $D=48$ features.
- ${\rm mean}(x^2)$ has no conjugate.
- $\sigma_{b,t}$ is the softmax denominator, written $s$ in v1–v2.
- **Pole-type sources** $\mathcal P$: tanh units and softmax denominators. **LayerNorm sources** $\mathcal B$: LNa0, LNm0, LNa1, LNm1 and LNf at each position.

## 1. Lemma (removable poles) [exact]

**Statement.** Let $h=\delta^{-k}P+Q$ near $\tau_*$, with $P$, $Q$ analytic, and assume
$$\textbf{(N}_{\rm LN}\textbf{)}\quad{\rm mean}(\bar P(\tau_*)^2)\ne0.$$
Let $LN(h)$ be continued along paths in $0<|\delta|<r$, where ${\rm mean}(\bar h^2)+\epsilon\ne0$. Then $LN(h)$ is single-valued there, and it extends analytically to $\tau_*$ with value $\pm\bar P/\sqrt{{\rm mean}(\bar P^2)}$. This holds for every $\epsilon\ge0$.

**Proof.**
- ${\rm mean}(\bar h^2)+\epsilon=\delta^{-2k}N$, with $N={\rm mean}((\bar P+\delta^k\bar Q)^2)+\epsilon\delta^{2k}$ analytic and $N(\tau_*)\ne0$.
- Any continuation $\varsigma$ of the square root has $(\delta^k\varsigma)^2=N$, so $\delta^k\varsigma/\sqrt N\in\{\pm1\}$ is constant along every path.
- Hence $LN=\pm(\bar P+\delta^k\bar Q)/\sqrt N$. ∎

The winding of ${\rm mean}(\bar h^2)+\epsilon$ around $\tau_*$ is $-2k$, which is even.

## 2. Corollary (G′ fails at pole-type sources) [exact under (i)–(ii)]

**Residues.**
- tanh unit $j$ at $(b,t)$, at a simple zero of $\cosh z$: $P=W_2(\tau_*)_{:,j}/z'(\tau_*)$.
- softmax row $t$, at a simple zero of $\sigma$: $P=(\sum_{j\le t}e_{tj}v_j)W_o^\top/\sigma'(\tau_*)$.
- Coinciding pole-type sources at $(\tau_*,t)$ add their $P$s.

**Statement.** For $u\in\mathcal P$ with its pole at $\tau_*$, assume:
- (i) (N_LN) at $\tau_*$;
- (ii) no other source has its input in its singular set at $\tau_*$, apart from those already summed in $P$.

Then every output is analytic at $\tau_*$, and G′ fails at $u$.

**Proof.** Induction over the later operations, by (A1)–(A3) and (A5) and the Lemma. ∎

**Consequence.** If every source attaining Theorem 3's $m$ is pole-type and meets (i)–(ii), and no other source's zero lies on $|\tau|=1/m$, then the radius is $>1/m$. Theorem 3.2's bound is then strict, and Theorem 3.3 does not apply.

## 3. The exact radius past removable poles

### 3.1 Definition

**The search disc.** For an LN source $u$ at position $t$, $\Delta_u=\{|\tau|<\min_{v\in\mathcal B\text{ upstream of }u}|\hat\tau_v|\}$.

**The pole list** (a1). $\Pi_u$ is the set of zeros, with multiplicity, in $\Delta_u$ of the pole-type inputs upstream of $u$ at position $t$: $\cosh z_{b,t,j}$ and $\sigma_{b,t}$.
- These inputs are analytic on $\Delta_u$ by induction, since they are built from LN outputs and affine weights.
- Each $\tau_*\in\Pi_u$ is a pole of $h_t$ of order $k_*$. $k_*$ is the true pole order, read from the Laurent coefficients; it is below the multiplicity only when residues cancel.

**The pole-cleared variance.**
$$N_u(\tau)=h_u(\tau)\prod_{\tau_*\in\Pi_u}(\tau-\tau_*)^{2k_*},\qquad h_u={\rm mean}(\bar h_t^2)+\epsilon .$$
$N_u$ is analytic on $\Delta_u$. $N_u(\tau_*)$ is a non-zero multiple of ${\rm mean}(\bar P^2)$, so **a failure of (N_LN) is a zero of $N_u$** [exact].

**The LayerNorm source zeros.**
- $\hat\tau_u$ is a zero of smallest modulus of $N_u$ in $\Delta_u$; $\hat\tau_u=\infty$ if there is none.
- $\hat r_u=1/|\hat\tau_u|$ (0 if $\hat\tau_u=\infty$), and $\hat m=\max_{u\in\mathcal B}\hat r_u$.

An unresolvable coincidence of poles is treated as a zero of $N_u$. That only shrinks the computed region, and it is labelled.

### 3.2 E1 [exact; no hypothesis]

**Statement.** The radius of $\sum_k\tau^kP_k(d)$ is at least $1/\hat m$. Hence $\{m<1\}\subseteq\{\hat m<1\}\subseteq R$.

**Proof** (as in v2). On $\mathcal D=\{|\tau|<1/\hat m\}\subseteq\Delta_u$:
- no $N_u$ has a zero;
- (N_LN) holds at every pole;
- the Lemma removes every pole, with trivial monodromy around each;
- linear maps and exp keep analyticity, and the poles of $1/\sigma$ and $\tanh z$ are added to the streams and lie in the pole lists;
- the outputs are analytic on $\mathcal D$, and Theorem 1.1 applies.

On $|\tau|<1/m$ there are no poles and no zeros of any $h_u$, so $|\hat\tau_u|\ge1/m$. ∎

**Homogeneity [exact]:** $\hat r_u(sd)=s\,\hat r_u(d)$.

**No real zeros [exact]:** on real $\tau$, $h_u\ge\epsilon$, $\cosh z\ge1$ and $\sigma>0$. So every $\hat\tau_u$ is non-real and comes with its conjugate.

### 3.3 E2 (G′ at LNf sources) [exact]

**Statement.** Let LNf source $u$ at $t$ attain $\hat m$ at $\hat\tau\notin\Pi_u$, with ${\rm head}(\hat\tau)\bar h_t(\hat\tau)\ne0$. Then the outputs at $t$ are singular at $\hat\tau$.

**Proof.**
- $h_u(\hat\tau)=0$ with $\epsilon>0$ gives $\bar h(\hat\tau)\ne0$.
- A zero of odd order $j$ gives a branch point of type $(\tau-\hat\tau)^{-j/2}$; order $2j$ gives a pole of order $j$.
- The output is unbounded in the direction ${\rm head}(\hat\tau)\bar h(\hat\tau)$. ∎

The case $\hat\tau\in\Pi_u$ is open (§3.5).

### 3.4 E3 (membership on the boundary, LNf) [proved; uses the quoted Darboux transfer and the Dirichlet test]

**The Darboux transfer [quoted].** If $f=g(\tau)(1-\tau/\zeta)^{-\alpha}+(\text{analytic on a larger disc})$, with $g$ analytic at $\zeta$, then
$$[\tau^k]f=g(\zeta)\,\zeta^{-k}\,\frac{k^{\alpha-1}}{\Gamma(\alpha)}\,(1+O(1/k)).$$

**Statement.** Let $\hat m(d)=1$. Suppose that:
- the outputs' singularities on $|\tau|=1$ are finitely many conjugate pairs $\zeta_q,\bar\zeta_q$;
- each is a zero of odd order $j_q$ of an LNf variance, with $\zeta_q\notin\Pi_u$;
- each has a non-zero coefficient $C_q$ (§4), which is implied by E2's condition;
- the outputs are analytic on a larger disc apart from these.

Then:
1. if every $j_q=1$, the series converges at $\tau=1$, so $d\in R$;
2. if some $j_q\ge3$, it diverges, so $d\notin R$.

Even orders give poles. For them $d\notin R$ when all the singularities on the circle are poles (Theorem 3.3).

**Proof.**
- (1) The coefficients are $\sum_q2{\rm Re}[C_qk^{-1/2}\zeta_q^{-k}]/\Gamma(\tfrac12)+O(k^{-3/2})$, with $\zeta_q=e^{i\varphi_q}$ non-real. The Dirichlet test, the convergence of $\sum k^{-3/2}$ and Abel's theorem (Theorem 1.1) give the result.
- (2) The terms $k^{j/2-1}$ of the largest $j$ do not tend to 0, by Theorem 2's averaging argument (BEST_STEP line 54). ∎

### 3.5 Proved and open

- **Proved:**
  - $\{m<1\}\subseteq\{\hat m<1\}\subseteq R$;
  - G′ fails at pole-type sources under (i)–(ii);
  - G′ holds at LNf sources under ${\rm head}\cdot\bar h\ne0$;
  - E3;
  - homogeneity; no real zeros.
- **[open] Conjecture:** G′ at inner-LN zeros. See N-b1 in §4 for what the monodromy test can show.
- **Open, checked numerically per point:** (S) for $\hat r_u$; the boundary type at inner LNs; an LNf zero lying on a pole ($\hat\tau\in\Pi_u$).
- **Effect on the best value:**
  - the best loss on $\{\hat m<1\}$ is an upper bound on $J^*$ [exact];
  - only a failure of G′ at an inner-LN attaining zero can lower $J^*$;
  - boundary membership and (S) change only labels and certificates.

### 3.6 The edge condition with $\hat m$ (as in v2)

Under (S) for $\hat\tau_u$, $\nabla\hat r_u=-{\rm Re}(\overline{\hat\tau_u}\,\partial\hat\tau_u/\partial d)/|\hat\tau_u|^3$, with $\partial\hat\tau_u/\partial d=-(\partial h_u/\partial d)/h_u'(\hat\tau_u)$ at a zero outside $\Pi_u$ (BEST_STEP line 131). Theorem 8.1–8.2 then hold for $\{\hat m\le1\}$, by homogeneity and E1 [exact under (S)].

## 4. Computation, and the predicted root test

**Evaluation.**
- complex128 at $\theta+\tau d$, as is;
- points within $10^{-8}|\tau_*|$ of a pole are not evaluated;
- the square root (line 58 takes the principal branch) is continued by unwrapping the phase of $h_u$ along the path from 0, with steps $|\Delta\arg|<\pi/2$, refined otherwise.

**Mandatory certified count** [the argument principle, quoted]. At every reported point, at every position, for every LN source, on $|\tau|=(1\mp\eta)/\hat m$ ($\eta=0.02$; it sets only the cost):
1. **The pole list:** the zeros of every $\cosh z$ and $\sigma$ at that position, counted, and matched one to one with Newton.
2. **The LN zeros:** zeros of $N_u$ = winding of $h_u$ + $\sum2k_*$.
3. **Nearest zero:** 0 inside; the resolved count in the annulus.
4. Sources with smaller discs are counted on their own sequence's circle at $(1-\eta)$ times their disc.

**Sampling (a2).** The phase-step rule is a sampling criterion. A zero closer to the circle than the sample spacing can alias. So a count is accepted only if, in addition, $|f'/f|\cdot\Delta\ell<\pi/2$ at every sample, where $\Delta\ell$ is the arc length to the next sample and $f'$ is computed by the forward difference used in Newton. Otherwise the number of points is doubled, up to 4096.
- This makes aliasing unlikely, not impossible. A zero that is missed this way would also contradict the Newton list in the annulus count, which is the second guard.
- [not exact: a sampling criterion; stated as such]

**Seeds** (for Newton; the count certifies the result): Taylor roots at order $K_g=16$ inside 0.9 of each series disc; $\tau_*+1/w$ next to each pole [truncation: first order in $\delta$]; and circle points where $|N_u|$ is smallest.

**The Darboux prediction of the root test (a3–a6).**

`rootR` reads $n_k=\|c_k\|_2$ over all outputs of the set, the envelope $e_k=\max(n_{k-7},\dots,n_k)$ for $k\in[K/2,K]$, and a least-squares slope.

- **Predicted coefficients.** When the nearest singularities are LNf zeros of odd order:
$$c_k=\sum_{q}2\,{\rm Re}\Big[C_q\,\zeta_q^{-k}\,\frac{k^{j_q/2-1}}{\Gamma(j_q/2)}\Big](1+O(1/k)),\qquad C_q=\frac{{\rm head}(\zeta_q)\,\bar h_t(\zeta_q)}{\big((-\zeta_q)^{j_q}g_q\big)^{1/2}}\quad\text{(a3)},$$
  - $h_u=g_q(\tau-\zeta_q)^{j_q}+\dots$; the exponent of the denominator is $1/2$ for every $j_q$;
  - $q$ runs over **one zero per conjugate pair**, each counted once in the $2{\rm Re}$;
  - each $C_q$ sits on the output coordinates of its own position;
  - the square-root sign is the continued branch.
- **Which zeros are kept (a5).** Every certified LNf zero on $D$ with $|\zeta_q|\le1.3/\hat m$, at all $1024\times32$ positions. They are available from the count, extended to radius $1.3/\hat m$ wherever that circle lies inside the source's disc.
  - **Dropped:** LNf zeros beyond $1.3/\hat m$, zeros not countable (where an upstream LN zero lies inside $1.3/\hat m$), and inner-LN singularities.
  - **Bound on the dropped share of $n_k^2$:** about $(M_{\rm far}/M_{\rm near})\cdot1.3^{-2k}\cdot(\overline{|C|^2}_{\rm far}/\overline{|C|^2}_{\rm near})$. $M_{\rm near}$ is the certified count. $M_{\rm far}$ is the certified count in $1.3/\hat m\le|\tau|<2/\hat m$ where countable, with the uncountable positions reported separately. The $|C|^2$ ratio is taken as 1 [truncation: the far $|C|$ is not computed].
  - The bound is reported for each $k$ the fit uses. The prediction is called meaningful only where the bound is below 0.1 at every such $k$.
- **Every order the envelope reaches (a4).**
  - For decaying coefficients the envelope takes $e_k=n_{k-7}$: the fit over $k=12..24$ uses $n_5..n_{17}$, and over $16..32$ uses $n_9..n_{25}$ (Lemma E0, A1-T-asym v2 §1).
  - So $n_k$ is predicted by the formula above for every $k\ge K/2-7$, the predicted root test is $\hat\rho^{\rm pred}_K=$ `rootR.radius_from_norms` of the predicted vector, and the indices the envelope selected are reported.
  - **Measured low orders are never spliced in.** They are compared with the predicted $n_k$ index by index, and reported.
  - At $k$ as low as 5 the leading term is weak, so a worse fit at order 24 than at 32 is expected [truncation: the leading Darboux term at low $k$].
- **The bias of `rootR` (a6).** For $n_k\propto k^{-1/2}\rho^{-k}$, `rootR` reads $\rho\cdot e^{s_K/2}$ (Lemma E0):
  - decaying ($\rho>1$): ×1.050 at $K=24$, ×1.032 at $K=32$;
  - growing ($\rho<1$): ×1.029 at 24, ×1.022 at 32.

  v2's $k^{1/(2k)}$ was the bias of the naive root $|c_k|^{1/k}$, not of the fit.
- **Inner-LN attaining zero:** its type is not proved, so no prediction is made, and the comparison is reported only.

**Miss rule (R-H2b order).**
1. The estimator: finite $K$, the dropped terms, the envelope window and the fit.
2. The object: the outputs' series on the set.
3. A bug.

A miss is recorded as a property of the estimator whenever the exact-side checks pass. It never blocks. A violation of $1/\hat m\ge1/m$ is a bug (E1).

**The monodromy test at an inner LN (N-b1).** Odd-order inner zeros drive tanh and exp with a $(\tau-\hat\tau)^{-1/2}$ input, so poles and the LNf zeros they create can accumulate at $\hat\tau$.
- A non-trivial monodromy around $|\tau-\hat\tau|=\varepsilon|\hat\tau|$, with $\varepsilon$ down to $10^{-4}$, proves that a genuine singularity lies inside that circle, so the radius is at most $(1+\varepsilon)|\hat\tau|$. It is reported in that form, not as "singular at $\hat\tau$".
- Created LNf zeros inside $|\hat\tau|$ may themselves attain $\hat m$, and are then genuine by E2.

**Predictions for the 1a points** (blind; 1 seed, 1 state, preliminary). The 1a values are root-test estimates, read from the pinned 1a `results.json` at run time and quoted here from F10/F12 and run.log lines 31–42.
- The rows are the 1a points.
- The columns are the 1a estimate at orders 24/32; the regime; $\hat\rho_{24}$ and $\hat\rho_{32}$ divided by their Lemma E0 factors; the predicted $1/\hat m$; and the predicted ratio $(1/\hat m)/(1/m)$.

| Point | 1a $\hat\rho$ 24 / 32 | Regime | ÷ E0 factor (24 / 32) | $1/\hat m$ | $(1/\hat m)/(1/m)$ |
|---|---|---|---|---|---|
| $d_{\rm SOAP}$ on $D$ | 2.560 / 2.447 | decaying | 2.438 / 2.371 | 2.35 (2.22–2.42) | 1.000 (75%); otherwise ≤1.05 |
| $d_{\rm SOAP}$ on $F$ | 2.618 / 2.451 | decaying | 2.493 / 2.375 | 2.35 (2.22–2.42) | same |
| pcg2 start | 0.8389 / 0.8394 | growing | 0.815 / 0.821 | 0.815 (0.79–0.83) | same |
| `lbmin` start | 1.0125 / 0.9184 | growing | 0.984 / 0.899 | 0.89 (0.84–0.92) | same |
| check-1 points (3) | 0.207–0.210 / 0.201–0.204 | growing | 0.201–0.204 / 0.197–0.200 | 0.197 (0.19–0.20) | same |

- **How the central values follow.** Where the two orders disagree after correction, more than one term contributes. $\hat\rho_K$ then decreases toward $\rho$ (log-convexity of the envelope), so the order-32 corrected value is an upper bound, and the central value is placed slightly below it.
- **Ratio 1.000:** a created LNf zero lies generically inward of its pole, by near-antipodality of the pair. Theorem 3's disc then contains it as well, and the same zero attains both $m$ and $\hat m$. This corrects v2's median 1.03, as the theory admin found.
- **Attaining source at $d_{\rm SOAP}$:** an LNf zero created next to a tanh1 pole (80%), another created LNf zero (12%), an inner LN (8%).
- **Darboux predicted against saved:**
  - at order 32, within 3% at $d_{\rm SOAP}$ (60%) and within 1% (30%);
  - order 24 worse than order 32 at most points (70%, a4);
  - pcg2 within 3% (65%);
  - `lbmin` and the check-1 points within 5% (60%);
  - "meaningful" (dropped-share bound below 0.1) at $d_{\rm SOAP}$ for $k\ge16$ (60%).

## Lookups

- **Theory:** BEST_STEP (md5 3840590332a7191c9955fa8656912262): Theorem 1.1 (line 43), Theorem 2's proof (line 54), Theorem 3 (lines 56–61), §4 (line 67), (S) (line 131), Theorem 8 (lines 133–140), §8 (lines 181–191).
- **Audits:** `s1b_H1_theory.md` (v1), `s1b_v2_theory.md` (v2; a1–a6, N-b1).
- **Lemma E0:** A1-T-asym v2 §1 (closed, C9; used only for the estimator's bias in a cross-check).
- **Quoted results:** the argument principle, the Darboux transfer, the Dirichlet test, Abel's theorem.
- **Code:** yardstick_seq.py lines 40, 56–58, 63–70; bso.py line 4; xmodel.py line 38; rootR.py (window 8, fit over $[K/2,K]$).
- **Facts:** F10, F12, run.log lines 31–42 (preliminary).
