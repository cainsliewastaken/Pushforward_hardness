> **Status (2026-11-28, after the full audit):**
> - The statements M1–M4 and O1–O6 stand as mathematics, with the marks given. They are derivations for this project that build on BEST_STEP.md, and go beyond its single-step scope where memory over steps is involved (BEST_STEP §8).
> - M3's per-direction gain uses weight-basis directions. It is a truncation of BEST_STEP Theorem 12, which is per kernel mode, and must not be cited as Theorem 12's $\chi$.
> - §4 (hyperparameter table), §7 (test plan) and §8 (implementation choices) belong to the design now on hold as OH1 (`../active/ON_HOLD_2026-11-28.md`). Several choices there were found unjustified by the audit: the pseudo-inverse tolerance on noisy $\lambda$; 'emp'; the pooling rules; fixed constants; the missing cap on `jvp`.
> - Measured facts: knowledge F6 shows that a diagonal-in-basis truncation (O1–O4 with $\tilde G$ diagonal) fails to predict SOAP's decrease at the state measured, while the full Gauss–Newton quadratic passes.

# An optimizer from the best step: design derivation (draft 2, 2026-11-28; audit 1 applied)

Status: derivation only. Nothing here has been run. Every statement is marked **[exact]** (proved with no condition beyond the stated hypotheses), **[truncation: …]** (an approximation, with what is dropped and the parameter that controls it), or **[open]**. The only theory used is `~/Pushforward_hardness/best_step/BEST_STEP.md` (cited as BS, for example BS Theorem 9). Notation is that of BS §2. The order of every expansion is a parameter $k$ (rule B2); $k=1$ appears only as a case.

## 0. Verdict

The batch best step (BS §7) needs three things: the conditional-mean residual $\bar E$ (BS Theorem 9), the expansion of the outputs (the kernel at order 1), and the region $R$. A practical optimizer has to supply estimates of all three under a flop and memory budget. The derivation gives:

1. **Memory (direction 1).** With perfect memory, a step moves the conditional law of the residual by the known output change $w(d)$, exactly: the mean shifts and the law is otherwise unchanged (Theorem M1). In gradient form the prior mean at the new weights is the old estimate plus a **transport term** $T=\int_0^1\bar H\,d\tau\,d$ (Theorem M2). Reduce the conditioning to one scalar reading per basis direction (a stated truncation). The affine update on that reading is then a Kalman update whose gain is $\chi=1-\varsigma^2/\mathbb E[\nu^2]$, where $\varsigma^2$ is the batch-reading noise and $\nu$ the innovation; both are computable from the batch (Theorem M3, Lemma M3a). Heavy-ball momentum is this filter with the transport term dropped and the gain held constant. When the filter's added error $q_t$ is zero and $\varsigma^2$ is constant (for example a model linear in the weights), the gain decays like $1/t$ (Theorem M4).
2. **The operator (direction 2).** The unconstrained order-1 step is $d_{\rm GN}=-G^{+}\bar g$, with $G=\Psi^\top\Psi/n$ and $\bar g=\Psi^\top\bar E/n$ the filtered gradient (Theorem O1). It is a stand-in, not the best step: it equals the order-1 batch step $d_{(1)}$ only when it lies in $R$. With L2 it is one resolvent, $-(G+\lambda_2 I)^{-1}(\bar g+\lambda_2\theta)$. Equivalent exact forms are in Theorem O2. The error measure for any cheap approximation $\tilde d$ is the $G$-norm $\tfrac12(\tilde d-d_{\rm GN})^\top G(\tilde d-d_{\rm GN})$, which equals the excess of the unconstrained order-1 objective (Theorem O3). Given any approximate direction $u$, the overall factor has a closed form, $\eta^*=-\bar g\cdot u/(u^\top Gu)$, computable with one forward-mode product (Theorem O4). At order $k$ it is the minimiser of a known polynomial on $[0,\rho(u))$, where $\rho(u)=1/\max_ur_u(u)$ is the radius along $u$ (Theorem O5). **The direction is order 1; only the scale along it is order $k$** (a truncation, §5; see Q4).
3. **Hyperparameters.** §4 lists every SOAP setting with the equation that replaces it, or **[open]** where none is derived yet. The per-direction cap that replaces $\epsilon$ is $\mu c_k$ (Theorem O6). Still open: the time-averaging of the second-moment estimates, and the averaging of the kernel estimate.

## 1. What a practical step approximates

Squared error. Cross-entropy is covered by BS Theorem 9 with $E$ replaced by $\hat Y$-dependent statistics, $s(Y)=Y$, $\bar s=\mathbb E[Y\mid\mathcal I]$; see the remarks after each statement. The penalty $\Omega$ is none or L2, fixed (BS §2).

