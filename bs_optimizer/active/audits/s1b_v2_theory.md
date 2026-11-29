# Theory audit: A1 stage 1b v2 (H1 v2 delta; contract v2 with its predictions), 2026-11-28

Auditor: theory admin (calibrated this session: CAL17, CAL18, CAL21, CAL22, CAL23, 5/5, `audit_calibration/results/results_theory_CAL17-25.md`). Read-only. Nothing run, nothing committed.

Items (md5 verified on Perlmutter):
- (a) `theory/inbox/2026-11-28_2345_worker_A1-1b-H1-removable-sources-v2.md`, md5 81e0fbfe6fd667464dee345c37e33f13, audited as a delta against `active/audits/s1b_H1_theory.md` (v1 audit, F0-F4).
- (b) `active/inbox/2026-11-28_2400_worker_A1-stage1b-contract-v2.md`, md5 a938de923faf3385f075fbdfaeac201b; `active/inbox/2026-11-28_2400_worker_A1-stage1b-predictions.md`, md5 c3228b8ab0cc4d61bbb97d52e1ebc988 (also the md5 of the file at commit ed26a2b: frozen as stated).

Also read: CHARTER §2, §7; AUDIT_RUBRIC; BEST_STEP (Theorems 1, 3, 5, 6, 8, (S), §4, §8, §9).

```
(a) H1 v2: FIX (mathematics of R sound; F0-F3 applied correctly; F4 applied with three new errors, one carried over from the v1 audit)
(b) contract v2: BLOCK (R-H1, R-H2a; R-H7 dependency on (a)); all closed by small fixes B1-B4
```

---

## (a) H1 v2, per item

| Item | Verdict | Note |
|---|---|---|
| F0 (N) renamed (N_LN) | MERGEABLE | applied throughout |
| §1 Lemma, §2 Corollary | MERGEABLE | unchanged from v1 (passed); residues and induction correct |
| F1 pole-cleared variance $N_u$; E1 with no hypothesis | MERGEABLE (one wording fix, a1) | $N_u=h_u\prod(\tau-\tau_*)^{2k_*}$ is analytic, and $N_u(\tau_*)$ is a non-zero multiple of ${\rm mean}(\bar P^2)$, so a failure of (N_LN) is a zero of $N_u$. The E1 induction is now hypothesis-free, the convention $\hat\tau=\infty$ has been added, and the inclusion $\{m<1\}\subseteq\{\hat m<1\}\subseteq R$ is correct. The coinciding-pole rule (treat an unresolved point as a zero) only shrinks the computed region, and it is labelled. Fine |
| E2 (head·h̄ ≠ 0 replaces rank 48) | MERGEABLE | the proof is correct; the unboundedness direction is the non-zero numerator ${\rm head}(\hat\tau)\bar h(\hat\tau)$; the case $\hat\tau\in\Pi_t$ is excluded and listed as open |
| E3 restated | MERGEABLE | Darboux plus Dirichlet plus Abel for $j=1$; non-membership for odd $j\ge3$ by Theorem 2's averaging. $C_q\ne0$ is implied by the singularity being genuine (E2); state it in the hypothesis |
| F2 (§3.5 proved / open; effect on the value) | MERGEABLE | matches the v1 audit text |
| §3.6 edge condition with $\hat r_u$ | MERGEABLE | $\partial N_u/N_u'=\partial h_u/h_u'$ at a zero outside $\Pi_t$ checks out ($N_u=h_u\Phi$, $h_u(\hat\tau)=0$). The Mangasarian–Fromovitz condition by homogeneity carries over. At a $\bar d$ that is best on the closure of $\{\hat m<1\}$, but not on the closure of R, this is still the correct KKT condition of the restricted problem, as stated |
| F3 mandatory certified count | MERGEABLE (non-blocking note a2) | the count defines "nearest zero found"; the pole list is certified by the argument principle on $\cosh z$ and $s$ |
| **F4 Darboux prediction of the root test** | **FIX** (a3, a4, a5, a6) | see below |
| §4 blind predictions | FIX (a6) | they rest on the wrong bias factor |

