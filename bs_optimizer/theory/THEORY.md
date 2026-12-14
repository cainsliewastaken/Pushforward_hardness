# Theory: an optimizer from the best step

This file is the project's theory: our current rigorous model of what a training step does, built on `../../best_step/BEST_STEP.md` (cited as BS). Every statement is proved here or in BS, or is marked as not proved. It is used to predict the outcome of experiments, and it is rewritten in place when a prediction shows it wrong or incomplete.

Older records cite the eight theory files merged into this one on 2026-12-07 (DESIGN, TOOLS, ESTIMATORS, H1_removable_sources, MEMORY_GAIN, PERFLOP, ACCOUNTS, README) and their ids; `history/ID_MAP.md` says where each is now.

Run measurements are in `../knowledge/`; facts are in `../knowledge/`, and only a few labelled readings are cited here, where they set a statement's scope. The numerical checks of the statements, and the history, are in `history/`; plans and process are in `../active/` and the charter.

**Scope.** Everything is one step at one state θ unless marked [model]. Nothing is claimed about more than one step or about the final loss (BS §8). For cross-entropy, nothing is claimed per kernel mode (BS §8).

**Reading rule for every order-1 quantity** (§2.1–2.5, §4.9, §5). These drop $R$ (order 1, kernel at θ). They are read as one-step decreases only at steps where the order-1 step is inside $R$ and the cap does not bind. Where the cap binds, the step is the minimiser on $[0,\rho(u))$ (Theorem 6.1(2)), and these formulas are properties of the model, not of the loss. Quantities computed with $R$ dropped are labelled "[truncation: R dropped]" wherever $\eta^*\ge\rho(u)$.

**Marks.**
- **[exact]**: proved under the stated hypotheses only.
- **[truncation: what, parameter]**: an approximation; says what is dropped and the parameter that controls it.
- **[model: what]**: holds only under an assumed model (a distributional form, or a frozen recursion standing in for training). Not a theory result.
- **[open]**: not proved.

---

## 0. Setting and notation

Notation is BS §2. In addition:

- $G=\Psi^\top H_\ell\Psi/n$, symmetric positive semi-definite. Squared error: $H_\ell=I$, and $G$ has the same non-zero spectrum as $K$. Cross-entropy: $H_\ell$ is the block-diagonal softmax Hessian **[truncation: the loss to order 2 in the output change; the order $\ell_o$ is a parameter, and $\ell_o>2$ gives no quadratic]**.
- For squared error, $\hat\phi_k=\Psi^\top v_k/(n\sqrt{\lambda_k})$ are the kernel modes mapped to weight space ($v_k^\top v_l/n=\delta_{kl}$); they are the eigenvectors of $G$, and $\Psi\hat\phi_k=\sqrt{\lambda_k}v_k$.
- $x=\nabla L(\theta)$ is the full-data gradient. $\bar g=\mathbb E[\nabla L(\theta)\mid\mathcal I]=\Psi^\top\bar E/n$ is the gradient at the conditional-mean residual (BS Theorem 9). $\hat g$ is a batch gradient.
- **(H1)** $\bar g\in{\rm range}(G)$. It holds for $x$ and $\bar g$: for squared error ${\rm range}(\Psi^\top)={\rm range}(G)$; for cross-entropy each point's softmax-minus-label sums to zero over classes, so it lies in ${\rm range}(H_\ell)$. An estimate need not satisfy it (§2.8).
- **The order-$k$ batch step.** $d_{(k)}$ is the least-norm minimiser over the closure of $R$ of
$$\Phi_k(d)=\tfrac1{2n}\Big|\bar E+\sum_{j=1}^kP_j(d)\Big|^2+\Omega(\theta+d)$$
**[truncation: outputs' series cut at order $k$; $k$ a parameter]**. It is a stand-in for the batch best step $d_B$, never called the best step. As $k\to\infty$, $\Phi_k\to\bar J$ on $R$ up to a constant (BS Theorem 9). Convergence of the minimisers in $\mathbb R^P$ is **[open]**; along a fixed line it is Theorem 2.6.
- **The order-1 model.** $\Phi_1(d)=\bar g\cdot d+\tfrac12d^\top Gd$, written as its change from $d=0$ **[truncation: order 1; $R$ dropped; kernel at θ, not at the end of the step (BS §0)]**. With L2 of coefficient $\lambda_2$, replace $G$ and $\bar g$ by $G+\lambda_2I$ and $\bar g+\lambda_2\theta$ throughout §§2–5. $d_{\rm GN}=-G^+\bar g$.
- **What a practical step approximates.** By BS Theorem 9, for a step chosen from what it sees, $\mathbb E[L(\theta+d)\mid\mathcal I]=\frac1{2n}|\bar E+w(d)|^2+\text{const}$, $w(d)=\sum_{j\ge1}P_j(d)$ on $R$ (squared error; cross-entropy is covered by Theorem 9 with $E$ replaced by $\hat Y$-dependent statistics, $s(Y)=Y$, $\bar s=\mathbb E[Y\mid\mathcal I]$; the penalty Ω is none or L2, fixed). A practical optimizer must supply three things under a flop and memory budget: $\bar E$ (or its projection $\bar g$), which needs memory across batches (§3–§4); the expansion, which at order 1 is the kernel, or $G$ in weight space (§2); and $R$, the radius along the chosen direction (§1, §2.6, §6).
- **Steps.** $t=0,1,\dots$; batch $B_t$; $\mathcal I_t$ is everything target-free plus the targets of $B_0,\dots,B_t$; $d_t$ is a function of $\mathcal I_t$ and $\theta_{t+1}=\theta_t+d_t$. **Predictable** means a function of $\mathcal I_{t-1}$, fixed before the step's reading.

---

## 1. The region R on the bench transformer

### 1.0 The model, by inspection of `bench/yardstick_seq.py`

The model is `bench/yardstick_seq.py`, imported unchanged by `bench/bso.py` (line 4) and `bench/xmodel.py` (line 38).
- **(A1)** The stream is updated by addition only: $h\leftarrow h+{\rm mix}$ (line 67), $h\leftarrow h+\tanh(\cdot)W_2^\top+c_2$ (line 69). It starts as `emb[x] + pos` (line 63), affine in $\tau$.
- **(A2)** It is read only through the LayerNorm with no parameters, $LN(h)=c/\sqrt{{\rm mean}(c^2)+\epsilon}$ ($c$ the centred $h$, $\epsilon=10^{-6}$; lines 56–58): for $q,k,v$ (lines 65–67), for the MLP input (line 68), and for the read-out (line 70). No other operation takes $h$.
- **(A3)** The outputs are $LN(h_{\rm final})\,{\rm head}^\top+{\rm hb}$ (line 70).
- **(A4)** The weights are affine along a step. The only non-polynomial maps are tanh, exp, the softmax division and LN.
- **(A5)** Other positions see $h_t$ only through $LN(h_t)$ (lines 66–67; mask line 40).

Notation: $\delta=\tau-\tau_*$; $\bar x$ is the centring over the $D=48$ features; ${\rm mean}(x^2)$ has no conjugate; $\sigma_{b,t}$ is the softmax denominator. **Pole-type sources** $\mathcal P$: tanh units and softmax denominators $\sigma_{b,t}$. **LayerNorm sources** $\mathcal B$: the five LNs at each position (LNa0, LNm0, LNa1, LNm1, and the final LN, LNf).

### Lemma 1.1 (removable poles) [exact]
Let $h=\delta^{-k}P+Q$ near $\tau_*$, with $P$, $Q$ analytic, and assume **(N$_{\rm LN}$)** ${\rm mean}(\bar P(\tau_*)^2)\ne0$. Continue $LN(h)$ along paths in $0<|\delta|<r$ where ${\rm mean}(\bar h^2)+\epsilon\ne0$. Then $LN(h)$ is single-valued there and extends analytically to $\tau_*$ with value $\pm\bar P/\sqrt{{\rm mean}(\bar P^2)}$, for every $\epsilon\ge0$.

*Proof.* ${\rm mean}(\bar h^2)+\epsilon=\delta^{-2k}N$ with $N={\rm mean}((\bar P+\delta^k\bar Q)^2)+\epsilon\delta^{2k}$ analytic and $N(\tau_*)\ne0$. Any continuation $\varsigma$ of the square root has $(\delta^k\varsigma)^2=N$, so $\delta^k\varsigma/\sqrt N\in\{\pm1\}$ is constant along every path. Hence $LN=\pm(\bar P+\delta^k\bar Q)/\sqrt N$. ∎

The winding of ${\rm mean}(\bar h^2)+\epsilon$ around $\tau_*$ is $-2k$, which is even.

### Corollary 1.2 (G′ fails at pole-type sources) [exact under (i)–(ii)]
Residues: a tanh unit $j$ at $(b,t)$ at a simple zero of $\cosh z$ has $P=W_2(\tau_*)_{:,j}/z'(\tau_*)$; a softmax row at a simple zero of $\sigma$ has $P=(\sum_{j\le t}e_{tj}v_j)W_o^\top/\sigma'(\tau_*)$; coinciding pole-type sources add their $P$s. For $u\in\mathcal P$ with its pole at $\tau_*$, assume (i) (N$_{\rm LN}$) at $\tau_*$, and (ii) no other source has its input in its singular set at $\tau_*$ apart from those summed in $P$. Then every output is analytic at $\tau_*$, and G′ fails at $u$.

*Proof.* Induction over the later operations, by (A1)–(A3), (A5) and Lemma 1.1. ∎

So if every source attaining BS Theorem 3's $m$ is pole-type and meets (i)–(ii), and no other source's zero lies on $|\tau|=1/m$, the radius exceeds $1/m$: BS Theorem 3.2's bound is strict and Theorem 3.3 does not apply.

### Definition 1.3 (the pole-cleared LayerNorm zeros)
- For an LN source $u$ at position $t$: the search disc $\Delta_u=\{|\tau|<\min_{v\in\mathcal B\text{ upstream of }u}|\hat\tau_v|\}$.
- The pole list $\Pi_u$: the zeros, with multiplicity, in $\Delta_u$ of the pole-type inputs upstream of $u$ at $t$ ($\cosh z_{b,t,j}$ and $\sigma_{b,t}$). These inputs are analytic on $\Delta_u$ by induction. Each $\tau_*\in\Pi_u$ is a pole of $h_t$ of true order $k_*$ (read from the Laurent coefficients; below the multiplicity only when residues cancel).
- $N_u(\tau)=h_u(\tau)\prod_{\tau_*\in\Pi_u}(\tau-\tau_*)^{2k_*}$, $h_u={\rm mean}(\bar h_t^2)+\epsilon$. $N_u$ is analytic on $\Delta_u$, and $N_u(\tau_*)$ is a non-zero multiple of ${\rm mean}(\bar P^2)$, so a failure of (N$_{\rm LN}$) is a zero of $N_u$ [exact].
- $\hat\tau_u$: a zero of smallest modulus of $N_u$ in $\Delta_u$ ($\infty$ if none); $\hat r_u=1/|\hat\tau_u|$ (0 if $\hat\tau_u=\infty$); $\hat m=\max_{u\in\mathcal B}\hat r_u$. An unresolvable coincidence of poles is counted as a zero of $N_u$; that only shrinks the computed region, and it is labelled.

### Theorem 1.4 (the radius past removable poles) [exact; no hypothesis]
The radius of $\sum_k\tau^kP_k(d)$ is at least $1/\hat m$. Hence $\{m<1\}\subseteq\{\hat m<1\}\subseteq R$. Moreover $\hat r_u(sd)=s\,\hat r_u(d)$ for $s>0$, and every $\hat\tau_u$ is non-real and comes with its conjugate.

*Proof.* On $\mathcal D=\{|\tau|<1/\hat m\}\subseteq\Delta_u$ no $N_u$ vanishes, so (N$_{\rm LN}$) holds at every pole and Lemma 1.1 removes it with trivial monodromy. Linear maps and exp keep analyticity; the poles of $1/\sigma$ and $\tanh z$ enter the streams and are in the pole lists. So the outputs are analytic on $\mathcal D$ and BS Theorem 1.1 applies. On $|\tau|<1/m$ there are no poles and no zeros of any $h_u$, so $|\hat\tau_u|\ge1/m$. Homogeneity: the construction scales with $d$. Non-real: on real $\tau$, $h_u\ge\epsilon$, $\cosh z\ge1$ and $\sigma>0$. ∎

### Theorem 1.5 (G′ at final-LN sources) [exact]
Let a final-LN source $u$ at $t$ attain $\hat m$ at $\hat\tau\notin\Pi_u$, with ${\rm head}(\hat\tau)\bar h_t(\hat\tau)\ne0$. Then the outputs at $t$ are singular at $\hat\tau$.

*Proof.* $h_u(\hat\tau)=0$ with $\epsilon>0$ gives $\bar h(\hat\tau)\ne0$. A zero of odd order $j$ gives a branch point of type $(\tau-\hat\tau)^{-j/2}$; of order $2j$, a pole of order $j$. The output is unbounded in the direction ${\rm head}(\hat\tau)\bar h(\hat\tau)$. ∎

### Theorem 1.6 (membership on the boundary, final LN) [exact; uses the Darboux transfer, the Dirichlet test and Abel's theorem, quoted]
*Darboux transfer [quoted].* If $f=g(\tau)(1-\tau/\zeta)^{-\alpha}+(\text{analytic on a larger disc})$ with $g$ analytic at $\zeta$, then $[\tau^k]f=g(\zeta)\zeta^{-k}\frac{k^{\alpha-1}}{\Gamma(\alpha)}(1+O(1/k))$.

Let $\hat m(d)=1$. Suppose the outputs' singularities on $|\tau|=1$ are finitely many conjugate pairs $\zeta_q,\bar\zeta_q$, each a zero of odd order $j_q$ of a final-LN variance with $\zeta_q\notin\Pi_u$, each with a non-zero coefficient $C_q$ (Proposition 1.8; implied by Theorem 1.5's condition), and the outputs are analytic on a larger disc apart from these. Then:
1. if every $j_q=1$, the series converges at $\tau=1$, so $d\in R$;
2. if some $j_q\ge3$, it diverges, so $d\notin R$.

Even orders give poles; then $d\notin R$ when all singularities on the circle are poles (BS Theorem 3.3).

*Proof.* (1) The coefficients are $\sum_q2{\rm Re}[C_qk^{-1/2}\zeta_q^{-k}]/\Gamma(\tfrac12)+O(k^{-3/2})$ with $\zeta_q=e^{i\varphi_q}$ non-real. The Dirichlet test, convergence of $\sum k^{-3/2}$, and Abel's theorem (BS Theorem 1.1) give the result. (2) The terms $k^{j/2-1}$ of the largest $j$ do not tend to 0, by the averaging argument of BS Theorem 2's proof. ∎

### 1.7 The edge condition with $\hat m$ [exact under (S)]
Under (S) for $\hat\tau_u$, $\nabla\hat r_u=-{\rm Re}(\overline{\hat\tau_u}\,\partial\hat\tau_u/\partial d)/|\hat\tau_u|^3$, with $\partial\hat\tau_u/\partial d=-(\partial h_u/\partial d)/h_u'(\hat\tau_u)$ at a zero outside $\Pi_u$. BS Theorem 8.1–8.2 then hold for $\{\hat m\le1\}$, by homogeneity and Theorem 1.4.

