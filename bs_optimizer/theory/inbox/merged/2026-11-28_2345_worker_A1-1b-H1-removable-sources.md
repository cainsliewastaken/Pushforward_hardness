# H1: removable sources in the bench transformer, and the exact radius past them (worker submission, 2026-11-28)

**For:** the theory admin. It supports A1 stage 1b, contract `active/inbox/2026-11-28_2330_worker_A1-stage1b-contract-v1.md`, §5.

**Status:** unaudited. Nothing may rest on it until it is merged (WORKER_GUIDE §1(b)). It does not contradict BEST_STEP. It says when the hypothesis G′ of Theorem 3.3 fails in this model, and it proposes an extension for the case where it fails.

**Marks:**
- **[exact]**: proved here, under the stated hypotheses;
- **[quoted]**: a classical result, cited and not re-proved;
- **[conjecture]**: not proved;
- **[truncation: …]**: as in BEST_STEP.

## 0. The model and the facts used

The model is `bench/yardstick_seq.py`. `bench/bso.py` imports it unchanged (bso.py line 4), and so does `bench/xmodel.py` (`import yardstick_seq as ys`, line 38). It uses these facts:

- **(A1) The residual stream is updated only by addition.**
  - $h\leftarrow h+{\rm mix}$ (line 67) and $h\leftarrow h+\tanh(\cdot)W_2^\top+c_2$ (line 69).
  - The stream starts as `emb[x] + pos` (line 63). Along a step this is affine in $\tau$, so it is entire.
- **(A2) The stream is read only through a LayerNorm with no parameters.** $LN(h)=c/\sqrt{{\rm mean}(c^2)+\epsilon}$, with $c=h-{\rm mean}(h)$ and $\epsilon=10^{-6}$ (lines 56–58).
  - The reads are $a=LN(h)$ for $q,k,v$ (lines 65–66), $m=LN(h)$ for the MLP (line 68), and the read-out $LN(h)$ (line 70).
  - No other operation takes $h$ as input.
- **(A3)** The outputs are $LN(h_{\rm final})\,{\rm head}^\top+{\rm hb}$ (line 70). `head` and `hb` come after the last LN.
- **(A4)** Weights enter affinely along a step: $W(\tau)=W+\tau\,dW$. Every map other than tanh, exp, the softmax division and LN is a polynomial in its inputs and $\tau$.
- **(A5)** Each position has its own stream $h_t$. Position $t$'s stream reaches other positions only through $LN(h_t)$, as the keys and values of later attention (line 66, causal mask line 40).

**Notation:**
- $\delta=\tau-\tau_*$; $\bar x$ is the centring $x-{\rm mean}(x)$ over the $D$ features.
- For complex vectors, ${\rm mean}(x^2)=\frac1D\sum_ix_i^2$ (no conjugate).
- **Pole-type sources** $\mathcal P$: tanh units and attention softmax denominators. **Branch-type sources** $\mathcal B$: LayerNorm variances.

## 1. Lemma (removable poles) [exact]

**Statement.** Let $h(\tau)\in\mathbb C^D$ be meromorphic near $\tau_*$, with a pole of order $k\ge1$:
$$h=\delta^{-k}P(\tau)+Q(\tau),$$
with $P$ and $Q$ analytic near $\tau_*$. Assume the non-degeneracy condition
$$\textbf{(N)}\quad {\rm mean}\big(\bar P(\tau_*)^2\big)\ne0 .$$
Let $LN(h)$ be continued analytically from some point of a punctured disc $0<|\delta|<r$ on which ${\rm mean}(\bar h^2)+\epsilon\ne0$. Then:
1. $LN(h)$ is single-valued on the punctured disc and extends analytically to $\tau_*$, with value $\pm\bar P(\tau_*)/\sqrt{{\rm mean}(\bar P(\tau_*)^2)}$.
2. $\epsilon$ plays no part: the statement holds for any $\epsilon\ge0$.

