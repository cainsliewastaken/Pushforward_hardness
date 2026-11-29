# Estimators of the theory's quantities, checked against their definitions

Theory admin, 2026-11-29. This file was written after the OH1-r3 miss, so that every estimator in the code can be checked against its theory definition (rubric R-H1, ce0d9be).

**Sources:**
- `$SCRATCH/hn_logs/held/theory_admin3/` (`gate_oh1_v3.md`, `oh1r3_miss.md`, `P2_after_run.md`, `oh1_v3_noise.md`), and the gate notes `../active/gates/notes/{OH1r3,P1,P3,P4,P5}_theory.md`.

**Conventions:**
- Notation as BEST_STEP §2 and `DESIGN.md`.
- Marks: **[exact]**, **[truncation: what, parameter]**, **[open]**.
- Numbers from runs are facts with their labels, not theory. They are cited, not proved.

## E1. The batch-reading noise from one batch [exact]
- **Statement.** BEST_STEP Theorem 11: "For fixed targets, $\hat e_k$ is unbiased with variance $c_B(\langle u^2\rangle-e_k^2)$". The same holds for any scalar reading that is a batch mean of per-point values, for example $\hat g\cdot q=\frac1{|B|}\sum_{i\in B}u_i$.
- **Consequence.** The reading's variance is $c_B$ times the population variance of the $u_i$. It is estimated without bias from the one batch by $c_B\cdot\frac{|B|}{|B|-1}\cdot\widehat{\rm var}_{i\in B}(u_i)\cdot\frac{n-1}{n}$, which has $|B|-1$ degrees of freedom.
  - With sequences as the sampling units, $|B|$ is the number of sequences.
  - The two-halves reading of DESIGN M3a is exact in mean but has 1 degree of freedom. So it is the noisiest unbiased choice, not the theory's limit.
- **Proof.** Theorem 11's variance, and the standard unbiasedness of the finite-population sample variance under uniform sampling without replacement.

## E2. Reading the scale on the next training batch breaks M1–M3's setting [exact]
- **Statement.** If step t's scale (O4's $\eta^*$, or a line search) uses the targets of $B_{t+1}$, then $\theta_{t+1}$ is not a function of $\mathcal I_t$. Then:
  - DESIGN §2's setting ("$d_t$ is a function of $\mathcal I_t$") fails;
  - M1's proof step ("$\theta_t$ is a function of $\mathcal I_{t-1}$") fails;
  - M2's transported prior and M3's gain formula do not hold as derived. DESIGN §4 says the same for transport estimator (b).
- **At order 1:** if $\eta^*$ is read on sequences $S\subseteq B_{t+1}$, the reading on $S$ at $\theta_{t+1}$ has zero order-1 Gauss–Newton slope along $u_t$: $\hat a_1+\eta\,u^\top\hat G_Su=0$.
- **Remedy [exact]:** read the scale on sequences that no later step trains on (`xsep=1` in `bench/oh1.py`). Then the setting holds, with those sequences' targets in $\mathcal I_t$.
- **Fact, not theory:** at CE, seed 5, OH1-r3 arm 10 against arm 1, this changed the end loss by less than the run noise (1.4987 against 1.4971; σ_r ≈ 0.003). The setting matters for the derivation; its numerical effect was small there.

## E3. The clipped single-reading gain [exact under the stated model]
**Model.**
- One direction; true gain χ (BEST_STEP Theorem 12, DESIGN M3).
- Gaussian innovation ν with E[ν²] = P⁻ + ς², read once per step.
- The estimate is $\hat\chi=\max(0,1-\hat\varsigma^2/\nu^2)$, with no averaging over time.

**What sets the step.** The update is $\text{prior}+\hat\chi\nu$, so the step is set by the effective weight of the reading, $w=\mathbb E[\hat\chi\nu^2]/\mathbb E[\nu^2]$, not by $\mathbb E\hat\chi$.

**At true χ = 0** ($\nu^2=\varsigma^2Z$, $Z\sim\chi^2_1$):

| ς̂² | E[χ̂] | w |
|---|---|---|
| exact, from many degrees of freedom (E1, $|B|-1\to\infty$) | $P(Z>1)-\mathbb E[Z^{-1};Z>1]\approx0.151$ | $\mathbb E[(Z-1)_+]=P(\chi^2_3>1)-P(\chi^2_1>1)\approx0.484$ |
| two halves (1 degree of freedom, independent of ν) | $1-2/\pi\approx0.363$ | $2/\pi\approx0.637$ |

**Proof.**
- Exact ς̂²: $z f_{\chi^2_1}(z)=f_{\chi^2_3}(z)$, and the integrals are evaluated numerically.
- Two halves: with $a,b$ independent $N(0,1)$, $\hat\varsigma^2/\nu^2=C^2$ with $C$ standard Cauchy, so $\mathbb E(1-C^2)_+=\frac1\pi\int_{-1}^1\frac{1-c^2}{1+c^2}dc=1-\frac2\pi$. Also $\nu^2-\hat\varsigma^2=(a^2-b^2)\varsigma^2$ with $a^2-b^2=UV$, where $U,V$ are independent $N(0,2)$, so $\mathbb E(a^2-b^2)_+=\frac12\mathbb E|UV|=\frac2\pi$.
- Checked by 2e6-draw simulation (0.363/0.636 and 0.158/0.491 at 31 degrees of freedom).

