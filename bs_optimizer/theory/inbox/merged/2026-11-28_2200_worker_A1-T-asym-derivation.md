# A1-T-asym derivation: the singularities of the read-out series, and how the root-test estimator responds to them (worker submission to `theory/inbox/`, 2026-11-28 22:00)

**Task:** `active/A1-T-asym.md`, contract v2 (`active/inbox/2026-11-28_2100_worker_A1-T-asym-contract-v2.md`, PASS from all four admins, `calib/asym_v2_consolidated.md`).
**Status:** submitted for audit by the theory admin. Nothing may rest on it until it is merged (WORKER_GUIDE §1(b)).
**Data:** no norm vector of the 1a pilot was seen.
- The only measured numbers used are the logged $\hat\rho_{24}$ and $\hat\rho_{32}$ of F10 and F12, the pilot `results.json` check-1 values, and the logged top linearised sources. All are 1 seed, 1 state, preliminary.
- §8 uses them as known numbers, to be explained. It fits nothing to them.

**Marks:** [exact]; [exact under H-…] for an exact consequence of a named hypothesis; [truncation: what, parameter]; [open]. A quoted standard theorem is named as quoted, as BEST_STEP quotes Cauchy–Hadamard.

**Notation.**
- $\theta$ is the state and $u$ the direction, both real. $f_i(\eta)$ is read-out entry $i$ (sequence $s$, position $t$, vocabulary entry $v$) at $\theta+\eta u$.
- $c_{k,i}$ are its Taylor coefficients at 0, and $n_k=(\sum_ic_{k,i}^2)^{1/2}$.
- $\rho=1/\limsup_kn_k^{1/k}$ is the radius of the read-out series (BEST_STEP Theorem 5, the explicit $\mathcal D$).
- $\hat\rho_K$ is `rootR.radius_from_norms` on $n_0..n_K$, with window $W=8$ and fit range $k\in[\lfloor(K+1)/2\rfloor,K]$ (estimator **E1**).
- **Model class:** pre-LN blocks (LN → causal single-head softmax attention → add → LN → tanh MLP → add), then a final LN and a linear head; LN with $\epsilon>0$, no affine (`yardstick_seq.ln`, `series.sln`). Statements labelled **[bench]** use the bench's sizes or weights.

---

## 1. L1: conjugate symmetry, and no real singularity [exact]

**Statement.**
1. Every $f_i$ is real-analytic on a neighbourhood of $\mathbb R$.
2. Every singularity of its continuation is non-real, and the singular set is closed under conjugation.
3. For a conjugate pair $(\eta_\sigma,\bar\eta_\sigma)$ of local type $(1-\eta/\eta_\sigma)^{-\gamma}$ with amplitudes $a_{i\sigma}$, the pair's contribution to $\sum_ic_{k,i}^2$ is
$$\frac{2k^{2\gamma-2}}{\Gamma(\gamma)^2}|\eta_\sigma|^{-2k}\Big(S_\sigma+\mathrm{Re}\big(Q_\sigma e^{-2ik\arg\eta_\sigma}k^{2i\,\mathrm{Im}\gamma}\big)\Big)(1+O(1/k)),$$
with $S_\sigma=\sum_i|a_{i\sigma}|^2$ and $Q_\sigma=\sum_ia_{i\sigma}^2$.
4. The **coherence** $\kappa_\sigma=|Q_\sigma|/S_\sigma\in[0,1]$ gives an oscillation of relative depth $\kappa_\sigma$ and period $\pi/\theta'_\sigma$ in $k$. Here $\theta'_\sigma\in(0,\pi/2]$ is the angle between $\eta_\sigma$ and the real axis.

**Proof.**
1. On real $\eta$ every LN variance is $\ge\epsilon>0$, every softmax denominator is a sum of positive exponentials, and tanh is analytic on $\mathbb R$. By induction over the operations, every intermediate is real-analytic in $\eta$ on $\mathbb R$.
2. A real-analytic function satisfies $\overline{f(\bar\eta)}=f(\eta)$, so its singular set is symmetric under conjugation. No point of $\mathbb R$ is singular, by 1.
3. Real coefficients: $c_{k,i}=a_{i\sigma}\eta_\sigma^{-k}k^{\gamma-1}/\Gamma(\gamma)+\overline{(\cdot)}+\dots=2\,\mathrm{Re}(\dots)$. Square, and sum over $i$, using $|2\mathrm{Re}\,z|^2=2|z|^2+2\mathrm{Re}(z^2)$. ∎

## 2. L2: a LayerNorm after a residual-stream pole (the local form)