**Proof.**
- $\bar h=\delta^{-k}(\bar P+\delta^k\bar Q)$, so ${\rm mean}(\bar h^2)+\epsilon=\delta^{-2k}N(\tau)$, with $N={\rm mean}((\bar P+\delta^k\bar Q)^2)+\epsilon\delta^{2k}$.
- $N$ is analytic near $\tau_*$, and $N(\tau_*)={\rm mean}(\bar P(\tau_*)^2)\ne0$ by (N). So on a disc around $\tau_*$, $N\ne0$, and $\sqrt N$ has a single-valued analytic branch there.
- **Single-valued.** Any continuation $\sigma$ of $\sqrt{{\rm mean}(\bar h^2)+\epsilon}$ along a path in the punctured disc satisfies $(\delta^k\sigma)^2=N$. So $\delta^k\sigma/\sqrt N$ is continuous along the path with square 1, hence constant ($\pm1$). The continuation is therefore single-valued, equal to $\pm\sqrt N\,\delta^{-k}$.
- **Removable.** $LN(h)=\bar h/\sigma=\pm(\bar P+\delta^k\bar Q)/\sqrt N$, which is analytic at $\tau_*$. ∎

**Remarks.**
- (N) is a condition on a complex vector. It can fail (the zero set is of real codimension 2), so it must be checked at each pole met. If it fails, $N(\tau_*)=0$ and $LN$ may be singular at $\tau_*$; that case is not decided here.
- The winding number of ${\rm mean}(\bar h^2)+\epsilon$ around $\tau_*$ is $-2k$, which is even. This is why the square root has no branch there.

## 2. Corollary (G′ fails at pole-type sources) [exact under the stated conditions]

**Residues.** A pole-type source puts a pole into one stream $h_t$ only, through (A1):
- **tanh unit $j$** at $(b,t)$, at a zero $\tau_*$ of $\cosh z$ with $z'(\tau_*)\ne0$: $\tanh z=\frac1{z'(\tau_*)\delta}+O(1)$. So $k=1$ and $P(\tau_*)=W_2(\tau_*)_{:,j}/z'(\tau_*)$.
- **softmax row $t$** of block $b$, at a simple zero of $s$: $P(\tau_*)=\big(\sum_{j\le t}e_{tj}(\tau_*)v_j(\tau_*)\big)W_o(\tau_*)^\top/s'(\tau_*)$.
- Several sources with poles at the same $\tau_*$ and the same $t$ add their $P$s; the Lemma applies to the sum.

**Statement.** Let $u\in\mathcal P$ have its pole at $\tau_*=\tau_u(d)$, and assume:
- (i) (N) holds for $h_t$ at $\tau_*$;
- (ii) no source other than $u$, its conjugate and other pole-type sources at $(\cdot,t)$ meeting (i) has its input in its singular set at $\tau_*$;
- (iii) the continuation of every LN downstream is taken as in the Lemma.

Then every output is analytic at $\tau_*$. So **G′ fails at $u$**: $u$ gives no singularity of the outputs.

**Proof.**
- Induction over the operations after $u$, in graph order.
- $h_t$ keeps the form $\delta^{-k}P+Q$: later additions are analytic at $\tau_*$, by (ii) and the induction.
- Every read of $h_t$ is an LN (A2), which is analytic at $\tau_*$ by the Lemma.
- Every other stream reads $h_t$ only through those LNs (A5).
- The outputs are a linear map of an LN (A3). ∎

**Consequence for Theorem 3.** Write $m=\max_ur_u$, with Theorem 3's own $r_u$ (BEST_STEP line 56).
- If every source attaining $m$ is pole-type and meets (i)–(iii), and nothing else lies on the circle $|\tau|=1/m$ (genericity: no other source has its zero at exactly that modulus), then the outputs are analytic on a neighbourhood of the closed disc $|\tau|\le1/m$.
- So the radius of the outputs is **strictly greater than** $1/m$. Theorem 3.2's bound (line 58) is then strict, and $\{m<1\}\subsetneq R$ near such steps.
- Then $1/m$ is a lower bound only, and Theorem 3.3 does not apply.

## 3. Proposed extension: the exact radius past removable poles

**Definition (genuine sources).**
- For $u\in\mathcal B$, let $\hat\tau_u(d)$ be a zero of smallest modulus of $h_u={\rm mean}(\bar h^2)+\epsilon$, the stream continued past removable poles.
- It is searched in the disc $|\tau|<\min_{v\in\mathcal B,\ v\text{ upstream of }u}|\hat\tau_v|$. **Pole-type sources do not bound the discs.**
- $\hat r_u=1/|\hat\tau_u|$ and $\hat m=\max_{u\in\mathcal B}\hat r_u$.
- Poles of $h_u$ are not zeros; $h_u$ is meromorphic.

