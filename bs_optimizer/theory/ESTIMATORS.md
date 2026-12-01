# Estimators of the theory's quantities, checked against their definitions

Theory admin, 2026-11-29. This file was written after the OH1-r3 miss, so that every estimator in the code can be checked against its theory definition (rubric R-H1, ce0d9be).

**Sources:**
- `$SCRATCH/hn_logs/held/theory_admin3/` (`gate_oh1_v3.md`, `oh1r3_miss.md`, `P2_after_run.md`, `oh1_v3_noise.md`), and the gate notes `../active/gates/notes/{OH1r3,P1,P3,P4,P5}_theory.md`.

**Conventions:**
- Notation as BEST_STEP §2 and `DESIGN.md`.
- Marks: **[exact]**, **[truncation: what, parameter]**, **[open]**.
- **[model: what]** (added by theory admin t6, 2026-11-29): a statement that holds only under an assumed law or noise model. It is an illustration, not a theory result (BEST_STEP §1 line 23); a design that relies on it raises an `OWNER QUESTION:` (R-H0p).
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

## E3. The clipped single-reading gain: a Gaussian illustration [model: Gaussian innovation; not a theory result]
**Status (theory admin t6, 2026-11-29; `$SCRATCH/hn_logs/held/theory_admin6/RULINGS.md` Part D items 1–4).** BEST_STEP §1 (line 23): "No distributional form (no Gaussian) is assumed." Every number in this section holds only under the Gaussian model below. It illustrates how the clip and a single ν² bias the gain. It is not a theory result, and it is not a bound for other laws. A design that uses these numbers as constants is an `OWNER QUESTION:` under R-H0p (owner, 2026-11-29: the rulings bind the theory; a design choice that uses an excluded model goes to the owner).
**Model.**
- One direction; true gain χ of DESIGN M3's scalar reading. This is a weight-basis truncation. It is not BEST_STEP Theorem 12's per-kernel-mode χ_k (DESIGN.md line 3). Theorem 12's affine form is the degree-1 (m = 1) truncation of Theorem 13's series, and it is exact only under Theorem 12's hypothesis (squared error; for cross-entropy the per-mode form is not proved, BEST_STEP §8 line 189).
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

**Meaning (under the Gaussian model only; label by t6).** Where the true gain is 0, the clipped single-reading estimate makes the step follow the batch reading with weight about 0.48–0.64. This holds even with the exact noise variance, because the single ν² is the problem. [model: these sizes are for the Gaussian model above; for a general law the sign of the effect holds, since $(1-\hat\varsigma^2/\nu^2)_+\ge0$ with positive probability of being $>0$, and the sizes do not carry over; see `MEMORY_GAIN.md` Theorem 1 for the distribution-free values (e.g. 0.34 for a sparse law).]
- **[open]** The bias after the code's time-averaging (`bso.pi1_update`, level-2 gain with a kurtosis rule) is not derived. The measured mean χ̂ along OH1-r3 was 0.44–0.49 (fact, 3 seeds, preliminary).