**a1 (wording).** §3.1 writes $\Pi_t(s)$ "in $|\tau|<s$". The radius $s$ is never defined, and the letter collides with the softmax denominator $s$. Define $\Pi_t$ as the poles inside the LN source's own search disc.

**a2 (non-blocking).** The rule "every phase step $<\pi/2$" is a sampling criterion. It is exact only if the phase change between samples is bounded, for example by a bound on $|f'/f|$ along the arc. A zero lying closer to the circle than the sample spacing can alias. The doubling to 4096 points makes this unlikely, not impossible. Say so, or add a derivative-bound acceptance.

**a3 (new error: the $C_q$ exponent for $j_q>1$).** With $h_u=g_q(\tau-\zeta_q)^{j}=(-\zeta_q)^jg_q(1-\tau/\zeta_q)^j$, we get $LN=\bar h\,h_u^{-1/2}=\bar h\,((-\zeta_q)^jg_q)^{-1/2}(1-\tau/\zeta_q)^{-j/2}$. So $C_q={\rm head}(\zeta_q)\bar h(\zeta_q)/((-\zeta_q)^{j}g_q)^{1/2}$: the power stays $1/2$. The text says it "becomes $(\cdot)^{j_q/2}$", which is wrong. Only non-generic zeros are affected. Also, the formula sums $2{\rm Re}[\cdot]$ over "the LNf zeros". State that $q$ runs over one zero per conjugate pair, or the sum is counted twice.

**a4 (new error: "the 1a values for $k<K/2$ do not enter the fit").** `rootR` fits the envelope $e_k=\max(n_{k-7},\dots,n_k)$. For a decaying sequence ($\rho>1$, e.g. $d_{\rm SOAP}$), $e_k=n_{k-7}$, so the fit over $k=12..24$ uses $n_5..n_{17}$, and over $16..32$ uses $n_9..n_{25}$ (Lemma E0, A1-T-asym v2 §1). Splicing measured $n_{k<K/2}$ into the predicted vector therefore puts measured values into the predicted $\hat\rho$, and the prediction is no longer the Darboux prediction. Fix: predict $n_k$ for every $k$ that the envelope reaches ($k\ge K/2-7$), and report which indices the envelope selected.

**a5 (new error: the truncation bound ignores multiplicity).** "Singularities beyond $1.3\min|\zeta|$ ... relative $O((1/1.3)^{K/2})$, about 0.04 at $k=12$" holds per singularity. But $n_k^2$ sums over $1024\times32$ positions, each with its own LNf zeros. If $M_{\rm far}$ zeros lie beyond $1.3\min|\zeta|$ against $M_{\rm near}$ within it, the dropped share of $n_k^2$ is about $(M_{\rm far}/M_{\rm near})\,1.3^{-2k}$. At $k=12$, $1.3^{-24}\approx1.8\times10^{-3}$, so for $M_{\rm far}/M_{\rm near}\sim10^3$ the dropped part is about the size of the kept part. Fix: bound the dropped part from the computed list (all certified LNf zeros on $D$ are available), or include every computed zero. This is a cross-check only, so it does not block R. It does block "≤1% at 80%" as a meaningful prediction.