**Proposition E1 (lower bound) [exact under (N) at every pole of every stream in the disc].** The radius of $\sum_k\tau^kP_k(d)$ is at least $1/\hat m$. So $\hat m<1$ implies $d\in R$, and $\{m<1\}\subseteq\{\hat m<1\}$.

*Proof.* Let $\mathcal D=\{|\tau|<1/\hat m\}$. By induction over the operations in graph order, on $\mathcal D$:
- every LN output, $q,k,v$, score, tanh input $z$ and softmax denominator $s$ is analytic;
- every stream is meromorphic with isolated poles.

The steps:
- **Base:** (A1), the stream starts affine in $\tau$.
- **LN step:** $h_u$ has no zero in $\mathcal D$, since such a zero would have modulus below $1/\hat m$ (definition of $\hat\tau_u$, and $\mathcal D$ lies inside its disc). Its poles have even order (§1, remark). So the square root is single-valued on $\mathcal D$ minus the poles, and the Lemma removes the poles.
- **Linear maps and exp** keep analyticity.
- **Division by $s$ and tanh of an analytic $z$** give meromorphic terms with isolated poles in $\mathcal D$, added to a stream (A1).
- **Outputs:** an LN of a stream, so analytic on $\mathcal D$ (A3). Then BEST_STEP Theorem 1 applies.

$\{m<1\}\subseteq\{\hat m<1\}$ holds because every $\mathcal B$ disc of Theorem 3 is contained in the extended one, so $|\hat\tau_u|\ge$ (the Theorem 3 bound). ∎

**Proposition E2 (G′ for the final LayerNorm) [exact under (S′) below].** Let $u$ be an LNf source at position $t$ attaining $\hat m$, with $\hat\tau=\hat\tau_u$. Then the outputs at $t$ are genuinely singular at $\hat\tau$, provided:
- **(S′)** ${\rm head}(\hat\tau)={\rm head}+\hat\tau\,d{\rm head}$ ($O\times D$, complex) has trivial null space (rank $D=48$);
- no other source's singularity at $\hat\tau$ reaches position $t$'s outputs.

*Proof.*
- $h_u(\hat\tau)=0$ means ${\rm mean}(\bar h^2)=-\epsilon\ne0$, so $\bar h(\hat\tau)\ne0$.
- If the zero of $h_u$ has odd order, $LN=\bar h/\sqrt{h_u}$ has a branch point of type $(\tau-\hat\tau)^{-j/2}$, $j$ odd. If it has even order $2j$, it has a pole of order $j$.
- Either way, $LN$ is unbounded near $\hat\tau$ in the direction $\bar h(\hat\tau)$.
- ${\rm head}(\hat\tau)\bar h(\hat\tau)\ne0$ by (S′). So some output is unbounded near $\hat\tau$. ∎

**For inner LayerNorms** (LNa0, LNm0, LNa1, LNm1) **[conjecture]:** a branch point is not removed downstream, so G′ holds. It is not proved. A square-root singularity entering $q,k,v$ or $z$ produces, through exp and tanh, poles that accumulate at $\hat\tau$ in the stream, and the Lemma does not cover an accumulation point. It is tested by monodromy (contract v1, §5).

**No real zeros [exact].** For real $\tau$ the weights are real, so $h_u\ge\epsilon>0$. Hence every $\hat\tau_u$ is non-real and comes with its conjugate.

**Proposition E3 (the boundary, square-root type).** This is **[proved under the hypotheses below; uses the quoted Darboux transfer: an isolated singularity $(1-\tau/\zeta)^{-1/2}g(\tau)$ with $g$ analytic at $\zeta$ contributes coefficients $C\,k^{-1/2}\zeta^{-k}(1+O(1/k))$]**.

Let $\hat m(d)=1$. Suppose that:
- the outputs' only singularities on $|\tau|=1$ are finitely many conjugate pairs $\zeta,\bar\zeta$ (non-real, by the remark above), each of exact type $(\tau-\zeta)^{-1/2}\times$analytic + analytic;
- the outputs are analytic on a disc of radius $>1$ apart from these.

Then $\sum_kP_k(d)$ converges, so $d\in R$.

*Proof.*
- The coefficients are a finite sum of $C_q k^{-1/2}\zeta_q^{-k}(1+O(1/k))$, plus terms decaying geometrically.
- Since $\zeta_q^{-1}=e^{-i\varphi_q}$ with $\varphi_q\notin2\pi\mathbb Z$, each $\sum_kk^{-1/2}e^{-ik\varphi_q}$ converges (Dirichlet test, $k^{-1/2}$ decreasing).
- $\sum_kk^{-3/2}$ converges.
- Abel's theorem then gives the value $f(1)$ (BEST_STEP Theorem 1.1, line 43). ∎