By BS Theorem 9, for a step $d$ chosen from what it sees, $\mathcal I$, $\mathbb E[L(\theta+d)\mid\mathcal I]=\frac1{2n}|\bar E+w(d)|^2+\text{const}$, with $w(d)=\sum_{j\ge1}P_j(d)$ on $R$. The **order-$k$ batch step** $d_{(k)}$ (a stand-in for the batch best step $d_B$, named differently on purpose) minimises
$$\Phi_k(d)=\tfrac1{2n}\Big|\bar E+\sum_{j=1}^kP_j(d)\Big|^2+\Omega(\theta+d)$$
over $R$ (closure; least norm among minimisers, as in BS Theorem 5.6). **[truncation: outputs' series cut at order $k$; $k$ a parameter.]** As $k\to\infty$, $\Phi_k$ converges on $R$ to $\bar J$ up to an additive constant (BS Theorem 9). Convergence of the minimisers in $\mathbb R^P$ is **[open]**. Along a fixed line it is proved (Theorem O5).

The three ingredients and what each costs:
- $\bar E$ (or its projection $\bar g=\Psi^\top\bar E/n$): needs memory across batches. That is §2.
- The expansion. At order 1 this is the kernel, or equivalently $G=\Psi^\top\Psi/n$ in weight space (same non-zero spectrum as $K$). That is §3.
- $R$: the radius along the chosen direction. That is Theorem O5.

## 2. Memory: the kernel's uncertainty

Steps $t=0,1,\dots$; weights $\theta_t$; batch $B_t$; $\mathcal I_t$ is everything target-free plus the targets of $B_0,\dots,B_t$ (perfect memory). $d_t$ is a function of $\mathcal I_t$, and $\theta_{t+1}=\theta_t+d_t$. $E_t=\hat Y(\theta_t)-Y$. $\bar E_t=\mathbb E[E_t\mid\mathcal I_t]$ and $C_t=\mathrm{Cov}(E_t\mid\mathcal I_t)$ are the posterior. $\bar E_t^-=\mathbb E[E_t\mid\mathcal I_{t-1}]$ and $C_t^-$ are the prior.

**Theorem M1 [exact] (a step moves the residual's law deterministically).** $\bar E_t^-=\bar E_{t-1}+w_{t-1}$ with $w_{t-1}=\hat Y(\theta_t)-\hat Y(\theta_{t-1})$, and $C_t^-=C_{t-1}$. The same holds for cross-entropy: the law of $Y$ given $\mathcal I_{t-1}$ does not depend on the weights, so $\bar s$ and $\mathrm{Cov}(s(Y))$ carry over unchanged.

*Proof.* $\theta_t$ is a function of $\mathcal I_{t-1}$ and $\hat Y$ is target-free, so $E_t-E_{t-1}=w_{t-1}$ is known given $\mathcal I_{t-1}$. A known shift moves the mean and leaves the covariance. ∎

So the only object a perfect memory must keep is the posterior law of the residual on all $n$ points. With no distributional form assumed (BS §1), that law needs all its moments (BS Theorem 13). Even its covariance is an $N\times N$ matrix, which is impossible at scale. Every cheaper memory below is a stated reduction of it.

**Theorem M2 [exact; $\hat Y$ twice continuously differentiable along the segment: the networks of BS §2 that are analytic, or ReLU inside one activation cell] (the gradient's prior; the transport term).** Let $\bar g_t=\mathbb E[\nabla L(\theta_t)\mid\mathcal I_t]=\Psi(\theta_t)^\top\bar E_t/n$, and let $\bar L_{t-1}(\theta)=\frac1{2n}|\bar E_{t-1}+\hat Y(\theta)-\hat Y(\theta_{t-1})|^2$. Then
$$\mathbb E[\nabla L(\theta_t)\mid\mathcal I_{t-1}]=\bar g_{t-1}+T_{t-1},\qquad T_{t-1}=\nabla\bar L_{t-1}(\theta_t)-\nabla\bar L_{t-1}(\theta_{t-1})=\int_0^1\bar H_{t-1}(\theta_{t-1}+\tau d_{t-1})\,d\tau\;d_{t-1},$$
where $\bar H_{t-1}(\theta)=\Psi(\theta)^\top\Psi(\theta)/n+\frac1n\sum_i[\bar E_{t-1}+\hat Y(\theta)-\hat Y(\theta_{t-1})]_i\,\nabla^2\hat Y_i(\theta)$ is the Hessian of $\bar L_{t-1}$ (sum over all outputs $i$). For cross-entropy, $\bar L_{t-1}$ is the cross-entropy with labels $\bar s$, and the statement is the same.

*Proof.* $\nabla L(\theta_t)=\Psi(\theta_t)^\top E_t/n$, and $\Psi(\theta_t)$ is known given $\mathcal I_{t-1}$. By M1, $\mathbb E[\,\cdot\mid\mathcal I_{t-1}]=\Psi(\theta_t)^\top(\bar E_{t-1}+w_{t-1})/n=\nabla\bar L_{t-1}(\theta_t)$, and $\nabla\bar L_{t-1}(\theta_{t-1})=\bar g_{t-1}$. The integral form is the fundamental theorem of calculus along the segment. For cross-entropy the loss is affine in $s(Y)$ (BS Theorem 9), so the conditional expectation of the gradient is the gradient at $\bar s$. ∎

Order-$k$ form **[truncation: Taylor polynomial of $\tau\mapsto\nabla\bar L_{t-1}(\theta_{t-1}+\tau d)$ to degree $k$ in $\tau$, at $\tau=1$]**: $T^{(k)}=\sum_{j=1}^k\frac1{j!}D^{j}(\nabla\bar L_{t-1})(\theta_{t-1})[d,\dots,d]$. At $k=1$, $T^{(1)}=\bar H_{t-1}(\theta_{t-1})\,d$. Dropping the residual-curvature part of $\bar H$ gives the Gauss–Newton transport $Gd$ **[truncation: second term of $\bar H$ dropped]**. The series converges at $\tau=1$ when $d$ is inside the radius of $\tau\mapsto\nabla\bar L_{t-1}(\theta_{t-1}+\tau d)$. For analytic networks this radius is at least $1/\max_ur_u(d)$: on a closed disc inside $|\tau|<\min_u|\tau_u|$ every operation's input stays a positive distance from its singular set (compactness), so a small complex perturbation of $\theta$ in any direction keeps it off, and $\Psi$ is analytic there too **[exact; the argument of BS Theorem 3.2 with compactness]**. **Scope (theory admin t6, 2026-11-29; flagged by the P4 and P7 sub-audits):** this bound is for squared error, where $\nabla\bar L_{t-1}=\Psi^\top(\bar E_{t-1}+w)/n$ is analytic wherever the outputs are. For cross-entropy, $\nabla\bar L_{t-1}=\Psi^\top(\mathrm{softmax}(\hat Y)-\bar s)/n$ also has the singularities of the loss's own softmax, the zeros of $\sum_ce^{\hat Y_{i,c}(\theta_{t-1}+\tau d)}$ at each point i. These are not sources of the network, so the radius is at least the smaller of $1/\max_ur_u(d)$ and the distance to the nearest such zero, computed layer by layer as in BS Theorem 3 with the loss softmax as one more source per point **[exact, by the same argument; the CE statement before this correction omitted it]**. An outputs-only root test does not see these zeros; for CE it is not an estimate of this radius.

*Remark on momentum.* Heavy-ball momentum $m_t=\beta m_{t-1}+(1-\beta)\hat g_t$ uses $\beta m_{t-1}$, mixed with the reading, in place of the transported prior mean $\bar g_{t-1}+T_{t-1}$, so it drops $T_{t-1}$. After an unconstrained order-1 step the order-1 Gauss–Newton prior mean is exactly zero (Theorem O1), while momentum still carries $\beta m_{t-1}$.

**Theorem M3 [exact under the hypotheses stated] (one direction: the gain).** Hypotheses: each batch $B_t$ is drawn uniformly, independently of the targets and of the earlier batches (fresh draws; epoch-style sampling without replacement across steps breaks this), and $P^-_t+\varsigma_t^2>0$. Fix a unit vector $q$ in weight space (one direction of a fixed basis). Let $x_t=\nabla L(\theta_t)\cdot q$, with prior mean $m^-_t=\mathbb E[x_t\mid\mathcal I_{t-1}]$ (from M2) and prior variance $P^-_t=\mathrm{Var}(x_t\mid\mathcal I_{t-1})$. Let the reading be $\hat x_t=\hat g_t\cdot q=x_t+\xi_t$, where $\hat g_t$ is the batch gradient. Then $\mathbb E[\xi_t\mid\text{targets},\mathcal I_{t-1}]=0$, so $\xi_t$ is uncorrelated with every square-integrable function of the targets and $\mathcal I_{t-1}$. Let $\varsigma_t^2=\mathbb E[\xi_t^2\mid\mathcal I_{t-1}]$.
- **[truncation: the conditioning is reduced to the one scalar reading $\hat x_t$ in direction $q$; the rest of what the batch shows is discarded.]** Given $\mathcal I_{t-1}$, the best affine predictor of $x_t$ from $\hat x_t$ is $m^-_t+\chi_t(\hat x_t-m^-_t)$, with $\chi_t=P^-_t/(P^-_t+\varsigma_t^2)\in[0,1]$. This is the hypothesis of BS Theorem 12 in full: the mean depends on what is seen only through the reading, and is affine in it. Under that hypothesis the predictor is $\mathbb E[x_t\mid\mathcal I_{t-1},\hat x_t]$. Without the affine part, polynomials of degree $m$ in $\hat x_t$ converge to $\mathbb E[x_t\mid\mathcal I_{t-1},\hat x_t]$ (the argument of BS Theorem 13 with $X=\hat x_t$; **[truncation: degree $m$, a parameter]**). That limit is still not $\mathbb E[x_t\mid\mathcal I_t]$ unless the reduction loses nothing.
- The innovation $\nu_t=\hat x_t-m^-_t$ has $\mathbb E[\nu_t^2\mid\mathcal I_{t-1}]=P^-_t+\varsigma^2_t$. Hence
$$\chi_t=1-\frac{\varsigma_t^2}{\mathbb E[\nu_t^2\mid\mathcal I_{t-1}]}.$$
Both quantities on the right are moments of things the step sees.

*Proof.* The best affine predictor of $x$ from $x+\xi$ has slope $\mathrm{Cov}(x,x+\xi)/\mathrm{Var}(x+\xi)=P^-/(P^-+\varsigma^2)$, because the cross term vanishes, and it passes through the means. Likewise $\mathbb E\nu^2=\mathbb E(x-m^-)^2+\mathbb E\xi^2$. ∎

Using one scalar filter per basis direction is exact when the prior covariance and the reading-noise covariance of the gradient are both diagonal in that basis **[truncation otherwise: off-diagonal covariance dropped]**. The basis is held fixed between refreshes **[truncation: basis rotation between refreshes dropped]**.

**Lemma M3a [exact] (the reading noise from the two halves of the batch).** Draw $B$ uniformly without replacement, $|B|=2h$, and split it uniformly into halves $B_1$ and $B_2$ with batch gradients $\hat g_1$ and $\hat g_2$. For fixed targets,
$$\mathrm{Var}(\hat g\cdot q)=\Big(1-\frac{|B|}n\Big)\frac{\mathbb E[(\hat g_1\cdot q-\hat g_2\cdot q)^2]}4 .$$
*Proof.* Let $\sigma^2$ be the population variance of the per-point values. A mean of $h$ points has variance $\frac{\sigma^2}{h}\frac{n-h}{n-1}$, two disjoint means have covariance $-\sigma^2/(n-1)$, and the mean of $2h$ points has variance $\frac{\sigma^2}{2h}\frac{n-2h}{n-1}$. So $\mathbb E(\hat g_1-\hat g_2)^2=\frac{2\sigma^2n}{h(n-1)}$, and the ratio is $(n-2h)/(4n)$. Checked by exhaustive enumeration ($n=7$, $|B|=4$). ∎

Cost: no extra forward or backward pass. The two halves are accumulated separately, which costs one extra weight-sized buffer during the backward pass and one extra basis rotation per step.

**Theorem M4 [exact for the scalar filter's recursion, under the hypothesis $q_t\ge0$] (the gain over time).** Here $P^-_t$ and $P_t$ are the mean-square errors of the scalar filter of M3 before and after its update. They are not the conditional variances given $\mathcal I_t$. Then $P_t=(1-\chi_t)P^-_t$. Define $q_t=P^-_{t+1}-P_t$, the error the filter's own propagation adds. **$q_t\ge0$ is a hypothesis**: it can fail, since the information in $\mathcal I_t$ can shrink the prior error at $\theta_{t+1}$ below the filter's error at $\theta_t$. Then $P^-_{t+1}=\frac{P^-_t\varsigma_t^2}{P^-_t+\varsigma_t^2}+q_t$.
- If $q_t=0$ and $\varsigma_t^2=\varsigma^2>0$ (for example a model linear in the weights with exact transport), then $\chi_t=\frac{P^-_0}{\varsigma^2+(t+1)P^-_0}$, which decays like $1/t$.
- If $q_t=q>0$ and $\varsigma^2>0$ are constant, $P^-_t\to\frac{q+\sqrt{q^2+4q\varsigma^2}}2$ and the gain levels off.

*Proof.* First case: $1/P^-_{t+1}=1/P^-_t+1/\varsigma^2$. Second case: the map $P\mapsto P\varsigma^2/(P+\varsigma^2)+q$ is increasing with slope $\varsigma^4/(P+\varsigma^2)^2<1$ on $P\ge0$ and has the stated unique fixed point there, so the iterates converge to it monotonically. (Checked numerically against the recursion.) ∎

The prior error is measured, not set: $P^-=\mathbb E\nu^2-\varsigma^2$ (M3). After an unconstrained order-1 step the carried mean is zero (O1), so the step becomes $-\chi_tG^{+}\hat g_t$, and in the first case of M4 its size decays like $1/t$.

## 3. The operator: the order-1 step without its eigenmodes

$G=\Psi^\top\Psi/n$ (weight space). For cross-entropy, $G=\Psi^\top H_\ell\Psi/n$, with $H_\ell$ the block-diagonal softmax Hessian **[truncation: the loss expanded to order 2 in the output change; order $\ell_o$ in general is a parameter, and $\ell_o>2$ gives no quadratic and no $G$]**. $\bar g=\Psi^\top\bar E/n$. Throughout O1–O4, $R$ is dropped: they concern the **unconstrained** order-1 objective $\Phi_1$ on $\mathbb R^P$ **[truncation: $R$ dropped at order 1; it re-enters in O5]**.

**Theorem O1 [exact for $\Phi_1$ on $\mathbb R^P$].** With $\Omega=0$, the least-norm minimiser of $\Phi_1(d)=\frac1{2n}|\bar E+\Psi d|^2$ over $\mathbb R^P$ is $d_{\rm GN}=-G^{+}\bar g$. If $d_{\rm GN}\in R$, it is the order-1 batch step $d_{(1)}$. With L2 (coefficient $\lambda_2$) it is $-(G+\lambda_2I)^{-1}(\bar g+\lambda_2\theta)$. Let $\hat\phi_k$ be the eigenvectors of $G$, with eigenvalues $\lambda_k$; these are the kernel modes mapped to weight space, $\hat\phi_k=\Psi^\top v_k/(n\sqrt{\lambda_k})$. Then $d_{\rm GN}=-\sum_{\lambda_k>0}\lambda_k^{-1}(\bar g\cdot\hat\phi_k)\hat\phi_k$, and $\bar g\cdot\hat\phi_k=\sqrt{\lambda_k}\,\bar e_k$. With the Gauss–Newton transport $Gd$ (the truncation of $T^{(1)}=\bar H d$ of M2 that drops the residual curvature), the prior mean of the gradient after this step is $\bar g+Gd_{\rm GN}=(I-GG^+)\bar g=0$.

*Proof.* Normal equations $Gd=-\bar g$, with $\bar g\in\mathrm{range}(\Psi^\top)=\mathrm{range}(G)$, and least norm. With L2 the objective is strictly convex. The mode identities come from $\Psi\hat\phi_k=\sqrt{\lambda_k}v_k$. ∎

Consequence for memory: the full unconstrained order-1 step leaves no carried mean (with the Gauss–Newton transport). The memory then lives only in the gain (M3, M4) and in the weights themselves. A partial step $d=-\eta\tilde P\bar g$ carries $(I-\eta G\tilde P)\bar g$. In a basis where both are diagonal, that is $(1-\eta\lambda_k\tilde p_k)\bar g_k$. Its sign flips when $\eta\lambda_k\tilde p_k>1$, while plain momentum carries $\beta\bar g_k$ with the old sign.

**Theorem O2 [exact] (equivalent forms of the operator; all on $\mathrm{range}(G)$, where $\bar g$ lies).**
1. Spectral: $G^+=\sum_{\lambda_k>0}\lambda_k^{-1}\hat\phi_k\hat\phi_k^\top$.
2. Resolvent limit: $G^+\bar g=\lim_{\mu\to0^+}(G+\mu I)^{-1}\bar g$. With L2 the shift is the fixed $\lambda$ and no limit is taken.
3. Contour integral: $G^+=\frac1{2\pi i}\oint_\Gamma z^{-1}(zI-G)^{-1}dz$, with $\Gamma$ enclosing the non-zero spectrum and not $0$.
4. Gradient-flow integral: $G^+\bar g=\int_0^\infty e^{-sG}\bar g\,ds$. $d_{\rm GN}$ is the end point of gradient flow on the unconstrained order-1 model.
5. $K$ steps of gradient descent with rate $\alpha$ on the order-1 model, from $0$, give $-F_K(G)\bar g$, $F_K(\lambda)=(1-(1-\alpha\lambda)^K)/\lambda$, which tends to $\lambda^{-1}$ for $0<\alpha\lambda<2$.
6. Newton–Schulz: $X_{j+1}=X_j(2I-GX_j)$ with $X_0=\alpha G$ and $0<\alpha<2/\lambda_{\max}^2$ converges to $G^+$. Per eigenvalue $1-\lambda x_{j+1}=(1-\lambda x_j)^2$, starting from $1-\alpha\lambda^2$.

*Proof.* Each is a scalar identity in $\lambda>0$ applied through the spectral theorem; on $\lambda=0$ every form gives $0$ on the range. ∎

None of these forms is cheap on the full $G$ at scale (USER_RULES Goal: no full-kernel Krylov products per step). Practical methods replace $G$ by a structured $\tilde G$: a Kronecker product per weight matrix, or a diagonal in a rotated basis (SOAP's form). The next statement says how to judge and correct the replacement.

**Theorem O3 [exact for $\Phi_1$ on $\mathbb R^P$, $\Omega=0$] (the right error measure).** For any $\tilde d$, with $d=d_{\rm GN}$, $\Phi_1(\tilde d)-\Phi_1(d)=\frac1{2n}|\Psi(\tilde d-d)|^2=\frac12(\tilde d-d)^\top G(\tilde d-d)$. An approximation of the operator should be chosen to make this small. Errors in a direction cost in proportion to that direction's eigenvalue; errors in the null space of $G$ cost nothing at order 1, and are limited by $R$ and the higher orders.

*Proof.* Expand the quadratic about its minimiser; the linear term is $(\bar g+Gd)\cdot(\tilde d-d)=0$ by O1. ∎

**Theorem O4 [exact for $\Phi_1$ on $\mathbb R^P$] (the overall factor of any direction).** For a direction $u$ with $\Psi u\ne0$ (for example $u=-\tilde G^{+}\bar g$), $\min_\eta\Phi_1(\eta u)$ is attained at
$$\eta^*=-\frac{\bar g\cdot u}{u^\top Gu},\qquad u^\top Gu=\tfrac1n|\Psi u|^2 .$$
It also minimises the error of O3 over $\eta$. $\Psi u$ is a forward-mode (Jacobian–vector) product. With L2, add $\lambda_2|u|^2$ to the denominator and subtract $\lambda_2\theta\cdot u$ in the numerator.

*Proof.* Minimise the quadratic in $\eta$; by O3 the error is $\Phi_1(\eta u)-\Phi_1(d_{\rm GN})$. ∎

For any symmetric positive semi-definite $\tilde G$ with $\bar g^\top\tilde G^+\bar g\ne0$ and $u=-\tilde G^{+}\bar g$, $\eta^*$ with $\tilde G$ in place of $G$ is exactly $1$. So $\eta^*$ computed with the true $G$ reads how wrong $\tilde G$ is along the step, and corrects the step's **scale** (not its direction) at the cost of one product. Computable version **[batch estimate]**: $|\Psi_Bu|^2/(|B|\cdot\text{points per sample})$ for $u^\top Gu$, which is unbiased, and the filtered $\bar g$ for $\bar g\cdot u$. The ratio is a biased estimate of $\eta^*$.

**Theorem O5 [exact; analytic networks, squared error, $\Omega=0$ (with L2 add $\frac{\lambda_2}2|\theta+\eta u|^2$)] (the factor at order $k$, and the cap from $R$).** Write the direction as $u$ and the sources as $s$. Let $\rho(u)$ be the radius of $\eta\mapsto\hat Y(\theta+\eta u)$; by BS Theorem 3, $\rho(u)\ge1/\max_sr_s(u)$, with equality under G′. Let $a_j=\bar E\cdot P_j(u)/n$ and $b_{jl}=P_j(u)\cdot P_l(u)/n$. Then
$$\phi_k(\eta)=\sum_{j=1}^k\eta^ja_j+\tfrac12\sum_{j,l=1}^k\eta^{j+l}b_{jl}$$
is the order-$k$ objective along $u$ (minus a constant). On every $[0,\eta_1]$ with $\eta_1<\rho(u)$, $\phi_k\to\bar J(\theta+\eta u)-\bar J(\theta)$ uniformly as $k\to\infty$. So if the minimum of the true line objective over $[0,\rho(u))$ is attained at a unique $\eta^\dagger<\rho(u)$ and is strict, the minimisers of $\phi_k$ on $[0,\eta_1]$ (any $\eta_1\in(\eta^\dagger,\rho(u))$) converge to $\eta^\dagger$. For $k=1$ the minimiser is O4's $\eta^*$ when $0\le\eta^*\le\eta_1$. For entire networks (exact GELU) $\rho=\infty$ and there is no cap from $R$.

*Proof.* A power series converges uniformly on compact subsets of its disc, and $\phi_k$ is a continuous function of the partial sums. Minimisers of uniformly convergent functions on a compact interval converge to a strict unique minimiser. ∎

Computing it: $P_1(u),\dots,P_k(u)$ on the batch are the Taylor coefficients of a forward pass along $u$ (Taylor-mode differentiation). It costs about $2kF$: each tangent order needs two matrix products per linear layer. $\rho(u)$ can be read off the same coefficients by the root test with $k$ terms **[truncation: a finite-$k$ estimate of a limsup]**. For tanh it can also be read off the source zeros. With one hidden layer under G, $\rho=1/\max_j\big(|\nabla z_j\cdot u|/\kappa_j\big)$, and the $\nabla z_j\cdot u$ for all pre-activations come from the same Jacobian–vector product as O4 **[exact for one hidden layer of tanh (BS Theorem 2); for deeper nets the linearised source zero is a truncation; for sigmoid not proved here]**. The $a_j$ and $b_{jl}$ are full-data quantities. Computable versions **[batch estimates]**: $b_{jl}$ on the batch; $a_1=\bar g\cdot u$ from the filtered gradient; $a_j$ for $j\ge2$ from the batch residual. The last has no filter and no parameter that removes the gap.

**Linearised source rates (used by O5 in the code and by O6) [truncation: each source's input linearised in $\eta$].** Write $\delta(\cdot)$ for the first Taylor coefficient along $d$, which is linear in $d$.
- tanh at pre-activation $z_j$: $r_j=|\delta z_j|/\kappa_j$, with $\kappa_j=(z_j^2+\pi^2/4)^{1/2}$.
- LayerNorm with centred input $c$ (feature dimension $D_c$) and $\epsilon_{\rm LN}>0$: $\mathrm{var}(c+\eta\,\delta c)+\epsilon_{\rm LN}=A\eta^2+B\eta+C_0$, with $A=\overline{\delta c^2}$, $B=2\overline{c\,\delta c}$ and $C_0=\overline{c^2}+\epsilon_{\rm LN}$. Its discriminant is negative ($B^2\le4A(C_0-\epsilon_{\rm LN})$ by Cauchy–Schwarz), so both roots have modulus $\sqrt{C_0/A}$, and $r=\sqrt{A/C_0}$.
- Softmax denominator $\sum_sw_se^{\eta a_s}$, with $w_s>0$ and $a_s=\delta S_s$ the first score coefficient: it has no zero while $|\eta|(\max a-\min a)/2<\pi/2$, because all terms then have positive real part after a common phase. So $r\le(\max_sa_s-\min_sa_s)/\pi$ is a valid rate bound (it can only overstate the rate, which makes the cap conservative).

**Theorem O6 [exact for the stated relaxation] (the cap per direction: what replaces $\epsilon$).**
1. Each linearised rate is bounded by a quadratic form in $d$:
   - tanh: $r_j^2=(\nabla z_j\cdot d)^2/\kappa_j^2$;
   - LayerNorm: $r^2=\overline{\delta c^2}/C_0$;
   - softmax: $r^2\le\frac4{\pi^2}\sum_s(a_s-\bar a)^2$, since $\max a-\min a\le2\max_s|a_s-\bar a|\le2|a-\bar a|$.
   Each right side is $d^\top C_sd$ with $C_s\succeq0$ a sum of outer products of the gradients of the source inputs (with $\kappa_j$ and $C_0$ at the current weights). Since a maximum of non-negative numbers is at most their sum, $\max_sr_s(d)^2\le d^\top Cd$ with $C=\sum_sC_s$. So the ellipsoid $\mathcal E=\{d:\ d^\top Cd<1\}$ lies inside the region where every linearised rate is below 1.
2. In a basis where $G$ and $C$ are both replaced by their diagonals $\lambda_k\ge0$ and $c_k\ge0$ **[truncation: diagonal in the basis]**, the minimiser of $\Phi_1$ over the closure of $\mathcal E$ is
$$d_k=-\frac{\bar g_k}{\lambda_k+\mu c_k},$$
with $d_k=0$ where $\lambda_k+\mu c_k=0$ (least norm). Here $\mu\ge0$ is $0$ if the unconstrained step already satisfies $\sum_kc_kd_k^2\le1$, and otherwise the unique root of $\sum_kc_k\bar g_k^2/(\lambda_k+\mu c_k)^2=1$.
3. $\mu$ is a multiplier, an output of the step: it is the order-1, diagonal, ellipsoid form of the $\nu$ of BS Theorem 8. The per-direction term $\mu c_k$ takes the place of Adam's $\epsilon$. It is large exactly in the directions that move a source input fast against that source's distance to its singularity. It is zero in directions that no source sees, where $R$ sets no limit.

*Proof.* (1) as stated. (2) The diagonal problem is convex: minimise $\sum_k(\bar g_kd_k+\frac12\lambda_kd_k^2)$ subject to $\sum_kc_kd_k^2\le1$. Its KKT conditions $\bar g_k+(\lambda_k+\mu c_k)d_k=0$ with complementary slackness are sufficient. The constraint sum is strictly decreasing in $\mu$ wherever $c_k\bar g_k\ne0$, so the root is unique. Directions with $\lambda_k=c_k=0$ have no curvature and no constraint; there $\bar g_k=0$ when $\bar g\in\mathrm{range}(G)$, and the least-norm choice is $0$. ∎

The ellipsoid lies strictly inside the linearised region and can be much smaller than it: the sum over sources can be up to the number of sources times the maximum. So O6 is used for the **shape** of the step (the relative size across directions). Its scale is then set by the line step of O5 along $d(\mu)$, capped at $\rho(d(\mu))$.

Computing $c_k$: $C=\sum_sa_sa_s^\top$ for the gradients $a_s$ of the source functionals: $z_j/\kappa_j$; $c_f/\sqrt{D_cC_0}$ for each LayerNorm feature; $\frac2\pi(S_s-\bar S)$ per score row. One backward pass of $\sum_s\xi_sa_s(\theta)$ with independent random signs $\xi_s$ gives $v$ with $\mathbb E[vv^\top]=C$ (the $\kappa$ and $C_0$ are held fixed). So $c_k=\mathbb E[(Q^\top v)_k^2]$, unbiased from one sampled backward. This is the same device and cost as the sampled-output estimate of $G$.

## 4. Each hyperparameter and its equation

Rows: SOAP's settings and the extra quantities this design needs. Columns: what the theory says the quantity is; how it is computed; extra flops per step (unit: one forward pass on the batch, $F$; a SOAP step is about $3F$ plus its basis work); extra state memory (unit: one weight-sized vector, $P$); status.

| Quantity | Theory's equation | Computed from | Flops | Memory | Status |
|---|---|---|---|---|---|
| Momentum weight $\beta_1$ (per basis direction) | $1-\chi$, $\chi=1-\varsigma^2/\mathbb E\nu^2$, applied to the transported prior (M3; scalar-reading truncation) | half-batch gradients (M3a) and innovations | one extra basis rotation | $+2P$ ($\varsigma^2$, $\mathbb E\nu^2$ estimates); $+1P$ transient during the backward pass | equation derived; averaging over steps **[open]** (tested) |
| Transport term (absent in SOAP) | $T=\int\bar H\,d\tau\,d$ (M2), order $k$ | (a) order 1, Gauss–Newton, diagonal: $\tilde Gd$ in the basis; (b) an unbiased but noisy estimate: the batch gradient at $\theta_{t-1}$ on the new batch | (a) 2 rotations; (b) $\approx3F$ | (a) 0; (b) $+1P$ | (a) truncation of M2. (b) uses $B_t$, so the prior is no longer a function of $\mathcal I_{t-1}$ and is correlated with the reading: **M3's gain formula does not hold as derived** with (b) |
| Learning-rate schedule | in the first case of M4 the step size falls like $\chi_t$; no separate schedule is derived in general | as above | 0 | 0 | consequence only under M4's hypotheses |
| Overall rate $\eta$ | $\eta^*=-\bar g\cdot u/(u^\top Gu)$ (O4); order $k$: O5 | one Jacobian–vector product (order $k$: Taylor mode) | $\approx2$–$3F$ ($\approx2kF$); can be recomputed every few steps | 0 | derived for $\Phi_1$; the computable version is a batch estimate |
| Preconditioner (SOAP: $1/\sqrt{v}$) | $G^{+}$ (O1): the eigenvalue of $G$ in each direction, not $\sqrt{\mathbb E\hat g^2}$ | (i) sampled-output backward (normal outputs for squared error; labels drawn from the softmax for cross-entropy): unbiased for $\mathrm{diag}\,G$ in the basis; (ii) the true-label reading noise $\varsigma^2$: free, equal to $G$'s diagonal up to scale only under extra assumptions | (i) $\approx2F$ per estimate (one sampled backward per half); (ii) 0 | $+1P$ | target derived; both estimators tested (Q1) |
| Averaging of the kernel estimate ($\beta_2$, shampoo weight) | in BS §7 the kernel is target-free and known; its estimation noise comes from compute, not from the targets, so M3 does not apply | the same gain rule, used as an estimator heuristic | 0 | — | **[truncation: kernel estimated instead of known; averaging rule not derived]** |
| Basis (SOAP: eigenvectors of $\mathbb E[\hat G\hat G^\top]$, $\mathbb E[\hat G^\top\hat G]$) | the eigenvectors of $G$ (O1); Kronecker factors are partial traces of the second moment, so they give $G$'s eigenbasis when $G$ is a Kronecker product | factors of sampled-output gradients, or of true-label gradients (SOAP's) | factor accumulation as in SOAP, plus the sampled backward of the preconditioner row | as SOAP | both tested (Q1) |
| Refresh interval | not differentiable; judge by the O3 error per flop; $\eta^*$ (O4) reads that error along the step | $\eta^*$ drift | 0 | 0 | readout derived; rule **[open]** |
| $\epsilon$ | null directions of $G$ are not moved (BS Theorem 5.6); large moves in near-null directions are limited by $R$ and the higher orders (O5) | per direction: $\mu c_k$ (O6), with $c_k$ the source-Gram diagonal from one random-sign backward pass and $\mu$ solved from the ellipsoid constraint; the scale then comes from O5 | $\approx3F$ per estimate | $+1P$ | derived (O6, under its relaxation); tested |
| Weight decay | $\Omega$ is part of the objective and never tuned (BS §2); L2 enters O1 as the shift $\lambda_2$ | — | 0 | 0 | fixed |
| Gradient clipping | covered by the cap $\rho(u)$ (O5) for analytic networks | — | — | — | consequence of O5 |
| Warmup | none derived; M4's gain is largest at the start, the opposite of warmup | — | — | — | **[open]** |

For one-off choices and settings that cannot be differentiated, judge by the order-$k$ objective directly. For settings $h$ that act on this step, $\partial_h\bar J(\theta+d(h))=S^\top\nabla\bar J(\theta+d(h))$ with $S=\partial d/\partial h$. Inside $R$, a best setting within the family satisfies $S^\top\nabla\bar J=0$. This is a necessary condition only; at the edge of $R$ the KKT form of BS Theorem 8 applies. The resulting step is the **family's best step** $d_F$, not the best step. To first order in $h$ **[truncation: linearisation in $h$]**, the part of $d_{(k)}-d_F$ outside the span of $S$ cannot be reached by any existing setting: it points to structure the family lacks. The transport term is one such element, since no SOAP setting produces it (by inspection of SOAP's update; whether it is the largest such element is not shown).

## 5. Exact vs truncated, in one list

Exact: M1; M2 (integral form); M3 under its hypotheses; M3a; M4 under $q_t\ge0$; O1–O4 for the unconstrained order-1 objective; O5.

Truncations, each with its parameter where one exists:
- outputs' series at order $k$;
- **direction at order 1**: the preconditioner and basis are order-1 objects, and only the scale along the direction is order $k$ (O5). Raising the direction's order is **[open]** (Q4);
- $R$ dropped in O1–O4 (it re-enters through O5);
- transport series at order $k$, with or without the residual-curvature term;
- conditioning reduced to one scalar reading per direction (M3), then degree $m$ in that reading ($m=1$: the Kalman gain);
- one scalar filter per basis direction (off-diagonal covariance dropped);
- basis fixed between refreshes;
- $\tilde G$ structured (Kronecker, or diagonal in the basis), corrected along the step by $\eta^*$;
- cross-entropy $G$: the loss to order 2 in the output change (the order $\ell_o$ of the loss expansion is a parameter);
- root-test radius from $k$ terms;
- kernel estimated, not known (target-free, but computed from samples).

Batch estimates of full-data quantities:
- $u^\top Gu$ (unbiased);
- $\eta^*$ (a biased ratio);
- $b_{jl}$;
- $a_{j\ge2}$ (batch residual, no filter);
- $\varsigma^2$ and $\mathbb E\nu^2$ from single steps (their averaging is **[open]**, tested);
- the $\lambda$ readings.

## 6. Prior work (for the record; novelty is not the criterion)

- Kalman-filter optimizers, for example KOALA.
- Transported momentum: STORM, a recursive momentum that uses the gradient at the old weights on the new batch.
- Sampled-output Gauss–Newton estimates: K-FAC with sampled targets, EKFAC (the diagonal in the Kronecker eigenbasis), and Sophia's Gauss–Newton–Bartlett estimator.
- $1/t$ schedules: Robbins–Monro.
- Gradient noise from batch splits: the gradient-noise-scale literature.
- SOAP and Shampoo.

What the theory adds is the equation for each setting and which object each estimator should target. Names and claims are to be checked before any write-up.

## 7. Owner's decisions and the test plan

Decided (owner, 2026-11-28): test both kernel estimators (sampled-output and SOAP's true-label statistics); test both transport estimators ((a) and (b) of §4); test every option for averaging the second-moment estimates.

Still open for the owner:
- **Q4.** The direction is order 1 (§5). Is that acceptable for now, with order $k$ only in the scale along the direction?

Bench: `bench/bso.py`, on the wide transformer of `bench/yardstick_seq.py` (code reused; its old results are not used). Both losses. Fresh batches. One login node, one process at a time. Criterion: held-out loss against cumulative flops, with state memory reported for each arm. Every arm is compared with the published SOAP, with its rate swept until the best rate lies inside the range. Where an equation gives a value ($\eta^*$, $\chi$), a sweep of a multiplier around it checks that the best multiplier is near 1.

## 8. Implementation choices in `bench/bso.py` (each stated, none tuned)

- **Pseudo-inverse rank.** A direction counts as null when its eigenvalue estimate is below $\max(\text{tensor dims})\cdot\varepsilon_{\rm float}\cdot\lambda_{\max}$, the standard numerical-rank tolerance (BS Theorem 5.6: null directions are not moved). Without this rule the unconstrained order-1 step diverged at step 1.
- **Radius on the batch.** $R$ involves every data point. The code evaluates the sources on the batch only, which can only overstate the radius **[batch estimate]**. With streaming data, the population's $R$ is not available to any step. (Scope note, theory_admin:tm, 2026-11-30, from knowledge F21 / `../active/gates/notes/P1_theory.md` SCORED: P1_rough_direction: as estimates, the batch-only root test exceeded the order-32 pool-and-batch reference by more than 2× at 13 of 40 MSE points, up to 75.84× (k32), and at none on CE (1 seed, preliminary); 12 of the 13 along the order-1 GN direction at early states (k = 10, 50, 150); along SOAP's step 1 of 20, max 4.53×; on MSE it is outside the owner's factor-2 tolerance, and OH1 v4's MSE leg is signed to cap at a held-out pool instead (not yet run).)
- **Series in float64.** In float32 the Taylor coefficients level off at about $4\times10^{-3}$. In float64 the series converges inside the radius as O5 needs; checked against the true forward along random directions.
- **States at a basis refresh.** The diagonal states ($\lambda$, $c$, $\varsigma^2$, $\mathbb E\nu^2$, $v$) are carried into the new basis by $s\mapsto(M_L\circ M_L)\,s\,(M_R\circ M_R)$, with $M_L=Q_L^{\rm new\top}Q_L^{\rm old}$ and $M_R=Q_R^{\rm old\top}Q_R^{\rm new}$ ($\circ$ the entrywise product). This is exact for the diagonal of a matrix that is diagonal in the old basis **[truncation: off-diagonal parts dropped]**. The basis is refreshed from the statistics up to the previous step, so it is fixed given $\mathcal I_{t-1}$ (M3).
- **Line search.** 61 log-spaced points on $(10^{-6}\rho,\ 0.999\rho)$ (the 0.999 is a numerical guard on the estimate, not part of the theory's step; owner, 2026-11-29), then 25 golden-section steps. The flop count includes every evaluation.

## T0. The frozen transported recursion and its stability (merged 2026-11-30, theory_admin:tm4)
**Merge record.** Source: `inbox/merged/2026-11-30_1712_worker-D6_T0-stability.md` (md5 0372229e309182b2a17a30df72b53d3f; written by am3's D6 worker fork for D6 rev 4.3, md5 1f3b9b07…). Audited by theory_admin:tm4 (fork; not the writer): statement, hypotheses and proof re-derived line by line; numerical check `$SCRATCH/hn_logs/held/admins/theory4/T0_check/t0_check.py` (md5 b9a7ab6ceaa36704ad7080382f5e1ff3), output `t0_check_output.txt` (md5 8b594f56a00dfc1db0f88f6b257f7c64): item 1, the matrix M equals the directly simulated recursion to 9e-16 (with and without transport); item 2, the block spectral radius crosses 1 at a = 2 (with) and a = 2(1+w)/(1−w) (without) at w = 0.3, 0.9 (ρ 0.9998/1.0002 at ±1e-4 of the bound, with transport; 0.99606/1.00368 at 38, without); item 3, a rank-5 G in P = 8 gives eigenvalue 1 with multiplicity 3 and M(0,e) = (0,e) to 1e-16, while the spectral radius on the quotient by {(0,e): Ge = 0} is 0.9916. Admin corrections: labels only (the [model] mark below); no substantive change.

**Mark.** Items 1–3 are [exact for the frozen linear recursion]; [truncation: order 1 (Φ₁), ḡ_t = ḡ_k + G(θ_t − θ_k), R dropped; G, G̃, P̃, Q, η, w frozen at θ_k (η* frozen per state although it depends on m); transport by M2's Gauss–Newton order-1 term T^{(1)} with the residual-curvature part dropped and G̃ a diagonal-in-SOAP's-basis stand-in for G; deterministic gradients; bias correction ignored]. **[model: frozen linear recursion]** as a description of several steps of training: BEST_STEP §8 L191 ("Anything about more than one step or about the final loss") — T0 is a design guard (CHARTER §5.4), not a theory result about training. The kernel is at θ_k, not at the end of the step (BEST_STEP L22): a truncation. No damping, fraction, distributional form or trust level enters.

**Setting.** As DESIGN M2–M4 with D6's objects. m_t is the pre-reading memory (after step t−1, before ḡ_t enters; D6's m̂_{t−1}); e_t = θ_t − θ_k; P̃ symmetric positive definite; η > 0; w ∈ [0, 1).
- With transport: m_{t+1} = w(m_t + G̃d_{t−1}) + (1 − w)ḡ_t, d_{t−1} = −ηP̃m_t; θ_{t+1} = θ_t − ηP̃m_{t+1}.
- Without: m_{t+1} = w m_t + (1 − w)ḡ_t; θ_{t+1} = θ_t − ηP̃m_{t+1}.

**Statement T0.**
1. (m_t, e_t) follows x_{t+1} = Mx_t + c, c = ((1 − w)ḡ_k, −η(1 − w)P̃ḡ_k), M = [[wA, (1 − w)G], [−ηP̃wA, I − η(1 − w)P̃G]], with A = I − ηG̃P̃ (transport) or A = I (none).
2. If G = G̃ = diag(λ_q) and P̃ = diag(p_q) in one basis, M splits into 2×2 blocks; with a_q = ηp_qλ_q the block eigenvalues solve μ² − (1 + w − a_q)μ + w(1 − a_q) = 0 (transport) or μ² − (1 + w − (1 − w)a_q)μ + w = 0 (none). For a_q > 0 the block radius is < 1 iff a_q < 2 (transport, every w ∈ [0, 1)) or a_q < 2(1 + w)/(1 − w) (none). At a_q = 0 the eigenvalues are 1 and w.
3. For every e with Ge = 0, M(0, e) = (0, e). So if G is singular, 1 is an eigenvalue of M and the spectral radius of the full 2P×2P matrix is ≥ 1 for every η, w, G̃, P̃. N = {(0, e): Ge = 0} is M-invariant; the meaningful stability quantity is the spectral radius of the map M induces on the quotient by N (equal to that of ΠMΠ restricted to N^⊥, Π the orthogonal projector onto N^⊥, when N is known exactly).

**Proof.** (1) d_{t−1} = −ηP̃m_t gives m_t + G̃d_{t−1} = Am_t; substitute ḡ_t = ḡ_k + Ge_t and e_{t+1} = e_t − ηP̃m_{t+1}. (2) Diagonal entries decouple; for the transport block, trace 1 + w − a, determinant w(1 − a); for none, trace 1 + w − (1 − w)a, determinant w. Jury's conditions (quoted): p(1) = a(1 − w) > 0 iff a > 0 (both); p(−1) = (1 + w)(2 − a) (transport), 2(1 + w) − (1 − w)a (none); |c| = w|1 − a| < 1 for 0 < a < 2, resp. w < 1. At a = 0 the polynomial is (μ − 1)(μ − w). (3) Direct substitution. ∎

**Remarks (admin, for designs; not part of the statement).**
- With transport the stable range in a = ηpλ is (0, 2) whatever w; without it, (0, 2(1+w)/(1−w)) (38 at w = 0.9). Transport narrows the stable range at w > 0 in the diagonal model.
- Item 3 applies to the bench: G has exact null directions (ESTIMATORS E9: attention symmetries, LayerNorm scale; CE logit shift). A guard read as the full-matrix spectral radius cannot hold. Near-null directions (small a_q) have eigenvalues just below 1 (p(1) = a(1 − w) → 0), so a quotient radius near 1 says little; the informative boundary is the fast end, where an eigenvalue leaves through −1 (p(−1) < 0).

OWED: turn §4 (hyperparameter table of the on-hold OH1 design) into a theory statement or drop it | theory | none
OWED: turn §6 (prior work) into a theory statement or drop it | theory | none
OWED: turn §7 (owner decisions and test plan) into a theory statement or drop it | theory | none
OWED: turn §8 (implementation choices in bench/bso.py) into a theory statement or drop it | theory | none