## E4. Ratios of sums [truncation: pooling over T steps or over the directions of a tensor]
- **Statement.** $\hat\chi=1-\sum\hat\varsigma^2/\sum\nu^2$ over T independent readings with constant moments has relative error of order $\sqrt{(\kappa-1)/T}$ in the denominator, with $\kappa=\mathbb E\nu^4/(\mathbb E\nu^2)^2$ the kurtosis of the reading (a moment, measurable from the readings; no distributional form). The clip bias at χ = 0 falls like the same factor [truncation: constant moments over the window; first-order in $1/\sqrt T$]. **The earlier $\sqrt{2/T}$ and "$T\gtrsim130$ for a bias below 0.05" are the Gaussian case $\kappa=3$** (corrected by theory admin t6, 2026-11-29; RULINGS Part D item 5): a design that takes them as its horizon is an `OWNER QUESTION:`; otherwise κ is measured.
- **Pooling across the directions of a tensor** (`gain=pool`) uses directions in place of time. It gives the energy-weighted mean gain $\sum P^-_q/\sum(P^-_q+\varsigma_q^2)$, exact as the gain of the summed reading [exact]. (Label, t6: in the affine (degree-1) form; that form is the m = 1 truncation of BEST_STEP Theorem 13 unless Theorem 12's hypothesis holds.) Used per direction, it over-gains the low-SNR directions [truncation: equal SNR within the tensor assumed].
- **[open]** An estimator with bias below a stated level at low χ, per direction or per kernel mode, with its averaging horizon as a parameter and a drift condition on $\sigma_k^2$. This is the task P3.

## E5. Past-batch gradients re-evaluated at the current weights [exact in sign of the dependence; size open]
- **Statement.** Theorem 11's unbiasedness is "for fixed targets", for a batch read at weights that do not depend on it. A batch $B_j$, $j\le k$, that training used is not such a batch at $\theta_k$, since $\theta_k$ depends on $B_j$'s targets.
- So the equal-weight mean of re-evaluated past-batch gradients is not an unbiased reading of $\nabla L(\theta_k)$. It is not the M1–M2 prior either: that prior is the gradient of $\bar L_{t-1}$, with the conditional-mean residual on all n points.
- **[open]** The size of the bias (the seen-against-fresh gap along the fitted directions).
  - Scope note (theory_admin:tm, 2026-11-30, from `../active/gates/notes/P7_theory.md` SCORED: p7_item3_shape, p7_item3_r): a first measurement of the seen-against-fresh gap, as one-step decreases at CE θ_500 for K = 8–32 seen batches: about 0.4–0.5 of E6's fresh-law curve at r ≈ 12 [truncation: E6], at θ_500 only; measured directly, seen I_32 ÷ fresh full-data corner b = 0.39 (θ_500) and 0.72 (θ_150) (1 seed, CE, preliminary). The size stays [open] as a statement.

## E6. The decrease against the number of independent readings [truncation: order-1 model, O4 scale, fixed weights]
- **Statement.** For a mean of K independent fresh batch readings at fixed weights, the reading variance is $\varsigma^2/K$ (E1).
- At the O4 scale, the order-1 decrease along the preconditioned direction is $C\cdot S/(S+N/K)=C/(1+r/K)$, with $r$ the noise-to-signal energy ratio of one batch in the step's metric [truncation: order 1; single direction scale; noise isotropic in that metric]. (Label, t6, 2026-11-29: the isotropy is [assumed; checkable on data, pending]: the owner notes it can be checked on the data, and the knowledge admin is looking for a measurement.)
- **What the isotropy is used for, and what saved data says** (theory_admin:tm5, expert fork theory2, 2026-12-01).
  - [truncation: order 1, oracle O4 scale with the true ḡ, P̃ fixed (predictable), ratio of expectations in place of the expectation of the ratio] With u = −P̃(ḡ + ξ̄_K), E ξ̄_K = 0, Cov ξ̄_K = Σ/K: E(ḡ·u)² = (ḡᵀP̃ḡ)² + ḡᵀP̃ΣP̃ḡ/K and E uᵀGu = ḡᵀP̃GP̃ḡ + tr(P̃GP̃Σ)/K. So the decrease is C(1 + s/K)/(1 + r/K), with C = (ḡᵀP̃ḡ)²/(2ḡᵀP̃GP̃ḡ), r = tr(WΣ)/(ḡᵀWḡ) for W = P̃GP̃, and s = ḡᵀP̃ΣP̃ḡ/(ḡᵀP̃ḡ)². E6's C/(1 + r/K) is the case s ≪ r. The isotropy is what makes s small: the noise's projection on the one signal direction is a small share of its trace. r itself needs no isotropy; it is a W-weighted ratio.
  - [fact, plug-in estimates, seed 5 (CE also seed 6), preliminary] A single noise share of the innovation for all directions (Σ ∝ S, S = P + Σ, so that tr(WΣ)/tr(WS) is the same for every W) is contradicted by saved data. This is a different hypothesis from E6's isotropy above (s ≪ r): R_W compares the reading noise with the innovation (prior error + noise), while E6's r compares it with the signal ḡḡᵀ, so these data do not decide s against r (§9 check fork, 2026-12-01: label corrected from "noise-to-signal ratio"):
    - MSE, MSEgap arm B states k = 60, 100, 300 (`$SCRATCH/hn_logs/held/masters/theory5/gaincheck/`, RESULT.md md5 e0406457…, gaincheck_out.txt md5 1e167545…; one-step readings, diagonal in SOAP's basis, λ̂ for G): R_W = 1 − g_W with W = G̃⁺ is 0.341 / 0.431 / 0.775, against R_I = 1 − g_I = 0.173 / 0.144 / 0.611. Per tensor, one-step g_I runs from −0.14 to 0.94 (gaincheck_out.txt; §9 check fork: was 0.93).
    - CE, OH1 v4 arm 1 (ppool) seeds 5 and 6, k > 300 (`$SCRATCH/hn_logs/bso_OH1_v4_ce/ce_s{5,6}_a1.json`, md5 9827064c… / 63248db7…; the per-tensor windowed sums Snu_bar, Ssig_bar): 1 − Ssig_bar/Snu_bar per tensor is 0.05–0.26 (s5) and 0.06–0.29 (s6), so the ratio (1 − g)/g varies about 2.5–20 across tensors (W = I by tensor block). [§9 check fork, 2026-12-01: per-tensor medians over k > 300, read from the json's steps_log gain lists (fields 4, 5 taken as Snu_bar, Ssig_bar; they reproduce the logged g at field 8), give 0.055–0.252 (s5) and 0.054–0.268 (s6), ratio about 3–18; the sibling's aggregation is not recorded, so its 2-digit ends are not reproduced. (1 − g)/g here is tr Σ/tr P per tensor, noise against prior error, not E6's r.]
  - So E6's scalar r is a W-weighted quantity, to be measured with the step's own W, and s against r is unmeasured [open]. Not in the saved data: any CE per-direction λ-weighted reading, G itself in place of λ̂, ḡ for s. The test request is PERFLOP O2-a.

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
- **The order-1 stand-in's object** is $-G^+P_{\mathrm{range}}m$ [truncation: order 1, kernel at the current θ, R dropped; DESIGN O1: "a stand-in, not the best step"]: project m onto range(G), or remove the known exact null directions, before the solve. (Corrected by theory admin t6, 2026-11-29, RULINGS Part D item 6: the earlier "the theory's object" conflicted with BEST_STEP §0 line 9 "no frozen kernel; nothing is truncated" and §1 line 22 "the kernel is the one at the end of the step". The theory's own null-space rule is BEST_STEP Theorem 6.1, with the end-of-step kernel $K(\theta')$.) Apply the same check to any right-hand side not computed at θ.
- **Code-trace finding** (`$SCRATCH/hn_logs/held/theory_admin3/codetrace_P1_P4_P5_P6.md`, a sub-auditor's measurement on the saved tensors; spot-check pending; spot-checked 2026-12-01, see the next bullet: reproduced qualitatively, its numbers not to 2 digits):
  - g_D and corner d are orthogonal to the network's exact null directions (the attention q/k and v/o symmetries, and the LayerNorm scale) to 1e-14;
  - m is not: a 2e-2 component;
  - corner c's CG iterate is 0.13 along them, 0.33 of it along the LayerNorm direction.
  - This accounts for corner c's residual growing from 1.05 to 3.41 (F20).
- **Spot-check** (theory_admin:tm5, expert fork theory2, 2026-12-01) [fact: 1 seed, CE, one state θ_150, preliminary]. Script `$SCRATCH/hn_logs/held/admins/theory5/E9_spotcheck/e9_spotcheck.py` (md5 3abc803d2ff69b0819e7d8f63b4ddc9e), output `e9_spotcheck_output.txt` (md5 a1bc5c5ff38b34df78bf90c6e1cbbbd4); CPU, float64. Inputs: `bso_A1s1a_pilot/tensors/theta_150.pt` (9fd7c960…), F20's `bso_A1s3_r1/s150/tensors/` m (e7cdf71f…), g_D (5ce01f4c…), corner_c (afc8b1f3…), corner_d (fc4ac1ed…). The projector is the INSTALLED one, `bench/a1late.py` L323–L393 (`lin_proj`, `_sylv`, `make_project`, extracted verbatim by ast; a1late.py md5 479e1284…); `bench/d1_scale.py` L169–L233 is a copy with a `scale_term` switch, `bench/p7i2.py` L51, L245, L308 imports it.
  - Reproduced in kind: g_D and corner d lie in range(G) to rounding (q/k and v/o gauge residuals ≤ 1.3e-12 relative, cosine with the LayerNorm radial direction ≤ 1.3e-8, the projector removes ≤ 1.4e-8 of the norm); m does not (the projector removes 0.082 of ‖m‖; gauge residuals 0.22–0.35; LayerNorm cosine −0.021); corner c is mostly null-space (0.85 of its norm removed; LayerNorm cosine 0.22).
  - Not reproduced to 2 digits: the sub-auditor's "2e-2", "0.13" and "0.33" use normalisations its note does not record (its `held/P2/nullchk.py` computes only the LayerNorm and linear parts). Read the finding as: m carries a null-space part of about 8% of its norm at CE θ_150.
  - The removed parts are null directions of the outputs: output change per unit step along them 2.6e-9 (g_D) and 2.8e-5 (m), against 0.11 along m's kept part. The LayerNorm radial direction is null only up to LayerNorm's ε = 1e-6 (yardstick_seq.py), not exactly.
  - The installed `project` is 6 rounds of alternating projections [truncation: 6 rounds]; a second application removes a further 2.7e-3 of ‖P m‖, so it is idempotent to 3e-3, not to rounding.
  - Scope [exact, by inspection]: `lin_proj` also removes the mean of `hb` and of `head` over outputs (a logit shift). These are null directions of G for cross-entropy only (softmax is shift-invariant), not for squared error. Every installed caller is CE-only (a1late.py L52; p7i2.py YLOSS=ce; d1_scale.py L69–L70). An MSE use must drop those two terms first.
  - Not re-checked here: the residual growth 1.05 → 3.41 attributed above (F20).

## E10. The cap is the edge of R: part of the target, not a design option [exact; BEST_STEP §0, §4, Theorems 1, 5, 8, 10; DESIGN O5]
Merged by theory admin instance 5 from `inbox/merged/2026-11-29_1700_theory-admin5_cap-is-the-edge-of-R.md` (owner's rulings on P1, 2026-11-29).

Owner, 2026-11-29: "The presence of a cap is a function of the analytic radius of the network."

**Statement.**
1. **The target has exactly one cap, the edge of R.** BEST_STEP §4 defines the best step as the lowest-loss step in R ($J^*=\inf_{d\in R}J(\theta+d)$), and §0: "The only cap is the edge of $R$." Theorem 5 gives it with the integral over $\mathcal D\subseteq R$; "the edge enters only through $\mathcal D$". So whether a step is capped is not a choice: a reference step, or a design that approximates it, stays in R by definition.
2. **Whether the cap binds is computed, not tested.** Along a direction u the edge is at $\eta=\rho(u)$, the radius of $\eta\mapsto\hat Y(\theta+\eta u)$ (BEST_STEP Theorems 1, 3; on the bench model $1/\hat m$, `H1_removable_sources.md`). The cap binds exactly when the minimiser along u of the objective being used lies at or beyond $\rho(u)$; then the step is the minimiser on $[0,\rho(u))$, and at the edge BEST_STEP Theorem 8's multipliers apply (for the full-space best step, under (S); for a minimiser along a fixed u the edge condition is the one-sided one-dimensional condition at $\eta=\rho(u)$). Both quantities are computable at the state: the minimiser (e.g. O4's $\eta^*$, or O5's order-k line minimiser) and an estimate of $\rho(u)$ with its error (charter §2, R-H2a).
3. **Outside R, a truncated series is not the loss.** DESIGN O5: on $[0,\eta_1]$ with $\eta_1<\rho(u)$, $\phi_k\to\bar J(\theta+\eta u)-\bar J(\theta)$; beyond $\rho(u)$ the series diverges (BEST_STEP Theorem 3.3 under G′), and $\phi_k$ there is a polynomial with no relation to the loss (ESTIMATORS E7). O4's $\eta^*$ minimises $\Phi_1$ with R dropped [truncation]; it is the order-1 scale of the loss along u only when $\eta^*<\rho(u)$.
4. **So an arm that removes the cap does not test whether a cap is needed.** If it steps by a series model beyond $\rho(u)$, its outcome reflects a polynomial outside its range (3). If it steps by the real loss beyond $\rho(u)$, it measures a stand-in outside Theorem 5's target; that is a fact about that stand-in (and no theorem says such a step must raise the loss, ACCOUNTS (3)), not about the cap. Neither outcome decides "cap or no cap".

5. **A step inside R cannot diverge; every divergence is classified** (owner, 2026-11-29: "A function should never diverge if it doesn't need a cap. If an analytic function diverges, that's a problem with the theory."; ruling on the classes, 2026-11-29: "Yes, if it diverges inside the radius of convergence, it's a software bug.")
   - [exact] For $d\in R$ the outputs on the whole segment are the convergent series and equal $\hat Y(\theta+\tau d)$ (BEST_STEP Theorem 1, definition of R), so they and the loss after the step are finite, and $\Phi_k\to$ the loss there (DESIGN §1, O5). On real weights the bench network has no real singularity at all (`H1_removable_sources.md` §3.2, "No real zeros": $h_u\ge\epsilon$, $\cosh z\ge1$, $\sigma>0$), so a non-finite loss after a finite real step can come only from the arithmetic (overflow of exp or of $1/\hat\lambda$, a non-finite scale), not from the function.
   - **Classification, for every observed divergence (non-finite loss) or rise of the loss** (rewritten by theory admin t6 on the owner's ruling of 2026-11-29; it replaces the earlier classes (i), (ii-a), (ii-b), (ii-c)):
     - **(i) the step left R, or may have:** its scale along u reached or exceeded $\rho(u)$, or R is known only by an estimate without an error bound at that step (for example the root test at an edge point, ACCOUNTS (7)). Then the verdict is "left R or unclassified", never "inside". Cause: an estimator (an uncapped or wrong scale, a pseudo-inverse of a noisy $\hat\lambda$) or the R estimate (a cap that overstated $\rho(u)$). Not a theory fault.
     - **(ii) a non-finite loss from a step known to be inside R:** a software or arithmetic bug (overflow, a non-finite scale, a code fault), by the [exact] part above. It is found and fixed before that code's results are used. It is not a contradiction with the theory.
     - **(iii) the loss rising over many steps with every step inside R:** a fault of the design's steps (a stand-in objective, direction or batch information chose steps that raise the loss; BEST_STEP Theorem 10 gives only the lowest *expected* objective for the step that minimises $\bar J$ on R, not a decrease of the realised loss). It is a finding to explain, about the design, not about the theory: the theory says nothing about more than one step (BEST_STEP §8 line 191). A rise of the batch loss at one step inside R, for a step minimising $\phi_k$ on $[0,\text{cap}]$, implies a truncation gap $\Delta L_B-\phi_k(\eta)\ge\Delta L_B>0$, since $\phi_k(\eta)\le\phi_k(0)=0$ (corrected by t6 after t7's check: the gap is at least the rise, not equal to it).
   - **R-H7 under these classes:** (ii) stops the use of that code's results until the bug is fixed; (iii) is a result that disagrees with a prediction when one was made, and is explained before building on it (R-H7, "explain before building"); (i) is reported with its cause. No class is "a contradiction with the theory".
   - A run's logs can separate (i) from (ii) only if they record, per step, the scale and an estimate of $\rho(u)$ with its error (or a check that the step was inside). Contracts that can diverge log both. The same record separates (i) from (iii).

**What remains open and measurable (the right questions).**
- How often, and by how much, the cap binds along an optimizer's steps (the frequency with which the order-k minimiser exceeds $\rho(u)$), on each loss.
- The precision of the estimate of $\rho(u)$ that the step needs: where the cap binds, the step's scale is the estimate, so the estimate's error is the step's error along u (R-H2a; ACCOUNTS (7) for the root test's measured 24→32 spread at edge points).
- The cost of computing the cap to that precision.

**For contracts (R-H0a).** A task whose options include "no cap", or whose rule decides on a cap by leaving R, is answered by items 1–4: the theory admin marks it ANSWERED for that part and the part is removed. Quantities computed with R dropped (for example an uncapped O4 readout used as a model quantity) are labelled "[truncation: R dropped]" and are read as properties of the model, not as loss decreases, wherever $\eta^*\ge\rho(u)$.

**Proof.** Items 1–2: BEST_STEP §4 definition, §0, Theorem 5 (item 3, "The edge enters only through $\mathcal D$"), Theorem 8. Item 3: DESIGN O5 and BEST_STEP Theorem 3.3, as in ESTIMATORS E7. Item 4 follows from 1–3. Item 5: Theorem 1, BEST_STEP Theorem 10, H1 §3.2; the classes (i)–(iii) are the owner's ruling of 2026-11-29 on that basis. ∎

**Audit record.** Every admin, this instance included, passed P1 revs 3–8 at R-H0a with the options "no cap is enough / keep a cap" decided by an uncapped arm. That frame is answered by items 1–4 (R-H0a should have been ANSWERED for it). A calibration case for every role that should have caught it (charter §9, "Learn from every failure") is for the main agent to file.


## E11. The excess of a direction at O4's scale, and the bias from an inexact reference solve [exact for Φ₁ on ℝ^P, Ω = 0 (and for the L2 variant); truncation: order 1, R dropped]
Merged by theory_admin:tm, 2026-11-30.
- **Source:** `inbox/merged/2026-11-30_1333_theory-admin-tm_scaled-excess-identity.md` (md5 9cf46e0ab92435033ef04787f6429128). Written for P7 rev 4.
- **Check:** by a separate tm fork, CONFIRMED (`../active/gates/notes/P7_theory.md`, IDENTITY CHECK), after its text fix on G and (H3).
- **Numerical check:** `$SCRATCH/hn_logs/held/admins/theory/identity_check/` (check_identity.py md5 df2bee2c…).

**Setting** (DESIGN §3, O1–O4).
- G is any symmetric positive semi-definite matrix: for squared error G = ΨᵀΨ/n; for cross-entropy G = ΨᵀH_ℓΨ/n (the loss to order 2 in the output change [truncation], DESIGN §3).
- Φ₁(x) = ḡ·x + ½xᵀGx, the order-1 objective written as its change from x = 0.
- d = d_GN = −G⁺ḡ, and cos_G(u, d) = uᵀGd/√(uᵀGu·dᵀGd).

**Hypotheses.**
- (H1) ḡ ∈ range(G). Otherwise Φ₁ has no minimum (E9).
- (H2) ḡ ≠ 0.
- (H3) uᵀGu > 0, O4's hypothesis. For cross-entropy Ψu ≠ 0 does not imply it.

**Statement.** With O4's scale η* = −ḡ·u/(uᵀGu):
1. Φ₁(η*u) − Φ₁(d) = ½dᵀGd·(1 − cos²_G(u, d)).
2. −Φ₁(d) = ½dᵀGd, so ê := [Φ₁(η*u) − Φ₁(d)]/(−Φ₁(d)) = 1 − cos²_G(u, d) ∈ [0, 1]. The scaled step keeps the fraction cos²_G of the order-1 decrease, whatever u's length.
3. With e := ‖u − d‖²_G/‖d‖²_G (the unscaled error), ê ≤ e, with equality iff η* = 1.
4. **Inexact reference.** If u₀ has −Φ₁(u₀) > 0 and δ₀ := Φ₁(u₀) − Φ₁(d) ≥ 0, then ê_c := [Φ₁(η*u) − Φ₁(u₀)]/(−Φ₁(u₀)) satisfies ê − ê_c = δ₀(1 − ê)/(D − δ₀) ≥ 0, with D = −Φ₁(d).
   - An inexact reference solve makes the computed ratio too small, i.e. it errs toward accepting the direction.

**L2 variant.** Put G_λ = G + λI and ḡ_λ = ḡ + λθ. The same statements hold with G and ḡ replaced by G_λ and ḡ_λ, η* in O4's L2 form, and (H1) not needed.

**Proof.**
- O3 under (H1): Φ₁(x) − Φ₁(d) = ½‖x − d‖²_G, since Gd = −ḡ.
- Minimise over η: η* = uᵀGd/uᵀGu = −ḡ·u/uᵀGu, unique by (H3). The minimum is ½(dᵀGd − (uᵀGd)²/uᵀGu), which is item 1.
- −Φ₁(d) = dᵀGd − ½dᵀGd, which is item 2.
- Item 3: η* minimises over η, and η = 1 is admissible.
- Item 4:
  - ê_c − ê = δ₀(A − D)/(D(D − δ₀)), with A = Φ₁(η*u) − Φ₁(d);
  - A − D = Φ₁(η*u) ≤ Φ₁(0) = 0;
  - δ₀ ≥ 0 by O3. ∎

**What it is not.**
- It is not the best step's excess. R is dropped and the order is 1. The best step minimises the summed series inside R, with "the kernel … at the end of the step" (BEST_STEP L21–22, §4).
- It is not the excess of a capped step. At a capped η the excess is ½‖ηu − d‖²_G, which is at least item 1's value.
- It is not the realised loss.

**For a lagged-kernel stand-in** (CHARTER line 393): with u = u_L = −G_{k−L}⁺ḡ "[stand-in: kernel lag L]" and G = G_k, ê(L) = 1 − cos²_{G_k}(u_L, d).
- (H1) must hold for G_k on the product set, for the ḡ used. Removing the known symmetry null directions (E9) secures it only if G has no other null directions that ḡ reaches.


## E12. The error of a one-step measurement, and when a comparison is decided [exact where marked; convention where marked; truncation where marked]
Merged by theory_admin:tm5 (fork), 2026-11-30.
- **Source:** MEASERR rev 1.1, `../active/inbox/2026-11-30_1733_active-admin_MEASERR-one-step-error-rev1.1.md` (md5 2231d8437be93ac665a0ded0e7f75eba) and its theory extract (md5 d4465e774578af573d9658a45e1bff04); tm4's rev 1 audit `../active/gates/notes/MEASERR_theory.md`.
- **Verifier:** `inbox/merged/2026-11-30_1733_MEASERR_tent_check.py` (md5 b5e6e706dfc2cc79fb52cd6892cf537d; tm4's tent.py): concave tent violations 0 of 200000; s_A clause under-reads the band max in 99227 of 200000 (dropped); output `$SCRATCH/hn_logs/held/admins/theory5/MEASERR_check/tent_check_output.txt` (md5 2d95e8be88a06e7af1b44c0061767ea0).
- **Independent check (tm5):** `$SCRATCH/hn_logs/held/admins/theory5/MEASERR_check/e12_check.py` (md5 c188bdf6d63b091f436770f767ee9994; output md5 e0e40de0dfcd6f88e2db579332722f47) and `e12_check_b2.py` (md5 41535e5c6a53e5ffb11e276f6869c357; output md5 e62afc293a64ee885eb68053b9e3838f): (b) on finite populations with a dominant interaction, non-Gaussian, 4e5 draws: Var(z̄) 1.4354e-1 vs identity 1.4331e-1 (B=4, |F|=10), E[two-term] 1.5821e-1 vs identity + σ_e²/(B|F|) 1.5811e-1, with MS_e correction 1.4342e-1; (c) the general-spacing five-point bound: 0 violations in 20000 random concave, convex and monotone functions on clipped bands; a non-concave interior bump breaks it (five-point 7e-6 vs true max 1).
- **Corrections by tm5 to the source text** (C1–C4 below are in the statement; none changes a decision of rev 1.1 except where a citing contract used the unstated reading): C1 (b) holds with no model: the four-term form is the Hoeffding/ANOVA decomposition of any z_is with batches and sequences drawn iid and independently; C2 (c) each of the five points, and each tent combination, is its own per-unit contrast over F with its own SE (a); Z(b)'s SE is not reused; C3 (c) the clipped-spacing weights written out, with the point where they break down; also the five-point "below" bound is exact for convex as well as concave or monotone shapes, and for no other shape; C4 (e) "3 dof: about ×1.7 at the 90% level" is not reproduced: under a normal-units convention t₀.₉₅,ν/z₀.₉₅ = 1.78 (ν = 2), 1.43 (ν = 3), 1.15 (ν = 7); t₀.₉₇₅,ν/z₀.₉₇₅ = 2.20, 1.62, 1.21; P(|t_ν| > 2) = 0.184, 0.139, 0.086 (scipy, in e12_check output).

**Setting.** One step at a fixed state θ (BEST_STEP §8 L191: nothing here is about more than one step or the final loss). F is a scoring set of sequences, iid draws from the data distribution [truncation: n → ∞, as E1's c_B label; with a finite pool drawn without replacement every variance below is an over-estimate by the factor of E1]; F is drawn independently of everything selected or estimated (directions, η̂, batches). ΔL_F, the one-step decrease on F, is a stand-in for the full-data decrease (BEST_STEP Thm 10.4's setting). "SE" is the sample sd of the per-unit values over √(number of units), with units the independently sampled objects.

**(a) Paired contrasts [exact].**
1. A ratio R = N̄/D̄n of means over F is compared with c by the contrast Z_i = N_i − c·Dn_i: if D̄n > 0, Z̄ > 0 ⟺ R > c. If D̄n ≤ 0 the contrast does not decide R (sign flip); see (d).
2. A ratio of two readings X/Y vs c: V = X − c·Y, same rule with Ȳ > 0.
3. Two quantities measured on the same units u: form V_u = c₁,u − k·c₂,u per unit; SE = sd_u(V)/√n_u, n_u − 1 dof. Var(c̄₁ − k c̄₂) = (Var₁ + k²Var₂ − 2k Cov₁₂)/n_u, so √(SE₁² + k²SE₂²) is wrong unless Cov₁₂ = 0.
4. SE² is unbiased for Var(Z̄) for iid units. The delta-method SE of the ratio R is a readout only, never a decision term.
*Proof.* (1) Z̄ = D̄n(R − c). (3) variance of a difference. (4) unbiased sample variance of iid values. ∎

**(b) Crossed designs [exact, moment identity, no law].** B batches (arms) drawn iid, each scored on the same |F| sequences drawn iid and independently of the batches; z_is the per-sequence value for batch i. Write μ = 𝔼z, a_i = 𝔼[z|i] − μ, b_s = 𝔼[z|s] − μ, e_is = z_is − μ − a_i − b_s; these are uncorrelated (independence of the draws), with variances σ_a², σ_b², σ_e². Then
- Var(z̄) = σ_a²/B + σ_b²/|F| + σ_e²/(B|F|);
- 𝔼[Var_i(batch means)] = σ_a² + σ_e²/|F|, 𝔼[Var_s(sequence means)] = σ_b² + σ_e²/B (sample variances, divisors B − 1 and |F| − 1);
- so the two-term SE² = Var_i(batch means)/B + Var_s(sequence means)/|F| has expectation Var(z̄) + σ_e²/(B|F|): conservative by exactly σ_e²/(B|F|) ≥ 0; with MS_e = Σ(residual)²/((B − 1)(|F| − 1)) of the two-way table, 𝔼MS_e = σ_e² and SE² − MS_e/(B|F|) is unbiased.
*Proof.* z̄ = μ + ā + b̄ + ē; batch mean i = μ + a_i + b̄ + ē_i·, in which b̄ is common and cancels in the sample variance; likewise for sequences; the two-way residual mean square is unbiased for σ_e² because e is uncorrelated across cells and orthogonal to both margins. ∎ (C1: no additive model is assumed; the decomposition is exact.)

**(c) Estimated step sizes: the band rule [inequalities exact under the stated shape; the band itself a convention].** η̂ is estimated on a set independent of F, with SE_η. Band a = η̂ − 2SE_η, b = η̂, c = η̂ + 2SE_η (whether the band covers the true η is the convention of (e), not a theorem). Z(·) below is the F-mean contrast as a function of the step size.
1. **Two separate limits.** (i) η̂'s own first-order SE (delta method for a ratio) has a neglected relative bias and variance of second order in r = SE_η/|η̂| [truncation: second order in r]; it is used only where r ≤ r_max = √p, with p the citing contract's relative precision on η (p = 0.1 gives 0.32). r_max is a contract parameter, not a fixed number. (ii) Propagating SE_η through N: N(η̂) = N(η) + N'δ + ½N''δ² + …, first-order valid only where SE_η ≪ 2|N'/N''|. It breaks down at N' = 0, i.e. at the line optimum, which is where an O4/O5 scale sits; so no decision uses propagated SE; the band rule always applies.
2. **Above** (Z clears +2 SE on the whole band): count "above" only if Z(a), Z(b), Z(c) each clear +2 SE. [exact if Z is concave or monotone on the band: its minimum is at an endpoint; not exact for a convex Z with an interior minimum]
3. **Below** (Z clears −2 SE on the whole band): count "below" only if Z(a), Z(b), Z(c), T_R and T_L each clear −2 SE, where with h_L = b − a, h_R = c − b,
   T_R = Z(b) + (Z(b) − Z(a))·h_R/h_L, T_L = Z(b) + (Z(b) − Z(c))·h_L/h_R
   (symmetric band: 2Z(b) − Z(a), 2Z(b) − Z(c)). [exact if Z is concave, convex or monotone on the band]
   *Proof.* Concave Z: on [b, c] the secant through (a, Z(a)), (b, Z(b)) extended lies above Z, so Z ≤ max(Z(b), T_R) there; symmetrically on [a, b]. Convex or monotone Z: the maximum is at an endpoint. ∎ For any other shape (an interior bump) the bound can fail (check above): [open].
   - C2: each of the five quantities is a per-unit contrast over F with its own SE ((a) item 3). Var(T_R) involves Var Z(b), Var Z(a) and their covariance; at h_R = h_L and correlation ρ between Z(a) and Z(b) its SE is √(5 − 4ρ) × SE(Z(b)) for equal variances (1.18 at ρ = 0.9).
   - C3, clipped spacing at the cap (c → c′ = min(c, cap)): use h_R = c′ − b. As h_R → 0, T_L's weight h_L/h_R and its SE grow without bound: the rule becomes indeterminate, as it should. If b itself is clipped, see 4.
   - The bound is loose (median excess over the true band maximum 2.3–4.5 in the checks' units), so "below" is often indeterminate; that is the cost of not assuming more about Z.
4. **Cap kink.** With the applied scale min(η, cap), Z is not differentiable at the cap and the shape hypotheses of 2–3 need not hold across it. A band straddling the cap is indeterminate unless both sides are scored on the real loss. Points at the cap are cap-set steps and, with the cap an estimate of ρ(u), "left R or unclassified" (E10 item 5; CHARTER appendix, 0.999 guard).
5. **Second-order bias.** 𝔼N(η̂) − N(η) = N'b_η + ½N''Var(η̂) + … [truncation: second order], b_η the bias of η̂ (itself O(r²)); the ½N''SE_η² term has the sign of N''. It is printed; it is not a decision term.

**(d) Order of tests [definition].** First resolvability: D̄n > 0, D̄n ≥ 2 SE(Dn), and D̄n ≥ a floor (a contract parameter; default about 1e-4 nat, knowledge/soap/FACTS.md KG1: "differences below about 1e-4 nats" are not resolved by one draw of D or F). A resolved negative D̄n is its own reported outcome. Then the side test. Anything else is "indeterminate", a stated outcome of every branch. A statistic that is a minimum or maximum over units (e.g. a guard on every one of 64 batches) is decided as a count of units, exactly, or is outside E12.

**(e) What "2 SE" is [convention].** A per-state, per-comparison convention; no family-wise claim. With few independent units the SE is itself uncertain; a contract states the factor it uses, labelled as a convention under a normal-units reading (C4 values above). No probability is claimed from it (BEST_STEP L23: no distributional form); if a decision depends on calling it a probability, that is an OWNER QUESTION.

**Scope.** One step, fixed state, a scoring set independent of the selection. End-loss SEs over seeds (e.g. F1c paired, 2 dof) are outside E12 (L191). E12 does not replace a derivation of η's or N's shape: the shape hypothesis of (c) 2–3 is the citing contract's to state and support.