**This decides part of BEST_STEP §8 (line 186) for this case only:** simple zeros of $h_u$ at the final LN, where Proposition E2's type holds.
- Still open: zeros of $h_u$ of higher odd order (type $-j/2$, $j\ge3$: the coefficients grow like $k^{j/2-1}$, so the series diverges, and the point is not in R [exact by the same transfer]); inner-LN branch points (type unknown); essential singularities.
- **Correction:** for $j\ge3$ the step is outside R, which is decided. The open cases are the inner LNs and accumulations of poles.

**Edge condition with $\hat m$.** Theorem 8's proof (lines 133–140) uses only that the constraint functions are $C^1$ and homogeneous of degree 1, together with Proposition E1's inclusion.
- Homogeneity: $\hat r_u(sd)=s\,\hat r_u(d)$, by the same scaling argument as Theorem 3.1 [exact].
- $C^1$ under the analogue of (S) for $\hat\tau_u$: a simple zero, unique modulus up to conjugation, and $\hat r_u$ continuous. Then $\nabla\hat r_u$ is given by the formula of BEST_STEP line 131, with $h_u$ the continued variance [exact under that condition].
- So Theorem 8.1–8.2 hold for $\{\hat m\le1\}$ [exact under (S) for $\hat\tau$, (N) at every pole, and G′ for the attaining sources (E2, or the conjecture for inner LNs)].

**What stays open:**
- (N) at every pole, and (S′), are checked numerically, not proved.
- G′ for inner LNs (conjecture).
- (S) for $\hat r_u$.
- Membership on the boundary at inner-LN branch points.
- Steps where (N) fails.

## 4. Computing it, and the check against the 1a root test

**Evaluation** (complex128):
- The network is evaluated at complex $\theta+\tau d$ as is. Near a removable $\tau_*$, $h_t$ is large but finite, and LN's scale invariance keeps $LN(h_t)$ finite. Only $\tau=\tau_*$ exactly fails, and that set has measure zero; Newton iterates and circle points avoid it by $\ge10^{-8}|\tau_*|$.
- The square root of each $h_u$ is continued along the path from 0, by unwrapping the phase of $h_u$ along the path with adaptive refinement near poles. By §1 the result does not depend on the side on which a pole is passed (its winding is even).

**Search:**
- Pole-type sources are still located, exactly as in contract §3. Their poles are now used, not as disc bounds, but for two things:
  - (N) is checked at each pole: $|{\rm mean}(\bar P^2)|\ge10^{-6}\,{\rm mean}(|\bar P|^2)$, else the point is flagged;
  - seeds for the LN zeros they create. To leading order $\delta^{-1}=w$ solves ${\rm mean}(\bar P^2)w^2+2\,{\rm mean}(\bar P\bar Q)w+{\rm mean}(\bar Q^2)+\epsilon=0$ (for $k=1$), giving seeds $\tau_*+1/w$ [truncation: first order in $\delta$; only a seed for Newton].
- The other seeds are the roots of each $h_u$'s Taylor series inside 0.9 of its series disc. The series of $h_u$ stops at the nearest pole, so seeds beyond it come only from the pole formula and from the circle counts.
- **Guard:** on a circle, the winding number of a meromorphic $h_u$ equals zeros minus poles. The poles inside are known (the upstream pole-type poles at that position, with order $2k$), so zeros = winding + $\sum2k$ [exact, argument principle].

**Check against the root test.** Under G′ the root test estimates the outputs' true radius (BEST_STEP Theorem 5's $\mathcal D$; a truncation in $K_{\rm rt}$). Under E1–E2 that radius is $1/\hat m$. The test:
- $1/\hat m$ agrees with $\hat\rho_{32}$ within 10%;
- where a pole-type source attains Theorem 3's $m$, $1/\hat m>1/m$.
- *[conjecture]* The 24→32 drift in F10/F12 comes from interference between near pairs of LN branch points created next to one pole (§3 seeds: two zeros about 0.1 apart).

**Predictions for the 1a points** (blind; 1 seed, 1 state).
- Basis:
  - the $\hat\rho_{32}$ values of F10/F12, with the true value at or below the order-32 estimate (the estimate falls from 24 to 32);
  - the created-zero offset of about 4% of $|\tau_*|$ (from the init scales, an estimate).
