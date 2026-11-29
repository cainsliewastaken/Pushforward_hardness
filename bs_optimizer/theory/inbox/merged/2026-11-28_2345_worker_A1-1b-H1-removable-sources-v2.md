# H1 v2: removable sources in the bench transformer, and the exact radius past them (worker submission, 2026-11-28)

**For:** the theory admin. It supports A1 stage 1b (contract v2). It replaces v1 (`2026-11-28_2345_worker_A1-1b-H1-removable-sources.md`, md5 8ece87e6…, kept unchanged).

**Status:** unaudited. Nothing may rest on it until it is merged (WORKER_GUIDE §1(b)). Nothing in it was computed or run.

**v2 applies the audit `active/audits/s1b_H1_theory.md`:**
- F0: the non-degeneracy condition is renamed (N_LN), since BEST_STEP §8 already has a condition (N).
- F1: the LayerNorm sources are the zeros of the pole-cleared variance, with $\hat\tau=\infty$ when there is none. E1 is exact with no hypothesis and no threshold.
- E2: the weaker condition ${\rm head}(\hat\tau)\bar h(\hat\tau)\ne0$ replaces the rank condition.
- F2: the plain list of what is proved and what is open (§3.5).
- F3: the argument-principle count is mandatory. It certifies both the LayerNorm zeros and the pole list.
- F4: an exact Darboux prediction of the order-24/32 root test replaces the 10% band. In a miss, the estimator's truncation is listed first (R-H2b).
- E3 is restated without the mid-text correction.

**Marks:**
- **[exact]**: proved here, under the stated hypotheses;
- **[quoted]**: a classical result, cited and not re-proved;
- **[conjecture]**: not proved;
- **[truncation: …]**: with its parameter, as in BEST_STEP.

## 0. The model and the facts used

The model is `bench/yardstick_seq.py`. `bench/bso.py` imports it unchanged (bso.py line 4), and so does `bench/xmodel.py` (`import yardstick_seq as ys`, line 38). It uses these facts:

- **(A1) The residual stream is updated only by addition.** $h\leftarrow h+{\rm mix}$ (line 67) and $h\leftarrow h+\tanh(\cdot)W_2^\top+c_2$ (line 69). It starts as `emb[x] + pos` (line 63), which is affine in $\tau$ along a step.
- **(A2) The stream is read only through a LayerNorm with no parameters.** $LN(h)=c/\sqrt{{\rm mean}(c^2)+\epsilon}$, with $c=h-{\rm mean}(h)$ and $\epsilon=10^{-6}$ (lines 56–58).
  - The reads are $a=LN(h)$ for $q,k,v$ (lines 65–67), $m=LN(h)$ for the MLP (line 68), and the read-out (line 70).
  - No other operation takes $h$.
- **(A3)** The outputs are $LN(h_{\rm final})\,{\rm head}^\top+{\rm hb}$ (line 70).
- **(A4)** The weights are affine along a step, $W(\tau)=W+\tau\,dW$. The only non-polynomial maps are tanh, exp, the softmax division and LN.
- **(A5)** Each position has its own stream $h_t$. Other positions see $h_t$ only through $LN(h_t)$, as keys and values (lines 66–67; causal mask line 40).

**Notation:**
- $\delta=\tau-\tau_*$; $\bar x$ is the centring over the $D=48$ features.
- ${\rm mean}(x^2)=\frac1D\sum_ix_i^2$, without conjugation.
- **Pole-type sources** $\mathcal P$: tanh units and softmax denominators. **LayerNorm sources** $\mathcal B$: the five LayerNorms at each position (LNa0, LNm0, LNa1, LNm1, LNf).

## 1. Lemma (removable poles) [exact]

**Statement.** Let $h=\delta^{-k}P+Q$ near $\tau_*$ ($k\ge1$; $P$, $Q$ analytic), and assume
$$\textbf{(N}_{\rm LN}\textbf{)}\quad {\rm mean}(\bar P(\tau_*)^2)\ne0.$$
Let $LN(h)$ be continued analytically along paths in a punctured disc $0<|\delta|<r$ on which ${\rm mean}(\bar h^2)+\epsilon\ne0$. Then:
- $LN(h)$ is single-valued there;
- it extends analytically to $\tau_*$, with value $\pm\bar P(\tau_*)/\sqrt{{\rm mean}(\bar P(\tau_*)^2)}$;
- $\epsilon$ plays no part: this holds for every $\epsilon\ge0$.

