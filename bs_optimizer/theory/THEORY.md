# Theory: an optimizer from the best step

This file is the project's theory: our current rigorous model of what a training step does, built on `../../best_step/BEST_STEP.md` (cited as BS). Every statement is proved here or in BS, or is marked as not proved. It is used to predict the outcome of experiments, and it is rewritten in place when a prediction shows it wrong or incomplete.

It holds no measured numbers (those are in `../knowledge/`), no history (in `history/`), and no plans or process (in `../active/` and the charter).

**Scope.** Everything is one step at one state θ unless marked [model]. Nothing is claimed about more than one step or about the final loss (BS §8). For cross-entropy, nothing is claimed per kernel mode (BS §8).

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
- **Steps.** $t=0,1,\dots$; batch $B_t$; $\mathcal I_t$ is everything target-free plus the targets of $B_0,\dots,B_t$; $d_t$ is a function of $\mathcal I_t$ and $\theta_{t+1}=\theta_t+d_t$. **Predictable** means a function of $\mathcal I_{t-1}$, fixed before the step's reading.

---

## 1. The region R on the bench transformer

### 1.0 The model, by inspection of `bench/yardstick_seq.py`

- **(A1)** The stream is updated by addition only: $h\leftarrow h+{\rm mix}$, $h\leftarrow h+\tanh(\cdot)W_2^\top+c_2$. It starts as `emb[x] + pos`, affine in $\tau$.
- **(A2)** It is read only through the LayerNorm with no parameters, $LN(h)=c/\sqrt{{\rm mean}(c^2)+\epsilon}$ ($c$ the centred $h$, $\epsilon=10^{-6}$): for $q,k,v$, for the MLP input, and for the read-out. No other operation takes $h$.
- **(A3)** The outputs are $LN(h_{\rm final})\,{\rm head}^\top+{\rm hb}$.
- **(A4)** The weights are affine along a step. The only non-polynomial maps are tanh, exp, the softmax division and LN.
- **(A5)** Other positions see $h_t$ only through $LN(h_t)$.

Notation: $\delta=\tau-\tau_*$; $\bar x$ is the centring over the $D=48$ features. **Pole-type sources** $\mathcal P$: tanh units and softmax denominators $\sigma_{b,t}$. **LayerNorm sources** $\mathcal B$: the five LNs at each position.

### Lemma 1.1 (removable poles) [exact]
Let $h=\delta^{-k}P+Q$ near $\tau_*$, with $P$, $Q$ analytic, and assume **(N$_{\rm LN}$)** ${\rm mean}(\bar P(\tau_*)^2)\ne0$. Continue $LN(h)$ along paths in $0<|\delta|<r$ where ${\rm mean}(\bar h^2)+\epsilon\ne0$. Then $LN(h)$ is single-valued there and extends analytically to $\tau_*$ with value $\pm\bar P/\sqrt{{\rm mean}(\bar P^2)}$, for every $\epsilon\ge0$.

*Proof.* ${\rm mean}(\bar h^2)+\epsilon=\delta^{-2k}N$ with $N={\rm mean}((\bar P+\delta^k\bar Q)^2)+\epsilon\delta^{2k}$ analytic and $N(\tau_*)\ne0$. Any continuation $\varsigma$ of the square root has $(\delta^k\varsigma)^2=N$, so $\delta^k\varsigma/\sqrt N\in\{\pm1\}$ is constant along every path. Hence $LN=\pm(\bar P+\delta^k\bar Q)/\sqrt N$. ∎

### Corollary 1.2 (G′ fails at pole-type sources) [exact under (i)–(ii)]
Residues: a tanh unit $j$ at $(b,t)$ at a simple zero of $\cosh z$ has $P=W_2(\tau_*)_{:,j}/z'(\tau_*)$; a softmax row at a simple zero of $\sigma$ has $P=(\sum_{j\le t}e_{tj}v_j)W_o^\top/\sigma'(\tau_*)$; coinciding pole-type sources add their $P$s. For $u\in\mathcal P$ with its pole at $\tau_*$, assume (i) (N$_{\rm LN}$) at $\tau_*$, and (ii) no other source has its input in its singular set at $\tau_*$ apart from those summed in $P$. Then every output is analytic at $\tau_*$, and G′ fails at $u$.

*Proof.* Induction over the later operations, by (A1)–(A3), (A5) and Lemma 1.1. ∎

So if every source attaining BS Theorem 3's $m$ is pole-type and meets (i)–(ii), and no other source's zero lies on $|\tau|=1/m$, the radius exceeds $1/m$: BS Theorem 3.2's bound is strict and Theorem 3.3 does not apply.

### Definition 1.3 (the pole-cleared LayerNorm zeros)
- For an LN source $u$ at position $t$: the search disc $\Delta_u=\{|\tau|<\min_{v\in\mathcal B\text{ upstream of }u}|\hat\tau_v|\}$.
- The pole list $\Pi_u$: the zeros, with multiplicity, in $\Delta_u$ of the pole-type inputs upstream of $u$ at $t$ ($\cosh z_{b,t,j}$ and $\sigma_{b,t}$). These inputs are analytic on $\Delta_u$ by induction. Each $\tau_*\in\Pi_u$ is a pole of $h_t$ of true order $k_*$ (read from the Laurent coefficients; below the multiplicity only when residues cancel).
- $N_u(\tau)=h_u(\tau)\prod_{\tau_*\in\Pi_u}(\tau-\tau_*)^{2k_*}$, $h_u={\rm mean}(\bar h_t^2)+\epsilon$. $N_u$ is analytic on $\Delta_u$, and $N_u(\tau_*)$ is a non-zero multiple of ${\rm mean}(\bar P^2)$, so a failure of (N$_{\rm LN}$) is a zero of $N_u$ [exact].
- $\hat\tau_u$: a zero of smallest modulus of $N_u$ in $\Delta_u$ ($\infty$ if none); $\hat r_u=1/|\hat\tau_u|$; $\hat m=\max_{u\in\mathcal B}\hat r_u$. An unresolvable coincidence of poles is counted as a zero of $N_u$; that only shrinks the computed region.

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

### Proposition 1.8 (what the root test should read) [exact leading term; truncation: the leading Darboux term, finite $k$]
When the nearest singularities are final-LN zeros of odd order $j_q$, with $h_u=g_q(\tau-\zeta_q)^{j_q}+\dots$, the output coefficients are
$$c_k=\sum_q2\,{\rm Re}\Big[C_q\,\zeta_q^{-k}\frac{k^{j_q/2-1}}{\Gamma(j_q/2)}\Big](1+O(1/k)),\qquad C_q=\frac{{\rm head}(\zeta_q)\,\bar h_t(\zeta_q)}{\big((-\zeta_q)^{j_q}g_q\big)^{1/2}},$$
with $q$ over one zero per conjugate pair, $C_q$ on the output coordinates of its own position, and the square root on the continued branch.
- The root-test estimator `rootR` (envelope $e_k=\max(n_{k-7},\dots,n_k)$, $n_k=\|c_k\|_2$, least-squares slope over $k\in[K/2,K]$) reads $\rho\,e^{s_K/2}$ for $n_k\propto k^{-1/2}\rho^{-k}$ (Lemma E0, closed): ×1.050 at $K=24$ and ×1.032 at $K=32$ for $\rho>1$; ×1.029 and ×1.022 for $\rho<1$.
- Zeros beyond $1.3/\hat m$ contribute a share of $n_k^2$ of about $(M_{\rm far}/M_{\rm near})\,1.3^{-2k}$ **[truncation: the far $|C|$ taken equal to the near]**.
- At an inner-LN attaining zero the type is not proved, so no prediction is made.

*Proof.* $LN=c\,h_u^{-1/2}$ and $h_u^{-1/2}=g_q^{-1/2}(-\zeta_q)^{-j_q/2}(1-\tau/\zeta_q)^{-j_q/2}(1+O(\tau-\zeta_q))$; the Darboux transfer with $\alpha=j_q/2$. ∎

### 1.9 Computing $\hat m$
- **Certified count [exact; the argument principle, quoted].** On $|\tau|=(1\mp\eta)/\hat m$, for every LN source at every position: the zeros of every $\cosh z$ and $\sigma$ (the pole list) are counted and matched one to one with Newton roots; the zeros of $N_u$ equal the winding of $h_u$ plus $\sum2k_*$; zero zeros inside, and the resolved count in the annulus. The square root is continued by unwrapping the phase of $h_u$ along the path from 0.
- **Sampling [not exact: a sampling criterion].** A count is accepted only if $|f'/f|\cdot\Delta\ell<\pi/2$ at every sample ($\Delta\ell$ the arc to the next sample, $f'$ by the same finite difference Newton uses). This makes aliasing unlikely, not impossible; a missed zero would also break the one-to-one match with the Newton list in the annulus count.
- **Monodromy test at an inner LN [exact].** A non-trivial monodromy around $|\tau-\hat\tau|=\varepsilon|\hat\tau|$ proves a genuine singularity inside that circle, so the radius is at most $(1+\varepsilon)|\hat\tau|$.
- **Bug test [exact].** A computed $1/\hat m<1/m$ is impossible by Theorem 1.4.

---

## 2. The order-1 operator, the scale along a direction, and the cap

Throughout §§2.1–2.5, $R$ is dropped: they concern $\Phi_1$ on $\mathbb R^P$ **[truncation: $R$ dropped at order 1; it re-enters in §2.6 and §6]**.

