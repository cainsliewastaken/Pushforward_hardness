# Theory audit: A1 stage 2 ladder contract v1 (2026-11-29)

Item: `$SCRATCH/hn_logs/held/2026-11-29_main_A1-stage2-ladder-contract-v1.md`, md5 0eba50815d20fd70bebe0ac29cb67f5c (verified). Auditor: theory admin. Read-only, nothing run. This file is held outside `bs_optimizer/` because a stage 1b run is in progress. Audited proportionately (charter §6): an item blocks only if it would make the result wrong for its decision (each rung's true decrease to about 10% of $d_{\rm lo}$'s; whether the ladder ends near the 1b point, yes or no).

```
VERDICT: FIX (one item, F1: the series check is vacuous at the edge point; it needs a point well inside S). Φ_n is correct. 1.2 endorsed where the check is meaningful. Predictions below.
```

## R-H0a (first): PASS
The theory defines $\Phi_n$ and $d_{(n)}$ but does not evaluate them. The convergence of $\arg\min\Phi_n$ is [open] (DESIGN §1; proved only along a line, O5), so the rungs are a computation and the contract says so. What the theory does decide, and what the contract should state (note n1, it shapes the reading): on $S$ the tail after order $n$ is bounded by about $m(d)^{n+1}$ times a prefactor (Theorem 3.2, Cauchy estimates). At the edge, $m\approx1$, so **the truncation error barely falls for $n\le6$**: about $k^{-1/2}$ at an LNf branch point (Darboux, H1 §3.4), and not at all at a pole on the circle. A rung on the edge of $S$ is therefore where $\Phi_n$ and $L$ differ most.

## Is $\Phi_n$ the order-$n$ output series with full coupling? PASS
- $P_j(d)=\frac1{j!}D^j\hat Y(\theta)[d,\dots,d]$ is the $j$-th Taylor coefficient of $\eta\mapsto\hat Y(\theta+\eta d)$ at $\eta=1$, by homogeneity $P_j(\eta d)=\eta^jP_j(d)$ (BEST_STEP §2–3). `series.taylor(θ,d,x,n)` at $\eta=1$ gives exactly this.
- It includes every cross term between weights and blocks, with no diagonal, block or kernel truncation: full coupling.
- Only the outputs are truncated; the cross-entropy is applied exactly ([truncation: order n]). This matches the A1 plan and DESIGN's $\Phi_k$.
- $\Phi_n\ge0$ (cross-entropy is non-negative), so it is bounded below on $S$; the minimum over the closure of $S$ exists, and $S$ is bounded along every ray with $m>0$.
- Discarding `r_lin` is correct (C9/C10).

## The series check, rate $\le1.2\,m(d)$: FIX (F1); 1.2 endorsed where meaningful
- **Soundness of the bound.** The radius is $\ge1/m$ (Theorem 3.2), so $\limsup|{\rm err}_n|^{1/n}\le m$. Over a finite window $n=4\dots12$ the fitted rate can exceed $m$ for two reasons:
  - **pole-order prefactors:** for a pole of order $M$ the coefficients carry $k^{M-1}$, which raises the fitted rate by a factor of about $\exp((M-1)/\bar k)$. For a double pole at $\bar k\approx8$ that is 1.13; simple poles and $\alpha=\tfrac12$ branch points lower it;
  - **conjugate-pair oscillation:** it puts noise into the fitted slope. Taking the maximum over outputs damps it.

  A sum of positive exponential terms gives a log-convex sequence whose local slope rises toward $\log m$ from below, so cross-overs never push the rate above $m$. **I endorse 1.2** at points where $m$ is well below 1.
- **F1 (required): at $d_{\rm lo}$ the check cannot fail.** $m(d_{\rm lo})\approx0.999$, so a code bug giving an $O(1)$ error that never decreases has a fitted rate of about 1, which is $\le1.2\times0.999$. The check passes, and the only gate before the solve detects nothing there.
  - **Fix:** run the check at $s\,d_{\rm lo}$ and $s\,d_{\rm SOAP}$ with $s$ chosen so that $m(s\,d)=0.5$. Rescaling is exact by Theorem 3.1, and all $P_j$ scale as $s^j$, so this costs nothing extra.
  - **Pass:** fitted rate $\le1.2\times0.5=0.6$, **and** the error at $n=12$ is at most $10\cdot0.5^{12}\approx2.4\times10^{-3}$ of the $n=0$ error, which catches a non-decaying error.
  - Keep the $d_{\rm lo}$ and $d_{\rm SOAP}$ runs as reported numbers (the series error at the actual steps), not as the gate.

## Other theory items
- R-H1: PASS. "$d_{(n)}$: lowest found of $\Phi_n$ in {m<1} [truncation: order n] … stand-in"; never "best" or "d*".
- R-H2: PASS. $S$ is the Theorem 3.2 subset, labelled as in 1b; the edge label is as in 1b.
- R-H3: PASS. Every order is a parameter; reports are tagged [truncation: order n]; the truncation is not the target (charter §2).
- R-H6: N/A.
- R-H8: PASS once the slots are filled (below).
- R-H11: PASS.
- The optimality check on $\Phi_n$ (NNLS on the $\nabla r_u$ of the active sources, 0.05/0.2) is as endorsed for 1b (`s1b_red_code_theory.md`); $S$ is the same for every $n$.
- Note n2: report $\Phi_n(d_{(n)})-L_D(\theta+d_{(n)})$ for every rung (already listed). It is the measured truncation error at the rung, and the main reading of the ladder.