**Proof.**
- ${\rm mean}(\bar h^2)+\epsilon=\delta^{-2k}N$, with $N={\rm mean}((\bar P+\delta^k\bar Q)^2)+\epsilon\delta^{2k}$ analytic and $N(\tau_*)\ne0$. So $\sqrt N$ is single-valued on a disc around $\tau_*$.
- Any continuation $\sigma$ of the square root satisfies $(\delta^k\sigma)^2=N$. So $\delta^k\sigma/\sqrt N\in\{\pm1\}$ is continuous along any path, closed paths included, and is therefore constant.
- So $LN(h)=\pm(\bar P+\delta^k\bar Q)/\sqrt N$, which is analytic at $\tau_*$. ∎

The winding of ${\rm mean}(\bar h^2)+\epsilon$ around $\tau_*$ is $-2k$, which is even.

## 2. Corollary (G′ fails at pole-type sources) [exact under the stated conditions]

**Residues.**
- **tanh unit $j$** at $(b,t)$, at a simple zero of $\cosh z$: $P(\tau_*)=W_2(\tau_*)_{:,j}/z'(\tau_*)$.
- **softmax row $t$** at a simple zero of $s$: $P(\tau_*)=(\sum_{j\le t}e_{tj}v_j)W_o^\top/s'(\tau_*)$, evaluated at $\tau_*$.
- Pole-type sources at the same $(\tau_*,t)$ add their $P$s.

**Statement.** Let $u\in\mathcal P$ have its pole at $\tau_*$. Assume:
- (i) (N_LN) holds for $h_t$ at $\tau_*$;
- (ii) no other source has its input in its singular set at $\tau_*$, apart from pole-type sources at $t$ that are already included in $P$.

Then every output is analytic at $\tau_*$. So $u$ gives no singularity of the outputs, and **G′ fails at $u$**.

**Proof.**
- Induction over the later operations.
- $h_t$ keeps the form $\delta^{-k}P+Q$ (A1).
- Each of its reads is an LN, which is analytic at $\tau_*$ by the Lemma (A2).
- Other streams see it only through those LNs (A5).
- The outputs are linear in an LN (A3). ∎