**Setting.**
- Near $\eta_0$, the residual stream entering an LN is $h(\eta)=h_{\rm reg}(\eta)+a/(\eta-\eta_0)$, with $h_{\rm reg}$ analytic at $\eta_0$ and $a\in\mathbb C^D$, $a\ne0$.
- Let $\varepsilon=\eta-\eta_0$. Let $\tilde a$ and $c_{\rm reg}(\eta)$ be $a$ and $h_{\rm reg}$ centred over features, with means taken over features. Define
$$Q(\varepsilon)=\mathrm{mean}\big((\tilde a+\varepsilon c_{\rm reg}(\eta))^2\big)+\epsilon\,\varepsilon^2,$$
which is analytic at 0, with $Q(0)=A:=\mathrm{mean}(\tilde a^2)$.
- **Hypothesis H-A:** $A\ne0$. Here $\tilde a$ is complex: for a tanh pole of unit $j$ in block $b$, $a=(W_2+\eta_0U_2)_{:,j}/z_j'(\eta_0)$. So H-A is a hypothesis. It is generic: its failure is one complex equation.

**L2.1 [exact under H-A].** $\mathrm{LN}(h)$ continues analytically to $\eta_0$: the pole is removed. Near $\eta_0$,
$$\mathrm{LN}(h)(\eta)=\pm\,(\tilde a+\varepsilon c_{\rm reg})\,Q(\varepsilon)^{-1/2},$$
with the sign fixed by continuation.

*Proof.*
- The centred input is $c=c_{\rm reg}+\tilde a/\varepsilon$, so $\mathrm{var}=\mathrm{mean}(c^2)+\epsilon=Q(\varepsilon)/\varepsilon^2$ exactly.
- On a punctured disc around 0, $\mathrm{var}\neq0$: $Q(0)=A\ne0$ and $Q$ is continuous. So $\mathrm{var}^{1/2}$ is analytic there and squares to $Q/\varepsilon^2$.
- $Q^{1/2}/\varepsilon$ is another analytic square root on the same connected punctured disc, so the two differ by a constant sign.
- Hence $\mathrm{LN}=c\,\mathrm{var}^{-1/2}=\pm(\tilde a+\varepsilon c_{\rm reg})Q^{-1/2}$. The right side is analytic at $\varepsilon=0$, since $Q^{1/2}$ is analytic near a point where $Q\ne0$. ∎