## Theory admin's predictions (written before any run; 1 seed, 1 state, preliminary; they assume stage 1b gives $d_{\rm lo}$ with a decrease of 0.26 on D and 0.11 on F, my 1b prediction)
Basis key: [T] theory, [F] facts.

| Quantity | Prediction | Basis |
|---|---|---|
| Edge, every rung | on the edge of $S$ at every $n$ (90%); attaining source as in 1b, an LNf zero next to a tanh1 pole (75%) | [T] the truncated objective is pulled to where its error is largest, the edge, since $\Phi_n$ under-predicts the loss there |
| $\Phi_n(d_{(n)})$ against $L_D(\theta+d_{(n)})$ | $\Phi_n<L_D$ (over-promising) at $n=1$ (80%) and at most rungs to 6 (65%); the gap shrinks slowly, not geometrically, in $n$ | [T] the tail at $m\approx1$ decays like $k^{-1/2}$ at best. [F] F6: order 1 is off by about 2× for large steps |
| True decrease on D of $d_{(1)}$ | 0.10–0.20 nats (40–75% of $d_{\rm lo}$'s) | [F] F6 (order 1 is good to 7% for SOAP-size steps, 2× for large ones), at another state |
| True decrease on D for $n=2\dots6$ | rises irregularly, not monotone (60%); $n=2$ about 60–90% of $d_{\rm lo}$'s | [T] even and odd truncations differ at an oscillating (conjugate-pair) tail |
| Smallest $n$ within 10% of $d_{\rm lo}$ on D (stop condition) | not reached by $n=6$ (45%); $n\in3\dots6$ (40%); $n\le2$ (15%) | [T] slow tail decay at the edge |
| Distance $\lvert d_{(n)}-d_{\rm lo}\rvert/\lvert d_{\rm lo}\rvert$ | 0.3–0.8 at $n=1$; below 0.3 by $n=6$ (50%); the (head, hb) block is the farthest (CE run-off) | [T] §4: no penalty, so head/hb are the free directions |
| True decrease on F, all rungs | 0.04–0.12 nats; the F/D ratio 0.35–0.6, as for 1b | [F] F11/F12 |
| SOAP's fraction of each rung's F decrease | below 1% at every rung (90%), about 0.3–0.9% (3.616e-4 against 0.04–0.12) | [F] F13 |
| $\lvert\Phi_n(d_{\rm SOAP})-L_D(\theta+d_{\rm SOAP})\rvert$, $n=1\dots6$ | falls geometrically, by a factor of 0.43 per order (0.35–0.5), from $1/m(d_{\rm SOAP})\approx2.34$ (my 1b P2) | [T] Theorem 3.2 with SOAP far inside $S$. If a pole sets $m$ at SOAP's step, the decay is faster |
| Series check (after F1) | passes at both rescaled points (95%); at $d_{\rm SOAP}$ itself the fitted rate is 0.35–0.5 | [T] |
| Starts (a) and (b) agree to 10% on the true D decrease | at $n\ge3$ (60%); at $n=1$ start (b) gives the lower $\Phi_1$ (55%) | [T] non-convex at $n\ge3$ |

A miss is diagnosed under R-H2b: (1) estimator or stand-in, (2) object, (3) bug, before any theory gap is named. Per charter §6, the main agent first asks whether the miss changes the next decision.

## Delta check of v2 (`2026-11-29_main_A1-stage2-ladder-contract-v2.md`, md5 d2693c7810470a4f851519afa0e6fd2f): F1 and the quoted predictions only

**VERDICT: PASS.**
- **F1: PASS.** The gate runs at $s\,d_{\rm lo}$ and $s\,d_{\rm SOAP}$ with $s=0.5/m(d)$ (exact by Theorem 3.1, the same coefficients scaled by $s^j$). A point passes only when both hold: fitted rate over $n=4\dots12$ at most 0.6, **and** ${\rm err}_{12}\le2.4\times10^{-3}\,{\rm err}_0$. A fail stops the run. The errors at $d_{\rm SOAP}$ and $d_{\rm lo}$ themselves are reported, not used as the gate, with the reason given. The saved ${\rm err}_0..{\rm err}_{12}$, $m$, $s$ and the fitted rate make the test recomputable. The 1.2 margin is correctly described as endorsed only for points well inside S.
- **Predictions: quoted correctly**, row by row against my table (values, probabilities and bases), with its assumption ($d_{\rm lo}$ decreases 0.26 on D and 0.11 on F) and the R-H2b and §6 line.
  - Note: v2 now runs start (b) only near the stop rule or when the check is inconclusive. So my row "at $n=1$ start (b) gives the lower $\Phi_1$ (55%)" is scored only if (b) runs at $n=1$; otherwise it is recorded as "not measured", not as a miss.