- The rows are the 1a points. The columns are the 1a root test at orders 24/32, the predicted extended radius $1/\hat m$, the predicted Theorem 3 value $1/m$, and the predicted probability that a pole-type source attains $m$ (so that $1/\hat m>1/m$ strictly).

| Point | $\hat\rho$ 24 / 32 (1a) | $1/\hat m$ | $1/m$ (Theorem 3) | P(pole-type attains $m$) |
|---|---|---|---|---|
| $d_{\rm SOAP}$ on $D$ | 2.560 / 2.447 | 2.40 (2.28–2.50) | 2.32 (2.15–2.45) | 0.6 |
| $d_{\rm SOAP}$ on $F$ | 2.618 / 2.451 | 2.40 (2.28–2.50) | 2.32 (2.15–2.45) | 0.6 |
| pcg2 start | 0.8389 / 0.8394 | 0.835 (0.81–0.86) | 0.81 (0.76–0.84) | 0.6 |
| `lbmin` start | 1.0125 / 0.9184 | 0.89 (0.85–0.93): outside R | 0.86 (0.80–0.92) | 0.6 |
| check-1 points (3) | 0.207–0.210 / 0.201–0.204 | 0.199 (0.19–0.205) | 0.19 (0.17–0.205) | 0.6 |

- Across all points, $(1/\hat m)/(1/m)$ is predicted in [1.00, 1.10], median 1.03.
- The source attaining $\hat m$ at $d_{\rm SOAP}$ is an LNf source at the position of a tanh1 pole (80%; tanh1 is in the last block, so LNf is the only LN downstream of it at that position).
- (N) and (S′) hold at every point (95%).
- **A miss** (agreement worse than 10%, or $1/\hat m<1/m$, which E1 forbids) means a bug or a failure of (N). It is explained before anything else runs.

## 5. What changes in contract v1 if this extension is merged

- **R and the constraint.**
  - Phase B constrains $\hat m<1$ (Proposition E1), not $m<1$.
  - Pole-type sources are tracked but no longer bound the region.
  - Their (N) checks join E1.
  - The guard's winding counts subtract the known poles.
- **P3:** the attaining source of $\hat m$ is always a LayerNorm. At $d_{\rm SOAP}$ it is LNf at a tanh1-pole position (80%). Theorem 3's $m$ is still reported, with P3's old statement (tanh1, or the LN next to it) for $m$.
- **P5:** the `lbmin` start is outside R under $\hat m$ too: $1/\hat m$ = 0.89 (0.85–0.93), 95%.
- **P7:**
  - pole-type sources: removable (Corollary, 90%; no longer a G′ question for the region);
  - LNf: genuine by E2, with (S′) checked (95%);
  - inner LNs: genuine by monodromy test (conjecture, 90%).
- **Naming rule:**
  - the $d^*$ label (1 seed, 1 state, preliminary, necessary conditions only) may go to the lowest end point on $\{\hat m<1\}$ that passes E1 and E2 or E3, with (S) for $\hat\tau$, (N) at every pole, and G′ at its active sources (E2, or a passed monodromy test);
  - an end point on $\{m<1\}$ alone keeps "lowest found in $\{m<1\}$ (stand-in; a subset of R)";
  - **edge membership:**
    - an active LNf source with a simple zero (E3 type): "edge point in R (Proposition E3)";
    - an active zero of higher odd order: "edge point not in R; limit of R";
    - an inner-LN active source: "membership undecided (BEST_STEP §8)".
- **Cost:** about +30% per $r$ evaluation (pole-seeded Newton for the LNs downstream of each candidate pole, and adaptive branch tracking). The Phase B projection rises from about 1.7 h to about 2.2 h, which still needs the owner's yes.

## Lookups

- **Theory:** BEST_STEP Theorem 1.1 (line 43); Theorem 3 (lines 56–61); (S) (line 131); Theorem 8 (lines 133–140); §8 (lines 185–186).
- **Quoted results:** the argument principle; the Darboux transfer; the Dirichlet test; Abel's theorem.
- **Code:** yardstick_seq.py lines 40, 56–58, 63–70; bso.py line 4; xmodel.py line 38; series.py lines 64–73 (the LN source, $\epsilon$).
- **Facts:** F10, F12 (preliminary; 1 seed, 1 state).
- **Not run:** nothing in this file was computed.