**L2.2 [exact under H-A; the location formula is a truncation].**
- The singularities of $\mathrm{LN}(h)$ near $\eta_0$ are the zeros $\eta_\pm=\eta_0+\varepsilon_\pm$ of $Q$ at which the numerator $\tilde a+\varepsilon c_{\rm reg}$ does not vanish.
- At a simple zero the local type is $(\eta-\eta_\pm)^{-1/2}$.
- With $B=\mathrm{mean}(\tilde a c_{\rm reg}(\eta_0))$ and $C=\mathrm{mean}(c_{\rm reg}(\eta_0)^2)+\epsilon$, the zeros are $\varepsilon_\pm=(-B\pm\sqrt{B^2-AC})/C+O(\varepsilon^2)$ [truncation: $Q$ to second order in $\varepsilon$; parameter $|\varepsilon_\pm|\,\sup|Q'''|/|Q''|$].
- When $|B|^2\lesssim|AC|$, $|\varepsilon_\pm|\approx|A/C|^{1/2}$.

*Proof.* $Q^{-1/2}$ is analytic wherever $Q\ne0$. At a simple zero, $Q=Q'(\eta_\pm)(\eta-\eta_\pm)(1+O(\eta-\eta_\pm))$, so $Q^{-1/2}=(\eta-\eta_\pm)^{-1/2}\times$(analytic, non-zero). ∎

**L2.3 [exact for the model function].**
- $[(1-\eta/\eta_+)(1-\eta/\eta_-)]^{-1/2}=(1-2xt+t^2)^{-1/2}$, with $t=\eta/\sqrt{\eta_+\eta_-}$ and $x=(\eta_++\eta_-)/(2\sqrt{\eta_+\eta_-})$.
- Its Taylor coefficients in $\eta$ are exactly $P_k(x)(\eta_+\eta_-)^{-k/2}$, where $P_k$ is the Legendre polynomial (the generating function).
- Write $x=\cosh\zeta$, and $k^*:=1/|\zeta|$, the crossover order. For a close pair, $\zeta\approx(\eta_+-\eta_-)/(2\eta_0)$, so $k^*\approx2|\eta_0|/|\eta_+-\eta_-|$.

*Proof.* Multiply out: $(1-\eta/\eta_+)(1-\eta/\eta_-)=1-\eta(\eta_++\eta_-)/(\eta_+\eta_-)+\eta^2/(\eta_+\eta_-)$. Then use the generating function $\sum_kP_k(x)t^k=(1-2xt+t^2)^{-1/2}$. ∎

**L2.4 [quoted; truncation: the uniform approximation, error $O(1/k)$].**
- Olver's uniform asymptotics: $P_k(\cosh\zeta)=\sqrt{\zeta/\sinh\zeta}\,I_0((k+\tfrac12)\zeta)\,(1+O(1/k))$, uniformly in $\zeta\ge0$.
- So the local log-slope of the pair is $\log|\eta_+\eta_-|^{-1/2}+\zeta\,g((k+\tfrac12)\zeta)$, with $g=I_1/I_0$.
- For $k\zeta\ll1$ ($k\ll k^*$), $g\approx k\zeta/2$: the pair acts like a simple pole at the geometric-mean modulus ($\alpha_{\rm eff}=0$).
- For $k\zeta\gg1$, $g=1-1/(2k\zeta)-1/(8k^2\zeta^2)-\dots$: the slope tends to that of the nearer member, with the $\alpha=\tfrac12$ prefactor deficit $1/(2k)$ and a further deficit $1/(8\zeta k^2)$.
- **Reverse Turán [quoted]:** for real $x>1$, $P_k(x)^2\le P_{k-1}(x)P_{k+1}(x)$, so $P_k(x)$ is log-convex in $k$.

**L2.5 [exact under H-A; the case where H-A fails].** If $A=0$ and $B\ne0$, one zero of $Q$ sits at $\varepsilon=0$, and $\mathrm{LN}(h)\sim\pm\tilde a(2B\varepsilon)^{-1/2}$: a −1/2 point at $\eta_0$ itself. The cases $A=B=0$ are [open].

**L2.6 Corollary (BEST_STEP Theorem 3) [exact under H-A].**
- An induced zero with $|\eta_\pm|<|\eta_0|$ lies inside the disc of its upstream sources, so it is a Theorem 3 source (a zero of a LayerNorm variance). Theorem 3.2's bound $\rho\ge1/\max_ur_u$ therefore stands unchanged.
- **G′ fails** at any $d$ whose maximal source is such a pole with both induced zeros outside $|\eta_0|$: the pole is not a singularity of the read-out. This is consistent with BEST_STEP §8, which does not prove G′ beyond one hidden layer.

## 3. L2′: the split by the path from the pole to the read-out

The operation order in `series.taylor` determines the path:
- the attention output of block $b$ enters $h$, which then feeds the same block's MLP LN and tanh;
- the MLP output of block $b<N_B-1$ enters $h$, which then feeds block $b+1$'s attention LN and softmax;
- the MLP output of the last block enters $h$, which then feeds only $\mathrm{LN}_f$ and the linear head.

**(2a) [exact under H-A for this pole]** An MLP tanh pole of the **last block** (tanh1 on the bench).
- Its only consumer is $\mathrm{LN}_f$. By L2.1–L2.3, the read-out is analytic at $\eta_0$ and has the pair $\eta_\pm$ of −1/2 points.
- The head is linear, so the amplitudes are head-rows times the LN numerator at $\eta_\pm$.
- Local exponent: $\alpha_{\rm eff}=0$ for $k\ll k^*$, and $\alpha=\tfrac12$ for $k\gg k^*$.

**(2b)** Every **softmax pole** (any block) and every **tanh pole of a block that is not last** (smx0, smx1, tanh0 on the bench).
- *The induced zeros of the next LN* are located by L2.2 [exact under H-A; location to second order].
- *Accumulation [exact, given $\beta\ne0$ below].* At an induced zero $\eta'$, the next LN's output is $L(\eta)=\beta(\eta-\eta')^{-1/2}+$(analytic), with $\beta\in\mathbb C^D$.
  - **Into a tanh** (pre-activation $z=w\cdot L+\dots$, with $b=w\cdot\beta\ne0$): $z=b(\eta-\eta')^{-1/2}+O(1)$. The equations $z=i\pi(n+\tfrac12)$, $n\in\mathbb Z$, have solutions $\eta_n=\eta'-b^2/(\pi^2(n+\tfrac12)^2)+O(n^{-3})$, which accumulate at $\eta'$.
  - *These solutions lie on the sheet reached from 0.* The set $\{i\pi(n+\tfrac12)\}$ is symmetric under negation, so for each $|n|$ one of the two branch values of $(\eta-\eta')^{-1/2}$ matches.
  - **Into attention:** the scores are bilinear in the LN output, so $S\sim\beta\beta^\top/(\eta-\eta')$. The softmax numerators $\exp(S)$ then have an essential singularity at $\eta'$. Whether the denominator's zeros accumulate there (generic, for at least two distinct score residues) is [open].
  - The tanh poles $\eta_n$ pass on to the residual stream and then through $\mathrm{LN}_f$. Under H-A for each, they are replaced there by induced pairs near $\eta_n$.
  - The original pole $\eta_0$ also reaches $\mathrm{LN}_f$ directly through the residual stream, which adds a 2a-type pair near $\eta_0$.
- **Consequence [exact for existence, under H-A at the poles concerned; open for the exact modulus].** $\rho\le|\eta'|$ when $\eta'$ is the induced zero of smaller modulus, and the first accumulating singularity may lie nearer still (at distance about $4|b|^2/\pi^2$ from $\eta'$).
- **What is not covered: the coefficient asymptotics of 2b [open].** No transfer theorem applies at an accumulation point, and H-far fails here by construction.
- **Counter-case to H-lc [exact for the model factor].** A factor $\exp(c(\eta-\eta')^{-1/2})$ has coefficients with a sub-exponential factor $\exp(O(k^{1/3}))$ (saddle point; quoted). Its log is concave in $k$, so under such a factor $\hat\rho_K$ can **underestimate** $\rho$.

**Restated consequence [exact under H-A].**
- No tanh or softmax pole is a singularity of the read-out.
- A last-block tanh pole is replaced by a clean pair (2a).
- Every other pole produces essential or accumulating singularities at the induced zeros of the next LN, near the pole's modulus (2b), plus a 2a-type pair through $\mathrm{LN}_f$.

## 4. L3: a genuine inner-LN variance zero [exact local form; open downstream]

Let an inner LN have a simple variance zero at $\eta_1$ that is not induced by a pole. Its output is $\beta(\eta-\eta_1)^{-1/2}+$(analytic).

- **Through the residual stream into $\mathrm{LN}_f$** (this path exists because the attention and MLP outputs are added to $h$):
  - *statement:* $h=b(\eta-\eta_1)^{-1/2}+$(analytic), with $b\in\mathbb C^D$ and H-A$'$: $\mathrm{mean}(\tilde b^2)\ne0$. Then $\mathrm{LN}_f(h)$ is an analytic function of $\varsigma=(\eta-\eta_1)^{1/2}$ that is bounded near $\eta_1$.
  - *proof:* the proof of L2.1 with $\varepsilon$ replaced by $\varsigma$.
  - *consequence:* its odd part in $\varsigma$ gives a +1/2-type point, $(\eta-\eta_1)^{1/2}\times$(analytic). Its coefficients are $\propto k^{-3/2}$ (**$\alpha=\tfrac32$**) [exact under H-A$'$, when the odd part is non-zero at $\varsigma=0$].
- **Through a later softmax or tanh:** as 2b, with accumulation at $\eta_1$ [open]. **H-far** (no such point within $e^{g}$ of the nearest modulus) is a hypothesis for this row only.

## 5. Catalogue

The rows are the source types (BEST_STEP Theorem 3). The columns give what each becomes at the read-out, its exponent $\alpha$ in $n_k\sim k^{-\alpha}\rho^{-k}$, the mark, and whether T1 and T3 apply.

| Source | At the read-out | $\alpha$ | Mark | T1/T3 |
|---|---|---|---|---|
| 1. final-LN variance zero, simple | −1/2 point | 1/2 | exact (L2.2 form) | yes |
| 2a. last-block MLP tanh pole | pair of −1/2 points, Legendre form (L2.3) | 0 → 1/2 across $k^*$ | exact under H-A | yes |
| 2a′. as 2a, with $A=0$, $B\ne0$ | −1/2 point at $\eta_0$ | 1/2 | exact (L2.5) | yes |
| 2b. any softmax pole; tanh pole of a block that is not last | accumulating or essential at the next LN's induced zeros, plus a 2a-type pair | none | location exact under H-A; asymptotics open | **no** |
| 3. inner-LN zero → residual stream → final LN | +1/2 point | 3/2 | exact under H-A$'$ | yes |
| 4. inner-LN zero → later softmax or tanh | accumulation point | none | open (H-far) | no |
| 5. two LN zeros coalescing ($\zeta\to0$) | pole-like | 0 | exact (limit of L2.3) | yes |

## 6. T1: leading asymptotics where the catalogue rows are algebraic

**Statement [exact given the quoted transfer theorem; hypotheses H-iso and H-A].**
- **H-iso:** within $|\eta|<\rho e^{g}$, every singularity of every $f_i$ comes from rows 1, 2a, 2a′, 3 or 5. There are finitely many, and each $f_i$ is Δ-analytic beyond them.
- Then
$$c_{k,i}=\sum_{|\eta_\sigma|<\rho e^{g}}a_{i\sigma}\frac{k^{\gamma_\sigma-1}}{\Gamma(\gamma_\sigma)}\eta_\sigma^{-k}\big(1+O(1/k)\big)+O\big((\rho e^{g})^{-k}k^{c}\big),$$
with $\gamma=\tfrac12$ (rows 1, 2a′, and 2a for $k\gg k^*$), $\gamma=-\tfrac12$ (row 3), and the exact Legendre form for 2a at every $k$.
- So $n_k^2$ is a sum of non-oscillating terms $W_\sigma|\eta_\sigma|^{-2k}k^{-2\alpha_\sigma}$, L1 oscillation terms, and cross terms between distinct $\sigma$ in the same entry.
- [truncation: leading terms only; parameters: the gap $g$ and the $O(1/k)$ corrections.]

*Proof.* The Flajolet–Odlyzko transfer theorem [quoted], applied to each of finitely many algebraic singularities, and summed. ∎

**Independent sequences.** Sequences do not interact in the forward pass, so $n_k^2=\sum_sn_{k,s}^2$, a sum over $N$ functions, each with its own singularities [exact]. Under T1, the aggregate is a sum of terms over all (sequence, position, unit) sources within the gap.

**Not applicable** at a point whose leading source, or a source within $e^{g}$ of it, is of type 2b or 4.

## 7. T2: how the estimator responds (no asymptotics needed)

**(a) [exact]** For $y_k$ on integers $[a,b]$, the least-squares slope is
$$\sum_{j=a+1}^b\omega_j\Delta y_j,\qquad\omega_j=\frac{(j-a)(b-j+1)/2}{\sum_k(k-\bar k)^2}\ge0,\qquad\sum_j\omega_j=1.$$
*Proof.* $\sum_k(k-\bar k)y_k=\sum_j\Delta y_j\sum_{k\ge j}(k-\bar k)$ (summation by parts, using $\sum_k(k-\bar k)=0$), and $\sum_{k=j}^b(k-\bar k)=(j-a)(b-j+1)/2$. With $y_k=k$, the weights sum to 1. ∎

**(b) [exact]** If $y_k=\log n_k$ is convex on $[k_0,\infty)$, then for $k\ge k_0+7$, $\log e_k=\max(y_{k-7},y_k)$, and $k\mapsto\log e_k$ is convex.
*Proof.* A convex sequence attains its maximum over an interval at an endpoint. A pointwise maximum of convex sequences is convex, by the midpoint form. ∎

**(c) [exact under H-lc]**
- **H-lc** (a hypothesis): $\log e_k$ is convex on $[\lfloor(K_1+1)/2\rfloor,\infty)$. No finite order verifies it.
- Under H-lc on $[\lfloor(K_1+1)/2\rfloor,K_2]$ with $K_2>K_1$: $\hat\rho_{K_2}\le\hat\rho_{K_1}$.
- Under H-lc to $\infty$: $\hat\rho_K\ge\rho$ for every $K$. So $\hat\rho_K<1$ implies the point is outside $R$ **under H-lc**, and $\hat\rho_K>1$ implies nothing about membership.

*Proof.*
1. Write $a_i=\lfloor(K_i+1)/2\rfloor$ and $b_i=K_i$, so $a_2\ge a_1$ and $b_2\ge b_1$.
2. On the common support, $\omega^{(2)}_j/\omega^{(1)}_j\propto\frac{j-a_2}{j-a_1}\cdot\frac{b_2-j+1}{b_1-j+1}$. Both factors are non-decreasing in $j$, so the likelihood ratio is monotone and the supports are ordered. Hence $\omega^{(2)}$ dominates $\omega^{(1)}$ stochastically.
3. By (b), $\Delta\log e_j$ is non-decreasing. A weighted mean of a non-decreasing sequence under a dominating law is larger, so slope$_2\ge$ slope$_1$, and $\hat\rho=e^{-\text{slope}}$ decreases.
4. For the bound: slopes increase to $\lim\Delta\log e_j$. Under T1 or H-lc this limit equals $\limsup\log n_k^{1/k}$-rate $=-\log\rho$, since the envelope shares the limsup rate. So every finite slope is $\le-\log\rho$. ∎

The counter-case (L2′, 2b) shows that the inequality can reverse when H-lc fails.

**(d) [exact] Membership in H-lc.**
- $n_k^2=\sum_jW_jr_j^{2k}k^{-2\alpha_j}$, with $W_j\ge0$ and $\alpha_j\ge0$, is log-convex.
- *Proof:* each term is log-convex ($-2\alpha\log k$ is convex). A sum of log-convex sequences is log-convex, since $a_k^2\le a_{k-1}a_{k+1}$ and $b_k^2\le b_{k-1}b_{k+1}$ give $(a_k+b_k)^2\le(a_{k-1}+b_{k-1})(a_{k+1}+b_{k+1})$ by $2a_kb_k\le2\sqrt{a_{k-1}b_{k+1}a_{k+1}b_{k-1}}\le a_{k-1}b_{k+1}+a_{k+1}b_{k-1}$. ∎
- Legendre factors with real $x>1$ are log-convex (L2.4).
- So the non-oscillating parts of rows 1, 2a (real $x$), 2a′, 3 and 5 lie in H-lc **asymptotically**. This is the only sense in which H-lc follows from T1.

**(e) [exact] Bias of E1 for the single-term model $n_k=Ck^{-\alpha}r^k$, with the envelope regime constant over the fit range.**
- $\log\hat\rho_K=\log\rho+\alpha\,s_K$, where $s_K$ is the least-squares slope of $\log j_k$ against $k$ over the fit range.
- The regime decides $j_k$:
  - decaying regime, where $r(1+1/k)^{-\alpha}<1$ throughout (in particular $r\le1$, $\alpha\ge0$): $j_k=k-7$;
  - growing regime, where $r\ge(1+1/(k-7))^{\alpha}$ throughout: $j_k=k$;
  - otherwise mixed.
- *Proof:* in a monotone regime the envelope is one endpoint of the window (as in (b)). Then $\log e_k=\log C-\alpha\log j_k+j_k\log r$, and $j_k-k$ is constant, so the slope is $\log r-\alpha s_K$. ∎
- **Exact values at the orders measured:** $s_{24}$ = 0.09831 (decaying) / 0.05707 (growing); $s_{32}$ = 0.06210 / 0.04276. These are the sums over $j=1..6$ (or $1..8$) of $j\log\frac{\bar m+j}{\bar m-j}$, divided by 182 (or 408), computed by hand.
- **Higher orders, approximate** (from $s\approx c/\bar m$, with $c$ = 1.03–1.05 fixed by the two exact pairs): $s_{48}\approx$ 0.0361 / 0.0286; $s_{64}\approx$ 0.0254 / 0.0215; $s_{96}\approx$ 0.0160 / 0.0143; $s_{128}\approx$ 0.0116 / 0.0107. The check script (`a1tasym_check.py`, function `s_K`) computes and logs the exact values, and every scored prediction uses them.
- **On the edge** ($\rho=1$, decaying): $\hat\rho_{24}$ = 1.0504 and $\hat\rho_{32}$ = 1.0315 for $\alpha=\tfrac12$; 1.1589 and 1.0977 for $\alpha=\tfrac32$.

**(e′) [exact] E2 and E3 on the same model.**
- **E2** fits $(1,j,\log j)$ through the distinct envelope-selected points $(j_k,\log n_{j_k})$. On this model those points lie exactly on $\log C+j\log r-\alpha\log j$, so the fit is exact and $\hat\rho^{\rm E2}=\rho$ at every $K$.
- With a correction $(1+c_1/k)$ the bias is $O(c_1/K^2)$ [truncation: first correction; parameter $c_1$ (−1/8 for a −1/2 point)].
- **E3:** $\log\rho=(s_{K_2}\log\hat\rho_{K_1}-s_{K_1}\log\hat\rho_{K_2})/(s_{K_2}-s_{K_1})$ is exact on this model in one regime. In two regimes it is exact with each $s$ taken in its own regime.

**(f) [exact bound] Oscillation (L1, $\kappa>0$).**
- **Envelope coverage.** Let $\theta'\le\pi/2$ and $8\theta'\ge\pi$. The 8 phases $k\theta'-\varphi$ in a window, taken mod $\pi$, leave no gap longer than $\theta'$. So $\max_{\rm window}|\cos|\ge\cos(\theta'/2)\ge2^{-1/2}$, and the log-modulation of the envelope is at most $\tfrac12\log2=0.347$ (one term, $\kappa=1$, before the factor $r^{j-k}$ inside the window).
- **Slope error.** A perturbation $|p_k|\le P$ changes the slope by at most $P\sum|k-\bar k|/\sum(k-\bar k)^2$: $0.231P$ at order 24 and $0.176P$ at order 32 (exact numbers), of either sign.
- **For a tanh pole of the linearised input,** $\theta'=\arctan(\pi/(2|z_0|))$, so coverage needs $|z_0|\le3.80$.
- Oscillation and 2b are the only mechanisms in the catalogue that can raise $\hat\rho_K$ with $K$.

**(g) [exact on the two-term model] Competing terms.**
- Model: $n_k^2=W_1r_1^{2k}k^{-2\alpha}(1+we^{-2gk})$ with $g=\log(r_1/r_2)>0$ and $w=W_2/W_1$.
- $\Delta\log n_k=\log r_1-\alpha\Delta\log k-\tfrac12\Delta\log(1+we^{-2gk})$, so the rate deficit at order $k$ lies in $(0,g)$, with crossover at $k_c=\ln w/(2g)$.
- The estimator's drift between two orders is (a)'s weighted mean of this deficit.
- **No uniform bound.** At given $K$, the remaining deficit is largest when $g\approx\ln w/(2\bar k_K)$, where it is about $\ln w/(2\bar k_K)\times O(1)$.
  - When the term with the larger rate is one source of many (one sequence of $N$, one position, one unit), $\ln w$ grows like $\ln$ of the number of competing sources.
  - With $\ln w\approx7$ (one of about $10^3$), the worst case still leaves about 3% at order 128.
- So **no finite order guarantees 1% against competing terms** [exact, as a property of the model]. Measured stability under H-lc is evidence, not proof.

## 8. What the logged 24→32 changes imply (uses measured numbers; fits no vector)

**Decomposition.** Using (e), the measured change $\ln(\hat\rho_{32}/\hat\rho_{24})$ splits into the part an $\alpha=\tfrac12$ term gives in the point's regime (decaying if $\hat\rho>1$, growing if $\hat\rho<1$) and a remainder.

The rows are the seven points. The columns give the leader (logged top linearised source, an estimate), the catalogue row, the measured $\ln$ ratio, the $\alpha=\tfrac12$ part, and the remainder.

| Point | Leader | Row | $\ln$ ratio | $\alpha=\tfrac12$ part | Remainder |
|---|---|---|---|---|---|
| $d_{\rm SOAP}$, $D$ | tanh1 | 2a | −0.0454 | −0.0181 | −0.0273 |
| $d_{\rm SOAP}$, $F$ | tanh1 | 2a | −0.0658 | −0.0181 | −0.0477 |
| `lbmin` start | tanh1 | 2a | −0.0975 | −0.0278 (decaying at 24, growing at 32) | −0.0698 |
| pcg2 start | tanh1 | 2a | +0.0006 | −0.0072 | +0.0078 |
| check-1, run from 0 | tanh1 | 2a | −0.0304 | −0.0072 | −0.0232 |
| check-1, run from $d_{\rm SOAP}$ | tanh1 | 2a | −0.0165 | −0.0072 | −0.0094 |
| check-1, run from `lbmin` | tanh0 | 2b | −0.0379 | (not applicable) | — |

**What one 2a pair can produce [truncation: L2.4's uniform approximation, and the least-squares weights replaced by the window's central order; hand values of $I_0$ and $I_1$].**
- One pair's total change between the two windows is $\zeta[g(\bar m_{32}\zeta)-g(\bar m_{24}\zeta)]$. Here $\bar m$ is the central effective order: 11 and 17 for decaying sequences, 18 and 24 for growing ones.
- Its maximum over $\zeta$:
  - about **0.022 for decaying** sequences, at $\zeta\approx0.15$–0.17 ($k^*\approx6$);
  - about **0.010 for growing** ones, at $\zeta\approx0.1$.
- This total includes the pair's own prefactor part.

**Reading.**
- **$d_{\rm SOAP}$ on $D$** (−0.045): above the one-pair maximum (0.022) and above the $\alpha=\tfrac12$ part alone (0.018). So terms beyond one pair contribute at least about 0.023. They can only be competing terms ((g)) or +1/2-type terms (row 3; $\alpha=\tfrac32$ alone gives 0.054).
- **$d_{\rm SOAP}$ on $F$** (−0.066): needs effective $\alpha=1.82>\tfrac32$, so it **requires competing terms** whatever the mixture of types. The larger drift on $F$ than on $D$ along the same direction is what (g) gives for $\ln w\sim\ln N$.
- **Check-1 points of the 2a runs** (−0.030, −0.017 against a one-pair maximum of 0.010): competing terms, consistent with many active sources at $\hat\rho\approx0.2$.
- **`lbmin` start:** competing terms, plus a mixed envelope regime near $\rho=1$.
- **pcg2:** a 2a pair can only lower $\hat\rho$ (L2.4: $g$ increasing). The +0.06% is within $10^{-3}$, so the leading pair is in the pole-like regime ($K\zeta\ll1$, flat), or a small L1 oscillation.
- **Check-1 point of the `lbmin` run:** 2b; no derived reading.

**Conclusion [exact given T2 and the stated truncations].** At six of the seven points the 1a drift is not the asymptotics of one singularity. It is mainly the crossover of competing terms, and by (g) the theory does not bound that crossover without the gap and the weight ratio. C4 (per-sequence and per-position decomposition) tests this directly.

## 9. T3: what this implies for $K_{\rm rt}$, $W$, $f$ and $\delta$ (at θ_150 only; preliminary)

**Prefactor (E1) [exact, from (e)].**
- An $\alpha=\tfrac12$ term needs $\tfrac12s_K\le\ln1.01$: $K_{\rm rt}\gtrsim70$ (growing) or $\gtrsim80$ (decaying, the regime near and inside the edge, which 1b uses).
- A row-3 term needs $K_{\rm rt}\gtrsim200$.
- E2 removes the prefactor exactly ((e′)), leaving $O(1/K^2)$.

**Pair (2a) [truncation as L2.4].**
- For $K\zeta\ll1$ the estimator reads the geometric-mean modulus, with error $\le\zeta$, which is under 1% when $\zeta\le0.01$.
- Otherwise the fit range must start well past the crossover. With $f=\tfrac12$ that is $K\zeta\gtrsim4$, which leaves a further deficit of $1/(8\zeta k^2)$, under 0.1%.
- So $K_{\rm rt}\ge4/\zeta=4k^*$. The **[bench]** order-of-magnitude estimate $k^*\approx30$ gives $K_{\rm rt}\approx120$.
- The worst geometry ($\zeta$ just above 0.01) needs $K\approx400$.

**Competing terms:** no derived $K_{\rm rt}$ ((g)). Only a measured spread under H-lc.

**Window:** $W=8$ covers L1 dips when $\theta'\ge\pi/8$ (tanh poles with $|z_0|\le3.8$). That is not known per point, so $W=8$ is kept and flagged.

**Result (stated as parameters):**
- **The derived $K_{\rm rt}$ exceeds 32 at every 2a point.**
- The candidate is $K_{\rm rt}=128$ with **E2** ($W=8$, $f=\tfrac12$). E2 is the "derived estimator" of the contract.
- Margin $\delta(128)=\beta_{\rm E2}(128)+$ the measured spread (§5 of the contract), with $\beta_{\rm E2}(128)\le0.1\%$ from the pair part. The competing part has no derived bound and enters only through the measured spread.
- E1 at 128 adds the prefactor $\tfrac12s_{128}\approx0.6\%$ (decaying), or about 1.7% if a row-3 term leads.
- At the 2b point: no $K_{\rm rt}$ and no $\delta$.
- **§5 is triggered** ($K_{\max}=128$). Whether 1% holds there is decided by measurement (D2 or D2′). The 1% target and $\delta$ go to the 1b contract for the owner's approval (consolidated note 5).
- Mark: [truncation: finite $K_{\rm rt}$; parameters $K_{\rm rt}=128$, $W=8$, $f=\tfrac12$, E2; valid under H-iso, H-A and H-lc; θ_150, seed 5 only].

## 10. The rule for the blind higher-order predictions (used in the predictions file)

**Rule PR [exact on the single-term model, by (e) and (e′); a stated model choice elsewhere].**
- For each point, take $\hat\rho_{24}$ and $\hat\rho_{32}$ as logged (4–5 digits). Assign each its own regime (decaying if $\hat\rho>1$).
- Solve (e) for $\alpha_{\rm eff}=\max\big(0,\ (\ln\hat\rho_{24}-\ln\hat\rho_{32})/(s_{24}-s_{32})\big)$ and $\ln\rho_\infty=\ln\hat\rho_{32}-\alpha_{\rm eff}s_{32}$.
- Predict $\hat\rho^{\rm E1}_K=\rho_\infty\exp(\alpha_{\rm eff}s_K)$, in the regime of $\rho_\infty$, for $K$ = 48, 64, 96, 128, and $\hat\rho^{\rm E2}_K=\rho_\infty$.
- **What the rule assumes:** that the drift behaves like a single type, so it is E3 used as a predictor.
- **Expected failures under §8:**
  - if a competing crossover finishes before 128, the measured $\hat\rho^{\rm E1}$ falls faster at first and then flattens;
  - if it continues, the measured value falls below the prediction;
  - pcg2 (flat, $\alpha_{\rm eff}=0$) is predicted constant, and a resolving pair would lower it by up to $\zeta$.
- The rule is chosen now, before any vector is seen. Its exact outputs are computed by the check script from the inputs written in the predictions file, before the script opens any vector.

## 11. Marks summary

The rows are the statements; the columns give the mark and the hypotheses or parameters.

| Statement | Mark | Hypotheses / parameters |
|---|---|---|
| L1 | exact | — |
| L2.1, L2.2 (form), L2.3 | exact under H-A | H-A; the location formula is a truncation in $|\varepsilon_\pm|$ |
| L2.4 | quoted; truncation | uniform asymptotics, $O(1/k)$ |
| L2.5 | exact; $A=B=0$ open | — |
| L2.6 (Theorem 3 corollary, G′ failure) | exact under H-A | — |
| L2′ 2a | exact under H-A | — |
| L2′ 2b: accumulation into tanh; existence of singularities; $\rho\le$ about $|\eta'|$ | exact (given $b\ne0$, H-A) | — |
| L2′ 2b: accumulation of softmax-denominator zeros; asymptotics; exact modulus | open | — |
| L3 local form | exact under H-A$'$ | — |
| L3 downstream | open | H-far |
| T1 | exact given the quoted transfer theorem | H-iso, H-A; truncation $g$, $O(1/k)$ |
| T2 (a), (b), (d), (e), (e′), (f), (g) | exact | (e′) correction a truncation |
| T2 (c) | exact under H-lc | H-lc (unverifiable) |
| §8 one-pair maxima | truncation | L2.4 approximation, central-order weights, hand numerics |
| T3 values | truncation | $K_{\rm rt}$, $W$, $f$, E2; [bench] $k^*$ estimate; θ_150 only |
| PR | a stated prediction rule | exact on the single-term model |

## 12. For A1-T-rootlin (coordination; the main agent relays)
- By L2.6, the root-test R can be below or above the linearised R. One induced zero inside $|\eta_0|$ makes $R$ smaller than the linearised estimate (ratio > 1, as along pcg2). Both outside makes it larger (ratio < 1, as in F2).
- By L2′ 2b, a tanh0 or softmax leader can put singularities nearer than its induced pair.
- The linearised rate of a last-block tanh pole is therefore an estimate of a pole that is **not** a read-out singularity.
- A1-T-rootlin's orders should follow this task's $K_{\rm rt}$ (consolidated note 8).