**Effect on the best value.** The best loss on $\{\hat m<1\}$ is an upper bound on $J^*$ [exact]. Only a failure of G′ at an inner-LN attaining zero can lower $J^*$. Boundary membership and (S) change only labels and certificates. Open, checked numerically per point: (S) for $\hat r_u$; the boundary type at inner LNs; a final-LN zero lying on a pole ($\hat\tau\in\Pi_u$). Conjectured **[open]**: G′ at inner-LN zeros (§1.9's monodromy test is what can show it).

### Proposition 1.8 (what the root test should read) [exact leading term; truncation: the leading Darboux term, finite $k$]
When the nearest singularities are final-LN zeros of odd order $j_q$, with $h_u=g_q(\tau-\zeta_q)^{j_q}+\dots$, the output coefficients are
$$c_k=\sum_q2\,{\rm Re}\Big[C_q\,\zeta_q^{-k}\frac{k^{j_q/2-1}}{\Gamma(j_q/2)}\Big](1+O(1/k)),\qquad C_q=\frac{{\rm head}(\zeta_q)\,\bar h_t(\zeta_q)}{\big((-\zeta_q)^{j_q}g_q\big)^{1/2}},$$
with $q$ over one zero per conjugate pair, $C_q$ on the output coordinates of its own position, and the square root on the continued branch.
*Proof.* $LN=c\,h_u^{-1/2}$ and $h_u^{-1/2}=g_q^{-1/2}(-\zeta_q)^{-j_q/2}(1-\tau/\zeta_q)^{-j_q/2}(1+O(\tau-\zeta_q))$; the Darboux transfer with $\alpha=j_q/2$. ∎

**The predicted root test.** `rootR` (`rootR.py`: window 8, fit over $[K/2,K]$) reads $n_k=\|c_k\|_2$ over all outputs of the set, the envelope $e_k=\max(n_{k-7},\dots,n_k)$ for $k\in[K/2,K]$, and a least-squares slope.
- **Which zeros are kept.** Every certified final-LN zero on $D$ with $|\zeta_q|\le1.3/\hat m$, at all $1024\times32$ positions, available from the count (§1.9) extended to radius $1.3/\hat m$ wherever that circle lies inside the source's disc. Dropped: final-LN zeros beyond $1.3/\hat m$; zeros not countable (an upstream LN zero inside $1.3/\hat m$); inner-LN singularities.
- **Bound on the dropped share of $n_k^2$:** about $(M_{\rm far}/M_{\rm near})\cdot1.3^{-2k}\cdot(\overline{|C|^2}_{\rm far}/\overline{|C|^2}_{\rm near})$, with $M_{\rm near}$ the certified count and $M_{\rm far}$ the certified count in $1.3/\hat m\le|\tau|<2/\hat m$ where countable (uncountable positions reported separately); the $|C|^2$ ratio is taken as 1 **[truncation: the far $|C|$ is not computed]**. The bound counts zeros only up to $2/\hat m$; each zero farther out contributes at most $2^{-2k}$ relative. It is evaluated at each $k$ the fit uses (down to $k=K/2-7$), and the prediction is called meaningful only where it is below 0.1 at every such $k$.
- **Every order the envelope reaches.** For decaying coefficients the envelope takes $e_k=n_{k-7}$: the fit over $k=12..24$ uses $n_5..n_{17}$, over $16..32$ uses $n_9..n_{25}$ (Lemma E0). So $n_k$ is predicted by the formula for every $k\ge K/2-7$; the predicted root test is `rootR.radius_from_norms` of the predicted vector, and the indices the envelope selected are reported. Measured low orders are never spliced in; they are compared with the predicted $n_k$ index by index. At $k$ as low as 5 the leading term is weak, so a worse fit at order 24 than at 32 is expected **[truncation: the leading Darboux term at low $k$]**.
- **The bias of `rootR`.** For $n_k\propto k^{-1/2}\rho^{-k}$, `rootR` reads $\rho\,e^{s_K/2}$ (Lemma E0, A1-T-asym v2 §1, closed): ×1.050 at $K=24$ and ×1.032 at $K=32$ for $\rho>1$; ×1.029 and ×1.022 for $\rho<1$. (The bias of the naive root $|c_k|^{1/k}$ is $k^{1/(2k)}$; it is not the fit's.)
- **Where two orders disagree** after this correction, more than one term contributes; $\hat\rho_K$ then decreases toward ρ (log-convexity of the envelope), so the higher order's corrected value is an upper bound.
- **[reading, not proved]** A final-LN zero created next to a pole lies generically inward of that pole, by near-antipodality of the pair; BS Theorem 3's disc then contains it as well, and the same zero attains both $m$ and $\hat m$, giving $(1/\hat m)/(1/m)=1$.
- At an inner-LN attaining zero the type is not proved, so no prediction is made; the comparison is reported only.

**The root test's 24→32 change is not an error bound [exact].** Exact homogeneity ($\hat r_u(sd)=s\hat r_u(d)$) leaves a property of the direction unchanged under a radial rescale. A change between orders 24 and 32 that shifts under a rescale is therefore not a property of the direction, and it bounds nothing about $R$: it is a self-consistency spread. So a region estimate is labelled "region $=\{\hat\rho_{32}>1\}$, the root-test estimate of $R$ at order 32 [truncation: finite $K$]", with its measured 24→32 change, and no error bound against $R$. A decision needing a given precision on whether a point is on the edge reports both orders, and where they disagree on edge membership the verdict is "undetermined at $K=24/32$".

### 1.9 Computing $\hat m$
- **Evaluation.** complex128 at $\theta+\tau d$, as is; points within $10^{-8}|\tau_*|$ of a pole are not evaluated; the square root (line 58 takes the principal branch) is continued by unwrapping the phase of $h_u$ along the path from 0, with steps $|\Delta\arg|<\pi/2$, refined otherwise.
- **Mandatory certified count [exact; the argument principle, quoted].** At every reported point, at every position, for every LN source, on $|\tau|=(1\mp\eta)/\hat m$ ($\eta=0.02$; it sets only the cost):
  1. the pole list: the zeros of every $\cosh z$ and $\sigma$ at that position, counted, and matched one to one with Newton;
  2. the LN zeros: zeros of $N_u$ = winding of $h_u$ + $\sum2k_*$;
  3. nearest zero: 0 inside; the resolved count in the annulus;
  4. sources with smaller discs are counted on their own sequence's circle at $(1-\eta)$ times their disc.
- **Sampling [not exact: a sampling criterion].** A count is accepted only if $|f'/f|\cdot\Delta\ell<\pi/2$ at every sample ($\Delta\ell$ the arc to the next sample, $f'$ by the same finite difference Newton uses, central in contract v3); otherwise the number of points is doubled, up to 4096. This makes aliasing unlikely, not impossible; a missed zero would also break the one-to-one match with the Newton list in the annulus count, which is the second guard.
- **Seeds** (for Newton; the count certifies the result): Taylor roots at order $K_g=16$ inside 0.9 of each series disc; $\tau_*+1/w$ next to each pole **[truncation: first order in δ]**; circle points where $|N_u|$ is smallest.
- **Monodromy test at an inner LN [exact].** Odd-order inner zeros drive tanh and exp with a $(\tau-\hat\tau)^{-1/2}$ input, so poles and the final-LN zeros they create can accumulate at $\hat\tau$. A non-trivial monodromy around $|\tau-\hat\tau|=\varepsilon|\hat\tau|$, with ε down to $10^{-4}$, proves a genuine singularity inside that circle, so the radius is at most $(1+\varepsilon)|\hat\tau|$; it is reported in that form, not as "singular at $\hat\tau$". Created final-LN zeros inside $|\hat\tau|$ may themselves attain $\hat m$, and are then genuine by Theorem 1.5.
- **Miss rule** (order of causes when a predicted root test misses): (1) the estimator (finite $K$, the dropped terms, the envelope window, the fit); (2) the object (the outputs' series on the set); (3) a bug. A miss is a property of the estimator whenever the exact-side checks pass; it never blocks.
- **Bug test [exact].** A computed $1/\hat m<1/m$ is impossible by Theorem 1.4.

---

## 2. The order-1 operator, the scale along a direction, and the cap

Throughout §§2.1–2.5, $R$ is dropped: they concern $\Phi_1$ on $\mathbb R^P$ **[truncation: $R$ dropped at order 1; it re-enters in §2.6 and §6]**.

### Theorem 2.1 (the unconstrained order-1 step) [exact for $\Phi_1$ on $\mathbb R^P$]
With $\Omega=0$ the least-norm minimiser of $\Phi_1$ is $d_{\rm GN}=-G^+\bar g$; with L2, $-(G+\lambda_2I)^{-1}(\bar g+\lambda_2\theta)$. If $d_{\rm GN}\in R$ it is $d_{(1)}$. For squared error, $d_{\rm GN}=-\sum_{\lambda_k>0}\lambda_k^{-1}(\bar g\cdot\hat\phi_k)\hat\phi_k$ with $\bar g\cdot\hat\phi_k=\sqrt{\lambda_k}\,\bar e_k$. With the Gauss–Newton transport $Gd$ (Theorem 3.2's order-1 term without the residual-curvature part), the prior mean of the gradient after this step is $\bar g+Gd_{\rm GN}=(I-GG^+)\bar g=0$.

*Proof.* Normal equations $Gd=-\bar g$ with $\bar g\in{\rm range}(G)$, and least norm; with L2 the objective is strictly convex. The mode identities come from $\Psi\hat\phi_k=\sqrt{\lambda_k}v_k$. ∎

Consequence for memory: the full unconstrained order-1 step leaves no carried mean (with the Gauss–Newton transport). The memory then lives only in the gain (Theorems 3.3, 3.6) and in the weights themselves. A partial step $d=-\eta\tilde P\bar g$ carries $(I-\eta G\tilde P)\bar g$; in a basis where both are diagonal, $(1-\eta\lambda_k\tilde p_k)\bar g_k$, whose sign flips when $\eta\lambda_k\tilde p_k>1$, while plain momentum carries $\beta\bar g_k$ with the old sign.

### Theorem 2.2 (exact forms of $G^+$ on range(G)) [exact]
1. Spectral: $G^+=\sum_{\lambda_k>0}\lambda_k^{-1}\hat\phi_k\hat\phi_k^\top$.
2. Resolvent limit: $G^+\bar g=\lim_{\mu\to0^+}(G+\mu I)^{-1}\bar g$. With L2 the shift is the fixed $\lambda_2$ and no limit is taken.
3. Contour: $G^+=\frac1{2\pi i}\oint_\Gamma z^{-1}(zI-G)^{-1}dz$, $\Gamma$ enclosing the non-zero spectrum and not 0.
4. Gradient flow: $G^+\bar g=\int_0^\infty e^{-sG}\bar g\,ds$; $d_{\rm GN}$ is the end point of gradient flow on the unconstrained order-1 model.
5. $K$ gradient steps at rate $\alpha$ from 0 give $-F_K(G)\bar g$, $F_K(\lambda)=(1-(1-\alpha\lambda)^K)/\lambda\to\lambda^{-1}$ for $0<\alpha\lambda<2$.
6. Newton–Schulz: $X_{j+1}=X_j(2I-GX_j)$, $X_0=\alpha G$, $0<\alpha<2/\lambda_{\max}^2$, converges to $G^+$; per eigenvalue $1-\lambda x_{j+1}=(1-\lambda x_j)^2$, starting from $1-\alpha\lambda^2$.

*Proof.* Each is a scalar identity in $\lambda>0$ applied through the spectral theorem; on $\lambda=0$ every form gives 0 on the range. ∎

None is cheap on the full $G$ at LLM scale (no full-kernel Krylov products per step); a practical method uses a structured $\tilde G$ (Kronecker per weight matrix, or diagonal in a rotated basis).

### Theorem 2.3 (the error measure) [exact for $\Phi_1$, $\Omega=0$, (H1)]
For any $\tilde d$, $\Phi_1(\tilde d)-\Phi_1(d_{\rm GN})=\tfrac12(\tilde d-d_{\rm GN})^\top G(\tilde d-d_{\rm GN})$. Errors cost in proportion to the eigenvalue; errors in null$(G)$ cost nothing at order 1 and are limited by $R$ and the higher orders.

*Proof.* Expand about the minimiser; the linear term $(\bar g+Gd_{\rm GN})\cdot(\tilde d-d_{\rm GN})=0$. ∎

### Theorem 2.4 (the scale of a direction) [exact for $\Phi_1$]
For $u$ with $u^\top Gu>0$, $\min_\eta\Phi_1(\eta u)$ is attained at $\eta^*=-\bar g\cdot u/(u^\top Gu)$, $u^\top Gu=\tfrac1n|\Psi u|^2$ for squared error (one forward-mode product). It also minimises Theorem 2.3's error over $\eta$. For cross-entropy $\Psi u\ne0$ does not imply $u^\top Gu>0$. With L2, add $\lambda_2|u|^2$ to the denominator and subtract $\lambda_2\theta\cdot u$ in the numerator.
- For any symmetric PSD $\tilde G$ with $\bar g^\top\tilde G^+\bar g\ne0$ and $u=-\tilde G^+\bar g$, $\eta^*$ computed with $\tilde G$ in place of $G$ is exactly 1. So $\eta^*$ computed with the true $G$ reads how wrong $\tilde G$ is along the step and corrects its scale, not its direction.
- On a batch **[batch estimate]**, $|\Psi_Bu|^2/(|B|\cdot\text{points per sample})$ is unbiased for $u^\top Gu$, and the filtered $\bar g$ gives $\bar g\cdot u$; the ratio is a biased estimate of $\eta^*$.

*Proof.* Minimise the quadratic in $\eta$. For $\tilde G$: $\bar g^\top\tilde G^+\bar g/\bar g^\top\tilde G^+\tilde G\tilde G^+\bar g=1$. ∎

### Theorem 2.5 (the excess at that scale, and an inexact reference) [exact for $\Phi_1$, (H1), $\bar g\ne0$, $u^\top Gu>0$]
Let $d=d_{\rm GN}$ and $\cos_G(u,d)=u^\top Gd/\sqrt{u^\top Gu\,d^\top Gd}$.
1. $\Phi_1(\eta^*u)-\Phi_1(d)=\tfrac12d^\top Gd\,(1-\cos^2_G(u,d))$, and $-\Phi_1(d)=\tfrac12d^\top Gd$. So the scaled step keeps the fraction $\cos^2_G(u,d)$ of the order-1 decrease, whatever $u$'s length: $\hat e:=1-\cos^2_G\in[0,1]$. Without (H1), $\Phi_1$ has no minimum (§2.8).
2. With $e:=\|u-d\|_G^2/\|d\|_G^2$, $\hat e\le e$, with equality iff $\eta^*=1$.
3. If a reference $u_0$ has $-\Phi_1(u_0)>0$ and $\delta_0:=\Phi_1(u_0)-\Phi_1(d)\ge0$, the ratio $\hat e_c$ computed against $u_0$ satisfies $\hat e-\hat e_c=\delta_0(1-\hat e)/(D-\delta_0)\ge0$, $D=-\Phi_1(d)$: an inexact reference errs toward accepting the direction.
4. With L2, the same with $G+\lambda I$ and $\bar g+\lambda\theta$, and (H1) not needed.

*Proof.* Theorem 2.3 gives $\Phi_1(x)-\Phi_1(d)=\tfrac12\|x-d\|_G^2$; minimise over $\eta$: the minimum is $\tfrac12(d^\top Gd-(u^\top Gd)^2/u^\top Gu)$. Item 2: $\eta=1$ is admissible. Item 3: with $A=\Phi_1(\eta^*u)-\Phi_1(d)$, $\hat e_c-\hat e=\delta_0(A-D)/(D(D-\delta_0))$ and $A-D=\Phi_1(\eta^*u)\le0$. ∎

It is not the best step's excess (order 1, $R$ dropped; the best step minimises the summed series inside $R$ with the kernel at the end of the step, BS L21–22, §4), not the excess of a capped step (that is $\tfrac12\|\eta u-d\|_G^2\ge$ item 1), and not the realised loss. For a lagged operator $u_L=-G_{k-L}^+\bar g$ ("[stand-in: kernel lag L]") scored against $G_k$, $\hat e(L)=1-\cos^2_{G_k}(u_L,d)$. (H1) must then hold for $G_k$ on the product set, for the $\bar g$ used; removing the known symmetry null directions (§2.8) secures it only if $G$ has no other null directions that $\bar g$ reaches.

- Task P7i2.u1 (signed withdrawal `theory/inbox/P7i2.u1.md`, md5 10e19540; audits active, closed, knowledge PASS): withdrawn as a duplicate of P7i2.m1, which asks for the same direct-projection reading of $\hat e(L)$. It adds no statement, derivation or number.

### Theorem 2.6 (the scale at order $k$, and the radius along $u$) [exact; analytic networks, squared error, $\Omega=0$; with L2 add $\tfrac{\lambda_2}2|\theta+\eta u|^2$]
Let $\rho(u)$ be the radius of $\eta\mapsto\hat Y(\theta+\eta u)$; $\rho(u)\ge1/\max_sr_s(u)$, with equality under G′ (BS Theorem 3). With $a_j=\bar E\cdot P_j(u)/n$ and $b_{jl}=P_j(u)\cdot P_l(u)/n$,
$$\phi_k(\eta)=\sum_{j=1}^k\eta^ja_j+\tfrac12\sum_{j,l=1}^k\eta^{j+l}b_{jl}$$
is the order-$k$ objective along $u$ (minus a constant). On every $[0,\eta_1]$ with $\eta_1<\rho(u)$, $\phi_k\to\bar J(\theta+\eta u)-\bar J(\theta)$ uniformly. If the minimum of the true line objective over $[0,\rho(u))$ is attained at a unique strict $\eta^\dagger<\rho(u)$, the minimisers of $\phi_k$ on $[0,\eta_1]$, $\eta_1\in(\eta^\dagger,\rho(u))$, converge to $\eta^\dagger$. For $k=1$ the minimiser is $\eta^*$ when $0\le\eta^*\le\eta_1$. For an entire network (exact GELU) $\rho=\infty$ and there is no cap from $R$.

*Proof.* A power series converges uniformly on compact subsets of its disc; $\phi_k$ is continuous in the partial sums; minimisers of uniformly convergent functions on a compact interval converge to a strict unique minimiser. ∎

- **Beyond $\rho(u)$ [exact].** The series diverges there (BS Theorem 3.3 under G′), so an order-$k$ line model minimised on an interval past $\rho(u)$ is not an approximation of the loss there; outside the radius the line objective is the real loss.
- **Cross-entropy.** The line series of the loss also has the zeros of each point's softmax denominator $\sum_ce^{\hat Y_{i,c}}$, which are not network sources; $\phi_k$ may diverge before $\rho(u)$. The order-$k$ scale on cross-entropy needs the loss series' own radius **[open]**.
- **Computing it.** $P_1(u),\dots,P_k(u)$ on the batch are the Taylor coefficients of a forward pass along $u$ (Taylor mode). It costs about $2kF$: each tangent order needs two matrix products per linear layer ($F$ one forward pass on the batch). $\rho(u)$ can be read off the same coefficients by the root test with $k$ terms **[truncation: a finite-$k$ estimate of a limsup]**. For tanh it can also be read off the source zeros. With one hidden layer under G, $\rho=1/\max_j(|\nabla z_j\cdot u|/\kappa_j)$, and the $\nabla z_j\cdot u$ for all pre-activations come from the same Jacobian–vector product as Theorem 2.4 [exact for one hidden layer of tanh, BS Theorem 2; for deeper nets the linearised source zero is a truncation; for sigmoid not proved here]. The $a_j$ and $b_{jl}$ are full-data quantities. Computable versions [batch estimates]: $b_{jl}$ on the batch; $a_1=\bar g\cdot u$ from the filtered gradient; $a_j$ for $j\ge2$ from the batch residual, which has no filter and no parameter that removes the gap.
- **Series in float64.** In float32 the Taylor coefficients level off at about $4\times10^{-3}$; in float64 the series converges inside the radius as this theorem needs.

### 2.7 Linearised source rates, and the ellipsoid cap

**Rates [truncation: each source's input linearised in η].** With $\delta(\cdot)$ the first Taylor coefficient along $d$:
- tanh at $z_j$: $r_j=|\delta z_j|/\kappa_j$, $\kappa_j=(z_j^2+\pi^2/4)^{1/2}$.
- LayerNorm, centred input $c$ (feature dimension $D_c$), $\epsilon_{\rm LN}>0$: ${\rm var}(c+\eta\delta c)+\epsilon_{\rm LN}=A\eta^2+B\eta+C_0$ with $A=\overline{\delta c^2}$, $B=2\overline{c\,\delta c}$, $C_0=\overline{c^2}+\epsilon_{\rm LN}$. By Cauchy–Schwarz $B^2\le4A(C_0-\epsilon_{\rm LN})<4AC_0$, so both roots have modulus $\sqrt{C_0/A}$ and $r=\sqrt{A/C_0}$.
- Softmax denominator $\sum_sw_se^{\eta a_s}$, $w_s>0$: no zero while $|\eta|(\max a-\min a)/2<\pi/2$, since every term then has positive real part after a common phase. So $r\le(\max a-\min a)/\pi$ is a valid rate bound ($a_s=\delta S_s$ the first score coefficient); it can only overstate the rate, which makes the cap conservative.

**Theorem 2.7 (the ellipsoid cap: what replaces ε) [exact for the relaxation stated].**
1. Each rate is bounded by a quadratic form: $r_j^2=(\nabla z_j\cdot d)^2/\kappa_j^2$; LN $r^2=\overline{\delta c^2}/C_0$; softmax $r^2\le\frac4{\pi^2}\sum_s(a_s-\bar a)^2$. Each right side is $d^\top C_sd$ with $C_s\succeq0$ a sum of outer products of the gradients of the source inputs ($\kappa_j$ and $C_0$ at the current weights). So $\max_sr_s(d)^2\le d^\top Cd$ with $C=\sum_sC_s\succeq0$, and the ellipsoid $\{d^\top Cd<1\}$ lies inside the region where every linearised rate is below 1.
2. **[truncation: $G$ and $C$ replaced by their diagonals $\lambda_k,c_k$ in a basis.]** The minimiser of $\Phi_1$ over the closed ellipsoid is $d_k=-\bar g_k/(\lambda_k+\mu c_k)$ ($0$ where $\lambda_k+\mu c_k=0$), with $\mu=0$ if the unconstrained step satisfies $\sum c_kd_k^2\le1$, else the unique root of $\sum_kc_k\bar g_k^2/(\lambda_k+\mu c_k)^2=1$.
3. $\mu$ is a multiplier (the order-1, diagonal, ellipsoid form of BS Theorem 8's $\nu$), an output of the step. The per-direction term $\mu c_k$ takes the place of Adam's $\epsilon$. It is large exactly in the directions that move a source input fast against its distance to its singularity, and zero in directions no source sees, where $R$ sets no limit.

*Proof.* (1) $\max a-\min a\le2\max|a_s-\bar a|\le2|a-\bar a|$, and a maximum of non-negative numbers is at most their sum. (2) The diagonal problem is convex; KKT with complementary slackness is sufficient; the constraint sum is strictly decreasing in $\mu$ wherever $c_k\bar g_k\ne0$. Directions with $\lambda_k=c_k=0$ have $\bar g_k=0$ under (H1), and least norm gives 0. ∎

The ellipsoid can be far smaller than the linearised region (up to the number of sources times), so Theorem 2.7 gives the step's shape; its scale is set by Theorem 2.6 along $d(\mu)$, capped at $\rho(d(\mu))$.
*Estimating $c_k$ [exact in mean].* One backward pass of $\sum_s\xi_sa_s(\theta)$ with independent random signs $\xi_s$, $a_s$ the gradients of $z_j/\kappa_j$, $c_f/\sqrt{D_cC_0}$ and $\frac2\pi(S_s-\bar S)$ (with $\kappa$, $C_0$ held fixed), gives $v$ with $\mathbb E[vv^\top]=C$, so $c_k=\mathbb E[(Q^\top v)_k^2]$, unbiased from one sampled backward. This is the same device and cost as the sampled-output estimate of $G$.

### 2.8 A right-hand side outside range(G) [exact]
A first moment built from gradients at earlier weights (SOAP's $m$) need not lie in ${\rm range}(G(\theta))$: $G$'s null directions move with θ. Then CG on $Gu=-m$ does not converge (the null part of the residual stays, and the iterates' null part can grow), so "CG on $m$" is not $-G^+m$. The order-1 object is $-G^+P_{\rm range}m$: project onto ${\rm range}(G)$, or remove the known exact null directions, before any solve or $G^+$ form.
Apply the same check to any right-hand side not computed at θ.
On the bench the known exact null directions are the attention $q/k$ and $v/o$ symmetries, and for cross-entropy the shift of `hb` and `head` over outputs (softmax is shift-invariant); these two are not null for squared error. For both losses, at every θ and any $\epsilon_{\rm LN}$, these are exact null directions too, because `ln` subtracts the feature mean and every reader of the stream is an `ln` (`bench/yardstick_seq.py` `ln`, `fwd`): the row means (over features) of `emb`, `pos`, `q`, `k`, `v`, `w1` and `head`; the column means of `o` and `w2`; the mean of `c2`. The `hb` mean and `head`'s dim-0 mean (over outputs) stay cross-entropy only. The LayerNorm radial direction is null only up to $\epsilon_{\rm LN}$. The installed projector (`bench/a1late.py` `lin_proj`, `_sylv`, `make_project`; copied in `bench/d1_scale.py`, imported by `bench/p7i2.py`) is 6 rounds of alternating projections **[truncation: 6 rounds]**, and its `lin_proj` removes two means of `head`, dim 0 (over outputs, cross-entropy only) and dim 1 (centring, null for squared error too). [exact, by inspection] A squared-error use drops the `hb` term (it shares its line with `c2` in `bench/a1late.py`; the `c2` mean stays) and the `head` dim-0 line only, as `bench/q1r1_parts.py`'s copy does; `q1r1_parts.py` is a squared-error caller.

DONE: THEORY §2.8 lists only the attention symmetries (and the CE shift) as the bench's exact null directions; add the LayerNorm-centring directions and correct which lin_proj lines a squared-error use drops | bs_optimizer/theory/inbox/2026-12-14_0450_propose-next_theory.md:27

### 2.8a Rays scaled inside a binding region [open, interpretation]
When several directions are each scaled to their line optimum inside a region and the region binds, their decreases compare how far each ray can go inside the region; they do not compare the operators that produced the rays. At the edge, the best step is fixed by BS Theorem 8's multipliers on the active sources' gradients.

### 2.8b A CG iterate is not an operator applied to its right-hand side [exact, exact arithmetic]
$G_O$ symmetric PSD, fixed (the operator of a set $O$), $r$ a right-hand side, $\Phi_{1,O}(u)=\tfrac12u^\top G_Ou-r^\top u$ (the step is $-u$), $u_k$ the $k$-th conjugate-gradient iterate on $G_Ou=r$ from 0, no preconditioner and no shift. The symbols are local.
1. $u_k$ minimises $\Phi_{1,O}$ over the Krylov space ${\rm span}(r,G_Or,\dots,G_O^{k-1}r)$. So $r^\top u_k=u_k^\top G_Ou_k$, and $\Phi_{1,O}(u_k)$ does not increase with $k$.
2. $u_k=p_{k-1}(G_O)r$ with the polynomial $p_{k-1}$ depending on $r$ through the Ritz values. It is not a linear operator applied to $r$: Theorem 2.2's filters at fixed $K$, Theorem 5.9's class and Proposition 5.10 do not give its value.
3. If $r$ has a part in ${\rm null}(G_O)$, $\Phi_{1,O}$ is unbounded below and the iterates have no limit (§2.8). Removing the known exact null directions does not remove the further ones an operator of few sequences can have.

*Proof.* (1) The conjugate-gradient optimality property [quoted]; the residual $r-G_Ou_k$ is orthogonal to the Krylov space, which contains $u_k$; the spaces are nested. (2) By construction. (3) $\Phi_{1,O}(\tau z)=-\tau r^\top z$ for $G_Oz=0$, and a symmetric system with $r\notin{\rm range}(G_O)$ has no solution. ∎

- So the object a CG-$k$ arm measures is defined by $(G_O,r,k)$, not by $G_O^+$ or $G^+$. $k$ is a parameter no rule here derives; it acts as a damping input, and a design with a fixed $k$ raises an owner question.
- Task A1.u1 (signed derivation `theory/inbox/A1.u1.md`, md5 d3de185d; audits active, closed, knowledge PASS; decided from saved output, no run, no code): why CG-64's iterate lowers the one-step cross-entropy loss more than the predictable SOAP operator (difference 1 of fact DF78). Decision: DERIV does not take CG-64's direction as the target of an operator piece, since nothing measured attributes its gain to a pseudo-inverse. Its readings (preliminary; no number is taken here) go to knowledge (`knowledge/inbox/2026-12-14_0552_theory_A1.u1.md`). A low-rank or Krylov form reused across steps is not excluded (§5.11b row 10; refresh lag, §9 O3-a): it would be its own design contract.
- Open **[open]**: the value on the scoring set of the converged step at fixed information; why the margin over SOAP differs between states; whether $r$ lies in ${\rm range}(G_O)$. Revive when a design contract uses a Krylov or low-rank filter of an operator, or names $G^+$ at fixed information as its reference and needs that value; that solve reuses the earlier minimum-residual work (`active/A1_reference_and_ladder.md`; knowledge F23, DF68) on this operator set. The margin by state has what would settle it (more draws and seeds) and no trigger of its own.

### 2.9 Block-diagonal operators [exact for $\Phi_1$]
For $\tilde P={\rm blockdiag}_\mu(G_\mu^+)$, the operator term $O$ of Proposition 5.3 vanishes for every $x\in{\rm range}(G)$ iff $(\tilde P-G^+)x\in{\rm null}(G)$ for all such $x$, which holds when $G$ is block-diagonal **[truncation: cross-tensor blocks dropped]**.

### Lemma 2.10 (sampled-output estimate of diag G; Kronecker basis) [exact; second moments]
1. At each of the $n$ points draw a probe $\xi_i$, independently across points, from a law that depends only on θ and that point's input, with $\mathbb E\xi_i=0$ and ${\rm Cov}\,\xi_i=H_\ell(i)$ (squared error: any such draw with covariance $I$; cross-entropy: $\xi_i=p_i-e_y$ with $y$ drawn from the softmax $p_i$, so ${\rm Cov}\,\xi_i={\rm diag}\,p_i-p_ip_i^\top$). The draw is a probe, not an assumption about the data. Let $h=\frac1n\sum_i\Psi_i^\top\xi_i$. Then, over the probe, $n\,\mathbb E[hh^\top]=G$, so for a basis $Q$ fixed before the draw $n\,\mathbb E[(Q^\top h)_k^2]=(Q^\top GQ)_{kk}$.
2. For a weight matrix of size $a\times b$ whose diagonal block is $G_W=A\otimes B$ ($A$: $a\times a$, $B$: $b\times b$, both symmetric PSD), with ${\sf H}$ the $a\times b$ block of $h$: $n\,\mathbb E[{\sf H}{\sf H}^\top]={\rm tr}(B)\,A$ and $n\,\mathbb E[{\sf H}^\top{\sf H}]={\rm tr}(A)\,B$. So when ${\rm tr}A,{\rm tr}B>0$, eigenbases of the two second-moment factors give a product basis that diagonalises $G_W$. Gradients taken with the true labels do not have this second moment in general.

*Proof.* (1) Independence and mean zero remove the cross terms: $\mathbb E[hh^\top]=\frac1{n^2}\sum_i\Psi_i^\top H_\ell(i)\Psi_i=G/n$. (2) Partial traces of $A\otimes B$; a product of eigenbases of $A$ and $B$ diagonalises $A\otimes B$. ∎

---

## 3. Memory: what a step carries to the next

### Theorem 3.1 (a step moves the residual's law deterministically) [exact]
$\bar E_t^-:=\mathbb E[E_t\mid\mathcal I_{t-1}]=\bar E_{t-1}+w_{t-1}$, $w_{t-1}=\hat Y(\theta_t)-\hat Y(\theta_{t-1})$, and ${\rm Cov}(E_t\mid\mathcal I_{t-1})={\rm Cov}(E_{t-1}\mid\mathcal I_{t-1})$. The same holds for cross-entropy: the law of $Y$ given $\mathcal I_{t-1}$ does not depend on the weights, so $\bar s$ and ${\rm Cov}(s(Y))$ carry over unchanged.

*Proof.* $\theta_t$ is a function of $\mathcal I_{t-1}$ and $\hat Y$ is target-free, so $E_t-E_{t-1}=w_{t-1}$ is known; a known shift moves the mean and leaves the covariance. ∎

So a perfect memory keeps the posterior law of the residual on all $n$ points; with no distributional form (BS §1) that needs all its moments (BS Theorem 13). Even its covariance is an $N\times N$ matrix, impossible at scale. Every cheaper memory below is a stated reduction of it.

### Theorem 3.2 (the gradient's prior: the transport term) [exact; $\hat Y$ twice continuously differentiable on the segment: the networks of BS §2 that are analytic, or ReLU inside one activation cell]
With $\bar g_t=\Psi(\theta_t)^\top\bar E_t/n$ and $\bar L_{t-1}(\theta)=\frac1{2n}|\bar E_{t-1}+\hat Y(\theta)-\hat Y(\theta_{t-1})|^2$,
$$\mathbb E[\nabla L(\theta_t)\mid\mathcal I_{t-1}]=\bar g_{t-1}+T_{t-1},\qquad T_{t-1}=\nabla\bar L_{t-1}(\theta_t)-\nabla\bar L_{t-1}(\theta_{t-1})=\int_0^1\bar H_{t-1}(\theta_{t-1}+\tau d_{t-1})\,d\tau\;d_{t-1},$$
$\bar H_{t-1}(\theta)=\Psi(\theta)^\top\Psi(\theta)/n+\frac1n\sum_i[\bar E_{t-1}+\hat Y(\theta)-\hat Y(\theta_{t-1})]_i\nabla^2\hat Y_i(\theta)$ the Hessian of $\bar L_{t-1}$ (Gauss–Newton part plus the residual-curvature part; sum over all outputs $i$). For cross-entropy, $\bar L_{t-1}$ is the cross-entropy with labels $\bar s$.

*Proof.* $\nabla L(\theta_t)=\Psi(\theta_t)^\top E_t/n$ with $\Psi(\theta_t)$ known given $\mathcal I_{t-1}$; by Theorem 3.1 the conditional mean is $\nabla\bar L_{t-1}(\theta_t)$, and $\nabla\bar L_{t-1}(\theta_{t-1})=\bar g_{t-1}$. The integral is the fundamental theorem of calculus. Cross-entropy is affine in $s(Y)$ (BS Theorem 9). ∎

- **Order $k$ [truncation: Taylor degree $k$ in τ at τ = 1].** $T^{(k)}=\sum_{j=1}^k\frac1{j!}D^j(\nabla\bar L_{t-1})(\theta_{t-1})[d,\dots,d]$. $T^{(1)}=\bar H d$; dropping the residual curvature gives $Gd$ **[truncation]**.
- **Radius [exact].** For squared error and analytic networks the series converges at τ = 1 when $1/\max_ur_u(d)>1$ (BS Theorem 3.2's argument with compactness: on a closed disc inside $|\tau|<\min_u|\tau_u|$ every input stays a positive distance from its singular set, so $\Psi$ is analytic there too). For cross-entropy the radius is at least the smaller of that and the distance to the nearest zero of a point's loss softmax denominator, counted as one more source per point (computed layer by layer as in BS Theorem 3); an outputs-only root test does not see these zeros, so for cross-entropy it is not an estimate of this radius.
- **Momentum.** Heavy-ball $m_t=\beta m_{t-1}+(1-\beta)\hat g_t$ uses $\beta m_{t-1}$ in place of the transported prior $\bar g_{t-1}+T_{t-1}$: it drops $T$. After a full order-1 Gauss–Newton step the prior mean is 0 (Theorem 2.1), while momentum still carries $\beta m_{t-1}$.
- Task MCOS.u3 (signed derivation `theory/inbox/MCOS.u3.md`, md5 a6d34fad; audits active, closed, knowledge PASS; read from code and saved output, no run): fact F4's "−1% to −8%" for SOAP's $m-\bar g$ along $\bar g$ is a unit error. `bench/xmodel.py` line 121 is $(m_t-\bar g_t)\cdot\bar g_t/|\bar g_t|$ per tensor $t$, in gradient units, so the printed range is −0.01 to −0.08 and, $|\bar g_t|$ not being saved, F4 holds no fraction of $|\bar g_t|$. No statement above changes. Revive: a signed contract needs that error at F4's rate and step as a number.

### Theorem 3.3 (one direction: the gain) [exact under the hypotheses; truncation as marked]
Hypotheses: each $B_t$ drawn uniformly, independently of the targets and of earlier batches (fresh draws; epoch-style sampling without replacement across steps breaks this); $P^-_t+\varsigma_t^2>0$. Fix a unit $q$ in weight space. $x_t=\nabla L(\theta_t)\cdot q$ with prior mean $m^-_t$ (Theorem 3.2) and prior variance $P^-_t$; reading $\hat x_t=\hat g_t\cdot q=x_t+\xi_t$. Then $\mathbb E[\xi_t\mid\text{targets},\mathcal I_{t-1}]=0$, so $\xi_t$ is uncorrelated with every square-integrable function of the targets and $\mathcal I_{t-1}$; let $\varsigma_t^2=\mathbb E[\xi_t^2\mid\mathcal I_{t-1}]$.
- **[truncation: conditioning reduced to the one scalar reading in direction $q$.]** The best affine predictor of $x_t$ from $\hat x_t$ is $m^-_t+\chi_t(\hat x_t-m^-_t)$, $\chi_t=P^-_t/(P^-_t+\varsigma_t^2)\in[0,1]$. If the conditional mean depends on what is seen only through $\hat x_t$ and is affine in it (the analogue in direction $q$ of BS Theorem 12's hypothesis), it is $\mathbb E[x_t\mid\mathcal I_{t-1},\hat x_t]$. Without the affine part, degree-$m$ polynomials converge to that conditional mean (BS Theorem 13's argument; **[truncation: degree $m$]**). Neither is $\mathbb E[x_t\mid\mathcal I_t]$ unless the reduction loses nothing.
- With the innovation $\nu_t=\hat x_t-m^-_t$, $\mathbb E[\nu_t^2\mid\mathcal I_{t-1}]=P^-_t+\varsigma_t^2$, so $\chi_t=1-\varsigma_t^2/\mathbb E[\nu_t^2\mid\mathcal I_{t-1}]$; both quantities on the right are moments of things the step sees.

*Proof.* Slope ${\rm Cov}(x,x+\xi)/{\rm Var}(x+\xi)$ with the cross term zero; likewise $\mathbb E\nu^2$. ∎

$\chi$ is a weight-basis gain. It is not BS Theorem 12's per-kernel-mode $\chi_k$. One scalar filter per basis direction is exact when the prior and reading-noise covariances are both diagonal in that basis **[truncation otherwise: off-diagonal covariance dropped]**; the basis is held fixed between refreshes **[truncation]**. Heavy-ball momentum is this filter with $T$ dropped and the gain held constant ($\beta=1-\chi$).

### Lemma 3.4 (the reading noise) [exact]
1. **Within one batch.** For any reading that is a batch mean of per-point values $u_i$, BS Theorem 11 gives variance $c_B$ times the population variance of the $u_i$. It is estimated without bias by $c_B\,s^2_B\,(n-1)/n$ ($s_B^2$ the sample variance with divisor $|B|-1$), with $f=|B|-1$ degrees of freedom; with sequences as sampling units, $|B|$ counts sequences.
2. **Two halves.** Split $B$ ($|B|=2h$, drawn without replacement) uniformly into halves with batch gradients $\hat g_1,\hat g_2$. For fixed targets ${\rm Var}(\hat g\cdot q)=(1-|B|/n)\,\mathbb E[(\hat g_1\cdot q-\hat g_2\cdot q)^2]/4$. It has $f=1$, so it is noisier than item 1 (Theorem 4.4). Cost: no extra forward or backward pass; the two halves are accumulated separately, which costs one extra weight-sized buffer during the backward pass and one extra basis rotation per step.

*Proof.* (1) Theorem 11's variance and the unbiasedness of the finite-population sample variance. (2) With population variance $\sigma^2$: a mean of $h$ points has variance $\frac{\sigma^2}h\frac{n-h}{n-1}$, two disjoint means covariance $-\sigma^2/(n-1)$, so $\mathbb E(\hat g_1-\hat g_2)^2=\frac{2\sigma^2n}{h(n-1)}$, while ${\rm Var}\,\hat g=\frac{\sigma^2}{2h}\frac{n-2h}{n-1}$; the ratio is $(n-2h)/(4n)$. ∎

### Lemma 3.5 (where the reading must come from) [exact]
1. If step $t$'s scale (Theorem 2.4's $\eta^*$, or a line search) uses the targets of $B_{t+1}$, then $\theta_{t+1}$ is not a function of $\mathcal I_t$, and Theorems 3.1–3.3 do not hold as derived. Reading the scale on sequences no later step trains on (`xsep=1` in `bench/oh1.py`) restores the setting, with those targets in $\mathcal I_t$. At order 1, if $\eta^*$ is read on $S\subseteq B_{t+1}$, the reading on $S$ at $\theta_{t+1}$ has zero order-1 slope along $u_t$.
2. The same holds for a transport estimate that uses $B_t$ (the old weights on the new batch): the prior is then correlated with the reading, and Theorem 3.3's gain formula does not hold.
3. BS Theorem 11's unbiasedness is for a batch read at weights that do not depend on it. A batch $B_j$, $j\le k$, used in training is not such a batch at $\theta_k$, so the mean of re-evaluated past-batch gradients is not an unbiased reading of $\nabla L(\theta_k)$, nor the prior of Theorem 3.2 (that prior is the gradient of $\bar L_{t-1}$, with the conditional-mean residual on all $n$ points). The size of this bias (the seen-against-fresh gap along the fitted directions) is **[open]**; a first measurement is in knowledge (P7 scope note, CE, 1 seed, preliminary).

*Proof.* (1)–(2) the proofs of Theorems 3.1–3.3 use that $\theta_t$ is a function of $\mathcal I_{t-1}$. Order 1: $\eta=-\hat a_1/(u^\top\hat G_Su)$ makes $\hat a_1+\eta u^\top\hat G_Su=0$. (3) $\theta_k$ depends on $B_j$'s targets. ∎

### Theorem 3.6 (the scalar filter over time) [exact for the recursion, under $q_t\ge0$]
Let $P^-_t$, $P_t$ be the scalar filter's mean-square errors before and after its update (not conditional variances given $\mathcal I_t$). Then $P_t=(1-\chi_t)P^-_t$. Define $q_t=P^-_{t+1}-P_t$; **$q_t\ge0$ is a hypothesis** (the information in $\mathcal I_t$ can make it fail). Then $P^-_{t+1}=P^-_t\varsigma_t^2/(P^-_t+\varsigma_t^2)+q_t$.
- If $q_t=0$ and $\varsigma_t^2=\varsigma^2>0$: $\chi_t=P^-_0/(\varsigma^2+(t+1)P^-_0)$, decaying like $1/t$.
- If $q_t=q>0$ and $\varsigma^2$ are constant: $P^-_t\to(q+\sqrt{q^2+4q\varsigma^2})/2$, and the gain levels off.

*Proof.* First case: $1/P^-_{t+1}=1/P^-_t+1/\varsigma^2$. Second: the map $P\mapsto P\varsigma^2/(P+\varsigma^2)+q$ is increasing with slope $\varsigma^4/(P+\varsigma^2)^2<1$ on $P\ge0$, with the stated unique fixed point, so the iterates converge to it monotonically. ∎

- The prior error is measured, not set: $P^-=\mathbb E\nu^2-\varsigma^2$ (Theorem 3.3).
- After an unconstrained order-1 step the carried mean is zero (Theorem 2.1), so the step becomes $-\chi_tG^+\hat g_t$, and in the first case its size decays like $1/t$.
- The theorem allows both cases, so it gives no prediction that the gain "should decay" on a given bench; which case holds is a measurement of $q$.

### Theorem 3.7 (the frozen transported recursion and its stability) [exact for the frozen linear recursion; model: frozen recursion for several steps of training]
**[truncation: order 1, $\bar g_t=\bar g_k+G(\theta_t-\theta_k)$, $R$ dropped; $G,\tilde G,\tilde P,Q,\eta,w$ frozen at $\theta_k$ ($\eta^*$ frozen per state although it depends on $m$); transport $\tilde Gd$ with $\tilde G$ diagonal in SOAP's basis; deterministic gradients; bias correction ignored.]** As a description of training it is **[model: frozen linear recursion]**. $m_t$ is the memory before $\bar g_t$ enters, $e_t=\theta_t-\theta_k$, $\tilde P$ symmetric positive definite, $\eta>0$, $w\in[0,1)$.
- With transport: $m_{t+1}=w(m_t+\tilde Gd_{t-1})+(1-w)\bar g_t$, $d_{t-1}=-\eta\tilde Pm_t$, $\theta_{t+1}=\theta_t-\eta\tilde Pm_{t+1}$. Without: $m_{t+1}=wm_t+(1-w)\bar g_t$.

1. $(m_t,e_t)$ follows $x_{t+1}=Mx_t+c$ with $c=((1-w)\bar g_k,\,-\eta(1-w)\tilde P\bar g_k)$ and
$M=\begin{pmatrix}wA&(1-w)G\\-\eta w\tilde PA&I-\eta(1-w)\tilde PG\end{pmatrix}$, $A=I-\eta\tilde G\tilde P$ (transport) or $A=I$ (none).
2. If $G=\tilde G={\rm diag}(\lambda_q)$ and $\tilde P={\rm diag}(p_q)$, $M$ splits into 2×2 blocks; with $a_q=\eta p_q\lambda_q$ the eigenvalues solve $\mu^2-(1+w-a_q)\mu+w(1-a_q)=0$ (transport) or $\mu^2-(1+w-(1-w)a_q)\mu+w=0$ (none). For $a_q>0$ the block radius is below 1 iff $a_q<2$ (transport, any $w$) or $a_q<2(1+w)/(1-w)$ (none). At $a_q=0$ the eigenvalues are 1 and $w$.
3. For every $e$ with $Ge=0$, $M(0,e)=(0,e)$. So if $G$ is singular, the spectral radius of the full $M$ is at least 1 for every $\eta,w,\tilde G,\tilde P$. $N=\{(0,e):Ge=0\}$ is invariant, and stability is read on the quotient by $N$ (equal to the spectral radius of $\Pi M\Pi$ restricted to $N^\perp$, Π the orthogonal projector onto $N^\perp$, when $N$ is known exactly).

*Proof.* (1) $m_t+\tilde Gd_{t-1}=Am_t$; substitute $\bar g_t=\bar g_k+Ge_t$ and $e_{t+1}=e_t-\eta\tilde Pm_{t+1}$. (2) The blocks have trace $1+w-a$, determinant $w(1-a)$ (transport) and trace $1+w-(1-w)a$, determinant $w$ (none). Jury's conditions [quoted]: $p(1)=a(1-w)>0$; $p(-1)=(1+w)(2-a)$ (transport), $2(1+w)-(1-w)a$ (none); $|p(0)|=w|1-a|<1$ for $0<a<2$ (transport), $w<1$ (none). At $a=0$ the polynomial is $(\mu-1)(\mu-w)$. (3) Substitution. ∎

Remarks (for designs; not part of the statement):
- With transport the stable range in $a=\eta p\lambda$ is $(0,2)$ whatever $w$; without it, $(0,2(1+w)/(1-w))$ (38 at $w=0.9$). Transport narrows the stable range at $w>0$ in the diagonal model.
- Item 3 applies to the bench: $G$ has exact null directions (§2.8: attention symmetries; cross-entropy logit shift; the LayerNorm scale up to $\epsilon$). A guard read as the full-matrix spectral radius cannot hold. Near-null directions (small $a_q$) have eigenvalues just below 1 ($p(1)=a(1-w)\to0$), so a quotient radius near 1 says little; the informative boundary is the fast end, where an eigenvalue leaves through $-1$ ($p(-1)<0$).
- The kernel here is at $\theta_k$, not at the end of the step (BS §0): a truncation. No damping, fraction, distributional form or trust level enters. As a description of training this is a design guard, not a theory result about training.

---

## 4. The gain and its estimators

**Setting** (one direction $q$, step $t$): prior error $\tilde x=x-m^-$ (mean 0, variance $P$ given $\mathcal I_{t-1}$); noise ξ (mean 0 given the targets and $\mathcal I_{t-1}$, variance $\varsigma^2$); innovation $\nu=\tilde x+\xi$, $S=P+\varsigma^2$, $\chi=P/S$; update $m^-+\hat\chi\nu$; effective weight $w=\mathbb E[\hat\chi\nu^2]/\mathbb E\nu^2$; excess $\Delta=\mathbb E(\hat\chi\nu-\tilde x)^2-\mathbb E(\chi\nu-\tilde x)^2$.

**Per-point contributions.** For fixed targets the reading is a batch mean $\frac1{|B|}\sum_{i\in B}u_i$. $\sigma_u^2$ is their population variance and $\kappa_u=\mu_4/\sigma_u^4$ their kurtosis, a measured input. A mean of $m$ iid values has kurtosis $k_m=3+(\kappa_u-3)/m$ [exact, w.r.] (the 3 is $\mathbb EY^4=\kappa_4+3\sigma^4$, not a Gaussian assumption). Noise readings (Lemma 3.4): (a) two halves, $\hat\varsigma^2=(r_a-r_b)^2/4$, $f=1$; (b) within batch, $f=|B|-1$.

**Marks used here.** [exact, w.r.]: distribution-free for batches drawn with replacement ($n\to\infty$); without replacement there are corrections of relative order $|B|/n$, given by Theorem 11's falling factorials **[truncation: $|B|/n$]**. **[truncation: first order in $T^{-1/2}$]**: a delta-method expansion; needs finite 4th moments.

**The gain is a truncation.** $\chi$ is Theorem 3.3's weight-basis gain. Its affine form is the degree-1 truncation of BS Theorem 13's series, exact only under **(H_aff)** $\mathbb E[\tilde x\mid\nu,\hat\varsigma^2,\mathcal I_{t-1}]=\chi\nu$. BS §9's verification case needed degree 3 ("degrees 1–2 not enough"), so $m=1$ is a truncation of real consequence. Also carried from Theorem 3.3 and the bench code: one scalar reading per direction; off-diagonal covariance dropped (Theorem 4.6 does not need this); basis fixed between refreshes (refresh every 10 steps on the bench); pi1's persistence prior; the kernel-averaging rule `lamavg = pi1`, which is not derived. No per-mode trust level is introduced: every weight below is computed from moments, with no free constant.

### Lemma 4.1 [exact; second moments only]
1. Unclipped $\hat\chi=1-\hat\varsigma^2/\nu^2$ with $\mathbb E[\hat\varsigma^2\mid\mathcal I_{t-1}]=\varsigma^2$ gives $w=\chi$.
2. If $\hat\chi_t$ is predictable: $w=\mathbb E[\hat\chi_tS_t]/\mathbb ES_t$; $\mathbb E[(\hat\chi\nu-\tilde x)^2-(\chi\nu-\tilde x)^2\mid\mathcal I_{t-1}]=S(\hat\chi-\chi)^2$; clipping to $[0,1]$ never increases the excess.
3. Under H_aff, for any gain, $\Delta=\mathbb E[(\hat\chi-\chi)^2\nu^2]$.

*Proof.* (1) $\hat\chi\nu^2=\nu^2-\hat\varsigma^2$. (2) For $a$ fixed given $\mathcal I_{t-1}$, $\mathbb E[(a\nu-\tilde x)^2\mid\mathcal I_{t-1}]=a^2S-2aP+P$ since $\mathbb E[\nu\tilde x\mid\mathcal I_{t-1}]=P$; clipping projects onto $[0,1]\ni\chi$. (3) Expand under H_aff. ∎

So the bias of a single-reading gain comes from using the current $\nu_t^2$ in place of $\mathbb E[\nu_t^2\mid\mathcal I_{t-1}]$, which couples the gain to the reading it multiplies, for every law.

### Theorem 4.2 (the clipped single-reading gain) [exact, any law, $\hat\varsigma^2$ unbiased]
For $\hat\chi=(1-\hat\varsigma^2/\nu^2)_+$, with $D=\nu^2-\hat\varsigma^2$,
$$w=\tfrac12\Big(\chi+\frac{\mathbb E|D|}S\Big)\ge\chi,\qquad\tfrac12\Big(\chi+\frac{(\mathbb ED^2)^{3/2}}{S\sqrt{\mathbb ED^4}}\Big)\le w\le\tfrac12\Big(\chi+\frac{\sqrt{\mathbb ED^2}}S\Big),$$
with equality $w=\chi$ only if $D\ge0$ a.s.
1. **Two halves**, χ = 0, halves iid given the targets [w.r.]: $D=\nu_a\nu_b$ and $w=(\mathbb E|\nu_a|)^2/\mathbb E\nu_a^2\in[1/k_a,1]$, $k_a=3+(\kappa_u-3)/(|B|/2)$. So $w\ge0.05$ unless $\kappa_u>3+17|B|/2$ (275 at $|B|=32$).
2. **Within batch**, χ = 0 [exact, w.r., any law]: ${\rm Var}\,\nu^2/S^2=2+(\kappa_u-3)/|B|$, ${\rm Var}\,\hat\varsigma^2/\varsigma^4=(\kappa_u-1)/|B|+2/(|B|(|B|-1))$, ${\rm Cov}(\nu^2,\hat\varsigma^2)/(S\varsigma^2)=(\kappa_u-3)/|B|$; the $\kappa_u$ terms cancel and $\mathbb ED^2/S^2=2(1+1/f)$. So $w\le\frac12\sqrt{2(1+1/f)}$ (0.718 at $f=31$), and $w\ge\frac12\sqrt{2(1+1/f)/k_D}$ with $k_D=\mathbb ED^4/(\mathbb ED^2)^2$; $w<0.05$ needs $k_D>200(1+1/f)$.
3. **The mean gain.** With halves, $\hat\chi=4t/(1+t)^2$ on $t=\nu_b/\nu_a>0$ and 0 otherwise, so $\mathbb E\hat\chi\le P(\nu_a\nu_b>0)$ (½ at χ = 0 for symmetric iid halves). Below that bound $\mathbb E\hat\chi$ is not fixed by finitely many moments.
4. **Unclipped:** $w=\chi$, but $\Delta$ contains $\mathbb E[\hat\varsigma^4/\nu^2]$, which no finite set of moments bounds (infinite when ν has a density positive at 0; with finite data it is finite, but set by the smallest $|\nu|$ over the batches).

*Proof.* $(1-\hat\varsigma^2/\nu^2)_+\nu^2=D_+$, $x_+=(x+|x|)/2$, $\mathbb ED=P$; lower bound Hölder, upper Cauchy–Schwarz. (1) $\nu^2-\hat\varsigma^2=\nu_a\nu_b$, $\mathbb E|D|=(\mathbb E|\nu_a|)^2$, $S=\mathbb E\nu_a^2/2$, and $(\mathbb E|Y|)^2\ge(\mathbb EY^2)^3/\mathbb EY^4$. (2) The first line is $k_m$; the second the variance of the unbiased sample variance; the third from ${\rm Cov}(\bar u^2,\sum u_i^2)=(\mu_4-\sigma^4)/m$ and ${\rm Var}\,\bar u^2=(\mu_4-3\sigma^4)/m^3+2\sigma^4/m^2$, giving ${\rm Cov}(\bar u^2,s^2)=(\mu_4-3\sigma^4)/m^2$. (3) $\hat\chi=\nu_a\nu_b/\nu^2$. ∎

### Proposition 4.3 (the code's `pi1_update` does not average) [exact inequality; which regime occurs depends on the law]
In `pi1_update`, with $F_q=x_{q,t}/x_{q,t-1}$: if its level-2 weight κ is 1 at step $t-1$ (the prior is the last reading, as at the first call), then $\kappa_t\ge1-N r_n/\max_q(F_q-1)^2$ ($r_n\le N$), so κ stays at 1 and pi1 is Theorem 4.2's single-reading estimator. If instead the pooled kurtosis $r_n$ exceeds its threshold, κ = 0 and the estimates freeze at early readings. In neither regime is pi1 a window average.
*Proof.* The threshold quantity is at least its largest term divided by $N$, and an uncentred sample kurtosis of $N$ numbers is at most $N$. ∎

$F_q$ is a ratio of single readings at independent batches; its mean, $\mathbb E\nu_t^2\,\mathbb E\nu_{t-1}^{-2}$, is large when a single reading has mass near 0, which keeps κ at 1. A flat logged mean χ̂ is what either stuck regime gives. Theorem 4.2(3) caps $\mathbb E\hat\chi$ at $P(\text{same sign})$ (½ for symmetric halves at χ = 0), so a mean well above ½ needs one of: directions with χ > 0, sparse or asymmetric per-sequence contributions, or an unweighted mean over tensors. A contrast of pi1 against another estimator compares two estimators, not an estimator against the true χ.

### Theorem 4.4 (the predictable window estimator) [as marked]
Using only the past $T$ readings (all in $\mathcal I_{t-1}$),
$$\hat\chi^{(T)}_t=1-\frac{\bar\varsigma^2_T}{\bar\nu^2_T(1+b_T)},\qquad b_T=\frac{(\hat k_\nu-1)-\hat c}T,$$
$\hat k_\nu$ the window's kurtosis of ν and $\hat c=\widehat{\rm Cov}(\nu^2,\hat\varsigma^2)/(\bar\nu^2\bar\varsigma^2)$. An EMA with $\beta=(T-1)/(T+1)$ has the same $1/\sum a_j^2=T$ and lag $(T+1)/2$ [exact].
1. **Target [exact, any law].** $\mathbb E\sum_j\hat\varsigma^2_{t-j}/\mathbb E\sum_j\nu^2_{t-j}=1-\bar\chi^S$, $\bar\chi^S=\sum_jS_{t-j}\chi_{t-j}/\sum_jS_{t-j}$. The estimator is predictable, so Lemma 4.1(2) applies.
2. **Bias and variance [truncation: first order in $T^{-1/2}$; bias remainder $O(T^{-2})$; finite 4th moments; readings at different steps uncorrelated at 4th order, else $T\to T_{\rm eff}$].** The uncorrected ratio has bias $-(1-\chi)((k_\nu-1)-c)/T$ and variance $(1-\chi)^2v/T$, $v=(k_\nu-1)+v_\varsigma-2c$; the corrected estimator has bias $O(T^{-2})$. At χ = 0, for both readings and any $\kappa_u$ [exact, w.r.]: $(k_\nu-1)-c=2$ and $v=2(1+1/f)$, so $b_T=2/T$ and the sd is $\sqrt{2(1+1/f)/T}$ for every law with a finite 4th moment. At χ > 0 these involve the prior error's 4th moment, measured inputs.
3. **Clip [exact inequality].** Clipping never raises the excess; at χ ≈ 0 its bias is at most ½ sd. Sufficient horizon [first order]: $T_{\min}=v/(4\varepsilon^2N_{\rm eff})$, at χ ≈ 0 $=(1+1/f)/(2\varepsilon^2N_{\rm eff})$: 400 (halves) or 206 ($f=31$) per direction at ε = 0.05.
4. **Drift [first order].** $\mathbb E\hat\chi-\chi_t=-L_S\dot\chi_t$, $L_S=\sum jS_{t-j}/\sum S_{t-j}$, with $\dot\chi=\chi(1-\chi)(\frac d{dt}\ln\sigma^2-\frac d{dt}\ln\varsigma^2)$. A bias in $w$ of at most ε near χ = 0 holds for any law if $T\ge T_{\min}(\varepsilon/2)$ and $\frac{T+1}2|\dot\chi|\le\varepsilon/2$ [sufficient, not necessary: the clip bias and the lag add, and the clip term is only an upper bound]; both can hold only if $|\dot\chi|\le\varepsilon/(T_{\min}(\varepsilon/2)+1)$. The kurtosis enters $T_{\min}$ through $v$ at χ > 0, and through the cross-direction 4th moments in $N_{\rm eff}$ (Proposition 4.7). The MSE-optimal horizon is $T^*=(2a/\dot\chi^2)^{1/3}$, $a=(1-\chi)^2v/N_{\rm eff}$.
5. **The current reading must be excluded.** Including it with weight $a_0$ adds $w-\mathbb E\hat\chi\approx(1-\chi)((k_\nu-1)-c)a_0$ [first order], $2a_0$ at χ = 0 for any law: 0.13 for an EMA with $a_0=2/31$, 0.067 for $a_0=1/30$.

*Proof.* Delta method for a ratio of means, with ${\rm Var}\,\bar\nu^2=S^2(k_\nu-1)/T$. At χ = 0 with halves, $k_\nu-1=v_\varsigma=2+(\kappa_u-3)/|B|$ and $c=(\kappa_u-3)/|B|$; within batch, Theorem 4.2(2). Clip: bias $=\frac12(\mathbb E|\hat\chi|-\mathbb E\hat\chi)\le\frac12$sd. Drift: lag of the weights. ∎

**Corollary 4.5 (pooling is forced under 1/t decay) [first order; law-free at χ ≈ 0].** With $\chi\approx1/t$ (Theorem 3.6, first case), resolving χ to relative error 1 with lag below χ needs $TN_{\rm eff}>v/\chi^2$ and $T<2t$, hence $N_{\rm eff}>(1+1/f)t$; other criteria scale $N_{\rm eff}$ accordingly. At $t=600$ that is 1200 (halves) or 620 (31 dof). A single direction never meets it. A per-direction $T_{\min}$ of 206–400 also spans 21–40 basis refreshes (every 10 steps), so it rests on the transport truncation at a refresh (Lemma 4.5a).

### Lemma 4.5a (a diagonal state across a basis refresh) [exact for a matrix diagonal in the old basis]
For states $s_{ij}$ that are the diagonal of an operator in the basis $(Q_L^{\rm old},Q_R^{\rm old})$, when the operator is diagonal there, its diagonal in $(Q_L^{\rm new},Q_R^{\rm new})$ is $(M_L\circ M_L)\,s\,(M_R\circ M_R)$, $M_L=Q_L^{\rm new\top}Q_L^{\rm old}$, $M_R=Q_R^{\rm old\top}Q_R^{\rm new}$ (∘ entrywise). For a general operator the old off-diagonal parts also enter; they are dropped **[truncation: off-diagonal parts]**. The new basis is fixed given $\mathcal I_{t-1}$ (Theorem 3.3) when it is refreshed from statistics up to the previous step.

*Proof.* The new basis element $(k,l)$ has overlap $(M_L)_{ki}(M_R)_{jl}$ with the old $(i,j)$; the diagonal entry is $\sum_{ij}(M_L)_{ki}^2s_{ij}(M_R)_{jl}^2$. ∎

### Theorem 4.6 (the per-tensor pool) [exact, second moments only]
With $\mathbf P={\rm Cov}\,\tilde x$, $\boldsymbol\Sigma={\rm Cov}\,\xi$, $\mathbf S=\mathbf P+\boldsymbol\Sigma$, for any predictable scalar gain $g$: $\mathbb E|g\nu-\tilde x|^2=g^2{\rm tr}\mathbf S-2g\,{\rm tr}\mathbf P+{\rm tr}\mathbf P$, minimised at $g^*={\rm tr}\mathbf P/{\rm tr}\mathbf S=1-\mathbb E\sum_q\hat\varsigma_q^2/\mathbb E\sum_q\nu_q^2$, the pool's target; it needs no equal-SNR, diagonal or distributional assumption. Its excess over the best matrix gain $K=\mathbf P\mathbf S^{-1}$ ($\mathbf S$ invertible) is ${\rm tr}[(g^*I-K)\mathbf S(g^*I-K)^\top]$, $=\sum_qS_q(\chi_q-g^*)^2$ in the diagonal case. It is invariant under orthogonal changes of basis, so it needs no transport at a basis refresh.
*Proof.* ${\rm Cov}(\nu,\tilde x)=\mathbf P$, $K\mathbf S=\mathbf P$. ∎

- In the diagonal case $g^*=\sum_qP_q/\sum_q(P_q+\varsigma_q^2)$, the energy-weighted mean gain, exact as the gain of the summed reading. Used per direction it over-gains the low-SNR directions **[truncation: equal SNR within the tensor assumed]**.
- The target is per step, but its estimate is time-averaged, so the estimate lags (Theorem 4.4(4)).
- It drops no basis rotation, unlike Theorem 3.3's per-direction filter.
- **Effective weight of the pool [exact].** For a predictable scalar $g$ it is $\mathbb E[g|\nu|^2]/\mathbb E|\nu|^2=\mathbb E[g\,{\rm tr}\mathbf S]/\mathbb E\,{\rm tr}\mathbf S$ (condition on the past: $\mathbb E[|\nu|^2\mid\mathcal I_{t-1}]={\rm tr}\mathbf S$).

**Proposition 4.7 (the per-step pool has a floor) [exact inequality; first order].** At $g^*\approx0$ the clip bias of a per-step pooled $\hat g_t$ is at most $\frac12\sqrt{v_{\rm pool}}$, $v_{\rm pool}={\rm Var}(\sum\nu^2-\sum\hat\varsigma^2)/({\rm tr}\mathbf S)^2$; over a $T$-step window, $\frac12\sqrt{v_{\rm pool}/T}$. If directions were uncorrelated at 4th order, $v_{\rm pool}=v/N_{\rm eff}$ with $N_{\rm eff}=({\rm tr}\mathbf S)^2/{\rm tr}\mathbf S^2$; directions share the batch, so cross-direction 4th cumulants add. Define $N_{\rm eff}:=v/v_{\rm pool}$, estimable from the run's sums. This floor is the second term the pool drops; time-averaging over $T$ steps lowers it by $\sqrt T$, it does not remove it.

**Proposition 4.7a (the pooled window gain) [truncation: first order in $T^{-1/2}$ and in the drift; finite 4th moments; readings at different steps uncorrelated at 4th order].** Over the past $T$ steps, with $\Sigma^\nu=\sum_q\nu_q^2$ and $\Sigma^\varsigma=\sum_q\hat\varsigma_q^2$ ($\hat\varsigma_q^2$ unbiased), $\hat g$ is $1-\bar\Sigma^\varsigma/[\bar\Sigma^\nu(1+b)]$ clipped to $[0,1]$; it is predictable. In items 1–2 the moments are constant over the window.
1. The bias correction is $b=\big[{\rm Var}\,\Sigma^\nu/(\mathbb E\Sigma^\nu)^2-{\rm Cov}(\Sigma^\nu,\Sigma^\varsigma)/(\mathbb E\Sigma^\nu\,\mathbb E\Sigma^\varsigma)\big]/T$: the uncorrected, unclipped ratio has bias $-(1-g)\,b$. At $g\approx0$, with directions uncorrelated at 4th order and diagonal $\mathbf S$, $b=2/(TN_{\rm eff})$, $N_{\rm eff}=({\rm tr}\mathbf S)^2/{\rm tr}\mathbf S^2$.
2. The variance of the unclipped estimate is $(1-g)^2v_{\rm pool}(g)/T$, $v_{\rm pool}(g)={\rm Var}(\Sigma^\varsigma/\mathbb E\Sigma^\varsigma-\Sigma^\nu/{\rm tr}\mathbf S)$, for $g<1$; at $g=0$ this is Proposition 4.7's $v_{\rm pool}$.
3. With a drift $\dot g$ of the target, at gains near zero (where Proposition 4.7's clip bound applies): the bias is at most ε if $T\ge v_{\rm pool}/\varepsilon^2$ (clip part $\le\varepsilon/2$) and $T\le\varepsilon/|\dot g|-1$ (lag part $(T+1)|\dot g|/2\le\varepsilon/2$, Theorem 4.4(1), (4), ${\rm tr}\mathbf S$ constant). The mean-square optimum of $(1-g)^2v_{\rm pool}/T+(\dot gT/2)^2$ is $T=[2(1-g)^2v_{\rm pool}/\dot g^2]^{1/3}$.

*Proof.* (1) Delta method for a ratio of window means; $\mathbb E\Sigma^\varsigma=(1-g)\,{\rm tr}\mathbf S$. With independent directions, ${\rm Var}\,\Sigma^\nu=\sum_qS_q^2(k_q-1)$ and ${\rm Cov}(\Sigma^\nu,\Sigma^\varsigma)=\sum_qc_qS_q\varsigma_q^2$; $g=0$ with $\chi_q\in[0,1]$ forces $\chi_q=0$ where $S_q>0$, so $\varsigma_q^2=S_q$ and $(k_q-1)-c_q=2$ (Theorem 4.4(2)). (2) Delta method. (3) Proposition 4.7 and the lag of equal weights. ∎

### Theorem 4.8 (shrinkage toward the pool) [exact as the best affine predictor with one common slope, under $\hat\chi_q=\chi_q+e_q$, $\mathbb E[e_q\mid\chi_q]=0$, S-weighted moments; the plug-in is a truncation]
The best affine predictor of $\chi_q$ from $\hat\chi_q$ is $g^*+\lambda(\hat\chi_q-g^*)$, $\lambda=\tau^2/(\tau^2+\bar s^2)$, with $\tau^2$ the S-weighted variance of χ over the tensor and $\bar s^2$ the mean noise variance of $\hat\chi_q$; plug-ins $\hat s_q^2=(1-\hat\chi_q)^2\hat v_q/T$, $\hat\tau^2={\rm Var}_S\hat\chi-\overline{\hat s^2}$ clipped at 0. This is Theorem 12's algebra one level up. λ is computed from moments, not tuned. A per-direction $\lambda_q$ would be a [truncation]. Whether even a computed per-tensor weight conflicts with "no per-mode trust levels" (BS §0) is for the owner to read: a design that uses it raises that owner question. Proposition 4.7a does not use it.

**Degree $m>1$ (BS Theorem 13).** $\Pi_m$ on polynomials in the reading has coefficients fixed by joint moments up to order $2m$. Their noise part is exact from Theorem 11 at all orders; their prior part is what BS §7 takes as known. The single-reading clipped rule is not $\Pi_m$ for any $m$. Per kernel mode the same algebra holds with reading (b), for squared error only; mode rotation enters the drift **[truncation, not derived]**.

### Theorem 4.9 (the weighted pooled gain) [exact for the weighted objective; truncation: order 1, $R$ dropped, kernel at θ in items 4–5]
Setting as Theorem 4.6 with $x$ the full-data gradient on the tensor; $\mathbf P,\boldsymbol\Sigma,\mathbf S$ conditional on $\mathcal I_{t-1}$; predictable $g$; $m=m^-+g\nu$, error $e=g\nu-\tilde x$.
1. For $W\succeq0$ predictable, $\mathbb E[e^\top We]=g^2{\rm tr}(W\mathbf S)-2g\,{\rm tr}(W\mathbf P)+{\rm tr}(W\mathbf P)$, minimised at $g^*_W={\rm tr}(W\mathbf P)/{\rm tr}(W\mathbf S)$.
2. ($\mathbf S$ invertible) $\mathbb E[e^\top We](g)-\mathbb E[e^\top We](K)={\rm tr}[W(gI-K)\mathbf S(gI-K)^\top]$.
3. Several tensors with $D(g)={\rm blockdiag}(g_iI)$: $\sum_jg_j{\rm tr}(W_{ij}\mathbf S_{ji})=\sum_j{\rm tr}(W_{ij}\mathbf P_{ji})$; it decouples to item 1 for block-diagonal $W$ **[truncation: cross-tensor blocks dropped when a block-diagonal stand-in is used]**.
4. **The order-1 weight.** For $\tilde d=-G^+m$ and $\delta=m-x$ ($x\in{\rm range}(G)$), $\Phi_1(\tilde d)-\Phi_1(d_{\rm GN})=\tfrac12\delta^\top G^+\delta$, so the order-1 target is item 1 with $W=G^+$.
5. **The design's preconditioner.** For the step $-c\tilde G^+m$ at a fixed predictable scale $c$, with $A=\tilde G^+$, $B=G^+$, $\Pi=GG^+$: $\mathbb E[\Phi_1(-\tilde G^+m)-\Phi_1(d_{\rm GN})]=\tfrac12(A-B)m^{-\top}G(A-B)m^-+\tfrac12[g^2{\rm tr}(AGA\mathbf S)-2g\,{\rm tr}(\Pi A\mathbf P)+{\rm tr}(B\mathbf P)]$ (at $c=1$), and the expected order-1 excess is minimised at
$$g^*_{\tilde G}=\frac{{\rm tr}(\Pi\tilde G^+\mathbf P)}{c\,{\rm tr}(\tilde G^+G\tilde G^+\mathbf S)} .$$
It is not item 1 with $W=\tilde G^+G\tilde G^+$: the operator error couples to $\tilde x$. At $\tilde G=G$, $c=1$ it reduces to item 4.
6. In an orthonormal basis where $W$ is diagonal with weights $w_q$, with $\chi_q:=\mathbf P_{qq}/\mathbf S_{qq}$ and $E_S$ the $\mathbf S$-weighted mean, $g^*_W=E_S[w\chi]/E_S[w]$ and $g^*_I=E_S[\chi]$, so $g^*_W<g^*_I\iff{\rm Cov}_S(w,\chi)<0$. For $W=G^+$, that is when the small-λ directions carry the low χ. For squared error, signal and noise of a mode's gradient component both scale with $\sqrt{\lambda_k}$, so the theory does not imply such a correlation.

*Proof.* (1) Expand with $\mathbb E[\nu\nu^\top]=\mathbf S$, $\mathbb E[\nu\tilde x^\top]=\mathbb E[\tilde x\tilde x^\top]=\mathbf P$. (2) For a matrix gain $A$: $A\mathbf SA^\top-A\mathbf P-\mathbf PA^\top+\mathbf P=(A-K)\mathbf S(A-K)^\top+\mathbf P-\mathbf P\mathbf S^{-1}\mathbf P$. (3) Per block pair. (4) Theorem 2.3 and $G^+GG^+=G^+$. (5) $Am-Bx=(A-B)m^-+(gA-B)\tilde x+gA\xi$; only second moments enter; the linear coefficient is $-2{\rm tr}(GAPB)=-2{\rm tr}(\Pi AP)$, the quadratic $g^2{\rm tr}(AGA\mathbf S)$. (6) Substitution. ∎

The plug-in $\hat g^*_W\approx\sum_q(\nu_q^2-\hat\varsigma_q^2)/\hat\lambda_q\big/\sum_q\nu_q^2/\hat\lambda_q$ is a ratio of sums **[truncation: plug-in; $\hat\lambda$ for $G$; $W$ diagonal in SOAP's basis]**; that it has Theorem 4.4(2)'s error structure with $\mathbf S\to W\mathbf S$ is not derived. With a scale that depends on $m$ (Theorem 2.4's $\eta^*$ read on the batch, or the cap $0.999\hat\rho(u)$ when it binds), items 4–5 are exact only for a predictable scale $c$ **[truncation: first order in the estimation error; open beyond it]**; Theorem 4.10 covers the gain-dependent case. With $\tilde G=G$ and $\eta^*$ computed with the same $G$, $\eta^*=1$ exactly (Theorem 2.4). Cap-set steps (about 90% at $k\le100$ on MSE) are the open case. The current reading is excluded (Theorem 4.4(5)).
- **What it is not:** not BS Theorem 12's $\chi_k$ (one scalar per tensor, Theorem 3.3's weight-basis memory); not a per-kernel-mode statement for cross-entropy; not an end-loss statement; not about the best step ($\Phi_1$ with $R$ dropped and the kernel at θ).
- **[hypothesis, not a result]** The larger conditioning spread of the squared-error operator would amplify a correlation of item 6: if on squared error the noisy directions lie at small λ, $g^*_{G^+}$ can sit far below the S-weighted target that the pool estimates, even with no heterogeneity visible under S-weighting. Its measurement uses, at saved states, per-direction $\nu^2$ and $\hat\varsigma^2$ in SOAP's basis and $\hat\lambda$.
- **Cross-entropy.** The statement covers the weight-basis pooled gain with the order-2 Gauss–Newton $G$, from second moments only; it makes no per-mode claim.
- **Use in a design.** The curvature-weighted gain is allowed as a labelled design choice, not as the theory's step (owner).

### Theorem 4.10 (the per-step best gain for a step whose scale depends on the gain)
**What it is not.** Not BS's best step: the step is the design's direction and scale, at order 1 with $R$ dropped and the kernel at $\theta_t$; "best" means the best memory gain for that design's step only. Not BS Theorem 12's $\chi_k$ (one scalar gain per tensor). No per-mode cross-entropy statement.

**Setting.** Memory as Theorem 4.9: prior mean $m^-$ predictable; reading $\hat x=x+\xi$; $\nu=\hat x-m^-=\tilde x+\xi$; $\mathbf P,\boldsymbol\Sigma,\mathbf S$ as there; $x,m^-,\tilde x\in{\rm range}(G)$ (after projection, §2.8), so $\Pi m^-=m^-$ and $\mathbf P\Pi=\mathbf P$. $u(g)=-\tilde G^+(m^-+g\nu)=a+gb$, $a=-\tilde G^+m^-$, $b=-\tilde G^+\nu$. Hypotheses **(H)**: (H-pred) $g,a,\tilde G$ predictable; (H3) $u^\top Gu>0$; (H-span) ${\rm span}\{a,b\}$ not $G$-degenerate; (H-ρ) $\hat\rho$ continuous in the direction $\hat u$ (BS's (O) gives continuity only for the exact $r_u$, so for a finite-order root test this is an assumption); (H-ashr) no shrinkage of the numerator (`ashr = 0`, the default, `oh1.py` L64).

**The design's scale and cap** (`bench/oh1.py` L1044–1080, `eta=jvp`, `xfit=1`, `cap2=1`, `rcap=0.999`): `es = num/den` if `den > 0` else 0 (L1069), with `num` $=-\hat a_1$ on the step's fresh, never-trained sequences $F$ and `den` $=u^\top\hat Gu$ on a batch subset; $\eta=c\cdot{\rm es}\cdot{\rm dec}$ ($c$, dec the run's constants, 1 in the runs read); then the two-sided cap (L1075–1078): if $|\eta|>r\hat\rho(u)$, $\eta={\rm sign}(\eta)\,r\hat\rho(u)$. So $c(g)u(g)={\rm sign}(\hat\eta)\min(|\hat\eta|,r\hat\rho(u))\,u$, and 0 when ${\rm den}\le0$. $\hat\rho$ is the design cap (squared error: pool ∪ held-out sequences; cross-entropy: held-out sequences) and is homogeneous, $\hat\rho(su)=\hat\rho(u)/s$ for $s>0$ (BS Theorem 3.1; **[truncation: finite order]** as computed).

1. **Target [exact, trivial].** $\bar J_t(g)=\mathbb E[J(\theta_t+c(g)u(g))\mid\mathcal I_{t-1}]$. If $g^\circ$ minimises it, $\bar J_t(g^\circ)\le\bar J_t(g_0)$ for every fixed $g_0$. A statement about the conditional expectation at one state, not the realised loss; an estimate of $g^\circ$ can lose. It replaces Theorem 4.9(5) whenever $c$ depends on $g$.
2. **Order 1, uncapped, oracle scale [exact for $\Phi_1$ given $u$, under (H)].** At $\eta^*(u)=-x\cdot u/u^\top Gu$, per realisation $\Phi_1(\eta^*u)=-\tfrac12f(g)$, $f(g)=(\alpha+g\beta)^2/(A+2gB+g^2C)$, $\alpha=x\cdot a$, $\beta=x\cdot b$, $A=a^\top Ga$, $B=a^\top Gb$, $C=b^\top Gb$. $f'\propto(\alpha+g\beta)[(\beta A-\alpha B)+g(\beta B-\alpha C)]$, stationary at $g_r=(\alpha B-\beta A)/(\beta B-\alpha C)$; since $f=\langle d_{\rm GN},u\rangle_G^2/\|u\|_G^2$, $g_r$ is the coefficient ratio of the $G$-projection of $d_{\rm GN}$ onto ${\rm span}\{a,b\}$ (if $\beta B-\alpha C=0$, the supremum is $b$ alone). Here $g$ only picks the direction. That holds for this item's object only: the oracle scale (true $x$, exact $G$, signed, no cap), for which $f$ is invariant to the sign and length of $u(g)$. The design's scale is outside it in two ways: noise in the scale (item 6: the realised $\Phi_1$ gains $+\tfrac12(\varepsilon_F\cdot u)^2/u^\top Gu$, whose size depends on $g$ through $b$, so $g$ also sets a noise term), and the cap (item 5: at cap-set steps the length is $r\hat\rho(\hat u(g))$, so $g$ sets the length too). The reachable set of the design family (one signed scale on $a+gb$, $g\in[0,1]$: $\{c_ac_b\ge0,\ |c_b|\le|c_a|\}$) is a statement about directions only and holds whatever the scale. With any other scale $s$ (noisy, batch denominator, capped), at $g_0=-\alpha/\beta$ one has $x\cdot u=0$ and $\Phi_1(su)=\tfrac12s^2u^\top Gu\ge0$: a realised step at its own $g_0$ cannot lower $\Phi_1$. $g_0$ is random, so this says nothing about $\bar J$ at a fixed $g$.
3. **Second-moment form [truncation: $\mathbb E[f]$ replaced by $\mathbb EN/\mathbb EQ$, the Jensen gap dropped].** With $\mathbb EB=0$ (exact under (H)) and $A$ deterministic, $g^\circ$ is the root that maximises $\mathbb EN/\mathbb EQ$ of $\mathbb E[\alpha\beta]\mathbb E[C]g^2-(\mathbb E[\beta^2]A-\mathbb E[\alpha^2]\mathbb E[C])g-\mathbb E[\alpha\beta]A=0$; the other root is a minimum. It involves ${\rm Var}\,\alpha$, ${\rm Var}\,\beta$ and ${\rm Cov}(\alpha,\beta)$; ${\rm Var}\,\beta$ contains $m^{-\top}\tilde G^+\mathbf S\tilde G^+m^-$ and fourth-moment terms.
4. **Plug-in [truncation: zeroth order in the fluctuations].** With $\mathbb E\alpha=-m^{-\top}\tilde G^+m^-$, $\mathbb E\beta=-{\rm tr}(\tilde G^+\mathbf P)$, $\mathbb EC={\rm tr}(\tilde G^+G\tilde G^+\mathbf S)$: $g_{\rm mf}=\mathbb E\beta\,A/(\mathbb E\alpha\,\mathbb EC)=g^*_{\tilde G}(c)\,c/\eta^*(a)$, $\eta^*(a)=m^{-\top}\tilde G^+m^-/(m^{-\top}\tilde G^+G\tilde G^+m^-)$. Valid only when ${\rm Var}\,\alpha\ll(\mathbb E\alpha)^2$ and ${\rm Var}\,\beta\ll(\mathbb E\beta)^2$; its error is not small in general. A first-order variance correction is **[open]**. The forms break as $\mathbb E\alpha\to0$ (prior mean $\tilde G^+$-orthogonal to the gradient; $\cos(m^-,x)\approx-0.12$ at CE $k=150$, a D4 reading, is near it), when $\mathbb EC$ is noise-dominated or ${\rm Var}\,Q/(\mathbb EQ)^2$ is not small, as $\beta B-\alpha C\to0$ ($g_r\to\infty$), as $u^\top Gu\to0$ ($b$ can have near-null$(G)$ parts), or when $\eta^*(u)<0$ (a backward step, clipped two-sidedly by the cap).
5. **With the two-sided cap [per realisation exact, piecewise].** The capped step is ${\rm sign}(\eta^*)r\hat\rho(\hat u)\hat u$, $\hat u=u/\|u\|$ (homogeneity), so only the direction matters there. The realised objective $j(g)=-\tfrac12f(g)$ on $\{|\eta^*(u(g))|\le r\hat\rho(u(g))\}$ and ${\rm sign}(\eta^*)r\hat\rho(\hat u)(x\cdot\hat u)+\tfrac12r^2\hat\rho(\hat u)^2\hat u^\top G\hat u$ otherwise is continuous, with a kink at each switch point $g_s$. $\bar J(g)=\mathbb E[1\{\text{uncapped}\}(-\tfrac12f)+1\{\text{capped}\}j_{\rm cap}]$ is continuous, with a kink only where the law of $g_s$ has an atom. $\bar J'(g^\circ)=0$ holds for interior $g^\circ$ when $P(g_s=g^\circ)=0$ and the one-sided derivatives of $j$ are locally dominated; a boundary minimiser (e.g. $g$ clipped to $[0,1]$) or a single-batch objective with a kink satisfies only $D^-j\le0\le D^+j$ [exact as a necessary condition]: the same one-sided condition as Theorem 6.1(2) (which is in η), here in $g$. **[reading, not proved]** Increasing $g$ mixes in $b=-\tilde G^+\nu$, reading noise in all directions including those that move sources fast; if $\hat\rho(\hat u(g))$ falls with $g$, the capped step shortens with $g$. On the bench BS Theorem 3.2 gives only a lower bound (G′ fails at tanh and softmax poles; §1's $1/\hat m$), so "the radius falls" stays a reading. All of this is computable at a saved state given $x$ (a pool gradient), $G$ products, $m^-$ and the signed ν, with $\hat\rho$ recomputed per $(g,b)$.
6. **Noisy numerator [exact under (H), the scale read on sequences $F$ drawn independently of $B_t$ and never trained on].** With $\hat\eta=-(x+\varepsilon_F)\cdot u/Q$, $Q=u^\top Gu$: $\Phi_1(\hat\eta u)=-\tfrac12(x\cdot u)^2/Q+\tfrac12(\varepsilon_F\cdot u)^2/Q$ per realisation, so $\bar J_{\rm unc}(g)=-\tfrac12\mathbb E[((x\cdot u)^2-u^\top\Sigma_Fu)/Q]$ on the uncapped event, with $\Sigma_F={\rm Cov}(\varepsilon_F\mid\text{targets},B_t)$. When the denominator is $\le0$ the step is 0 and contributes 0 with weight $P({\rm den}\le0\mid g)$ (zero with exact $G$ under (H)). **[truncation: plug-in, $\Sigma_F\to\mathbb E[\Sigma_F\mid\mathcal I_{t-1}]$]** With $s_0=a^\top\Sigma_Fa$, $s_2=b^\top\Sigma_Fb$, the stationary point moves down iff $\mathbb Es_2/\mathbb EC>\mathbb Es_0/A$; its size is **[open]**. A batch denominator gives $\mathbb E[1/\hat Q]\approx(1/Q)(1+{\rm Var}\,\hat Q/Q^2)$ **[truncation: delta method]**.

*Proof.* (1) $g_0$ is admissible. (2) Substitute; $f'$ by the quotient rule. (3) Maximise $(\mathbb E\alpha^2+2g\mathbb E\alpha\beta+g^2\mathbb E\beta^2)/(A+g^2\mathbb EC)$. (4) Plug the means into $g_r$; $\mathbb E\beta=-\mathbb E[x^\top\tilde G^+\nu]=-{\rm tr}(\tilde G^+\mathbf P)$. (5) Homogeneity of $\hat\rho$; dominated convergence. (6) The cross terms in $(x+\varepsilon_F)\cdot u$ cancel. ∎

Hypotheses of item 6 in full: $\mathbb E[\varepsilon_F\mid x,u,\text{targets}]=0$ ($F$ drawn independently of $B_t$ and never trained on: Lemma 3.5(1); BS Theorem 11 "for fixed targets"); $\Sigma_F$ shares the targets with $x$ and stays inside the expectation (it is not independent of $(x,u)$); (H-ashr) (with shrinkage of the numerator this form does not apply). $\mathbb E[s_1]=-\mathbb E[a^\top\Sigma_F\tilde G^+\nu]=0$ and $\mathbb E[s_2]={\rm tr}(\tilde G^+\Sigma_F\tilde G^+\mathbf S)$ need $\Sigma_F$ uncorrelated with ν (resp. $\nu\nu^\top$), or the plug-in replacement of $\Sigma_F$ by its conditional mean. The zero-step event's probability is **[open]** as a number and rises as $u$ approaches null$(G)$.

**What Theorem 4.10 says about where $g^\circ$ lies.** Item 1 defines $g^\circ$ at ONE predictable prior $m^-$; only $g$ varies. Items 2–6 give its form and no location, so the theorem makes no prediction of where $g^\circ$ lies on the bench. A comparison of two steps built on different priors is not a reading of $\bar J_t(g)$ at all. Which prior $m^-$ an arm carries is an estimator question, **[open]**.

No closed form of $g^\circ$, no sign or size of the plug-in shift, and no statement that $\hat\rho(\hat u(g))$ falls with $g$ are claimed. The design's own $\bar J(g)$ on the bench is item 5's capped form with item 6's noisy numerator at cap-set states and item 6's uncapped form elsewhere, not item 2's $f$ (counts of cap-set cells and of mixed-sign scales: knowledge, BESTGAIN rev 1.5, preliminary).

**4.11–4.14: one gain per tensor on a scoring set** (the D4 note's S2, S1, S3, S4). Setting: one step at a fixed θ; $x$ the gradient that defines $\Phi_1$ (on a finite scoring set $D$, the mean gradient over $D$, with $G$ of $D$ or of a set containing it); tensors $i=1..n_T$; $\tilde G$ symmetric PSD and block-diagonal over them; $m^-$ the prior, $\tilde x=x-m^-$. These are statements about $\Phi_1$ with $R$ dropped, not about the best step, one step only, with no per-mode cross-entropy claim; only second moments enter.

### Lemma 4.11 (mean loss gradients lie in range(G)) [exact; squared error, or cross-entropy with finite logits]
Let $G=G_E$ be the matrix of §0 on a data set $E$ and Π the orthogonal projector onto ${\rm range}(G_E)$. The mean loss gradient over any subset $U\subseteq E$, and any difference of such gradients, lies in ${\rm range}(G_E)$. So for equal-sized groups with gradients $x_j$, $x=\frac1J\sum_jx_j$ and $e_j=x_j-x$ in $E$: $\Pi x=x$, $\Pi e_j=e_j$, and ${\rm tr}(\Pi B\,e_je_j^\top)={\rm tr}(B\,e_je_j^\top)$ for every matrix $B$.
*Proof.* The gradient over $U$ is $\Psi_U^\top r_U/|U|$, $r$ the loss's output gradient. For cross-entropy every $p_c>0$, so ${\rm null}(H_\ell)={\rm span}(1)$ at each position, and $1^\top r=1^\top(p-y)=0$ puts $r$ in ${\rm range}(H_\ell)$; for squared error $H_\ell=I$. So $\Psi_U^\top r_U\in{\rm range}(\Psi_E^\top H_\ell)\subseteq{\rm range}(\Psi_E^\top H_\ell^{1/2})={\rm range}(G_E)$. The trace identity is $(\Pi e)^\top Be=e^\top Be$. ∎

### Lemma 4.12 (the noise-corrected traces) [exact for a weight independent of $D$; open for a weight built from $D$]
Let $x_1,\dots,x_J$ be iid with finite second moments (mean gradients of disjoint equal groups of iid sequences; the sequence is the sampling unit), $x$ their mean, $x_{\rm pop}=\mathbb Ex$, $m^-$ fixed, $\hat C=\frac1{J(J-1)}\sum_je_je_j^\top$, $\hat P_c=\tilde x\tilde x^\top-\hat C$, $\tilde x_{\rm pop}=x_{\rm pop}-m^-$, $\delta=x-x_{\rm pop}$.
1. $\mathbb E\hat C={\rm Cov}(x)={\rm Cov}(x_j)/J$.
2. For a matrix $V$ independent of $D$: $\mathbb E\,{\rm tr}(V\hat P_c)={\rm tr}(\mathbb EV\,\tilde x_{\rm pop}\tilde x_{\rm pop}^\top)$.
3. For $V$ built from the inputs of $D$ (e.g. $G$ of $D$), with $\bar V=\mathbb EV$: $\mathbb E\,{\rm tr}(V\hat P_c)={\rm tr}(\bar V\tilde x_{\rm pop}\tilde x_{\rm pop}^\top)+R_V$, $R_V=\mathbb E\,{\rm tr}\big((V-\bar V)(\delta\tilde x_{\rm pop}^\top+\tilde x_{\rm pop}\delta^\top)\big)+\mathbb E\,{\rm tr}\big((V-\bar V)(\delta\delta^\top-\hat C)\big)$. The first term is of order $|D|^{-1}$ **[truncation: first order]**, the same order as the $\hat C$ correction; $\hat C$ does not remove it, nor does a jackknife that holds $V$ fixed. Its size is **[open]**.

*Proof.* (1) With $x_j=x_{\rm pop}+\epsilon_j$ and ${\rm Cov}\,\epsilon_j=C$: $\sum_je_je_j^\top=\sum_j\epsilon_j\epsilon_j^\top-J\bar\epsilon\bar\epsilon^\top$, with expectation $(J-1)C$. (2) $\mathbb E\tilde x\tilde x^\top=\tilde x_{\rm pop}\tilde x_{\rm pop}^\top+{\rm Cov}(x)$. (3) Write $V=\bar V+(V-\bar V)$ and expand $\tilde x=\tilde x_{\rm pop}+\delta$; the $\tilde x_{\rm pop}\tilde x_{\rm pop}^\top$ term of the second part has mean zero. ∎

### Theorem 4.13 (the coupled block gain) [exact for $\Phi_1$; truncation: order 1, $R$ dropped, kernel at θ, cross-entropy to order 2, one scalar gain per tensor]
Let the reading be $\nu=\tilde x+\xi$ with $\mathbb E\xi=0$ over the batch draw, $\Sigma={\rm Cov}\,\xi$; $c>0$, the gains $g\in\mathbb R^{n_T}$ and $\tilde G$ independent of ξ; $A=c\tilde G^+$, $\mathfrak D(g)={\rm blockdiag}(g_iI)$, $d(g)=-A(m^-+\mathfrak D(g)\nu)$, $d_0=d(0)$, $x\in{\rm range}(G)$.
1. **Realised state** ($x$, $m^-$ fixed; $S=\tilde x\tilde x^\top+\Sigma$). $\mathbb E_\xi[\Phi_1(d(g))-\Phi_1(d_{\rm GN})]=K_0-\mathcal D(g)$, $K_0$ free of $g$, and $\mathcal D(g)=\Phi_1(d_0)-\mathbb E_\xi\Phi_1(d(g))=c\,g^\top r-\tfrac12c^2g^\top Mg$, with
$$M_{ij}={\rm tr}(\tilde G_i^+G_{ij}\tilde G_j^+S_{ji}),\qquad r_i=(\tilde G^+\tilde x)_i\cdot(x+Gd_0)_i=n_i+h_i,$$
$n_i=(\tilde G^+\tilde x)_i\cdot(\Pi\tilde x)_i$, $h_i=(\tilde G^+\tilde x)_i\cdot(\Pi m^--c\,G\tilde G^+m^-)_i$, $\Pi=GG^+$. $M$ is symmetric PSD; if it is positive definite, the unique maximiser is $g^\circ=M^{-1}r/c$.
2. **Averaged over the prior error** ($\mathbb E\tilde x=0$ given the past; $m^-,G,\tilde G,c$ predictable; $\mathbf P={\rm Cov}\,\tilde x$, $\mathbf S=\mathbf P+\boldsymbol\Sigma$, $\boldsymbol\Sigma=\mathbb E\Sigma$). $\mathbb E h=0$, so $\mathcal D$ has $n_i={\rm tr}(\tilde G_i^+(\Pi\mathbf P)_{ii})$ and $M_{ij}={\rm tr}(\tilde G_i^+G_{ij}\tilde G_j^+\mathbf S_{ji})$, and the maximiser is $M^{-1}n/c$. At $n_T=1$ it is Theorem 4.9(5)'s $g^*_{\tilde G}$; it is the block-gain form of Theorem 4.9(3) with the operator error kept in $n$.
3. At one realised state $M^{-1}n/c$ (with the realised $\tilde x\tilde x^\top$ for $\mathbf P$) is **not** the maximiser: $h\ne0$ in general.
4. The per-tensor sum $\mathcal D_{\rm sum}(g)=\sum_i(c\,r_ig_i-\tfrac12c^2M_{ii}g_i^2)$ is $\mathcal D$ with the off-diagonal blocks $M_{\rm off}$ dropped **[truncation: cross-tensor blocks]**; $\nabla\mathcal D_{\rm sum}(g^\circ)=c^2M_{\rm off}g^\circ$.

*Proof.* (1) $d(g)=d_0-A\mathfrak D\nu$, so $\mathbb E_\xi\Phi_1(d(g))=\Phi_1(d_0)-(x+Gd_0)^\top A\mathfrak D\tilde x+\tfrac12{\rm tr}(\mathfrak DAGA\mathfrak DS)$. The linear term is $c\,g^\top r$ and the quadratic $\tfrac12c^2g^\top Mg$; $K_0$ follows from Theorem 2.3. $x+Gd_0=\Pi x+Gd_0=\Pi\tilde x+\Pi m^--GAm^-$. $g^\top Mg=\mathbb E_\xi(\mathfrak D\nu)^\top\tilde G^+G\tilde G^+\mathfrak D\nu\ge0$. (2) $h_i$ is linear in $\tilde x$ with predictable coefficients. (3)–(4) Differentiate. ∎

### Proposition 4.14 (the gain-error decomposition) [exact for $\Phi_1$; symmetric $M$]
For the $\mathcal D$ of Theorem 4.13(1), any $g_X$ and any error δ: $\mathcal D(g_X)-\mathcal D(g_X+\delta)=-(c\,r-c^2Mg_X)^\top\delta+\tfrac12c^2\delta^\top M\delta$. With $M$ invertible and $g^\dagger=M^{-1}r/c$ it is $-c^2(g^\dagger-g_X)^\top M\delta+\tfrac12c^2\delta^\top M\delta$. So at this state's maximiser an error in the gain costs at second order only. At $g_X=M^{-1}n/c$ a first-order term $-c\,h^\top\delta$ remains; that gain has no first-order term only for the averaged $\mathcal D$ of Theorem 4.13(2). A pooled gain ($g_X=g_I{\bf 1}\ne g^\dagger$) keeps a first-order term.
*Proof.* Expand the quadratic, using $M=M^\top$; substitute $c\,r=c^2Mg^\dagger$. ∎

---

## 5. The value of a step, per flop

**Scope.** One step at one state. "Accuracy per flop over training" is not a theory object (BS §8); reading the per-step efficiency as such is **[model: stationary per-step decrease]**. The batch best step is a reference that is never computed in training (BS §0).

**Definition 5.1 (per-step efficiency).** For a step rule $\hat d=\hat d(\mathcal I)$ with matrix-product cost $c(\hat d)$, $\Delta(\hat d)=\mathbb E[J(\theta)-J(\theta+\hat d)]=\mathbb E[\bar J_{\mathcal I}(0)-\bar J_{\mathcal I}(\hat d)]$ (BS Theorem 9), and $\varepsilon(\hat d)=\Delta/c$, the expectation over the targets and $\mathcal I$ (BS Theorem 10.2's average), with $c$ in matrix-product flops (the FL1 convention, unit $F$). The problems: (P-ratio) maximise ε over step rules; (P-budget) maximise Δ subject to $c\le c_0$; both are one-step problems at θ. The reference: the batch best step $d_B$ maximises Δ over steps in $R$ with information $\mathcal I$ (BS Theorem 10.1–10.2). No per-flop statement exists for $d_B$: it is a theoretical object that can't ever be computed (BS §0). ε is defined only for computable rules.

**Setting for 5.2–5.5.** $x\in{\rm range}(G)$; an estimate $\hat g=\hat g(\mathcal I)$ with error $\eta=\hat g-x$; a symmetric PSD operator $\tilde P$; $\hat d=-\tilde P\hat g$; $M=\tilde PG\tilde P$; $D_1=\tfrac12x^\top G^+x$; $\Phi_1$ with $x$ in place of $\bar g$.

### Proposition 5.2 (with the exact operator, information separates) [exact for $\Phi_1$; any law; pointwise]
$-\Phi_1(-G^+\hat g)=\tfrac12x^\top G^+x-\tfrac12\eta^\top G^+\eta$. For squared error and $\hat g=\Psi^\top\hat E/n$: $-\Phi_1(-G^+\hat g)=\tfrac12\sum_{\lambda_k>0}[e_k^2-(\hat e_k-e_k)^2]$: every fitted mode's estimation error costs the same, whatever its eigenvalue; the eigenvalue enters only through the operator. A mode adds to the decrease exactly when its estimate's squared error is below its true error energy. Modes with $\lambda_k=0$ are not moved (BS Theorem 5.6, Theorem 6.1 at order 1). For any other $\hat g$, $\hat e_k:=v_k^\top(\Psi\text{-preimage of }\hat g)$ is defined on ${\rm range}(\Psi^\top)$ only. For cross-entropy the per-mode form is not proved; the weight-space form holds with cross-entropy's order-2 $G$.
*Proof.* $x^\top A\hat g-\tfrac12\hat g^\top A\hat g=\tfrac12x^\top Ax-\tfrac12\eta^\top A\eta$ for symmetric $A$; $x^\top G^+x=\sum e_k^2$ (Theorem 2.1). ∎

### Proposition 5.3 (information, operator, interaction) [exact for $\Phi_1$; pointwise]
$-\Phi_1(-\tilde P\hat g)=D_1-I-O-X$, with $I=\tfrac12\eta^\top M\eta$, $O=\tfrac12x^\top(\tilde P-G^+)G(\tilde P-G^+)x$, $X=\eta^\top\tilde PG(\tilde P-G^+)x$.
- $\mathbb EX=0$ when $\mathbb E[\eta\mid x,\tilde P]=0$: the operator (and any scale) is predictable and the reading conditionally unbiased (a fresh batch read at weights fixed before the batch, with $\tilde P$ fixed before it; BS Theorem 11, Lemma 3.4). If $\tilde P$ or the scale is read on the same batch, $\mathbb EX\ne0$. It is not zero for a memory estimate whose error is correlated with $x$ (a biased prior, Lemma 3.5(3); H_aff not shown); then $X$ is a measured quantity.
- The information term is in the step's own metric $M$ (with a predictable scale $s$: $s^2M$), and the operator term is at the true $x$, so no information enters $O$.
- With $\tilde P=G^+$: $O=X=0$ and $I=\tfrac12\eta^\top G^+\eta$ (Proposition 5.2).
- With a scalar scale $s$ along $u=-\tilde P\hat g$, the best $s$ for $\Phi_1$ is Theorem 2.4's $\eta^*$ and the kept fraction is $\cos^2_G(u,d_{\rm GN})$ (Theorem 2.5); this proposition is the $s=1$ case.
*Proof.* $\hat d-d_{\rm GN}=-\tilde P\eta-(\tilde P-G^+)x$ in Theorem 2.3; expand. ∎

### Proposition 5.4 (the law-free value of information) [exact for $\Phi_1$, $\tilde P=G^+$, squared error, $\mathbb E|E|^2<\infty$]
With $\bar e_k=\mathbb E[e_k\mid\mathcal I]$, $\mathbb E[-\Phi_1]=\tfrac12\sum_{\lambda_k>0}(\mathbb Ee_k^2-\mathbb E\,{\rm Var}(e_k\mid\mathcal I))$, and for any other estimate $\mathbb E(\hat e_k-e_k)^2=\mathbb E(\hat e_k-\bar e_k)^2+\mathbb E\,{\rm Var}(e_k\mid\mathcal I)$. So the information part of a step's shortfall is half the total mean-square error, over fitted kernel modes, of its estimate of the mode errors, minimised by the conditional mean. This is BS Theorem 10 restated at order 1 with the loss of every estimate written as one number; no distributional form enters. Under BS Theorem 12's full hypothesis ($\mathbb E[e_k\mid\mathcal I]$ depends on $\mathcal I$ only through $\hat e_k$ and is affine in it), $\mathbb E\,{\rm Var}(e_k\mid\mathcal I)=\sigma_k^2\varsigma_k^2/(\sigma_k^2+\varsigma_k^2)$ (Theorem 13's degree-1 truncation otherwise).
*Proof.* Proposition 5.2 and total variance; the cross term $\mathbb E[(\hat e-\bar e)(\bar e-e)]=0$ because $\hat e-\bar e$ is $\mathcal I$-measurable and $\mathbb E[\bar e-e\mid\mathcal I]=0$. ∎

### Proposition 5.5 (where the shortfall sits)
1. [exact; $\hat d\in R$; $d_B$ exists for each $\mathcal I$ and is a measurable choice] $\mathbb EJ(\theta+\hat d)-\mathbb EJ^*=[\mathbb EJ(\theta+\hat d)-\mathbb EJ(\theta+d_B)]+[\mathbb EJ(\theta+d_B)-\mathbb EJ^*]$, both brackets $\ge0$ (BS Theorem 10.2; $J(\theta+d_B)\ge J^*$). The second is what no rule seeing only $\mathcal I$ can remove.
2. [exact identity, pointwise] For $\hat d=-s\tilde P\hat g$ with $\tilde P$, $s$ predictable, $d_{\rm op}(s)=-s\tilde Px$, $d^*$ the full-data best step, and writing $J(d)$ for $J(\theta+d)$:
$J(\hat d)-J^*=[J(\hat d)-J(d_{\rm op})]+[J(d_{\rm op})-J(d_{\rm GN})]+[J(d_{\rm GN})-J(d_{(1)})]+[J(d_{(1)})-J(d_{(k)})]+[J(d_{(k)})-J^*]$: information, operator and scale, region at order 1, order, order-$k$ to best (the last $\ge0$). Off $R$, $J$ is the network's own objective (BS §5). At order 1 ($J\to\Phi_1$, $R$ dropped) and $\mathbb E[\eta\mid x,\tilde P,s]=0$, the expectation of the information term is $\tfrac12s^2\mathbb E\eta^\top M\eta$, and the operator term at $s=1$ is Proposition 5.3's $O$; pointwise the information term is $\tfrac12s^2\eta^\top M\eta+s\eta^\top\tilde P(sG\tilde P-I)x$, whose second term at $s=1$ is $X$. Here $d_{(k)}$ is the full-data order-$k$ minimiser on the closure of $R$ (the limit of a minimising sequence where the infimum is not attained), and $d^*$ is BS Theorem 10.4's case ($J^*$ used as a limit when not attained). Region and order are separated; it is an identity, not a bound. It uses full information in every term except the first, so it is computable only by the theory or on the bench's stand-in set, never in training (BS §0).
*Proof.* Add and subtract; at order 1 expand $\Phi_1(-s\tilde P\hat g)-\Phi_1(-s\tilde Px)$ and use $\tilde PGG^+x=\tilde Px$. ∎

### Lemma 5.6 (the decrease against the amount of data) [exact under H_aff per mode, for $\Phi_1$, exact operator; squared error]
Before the batch, mode error $e_k$ has mean $m_k$ and variance $\sigma_k^2=S_k$ (the transported prior); $b$ base batches give a reading with noise variance $\varsigma_k^2/b$ **[truncation: $n\to\infty$, sampling with replacement; Theorem 11's exact factor $c_B=(n-|B|)/(|B|(n-1))$, parameter $|B|/n$]**; $r_k=\varsigma_k^2/\sigma_k^2$; $A=\sum m_k^2$. Then $\Delta_1(b)=\tfrac12\sum_k[m_k^2+S_kb/(b+r_k)]$. Without H_aff, $\Delta_1(b)=\tfrac12\sum(m_k^2+S_k-\mathbb E\,{\rm Var}(e_k\mid\mathcal I_t))$ still holds [exact, law-free]; only the closed form of the posterior variance needs H_aff, and BS Theorem 13 gives it as the limit of the degree-$m$ projections. ($b$ real; $|B|=32b$ sequences on the bench; cost $3F$ per base batch for forward and backward. $\sigma_k^2$ includes everything the memory does not know. With an inexact $\tilde P$ the information weight is $M$ in place of $G^+$ and $X$ is added.) Proposition 5.10's single-direction curve $C/(1+r/K)$ is the one-mode, $A=0$ case with $K=b$.
*Proof.* $\mathbb Ee_k^2=m_k^2+S_k$; under H_aff the posterior variance is $S_kr_k/(b+r_k)$; Proposition 5.4. ∎

### Theorem 5.7 (the per-flop amount of data per step) [exact for $\varepsilon(b)=\Delta_1(b)/(3F(b+c_0))$ under H_aff]
($c_0$: the per-step cost not scaling with $b$, in units of one base batch's forward and backward.)
1. ε is quasi-concave on $b>0$: any local maximiser is global.
2. Homogeneous modes ($r_k=r$), $A=0$: $b^*=\sqrt{rc_0}$.
3. In general $b^*$ solves $(b+c_0)\sum_kS_kr_k/(b+r_k)^2=A+\sum_kS_kb/(b+r_k)$.
4. If $A\ge c_0\sum_kS_k/r_k$ ($=c_0\sum_k\sigma_k^4/\varsigma_k^2$), ε decreases from $b\to0^+$: the per-flop optimum is the smallest batch the hardware allows, and the memory carries the step.
*Proof.* (1) Concave increasing numerator over an affine positive denominator has convex superlevel sets. (2) $\log\varepsilon=\log b-\log(b+r)-\log(b+c_0)+$const. (3) $d\varepsilon/db=0$. (4) $d\varepsilon/db$ at $0^+$ has the sign of $c_0\sum_kS_k/r_k-A$. ∎
- **Meaning.** Per flop, the batch should grow only as the square root of (noise-to-prior ratio × fixed per-step cost). An expensive operator or scale step (large $c_0$) argues for more data per step; a good memory (small $S$, large $A$) argues for less. The two directions, memory and operator, are coupled through $c_0$.
- **Precision needed.** $b^*$ depends on $r$ and $c_0$ through their geometric mean, so a factor-2 error in $r$ moves $b^*$ by $\sqrt2$ and ε by less: for homogeneous modes $\varepsilon(\sqrt2b^*)/\varepsilon(b^*)=\sqrt2(b^*+r)(b^*+c_0)/((\sqrt2b^*+r)(\sqrt2b^*+c_0))$, which is $4\sqrt2/(1+\sqrt2)^2\approx0.971$ at $r=c_0$. So $r$ needs only factor-2 precision for this decision.

**Proposition 5.8 (the value of memory) [exact under H_aff, one step].** At fixed $m_k^2+S_k$, the lost part of mode $k$ is $\tfrac12S_k\varsigma_k^2/(bS_k+\varsigma_k^2)$, with $\partial_{S_k}=\varsigma_k^4/(bS_k+\varsigma_k^2)^2>0$: every reduction of the prior variance raises $\Delta_1$ at fixed $b$. Memory updates are elementwise (no matrix-product flops, not counted under FL1); their price is state memory (the network is assumed massive). So, per flop, every reduction of prior variance that costs no matrix products is taken; the limit is state memory and the drift $q$ (Theorem 3.6: the prior variance at the next step is the posterior plus $q$). Under **[model: stationary drift]**, perfect memory with $q=0$ drives $S_k$ to 0 like $1/t$, and with $q>0$ it levels off at $(q+\sqrt{q^2+4q\varsigma^2/b})/2$ (Theorem 3.6 with $\varsigma^2/b$); these are statements about the scalar filter's recursion, not about training.

**Proposition 5.8a (what memory can afford, and its exact price) [exact, second moments, predictable gain; Theorem 4.9].** Kernel modes are not available at scale (an $N\times N$ object). In weight space, with the information weight $W=G^+$ (exact operator) or $W=M$ (operator $\tilde P$), and a predictable gain:
- per-direction gains (one per weight-basis direction): 2 extra weight-sized state vectors (the averaged $\nu^2$ and $\hat\varsigma^2$, Theorem 4.4), plus the transported prior's state if transport is used (Theorem 3.2) [count]; the price is state memory per parameter;
- one gain per tensor (pooled): $O(1)$ state per tensor; its excess over the best matrix gain $K=\mathbf P\mathbf S^{-1}$ ($\mathbf S$ invertible; otherwise $K$ acts on ${\rm range}(\mathbf S)$) is exactly ${\rm tr}[W(gI-K)\mathbf S(gI-K)^\top]$ (Theorem 4.9(2)) at $g=g^*_W$ (Theorem 4.9(1); for the design's operator, 4.9(5)).
So the memory-per-parameter against information trade is an exact second-moment formula; which side wins at a state is a measurement of the heterogeneity of χ under $W$ (Theorem 4.9(6)). The weighting $W$ is a labelled design choice (owner).

**Proposition 5.8b (the price of the noise reading) [exact for the estimator; the cost is a fact, not theory].** The gain needs $\hat\varsigma^2$, from the spread of per-sequence gradients (Lemma 3.4(1), $f=|B|-1$) or from two halves (Lemma 3.4(2), $f=1$). At χ ≈ 0 the estimator's sd at horizon $T$ is $\sqrt{2(1+1/f)/T}$ for any law with a finite 4th moment (Theorem 4.4(2)), so $f=1$ doubles the variance of the gain against $f=31$ [exact at first order in $T^{-1/2}$]. The per-sequence pass costs a full extra pass per step on separate sequences (a measured cost, knowledge FL1); halves cost one extra buffer. The theory states this flop trade but does not price it at other scales: **[open]** the per-sequence gradient cost at LLM scale.

**Cross-entropy.** Proposition 5.2 holds in weight space with cross-entropy's order-2 $G$; Lemma 5.6's mode form does not (BS §8). In weight space $\mathbb E\eta^\top G^+\eta={\rm tr}(G^+{\rm Cov}(x\mid\mathcal I))$ for the posterior mean, law-free; its closed form in $b$ needs an affine model in weight space **[truncation: BS Theorem 13 at $m=1$]**, so Theorem 5.7 holds for cross-entropy only under that truncation.

### Theorem 5.9 (the best linear rule) [exact for $\mathbb E\Phi_1$; finite second moments; any law]
Over $d=-\tilde P\hat g$ with $\tilde P$ predictable (any matrix; scale absorbed), $\mathbb E[\Phi_1(d)-\Phi_1(d_{\rm GN})]$ is minimised by $\tilde P^*=G^+K$, $K=\mathbb E[x\hat g^\top](\mathbb E[\hat g\hat g^\top])^+$ (uncentred), unique on ${\rm range}(G)$.
*Proof.* With $R=G^{1/2}$: $\tfrac12\mathbb E|R\tilde P\hat g-RG^+x|^2$ is least squares in $Q=R\tilde P$; normal equations $Q\,\mathbb E\hat g\hat g^\top=RG^+\mathbb Ex\hat g^\top$; $Q$ determines $\tilde P$ on ${\rm range}(G)$; any map into null$(G)$ may be added, and least norm drops it (BS Theorem 5.6). ∎
If the uncentred second moments of $x$ and η are diagonal in $G$'s eigenbasis and $\mathbb Ex_k\eta_k=0$, $p_k=\tilde\chi_k/\lambda_k$ with $\tilde\chi_k=\mathbb Ex_k^2/(\mathbb Ex_k^2+\mathbb E\eta_k^2)$ **[truncation: diagonal second moments]**; it equals Theorem 12's ratio only when the prior mean of $x_k$ is 0 (with a known prior mean the better rule is affine, outside this class). So there is no damping in the operator: the shrinkage that keeps small-λ directions from amplifying noise is a moment ratio of the information, not an operator constant (BS §0). It is a computed ratio, not a tuned trust level. A design that uses a per-direction weight of this kind is a labelled design choice under the owner's answer (1) on per-direction weighting; a per-kernel-mode reading on cross-entropy is not claimed.

### Proposition 5.10 (the value of a predictable operator under noise) [exact for $\mathbb E\Phi_1$; $\tilde P$ symmetric; $\tilde P$, $s$ predictable; finite second moments]
For $d=-s\tilde P\hat g$: $\mathbb E[-\Phi_1(d)]=s\,\mathbb E[x^\top\tilde P\hat g]-\tfrac12s^2\mathbb E[\hat g^\top M\hat g]$, maximised at $s^*=\mathbb E[x^\top\tilde P\hat g]/\mathbb E[\hat g^\top M\hat g]$ with value
$$\Delta^*(\tilde P)=\tfrac12(\mathbb Ex^\top\tilde P\hat g)^2/\mathbb E\hat g^\top M\hat g .$$
- If $\mathbb E[\eta\mid x,\tilde P]=0$: numerator $\mathbb Ex^\top\tilde Px$, denominator $\mathbb Ex^\top Mx+\mathbb E\eta^\top M\eta$. At η = 0, $\Delta^*=D_1\cos^2_G(-\tilde Px,d_{\rm GN})$ (Theorem 2.5).
- **K independent readings.** With $x$ fixed and the mean of $K$ fresh batch readings (${\rm Cov}\,\eta=\Sigma/K$): $\Delta^*=C/(1+r/K)$ exactly, $C=(x^\top\tilde Px)^2/(2x^\top Mx)$, $r={\rm tr}(M\Sigma)/(x^\top Mx)$, the noise-to-signal ratio of one batch in the step's own metric $M$. No isotropy of the noise is needed. (At the oracle scale, which is not predictable, the ratio of expectations is $C(1+s'/K)/(1+r/K)$ with $s'=x^\top\tilde P\Sigma\tilde Px/(x^\top\tilde Px)^2$ [truncation: ratio of expectations in place of the expectation of the ratio]; $C/(1+r/K)$ is its case $s'\ll K$.) $r$ is a $W$-weighted quantity with $W=M$, to be read in the step's own metric. It differs from the noise share of the innovation $R_W={\rm tr}(W\Sigma)/{\rm tr}(W\mathbf S)$: if $\Sigma\propto\mathbf S$, $R_W$ is the same for every $W$ [exact], but that says nothing about $r$, which compares the noise with the signal $xx^\top$. Saved data reject $\Sigma\propto\mathbf S$ ($R_W$ differs between $W=I$ and $W=\tilde G^+$ on MSE, and the per-tensor ratio varies 3–18 on CE; knowledge, preliminary), so $r$ is read in the step's own metric; $s'$ against $r$ is unmeasured **[open]**. A finite reference set of $|D|$ sequences is the case $K=|D|/|B|$, so a horizon defined against it scales with $|D|$; the horizon against the full-data limit is set by $r$.
- **Where it breaks.** (i) $\mathbb E\hat g^\top M\hat g\to0$ ($u$ in or near null$(G)$; for cross-entropy $\Psi u\ne0$ does not give $u^\top Gu>0$, Theorem 2.5's hypothesis): $s^*$ and $\Delta^*$ are undefined or unstable, and a decision may not be read there. (ii) $\Delta^*$ is for a **predictable** $s$; a scale read on the same batch is not $s^*$ and its value is not $\Delta^*$ (Lemma 4.1(2) against Theorem 4.2). (iii) The moments are conditional on $\mathcal I_{t-1}$ at one state; a plug-in from a window drifting over steps is **[truncation: constant moments over the window]** (Theorem 4.4).
*Proof.* $\Phi_1(d)=x^\top d+\tfrac12d^\top Gd$; substitute; a quadratic in $s$ with positive leading coefficient when $\mathbb E\hat g^\top M\hat g>0$. η = 0: $x^\top\tilde PGG^+x=x^\top\tilde Px$ since $GG^+x=x$, and $(x^\top\tilde Px)^2/(x^\top Mx\cdot x^\top G^+x)=\cos^2_G$. K readings: substitute the moments. ∎

DONE: correct THEORY.md Proposition 5.10 (K readings): C/(1+r/K) at the oracle scale needs s' ≪ K, not s' ≪ r | bs_optimizer/theory/inbox/2026-12-14_0428_propose-next_theory.md:19

**Corollary of Proposition 5.10 (the line scale of batch steps against that of their mean direction) [exact for $\Phi_1$; finite batch set; truncation: order 1, $R$ dropped, kernel at θ].** Batch steps $d_b=-s\tilde Pm_b$, $b=1..B$, with the same $m_b$ at every scale $s$. Let $u=-\frac1B\sum_b\tilde Pm_b$, $w_b=-\tilde Pm_b-u$, $L=-x^\top u>0$, $u^\top Gu>0$, and $V=\frac1B\sum_bw_b^\top Gw_b/u^\top Gu$ (the spread of the batch steps about the mean step, in the $G$ metric). The symbols $L$, $V$, $Q$ are local to this corollary.
1. $\frac1B\sum_b\Phi_1(d_b)=-sL+\tfrac12s^2Q$, $Q=u^\top Gu\,(1+V)$.
2. The line scale of $u$ is $c_u=L/u^\top Gu$ (Theorem 2.4). The line scale of the batch steps is $s_b=L/Q=c_u/(1+V)\le c_u$.
3. For two scales $c,c'$: mean $\Phi_1$ at $c'$ minus mean $\Phi_1$ at $c$ equals $L(c'-c)\big[(c+c')/(2s_b)-1\big]$.
4. With $c'=c_u=rc$, $c>0$, $r>1$: stepping at $c_u$ gives a smaller mean decrease than stepping at $c$ iff $V>(r-1)/(r+1)$. The step at $c_u$ raises the mean $\Phi_1$ above no step iff $V>1$.

*Proof.* Expand the quadratic at $d_b=s(u+w_b)$: the cross term $s^2u^\top G\frac1B\sum_bw_b$ vanishes because $\frac1B\sum_bw_b=0$, and $x^\top\frac1B\sum_bd_b=-sL$. Items 2 and 3: minimise over $s$, and factor the difference $-L(c'-c)+\tfrac12Q(c'^2-c^2)$. Item 4: the bracket of item 3 is positive iff $(1+r)(1+V)>2r$; against no step set $c=0$. ∎

- For symmetric $\tilde P$, $s_b$ is Proposition 5.10's $s^*$ under the uniform measure over the $B$ batches. The target of a noisy step's scale is $s^*$.
- **A comparison of gains or memories states the scale at which each arm is stepped.**
- $c_u$ and $s_b$ read on a set $D$ use $x$: they are oracle readings, not a design's estimator. For a predictable estimate of $s^*$ see Proposition 5.12a (order 1, one state repeated; its drift and noise sizes are **[open]**).
- Task D4.u1 (signed derivation `theory/inbox/D4.u1.md`, md5 889dc536). Its measured readings of this split are the knowledge fact DF64 (preliminary; no number is taken here).
- Task RUN.u2 (signed derivation `theory/inbox/RUN.u2.md`, md5 c757939e; audits active, closed, knowledge PASS; no run). Setting of the corollary with batch steps $\eta_bu$ along one fixed direction, and the real-loss line curve on the scoring set taken as $\Delta(\eta)=a\eta-\tfrac12h\eta^2$, $h>0$, $a>0$ **[shape: quadratic on the applied range]**, $\eta^\dagger=a/h$ (an oracle reference); $m={\rm mean}_b\eta_b$, $V={\rm var}_b\eta_b/m^2$ (divisor $B$), $r=m/\eta^\dagger>0$. [exact under the shape] The best common multiplier on the $\eta_b$ is $c^*=(\eta^\dagger/m)/(1+V)$. With $m_k$ the mean over batches of each batch's own order-$k$ line scale, $k$ a parameter **[truncation: series order $k$]**, $c^*=(m_k/m)\cdot(\eta^\dagger/m_k)\cdot1/(1+V)$: truncation, batch mean, batch scatter. The unmultiplied scales lose the fraction $1-{\rm mean}_b\Delta(\eta_b)/\Delta(\eta^\dagger)=(1-r)^2+r^2V$ (mean offset, scatter), of which one multiplier recovers $(1-1/c^*)^2/(1+V)$, leaving $V/(1+V)$; so $c^*$ near 1 does not show that the scales are good. The readings (MSE, pooled-gain direction) are knowledge's; no number is taken here. They were read without DF74's revive condition being met; which computable scale estimator loses less, and the content of the batch-mean factor, stay **[open]** under that condition.
- Task D4MSE.u1 (signed derivation `theory/inbox/D4MSE.u1.md`, md5 a15de034; audits active, closed, knowledge PASS; decided from saved output, no run, no code). [exact for $\Phi_1$] Against no step, the mean $\Phi_1$ of the batch steps at a scale $c$ rises iff $c>2s_b$, that is $(c/c_u)(1+V)>2$: line over-length of the mean direction and batch spread multiply. On squared error the rise of the pooled-gain steps at SOAP's $c$ (DF80) is of this kind, so it is a matter of step length and does not count against the pooled gain target in the next derived memory-gain design; a design reads its scale per step, takes no SOAP rate and stops at the edge of $R$. Which target wins at its own scale stays with task D4MSE.m1. Where the steps are cap-set or outside $r_{lin}$ ("left R or unclassified") this is a property of $\Phi_1$ only **[truncation: $R$ dropped]**. The readings are preliminary and in knowledge; no number is taken here. **[open]**: the line optimum of the mean direction in units of SOAP's rate (Proposition 5.12b; revive: a design carries its scale across steps or multiplies its per-step scale by a schedule factor or per-optimizer constant); why $V$ takes its values (revive: a design needs $V$ predicted without reading it).

**Proposition 5.11 (marginal test) [exact for the per-step ratio].** A change adding δΔ at cost change δc ($c$, $c+\delta c>0$) raises ε = Δ/c iff $c\,\delta\Delta>\Delta\,\delta c$; for an extra cost $\delta c>0$ this is $\delta\Delta/\delta c>\Delta/c$ (for $\delta c<0$ the ratio inequality reverses).
*Proof.* $(\Delta+\delta\Delta)/(c+\delta c)>\Delta/c\iff c\,\delta\Delta>\Delta\,\delta c$, multiplying by $c(c+\delta c)>0$. ∎
- **For an operator change, δΔ is the noisy value:** $\Delta^*(\tilde P_2)-\Delta^*(\tilde P_1)$ at each one's own predictable scale (Proposition 5.10), or at $s=1$ by Proposition 5.3, $-\delta O-\delta I-\delta X$. **Not** $D_1\delta\cos^2_G$ (full information), which over- or under-states it by the change in the noise terms.
- **Scope.** Exact for one change against the current design. A sequence of such changes is not shown to reach the maximum of ε, since pieces interact ($M$, $X$ and $c_0$ change with each) **[open]**.

**Proposition 5.11a (cost classes) [count, FL1 convention; per weight matrix $a\times b$, $N_t$ tokens per batch; a forward costs $\approx2abN_t$ in that layer].** Rows: a structure class for the operator. Columns: its matrix-product flops per step (per layer); the ratio to that layer's forward; the extra state it keeps.

| piece | matrix-product flops per step (per layer) | ratio to the layer's forward | extra state |
|---|---|---|---|
| diagonal in a fixed basis | 0 | 0 | +1 per parameter |
| diagonal in a rotated Kronecker basis (rotate in, rotate out) | $2\times2ab(a+b)=4ab(a+b)$ | $2(a+b)/N_t$ | $a^2+b^2$, +1 per parameter |
| Kronecker factor statistics (two Grams per step) | $2ab(a+b)$ | $(a+b)/N_t$ | $a^2+b^2$ |
| factor eigendecomposition, refreshed every $\rho_f$ steps | $c_{\rm eig}(a^3+b^3)/\rho_f$ (not a matrix product; $c_{\rm eig}$ an implementation constant) | $c_{\rm eig}(a^3+b^3)/(2abN_t\rho_f)$ | — |
| sampled-output backward (Lemma 2.10) | $\approx2F$ per estimate (whole network) | 2/3 of a training pass | — |
| CG on the batch | $\approx4F$ per iteration (tangent $\approx2F$, backward $\approx2F$, the primal forward computed once and reused across iterations); iterations grow with the condition number | unbounded | 2–3 vectors |

- At $a=b=d$ the rotated-basis row is $4d/N_t$ of the layer's forward. The decrease side ($\Delta^*$ per class) is not given by the theory **[open, measured at states]**.
- Published SOAP, Muon and Adam are points on this table, measured as references; no class is chosen because a published optimizer uses it.
- Block-diagonal operators: §2.9.

### 5.11b The cost of a step by component (DERIV stage S1) [count; FL1 convention]

Source: `theory/inbox/2026-12-14_0013_propose-next_theory.md`, section "S1 cost model". Checked by a theory fork that did not write it (contract DERIV rev 1.10 L37): `theory/inbox/2026-12-14_0029_propose-next_theory.md`, section "S1 check" (CPU recount; the script that reproduces the [count, run] marks is its "Count script"). No GPU, no training run.

**Units, symbols, marks.** The symbols $r$, $R$, $E$, $k$, $L$ in this subsection are count symbols, local to it.
- **Counted:** matrix products only (FL1). Elementwise work, inner products and factorisations (eigh, QR) are not counted.
- **F** = one forward pass on the training batch of B sequences: $F=\sum_l2m_ln_lN+\sum_{\rm blocks}4NTD$, $N=BT$ tokens, $l$ over weight matrices $m_l\times n_l$ used in a product (embedding and position tables are not), single-head attention (heads of width D/h give the same count). Bench: F = 150994944 (`bench/bso.py` L53–54, `bench/yardstick_seq.py` L61–70). α = attention share = 1/12 on the bench.
- **Per 2-D tensor m×n:** $r=2mn(m+n)$ = one basis rotation (two products). $R=\sum r$, $E=\sum(m^3+n^3)$, $Q_2=\sum(m^2+n^2)$. Bench: R = 36421632 = 0.2412 F; E = 64442368; Q2 = 332544; P = 82144 parameters (81408 in 2-D tensors).
- $b_x$ = sequences a piece is read on; its cost scales as $b_x/B$. $k,K$ = iterations or series order; L = refresh interval; rk = low rank (the contract's r).
- **[count]** exact as a count. **[count, run]** also reproduced on CPU with `torch.utils.flop_counter.FlopCounterMode` (bench model, seed 5). **[model]** cost amortised over L steps.
- **Memory** = state carried across steps, in units of P (weight-sized vectors). Transient buffers are listed apart; activation memory is not per-parameter and is not listed.

**Step-cost table** (flops in F; multiply $b_x/B$ where stated).

| # | component | matrix-product flops | state per parameter | transient | mark |
|---|---|---|---|---|---|
| 1 | gradient on the training batch | 3 F | 0 | 1 | [count, run] |
| 1b | sampled-output backward (unbiased diag G), every $g_e$ steps | 2 F per sampled cotangent / $g_e$ | 0 | 1 | [count]; [model] for $g_e>1$ (`oh1.py` L942) |
| 2 | Gauss–Newton product Gv at θ | 4 F b/B (tangent 2 F, backward 2 F); + F b/B once if that primal forward is not stored | 0 | 2 (v, Gv) | [count, run] |
| 2b | full product H̄v (with residual curvature) | 6 F b/B beyond a stored forward+backward (9 F including the gradient) | 0 | 2 | [count, run] |
| 3 | O4 scale, denominator $u^\top Gu$ | 3 F $b_u$/B (primal + tangent; `oh1.py` L1035) | 0 | 1 | [count, run] |
| 3b | O4 numerator, $-g\cdot u=-\langle\partial\ell/\partial z,dz\rangle$ [exact, chain rule] | on row 3's sequences: 0 extra (dz is row 3's jvp; `oh1.py` L1045), so 3 F $b_u$/B for both; on a separate set I: one jvp, 3 F $b_I$/B | 0 | 1 | [count, run] |
| 3c | O4 numerator, self ($\langle\hat x,u\rangle$; overshoots, D3) | 0 | 0 | 0 | [count] |
| 4 | O5 line model of order k | series_flops(k) b/B = F b/B [(1+2k)(1−α) + α(k+1)(k+2)/2] (`oh1.py` L165–167, `series.py` L22–33); k = 1: 3 F; 24: 72 F; 32: 106.33 F. Line minimisation: 0 | 0 | series, activations | [count, run] |
| 5 | rough R, root test on K terms, $b_R$ sequences | series_flops(K) $b_R$/B (includes the primal; F $b_R$/B less if it is stored); 0 extra when K ≤ the k of row 4 on the same sequences | 0 | series | [count, run] |
| 5b | rough R, linearised source rates | one jvp, 3 F $b_R$/B; 0 extra if it is row 3's jvp | 0 | 0 | [count]; validity is not S1's (F21) |
| 5c | $1/\hat m$ (LayerNorm sources) | no count | — | — | [open] |
| 6a | CG, k iterations on G | 4k F $b_G$/B (+ F $b_G$/B if the primal is not the gradient pass's); a warm start carried to a new step (new G) costs one more G-product, for the starting residual; + one product if the true residual is printed (diagnostic; `p7i2_cg.py` L26–79) | 0 (warm start +1) | 4 (d, r, q, Gq) | [count]; to tolerance: k read per state with its spread printed |
| 6b | K gradient steps on Φ₁ from 0 (Neumann; Theorem 2.2(5)) | 4(K−1) F $b_G$/B | 0 | 3 | [count] |
| 6c | Newton–Schulz, k iterations, matrix-free on G (Theorem 2.2(6), as its action on ḡ) | polynomial of degree $2^{k+1}-1$: $4(2^{k+1}-1)$ F $b_G$/B | 0 | 3 | [count]; the explicit P×P matrix is not computable |
| 6d | Newton–Schulz, k iterations on each Kronecker factor (a stand-in for G, not G) | $4k(m^3+n^3)$ per refresh, /L per step; application r per step | $m^2+n^2$ per tensor (inverses) | — | [count]; [model] for L |
| 7a | factor statistics, two Grams per source gradient | r per step | $m^2+n^2$ per tensor (factors) | — | [count, run] |
| 7b | rotations, published SOAP as executed | 4r per step (gradient in, direction out, momentum out and back in across the basis update) | momentum 1, second moment 1 | 1 | [count, run] (`soap.py` L157, L186, L274, L307) |
| 7c | basis refresh, every L steps | $6(m^3+n^3)$ (oᵀmo: 4; mo: 2; QR not a product) | $m^2+n^2$ per tensor (basis) | — | [count, run] (`soap.py` L373–417); [model] /L |
| 8 | $\hat\varsigma^2$ from per-sequence gradients on $b_\varsigma$ separate sequences | 3 F $b_\varsigma$/B (same products as a batched pass). On the gradient's own batch: 0 extra | 0 (pooled per tensor: scalars per step over the window) | $b_\varsigma$ as coded (`oh1.py` L960, vmap); 2 if streamed | [count] |
| 8b | per-direction noise reading | $b_\varsigma R$ per evaluation ($b_\varsigma$ = 32: 7.72 F), /x when read every x steps; nkap directions only: $2\,{\rm nkap}\,b_\varsigma(mn+n)$ per tensor (`oh1.py` L418, L422) | +2 if per-direction gain states are kept | 1 | [count] |
| 8c | two halves instead (Lemma 3.4(2)) | 0 passes; one more rotation r per tensor | 0 | 1 | [count] |
| 9a | transport, order 1, Gauss–Newton, full G | 4 F b/B (stored primal) | 1 (carried prior) | 2 | [count, run] (row 2) |
| 9b | transport, order 1, full H̄ | 6 F b/B (stored forward+backward) | 1 | 2 | [count, run] (row 2b) |
| 9c | transport, order j, full H̄ | F b/B [(1−α)(5j+1) + 3α((j+1)(j+2)/2 − 1)] beyond the stored forward+backward; j = 1 gives 6 F | 1 | series | [count] from the structure; j ≥ 2 not run |
| 9d | transport, diagonal stand-in in the rotated basis | 0 if d is stored in the current basis and the basis is unchanged; r per tensor on a refresh step; 2r as written without that storage | prior 1, d 1, λ 1 | 0 | [count]; stand-in; not checkable against code (no signed design) |
| 9e | transport by old weights on the new batch | 3 F (`oh1.py` L943–946) | +1 (old weights) | 1 | [count]; M3's gain formula does not hold as derived with it |
| 10 | low-rank / Lanczos, rank rk | 4 rk F b/B per refresh, /L | rk | — | [count]; no signed design |

Diagonal λ, moving averages, gains and the cap itself: 0 flops (elementwise); 1 P per stored diagonal.

- Row 3b as coded: `oh1.py`'s numerator and denominator share the jvp sequences. The DERIV contract's S2 requires the numerator's data to be independent of $\hat x$ and of $u$'s batch, not of the denominator's; sharing costs the first-order ratio bias of S3.
- Rows 2, 2b, 9c (a product C = AB, linear layers and attention alike): forward with tangent is 3 products per linear layer; the backward of the primal is 2; the Gauss–Newton product needs tangent (2 F) and one backward of the output cotangent H dz (2 F); the full product also needs the tangent of both backward products (4 F). At order j a linear layer has 2j+1 forward products, 2j+1 input-cotangent products and j+1 weight products; attention has (j+1)(j+2)/2 forward and twice that backward. Subtract the stored primal forward and backward.

**The published SOAP step, and the difference from FL1.**
- Per step: $3F+\sum[5r+6(m^3+n^3)/L]$: one Gram pair and four rotations, plus the refresh. Bench, L = 10: 3 + 1.206 + 0.256 = 4.462 F. Measured on the published `soap.py` (md5 d90c23e2…): 1.2060546875 F on steps without refresh (= 5R/F), and 6E more on refresh steps.
- FL1 gives 4.136 F (`bench/bso.py` L405–407 at L = 10): it counts the four rotations and $4(m^3+n^3)$ per refresh, leaving out the two Grams and counting 4 of the 6 cubic products. The difference is $R/F+2E/(LF)$ = 0.241 + 0.085 = 0.33 F (7.9 % of FL1). It adds the same R to every design that uses these factors. DESIGN §4's "about 3F plus its basis work": basis work = 1.46 F on the bench, as executed.
- An implementation that skips the two momentum rotations when the basis is unchanged would cost 3R + (2R + 6E)/L = 1.03 F of basis work (4.03 F total) [count; not run].
- State: momentum 1 P, second moment 1 P, factors and bases $2Q_2$. Per parameter of an m×n tensor: 2 + 2(m/n + n/m). Bench, whole network: 10.10 P (829376 numbers, checked against the optimizer's state).

**Shapes at LLM scale [truncation: dense layers; shapes as parameters].** A layer m×n with N tokens has forward $F_l=2mnN$ and $r/F_l=(m+n)/N$. Rotated-Kronecker step per layer: $F_l[3+5(m+n)/N+3(m^3+n^3)/(mnNL)]$ (the last term [model]). Attention adds 4NTD per block to F and no state. Rows 1–6, 8 and 9a–c are multiples of F and do not change with the shapes, except rows 8b and 8c, which scale with r as rows 6d, 7 and 9d do.

**Diagnostics, kept out of every step cost.** Pool root tests and the pool scale readout (`pool_check`), late-phase line readouts, chk1k, the per-direction χ̂ shadow (xchi) and κ_u, CG's true-residual product, shadow memories. One exception: where the pool series is the cap (OH1 v4 MSE, capset = pool), it is step cost (series_flops(32)·256/32, `oh1.py` L1012). Line-search arms of `oh1.py` add an elementwise term to their logged total (L1117); it is not an FL1 flop.

**Per-candidate step totals (DERIV S4, cost side)** [count: sums of the rows above]. Source: `theory/inbox/2026-12-14_0039_propose-next_theory.md`, sections "Totals" and "Totals check" (a theory fork that did not write the totals; corrections C1–C3 are applied here). CE, one step, units of F. These are counts, not decreases.

Symbols, local: S = the published SOAP step, 4.136 (FL1) or 4.462 (as executed); every candidate keeps SOAP's basis work, so totals below use S. $\beta_x=b_x/B$: $\beta_u$ for $u^\top Gu$ (the training batch, 1 in every arm as coded), $\beta_I$ for a separate set for the scale's independent numerator, $\beta_\varsigma$ for the per-sequence gradients of $\hat\varsigma^2$ (1 as coded). $c_R$ = the cap: a root test of order K on $b_R$ sequences, series_flops(K)·$\beta_R$ = 72.0 $\beta_R$ (K = 24) or 106.33 $\beta_R$ (K = 32), F $\beta_R$ less if the primal is stored. $g_e$ = interval of the sampled-output backward. $n=3\beta_I$; $X=n+c_R$.

| candidate | pieces | total | extra state per parameter |
|---|---|---|---|
| SOAP (reference) | published step, uncapped | S | 0 |
| D3 | SOAP's direction; $u^\top G_Bu$; independent numerator; cap (`bench/s5c_readout.py` L384–404) | S + 3$\beta_u$ + n + $c_R$ | 0 |
| D6-a | ppool gain, $\hat\varsigma^2$ per sequence; O4 scale; cap (`s5c_readout.py` L411–450) | S + 3$\beta_\varsigma$ + 3$\beta_u$ + n + $c_R$ | 0 |
| D6-b | D6-a + sampled backward (2/$g_e$) + rotating its two halves (0.482/$g_e$) + transport in the basis (`bench/d6_onestep.py`) | D6-a + 2.482/$g_e$ | +2 |
| D4-A1, **stand-in** | ppool gain at SOAP's own scale, no cap | S + 3$\beta_\varsigma$ | 0 |
| D4-A3, **stand-in** | D4-A1 + weights $\hat\lambda$ from the sampled backward + O4 scale + cap | S + 3$\beta_\varsigma$ + 2.482/$g_e$ + 3$\beta_u$ + n + $c_R$ | +1 |

- **D4 has no signed design cost.** Its arms read $\tilde x$ on a 1024-sequence set and A3 solves with cross-tensor Grams; those are oracle readings. The two D4 rows are a design form of the same gains (Proposition 4.7a, Theorem 4.9's plug-in), not signed. The coupled gain's own design cost is **[open]**.
- **The independent numerator.** The signed readout contract prices it at a 512-sequence gradient per step, $c_{\rm num}$ = 48 F ($\beta_I$ = 16, n = 48) for D3, D6-a and D6-b (`active/inbox/2026-12-01_1251_active-admin_S5COMMON-readout-rev1.4.md` L36, `bench/s5c_readout.py` L114), a stand-in for a design's fresh-sequence numerator. The signed per-candidate costs agree with the rows above after $c_{\rm num}$ is left out on both sides. A design with $\beta_I$ = 1 has n = 3, and n = 0 where per-sequence gradients are already read on a separate set (their mean is an independent $\bar g$: D6-a, D6-b, A3 at $\beta_I=\beta_\varsigma$).
- **Two-halves noise reading:** 0 products for one pooled gain per tensor, in place of 3$\beta_\varsigma$, at f = 1 (Proposition 5.8b).

**Pairs more than 15 % apart** (ratio of totals above 1.15; FL1; $\beta_u$ = 1; a common $c_R$ and n for both; $\beta_\varsigma=g_e$ = 1 in the last column):

| pair | condition | at $\beta_\varsigma=g_e=1$ |
|---|---|---|
| D3, D6-a | X < 20$\beta_\varsigma$ − S − 3 | X < 12.86 |
| D6-a, D6-b (also D6-a, A3) | X < 16.55/$g_e$ − S − 3 − 3$\beta_\varsigma$ | X < 6.41 (never for $g_e\ge2$) |
| D3, D6-b (also D3, A3) | X < 20$\beta_\varsigma$ + 16.55/$g_e$ − S − 3 | X < 29.41 |
| D4-A1, D3 | 3 + X − 3$\beta_\varsigma$ > 0.15 (S + 3$\beta_\varsigma$) | X > 1.07 |
| D4-A1, D6-a or D6-b or A3 | always at $\beta_\varsigma$ = 1 | always |
| D4-A3, D6-b | identical counts | never |

- **At the signed $c_{\rm num}$** (n = 48), D3, D6-a and D6-b are within 10 % of each other at any one common cap rule, including no cap: they tie on cost, and the contract's rule then decides by memory per parameter (D3 and D6-a add none, D6-b adds 2). With the caps as each contract codes them (D3 K = 32, D6 K = 24, $\beta_R$ = 1) the totals are 161.5, 130.1, 132.6: D3 reads 24 % and 22 % above the D6 arms, which is the cap's order, a parameter of the measurement protocol and not a property of the candidate. The candidates are compared at one cap rule.
- **The cap dominates every capped total.** With a whole-batch root test, D3, D6-a and D6-b cost about 31–40× SOAP at the signed $c_{\rm num}$, and about 20–30× at $\beta_I$ = 1. Proposition 6.2 buys the cap only where a cheaper certificate cannot show the step is inside; how often each arm needs it is **[open]**, so the expected $c_R$ is not a count.

**Effect on the provisional costs of DERIV stages 2–4** (`theory/inbox/merged/`).
- Unchanged: 3 F per base batch, 3 F for the per-sequence pass at $\beta_\varsigma$ = 1, the series 72.0 F and 106.3 F, 2 F per sampled backward, 4 F per CG iteration.
- The order-1 scale's 3 F covers numerator and denominator only when both are read on one set; an independent numerator beside a batch denominator costs 3$\beta_I$ F more.
- Theorem 5.7's $c_0$ for SOAP is (S − 3)/3 = 0.38 (FL1) or 0.49 (as executed). A piece read on the training batch itself scales with b: at per-step cost 3Fκb + C₀, Theorem 5.7 holds with $c_0$ = C₀/(3Fκ) [exact, same proof], κ = 1 for SOAP. The FL1-to-executed change moves SOAP's $b^*$ by 13 %, inside the factor-2 precision §5 asks of $b^*$.
- **One conclusion changes.** The earlier estimate that D3, D4 and D6 each cost 1.55–1.8× SOAP (so differ by at most 1.16×) does not hold: the totals run from 1.00× (A1 with two halves) and 1.73× (A1 per sequence) to tens of times SOAP for any candidate that pays a root test on the whole batch. That estimate left the cap out.

Cost alone picks no design except between candidates tied on decrease; the decrease side needs S5's paired decreases.

**Open.** $1/\hat m$ (row 5c) has no count. Per-sequence readings at LLM shapes: the flop count is row 8; the transient memory depends on the implementation ($b_\varsigma$·P as coded).

Code counted (md5): `bso.py` 6e264a04, `oh1.py` d627076d, `series.py` 3ee90f93, `yardstick_seq.py` 4e4526aa, `p7i2_cg.py` 5fc66628, `soap.py` d90c23e2.

OWED: reconcile DERIV stages 2–4 provisional costs with S1 and assemble the D3, D4, D6 per-candidate totals | DERIV | none

DONE: reconcile DERIV stages 2–4 provisional costs with S1 and assemble the D3, D4, D6 per-candidate totals | bs_optimizer/theory/inbox/2026-12-14_0039_propose-next_theory.md:101

**Setting for 5.12–5.13 (the scale along $u$ and the edge of $R$).** $u$ fixed by $\mathcal I$; $h(s)=\bar J(\theta+su)-\bar J(\theta)$ ($\bar J$ given $\mathcal I$; $u$ and $s$ are $\mathcal I$-measurable, so BS Theorem 9 applies). The cap is the edge of $R$, part of the target (§6). $\phi_k$: Theorem 2.6's order-$k$ line model **[truncation: order $k$, a parameter; squared error]**; its computable form uses batch coefficients $a_j$ ($j\ge2$ from the batch residual, no filter) **[batch estimate]**. $\hat\rho$: an estimate of $\rho(u)$, labelled, rough where $R$ is not the decision's object (factor 2; §6.2).

**Proposition 5.12 (the scale's target) [exact for $\mathbb E\Phi_1$, predictable $\tilde P$].** With full information and $\tilde P=G^+$, $\eta^*=1$ (Theorem 2.4): the scale is right at order 1, and only the region, order and order-$k$-to-best terms of Proposition 5.5 remain. Under noise the order-1 target for a predictable scale is $s^*$ of Proposition 5.10. If $\mathbb E[\eta\mid x,\tilde P]=0$ and $\mathbb Ex^\top\tilde Px>0$, $s^*=\mathbb Ex^\top\tilde Px/(\mathbb Ex^\top Mx+\mathbb E\eta^\top M\eta)$ is below the full-information ratio $\mathbb Ex^\top\tilde Px/\mathbb Ex^\top Mx$ (= 1 for $\tilde P=G^+$) whenever $\mathbb E\eta^\top M\eta>0$: shrinkage of the step, not a bias. A scale read on the step's own batch is a ratio of single readings: it is not a predictable estimate of $s^*$, and its value is not $\Delta^*$ (Lemma 4.1(2)'s excess $S(\hat s-s^*)^2$ holds only for a predictable scale). Neither the sign nor the size of its bias is derived for this estimator (Theorem 4.2 is about the clipped gain, a different estimator) **[open]**. A scale read on the next training batch breaks the setting (Lemma 3.5(1)).

**Proposition 5.12a (a scale read from past end slopes) [item 1 exact; items 2–3 order 1, one state repeated, ratio of means].** Source: `theory/inbox/2026-12-14_0250_propose-next_theory.md`, merge text of section "P12140254th-check" (a theory fork that did not write the derivation). The symbols $m$, $A$, $y$, $N$, $Q$, $\tau$, $r_u$ are local. $\theta_{j+1}=\theta_j+s_ju_j$, the segment inside $R$; $x_j$ the full-data gradient, $g_j$ the batch gradient; $B_{j+1}$ fresh (Theorem 3.3); $s_j$ fixed before $B_j$ is read. Readings: $m_j=g_{j+1}\cdot u_j$, $A_j=-g_j\cdot u_j$, $y_j=m_j+A_j$.
1. [exact, all orders] $\mathbb E[m_j\mid{\rm targets},\mathcal I_j]=x_{j+1}\cdot u_j=\frac d{ds}J(\theta_j+su_j)$ at $s=s_j$. So $\mathbb Em=0$ marks a stationary point of the expected line objective of the noisy step.
2. Over a block with one applied scale $s>0$, $s_{\rm new}=s\sum A_j/\sum y_j$ (used when both sums are positive) equals $s$ iff $\sum m_j=0$. **[truncation: order 1; ratio of means]** Take $u=-P(m^-+g(g_j-m^-))$ with $P\succeq0$, $g\ge0$ and $m^-$ fixed before the batch, $\Sigma={\rm Cov}\,g_j$, $N=\mathbb E[-x\cdot u]>0$, $Q=\mathbb E\,u^\top Gu>0$. Then $s^*=N/Q$ (Proposition 5.10), $\mathbb EA=N+\tau$ with $\tau=g\,{\rm tr}(P\Sigma)$, and with $r_u=\tau/N$
$$\frac1{s_{\rm new}}-\frac1{s^*}=\frac{r_u}{1+r_u}\Big(\frac1s-\frac1{s^*}\Big).$$
3. With independent halves $a$, $b$ of $B_j$ and $u_a$, $u_b$ each built from one half, $\hat N=-(g_a\cdot u_b+g_b\cdot u_a)/2$ has $\mathbb E\hat N=N$, and $s\sum\hat N/\sum(m_j+\hat N)=s^*$ in means **[truncation: $|B|/n$ without replacement]**. It costs one extra rotation per tensor (§5.11b row 8c).
- **Use.** Step $t$'s scale uses $m_j$ with $j\le t-2$ only. Count: inner products only; one weight-sized vector kept for one step if not already held.
- **Left out, each with its parameter:** drift of $s^*$ (lag about the block length $T$ times $1+r_u$; **[truncation: first order in the drift]**; size **[open]**); noise of the block sums, relative sd falling as $1/\sqrt T$ (size **[open]**); ratio-of-sums bias of order $1/T$; a cap computed from $u_j$ ($s_j$ then depends on $B_j$; applied scales that differ inside a block **[open]**); $u^\top Gu$ near zero (no estimate when $\sum y_j\le0$); a preconditioner that includes the current batch (item 1 stands; items 2–3 need $P$ fixed).
- **Not** the best step: one scale on a given direction; nothing about training or the final loss. Before a design uses it, the estimate is read at saved states against $s_b$.
- **That read: REQUESTED, not covered** (P12140254th-read). D4.m1's scaled arms use $s_b$ read on the set $D$ (oracle), and no contract or fact reads $m_j$ at stepped points. It is needed only when a memory-gain design has to choose its scale estimator; revive when D4.m1 is done, or with any earlier contract that makes that choice. No run is asked for now.

**Proposition 5.12b (the line scale of a scheduled step) [exact].** At a fixed network and optimizer state, let the published step be $\eta v$ with $v$ independent of the rate $\eta$ (weight decay 0; a method with several rates scales them together). Let $\eta_k=\eta_0\varphi_k$ be the rate used at step $k$ and $\eta^\dagger_k$ the line-optimal rate along $v$, under one line rule (same grid, cap and set). Then the line scale of the step taken is
$$s_{\rm line}(k)=\eta^\dagger_k/\eta_k=(\eta^\dagger_k/\eta_0)/\varphi_k.$$
So the step is short of its line optimum iff $\varphi_k<\eta^\dagger_k/\eta_0$ and passes it iff $\varphi_k>\eta^\dagger_k/\eta_0$: the sign compares the schedule's factor, an imposed number, with one number of the state and direction. It is not by itself a property of the direction.
*Proof.* The line objective along $\eta_kv$ is that along $v$ with the scale multiplied by $\eta_k$. ∎
- Task Tb.u5 (signed derivation `theory/inbox/Tb.u5.md`, md5 3351ba2c; audits active, closed, knowledge PASS). Decision: no measurement and no design change. A design reads its scale per step from the line optimum (Theorem 2.4) with no schedule factor. It opens again if a design contract multiplies its per-step scale by a schedule factor, or if a Tb run gives an $s_{\rm line}$ the identity cannot state (a capped or uncomputable line optimum on the whole step).
- Its readings (published SOAP against tuned Muon on CE; preliminary; reference points, no ranking) go to knowledge (`knowledge/inbox/2026-12-14_0348_theory_Tb.u5.md`). One derived reading is set here: at the states F20 and DF70 share, $\eta^\dagger/\eta_0=s\,\varphi$ with $\varphi_k=1-(k-1)/600$. SOAP (F20's $s_A$): $0.527\times0.75=0.395$ at $\theta_{150}$ and $1.894/6=0.316$ at $\theta_{500}$. Muon (DF70's $s_{\rm line}$): $0.3522\times0.75=0.264$ and $0.5287/6=0.088$. The ratio SOAP/Muon is $0.395/0.264=1.5$ and $0.316/0.088=3.6$. One seed each, different states and line rules.
- Not derived **[open]**: the level of $\eta^\dagger_k/\eta_0$ for either optimizer, why it differs between them, and why it falls over the run; why the tuned $\eta_0$ sits where it does (an end-loss choice, BS §8).
- Task Tb.u3 (signed closure `theory/inbox/Tb.u3.md`, md5 557486f9; audits active, closed, knowledge PASS): closed as a duplicate of Tb.u5. It asks the same question of the same saved output by the same identity, and adds no statement, number or revive trigger. Earlier prior work on the identity and on the SOAP reading: A5 contract v2 (`active/inbox/2026-11-29_1800_worker_A5-contract-v2.md`).
- Task Tb.u7 (signed derivation `theory/inbox/Tb.u7.md`, md5 c24b9e8b; audits active, closed, knowledge PASS): the squared-error side of the same comparison, by the same identity, from saved output; no run. Readings are preliminary, one seed each, reference points, no ranking; other trajectories and line rules, so not like for like. Published SOAP at rate 0.01 (not its tuned 0.015; `bso_diag/mse-soap-0.01.json`, md5 e73ed5be) at steps 145, 165: $\eta^\dagger/\eta_0=s_{\rm line}\varphi=1.39,\ 1.63$ against $\varphi=0.76,\ 0.73$, so the step is short of its line optimum; at 185, $0.78$ against $0.69$ ($s_{\rm line}=1.1$, near it); at 505, $0.15$ against $0.16$. Tuned Muon's whole step (DF71): $0.4808\times0.75=0.36$ at state 150, against $\varphi=0.75$, and $0.5014/6=0.084$ at state 500, against $1/6$: longer than its line optimum at both. So near step 150 the two schedule factors agree to within $0.03$ and the levels $\eta^\dagger/\eta_0$ differ by $1.39/0.36=3.9$ to $1.63/0.36=4.5$ (at SOAP's step 185, $0.78/0.36=2.2$). Dividing SOAP's levels by $1.5$ (to the tuned rate's units) gives $0.93,\ 1.08,\ 0.52$ at steps 145, 165, 185: arithmetic on the rate-0.01 run's states only, which does not give the sign for a run at $0.015$. SOAP's rows up to step 125 sit at the grid's top (caps, not line optima); that reading of F3 and its correction belong to task q1.r1.m1. Decision: no measurement and no design change. It opens again if a design contract multiplies its per-step scale by a schedule factor, or if a squared-error Tb run gives an $s_{\rm line}$ the identity cannot state. The level itself stays **[open]** (§9).
- Task Tb.u1.u1 (signed derivation `theory/inbox/Tb.u1.u1.md`, md5 b81b3b57; audits active, closed, knowledge PASS; no run, no code): the CE side of the same questions, for published SOAP at $\eta_0$ 0.025 (a reference point, no ranking). (1) The level $\eta^\dagger_k/\eta_0$ is not a one-step object ($\eta_0$ is chosen by end loss, BS §8), and (2) its SOAP–Muon difference is a ratio of two such levels on different trajectories and line rules: both stay **[open]**. (3) With $d_k$, $w_k=d_k/\varphi_k$ and $A_k$, $C_k$ as in the Tb.u1.u1.u1 bullet below, $\eta^\dagger_k/\eta_0=A_k/C_k$ **[truncation: order 2]**, with $A$, $C$ *fitted* from each row's chosen scale and decrease, not computed as $-g\cdot w$ and $w^\top Hw$. Post hoc reading of saved output (`bso_A5_line_r2`, `ce_s5.json`, `ce_s6.json`, `ce_s7.json`, md5 85436eb1, 0ab8f6ba, 32c2adc6; 3 seeds, preliminary; $R$ membership not checked). Band medians, seeds 5 / 6 / 7, from steps 105–195 to 405–495: level falls by 2.37 / 1.96 / 2.56, $A$ falls by 1.69 / 1.67 / 2.11, $C$ rises by 1.24 / 1.22 / 1.20, step length per unit of relative rate $|w|$ 1.66–1.71. Slope fall over curvature rise is 1.36 / 1.37 / 1.76, so **the fitted slope changes more than the fitted curvature at all three seeds, but by the stated factor 1.5 at one seed only**. Medians do not multiply, and the statement is about these two bands. Why the slope falls is not decided. Decision: no measurement and no design change (a design reads its scale at each state from that state's slope and curvature, Theorem 2.4). The answer to (1)–(3) for decisions and the trigger T1 are Tb.u5's; it also opens again if (T2) a design contract carries its scale across steps (Proposition 5.12a) and needs the cause of the drift.
- Task Tb.u1.u1.u1 (signed derivation `theory/inbox/Tb.u1.u1.u1.md`, md5 2e79d967; audits active, closed, knowledge PASS; no run, no code): what SOAP's fall of the level over steps is made of on squared error. With $d_k$ the step taken and $w_k=d_k/\varphi_k$, the line optimum along $w_k$ is $s=\eta^\dagger_k/\eta_0$ [exact]; with the line cut at order 2, $\eta^\dagger_k/\eta_0=A_k/C_k$, $A_k=-g\cdot w_k$, $C_k=w_k^\top Hw_k$ **[truncation: order 2]**. $A$ and $C$ are fitted from each row's line optimum $s$ and decrease $D$ ($A=2D/(s\varphi)$, $C=2D/(s\varphi)^2$). Post hoc reading of saved output (published SOAP, seed 5, one run per rate, rates 0.01 and 0.03, neither the tuned 0.015; `bso_diag` `mse-soap-0.01.json`, md5 e73ed5be, and `mse-soap-0.03.json`, md5 2e2e68ee; preliminary; a reference point, no ranking). Band medians, rows at the grid's top dropped. From the earlier band to the later, level falls by / $A$ falls by / $C$ rises by: rate 0.01, steps 145–185 to 405–485, 7.82 / 5.16 / 1.69; 205–285 to 405–485, 2.64 / 2.39 / 1.59; rate 0.03, 245–285 to 405–485, 2.25 / 1.61 / 1.26; 245–285 to 505–585, 5.06 / 2.45 / 1.91. Per unit length of the step, slope falls by / curvature rises by: 4.02 / 3.14, 2.35 / 1.73, 1.55 / 1.30, 2.55 / 1.75. So in these four comparisons both the slope falls and the curvature rises, and **neither is shown to carry the fall** at a factor 1.5 between their changes. That does not hold of every late band: at rate 0.01, 405–485 to 505–585, the level falls by 1.38 with $A$ nearly flat (falls by 1.04) and $C$ up 1.24. Decision: no measurement and no design change, since a design reads its scale at each state from that state's slope and curvature (Theorem 2.4), and the level in units of $\eta_0$ is not a one-step object. The ratio to Muon's level is Tb.u7's reading and no decision reads it. It opens again if (T1) a design contract multiplies its per-step scale by a schedule factor or a per-optimizer constant, or (T2) a design contract carries its scale across steps (Proposition 5.12a's estimator) and needs the cause of the drift on squared error. The level and the cause of the fall stay **[open]**.
- Task RUN.u3 (signed derivation `theory/inbox/RUN.u3.md`, md5 31239552; audits active, closed, knowledge PASS; decided from saved output, no run): where a tuned $\eta_0$ sits against the line optimum. $\eta^\dagger_k$ is a one-step quantity of one state and direction; $\eta_0$ was chosen as the rate with the lowest 600-step end loss of a sweep, each rate on its own states (F1c, MF3), and nothing here relates the two. [exact, by the identity above] A rate $c\,\eta_0$ under the same decay is at the line optimum at a run's state $k$ iff $c=s_{\rm line}(k)$, so one $c$ serves all the states of that run only if $s_{\rm line}$ is constant along it. Measured it is not (published SOAP on CE, $\eta_0$ 0.025, `bso_A5_line_r2`, $s_A$ a grid line optimum with $R$ membership not checked; 3 seeds, preliminary; medians per seed 5 / 6 / 7): 1.00 / 0.92 / 1.08 over steps 5–95, 0.73 / 0.67 / 0.79 over steps 105–395, 3.08 / 2.37 / 3.01 over steps 505–595, so the last band is 4.2, 3.5 and 3.8 times the middle one seed by seed (3.0801/0.7317, 2.3679/0.6744, 3.0059/0.789). The statement is about these states; another $\eta_0$ has other states. Decision: none; a design reads its scale at each state from the line optimum (Theorem 2.4; the cap at the edge of $R$) and takes no $\eta_0$ and no schedule factor from a reference. It opens again if (T1) a design contract takes a rate or a schedule from a reference's tuned $\eta_0$, or chooses one of its own over a training run; or (T2) R15 or R8 revives, and then the question goes with that task. Why end loss picks $\eta_0$ stays **[open]** (§9).

**Proposition 5.12c (the line scale of one part of a step, the other part taken) [identity exact; items 1–2 order 1, $R$ dropped, kernel at θ].** At a fixed network and optimizer state let a step be $d=d_\mu+d_a$ with $d_a$ linear in this call's rate for its parameter group (weight decay 0). The one-step dependence on that rate with the other part taken is the line $s\mapsto L(\theta+d_\mu+s\,d_a)$, $s$ the multiplier on the rate used; it is not the line $s\mapsto L(\theta+s\,d_a)$ from θ. With $a_x=-g\cdot d_x$, $c_{xy}=d_x^\top Gd_y$ and $c_{aa}>0$:
1. $\Phi_1(d_\mu+s\,d_a)-\Phi_1(d_\mu)=-s\,(a_a-c_{\mu a})+\tfrac12s^2c_{aa}$;
2. the best multiplier given $d_\mu$ is $s^*_{a|\mu}=(a_a-c_{\mu a})/c_{aa}=a_a/c_{aa}-c_{\mu a}/c_{aa}$. In $\Phi_1$ the only term coupling the two parts' rates at one step is $c_{\mu a}$ (the same with the roles exchanged).
*Proof.* Expand $\Phi_1$ at $d_\mu+s\,d_a$; minimise over $s$. ∎
- Task Tb.u4 (signed derivation `theory/inbox/Tb.u4.md`, md5 c8b20425; audit PASS). The parts are Muon's two parameter groups (reference point; no ranking). $s^*_{a|\mu}$ follows by arithmetic from the $a_a$, $c_{\mu a}$, $c_{aa}$ that Tb.u1 prints: when `tbu1_mse` and `tbu1_ce` are scored it is computed beside $a_a/c_{aa}$ and recorded in their facts. No run is asked.
- At $s=1$ on $F$ (arithmetic of DF70's point values; 1 seed, preliminary; no SE of the difference): dec($d$) − dec($d_\mu$) is $-1.502938\times10^{-2}-1.313897\times10^{-2}=-2.816835\times10^{-2}$ at $\theta_{150}$ and $1.359131\times10^{-4}-6.723992\times10^{-4}=-5.364861\times10^{-4}$ at $\theta_{500}$: adding $d_a$ to $d_\mu$ raised the $F$ loss for that one batch at each state (neither difference has a recorded SE).
- Not covered **[open]**: why the 600-step end loss depends on this rate (BS §8; a different rate gives different states from step 1 on). The requests R8 (end-loss part) and R11 (rest) stay requested. A task opens for them when (T1) Tb's final reading on a loss is its outcome (a); or (T2) a design contract sets two coupled rates for different parameter groups; or (T3) per-problem Muon tuning on BENCH2 shows the same lr_M × aux interaction on another problem.
- Task RUN.u4 (signed derivation `theory/inbox/RUN.u4.md`, md5 131a377c; audits active, closed, knowledge PASS; decided from saved output, no run, no code): a repeat of R8 and R11, so no new test; it closes as decided without an explanation, and no statement above changes. No design takes a rate from Muon: a design reads its scale at each state from the line optimum (Theorem 2.4) under the edge of $R$, and no decision reads why Muon's tuned aux rate sits where it does. The end-loss readings it recomputed from MF3 (which side of the tuned pair "the aux rate matters more than lr_M" holds on; the lr_M × aux interaction on both sides) are knowledge's and are measured differences, not a cause. R8's end-loss part and R11 stay requested, not answered, with T1–T3 unchanged; RUN.u4 adds no trigger.

**Proposition 5.13a (the cost of an order-$k$ scale) [count, FL1 §4, not re-derived here].** ${\rm series\_flops}(k)=[(1+2k)(1-a)+(k+1)(k+2)a/2]\cdot F$, $a$ the attention share (0.0833 on the bench). Order 1 (one Jacobian–vector product) $\approx3F$; each further order $\approx[2(1-a)+(2k+3)a/2]F$, that is $\approx2F$ at low $k$ and $\approx4F$ per order at $k=24$ (the attention part grows linearly in $k$). So ${\rm series\_flops}(24)=72.0F$ and ${\rm series\_flops}(32)=106.3F$. A root-test estimate $\hat\rho_K$ at $K=k$ comes from the same coefficients at no extra matrix-product cost.

**Proposition 5.13 (when a higher order pays) [exact for the per-step ratio; Proposition 5.11].** Raise the scale's order $k\to k+1$ iff $\mathbb E[h(s_k)-h(s_{k+1})]>\varepsilon\cdot({\rm series\_flops}(k+1)-{\rm series\_flops}(k))$.
- **Cross-entropy.** Theorem 2.6's cross-entropy caveat applies; the cap is still $\rho(u)$ ($R$ is defined on the outputs, BS §3).

**Proposition 5.13b (the decrease an order change makes on a scoring set) [identity exact; the implication under the stated shape].** One direction $u$, one scoring set $F$; $\Delta_F(\eta)$ the mean over $F$ of the real-loss decrease at $\theta+\eta u$ (one deterministic curve per state; local symbol). For batches $b$ with applied order-1 and order-$k$ scales $\eta_{1,b}$, $\eta_{k,b}$, and $s_b$ the secant slope of $\Delta_F$ between them (no term where they are equal),
$$D={\rm mean}_b\,[\Delta_F(\eta_{k,b})-\Delta_F(\eta_{1,b})]={\rm mean}_b\,s_b(\eta_{k,b}-\eta_{1,b}).$$
**[shape: $\Delta_F$ differentiable and concave on the applied range]** Then $D_b>0$ implies $\Delta_F'(\eta_{1,b})(\eta_{k,b}-\eta_{1,b})>0$: moving uphill from $\eta_{1,b}$ is necessary, not sufficient, for a batch to gain (an overshoot moves uphill at first and loses), and a gain must also exceed the order's cost (Proposition 5.13).
*Proof.* The secant slope times the difference is the difference. Concavity: $\Delta_F(\eta_{k,b})-\Delta_F(\eta_{1,b})\le\Delta_F'(\eta_{1,b})(\eta_{k,b}-\eta_{1,b})$. ∎
- Task LSORD.u2 (signed derivation `theory/inbox/LSORD.u2.md`, md5 48e73eb0). Its readings on the pooled-gain direction at MSE states (post hoc, 1 seed, preliminary) go to knowledge (`knowledge/inbox/2026-12-14_0345_theory_LSORD.u2.md`); no number is taken here. Why the batch's order-2 term has its sign at a state, and whether the offset of the batch scales from $F$'s line optimum comes from the batch or from the truncation, are **[open]** (rows O4-a, O4-b of §9).

**Scope of 5.13 over several steps (task LSORD.u1).** Proposition 5.13 is a one-step rule. What order 2 against order 1 does over several steps or to the end loss is not decided by it or by any statement here (BS §8): it is a measurement, and the order rule is not revised from an end loss.
- Signed derivation `theory/inbox/LSORD.u1.md` (md5 c4c9d5f5); decided from saved output, no run. The measurement is the knowledge fact DF49 (MSE, seeds 5, 6, 7, one run per cell, preliminary; no number is taken here): on OH1 v2's own trajectories the order-2 line arm ends below the order-1 jvp arm at 3 of 3 seeds at equal steps, where it spends more flops, and at 1 of 3 at published SOAP's flop total. The per-step reading is not an accuracy-per-flop result.
- Why the order-2 arm ends lower per step, while one step at the states of fact DF69 does not put it ahead, is **[open]** (on hold, inconclusive; the two readings are on different states and horizons). What would settle it: the per-step pair read at v2's own states and then, if that does not account for the end difference, a paired several-step chain. It opens again if a design contract needs this cause or makes its order choice depend on the several-step MSE effect. No run is asked.
- Task RUN.u5 (signed derivation `theory/inbox/RUN.u5.md`, md5 8a862ce8; audits active, closed, knowledge PASS; no run, no code): a second pass over the same open cause, with no new fact. Decision: it stays on hold under LSORD.u1; neither revive condition is met by any contract of 2026-12-14, and the statement above is unchanged. DF69's one-step reading does not exclude a per-step cause at v2's own states: under its deciding cap (the root-test estimate on pool and batch) every batch at k = 60 and 100 steps to the same cap estimate at both orders, so no order effect can show there; at k = 300 and 500 the difference is negative and is read indeterminate; its states are OH1 v4's, a stand-in for v2's. Its cap on the batch alone does not put order 2 ahead either, with most of those early steps left R or unclassified (§6.1). DF74 reads the same order pair at one step on the pooled-gain direction, not on the arms' direction, so it does not decide this cause. 1 seed, preliminary. **[open]**, as above.

### 5.14 The per-flop objective on cross-entropy (DERIV stage S4)

Source: `theory/inbox/2026-12-14_0106_propose-next_theory.md`, section "S4 statement", with corrections C1–C8 of its section "S4 check" applied (a theory fork that did not write the statement). No run, no GPU. It replaces §10.2 "The per-flop template" (old text: commit 08760ac).

DONE: turn §10.2 (the per-flop template) into a theory statement or drop it | bs_optimizer/theory/inbox/2026-12-14_0106_propose-next_theory.md:237

**Scope.** One step at one state θ and information $\mathcal I_{t-1}$. Cross-entropy; squared error is **[open]** in this statement. Reading it as accuracy per flop over training is **[model: stationary per-step decrease]** (BS §8). No best step and no batch best step is computed by it (BS §0). Published optimizers are read beside it, not as a bar.

**Objects.** A candidate is a computable step rule $d_i$ with matrix-product cost $C_i>0$ (§5.11b) and expected decrease $\Delta_i=\mathbb E[J(\theta)-J(\theta+d_i)\mid\mathcal I_{t-1}]$. Its step stays inside $R$ (§6). The no-cap rows of (b) are the cost floor ($c_R=0$) of a stand-in, not candidates. $S$ (published SOAP, uncapped) is the unit the counts are compared in, not a bar (CHARTER §1). Its per-step efficiency is $\varepsilon_i=\Delta_i/C_i$ (Definition 5.1).

**(a) The pair rule [exact].** $\varepsilon_i\ge\varepsilon_j\iff U_{ij}:=C_j\Delta_i-C_i\Delta_j\ge0$. The order is read only between candidates whose $\Delta$ is positive: at $\Delta<0$ the ratio orders the dearer rule higher.
*Proof.* Multiply by $C_iC_j>0$. ∎
- At order 1, $\Delta_1(d)=-\mathbb E\,\Phi_1(d)=\bar D-\tfrac12\mathbb E\|d-d_{\rm GN}\|_G^2$, $d_{\rm GN}=-G^+x$, $\bar D=\tfrac12\mathbb E\,x^\top G^+x$ (Theorem 2.3) **[truncation: order 1, $R$ dropped, kernel at θ, cross-entropy to order 2]**. Each $\Delta_1(d_i)=-\mathbb E\,\Phi_1(d_i)$ is computed from the candidate's own step, so $\bar D$ is not estimated.
- What decides is the measured real-loss decrease of each candidate's step on a set $F$ independent of the step, on $B$ batches crossed with $F$. $U$ is linear in the per-sequence values, so §8(b)'s two-term SE applies to $z_{bs}=C_j\ell_{i,bs}-C_i\ell_{j,bs}$, with $\ell$ the per-sequence decrease. $\Delta_1$ predicts and attributes; it does not decide. The batch draw $b$ is every sequence set either step reads; both decreases are resolved positive (§8(d)) before the order is read. A cost that varies between steps (a cap computed on some of them) enters as its expectation, and $\varepsilon$ is then the ratio of expectations [definition].

**(b) The ratio a candidate needs [exact, from the counts].** For $\Delta_S>0$ (the reference step, published SOAP), $\varepsilon_c>\varepsilon_S\iff\Delta_c/\Delta_S>C_c/C_S$. With $C_c=S+a+c_R$, $S$ the SOAP step (4.136 F by FL1), $a$ the candidate's other pieces and $c_R$ its cap: a candidate whose decrease is $q\,\Delta_S$ is above SOAP per flop iff $c_R<(q-1)S-a$.

| candidate (§5.11b) | $C_c$ (F) | $C_c/S$ |
|---|---|---|
| ppool gain, two-halves noise, SOAP's scale, no cap (**stand-in**) | S | 1.00 |
| the same with per-sequence noise (**stand-in**) | S + 3 | 1.73 |
| per-sequence gain, order-1 scale, numerator from the per-sequence gradients, no cap (**stand-in**) | S + 6 = 10.14 | 2.45 |
| the same with a K = 24 cap on $b_R$ sequences of $B$, $\beta_R=b_R/B$ | 10.14 + 72.0 $\beta_R$ | 3.0 at $\beta_R=1/32$; 19.9 at $\beta_R=1$ |
| D3 as signed ($\beta_I$ = 16, K = 32, $\beta_R$ = 1) | 161.5 | 39.0 |
| D6-a as signed ($\beta_I$ = 16, K = 24, $\beta_R$ = 1) | 130.1 | 31.5 |

So a candidate with a per-sequence gain and its own scale needs $\Delta_c/\Delta_S>2.45$ before any cap, at $\beta_\varsigma=\beta_u=1$ with the numerator read from the per-sequence set (both as coded; $\beta_u$, $\beta_\varsigma$ are design parameters). To stay below 3 its cap may cost at most 2.27 F per step on average; a K = 24 root test on the whole batch costs 72 F. With a whole-batch root test ($\beta_R$ = 1) the cap is the largest term of the candidate, and it is paid on steps where it does not bind. Proposition 6.2 allows it to be computed only where a cheaper certificate does not show $\tilde s<\rho(u)$: then $c_R=c_{\rm cert}+p\,c_K\beta_R$, $p$ the fraction of steps the certificate leaves undecided and $c_K$ = 72.0 or 106.33. On the pre-LN bench no certificate with a proof and a count is in hand (§6.2: $1/\hat m$ has no count; linearised rates are a **[truncation]**), so $p$ and $c_{\rm cert}$ are **[open]**.

**(c) The batch with the cap in the cost [exact for $\varepsilon(b)=\Delta(b)/C(b)$].** Write $C(b)=3F\kappa\,b+C_0$: $\kappa$ collects the pieces read on the whole training batch, $C_0$ the pieces that do not grow with $b$. Then $\varepsilon(b)=\Delta(b)/(3F\kappa(b+c_0))$, $c_0=C_0/(3F\kappa)$, so Theorem 5.7 holds with this $c_0$.
- A root test on the whole batch adds $c_K/3$ to $\kappa$ (or $(c_K-1)/3$ if it reuses the gradient pass's primal); a scale denominator on the batch adds 1. A numerator set of fixed size goes into $C_0$.
- For homogeneous modes and $A=0$, $b^*=\sqrt{rc_0}$. If the cap is the only piece added to SOAP (K = 24, counted with its primal): $\kappa$ = 25 against 1, $C_0$ unchanged, so $c_0$ is 25 times smaller and $b^*$ 5 times smaller at the same $r$. As an illustration (the K = 24 cap and the 48 F numerator only, $\kappa$ = 25; not the signed D3 or D6): $C_0=(1.136+48)$ F and $c_0=49.136/75=0.66$ against SOAP's 0.38, and $b^*$ is 1.3 times larger. With their other batch pieces, D6-a has $c_0$ = 0.61 to 0.67 ($\kappa$ = 27 or 26, as the per-sequence set does or does not grow with $b$), $b^*$ 1.3 times SOAP's; D3 (K = 32, $\kappa$ = 37.4) has $c_0$ = 0.44, $b^*$ 1.07 times SOAP's, all at SOAP's $r$. The direction of the change in $b^*$ is set by which pieces scale with $b$.
- Use on cross-entropy: Theorem 5.7's $\Delta(b)$ is Lemma 5.6's, derived per mode for squared error at order 1. On cross-entropy it needs an affine model in weight space **[truncation: BS Theorem 13 at $m=1$]** and steps where the cap does not bind. Otherwise the best $b$ is a finite search over measured $\Delta(b)/C(b)$. Lemma 5.6 is for the exact operator; with a structured $\tilde G$ the information weight is $M$ and $X$ is added **[truncation]**.

**(d) The update.** Each line with its mark.
1. Read $b$ base batches: $\hat x$. Carry a predictable prior $m^-$, transported (Theorem 3.2) **[truncation: transport order, a parameter]**, projected on ${\rm range}(G)$ (§2.8).
2. $m=m^-+g\nu$, $\nu=\hat x-m^-$, $g$ predictable, current reading excluded (Theorem 4.4(5)). Target: the maximiser of Theorem 4.13(2) for the coupled form, $g^*_{\tilde G}$ (Theorem 4.9(5)) for one tensor **[truncation: order 1, one gain per tensor]**. The pooled $g^*_I$ (Theorem 4.6) is a **stand-in** for it. Where the scale depends on the gain, Theorem 4.10 applies.
3. $u=-\tilde G^+m$, $\tilde G$ predictable (Proposition 5.10), from a structure class with no damping constant. A class is added by Proposition 5.11 with its noisy value $\Delta^*$ (Proposition 5.10), not $D_1\delta\cos^2_G$ **[truncation: structured $G$]**.
4. Scale: a predictable estimate of $s^*$ (Proposition 5.12). The computable ratio of a numerator independent of $u$ to $u^\top G_Bu$ is a **[batch estimate]** whose bias is **[open]**. Order above 1 by Proposition 5.13; on cross-entropy an order-$k$ scale also needs the loss series' own radius **[open]**.
5. Cap: $|\eta|$ at most the edge $\rho(u)$; $\hat\rho$ labelled, computed where a certificate does not decide (item (b)). A step at an estimated cap is "left R or unclassified" (§6.1).

A per-direction shrinkage of the gains (Theorem 4.8) would raise an owner question; this update has none. Memory: the carried prior is one weight-sized vector (§5.11b row 9a); the pooled readings are $O(1)$ per tensor; the class keeps its own state (§5.11a, §5.11b). A piece is added while its noisy $\delta\Delta/\delta C$ exceeds the current $\Delta/C$ (Proposition 5.11): exact for one addition; whether greedy addition reaches the maximum is **[open]**. This is not the best step: the direction is order 1 and the kernel is at θ.

**(e) Inputs.** Fact labels are the facts' own. Rows naming DF63 are labelled from `records/facts/d4_onestep_ce_r26.json` and `knowledge/facts/DF63.md`, read at the merge.

| input | status | source, or what settles it |
|---|---|---|
| $S$ and each piece's product count | derived [count] | §5.11b |
| cost of $1/\hat m$ | open | a count |
| cap estimate's error, cross-entropy | measured (F21; 1 seed, preliminary) | batch root test K = 24, 32 within a factor 2 of the pool-and-batch order-32 estimate at 40 points; not an error against $R$ |
| certificate and its undecided fraction $p$ | open | no certificate in hand. CAPEST (saved rows, 1 seed, preliminary): on CE along SOAP's step the linearised estimate 1/r_lin is within a factor 2 of the order-32 root-test estimate at 20 of 20 points and all 20 ratios are above 1, so it is a stand-in cap and not a certificate (a binding step at it is "left R or unclassified", §6.1(i)); `closed/SUMMARY.md` L36 is narrowed (task CAPEST) to allow it as a labelled stand-in cap, never called R, for that one case, with a root-test check at stated steps; MSE and other directions keep the root test. Then a count and a measurement of $p$ |
| how often the cap binds for these candidates | measured in part, preliminary | at θ_150 and θ_500, D6's arms with the independent numerator are capped on 0 of 4 batches, with the self-memory numerator on 4 of 4 (DF6; cap ρ̂₂₄); D3's set-D stand-in scale is below the cap at all six states (DF10); DF60's counts are for an order-k design; open for a signed candidate |
| $\Delta_S$, one step | measured (F20; 1 seed, preliminary) | 3.2356e-4 at θ_150 and 8.715e-4 at θ_500 nats on $F$, one batch each |
| $\Delta_c$ at common states, each candidate at its own scale and cap | open | the S5COMMON readout (replay done, DF8; readout not scored). DF63 (CE, 1 seed, preliminary) has real-loss decreases of oracle-gain arms (targets read on D, no cap) at SOAP's scale and at c* at k = 150, 300, 500, 550: stand-ins, not candidates, so no $U$ |
| gain target | derived (Theorems 4.9(5), 4.13(2)) | |
| gain value at the S5COMMON states | stand-in only (oracle and shadow readings) | DF63 (targets read on D; 1 seed, preliminary): one-block $g^*_I$ 0.2074, 0.1309, 0.0874, 0.0667 and the one-block loss-weighted target at c* over it 1.016, 3.266, 8.487, 7.743 at k = 150, 300, 500, 550. DF8's shadow readings at the same states: medians 0.161, 0.156, 0.102, 0.095. The value of a computable, predictable estimate of the target is open |
| $R_V$, $M_{\rm off}$ | open | Lemma 4.12(3), Theorem 4.13(4) |
| heterogeneity of χ under $W$ | open | O2-c |
| $r$, $A$, prior variance | open | O2-a |
| H_aff | open | O2-e |
| transport's one-step value | measured, preliminary (DF6; 4 batches, no SE) | b − a positive on 4 of 4 batches, 0.6–15% of the arm's decrease |
| $\Delta^*$ and cross term per operator class | open | M-op |
| value of an operator lag $L$ | open | DF40 has stand-in line-optimum decreases by lag and no per-flop value; DF41 measures drift |
| re-evaluating $K$ seen batches | measured (DF43; 1 seed, preliminary) | per flop K = 1 chosen at θ_150 and θ_500 (θ_500 not resolved between K = 1 and 2) |
| bias of the independent-numerator scale | open | Proposition 5.12; the self-memory numerator overshoots 5.7–17.6 times (DF10, measured) |
| $\beta_I$, $b_\varsigma$, $b_R$, $K$, $L$ | design parameters | stated by each contract |
| squared error | open | the MSE gain misses (knowledge DF26) |

No candidate can be selected from this table: every $\Delta_c$ is open (DF6 and DF10 hold stand-in decreases at states along SOAP; they are not paired with SOAP's step on one $F$ and batch, so they give no $U$). What it fixes now is the cost side of (b): a capped candidate that runs a whole-batch root test every step needs a decrease of about 20 to 40 times SOAP's to reach its per-step efficiency.

---

## 6. The cap is the edge of R

### Theorem 6.1 [exact]
1. **The target has one cap, the edge of R.** The best step is the lowest-loss step in $R$ (BS §4, §0, Theorem 5); a reference step, or a design that approximates it, stays in $R$ by definition.
2. **Whether the cap binds is computed.** Along $u$ the edge is at $\rho(u)$. The cap binds exactly when the minimiser along $u$ of the objective in use lies at or beyond $\rho(u)$; then the step is the minimiser on $[0,\rho(u))$, with the one-sided condition at $\eta=\rho(u)$ (for the full-space best step, BS Theorem 8 under (S)).
3. **Outside R a truncated series is not the loss** (Theorem 2.6). $\eta^*$ is the order-1 scale of the loss along $u$ only when $\eta^*<\rho(u)$.
4. So an arm that removes the cap does not test whether a cap is needed: stepping by a series model beyond $\rho(u)$ uses a polynomial outside its range, and stepping by the real loss beyond $\rho(u)$ measures a stand-in outside the target (a fact about that stand-in; no theorem says such a step must raise the loss). Neither outcome decides "cap or no cap".
5. **A step inside R gives a finite loss.** For $d\in R$ the outputs on the segment are the convergent series and equal $\hat Y(\theta+\tau d)$ (BS Theorem 1), so the loss is finite and $\Phi_k\to$ the loss. On the bench network, real weights meet no singularity at all (Theorem 1.4: $h_u\ge\epsilon$, $\cosh z\ge1$, $\sigma>0$), so **a non-finite loss after any finite real step, inside or outside R, comes from the arithmetic**, never from the function.
6. **A rise of the loss with every step inside R** is a property of the design's steps: BS Theorem 10 gives the lowest expected objective for the step minimising $\bar J$ on $R$, not a decrease of the realised loss, and nothing is claimed about more than one step. A rise of the batch loss at one step inside $R$, for a step minimising $\phi_k$ on $[0,\text{cap}]$, implies a truncation gap $\Delta L_B-\phi_k(\eta)\ge\Delta L_B>0$, since $\phi_k(\eta)\le\phi_k(0)=0$.

*Proof.* (1)–(2) BS §4, §0, Theorems 5 and 8. (3) Theorem 2.6 and BS Theorem 3.3. (4) From 1–3. (5) BS Theorem 1 and Theorem 1.4. (6) BS Theorem 10. ∎

**Classification of every observed divergence (non-finite loss) or rise of the loss** (owner: "The presence of a cap is a function of the analytic radius of the network"; "A function should never diverge if it doesn't need a cap. If an analytic function diverges, that's a problem with the theory."; ruling on the classes: "if it diverges inside the radius of convergence, it's a software bug"; stated here with item 5's correction for the bench):
- **(i) A rise after a step that left R, or may have:** its scale along $u$ reached or exceeded $\rho(u)$, or $R$ is known only by an estimate without an error bound at that step (for example the root test at an edge point, §1.8). The verdict is "left R or unclassified", never "inside". Cause: an estimator (an uncapped or wrong scale, a pseudo-inverse of a noisy $\hat\lambda$) or the $R$ estimate (a cap that overstated $\rho(u)$). Not a theory fault.
- **(ii) A non-finite loss:** a software or arithmetic bug (overflow, a non-finite scale, a code fault). Inside $R$ this follows for every network from item 5; on the bench network it follows for every finite real step, inside or outside $R$. It is found and fixed before that code's results are used. It does not mean the theory is wrong.
- **(iii) The loss rising over many steps with every step inside R:** a fault of the design's steps (item 6), a finding to explain about the design, not about the theory.
- No class means the theory is wrong. (ii) stops the use of that code's results until the bug is fixed; (iii) is a result that disagrees with a prediction when one was made, and is explained before building on it; (i) is reported with its cause.
- A run's logs can separate (i) from (ii), and (i) from (iii), only if they record, per step, the scale and an estimate of $\rho(u)$ with its error (or a check that the step was inside). Runs that can rise or diverge log both.

**What remains open and measurable.** How often, and by how much, the cap binds along an optimizer's steps (the frequency with which the order-$k$ minimiser exceeds $\rho(u)$), on each loss. The precision of the estimate of $\rho(u)$ the step needs: where the cap binds the step's scale is the estimate, so the estimate's error is the step's error along $u$ (Proposition 6.2). The cost of computing the cap to that precision.

**For contracts.** A task whose options include "no cap", or whose rule decides on a cap by leaving $R$, is answered by items 1–4, and that part is removed.

### Proposition 6.2 (the value of R's precision) [exact]
1. If the minimiser $\tilde s$ along $u$ has $\tilde s<\rho(u)$ and $\hat\rho\ge\tilde s$, the step does not depend on $\hat\rho$.
2. If the cap binds, a step capped at $\hat\rho<\rho$ loses $\min_{[0,\hat\rho]}h-\inf_{[0,\rho)}h\ge0$; at $\hat\rho\ge\rho$ the step may leave $R$ and is classified "left R or unclassified" (§6.1, class (i)), not "inside".
3. So $R$ is computed to the precision the binding steps need, and only where a cheap certificate cannot show $\tilde s<\rho(u)$.
*Proof.* Inactive constraint; continuity of $h$ on $[0,\rho)$. ∎

- **Where the first-order form breaks.** The loss in (2) is $\approx h'(\rho^-)(\rho-\hat\rho)$ only when $h'(\rho^-)$ is not small; when the unconstrained minimiser sits just beyond ρ, $h'(\rho^-)\to0$ and the loss is second order, so a precision requirement derived from the first-order form overstates the need there. An overestimate has no first-order form at all (classification, not a decrease). In (2) the loss equals $h(\hat\rho)-h(\rho^-)$ only when $h$ decreases on $[0,\rho)$.
- **Cost.** $\hat\rho$ at $K=24$ or 32: series cost (Proposition 5.13a) $72.0F$ or $106.3F$ [count]. Cheap certificates: one hidden layer of tanh, $r(p)$ from a Jacobian–vector product (BS Theorem 2); elsewhere a linearised bound (Theorem 2.7) **[truncation: source inputs linearised]**; on the pre-LN bench $1/\hat m$ (§1, exact where G′ holds), whose per-step cost is **[open]**.
- $\hat\rho$ is an estimate of $\rho(u)$, labelled; it may be rough where $R$ is not the decision's object (factor 2).
- A line search that stops at $0.999\hat\rho$ uses 0.999 as a numerical guard on the estimate of $\rho(u)$, not as part of the theory's step (owner).
- **[exact for the exact $r_u$]** The radius over a subset of the points (a batch) is at least the radius over all of them, so sources evaluated on the batch can only overstate it **[batch estimate]**. Nothing is claimed for the root-test estimate (knowledge F21).

---

## 7. Tools that use the explicit best step

### Theorem 7.1 (the derivative of the gap)
(Owner's method, restated on BS's definition.) The best step has an explicit formula (BS Theorem 5) and explicit conditions (BS Theorems 6 and 8); these are tools for studying it and comparing optimizers with it, to find a better optimizer or to determine an existing one's hyperparameters. $\bar J$ is the expected full-data objective given what the step sees (BS Theorem 9); for full data $\bar J=J$.

An optimizer's step is a function $d(h)$ of the settings $h\in H$ (open in $\mathbb R^q$) that act on this step given its state (for example the rate, the moment weights as they enter this step, and $\epsilon$). $F(h)=\bar J(\theta+d(h))$; the gap $F(h)-\bar J^*\ge0$ ($\bar J^*$ the best value, BS Theorem 5.1, which needs no existence of a best step).
1. [exact; $d$, $\bar J$ differentiable] $\nabla_hF=S^\top\nabla\bar J(\theta+d(h))$, $S=\partial d/\partial h$ ($P\times q$), the sensitivity of the step to its settings (not the network Jacobian).
2. [exact] At a local minimiser with $d(h^*)$ interior to $R$, $S^\top\nabla\bar J=0$.
3. [exact under Mangasarian–Fromovitz in $h$] At the edge with active sources $A$ under (S), if $h^*$ minimises $F$ over $\{d(h)\in\bar R\}$, there are $\mu_u\ge0$ with $S^\top\nabla\bar J=-\sum_{u\in A}\mu_uS^\top\nabla r_u$. The qualification is not automatic in $h$, unlike in $d$ where it follows from homogeneity (BS Theorem 8's proof) **[open in general]**; it holds when $h$ contains an overall rate factor, since $r_u$ is then homogeneous of degree 1 in it and lowering the rate lowers every active $r_u$.
4. $d_F=d(h^*)$ is the family's best step, never called the best step; $F(h^*)-\bar J^*$ is what no setting of this optimizer can recover at this state.
5. **[truncation: linearisation in $h$]** The part of $d^*-d_F$ outside the column span of $S$ (projected in the $G$-norm, **[truncation: order 1, Gauss–Newton]**) points to structure the family lacks. Its one-step value is measured on the real objective.

The transport term (Theorem 3.2) is one such element for SOAP: no SOAP setting produces it (by inspection of SOAP's update); whether it is the largest such element is not shown.

**Uses:** determine an existing optimizer's per-step settings exactly, at each state; describe them as functions of training time; check them against derived formulas; find missing structure (item 5).

**Nuances.** Settings that are discrete or not differentiable (refresh interval, which basis, clamps) are compared directly on $F$; this is also how one-off choices are judged. Structure the optimizer does not have yet cannot appear in $S$; item 5 is the way to see it. Settings that act on later steps through the state (moment weights over time) are outside a one-step objective; their effect on this step is covered, their effect on later steps is **[open]**. $d^*$ must be computed with $R$ from the exact source zeros (BS Theorem 3) before item 5 is read; the root test on $K$ terms is a cross-check only **[truncation: finite $K$]**.

---

## 8. Deciding a one-step comparison

**Setting.** One step at a fixed state θ. $F$ is a scoring set of sequences, iid draws from the data distribution **[truncation: $n\to\infty$, as Lemma 3.4's $c_B$; with a finite pool drawn without replacement every variance below is an over-estimate by the factor of Lemma 3.4]**, drawn independently of everything selected or estimated (directions, $\hat\eta$, batches). $\Delta L_F$, the one-step decrease on $F$, is a stand-in for the full-data decrease (BS Theorem 10.4's setting). "SE" is the sample sd of the per-unit values over √(number of units), with units the independently sampled objects.

**(a) Paired contrasts [exact].**
1. A ratio $R=\bar N/\bar D_n$ of means over $F$ is compared with $c$ by the contrast $Z_i=N_i-c\,D_{n,i}$: if $\bar D_n>0$, $\bar Z>0\iff R>c$. If $\bar D_n\le0$ the contrast does not decide $R$ (sign flip); see (d).
2. A ratio of two readings $X/Y$ against $c$: $V=X-cY$, same rule with $\bar Y>0$.
3. Two quantities measured on the same units $u$: form $V_u=c_{1,u}-k\,c_{2,u}$ per unit; $SE={\rm sd}_u(V)/\sqrt{n_u}$, $n_u-1$ dof. ${\rm Var}(\bar c_1-k\bar c_2)=({\rm Var}_1+k^2{\rm Var}_2-2k\,{\rm Cov}_{12})/n_u$, so $\sqrt{SE_1^2+k^2SE_2^2}$ is wrong unless ${\rm Cov}_{12}=0$.
4. $SE^2$ is unbiased for ${\rm Var}(\bar Z)$ for iid units. The delta-method SE of the ratio $R$ is a readout only, never a decision term.

*Proof.* (1) $\bar Z=\bar D_n(R-c)$. (3) Variance of a difference. (4) Unbiased sample variance of iid values. ∎

**(b) Crossed designs [exact, moment identity, no law].** $B$ batches (arms) drawn iid, each scored on the same $|F|$ sequences drawn iid and independently of the batches; $z_{is}$ the per-sequence value for batch $i$. Write $\mu=\mathbb Ez$, $a_i=\mathbb E[z\mid i]-\mu$, $b_s=\mathbb E[z\mid s]-\mu$, $e_{is}=z_{is}-\mu-a_i-b_s$; these are uncorrelated (independence of the draws), with variances $\sigma_a^2,\sigma_b^2,\sigma_e^2$. No additive model is assumed; the decomposition is exact. Then
- ${\rm Var}(\bar z)=\sigma_a^2/B+\sigma_b^2/|F|+\sigma_e^2/(B|F|)$;
- $\mathbb E[{\rm Var}_i(\text{batch means})]=\sigma_a^2+\sigma_e^2/|F|$, $\mathbb E[{\rm Var}_s(\text{sequence means})]=\sigma_b^2+\sigma_e^2/B$ (divisors $B-1$ and $|F|-1$);
- so the two-term $SE^2={\rm Var}_i(\text{batch means})/B+{\rm Var}_s(\text{sequence means})/|F|$ has expectation ${\rm Var}(\bar z)+\sigma_e^2/(B|F|)$: conservative by exactly $\sigma_e^2/(B|F|)\ge0$. With $MS_e=\sum(\text{residual})^2/((B-1)(|F|-1))$ of the two-way table, $\mathbb EMS_e=\sigma_e^2$ and $SE^2-MS_e/(B|F|)$ is unbiased.

*Proof.* $\bar z=\mu+\bar a+\bar b+\bar e$; batch mean $i=\mu+a_i+\bar b+\bar e_{i\cdot}$, in which $\bar b$ is common and cancels in the sample variance; likewise for sequences; the two-way residual mean square is unbiased for $\sigma_e^2$ because $e$ is uncorrelated across cells and orthogonal to both margins. ∎

**(c) Estimated step sizes: the band rule [inequalities exact under the stated shape; the band itself a convention].** $\hat\eta$ is estimated on a set independent of $F$, with $SE_\eta$. Band $a=\hat\eta-2SE_\eta$, $b=\hat\eta$, $c=\hat\eta+2SE_\eta$ (whether the band covers the true η is the convention of (e), not a theorem). $Z(\cdot)$ is the $F$-mean contrast as a function of the step size.
1. **Two separate limits.** (i) $\hat\eta$'s own first-order SE (delta method for a ratio) has a neglected relative bias and variance of second order in $r=SE_\eta/|\hat\eta|$ **[truncation: second order in r]**; it is used only where $r\le r_{\max}=\sqrt p$, with $p$ the citing contract's relative precision on η ($p=0.1$ gives 0.32); $r_{\max}$ is a contract parameter. (ii) Propagating $SE_\eta$ through $N$: $N(\hat\eta)=N(\eta)+N'\delta+\tfrac12N''\delta^2+\dots$, first-order valid only where $SE_\eta\ll2|N'/N''|$. It breaks down at $N'=0$, the line optimum, which is where a Theorem 2.4 / 2.6 scale sits; so no decision uses propagated SE, and the band rule always applies.
2. **Above** (Z clears +2 SE on the whole band): count "above" only if $Z(a),Z(b),Z(c)$ each clear +2 SE. [exact if $Z$ is concave or monotone on the band: its minimum is at an endpoint; not exact for a convex $Z$ with an interior minimum]
3. **Below** (Z clears −2 SE on the whole band): count "below" only if $Z(a),Z(b),Z(c),T_R,T_L$ each clear −2 SE, where with $h_L=b-a$, $h_R=c-b$: $T_R=Z(b)+(Z(b)-Z(a))h_R/h_L$, $T_L=Z(b)+(Z(b)-Z(c))h_L/h_R$ (symmetric band: $2Z(b)-Z(a)$, $2Z(b)-Z(c)$). [exact if $Z$ is concave, convex or monotone on the band]
   *Proof.* Concave $Z$: on $[b,c]$ the secant through $(a,Z(a))$, $(b,Z(b))$ extended lies above $Z$, so $Z\le\max(Z(b),T_R)$ there; symmetrically on $[a,b]$. Convex or monotone $Z$: the maximum is at an endpoint. ∎ For any other shape (an interior bump) the bound can fail: **[open]**.
   - Each of the five quantities is a per-unit contrast over $F$ with its own SE ((a)3). ${\rm Var}(T_R)$ involves ${\rm Var}Z(b)$, ${\rm Var}Z(a)$ and their covariance; at $h_R=h_L$ and correlation ρ between $Z(a)$ and $Z(b)$ its SE is $\sqrt{5-4\rho}\times SE(Z(b))$ for equal variances (1.18 at ρ = 0.9).
   - Clipped spacing at the cap ($c\to c'=\min(c,\text{cap})$): use $h_R=c'-b$. As $h_R\to0$, $T_L$'s weight $h_L/h_R$ and its SE grow without bound: the rule becomes indeterminate, as it should. If $b$ itself is clipped, see 4.
   - The bound is loose, so "below" is often indeterminate; that is the cost of not assuming more about $Z$.
4. **Cap kink.** With the applied scale $\min(\eta,\text{cap})$, $Z$ is not differentiable at the cap and the shape hypotheses of 2–3 need not hold across it. A band straddling the cap is indeterminate unless both sides are scored on the real loss. Points at the cap are cap-set steps and, with the cap an estimate of $\rho(u)$, "left R or unclassified" (§6, class (i); the 0.999 guard, §6).
5. **Second-order bias.** $\mathbb EN(\hat\eta)-N(\eta)=N'b_\eta+\tfrac12N''{\rm Var}(\hat\eta)+\dots$ **[truncation: second order]**, $b_\eta$ the bias of $\hat\eta$ (itself $O(r^2)$); the $\tfrac12N''SE_\eta^2$ term has the sign of $N''$. It is printed; it is not a decision term.

**(d) Order of tests [definition].** First resolvability: $\bar D_n>0$ and $\bar D_n\ge2SE(D_n)$. A nat floor $\bar D_n\ge f$ is added only where the contract names a spread that the SE over $F$ does not carry (a draw of $D$, $A$ or the batches, or a comparison across TF32 settings or code paths); $f$ is stated with its source, labelled [placeholder] until measured, and applies to the resolved-positive side only. With one $F$, one flag and one code path the SE over $F$'s sequences is the draw spread of $F$'s mean ((a)4), and evaluation at one flag is deterministic (bitwise repeats: `$SCRATCH/hn_logs/node/d4_repro_ce.log` L41, d3_repro, the S5COMMON replay), so the default is no floor. Comparisons across flags or code paths carry at least about $10^{-5}$ nat (the held-out level moves $7.6\times10^{-6}$ between TF32 settings on the same tokens; knowledge `knowledge/facts/KG2.md`). The earlier default $10^{-4}$ (`knowledge/facts/KG1.md`) was a rounding of one pair of values from two partly different draws of $D$ and $F$, not a measured spread. A contract that still prints a $10^{-4}$ floor prints it as "[placeholder, no measured basis]" beside a verdict without the floor, and reads a state where the two differ as indeterminate. A resolved negative $\bar D_n$ is its own reported outcome. Then the side test. Anything else is "indeterminate", a stated outcome of every branch. A statistic that is a minimum or maximum over units (e.g. a guard on every one of 64 batches) is decided as a count of units, exactly, or is outside this section. With $D$, $A$, the batches, the flag and the code path fixed, the across-draw spread of $\bar D_n$ over iid draws of $F$ is what the per-draw SE estimates ((a)4; conservative for a finite pool drawn without replacement, Setting), so no measurement is owed for it; spreads the SE over $F$ does not carry are handled per contract by the [placeholder] rule above.

**(e) What "2 SE" is [convention].** A per-state, per-comparison convention; no family-wise claim. With few independent units the SE is itself uncertain; a contract states the factor it uses, labelled as a convention under a normal-units reading. No probability is claimed from it (BS §0: no distributional form); if a decision depends on calling it a probability, that is an owner question.

**Scope.** One step, fixed state, a scoring set independent of the selection. End-loss SEs over seeds are outside this section (BS §8). It does not replace a derivation of η's or $N$'s shape: the shape hypothesis of (c)2–3 is the citing contract's to state and support.

---

## 9. What is not proved

- Convergence of the order-$k$ minimisers $d_{(k)}$ in $\mathbb R^P$ (§0); the direction is order 1 in every design statement, and only the scale along it is order $k$ (raising it: owner question Q4, below).
- G′ at inner-LN zeros on the bench (conjectured); (S) for $\hat r_u$; the boundary type at inner LNs; a final-LN zero lying on a pole (§1).
- The order-$k$ scale and the transport radius on cross-entropy beyond the stated bound (Theorem 2.6, Theorem 3.2).
- The size of the bias of re-evaluated past-batch gradients (Lemma 3.5(3)).
- Whether H_aff (degree 1) holds on the bench; estimators of the $2m$-th prior moments and the gain from $m>1$ (§4).
- The |B|/n terms written out; the mode-rotation drift (§4).
- A first-order variance correction to the plug-in best gain; the sign and size of the noisy-numerator shift (Theorem 4.10).
- The size of the input-correlation term $R_V$ for a weight built from the scoring set's own inputs (Lemma 4.12(3)); how far the coupled and per-tensor gain forms differ at real states, i.e. the size of $M_{\rm off}$ (Theorem 4.13(4)).
- The bias of a same-batch scale (Proposition 5.12); whether greedy marginal addition reaches the maximum of ε (Proposition 5.11).
- The effect on later steps of settings that act through the state (Theorem 7.1).
- Anything about more than one step or about the final loss (BS §8), including how any gain choice maps to the end loss. Δ in §4 is a one-step error of the filtered gradient, nothing more.
- From §4's estimators: the real $\kappa_u$, $N_{\rm eff}$ and per-direction χ (not logged); which pi1 regime of Proposition 4.3 occurs in the real runs; $k_D$ as a number (Theorem 4.2: $w<0.05$ needs $k_D>206$ at $f=31$); an estimator with bias below a stated level at low χ **per kernel mode** (Theorem 4.4 is the weight-basis one), with its horizon as a parameter and a drift condition on $\sigma_k^2$; the prior $m^-$ each arm carries as the per-step cause of the MSE gap (knowledge DF26).
- The per-step cost of $1/\hat m$ on the pre-LN bench (§6.2).
- A warmup rule; a learning-rate schedule outside Theorem 3.6's first case; a rule for the basis-refresh interval; a rule for averaging the kernel estimate.
- Applications of the explicit best step, none derived: the end kernel (BS Theorem 6.1, 8.4), the multiplier (BS Theorem 8.2), the Laplace family (BS Theorem 5), the operator comparison (BS §7).
- The level of a published optimizer's line-optimal rate in units of its tuned peak rate, and its change over steps (Proposition 5.12b).
- The value of the converged step at fixed information behind a CG iterate, and why the iterate's margin over SOAP's operator differs between states (§2.8b).
- Owner question Q4: is an order-1 direction, with order $k$ only in the scale along it, acceptable for now?

**Open quantities of §5.** Rows: an open quantity. Columns: its id; the quantity.

| id | quantity |
|---|---|
| O1-a | $D_1$, $I$, $O$, $X$ at states (Proposition 5.3) |
| O1-b | the order and region terms of Proposition 5.5 ($\Phi_1$ against $\Phi_k$ against the real loss along a direction) |
| O1-c/O3-b | conditional unbiasedness ($X=0$); diagonal second moments; zero prior mean ($\tilde\chi=\chi$, Theorem 5.9) |
| O2-a | $r$ ($W$-weighted, Proposition 5.10), $A$ |
| O2-b | $c_0$ per design |
| O2-c | heterogeneity of χ under $W$ (Theorem 4.9(6)) |
| O2-d | drift $q$ with and without transport |
| O2-e | H_aff on the bench |
| O3-a | $\Delta^*$ per structure class (noisy), refresh lag |
| O4-a/b | order shortfall $\mathbb E[h(s_1)-h(s_k)]$; same-batch scale against $s^*$ |
| O4-c/d | a cheap certificate of $\tilde s<\rho(u)$ on the pre-LN bench; CE loss-series radius |
| O5 | whether greedy marginal addition reaches the maximum of ε |

**Former §10 ("Not yet theory")** was discharged into the statements and open lines above, or dropped; its last text is in commit bb998bf.

DONE: turn §10.1 (each setting and its replacing statement) into a theory statement or drop it | bs_optimizer/theory/inbox/2026-12-14_0003_propose-next_theory.md:91

DONE: turn §10.3 (the pooled predictable gain as a design) into a theory statement or drop it | bs_optimizer/theory/inbox/2026-12-14_0003_propose-next_theory.md:92

DONE: derive the applications listed in §10.4 or drop them | bs_optimizer/theory/inbox/2026-12-14_0003_propose-next_theory.md:93

DONE: turn §10.5 (prior work) into a theory statement or drop it | bs_optimizer/theory/inbox/2026-12-14_0003_propose-next_theory.md:94

DONE: turn §10.6 (the open owner question Q4) into a theory statement or drop it | bs_optimizer/theory/inbox/2026-12-14_0003_propose-next_theory.md:95

DONE: turn §10.7 (implementation choices in bench/bso.py) into a theory statement or drop it | bs_optimizer/theory/inbox/2026-12-14_0003_propose-next_theory.md:96

DONE: turn §10.8 (design-scout candidate predictions) into a theory statement or drop it | bs_optimizer/theory/inbox/2026-12-14_0003_propose-next_theory.md:97

DONE: turn §10.9 (MSEgap arm A record) into a theory statement or drop it | bs_optimizer/theory/inbox/2026-12-14_0003_propose-next_theory.md:98

DONE: turn §10.10 (accounts of measured results) into theory statements or drop them | bs_optimizer/theory/inbox/2026-12-14_0003_propose-next_theory.md:99