**Consequence for Theorem 3** (with Theorem 3's own $r_u$, BEST_STEP line 56, and $m=\max_ur_u$).
- If every source attaining $m$ is pole-type and meets (i)–(ii), and no other source's zero has modulus exactly $1/m$, the outputs are analytic on a neighbourhood of $|\tau|\le1/m$.
- So the radius is strictly greater than $1/m$, Theorem 3.2's bound (line 58) is strict, and Theorem 3.3 does not apply.

## 3. The exact radius past removable poles

### 3.1 Definition

**The pole set.**
- Fix $d$ and a position $t$ of a sequence.
- Let $\Pi_t(s)$ be the zeros, with multiplicity, of the pole-type inputs at $t$ ($\cosh z_{b,t,j}$ for every block and unit, and $s_{b,t}$) in $|\tau|<s$, for sources upstream of the LN in question.
- These inputs are analytic wherever every upstream LN output is analytic (by A2, they are built from LN outputs and affine weights).
- Each $\tau_*\in\Pi_t$ is a pole of $h_t$ of order $k_*\le$ its multiplicity, which is 1 unless zeros coincide.

**The pole-cleared variance** of LN source $u$ at $t$:
$$N_u(\tau)=h_u(\tau)\prod_{\tau_*\in\Pi_t}(\tau-\tau_*)^{2k_*},\qquad h_u={\rm mean}(\bar h_t^2)+\epsilon .$$
$N_u$ is analytic wherever $h_t$ is meromorphic with only the poles $\Pi_t$, by the Lemma's expansion.

At a pole, $N_u(\tau_*)$ is a non-zero multiple of ${\rm mean}(\bar P^2)$. **So a point where (N_LN) fails is a zero of $N_u$** [exact].

**The LayerNorm source zeros.**
- $\hat\tau_u(d)$ is a zero of smallest modulus of $N_u$ in the disc $|\tau|<\min_{v\in\mathcal B\text{ upstream of }u}|\hat\tau_v|$. Only LayerNorm sources bound the discs.
- $\hat\tau_u=\infty$ if there is none in the disc.
- $\hat r_u=1/|\hat\tau_u|$ ($0$ if $\hat\tau_u=\infty$), and $\hat m=\max_{u\in\mathcal B}\hat r_u$.

**Coinciding poles.** If pole-type zeros coincide at the same $(\tau_*,t)$, $k_*$ is the true pole order of $h_t$. That order can be below the multiplicity when residues cancel, and it is computed from the Laurent coefficients (the pole order is where they stop being zero). If it cannot be resolved numerically, $\tau_*$ is treated as a zero of $N_u$. That only shrinks the computed region, and it is labelled.

### 3.2 E1 (lower bound) [exact; no hypothesis]

**Statement.** The radius of $\sum_k\tau^kP_k(d)$ is at least $1/\hat m$. So $\hat m<1$ implies $d\in R$, and $\{m<1\}\subseteq\{\hat m<1\}\subseteq R$.

**Proof.** Let $\mathcal D=\{|\tau|<1/\hat m\}$. By induction over the operations in graph order: on $\mathcal D$ every LN output and every input of a pole-type source is analytic, and every stream is meromorphic with poles only at its $\Pi_t$.
- **Base:** (A1).
- **LN step at $t$:** $\mathcal D$ lies inside $u$'s disc. So $N_u$ has no zero in $\mathcal D$; otherwise $|\hat\tau_u|<1/\hat m$.
  - Hence $h_u\ne0$ on $\mathcal D\setminus\Pi_t$.
  - (N_LN) holds at every pole, since a failure would be a zero of $N_u$.
  - The Lemma removes each pole and gives a trivial sign monodromy around each one. $\mathcal D\setminus\Pi_t$ has loops generated by small loops around the points of $\Pi_t$, so the continuation is single-valued and analytic on $\mathcal D$.
- **Linear maps and exp** keep analyticity.
- **$1/s$ and $\tanh z$** of analytic inputs give isolated poles, which are added to a stream (A1). Their positions are zeros of the pole-type inputs, so they lie in $\Pi_t$.
- **Outputs:** linear in an LN (A3), so analytic on $\mathcal D$. Then BEST_STEP Theorem 1.1 (line 43) applies.

**The inclusion.** On $|\tau|<1/m$ no stream has a pole and no $h_u$ has a zero, so $|\hat\tau_u|\ge1/m$. ∎

**Homogeneity [exact].** $\hat r_u(sd)=s\,\hat r_u(d)$ for $s>0$, as in Theorem 3.1. All inputs along $sd$ at $\tau$ equal those along $d$ at $s\tau$.

**No real zeros [exact].** On real $\tau$ the weights are real, $h_u\ge\epsilon$ and no stream has a pole, since $\cosh z\ge1$ and $s>0$. So $N_u\ne0$ there, and every $\hat\tau_u$ is non-real, with its conjugate.

### 3.3 E2 (G′ at final-LayerNorm sources) [exact]

**Statement.** Let LNf source $u$ at $t$ attain $\hat m$ at $\hat\tau$, with $h_t$ analytic at $\hat\tau$ (that is, $\hat\tau\notin\Pi_t$). If
$${\rm head}(\hat\tau)\,\bar h_t(\hat\tau)\ne0\qquad({\rm head}(\hat\tau)={\rm head}+\hat\tau\,d{\rm head}),$$
then the outputs at $t$ are singular at $\hat\tau$, and G′ holds at $u$.

If $\hat\tau\in\Pi_t$ (a failure of (N_LN)), this is not covered; see §3.5.

**Proof.**
- $h_u(\hat\tau)=0$ with $\epsilon>0$ gives ${\rm mean}(\bar h^2)=-\epsilon$, so $\bar h(\hat\tau)\ne0$.
- A zero of odd order $j$ gives $LN\sim\bar h(\hat\tau)\,c\,(\tau-\hat\tau)^{-j/2}$, a branch point. Order $2j$ gives a pole of order $j$.
- Either way, the output ${\rm head}(\tau)LN+{\rm hb}$ is unbounded near $\hat\tau$, in the direction ${\rm head}(\hat\tau)\bar h(\hat\tau)\ne0$. ∎

A rank-48 condition on ${\rm head}(\hat\tau)$ is sufficient but is not needed.

### 3.4 E3 (membership on the boundary, final LayerNorm) [proved; uses the quoted Darboux transfer and the Dirichlet test]

**The Darboux transfer [quoted].** If $f=g(\tau)(1-\tau/\zeta)^{-\alpha}+(\text{analytic on a larger disc})$ with $g$ analytic at $\zeta$, then the coefficients are
$$[\tau^k]f=g(\zeta)\,\zeta^{-k}\,\frac{k^{\alpha-1}}{\Gamma(\alpha)}\,(1+O(1/k)).$$

**Statement.** Let $\hat m(d)=1$. Suppose the outputs' singularities on $|\tau|=1$ are finitely many conjugate pairs $\zeta_q,\bar\zeta_q$, each a zero of an LNf variance of odd order $j_q$, with $h_t$ analytic there, and the outputs are analytic on a larger disc apart from them.
1. If every $j_q=1$ (type $\alpha=\tfrac12$), the series converges at $\tau=1$, so $d\in R$.
2. If some $j_q\ge3$ ($\alpha=j_q/2\ge\tfrac32$), the series diverges at $\tau=1$, so $d\notin R$.

Zeros of even order give poles. For them $d\notin R$ when all the singularities on the circle are poles (BEST_STEP Theorem 3.3, line 59).

**Proof.**
- (1) The coefficients are $\sum_qC_qk^{-1/2}\zeta_q^{-k}+O(k^{-3/2})$, with $\zeta_q=e^{i\varphi_q}$ and $\varphi_q\notin2\pi\mathbb Z$ (non-real).
  - Each $\sum_kk^{-1/2}e^{-ik\varphi_q}$ converges by the Dirichlet test.
  - $\sum k^{-3/2}$ converges.
  - Abel's theorem gives the sum $f(1)$ (Theorem 1.1).
- (2) The terms $\sum_qC_qk^{j/2-1}\zeta_q^{-k}$ of the largest $j$ do not tend to 0. The average of their squared modulus over $k\le K$ grows, by the argument in Theorem 2's proof (line 54), so the terms do not tend to 0 and the series diverges. ∎

### 3.5 What is proved and what is open (F2)

- **Proved [exact]:**
  - $\{m<1\}\subseteq\{\hat m<1\}\subseteq R$ (E1);
  - G′ fails at tanh/softmax sources under (N_LN) and (ii) (Corollary);
  - G′ holds at LNf sources under ${\rm head}(\hat\tau)\bar h\ne0$ (E2);
  - boundary membership at LNf zeros: in R for simple zeros, not in R for higher odd orders (E3);
  - homogeneity of $\hat r_u$; no real zeros.
- **Conjecture:** G′ at inner LayerNorm zeros (LNa0, LNm0, LNa1, LNm1).
  - The square root enters $z$ and $q,k,v$, and tanh/softmax poles may accumulate at $\hat\tau$, which the Lemma does not cover.
  - It is decided per point by a monodromy test of the outputs around $\hat\tau$. A non-trivial monodromy proves a genuine singularity; a trivial result is inconclusive.
- **Open, checked numerically per point:** (S) for $\hat r_u$; the boundary type at inner LNs; an LNf zero at a pole point ($\hat\tau\in\Pi_t$).
- **Effect on the best value:**
  - The best loss over $\{\hat m<1\}$ is always an upper bound on $J^*$ [exact by E1].
  - If G′ fails at an inner-LN attaining source, R is strictly larger and $J^*$ may be lower. That is the one open item that can change the value.
  - Boundary membership changes only a label: R is replaced by its interior with the same best value (BEST_STEP §4, line 67).
  - (S) changes only whether Theorem 8's certificate applies.

### 3.6 The edge condition with $\hat m$

Theorem 8's proof (lines 133–140) uses homogeneity, $C^1$ constraint functions and the inclusion $\{\hat r_u<1,u\in A\}\subseteq R$ near $\bar d$. With $\hat r_u$ in place of $r_u$:
- homogeneity holds (§3.2), and the inclusion is E1;
- under (S) for $\hat\tau_u$ (simple zero of $N_u$, the only zero of that modulus apart from its conjugate, $\hat r_u$ continuous), $\nabla\hat r_u=-{\rm Re}(\overline{\hat\tau_u}\,\partial\hat\tau_u/\partial d)/|\hat\tau_u|^3$, with $\partial\hat\tau_u/\partial d=-(\partial N_u/\partial d)/N_u'(\hat\tau_u)$ (BEST_STEP line 131).
  - At a zero not in $\Pi_t$, $\partial N_u/N_u'=\partial h_u/h_u'$, so $h_u$ itself can be used.

So Theorem 8.1–8.2 hold for the edge of $\{\hat m\le1\}$ [exact under (S) for $\hat\tau$]. They are the edge condition of R itself when G′ holds at the active sources.

## 4. How it is computed, and the check against the 1a root test

**Evaluation** (complex128):
- The network is evaluated at complex $\theta+\tau d$ as is. Near a removable $\tau_*$, $h_t$ is large but finite, and LN's scale invariance keeps $LN(h_t)$ finite. Points closer than $10^{-8}|\tau_*|$ to a pole are not evaluated; there is no such constraint at other points.
- **The square root** (`.sqrt()`, line 58, takes the principal branch) is continued along the path from 0 by unwrapping the phase of $h_u$. A step is accepted when $|\Delta\arg h_u|<\pi/2$, and refined otherwise; this rule is exact.
- By the Lemma, the side on which a pole is passed does not matter.

**Mandatory certified count (F3)** [exact; the argument principle, quoted]. At every point $d$ where $\hat m$ is reported, at every position and for every LN source, on the shared circles $|\tau|=s_{\rm in}$, $s_{\rm out}$:
1. **The pole list.** Count the zeros of $\cosh z$ and of $s$ for every pole-type source at that position, by the argument principle. These inputs are analytic inside the search disc (§3.1). The count is compared with the poles found by Newton, which must match it exactly. The list is never taken from the search alone.
2. **The LN zeros.** The zeros of $N_u$ inside the circle equal the winding number of $h_u$ plus $\sum2k_*$ over the certified poles inside.
3. **Nearest zero:**
   - $s_{\rm in}=(1-\eta)/\hat m$: the count is 0 for every LN source;
   - $s_{\rm out}=(1+\eta)/\hat m$: the count equals the number of Newton-resolved zeros in the annulus.

   This determines $\hat m$ exactly. $\eta$ (0.02) sets only the cost, not the result. The quadrature is accepted when every phase step is below $\pi/2$; otherwise the number of points is doubled.
4. Sources whose search disc is smaller than $s_{\rm out}$ are counted on their own sequence's circle at $(1-\eta)$ times their disc.

**Seeds** (Newton finds the zero; the count certifies it):
- the roots of each $h_u$'s Taylor series inside 0.9 of its series disc [truncation: order $K_g$; seeds only];
- for the zeros created next to a pole, $\tau_*+1/w$, with $w$ a root of ${\rm mean}(\bar P^2)w^2+2\,{\rm mean}(\bar P\bar Q)w+{\rm mean}(\bar Q^2)+\epsilon=0$ [truncation: first order in $\delta$; seed only];
- any zero the count reveals and Newton has not yet found is searched from points of the circle where $|N_u|$ is smallest.

**The root-test cross-check, predicted exactly (F4).** The root test reads the norms $n_k=\|c_k\|_2$ of the output coefficients over all outputs of the set (`rootR.py`). When the singularities nearest to 0 are LNf zeros of odd order (E3's type), the transfer of §3.4 gives
$$c_k=\sum_q2\,{\rm Re}\Big[C_q\,\zeta_q^{-k}\,\frac{k^{j_q/2-1}}{\Gamma(j_q/2)}\Big](1+O(1/k)),\qquad C_q=\frac{{\rm head}(\zeta_q)\,\bar h_t(\zeta_q)}{\big(-\zeta_q\,g_q\big)^{1/2}},$$
- $g_q$ is the leading coefficient of $h_u$ at $\zeta_q$: $h_u\approx g_q(\tau-\zeta_q)^{j_q}$, so $h_u=(-\zeta_qg_q)(1-\tau/\zeta_q)^{j_q}$ for $j_q=1$. For $j_q>1$ the power $(\cdot)^{1/2}$ becomes $(\cdot)^{j_q/2}$ with $(-\zeta_q)^{j_q}g_q$.
- The square-root sign is the continued branch.
- Each output coordinate sits at its own position $t$, and the sum runs over the LNf zeros with $|\zeta_q|\le1.3\min_q|\zeta_q|$.
- [truncation: the leading Darboux term per singularity; $O(1/k)$ and singularities beyond $1.3\min|\zeta|$ are dropped. These are relative $O((1/1.3)^{K/2})$, about 0.04 at $k=12$.]

**The predicted root test.** Apply `rootR.radius_from_norms` to the predicted $n_k$ for $k=0..24$ and $0..32$, using the 1a values for $k<K/2$ (they do not enter the fit). That gives $\hat\rho_{24}^{\rm pred}$ and $\hat\rho_{32}^{\rm pred}$. Compare them, and the predicted $n_k$ for $k\ge12$, with the saved 1a norm vectors (pinned by the 1a manifest).
- **The $k^{-1/2}$ factor alone** makes the estimate exceed $|\zeta|$ by about $k^{1/(2k)}$: 1.068 at 24 and 1.056 at 32. That bias falls with $K$, the direction seen in F10/F12. The rest comes from $|C_q|$ and the interference of the conjugate pairs.
- **An inner-LN attaining zero** (type not proved): no prediction is made, and the comparison is reported only.

**Miss rule (R-H2b order).** A disagreement between the predicted and the saved root test is explained in this order:
1. the estimator: the finite-$K$ truncation, the dropped Darboux terms, the window and the fit;
2. the object: the root test reads the outputs' series on the set, not the loss;
3. a bug.

It is recorded as a property of the estimator whenever the exact-side checks pass (the certified count, the Newton residuals, the branch rule, E1's inclusion). It never blocks. A violation of $1/\hat m\ge1/m$ is an exact internal check (E1), and a violation is a bug.

**Predictions for the 1a points** (blind; 1 seed, 1 state, preliminary). The rows are the 1a points. The columns are the 1a root test at orders 24/32 (to be read from the pinned 1a `results.json`, quoted here from F10/F12), the predicted $1/\hat m$, the predicted Theorem 3 value $1/m$, and the predicted relative difference between the Darboux-predicted and saved $\hat\rho$ at both orders.

| Point | 1a $\hat\rho$ 24 / 32 | $1/\hat m$ | $1/m$ | Darboux vs saved |
|---|---|---|---|---|
| $d_{\rm SOAP}$ on $D$ | 2.560 / 2.447 | 2.40 (2.28–2.50) | 2.32 (2.15–2.45) | ≤1% (80%), ≤3% (95%) |
| $d_{\rm SOAP}$ on $F$ | 2.618 / 2.451 | 2.40 (2.28–2.50) | 2.32 (2.15–2.45) | same |
| pcg2 start | 0.8389 / 0.8394 | 0.80 (0.77–0.84) | 0.78 (0.74–0.83) | same |
| `lbmin` start | 1.0125 / 0.9184 | 0.87 (0.83–0.91) | 0.85 (0.79–0.90) | ≤3% (70%) |
| check-1 points (3) | 0.207–0.210 / 0.201–0.204 | 0.190 (0.18–0.20) | 0.185 (0.17–0.20) | ≤3% (70%) |

- The pcg2 and check-1 values are below v1's. With F4's $k^{1/(2k)}$ bias, $1/\hat m\approx\hat\rho_{32}/1.056$ when one LNf pair dominates.
- $(1/\hat m)/(1/m)$ is predicted in [1.00, 1.10], median 1.03. The probability that a pole-type source attains $m$ is 0.6 at each point.
- The source attaining $\hat m$ at $d_{\rm SOAP}$ is LNf at a tanh1-pole position (80%).
- Inner-LN monodromy is non-trivial wherever an inner LN attains (90%).

## Lookups

- **Theory:** BEST_STEP (md5 3840590332a7191c9955fa8656912262):
  - Theorem 1.1 (line 43), Theorem 2's proof (line 54);
  - Theorem 3 (lines 56–61), §4 (line 67), (S) (line 131), Theorem 8 (lines 133–140), §8 (lines 181–191);
  - the audit `active/audits/s1b_H1_theory.md`.
- **Quoted results:** the argument principle; the Darboux transfer; the Dirichlet test; Abel's theorem.
- **Code:** yardstick_seq.py lines 40, 56–58, 63–70; bso.py line 4; xmodel.py line 38; series.py lines 64–73; rootR.py.
- **Facts:** F10, F12, preliminary.