### Theorem 2.1 (the unconstrained order-1 step) [exact for $\Phi_1$ on $\mathbb R^P$]
With $\Omega=0$ the least-norm minimiser of $\Phi_1$ is $d_{\rm GN}=-G^+\bar g$; with L2, $-(G+\lambda_2I)^{-1}(\bar g+\lambda_2\theta)$. If $d_{\rm GN}\in R$ it is $d_{(1)}$. For squared error, $d_{\rm GN}=-\sum_{\lambda_k>0}\lambda_k^{-1}(\bar g\cdot\hat\phi_k)\hat\phi_k$ with $\bar g\cdot\hat\phi_k=\sqrt{\lambda_k}\,\bar e_k$. With the Gauss–Newton transport $Gd$ (Theorem 3.2's order-1 term without the residual-curvature part), the prior mean of the gradient after this step is $\bar g+Gd_{\rm GN}=(I-GG^+)\bar g=0$.

*Proof.* Normal equations $Gd=-\bar g$ with $\bar g\in{\rm range}(G)$, and least norm; with L2 the objective is strictly convex. The mode identities come from $\Psi\hat\phi_k=\sqrt{\lambda_k}v_k$. ∎

A partial step $d=-\eta\tilde P\bar g$ carries $(I-\eta G\tilde P)\bar g$; in a basis where both are diagonal, $(1-\eta\lambda_k\tilde p_k)\bar g_k$, whose sign flips when $\eta\lambda_k\tilde p_k>1$.

### Theorem 2.2 (exact forms of $G^+$ on range(G)) [exact]
1. Spectral: $G^+=\sum_{\lambda_k>0}\lambda_k^{-1}\hat\phi_k\hat\phi_k^\top$.
2. Resolvent limit: $G^+\bar g=\lim_{\mu\to0^+}(G+\mu I)^{-1}\bar g$.
3. Contour: $G^+=\frac1{2\pi i}\oint_\Gamma z^{-1}(zI-G)^{-1}dz$, $\Gamma$ enclosing the non-zero spectrum and not 0.
4. Gradient flow: $G^+\bar g=\int_0^\infty e^{-sG}\bar g\,ds$.
5. $K$ gradient steps at rate $\alpha$ from 0 give $-F_K(G)\bar g$, $F_K(\lambda)=(1-(1-\alpha\lambda)^K)/\lambda\to\lambda^{-1}$ for $0<\alpha\lambda<2$.
6. Newton–Schulz: $X_{j+1}=X_j(2I-GX_j)$, $X_0=\alpha G$, $0<\alpha<2/\lambda_{\max}^2$, converges to $G^+$; per eigenvalue $1-\lambda x_{j+1}=(1-\lambda x_j)^2$.

*Proof.* Each is a scalar identity in $\lambda>0$ applied through the spectral theorem; on $\lambda=0$ every form gives 0 on the range. ∎

None is cheap on the full $G$ at LLM scale; a practical method uses a structured $\tilde G$ (Kronecker per weight matrix, or diagonal in a rotated basis).

### Theorem 2.3 (the error measure) [exact for $\Phi_1$, $\Omega=0$, (H1)]
For any $\tilde d$, $\Phi_1(\tilde d)-\Phi_1(d_{\rm GN})=\tfrac12(\tilde d-d_{\rm GN})^\top G(\tilde d-d_{\rm GN})$. Errors cost in proportion to the eigenvalue; errors in null$(G)$ cost nothing at order 1 and are limited by $R$ and the higher orders.

*Proof.* Expand about the minimiser; the linear term $(\bar g+Gd_{\rm GN})\cdot(\tilde d-d_{\rm GN})=0$. ∎

### Theorem 2.4 (the scale of a direction) [exact for $\Phi_1$]
For $u$ with $u^\top Gu>0$, $\min_\eta\Phi_1(\eta u)$ is attained at $\eta^*=-\bar g\cdot u/(u^\top Gu)$, $u^\top Gu=\tfrac1n|\Psi u|^2$ for squared error (one forward-mode product). It also minimises Theorem 2.3's error over $\eta$. For cross-entropy $\Psi u\ne0$ does not imply $u^\top Gu>0$.
- For any symmetric PSD $\tilde G$ with $\bar g^\top\tilde G^+\bar g\ne0$ and $u=-\tilde G^+\bar g$, $\eta^*$ computed with $\tilde G$ in place of $G$ is exactly 1. So $\eta^*$ computed with the true $G$ reads how wrong $\tilde G$ is along the step and corrects its scale, not its direction.
- On a batch, $|\Psi_Bu|^2/(|B|\cdot\text{points per sample})$ is unbiased for $u^\top Gu$; the ratio is a biased estimate of $\eta^*$.

*Proof.* Minimise the quadratic in $\eta$. For $\tilde G$: $\bar g^\top\tilde G^+\bar g/\bar g^\top\tilde G^+\tilde G\tilde G^+\bar g=1$. ∎

### Theorem 2.5 (the excess at that scale, and an inexact reference) [exact for $\Phi_1$, (H1), $\bar g\ne0$, $u^\top Gu>0$]
Let $d=d_{\rm GN}$ and $\cos_G(u,d)=u^\top Gd/\sqrt{u^\top Gu\,d^\top Gd}$.
1. $\Phi_1(\eta^*u)-\Phi_1(d)=\tfrac12d^\top Gd\,(1-\cos^2_G(u,d))$, and $-\Phi_1(d)=\tfrac12d^\top Gd$. So the scaled step keeps the fraction $\cos^2_G(u,d)$ of the order-1 decrease: $\hat e:=1-\cos^2_G\in[0,1]$.
2. With $e:=\|u-d\|_G^2/\|d\|_G^2$, $\hat e\le e$, with equality iff $\eta^*=1$.
3. If a reference $u_0$ has $-\Phi_1(u_0)>0$ and $\delta_0:=\Phi_1(u_0)-\Phi_1(d)\ge0$, the ratio $\hat e_c$ computed against $u_0$ satisfies $\hat e-\hat e_c=\delta_0(1-\hat e)/(D-\delta_0)\ge0$, $D=-\Phi_1(d)$: an inexact reference errs toward accepting the direction.
4. With L2, the same with $G+\lambda I$ and $\bar g+\lambda\theta$, and (H1) not needed.

*Proof.* Theorem 2.3 gives $\Phi_1(x)-\Phi_1(d)=\tfrac12\|x-d\|_G^2$; minimise over $\eta$: the minimum is $\tfrac12(d^\top Gd-(u^\top Gd)^2/u^\top Gu)$. Item 2: $\eta=1$ is admissible. Item 3: with $A=\Phi_1(\eta^*u)-\Phi_1(d)$, $\hat e_c-\hat e=\delta_0(A-D)/(D(D-\delta_0))$ and $A-D=\Phi_1(\eta^*u)\le0$. ∎

It is not the best step's excess (order 1, $R$ dropped), not the excess of a capped step (that is $\tfrac12\|\eta u-d\|_G^2\ge$ item 1), and not the realised loss. For a lagged operator $u_L=-G_{k-L}^+\bar g$ scored against $G_k$, $\hat e(L)=1-\cos^2_{G_k}(u_L,d)$, which needs (H1) for $G_k$.

### Theorem 2.6 (the scale at order $k$, and the radius along $u$) [exact; analytic networks, squared error, $\Omega=0$; with L2 add $\tfrac{\lambda_2}2|\theta+\eta u|^2$]
Let $\rho(u)$ be the radius of $\eta\mapsto\hat Y(\theta+\eta u)$; $\rho(u)\ge1/\max_sr_s(u)$, with equality under G′ (BS Theorem 3). With $a_j=\bar E\cdot P_j(u)/n$ and $b_{jl}=P_j(u)\cdot P_l(u)/n$,
$$\phi_k(\eta)=\sum_{j=1}^k\eta^ja_j+\tfrac12\sum_{j,l=1}^k\eta^{j+l}b_{jl}$$
is the order-$k$ objective along $u$. On every $[0,\eta_1]$ with $\eta_1<\rho(u)$, $\phi_k\to\bar J(\theta+\eta u)-\bar J(\theta)$ uniformly. If the minimum of the true line objective over $[0,\rho(u))$ is attained at a unique strict $\eta^\dagger<\rho(u)$, the minimisers of $\phi_k$ on $[0,\eta_1]$, $\eta_1\in(\eta^\dagger,\rho(u))$, converge to $\eta^\dagger$. For $k=1$ the minimiser is $\eta^*$ when $0\le\eta^*\le\eta_1$. For an entire network $\rho=\infty$.

*Proof.* A power series converges uniformly on compact subsets of its disc; $\phi_k$ is continuous in the partial sums; minimisers of uniformly convergent functions on a compact interval converge to a strict unique minimiser. ∎

- **Beyond $\rho(u)$ [exact].** The series diverges there (BS Theorem 3.3 under G′), so an order-$k$ line model minimised on an interval past $\rho(u)$ is not an approximation of the loss there; outside the radius the line objective is the real loss.
- **Cross-entropy.** The line series of the loss also has the zeros of each point's softmax denominator $\sum_ce^{\hat Y_{i,c}}$, which are not network sources; $\phi_k$ may diverge before $\rho(u)$. The order-$k$ scale on cross-entropy needs the loss series' own radius **[open]**.
- **Computing it.** $P_1(u),\dots,P_k(u)$ are the Taylor coefficients of a forward pass along $u$ (Taylor mode). $\rho(u)$ can be read off the same coefficients by the root test **[truncation: finite $k$]**. For one hidden layer of tanh under G, $\rho=1/\max_j(|\nabla z_j\cdot u|/\kappa_j)$, from the same Jacobian–vector product [exact, BS Theorem 2]. On a batch, $b_{jl}$ and $a_1=\bar g\cdot u$ are estimable; $a_{j\ge2}$ come from the batch residual with no filter [batch estimate].

### 2.7 Linearised source rates, and the ellipsoid cap

**Rates [truncation: each source's input linearised in η].** With $\delta(\cdot)$ the first Taylor coefficient along $d$:
- tanh at $z_j$: $r_j=|\delta z_j|/\kappa_j$, $\kappa_j=(z_j^2+\pi^2/4)^{1/2}$.
- LayerNorm, centred input $c$, $\epsilon_{\rm LN}>0$: ${\rm var}(c+\eta\delta c)+\epsilon_{\rm LN}=A\eta^2+B\eta+C_0$ with $A=\overline{\delta c^2}$, $B=2\overline{c\,\delta c}$, $C_0=\overline{c^2}+\epsilon_{\rm LN}$. By Cauchy–Schwarz $B^2\le4A(C_0-\epsilon_{\rm LN})<4AC_0$, so both roots have modulus $\sqrt{C_0/A}$ and $r=\sqrt{A/C_0}$.
- Softmax denominator $\sum_sw_se^{\eta a_s}$, $w_s>0$: no zero while $|\eta|(\max a-\min a)/2<\pi/2$, since every term then has positive real part after a common phase. So $r\le(\max a-\min a)/\pi$ is a valid rate bound.

**Theorem 2.7 (the ellipsoid cap: what replaces ε) [exact for the relaxation stated].**
1. Each rate is bounded by a quadratic form: $r_j^2=(\nabla z_j\cdot d)^2/\kappa_j^2$; LN $r^2=\overline{\delta c^2}/C_0$; softmax $r^2\le\frac4{\pi^2}\sum_s(a_s-\bar a)^2$. So $\max_sr_s(d)^2\le d^\top Cd$ with $C=\sum_sC_s\succeq0$, and the ellipsoid $\{d^\top Cd<1\}$ lies inside the region where every linearised rate is below 1.
2. **[truncation: $G$ and $C$ replaced by their diagonals $\lambda_k,c_k$ in a basis.]** The minimiser of $\Phi_1$ over the closed ellipsoid is $d_k=-\bar g_k/(\lambda_k+\mu c_k)$ ($0$ where $\lambda_k+\mu c_k=0$), with $\mu=0$ if the unconstrained step satisfies $\sum c_kd_k^2\le1$, else the unique root of $\sum_kc_k\bar g_k^2/(\lambda_k+\mu c_k)^2=1$.
3. $\mu$ is a multiplier (the order-1, diagonal, ellipsoid form of BS Theorem 8's $\nu$), an output of the step. $\mu c_k$ is large exactly in the directions that move a source input fast against its distance to its singularity, and zero where no source sees.

*Proof.* (1) $\max a-\min a\le2\max|a_s-\bar a|\le2|a-\bar a|$, and a maximum of non-negative numbers is at most their sum. (2) The diagonal problem is convex; KKT with complementary slackness is sufficient; the constraint sum is strictly decreasing in $\mu$ wherever $c_k\bar g_k\ne0$. Directions with $\lambda_k=c_k=0$ have $\bar g_k=0$ under (H1), and least norm gives 0. ∎

The ellipsoid can be far smaller than the linearised region (up to the number of sources times), so Theorem 2.7 gives the step's shape; its scale is set by Theorem 2.6 along $d(\mu)$, capped at $\rho(d(\mu))$.
*Estimating $c_k$ [exact in mean].* One backward pass of $\sum_s\xi_sa_s(\theta)$ with independent random signs $\xi_s$, $a_s$ the gradients of $z_j/\kappa_j$, $c_f/\sqrt{D_cC_0}$ and $\frac2\pi(S_s-\bar S)$ (with $\kappa$, $C_0$ held fixed), gives $v$ with $\mathbb E[vv^\top]=C$, so $c_k=\mathbb E[(Q^\top v)_k^2]$.

### 2.8 A right-hand side outside range(G) [exact]
A first moment built from gradients at earlier weights (SOAP's $m$) need not lie in ${\rm range}(G(\theta))$: $G$'s null directions move with θ. Then CG on $Gu=-m$ does not converge (the null part of the residual stays, and the iterates' null part can grow), so "CG on $m$" is not $-G^+m$. The order-1 object is $-G^+P_{\rm range}m$: project onto ${\rm range}(G)$, or remove the known exact null directions, before any solve or $G^+$ form.
On the bench the known exact null directions are the attention $q/k$ and $v/o$ symmetries, and for cross-entropy the shift of `hb` and `head` over outputs (softmax is shift-invariant); these two are not null for squared error. The LayerNorm radial direction is null only up to $\epsilon_{\rm LN}$.

### 2.9 Block-diagonal operators [exact for $\Phi_1$]
For $\tilde P={\rm blockdiag}_\mu(G_\mu^+)$, the operator term $O$ of Proposition 5.3 vanishes for every $x\in{\rm range}(G)$ iff $(\tilde P-G^+)x\in{\rm null}(G)$ for all such $x$, which holds when $G$ is block-diagonal **[truncation: cross-tensor blocks dropped]**.

---

## 3. Memory: what a step carries to the next

### Theorem 3.1 (a step moves the residual's law deterministically) [exact]
$\bar E_t^-:=\mathbb E[E_t\mid\mathcal I_{t-1}]=\bar E_{t-1}+w_{t-1}$, $w_{t-1}=\hat Y(\theta_t)-\hat Y(\theta_{t-1})$, and ${\rm Cov}(E_t\mid\mathcal I_{t-1})={\rm Cov}(E_{t-1}\mid\mathcal I_{t-1})$. The same holds for cross-entropy with $s(Y)$.

*Proof.* $\theta_t$ is a function of $\mathcal I_{t-1}$ and $\hat Y$ is target-free, so $E_t-E_{t-1}=w_{t-1}$ is known; a known shift moves the mean and leaves the covariance. ∎

So a perfect memory keeps the posterior law of the residual on all $n$ points; with no distributional form (BS §1) that needs all its moments (BS Theorem 13). Every cheaper memory below is a stated reduction of it.

### Theorem 3.2 (the gradient's prior: the transport term) [exact; $\hat Y$ twice continuously differentiable on the segment]
With $\bar g_t=\Psi(\theta_t)^\top\bar E_t/n$ and $\bar L_{t-1}(\theta)=\frac1{2n}|\bar E_{t-1}+\hat Y(\theta)-\hat Y(\theta_{t-1})|^2$,
$$\mathbb E[\nabla L(\theta_t)\mid\mathcal I_{t-1}]=\bar g_{t-1}+T_{t-1},\qquad T_{t-1}=\int_0^1\bar H_{t-1}(\theta_{t-1}+\tau d_{t-1})\,d\tau\;d_{t-1},$$
$\bar H_{t-1}$ the Hessian of $\bar L_{t-1}$ (Gauss–Newton part plus the residual-curvature part). For cross-entropy, $\bar L_{t-1}$ is the cross-entropy with labels $\bar s$.

*Proof.* $\nabla L(\theta_t)=\Psi(\theta_t)^\top E_t/n$ with $\Psi(\theta_t)$ known given $\mathcal I_{t-1}$; by Theorem 3.1 the conditional mean is $\nabla\bar L_{t-1}(\theta_t)$, and $\nabla\bar L_{t-1}(\theta_{t-1})=\bar g_{t-1}$. The integral is the fundamental theorem of calculus. Cross-entropy is affine in $s(Y)$ (BS Theorem 9). ∎

- **Order $k$ [truncation: Taylor degree $k$ in τ at τ = 1].** $T^{(k)}=\sum_{j=1}^k\frac1{j!}D^j(\nabla\bar L_{t-1})(\theta_{t-1})[d,\dots,d]$. $T^{(1)}=\bar H d$; dropping the residual curvature gives $Gd$ **[truncation]**.
- **Radius [exact].** For squared error and analytic networks the series converges at τ = 1 when $1/\max_ur_u(d)>1$ (BS Theorem 3.2's argument with compactness: on a closed disc inside $|\tau|<\min_u|\tau_u|$ every input stays a positive distance from its singular set, so $\Psi$ is analytic there too). For cross-entropy the radius is at least the smaller of that and the distance to the nearest zero of a point's loss softmax denominator, counted as one more source per point; an outputs-only root test does not see these zeros.
- **Momentum.** Heavy-ball $m_t=\beta m_{t-1}+(1-\beta)\hat g_t$ uses $\beta m_{t-1}$ in place of the transported prior $\bar g_{t-1}+T_{t-1}$: it drops $T$. After a full order-1 Gauss–Newton step the prior mean is 0 (Theorem 2.1), while momentum still carries $\beta m_{t-1}$.

### Theorem 3.3 (one direction: the gain) [exact under the hypotheses; truncation as marked]
Hypotheses: each $B_t$ drawn uniformly, independently of the targets and of earlier batches; $P^-_t+\varsigma_t^2>0$. Fix a unit $q$ in weight space. $x_t=\nabla L(\theta_t)\cdot q$ with prior mean $m^-_t$ (Theorem 3.2) and prior variance $P^-_t$; reading $\hat x_t=\hat g_t\cdot q=x_t+\xi_t$. Then $\mathbb E[\xi_t\mid\text{targets},\mathcal I_{t-1}]=0$; let $\varsigma_t^2=\mathbb E[\xi_t^2\mid\mathcal I_{t-1}]$.
- **[truncation: conditioning reduced to the one scalar reading in direction $q$.]** The best affine predictor of $x_t$ from $\hat x_t$ is $m^-_t+\chi_t(\hat x_t-m^-_t)$, $\chi_t=P^-_t/(P^-_t+\varsigma_t^2)$. If the conditional mean depends on what is seen only through $\hat x_t$ and is affine in it (the analogue in direction $q$ of BS Theorem 12's hypothesis), it is $\mathbb E[x_t\mid\mathcal I_{t-1},\hat x_t]$. Without the affine part, degree-$m$ polynomials converge to that conditional mean (BS Theorem 13's argument; **[truncation: degree $m$]**). Neither is $\mathbb E[x_t\mid\mathcal I_t]$ unless the reduction loses nothing.
- With the innovation $\nu_t=\hat x_t-m^-_t$, $\mathbb E[\nu_t^2\mid\mathcal I_{t-1}]=P^-_t+\varsigma_t^2$, so $\chi_t=1-\varsigma_t^2/\mathbb E[\nu_t^2\mid\mathcal I_{t-1}]$.

*Proof.* Slope ${\rm Cov}(x,x+\xi)/{\rm Var}(x+\xi)$ with the cross term zero; likewise $\mathbb E\nu^2$. ∎

$\chi$ is a weight-basis gain. It is not BS Theorem 12's per-kernel-mode $\chi_k$. One scalar filter per basis direction is exact when the prior and reading-noise covariances are both diagonal in that basis **[truncation otherwise: off-diagonal covariance dropped]**; the basis is held fixed between refreshes **[truncation]**. Heavy-ball momentum is this filter with $T$ dropped and the gain held constant ($\beta=1-\chi$).

### Lemma 3.4 (the reading noise) [exact]
1. **Within one batch.** For any reading that is a batch mean of per-point values $u_i$, BS Theorem 11 gives variance $c_B$ times the population variance of the $u_i$. It is estimated without bias by $c_B\,s^2_B\,(n-1)/n$ ($s_B^2$ the sample variance with divisor $|B|-1$), with $f=|B|-1$ degrees of freedom; with sequences as sampling units, $|B|$ counts sequences.
2. **Two halves.** Split $B$ ($|B|=2h$, drawn without replacement) uniformly into halves with batch gradients $\hat g_1,\hat g_2$. For fixed targets ${\rm Var}(\hat g\cdot q)=(1-|B|/n)\,\mathbb E[(\hat g_1\cdot q-\hat g_2\cdot q)^2]/4$. It has $f=1$, so it is noisier than item 1 (Theorem 4.4).

*Proof.* (1) Theorem 11's variance and the unbiasedness of the finite-population sample variance. (2) With population variance $\sigma^2$: a mean of $h$ points has variance $\frac{\sigma^2}h\frac{n-h}{n-1}$, two disjoint means covariance $-\sigma^2/(n-1)$, so $\mathbb E(\hat g_1-\hat g_2)^2=\frac{2\sigma^2n}{h(n-1)}$, while ${\rm Var}\,\hat g=\frac{\sigma^2}{2h}\frac{n-2h}{n-1}$; the ratio is $(n-2h)/(4n)$. ∎

### Lemma 3.5 (where the reading must come from) [exact]
1. If step $t$'s scale uses the targets of $B_{t+1}$, then $\theta_{t+1}$ is not a function of $\mathcal I_t$, and Theorems 3.1–3.3 do not hold as derived. Reading the scale on sequences no later step trains on restores the setting, with those targets in $\mathcal I_t$. At order 1, if $\eta^*$ is read on $S\subseteq B_{t+1}$, the reading on $S$ at $\theta_{t+1}$ has zero order-1 slope along $u_t$.
2. The same holds for a transport estimate that uses $B_t$ (the old weights on the new batch): the prior is then correlated with the reading, and Theorem 3.3's gain formula does not hold.
3. BS Theorem 11's unbiasedness is for a batch read at weights that do not depend on it. A batch $B_j$, $j\le k$, used in training is not such a batch at $\theta_k$, so the mean of re-evaluated past-batch gradients is not an unbiased reading of $\nabla L(\theta_k)$, nor the prior of Theorem 3.2. The size of this bias is **[open]**.

*Proof.* (1)–(2) the proofs of Theorems 3.1–3.3 use that $\theta_t$ is a function of $\mathcal I_{t-1}$. Order 1: $\eta=-\hat a_1/(u^\top\hat G_Su)$ makes $\hat a_1+\eta u^\top\hat G_Su=0$. (3) $\theta_k$ depends on $B_j$'s targets. ∎

### Theorem 3.6 (the scalar filter over time) [exact for the recursion, under $q_t\ge0$]
Let $P^-_t$, $P_t$ be the scalar filter's mean-square errors before and after its update (not conditional variances given $\mathcal I_t$). Then $P_t=(1-\chi_t)P^-_t$. Define $q_t=P^-_{t+1}-P_t$; **$q_t\ge0$ is a hypothesis** (the information in $\mathcal I_t$ can make it fail). Then $P^-_{t+1}=P^-_t\varsigma_t^2/(P^-_t+\varsigma_t^2)+q_t$.
- If $q_t=0$ and $\varsigma_t^2=\varsigma^2>0$: $\chi_t=P^-_0/(\varsigma^2+(t+1)P^-_0)$, decaying like $1/t$.
- If $q_t=q>0$ and $\varsigma^2$ are constant: $P^-_t\to(q+\sqrt{q^2+4q\varsigma^2})/2$, and the gain levels off.

*Proof.* First case: $1/P^-_{t+1}=1/P^-_t+1/\varsigma^2$. Second: the map $P\mapsto P\varsigma^2/(P+\varsigma^2)+q$ is increasing with slope $\varsigma^4/(P+\varsigma^2)^2<1$ on $P\ge0$, with the stated unique fixed point. ∎

### Theorem 3.7 (the frozen transported recursion and its stability) [exact for the frozen linear recursion; model: frozen recursion for several steps of training]
**[truncation: order 1, $\bar g_t=\bar g_k+G(\theta_t-\theta_k)$, $R$ dropped; $G,\tilde G,\tilde P,\eta,w$ frozen at $\theta_k$; transport $\tilde Gd$ with $\tilde G$ diagonal in SOAP's basis; deterministic gradients; bias correction ignored.]** As a description of training it is **[model: frozen linear recursion]**. $m_t$ is the memory before $\bar g_t$ enters, $e_t=\theta_t-\theta_k$, $\tilde P$ symmetric positive definite, $\eta>0$, $w\in[0,1)$.
- With transport: $m_{t+1}=w(m_t+\tilde Gd_{t-1})+(1-w)\bar g_t$, $d_{t-1}=-\eta\tilde Pm_t$, $\theta_{t+1}=\theta_t-\eta\tilde Pm_{t+1}$. Without: $m_{t+1}=wm_t+(1-w)\bar g_t$.

1. $(m_t,e_t)$ follows $x_{t+1}=Mx_t+c$ with $c=((1-w)\bar g_k,\,-\eta(1-w)\tilde P\bar g_k)$ and
$M=\begin{pmatrix}wA&(1-w)G\\-\eta w\tilde PA&I-\eta(1-w)\tilde PG\end{pmatrix}$, $A=I-\eta\tilde G\tilde P$ (transport) or $A=I$ (none).
2. If $G=\tilde G={\rm diag}(\lambda_q)$ and $\tilde P={\rm diag}(p_q)$, $M$ splits into 2×2 blocks; with $a_q=\eta p_q\lambda_q$ the eigenvalues solve $\mu^2-(1+w-a_q)\mu+w(1-a_q)=0$ (transport) or $\mu^2-(1+w-(1-w)a_q)\mu+w=0$ (none). For $a_q>0$ the block radius is below 1 iff $a_q<2$ (transport, any $w$) or $a_q<2(1+w)/(1-w)$ (none). At $a_q=0$ the eigenvalues are 1 and $w$.
3. For every $e$ with $Ge=0$, $M(0,e)=(0,e)$. So if $G$ is singular, the spectral radius of the full $M$ is at least 1 for every $\eta,w,\tilde G,\tilde P$. $N=\{(0,e):Ge=0\}$ is invariant, and stability is read on the quotient by $N$ (the spectral radius of $\Pi M\Pi$ on $N^\perp$ when $N$ is known exactly).

*Proof.* (1) $m_t+\tilde Gd_{t-1}=Am_t$; substitute $\bar g_t=\bar g_k+Ge_t$ and $e_{t+1}=e_t-\eta\tilde Pm_{t+1}$. (2) The blocks have trace $1+w-a$, determinant $w(1-a)$ (transport) and trace $1+w-(1-w)a$, determinant $w$ (none). Jury's conditions [quoted]: $p(1)=a(1-w)>0$; $p(-1)=(1+w)(2-a)$ (transport), $2(1+w)-(1-w)a$ (none); $|p(0)|<1$. (3) Substitution. ∎

In this model transport narrows the stable range at $w>0$. Near-null directions have eigenvalues just below 1 ($p(1)\to0$), so a quotient radius near 1 says little; the informative boundary is an eigenvalue leaving through $-1$.

---

## 4. The gain and its estimators

**Setting** (one direction $q$, step $t$): prior error $\tilde x=x-m^-$ (mean 0, variance $P$ given $\mathcal I_{t-1}$); noise ξ (mean 0 given the targets and $\mathcal I_{t-1}$, variance $\varsigma^2$); innovation $\nu=\tilde x+\xi$, $S=P+\varsigma^2$, $\chi=P/S$; update $m^-+\hat\chi\nu$; effective weight $w=\mathbb E[\hat\chi\nu^2]/\mathbb E\nu^2$; excess $\Delta=\mathbb E(\hat\chi\nu-\tilde x)^2-\mathbb E(\chi\nu-\tilde x)^2$.

**Per-point contributions.** For fixed targets the reading is a batch mean $\frac1{|B|}\sum_{i\in B}u_i$. $\sigma_u^2$ is their population variance and $\kappa_u=\mu_4/\sigma_u^4$ their kurtosis, a measured input. A mean of $m$ iid values has kurtosis $k_m=3+(\kappa_u-3)/m$ [exact, w.r.] (the 3 is $\mathbb EY^4=\kappa_4+3\sigma^4$, not a Gaussian assumption). Noise readings (Lemma 3.4): (a) two halves, $\hat\varsigma^2=(r_a-r_b)^2/4$, $f=1$; (b) within batch, $f=|B|-1$.

**Marks used here.** [exact, w.r.]: distribution-free for batches drawn with replacement ($n\to\infty$); without replacement there are corrections of relative order $|B|/n$, given by Theorem 11's falling factorials **[truncation: $|B|/n$]**. **[truncation: first order in $T^{-1/2}$]**: a delta-method expansion; needs finite 4th moments.

**The gain is a truncation.** $\chi$ is Theorem 3.3's weight-basis gain. Its affine form is the degree-1 truncation of BS Theorem 13's series, exact only under **(H_aff)** $\mathbb E[\tilde x\mid\nu,\hat\varsigma^2,\mathcal I_{t-1}]=\chi\nu$. BS §9's verification case needed degree 3. No trust level is introduced: every weight below is computed from moments.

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
4. **Unclipped:** $w=\chi$, but $\Delta$ contains $\mathbb E[\hat\varsigma^4/\nu^2]$, which no finite set of moments bounds (infinite when ν has a density positive at 0).

*Proof.* $(1-\hat\varsigma^2/\nu^2)_+\nu^2=D_+$, $x_+=(x+|x|)/2$, $\mathbb ED=P$; lower bound Hölder, upper Cauchy–Schwarz. (1) $\nu^2-\hat\varsigma^2=\nu_a\nu_b$, $\mathbb E|D|=(\mathbb E|\nu_a|)^2$, $S=\mathbb E\nu_a^2/2$, and $(\mathbb E|Y|)^2\ge(\mathbb EY^2)^3/\mathbb EY^4$. (2) The first line is $k_m$; the second the variance of the unbiased sample variance; the third from ${\rm Cov}(\bar u^2,\sum u_i^2)=(\mu_4-\sigma^4)/m$ and ${\rm Var}\,\bar u^2=(\mu_4-3\sigma^4)/m^3+2\sigma^4/m^2$, giving ${\rm Cov}(\bar u^2,s^2)=(\mu_4-3\sigma^4)/m^2$. (3) $\hat\chi=\nu_a\nu_b/\nu^2$. ∎

### Proposition 4.3 (the code's `pi1_update` does not average) [exact inequality; which regime occurs depends on the law]
In `pi1_update`, with $F_q=x_{q,t}/x_{q,t-1}$: if its level-2 weight κ is 1 at step $t-1$, then $\kappa_t\ge1-N r_n/\max_q(F_q-1)^2$ ($r_n\le N$), so κ stays at 1 and pi1 is Theorem 4.2's single-reading estimator. If instead the pooled kurtosis $r_n$ exceeds its threshold, κ = 0 and the estimates freeze at early readings. In neither regime is pi1 a window average.
*Proof.* The threshold quantity is at least its largest term divided by $N$, and an uncentred sample kurtosis of $N$ numbers is at most $N$. ∎

### Theorem 4.4 (the predictable window estimator) [as marked]
Using only the past $T$ readings (all in $\mathcal I_{t-1}$),
$$\hat\chi^{(T)}_t=1-\frac{\bar\varsigma^2_T}{\bar\nu^2_T(1+b_T)},\qquad b_T=\frac{(\hat k_\nu-1)-\hat c}T,$$
$\hat k_\nu$ the window's kurtosis of ν and $\hat c=\widehat{\rm Cov}(\nu^2,\hat\varsigma^2)/(\bar\nu^2\bar\varsigma^2)$. An EMA with $\beta=(T-1)/(T+1)$ has the same $1/\sum a_j^2=T$ and lag $(T+1)/2$ [exact].
1. **Target [exact, any law].** $\mathbb E\sum_j\hat\varsigma^2_{t-j}/\mathbb E\sum_j\nu^2_{t-j}=1-\bar\chi^S$, $\bar\chi^S=\sum_jS_{t-j}\chi_{t-j}/\sum_jS_{t-j}$. The estimator is predictable, so Lemma 4.1(2) applies.
2. **Bias and variance [truncation: first order in $T^{-1/2}$; bias remainder $O(T^{-2})$; finite 4th moments; readings at different steps uncorrelated at 4th order, else $T\to T_{\rm eff}$].** The uncorrected ratio has bias $-(1-\chi)((k_\nu-1)-c)/T$ and variance $(1-\chi)^2v/T$, $v=(k_\nu-1)+v_\varsigma-2c$; the corrected estimator has bias $O(T^{-2})$. At χ = 0, for both readings and any $\kappa_u$ [exact, w.r.]: $(k_\nu-1)-c=2$ and $v=2(1+1/f)$. At χ > 0 these involve the prior error's 4th moment, measured inputs.
3. **Clip [exact inequality].** Clipping never raises the excess; at χ ≈ 0 its bias is at most ½ sd. Sufficient horizon [first order]: $T_{\min}=v/(4\varepsilon^2N_{\rm eff})$, at χ ≈ 0 $=(1+1/f)/(2\varepsilon^2N_{\rm eff})$: 400 (halves) or 206 ($f=31$) per direction at ε = 0.05.
4. **Drift [first order].** $\mathbb E\hat\chi-\chi_t=-L_S\dot\chi_t$, $L_S=\sum jS_{t-j}/\sum S_{t-j}$, with $\dot\chi=\chi(1-\chi)(\frac d{dt}\ln\sigma^2-\frac d{dt}\ln\varsigma^2)$. A bias in $w$ of at most ε near χ = 0 holds for any law if $T\ge T_{\min}(\varepsilon/2)$ and $\frac{T+1}2|\dot\chi|\le\varepsilon/2$ [sufficient, not necessary]; both can hold only if $|\dot\chi|\le\varepsilon/(T_{\min}(\varepsilon/2)+1)$. The MSE-optimal horizon is $T^*=(2a/\dot\chi^2)^{1/3}$, $a=(1-\chi)^2v/N_{\rm eff}$.
5. **The current reading must be excluded.** Including it with weight $a_0$ adds $w-\mathbb E\hat\chi\approx(1-\chi)((k_\nu-1)-c)a_0$ [first order], $2a_0$ at χ = 0 for any law.

*Proof.* Delta method for a ratio of means, with ${\rm Var}\,\bar\nu^2=S^2(k_\nu-1)/T$. At χ = 0 with halves, $k_\nu-1=v_\varsigma=2+(\kappa_u-3)/|B|$ and $c=(\kappa_u-3)/|B|$; within batch, Theorem 4.2(2). Clip: bias $=\frac12(\mathbb E|\hat\chi|-\mathbb E\hat\chi)\le\frac12$sd. Drift: lag of the weights. ∎

**Corollary 4.5 (pooling is forced under 1/t decay) [first order; law-free at χ ≈ 0].** With $\chi\approx1/t$ (Theorem 3.6, first case), resolving χ to relative error 1 with lag below χ needs $TN_{\rm eff}>v/\chi^2$ and $T<2t$, hence $N_{\rm eff}>(1+1/f)t$. A single direction never meets it.

### Theorem 4.6 (the per-tensor pool) [exact, second moments only]
With $\mathbf P={\rm Cov}\,\tilde x$, $\boldsymbol\Sigma={\rm Cov}\,\xi$, $\mathbf S=\mathbf P+\boldsymbol\Sigma$, for any predictable scalar gain $g$: $\mathbb E|g\nu-\tilde x|^2=g^2{\rm tr}\mathbf S-2g\,{\rm tr}\mathbf P+{\rm tr}\mathbf P$, minimised at $g^*={\rm tr}\mathbf P/{\rm tr}\mathbf S=1-\mathbb E\sum_q\hat\varsigma_q^2/\mathbb E\sum_q\nu_q^2$. Its excess over the best matrix gain $K=\mathbf P\mathbf S^{-1}$ ($\mathbf S$ invertible) is ${\rm tr}[(g^*I-K)\mathbf S(g^*I-K)^\top]$, $=\sum_qS_q(\chi_q-g^*)^2$ in the diagonal case. It is invariant under orthogonal changes of basis, so it needs no transport at a basis refresh.
*Proof.* ${\rm Cov}(\nu,\tilde x)=\mathbf P$, $K\mathbf S=\mathbf P$. ∎

**Proposition 4.7 (the per-step pool has a floor) [exact inequality; first order].** At $g^*\approx0$ the clip bias of a per-step pooled $\hat g_t$ is at most $\frac12\sqrt{v_{\rm pool}}$, $v_{\rm pool}={\rm Var}(\sum\nu^2-\sum\hat\varsigma^2)/({\rm tr}\mathbf S)^2$; over a $T$-step window, $\frac12\sqrt{v_{\rm pool}/T}$. If directions were uncorrelated at 4th order, $v_{\rm pool}=v/N_{\rm eff}$ with $N_{\rm eff}=({\rm tr}\mathbf S)^2/{\rm tr}\mathbf S^2$; directions share the batch, so cross-direction 4th cumulants add. Define $N_{\rm eff}:=v/v_{\rm pool}$, estimable from the run's sums.

### Theorem 4.8 (shrinkage toward the pool) [exact as the best affine predictor with one common slope, under $\hat\chi_q=\chi_q+e_q$, $\mathbb E[e_q\mid\chi_q]=0$, S-weighted moments; the plug-in is a truncation]
The best affine predictor of $\chi_q$ from $\hat\chi_q$ is $g^*+\lambda(\hat\chi_q-g^*)$, $\lambda=\tau^2/(\tau^2+\bar s^2)$, with $\tau^2$ the S-weighted variance of χ over the tensor and $\bar s^2$ the mean noise variance of $\hat\chi_q$; plug-ins $\hat s_q^2=(1-\hat\chi_q)^2\hat v_q/T$, $\hat\tau^2={\rm Var}_S\hat\chi-\overline{\hat s^2}$ clipped at 0. λ is computed from moments, not tuned. A design that uses it raises the owner question under BS §0 (no per-mode trust levels).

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

The plug-in $\hat g^*_W\approx\sum_q(\nu_q^2-\hat\varsigma_q^2)/\hat\lambda_q\big/\sum_q\nu_q^2/\hat\lambda_q$ is a ratio of sums **[truncation: plug-in; $\hat\lambda$ for $G$; $W$ diagonal in SOAP's basis]**; that it has Theorem 4.4(2)'s error structure with $\mathbf S\to W\mathbf S$ is not derived. With a scale that depends on $m$ (Theorem 2.4's $\eta^*$, or a cap), items 4–5 are exact only for a predictable scale; Theorem 4.10 covers the gain-dependent case.

### Theorem 4.10 (the per-step best gain for a step whose scale depends on the gain)
**Setting.** Prior mean $m^-$ predictable; $x,m^-,\tilde x\in{\rm range}(G)$ (after projection, §2.8). $u(g)=-\tilde G^+(m^-+g\nu)=a+gb$, $a=-\tilde G^+m^-$, $b=-\tilde G^+\nu$. Hypotheses **(H)**: $g,a,\tilde G$ predictable; $u^\top Gu>0$; ${\rm span}\{a,b\}$ not $G$-degenerate; $\hat\rho$ continuous in the direction (an assumption for a finite-order root test). The step is $c(g)u(g)$ with $c$ the design's scale, $c(g)u(g)={\rm sign}(\hat\eta)\min(|\hat\eta|,r\hat\rho(u))\,u$ (a two-sided cap at $r\hat\rho$), and 0 when the scale's denominator is $\le0$.

1. **Target [exact, trivial].** $\bar J_t(g)=\mathbb E[J(\theta_t+c(g)u(g))\mid\mathcal I_{t-1}]$. If $g^\circ$ minimises it, $\bar J_t(g^\circ)\le\bar J_t(g_0)$ for every fixed $g_0$. A statement about the conditional expectation at one state, not the realised loss; an estimate of $g^\circ$ can lose. It replaces Theorem 4.9(5) whenever $c$ depends on $g$.
2. **Order 1, uncapped, oracle scale [exact for $\Phi_1$ given $u$, under (H)].** At $\eta^*(u)=-x\cdot u/u^\top Gu$, per realisation $\Phi_1(\eta^*u)=-\tfrac12f(g)$, $f(g)=(\alpha+g\beta)^2/(A+2gB+g^2C)$, $\alpha=x\cdot a$, $\beta=x\cdot b$, $A=a^\top Ga$, $B=a^\top Gb$, $C=b^\top Gb$. $f'\propto(\alpha+g\beta)[(\beta A-\alpha B)+g(\beta B-\alpha C)]$, stationary at $g_r=(\alpha B-\beta A)/(\beta B-\alpha C)$; since $f=\langle d_{\rm GN},u\rangle_G^2/\|u\|_G^2$, $g_r$ is the coefficient ratio of the $G$-projection of $d_{\rm GN}$ onto ${\rm span}\{a,b\}$ (if $\beta B-\alpha C=0$, the supremum is $b$ alone). Here $g$ only picks the direction. With any other scale $s$ (noisy, batch denominator, capped), at $g_0=-\alpha/\beta$ one has $x\cdot u=0$ and $\Phi_1(su)=\tfrac12s^2u^\top Gu\ge0$: a realised step at its own $g_0$ cannot lower $\Phi_1$. $g_0$ is random, so this says nothing about $\bar J$ at a fixed $g$.
3. **Second-moment form [truncation: $\mathbb E[f]$ replaced by $\mathbb EN/\mathbb EQ$, the Jensen gap dropped].** With $\mathbb EB=0$ (exact under (H)) and $A$ deterministic, $g^\circ$ is the root that maximises $\mathbb EN/\mathbb EQ$ of $\mathbb E[\alpha\beta]\mathbb E[C]g^2-(\mathbb E[\beta^2]A-\mathbb E[\alpha^2]\mathbb E[C])g-\mathbb E[\alpha\beta]A=0$; the other root is a minimum.
4. **Plug-in [truncation: zeroth order in the fluctuations].** With $\mathbb E\alpha=-m^{-\top}\tilde G^+m^-$, $\mathbb E\beta=-{\rm tr}(\tilde G^+\mathbf P)$, $\mathbb EC={\rm tr}(\tilde G^+G\tilde G^+\mathbf S)$: $g_{\rm mf}=\mathbb E\beta\,A/(\mathbb E\alpha\,\mathbb EC)=g^*_{\tilde G}(c)\,c/\eta^*(a)$, $\eta^*(a)=m^{-\top}\tilde G^+m^-/(m^{-\top}\tilde G^+G\tilde G^+m^-)$. Valid only when ${\rm Var}\,\alpha\ll(\mathbb E\alpha)^2$ and ${\rm Var}\,\beta\ll(\mathbb E\beta)^2$; its error is not small in general. A first-order variance correction is **[open]**. The forms break as $\mathbb E\alpha\to0$, as $\beta B-\alpha C\to0$, as $u^\top Gu\to0$, or when $\eta^*(u)<0$.
5. **With the two-sided cap [per realisation exact, piecewise].** The capped step is ${\rm sign}(\eta^*)r\hat\rho(\hat u)\hat u$, $\hat u=u/\|u\|$ (homogeneity), so only the direction matters there. The realised objective $j(g)=-\tfrac12f(g)$ on $\{|\eta^*(u(g))|\le r\hat\rho(u(g))\}$ and ${\rm sign}(\eta^*)r\hat\rho(\hat u)(x\cdot\hat u)+\tfrac12r^2\hat\rho(\hat u)^2\hat u^\top G\hat u$ otherwise is continuous, with a kink at each switch point $g_s$. $\bar J(g)=\mathbb E[1\{\text{uncapped}\}(-\tfrac12f)+1\{\text{capped}\}j_{\rm cap}]$ is continuous, with a kink only where the law of $g_s$ has an atom. $\bar J'(g^\circ)=0$ holds for interior $g^\circ$ when $P(g_s=g^\circ)=0$ and the one-sided derivatives of $j$ are locally dominated; a boundary minimiser (e.g. $g$ clipped to $[0,1]$) or a single-batch objective with a kink satisfies only $D^-j\le0\le D^+j$ [exact as a necessary condition].
6. **Noisy numerator [exact under (H), the scale read on sequences $F$ drawn independently of $B_t$ and never trained on].** With $\hat\eta=-(x+\varepsilon_F)\cdot u/Q$, $Q=u^\top Gu$: $\Phi_1(\hat\eta u)=-\tfrac12(x\cdot u)^2/Q+\tfrac12(\varepsilon_F\cdot u)^2/Q$ per realisation, so $\bar J_{\rm unc}(g)=-\tfrac12\mathbb E[((x\cdot u)^2-u^\top\Sigma_Fu)/Q]$ on the uncapped event, with $\Sigma_F={\rm Cov}(\varepsilon_F\mid\text{targets},B_t)$. When the denominator is $\le0$ the step is 0 and contributes 0 with weight $P({\rm den}\le0\mid g)$ (zero with exact $G$ under (H)). **[truncation: plug-in, $\Sigma_F\to\mathbb E[\Sigma_F\mid\mathcal I_{t-1}]$]** With $s_0=a^\top\Sigma_Fa$, $s_2=b^\top\Sigma_Fb$, the stationary point moves down iff $\mathbb Es_2/\mathbb EC>\mathbb Es_0/A$; its size is **[open]**. A batch denominator gives $\mathbb E[1/\hat Q]\approx(1/Q)(1+{\rm Var}\,\hat Q/Q^2)$ **[truncation: delta method]**.

*Proof.* (1) $g_0$ is admissible. (2) Substitute; $f'$ by the quotient rule. (3) Maximise $(\mathbb E\alpha^2+2g\mathbb E\alpha\beta+g^2\mathbb E\beta^2)/(A+g^2\mathbb EC)$. (4) Plug the means into $g_r$; $\mathbb E\beta=-\mathbb E[x^\top\tilde G^+\nu]=-{\rm tr}(\tilde G^+\mathbf P)$. (5) Homogeneity of $\hat\rho$; dominated convergence. (6) The cross terms in $(x+\varepsilon_F)\cdot u$ cancel. ∎

No closed form of $g^\circ$, no sign or size of the plug-in shift, and no statement that $\hat\rho(\hat u(g))$ falls with $g$ are claimed.

---

## 5. The value of a step, per flop

**Scope.** One step at one state. "Accuracy per flop over training" is not a theory object (BS §8); reading the per-step efficiency as such is **[model: stationary per-step decrease]**. The batch best step is a reference that is never computed in training (BS §0).

**Definition 5.1 (per-step efficiency).** For a step rule $\hat d=\hat d(\mathcal I)$ with matrix-product cost $c(\hat d)$, $\Delta(\hat d)=\mathbb E[J(\theta)-J(\theta+\hat d)]=\mathbb E[\bar J_{\mathcal I}(0)-\bar J_{\mathcal I}(\hat d)]$ (BS Theorem 9), and $\varepsilon(\hat d)=\Delta/c$, the expectation over the targets and $\mathcal I$. The problems: maximise ε, or maximise Δ subject to $c\le c_0$.

**Setting for 5.2–5.5.** $x\in{\rm range}(G)$; an estimate $\hat g=\hat g(\mathcal I)$ with error $\eta=\hat g-x$; a symmetric PSD operator $\tilde P$; $\hat d=-\tilde P\hat g$; $M=\tilde PG\tilde P$; $D_1=\tfrac12x^\top G^+x$; $\Phi_1$ with $x$ in place of $\bar g$.

### Proposition 5.2 (with the exact operator, information separates) [exact for $\Phi_1$; any law; pointwise]
$-\Phi_1(-G^+\hat g)=\tfrac12x^\top G^+x-\tfrac12\eta^\top G^+\eta$. For squared error and $\hat g=\Psi^\top\hat E/n$: $-\Phi_1(-G^+\hat g)=\tfrac12\sum_{\lambda_k>0}[e_k^2-(\hat e_k-e_k)^2]$: every fitted mode's estimation error costs the same, whatever its eigenvalue. Modes with $\lambda_k=0$ are not moved (BS Theorem 5.6).
*Proof.* $x^\top A\hat g-\tfrac12\hat g^\top A\hat g=\tfrac12x^\top Ax-\tfrac12\eta^\top A\eta$ for symmetric $A$; $x^\top G^+x=\sum e_k^2$ (Theorem 2.1). ∎

### Proposition 5.3 (information, operator, interaction) [exact for $\Phi_1$; pointwise]
$-\Phi_1(-\tilde P\hat g)=D_1-I-O-X$, with $I=\tfrac12\eta^\top M\eta$, $O=\tfrac12x^\top(\tilde P-G^+)G(\tilde P-G^+)x$, $X=\eta^\top\tilde PG(\tilde P-G^+)x$.
- $\mathbb EX=0$ when $\mathbb E[\eta\mid x,\tilde P]=0$: the operator (and any scale) is predictable and the reading conditionally unbiased (a fresh batch read at predictable weights, BS Theorem 11). It is not zero when $\tilde P$ or the scale is read on the same batch, or for a memory whose error is correlated with $x$.
- With $\tilde P=G^+$: $O=X=0$.
*Proof.* $\hat d-d_{\rm GN}=-\tilde P\eta-(\tilde P-G^+)x$ in Theorem 2.3. ∎

### Proposition 5.4 (the law-free value of information) [exact for $\Phi_1$, $\tilde P=G^+$, squared error, $\mathbb E|E|^2<\infty$]
With $\bar e_k=\mathbb E[e_k\mid\mathcal I]$, $\mathbb E[-\Phi_1]=\tfrac12\sum_{\lambda_k>0}(\mathbb Ee_k^2-\mathbb E\,{\rm Var}(e_k\mid\mathcal I))$, and for any other estimate $\mathbb E(\hat e_k-e_k)^2=\mathbb E(\hat e_k-\bar e_k)^2+\mathbb E\,{\rm Var}(e_k\mid\mathcal I)$. So the information part of a step's shortfall is half the total mean-square error, over fitted kernel modes, of its estimate of the mode errors, minimised by the conditional mean. Under BS Theorem 12's hypothesis, $\mathbb E\,{\rm Var}(e_k\mid\mathcal I)=\sigma_k^2\varsigma_k^2/(\sigma_k^2+\varsigma_k^2)$.
*Proof.* Proposition 5.2 and total variance; the cross term vanishes since $\hat e-\bar e$ is $\mathcal I$-measurable. ∎

### Proposition 5.5 (where the shortfall sits)
1. [exact; $\hat d\in R$; $d_B$ exists for each $\mathcal I$ and is a measurable choice] $\mathbb EJ(\theta+\hat d)-\mathbb EJ^*=[\mathbb EJ(\theta+\hat d)-\mathbb EJ(\theta+d_B)]+[\mathbb EJ(\theta+d_B)-\mathbb EJ^*]$, both brackets $\ge0$ (BS Theorem 10.2; $J(\theta+d_B)\ge J^*$). The second is what no rule seeing only $\mathcal I$ can remove.
2. [exact identity, pointwise] For $\hat d=-s\tilde P\hat g$ with $\tilde P$, $s$ predictable, $d_{\rm op}(s)=-s\tilde Px$, $d^*$ the full-data best step, and writing $J(d)$ for $J(\theta+d)$:
$J(\hat d)-J^*=[J(\hat d)-J(d_{\rm op})]+[J(d_{\rm op})-J(d_{\rm GN})]+[J(d_{\rm GN})-J(d_{(1)})]+[J(d_{(1)})-J(d_{(k)})]+[J(d_{(k)})-J^*]$: information, operator and scale, region at order 1, order, order-$k$ to best (the last $\ge0$). Off $R$, $J$ is the network's own objective (BS §5). At order 1, the information term is $\tfrac12s^2\eta^\top M\eta+s\eta^\top\tilde P(sG\tilde P-I)x$ pointwise, whose second term at $s=1$ is $X$.
*Proof.* Add and subtract; at order 1 expand $\Phi_1(-s\tilde P\hat g)-\Phi_1(-s\tilde Px)$ and use $\tilde PGG^+x=\tilde Px$. ∎

### Lemma 5.6 (the decrease against the amount of data) [exact under H_aff per mode, for $\Phi_1$, exact operator; squared error]
Before the batch, mode error $e_k$ has mean $m_k$ and variance $\sigma_k^2=S_k$ (the transported prior); $b$ base batches give a reading with noise variance $\varsigma_k^2/b$ **[truncation: $n\to\infty$, sampling with replacement; Theorem 11's exact factor $c_B$, parameter $|B|/n$]**; $r_k=\varsigma_k^2/\sigma_k^2$; $A=\sum m_k^2$. Then $\Delta_1(b)=\tfrac12\sum_k[m_k^2+S_kb/(b+r_k)]$. Without H_aff, $\Delta_1(b)=\tfrac12\sum(m_k^2+S_k-\mathbb E\,{\rm Var}(e_k\mid\mathcal I_t))$ still holds [exact].
*Proof.* $\mathbb Ee_k^2=m_k^2+S_k$; under H_aff the posterior variance is $S_kr_k/(b+r_k)$; Proposition 5.4. ∎

### Theorem 5.7 (the per-flop amount of data per step) [exact for $\varepsilon(b)=\Delta_1(b)/(3F(b+c_0))$ under H_aff]
($c_0$: the per-step cost not scaling with $b$, in units of one base batch's forward and backward.)
1. ε is quasi-concave on $b>0$.
2. Homogeneous modes ($r_k=r$), $A=0$: $b^*=\sqrt{rc_0}$.
3. In general $b^*$ solves $(b+c_0)\sum_kS_kr_k/(b+r_k)^2=A+\sum_kS_kb/(b+r_k)$.
4. If $A\ge c_0\sum_kS_k/r_k$, ε decreases from $b\to0^+$: the smallest batch is optimal, and the memory carries the step.
*Proof.* (1) Concave increasing numerator over an affine positive denominator has convex superlevel sets. (2) $\log\varepsilon=\log b-\log(b+r)-\log(b+c_0)+$const. (3) $d\varepsilon/db=0$. (4) The sign of $d\varepsilon/db$ at $0^+$. ∎
For homogeneous modes ε is flat at its maximum: $\varepsilon(\sqrt2b^*)/\varepsilon(b^*)=4\sqrt2/(1+\sqrt2)^2\approx0.971$ at $r=c_0$, the worst case; so $r$ is needed only to a factor 2.

**Proposition 5.8 (the value of memory) [exact under H_aff, one step].** At fixed $m_k^2+S_k$, the lost part of mode $k$ is $\tfrac12S_k\varsigma_k^2/(bS_k+\varsigma_k^2)$, with $\partial_{S_k}=\varsigma_k^4/(bS_k+\varsigma_k^2)^2>0$: every reduction of the prior variance raises $\Delta_1$ at fixed $b$. Memory updates are elementwise (no matrix-product flops); their price is state memory. Under **[model: stationary drift]** the prior variance follows Theorem 3.6 with $\varsigma^2/b$.

**Cross-entropy.** Proposition 5.2 holds in weight space with cross-entropy's order-2 $G$; Lemma 5.6's mode form does not (BS §8). In weight space $\mathbb E\eta^\top G^+\eta={\rm tr}(G^+{\rm Cov}(x\mid\mathcal I))$ for the posterior mean, law-free; its closed form in $b$ needs an affine model in weight space **[truncation: BS Theorem 13 at $m=1$]**, so Theorem 5.7 holds for cross-entropy only under that truncation.

### Theorem 5.9 (the best linear rule) [exact for $\mathbb E\Phi_1$; finite second moments; any law]
Over $d=-\tilde P\hat g$ with $\tilde P$ predictable (any matrix; scale absorbed), $\mathbb E[\Phi_1(d)-\Phi_1(d_{\rm GN})]$ is minimised by $\tilde P^*=G^+K$, $K=\mathbb E[x\hat g^\top](\mathbb E[\hat g\hat g^\top])^+$ (uncentred), unique on ${\rm range}(G)$.
*Proof.* With $R=G^{1/2}$ it is least squares in $Q=R\tilde P$. ∎
If the uncentred second moments of $x$ and η are diagonal in $G$'s eigenbasis and $\mathbb Ex_k\eta_k=0$, $p_k=\tilde\chi_k/\lambda_k$ with $\tilde\chi_k=\mathbb Ex_k^2/(\mathbb Ex_k^2+\mathbb E\eta_k^2)$ **[truncation: diagonal second moments]**; it equals Theorem 12's ratio only when the prior mean of $x_k$ is 0 (with a known prior mean the better rule is affine, outside this class). So the shrinkage that keeps small-λ directions from amplifying noise is a moment ratio of the information, not a damping constant in the operator.

### Proposition 5.10 (the value of a predictable operator under noise) [exact for $\mathbb E\Phi_1$; $\tilde P$ symmetric; $\tilde P$, $s$ predictable; finite second moments]
For $d=-s\tilde P\hat g$: $\mathbb E[-\Phi_1(d)]=s\,\mathbb E[x^\top\tilde P\hat g]-\tfrac12s^2\mathbb E[\hat g^\top M\hat g]$, maximised at $s^*=\mathbb E[x^\top\tilde P\hat g]/\mathbb E[\hat g^\top M\hat g]$ with value
$$\Delta^*(\tilde P)=\tfrac12(\mathbb Ex^\top\tilde P\hat g)^2/\mathbb E\hat g^\top M\hat g .$$
- If $\mathbb E[\eta\mid x,\tilde P]=0$: numerator $\mathbb Ex^\top\tilde Px$, denominator $\mathbb Ex^\top Mx+\mathbb E\eta^\top M\eta$. At η = 0, $\Delta^*=D_1\cos^2_G(-\tilde Px,d_{\rm GN})$ (Theorem 2.5).
- **K independent readings.** With $x$ fixed and the mean of $K$ fresh batch readings (${\rm Cov}\,\eta=\Sigma/K$): $\Delta^*=C/(1+r/K)$ exactly, $C=(x^\top\tilde Px)^2/(2x^\top Mx)$, $r={\rm tr}(M\Sigma)/(x^\top Mx)$, the noise-to-signal ratio of one batch in the step's own metric $M$. No isotropy of the noise is needed. (At the oracle scale, which is not predictable, the ratio of expectations is $C(1+s'/K)/(1+r/K)$ with $s'=x^\top\tilde P\Sigma\tilde Px/(x^\top\tilde Px)^2$.) A finite reference set of $|D|$ sequences is the case $K=|D|/|B|$.
- **Where it breaks.** $\mathbb E\hat g^\top M\hat g\to0$; a scale read on the same batch (not $s^*$, and its value not $\Delta^*$; Lemma 4.1(2)); moments drifting over a window **[truncation: constant moments]**.
*Proof.* Substitute into $\Phi_1$; a quadratic in $s$. η = 0: $x^\top\tilde PGG^+x=x^\top\tilde Px$. K readings: substitute the moments. ∎

**Proposition 5.11 (marginal test) [exact for the per-step ratio].** A change adding δΔ at cost δc raises ε = Δ/c iff $c\,\delta\Delta>\Delta\,\delta c$. For an operator change, δΔ is the noisy value $\Delta^*(\tilde P_2)-\Delta^*(\tilde P_1)$ at each one's own predictable scale (or $-\delta O-\delta I-\delta X$ at $s=1$), not $D_1\delta\cos^2_G$. Exact for one change; whether a sequence of such changes reaches the maximum of ε is **[open]**.

**Proposition 5.12 (the scale's target) [exact for $\mathbb E\Phi_1$, predictable $\tilde P$].** With full information and $\tilde P=G^+$, $\eta^*=1$, and only the region, order and order-$k$-to-best terms of Proposition 5.5 remain. Under noise the target is $s^*$, below the full-information ratio whenever $\mathbb E\eta^\top M\eta>0$: shrinkage, not bias. A scale read on the step's own batch is not a predictable estimate of $s^*$; the sign and size of its bias are **[open]**.

**Proposition 5.13 (when a higher order pays) [exact for the per-step ratio].** Raise the scale's order $k\to k+1$ iff $\mathbb E[h(s_k)-h(s_{k+1})]>\varepsilon\cdot(c_{k+1}-c_k)$, $h(s)=\bar J(\theta+su)-\bar J(\theta)$, $c_k$ the cost of an order-$k$ line series.

---

## 6. The cap is the edge of R

### Theorem 6.1 [exact]
1. **The target has one cap, the edge of R.** The best step is the lowest-loss step in $R$ (BS §4, §0, Theorem 5); a reference step, or a design that approximates it, stays in $R$ by definition.
2. **Whether the cap binds is computed.** Along $u$ the edge is at $\rho(u)$. The cap binds exactly when the minimiser along $u$ of the objective in use lies at or beyond $\rho(u)$; then the step is the minimiser on $[0,\rho(u))$, with the one-sided condition at $\eta=\rho(u)$ (for the full-space best step, BS Theorem 8 under (S)).
3. **Outside R a truncated series is not the loss** (Theorem 2.6). $\eta^*$ is the order-1 scale of the loss along $u$ only when $\eta^*<\rho(u)$.
4. So an arm that removes the cap does not test whether a cap is needed: stepping by a series model beyond $\rho(u)$ uses a polynomial outside its range, and stepping by the real loss beyond $\rho(u)$ measures a stand-in outside the target.
5. **A step inside R gives a finite loss.** For $d\in R$ the outputs on the segment are the convergent series and equal $\hat Y(\theta+\tau d)$ (BS Theorem 1), so the loss is finite and $\Phi_k\to$ the loss. On the bench network, real weights meet no singularity at all (Theorem 1.4: $h_u\ge\epsilon$, $\cosh z\ge1$, $\sigma>0$), so **a non-finite loss after any finite real step, inside or outside R, comes from the arithmetic**, never from the function.
6. **A rise of the loss with every step inside R** is a property of the design's steps: BS Theorem 10 gives the lowest expected objective for the step minimising $\bar J$ on $R$, not a decrease of the realised loss, and nothing is claimed about more than one step. A rise of the batch loss at one step inside $R$, for a step minimising $\phi_k$ on $[0,\text{cap}]$, implies a truncation gap $\Delta L_B-\phi_k(\eta)\ge\Delta L_B>0$, since $\phi_k(\eta)\le\phi_k(0)=0$.

*Proof.* (1)–(2) BS §4, §0, Theorems 5 and 8. (3) Theorem 2.6 and BS Theorem 3.3. (4) From 1–3. (5) BS Theorem 1 and Theorem 1.4. (6) BS Theorem 10. ∎

### Proposition 6.2 (the value of R's precision) [exact]
1. If the minimiser $\tilde s$ along $u$ has $\tilde s<\rho(u)$ and $\hat\rho\ge\tilde s$, the step does not depend on $\hat\rho$.
2. If the cap binds, a step capped at $\hat\rho<\rho$ loses $\min_{[0,\hat\rho]}h-\inf_{[0,\rho)}h\ge0$; at $\hat\rho\ge\rho$ the step may leave $R$.
3. So $R$ is computed to the precision the binding steps need, and only where a cheap certificate cannot show $\tilde s<\rho(u)$. The loss in (2) is $\approx h'(\rho^-)(\rho-\hat\rho)$ only when $h'(\rho^-)$ is not small.
*Proof.* Inactive constraint; continuity of $h$ on $[0,\rho)$. ∎

---

## 7. Tools that use the explicit best step

### Theorem 7.1 (the derivative of the gap)
An optimizer's step is a function $d(h)$ of the settings $h\in H$ (open in $\mathbb R^q$) that act on this step given its state. $F(h)=\bar J(\theta+d(h))$; the gap $F(h)-\bar J^*\ge0$ ($\bar J^*$ from BS Theorem 5.1).
1. [exact; $d$, $\bar J$ differentiable] $\nabla_hF=S^\top\nabla\bar J(\theta+d(h))$, $S=\partial d/\partial h$ ($P\times q$).
2. [exact] At a local minimiser with $d(h^*)$ interior to $R$, $S^\top\nabla\bar J=0$.
3. [exact under Mangasarian–Fromovitz in $h$] At the edge with active sources $A$ under (S), if $h^*$ minimises $F$ over $\{d(h)\in\bar R\}$, there are $\mu_u\ge0$ with $S^\top\nabla\bar J=-\sum_{u\in A}\mu_uS^\top\nabla r_u$. The qualification is not automatic in $h$; it holds when $h$ contains an overall rate factor, since $r_u$ is then homogeneous of degree 1 in it and lowering the rate lowers every active $r_u$.
4. $d_F=d(h^*)$ is the family's best step, never called the best step; $F(h^*)-\bar J^*$ is what no setting of this optimizer can recover at this state.
5. **[truncation: linearisation in $h$]** The part of $d^*-d_F$ outside the column span of $S$ (projected in the $G$-norm, **[truncation: order 1, Gauss–Newton]**) points to structure the family lacks. The transport term (Theorem 3.2) is one such element for SOAP.

Settings that are discrete or not differentiable are compared directly on $F$. Settings that act on later steps through the state are outside a one-step objective; their effect on later steps is **[open]**. $d^*$ must be computed with $R$ from the exact source zeros (BS Theorem 3) before item 5 is read; the root test is a cross-check **[truncation: finite $K$]**.

---

## 8. Deciding a one-step comparison

**Setting.** One step at a fixed state. $F$ is a scoring set of sequences drawn iid **[truncation: $n\to\infty$; with a finite pool every variance below is an over-estimate by Theorem 11's factor]**, independently of everything selected or estimated. SE is the sample sd of per-unit values over √(units).

**Proposition 8.1 [as marked].**
1. **Paired contrasts [exact].** A ratio $R=\bar N/\bar D$ is compared with $c$ by $Z_i=N_i-cD_i$: if $\bar D>0$, $\bar Z>0\iff R>c$. Two quantities on the same units are compared per unit, $V_u=c_{1,u}-kc_{2,u}$; $\sqrt{SE_1^2+k^2SE_2^2}$ is wrong unless the covariance is 0. A delta-method SE of a ratio is never a decision term.
2. **Crossed designs [exact moment identity, no law].** $B$ batches each scored on the same $|F|$ sequences: ${\rm Var}(\bar z)=\sigma_a^2/B+\sigma_b^2/|F|+\sigma_e^2/(B|F|)$; the two-term $SE^2={\rm Var}_i(\text{batch means})/B+{\rm Var}_s(\text{sequence means})/|F|$ has expectation ${\rm Var}(\bar z)+\sigma_e^2/(B|F|)$, and $SE^2-MS_e/(B|F|)$ is unbiased.
3. **Estimated step sizes [inequalities exact under the stated shape; the band a convention].** With band $a=\hat\eta-2SE_\eta$, $b=\hat\eta$, $c=\hat\eta+2SE_\eta$: "above" needs $Z(a),Z(b),Z(c)$ each to clear +2 SE (exact if $Z$ is concave or monotone on the band); "below" needs those and $T_R=Z(b)+(Z(b)-Z(a))h_R/h_L$, $T_L=Z(b)+(Z(b)-Z(c))h_L/h_R$ to clear −2 SE (exact if $Z$ is concave, convex or monotone). Propagating $SE_\eta$ to first order fails at the line optimum, so no decision uses it. A band straddling the cap is indeterminate unless both sides are scored on the real loss.
4. **Order of tests [definition].** First resolvability ($\bar D>0$, $\bar D\ge2SE$, $\bar D$ above a stated floor), then the side test; anything else is "indeterminate".
5. "2 SE" is a convention, not a probability (BS §0: no distributional form).

*Proof.* (1) $\bar Z=\bar D(R-c)$; variance of a difference. (2) $\bar z=\mu+\bar a+\bar b+\bar e$; the common $\bar b$ cancels in the batch-mean variance; the two-way residual mean square is unbiased for $\sigma_e^2$. (3) A concave function lies below its extended secants; a convex or monotone one is maximised at an endpoint. ∎

---

## 9. What is not proved

- Convergence of the order-$k$ minimisers $d_{(k)}$ in $\mathbb R^P$ (§0); the direction is order 1 in every design statement, and only the scale along it is order $k$.
- G′ at inner-LN zeros on the bench (conjectured); (S) for $\hat r_u$; the boundary type at inner LNs; a final-LN zero lying on a pole (§1).
- The order-$k$ scale and the transport radius on cross-entropy beyond the stated bound (Theorem 2.6, Theorem 3.2).
- The size of the bias of re-evaluated past-batch gradients (Lemma 3.5(3)).
- Whether H_aff (degree 1) holds on the bench; estimators of the $2m$-th prior moments and the gain from $m>1$ (§4).
- The 8th-moment numbers $k_D$; the |B|/n terms written out; the mode-rotation drift (§4).
- A first-order variance correction to the plug-in best gain; the sign and size of the noisy-numerator shift (Theorem 4.10).
- The bias of a same-batch scale (Proposition 5.12); whether greedy marginal addition reaches the maximum of ε (Proposition 5.11).
- The effect on later steps of settings that act through the state (Theorem 7.1).
- Anything about more than one step or about the final loss (BS §8), including how any gain choice maps to the end loss.

---

## 10. Not yet theory

These are kept because they are on the way to becoming theory statements. Each is a debt item until it is turned into a statement with a proof, or dropped.

### 10.1 Each optimizer setting and the statement that replaces it
For SOAP's settings: the momentum weight $\beta_1$ is replaced by $1-\chi$ applied to the transported prior (Theorem 3.3, with Theorems 4.4, 4.6, 4.10 for its estimate); the transport term SOAP lacks is Theorem 3.2; the overall rate is Theorem 2.4 (order $k$: Theorem 2.6); the preconditioner $1/\sqrt v$ is replaced by $G^+$ (Theorem 2.1), whose diagonal in the basis is estimated without bias by a sampled-output backward (normal outputs for squared error, labels drawn from the softmax for cross-entropy); the basis is $G$'s eigenbasis, which Kronecker factors give when $G$ is a Kronecker product; ε is replaced by $\mu c_k$ (Theorem 2.7); weight decay is part of the objective (BS §2), never tuned; gradient clipping is covered by the cap (§6). Open: the averaging of the kernel estimate ($\beta_2$; the kernel is target-free, so Theorem 3.3 does not apply), the refresh interval (Theorem 2.4's $\eta^*$ reads the operator's error along the step; no rule derived), the learning-rate schedule (a consequence only under Theorem 3.6's first case), and warmup (none derived; Theorem 3.6's gain is largest at the start).
OWED: turn §10.1 (each setting and its replacing statement) into a theory statement or drop it | theory | none

### 10.2 The per-flop template
Read $b^*$ base batches (Theorem 5.7); $\hat g=m^-+g\nu$ with a predictable gain and the current reading excluded (Theorems 4.4, 4.6, 4.9, 4.10), $m^-$ the transported prior (Theorem 3.2, order a parameter); apply $\tilde P$ in the cheapest class that passes Proposition 5.11 with $\Delta^*$, with no damping constant; scale by a predictable estimate of $s^*$ (Proposition 5.12), order raised only by Proposition 5.13; cap at the edge of $R$ (§6). Truncations: order-1 direction, order-$k$ scale, kernel at θ, degree-1 gain, structured $G$, per-tensor pooling, $n\to\infty$ in $c_B$, constant moments over windows.
OWED: turn §10.2 (the per-flop template) into a theory statement or drop it | theory | none

### 10.3 The pooled predictable gain as a design
Per tensor and step, keep $\Sigma^\varsigma_t=\sum_q\hat\varsigma^2_{q,t}$ and $\Sigma^\nu_t=\sum_q\nu^2_{q,t}$ (basis-invariant); average with EMAs of $\beta=(T-1)/(T+1)$; set $g_t={\rm clip}(1-\bar\Sigma^\varsigma_{t-1}/[\bar\Sigma^\nu_{t-1}(1+b)])$ before this step's update. Its target is the window's S-weighted mean of the best common gain (Theorem 4.4(1), 4.6); its weight is $\mathbb E[g\,{\rm tr}\mathbf S]/\mathbb E\,{\rm tr}\mathbf S$ (Lemma 4.1(2)); $b=2/(TN_{\rm eff})$ at $g\approx0$ if directions are uncorrelated at 4th order, otherwise computed from the window's plug-in moments; clip bias at most $\frac12\sqrt{v_{\rm pool}/T}$; lag $-\frac{T+1}2\dot g$; sufficient bounds $T\ge v_{\rm pool}/\varepsilon^2$ and $T\le\varepsilon/|\dot g|-1$.
OWED: turn §10.3 (the pooled predictable gain as a design) into a theory statement or drop it | theory | none

### 10.4 Applications of the explicit best step, listed and not derived
- The spectrum of $K(\theta')$ at the best step (BS Theorem 6.1, 8.4): which kernel modes the best step fits and leaves, compared with the kernel at the end of an optimizer's step.
- The multiplier $\nu=-\nabla J(\theta')\cdot\bar d$ (BS Theorem 8.2) over training: when the edge of $R$ binds.
- The spread of the Laplace family $\mu_\beta$ (BS Theorem 5) at large β: flat directions and ties around the best step.
- An optimizer's operator compared in the $G$-norm with the operator mapping the conditional-mean statistics to $d^*$ (BS §7; Theorems 2.1–2.3 at order 1).
OWED: derive the applications listed in §10.4 or drop them | theory | none