**Meaning.** Where the true gain is 0, the clipped single-reading estimate makes the step follow the batch reading with weight about 0.48–0.64. This holds even with the exact noise variance, because the single ν² is the problem.
- **[open]** The bias after the code's time-averaging (`bso.pi1_update`, level-2 gain with a kurtosis rule) is not derived. The measured mean χ̂ along OH1-r3 was 0.44–0.49 (fact, 3 seeds, preliminary).

## E4. Ratios of sums [truncation: pooling over T steps or over the directions of a tensor]
- **Statement.** $\hat\chi=1-\sum\hat\varsigma^2/\sum\nu^2$ over T independent readings with constant moments has relative error of order $\sqrt{2/T}$ in the denominator. The clip bias at χ = 0 falls like $\sqrt{2/T}$, so a bias below 0.05 needs about $T\gtrsim130$ readings [truncation: constant moments over the window; first-order in $1/\sqrt T$].
- **Pooling across the directions of a tensor** (`gain=pool`) uses directions in place of time. It gives the energy-weighted mean gain $\sum P^-_q/\sum(P^-_q+\varsigma_q^2)$, exact as the gain of the summed reading [exact]. Used per direction, it over-gains the low-SNR directions [truncation: equal SNR within the tensor assumed].
- **[open]** An estimator with bias below a stated level at low χ, per direction or per kernel mode, with its averaging horizon as a parameter and a drift condition on $\sigma_k^2$. This is the task P3.

## E5. Past-batch gradients re-evaluated at the current weights [exact in sign of the dependence; size open]
- **Statement.** Theorem 11's unbiasedness is "for fixed targets", for a batch read at weights that do not depend on it. A batch $B_j$, $j\le k$, that training used is not such a batch at $\theta_k$, since $\theta_k$ depends on $B_j$'s targets.
- So the equal-weight mean of re-evaluated past-batch gradients is not an unbiased reading of $\nabla L(\theta_k)$. It is not the M1–M2 prior either: that prior is the gradient of $\bar L_{t-1}$, with the conditional-mean residual on all n points.
- **[open]** The size of the bias (the seen-against-fresh gap along the fitted directions).

## E6. The decrease against the number of independent readings [truncation: order-1 model, O4 scale, fixed weights]
- **Statement.** For a mean of K independent fresh batch readings at fixed weights, the reading variance is $\varsigma^2/K$ (E1).
- At the O4 scale, the order-1 decrease along the preconditioned direction is $C\cdot S/(S+N/K)=C/(1+r/K)$, with $r$ the noise-to-signal energy ratio of one batch in the step's metric [truncation: order 1; single direction scale; noise isotropic in that metric].
- **Consequence.** A finite reference set of $|D|$ sequences is the case $K=|D|/|B|$. A horizon defined against it scales with $|D|$. The horizon against the full-data limit is set by r.

## E7. A line or series model used outside its interval [exact]
- **Statement.** DESIGN O5: "On every $[0,\eta_1]$ with $\eta_1<\rho(u)$, $\phi_k\to\bar J(\theta+\eta u)-\bar J(\theta)$ uniformly". Beyond $\rho(u)$ the series diverges (BEST_STEP Theorem 3.3 under G′).
- So an order-k line model minimised on an interval that extends past $\rho(u)$, for example $[0,10^3]$ with no cap, is not an order-k approximation of the loss there.
- Outside the radius, the line objective is the real loss.

## E8. Corners or rays scaled inside a region that binds [open, interpretation]
- **Statement.** When several directions are each scaled to their line optimum inside a region and the region binds, their decreases compare how far each ray can go inside the region. They do not compare the operators that produced the rays.
- At the edge, the best step is fixed by BEST_STEP Theorem 8's multipliers on the active sources' gradients.
- **Fact, not theory:** A1 stage 3 (P2), CE θ_150. Corners b, c and d were on the edge of the root-test estimate, and the operator effect there was 0.0011 against 0.0636 for information (1 seed, preliminary).

## E9. CG on a right-hand side outside range(G) [exact; finding from the code trace, 2026-11-29]
- **Statement.** DESIGN O1: "$\bar g\in\mathrm{range}(\Psi^\top)=\mathrm{range}(G)$". O2: every exact form of $G^+$ acts on the range. A first moment built from gradients at earlier weights, such as SOAP's m, need not lie in range(G(θ)): G's null directions move with θ.
- **Consequence.** CG on $Gu=-m$ (singular G, m with a null-space part) does not converge. The null-space component of the residual stays, and the iterates' null components can grow through rounding. So "CG on m" is not $-G^+m$.
- **The theory's object** is $-G^+P_{\mathrm{range}}m$: project m onto range(G), or remove the known exact null directions, before the solve. Apply the same check to any right-hand side not computed at θ.
- **Code-trace finding** (`$SCRATCH/hn_logs/held/theory_admin3/codetrace_P1_P4_P5_P6.md`, a sub-auditor's measurement on the saved tensors; spot-check pending):
  - g_D and corner d are orthogonal to the network's exact null directions (the attention q/k and v/o symmetries, and the LayerNorm scale) to 1e-14;
  - m is not: a 2e-2 component;
  - corner c's CG iterate is 0.13 along them, 0.33 of it along the LayerNorm direction.
  - This accounts for corner c's residual growing from 1.05 to 3.41 (F20).