**a6 (carried over from the v1 audit, my role's error: the bias factor).** $k^{1/(2k)}$ (1.068 at 24, 1.056 at 32) is the bias of the naive root $|c_k|^{1/k}$. It is not the bias of `rootR`'s least-squares slope. For $n_k\propto k^{-1/2}\rho^{-k}$, `rootR` reads $\rho\cdot e^{s_K/2}$, with $s_K$ from Lemma E0 (A1-T-asym v2 §1):
- growing ($\rho<1$): 1.029 at 24, 1.022 at 32;
- decaying ($\rho>1$): 1.050 at 24, 1.032 at 32.

The F4 text in `s1b_H1_theory.md` introduced the wrong factor, and v2 used it for every prediction of $1/\hat m$ (P2, P4, P6). Those predictions are biased low by about 2–3%. Replace them with the Lemma E0 factors. This is recorded as a theory-admin error, for the calibration set (charter §9, "learn from every failure").

**Merge condition for (a):** a1, a3, a4, a5 and a6 applied (a delta audit). Everything of E1–E3, the Lemma, the Corollary and §3.6 can be merged now as written if the main agent prefers to split §4 off. The exact computation of R rests only on those parts.

---

## (b) Contract v2 and predictions

**R-H0 (first): mostly PASS.** The edge of R is computed, not estimated: $\hat m$ from the certified LayerNorm zeros (H1 v2 E1–E2), G′ by residue and monodromy tests, the edge gradient by (S), and the root test only as a predicted cross-check (§4: "never the edge; never blocks"; C9 respected). That is the charter §2 computation, extended correctly past removable poles. What is still estimated where the theory gives the quantity exactly:

1. **The feasibility of every iterate (§6, "every iterate is feasible [exact]").** This holds only if each iterate's $\hat m$ is the certified $\hat m$. The certified count is mandatory "at every reported point" (§3.4), and Phase B budgets "8 one-circle counts" per start (§9), not one per iterate. So the iterates use Newton-tracked zeros, an uncertified value of $\hat m$. A zero that is not tracked can come nearer (a new pole-seeded LN zero, or a source of another sequence that overtakes), and the path can leave R undetected. The end-point count would then catch it. The exact computation exists (the count, about 90 s at expected cost). Per iterate it is unaffordable: about 360 evaluations × 90 s ≈ 9 h per start. Under charter §2 that is allowed, but only stated with its cost and with the owner told. **R-H2a FAIL → B1.**
2. **Which local minimum is the best step.** The table says "which local minimum is reached is not decided". It is decided: Theorem 5 gives $J^*$ and $d^*$ exactly, as the $\beta\to\infty$ limit over $\mathcal D$. That computation is unaffordable at $P=82\,144$, and the MALA cross-check is pending its own contract (A1). The lowest end point of 4 local solves is a stand-in for Theorem 5's computation. The contract must say so, with the cost. **R-H2a FAIL → B2.**
3. **The Darboux cross-check:** a labelled truncation, a cross-check only. It inherits a3–a5. Non-blocking for R.
4. **The bias factor in P2/P4/P6:** a prediction basis, not a contract quantity (a6).

Everything else in §0 is classified correctly: G′ at inner LNs, (S) at a point, existence, sufficiency, D standing for the data, and the losses.

```
VERDICT: BLOCK
R-H0:  PASS — R computed exactly from certified LN zeros; nothing the theory decides is measured, except as in R-H2a below
R-H1:  FAIL — the label "d*" (§1 names) is given to the lowest of 4 local KKT end points ("necessary conditions only"). That is a stand-in for Theorem 5's d*, and charter §4 forbids the theory name for a stand-in. 1a's wording is the right one: "lowest KKT point found (candidate for d*; 4 starts)" → B3
R-H2:  PASS — R untouched; the root test never gates (§4, §5); edge labels follow E3 and BEST_STEP §8
R-H2a: FAIL — (1) iterate feasibility labelled exact but uncertified (B1); (2) Theorem 5 not named as the exact counterpart of the 4-start solve, and its cost not stated (B2)
R-H2b: PASS — the miss order is estimator, then object, then bug (§4, O6)
R-H3:  PASS — K_g seeds, e^-40 active-set cut and the Darboux leading term labelled; m̂_κ ≥ m̂ is exact since m̂ ∈ A
R-H6:  PASS — μ, κ, 0.95 rescale and NNLS are solver devices judged by exact checks; the new tolerances (§11) go to the owner
R-H7:  FAIL (dependency) — the contract "rests on" H1 v2, which is FIX here (a3–a6 touch §4 and the predictions, not E1–E3); it cannot run before the merge → B4
R-H8:  PASS — numeric predictions, frozen (md5 matches ed26a2b), with cost; P2/P4/P6 biased low (a6), a quality issue, not missing
R-H11: PASS — 1 seed, 1 state, preliminary throughout
R-H14: PASS — new content (v2 applies three audits)
```

**Required fixes (minimal):**
- **B1.** Replace "every iterate is feasible [exact]" with "every iterate is feasible for the tracked sources; feasibility is certified at the end points (and at the 8 counts per start)". State the cost of certifying per iterate (about 9 h per start). Put this in the Phase B request to the owner. An end point that fails its certified count gets no name.
- **B2.** §0 row "The best value / step": "Theorem 5 gives $d^*$ exactly; the integral over $\mathcal D$ in 82 144 dimensions is unaffordable (cost stated); the 4-start barrier solve is a stand-in; the MALA cross-check is pending its own contract".
- **B3.** The names: "lowest KKT point found (candidate for $d^*$; 4 starts; 1 seed, 1 state)" in place of "$d^*$". Likewise "candidate for $d^*$ on D (stand-in)".
- **B4.** H1 v2 merged after a1, a3–a6, and §4/P9 updated to the corrected Darboux prediction. The predictions file stays frozen; the corrected values go in a separate, new frozen file. P2/P4/P6 are scored as written.

**Non-blocking notes.**
- **N-b1 (monodromy circles at an inner LN).** If an inner LayerNorm zero $\hat\tau$ has odd order, $\tanh$ and $\exp$ of a $(\tau-\hat\tau)^{-1/2}$ input have poles accumulating at $\hat\tau$ (A1-T-asym v2 L2′), and their induced LNf zeros accumulate with them. A circle $|\tau-\hat\tau|=\varepsilon|\hat\tau|$ then encloses infinitely many of both. A non-trivial monodromy proves that a singularity lies inside the circle, so the radius is $\le(1+\varepsilon)|\hat\tau|$; it does not prove that the singularity is at $\hat\tau$. Report the conclusion in that form, with $\varepsilon\to10^{-4}$. It also follows that induced LNf zeros inside $|\hat\tau|$ may themselves attain $\hat m$ (and are then E2-genuine), so an inner LN should rarely be the attaining source.
- **N-b2.** E3's active set $\hat r_u\ge\hat m(1-10^{-5})$ and the (S) annulus $(1\pm10^{-4})$ are tolerances; they are listed for the owner correctly.

---

## Theory admin's predictions (written now, before any run; 1 seed, 1 state, preliminary)

Basis key: [T] theory (BEST_STEP, H1 v2 E1–E3), [F] facts (F10–F12, 1a after-record), [E] estimator algebra (Lemma E0).

**P3a: the source attaining $\hat m$ at $d_{\rm SOAP}$ on D.** An LNf zero induced next to a last-block tanh pole (tanh1), 80%; another induced LNf zero (next to tanh0/smx poles), 12%; an inner LN, 8%.
- [T] Pole-type sources never attain (Corollary).
- [F] The tanh1 poles are the nearest pole-type inputs: their linearised rate is 0.396, against 0.258 for tanh0 and 0.247 for smx1 (F10), a factor of about 1.5, which the Lemma E0 bias cannot overturn.
- [T] The induced pair sits at $\tau_*+\delta_\pm$, with $\delta_+\delta_-\propto{\rm mean}(\bar P^2)/({\rm mean}(\bar Q^2)+\epsilon)$ and $\delta_++\delta_-\propto{\rm mean}(\bar P\bar Q)$. Generically the pair is near-antipodal about $\tau_*$, so one zero lies inward, at modulus $|\tau_*|(1-O(|\delta|/|\tau_*|))$.
- **Corollary prediction (differs from the worker's P2b):** Theorem 3's own disc for LNf contains that inward zero, so the same zero attains $m$ as well: **$(1/\hat m)/(1/m)=1.000$ exactly at $d_{\rm SOAP}$ (75%)**, and otherwise $\le1.05$. The worker's 1.03 median requires both induced zeros to lie outside $|\tau_*|$, which is the non-generic case.

**$1/\hat m$ at $d_{\rm SOAP}$ (P2, for context): 2.34 (2.22–2.42).** [E] For a decaying −1/2-type sequence, `rootR` reads $\rho\times1.050$ at 24 and $\times1.032$ at 32. That gives 2.438 from order 24 and 2.371 from order 32. The two disagree, so more than one term contributes; under log-convexity $\hat\rho_K$ decreases toward $\rho$, so $\rho\le2.37$. [F] The linearised tanh1 rate puts the pole at about 2.53, and the inward induced zero is 2–5% nearer.

**P5: $1/\hat m$ at the lbmin start: 0.89 (0.84–0.92); $\hat m>1$ (the start is outside $\{\hat m<1\}$) at 95%.**
- [F] lbmin was capped at 0.999 of the linearised edge on D. 1a measured $1/\hat\rho_{32}$ ÷ the largest linearised rate = 1.09, i.e. $\hat\rho_{32}=0.918$.
- [E] With $\hat\rho_K\ge\rho$ and decreasing in $K$ (H-lc), and a bias factor of 1.02–1.03 at 32, we get 0.89–0.90. The 9.3% drift from 24 to 32 indicates strong competition between sources, which pushes the value lower.
- [T] Outside R as well when G′ holds at the attaining source (E2 for LNf: 98%).

**P7: the G′ tests.**
- P7a: the residue test at a pole-type source shows it is removable, 99% [T, exact under (N_LN) and (ii), both generic]. Under P3a a pole-type source attains $m$ in only about 25% of cases.
- P7b: LNf genuine, 99% [T, E2; ${\rm head}(\hat\tau)\bar h(\hat\tau)\ne0$ is generic].
- P7c: inner-LN monodromy non-trivial, 95% [T]. The $(\tau-\hat\tau)^{-1/2}$ term reaches the stream linearly through the attention values and then the final LN (a +1/2-type point), and it also drives tanh and exp (an essential singularity). With the reading of N-b1: a singularity within $(1+\varepsilon)|\hat\tau|$.

**P9: Darboux-predicted root test against saved (after fixes a3–a5).**
- At order 32: within 3% at $d_{\rm SOAP}$ (60%), within 1% (30%).
- At order 24: worse than at 32 at most points (70%), because the envelope reaches $n_5..n_{17}$, before the leading term dominates [E], and because of the many near-equal zeros over 32 768 positions (a5).
- pcg2 (growing regime, measured 24/32 flat): within 3% (65%).
- lbmin and the check-1 points: within 5% (60%).
- Any miss is a property of the estimator (O6). As frozen (with the wrong factor and the spliced low orders), P9's "≤1% at 80%" is expected to fail.

**P10: the edge active at all 4 end points: 95%.**
- [T] An interior minimum needs $\Psi(\theta')^\top g'=0$ (Theorem 6.1; not excluded by 6.3, since the kernel is not invertible).
- [F] Unconstrained L-BFGS in 1a still had $|\nabla L_D|$ at 0.54–0.71 of its start at 5× past the root-test edge, and lowered $L_D$ by 0.78 nats. $\{\hat m<1\}$ is much smaller than that path, so the minimiser over it is on its edge.

**P11: the lowest $L_D$ found: 2.78 (2.70–2.86), a decrease of 0.26 (0.18–0.34) nats from 3.0417.**
- [F] The lbmin start (decrease 0.210 on D) lies outside $\{\hat m<1\}$ by P5. Rescaled to $0.95/\hat m$ it keeps about 0.18–0.19 (a near-quadratic profile along the ray). pcg2 rescaled keeps about 0.13–0.14.
- [T] The barrier solve then optimises on the exact region. Its gain over the Adam-at-linearised-edge point is bounded by how far that point was from KKT. lbmin was unconverged (F8 note), so the expected gain is 30–60%.
- This is lower than the worker's 0.34, because the exact region is smaller than the linearised one along the 1a directions (M3: ratio 0.92 for lbmin, 0.84 for pcg2).

**P12: $L_F$ at that point: a decrease on F of 0.11 (0.06–0.16) nats; the F/D decrease ratio 0.42 (0.30–0.55).**
- [F] The 1a ratios were 0.51 for lbmin (0.108/0.210) and about 0.58 for pcg2 (D exceeds F by 73%).
- A solve converged further on D fits D more, so the ratio falls.
- Hence P13 (D stands for the data, within [0.9, 1.1]) fails, about 97%.
- With the worker's implied $L_F(\theta)\approx3.045$, $L_F\approx2.935$ (2.89–2.99).

After the run, this admin records hit or miss against these values. A miss is diagnosed under R-H2b: (1) estimator or stand-in, (2) object, (3) bug, before it can be called a theory gap.
