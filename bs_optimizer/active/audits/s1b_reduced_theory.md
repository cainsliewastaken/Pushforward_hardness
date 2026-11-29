# Theory audit: A1 stage 1b reduced contract (2026-11-29)

Item: `active/inbox/2026-11-29_0100_main_A1-stage1b-reduced-contract.md`, md5 301658acd436ba1e3d1d4db626d341bc (verified). Auditor: theory admin. Read-only, nothing run. Audited proportionately (charter §6, "Against tangents"): an item blocks only if it would make the result wrong for its decision (the decrease to about 10%; on the edge, yes or no). The stopped code audit (`s1b_code_theory.md`) is not written; its scratch copies are deleted.

```
VERDICT: FIX (two short additions, F1 and F2; both bear on the decision). Everything else: PASS or notes.
```

## The three questions

**1. Is $S=\{\max_ur_u<1\}$ correctly stated as a guaranteed subset of R? Yes.**
- BEST_STEP Theorem 3.2 gives a radius $\ge1/\max_ur_u$, so $\max_ur_u<1$ implies $d\in R$, with no hypothesis (G′ is not needed for the inclusion).
- The contract states correctly that R can be larger (H1). Since H1 E1 gives $\{m<1\}\subseteq\{\hat m<1\}\subseteq R$, $S$ is the smaller of the two exact subsets.
- The uncertified root-finding is labelled as such. That label is the owner's accepted trade-off (C10): a missed nearer zero would make the computed $m$ too small.

**2. Is the homogeneity rescale exact? Yes.**
- $f_{sd}(\tau)=f_d(s\tau)$ for every source input, upstream discs included (Theorem 3.1). So $m(d/(m(1+10^{-3})))=1/(1+10^{-3})<1$ exactly, relative to the computed $m$.
- $S$ is star-shaped about 0, so the radial map always lands in $S$.
- Note (n1): the radial map is not the Euclidean projection, and it breaks L-BFGS's curvature pairs at the points where it acts. Convergence to a KKT point is therefore not guaranteed by the method; it is judged only by the end check. Reset the L-BFGS history after each rescale.

**3. Is the optimality check right? Interior yes (with a number); edge FIX.**
- **Interior** ($m<0.999$): Theorem 6.1 needs $\nabla L_D=0$. State the threshold: $10^{-4}$ relative, as approved in 1a (n2). It is a necessary condition only (BEST_STEP §8).
- **Edge: F2 (required).** Theorem 8.1 is a **cone** condition over the active sources: $-\nabla L_D=\sum_{u\in A}\mu_u\nabla r_u$ with $\mu_u\ge0$. "The angle between $-\nabla L_D$ and $\nabla m$" is right only when one source is active. With many positions and sequences, near-tied active sources are likely, $m$ is not differentiable there, and a true constrained minimum can show a large angle to any single $\nabla r_u$. The check would then "fail clearly" at a correct point, which is the wrong answer for the stop condition.
  - **Fix:** take the active set $A=\{r_u\ge m(1-10^{-5})\}$ and solve non-negative least squares for $\mu$; pass when the relative residual is $\le10^{-3}$. `a1s1b.py` `nnls` and `end_checks` already do this.
  - Also report two cheap necessary checks:
    - $\nu=\sum\mu_u$ against $-\nabla L_D\cdot d/m$ (Theorem 8.2 with Euler's identity, $\nabla r_u\cdot d=r_u$);
    - $|\nabla_{\rm head,hb}L_D|\approx0$. No source input depends on head or hb, so their gradient must vanish at an edge KKT point.

## F1 (required): reading "edge, yes or no"
- The edge of $S$ is the edge of R only where the attaining source gives a genuine singularity.
- If the attaining source is a **tanh or softmax pole**, H1's Corollary shows it is removable (exact under (N_LN)). Theorem 3.2's bound is then strict, and R extends past that point. "On the edge of S" would then be wrong as "limited by the edge of R".
- **Fix (one line in the contract):**
  - "edge of R (up to G′)" when the attaining source is a LayerNorm;
  - "edge of S only; R is larger here" when it is a pole-type source.
- A better alternative at no extra cost (n3): solve on $\{\hat m<1\}$ (H1 E1, exact, no hypothesis; `srcR.evaluate` with `certify=False` already returns $\hat m$). That is the larger exact subset, so the pole case does not arise.

## Rubric (theory items)
```
R-H0a: PASS — a computation of the minimiser on an exact subset of R; the theory does not give the minimiser
R-H1:  PASS — named "lowest found inside a guaranteed subset of R (stand-in for the best step)"; never d*
R-H2:  PASS — S labelled a subset, not R; the root test not used
R-H2a: PASS — the exact certification was stopped by the owner (C10, cost stated there); the uncertified Newton is labelled
R-H3:  PASS — no truncation in the objective (the real loss); the K_g seeds are labelled in srcR
R-H6:  N/A — no design
R-H8:  PASS — numeric predictions and cost; mine below
R-H11: PASS — 1 seed, 1 state, preliminary
```

## Notes (non-blocking)
- n1: reset the L-BFGS history after each rescale.
- n2: state the interior threshold ($10^{-4}$).
- n3: prefer $\hat m$ over $m$ for the region (same cost, larger exact subset).
- n4: the stop condition ("stable to 10% across starts") checks reproducibility across starts, not the global minimum (Theorem 5 decides that; unaffordable). The name already says "lowest found".

## Theory admin's prediction (written now, before any run; 1 seed, 1 state, preliminary)
- **Attaining source at the lowest point:** an LNf zero created next to a tanh1 pole (75%); the tanh1 pole itself, giving the edge of $S$ only (20%); other (5%). This follows my P2b: the induced pair is near-antipodal, so the inward zero usually sets both $m$ and $\hat m$.
- **Edge active:** 95% (Theorem 6.1's interior condition is not met within the region; 1a's unconstrained descent kept $|\nabla L_D|$ at 0.54–0.71 of its start).
- **Lowest $L_D$: 2.78 (2.70–2.88), a decrease of 0.26 nats.** If a pole attains, the decrease on $S$ is lower than on $\{\hat m<1\}$, by at most about 10%.
- **Decrease on F:** 0.11 (0.06–0.16), with an F/D ratio of 0.42 (0.30–0.55).
- **SOAP's step as a fraction of the lowest decrease:** on F about 0.3% (0.2–0.6%; SOAP's F decrease is 3.6e-4 [F13]); on D negative (SOAP raises $L_D$).
- **Starts agree on $L_D$ within 0.05 nats:** 55%.
- **Optimality check:** with the cone check of F2, it passes at 2 or more of the 4 starts (55%). With the single-gradient angle test as written, it fails at most starts (70%) because of near-tied active sources.

## Delta check of v2 (`2026-11-29_0130_main_A1-stage1b-reduced-contract-v2.md`, md5 ec5da57a1851184b592102040dde4463), F1, F2 and the quoted prediction only

**VERDICT: PASS** (F1 and F2 applied; the quote is correct; two notes).
- **F1: PASS.** A tanh or attention-softmax attaining source is labelled "on the edge of S only; R is larger there" (H1 Corollary). The decision line now reads the result as a lower bound on the attainable decrease, since S is a subset of R.
- **F2: PASS.** At the edge, $-\nabla L_D$ is fitted on the active $\nabla r_u$ by non-negative least squares, with the residual and multipliers reported, as in `a1s1b.py` `nnls`. The single angle is dropped, with the reason given.
  - Note (d1): the active set "within $10^{-3}$ of $m$" is looser than my $10^{-5}$. Extra generators can only lower the residual, so a non-KKT point could pass using a source that is not active. Keep $10^{-3}$ (it matches the $10^{-3}$ rescale margin), but report the multipliers on sources below $m(1-10^{-5})$ separately. A pass that needs them is labelled "near-active".
  - Note (d2): state the pass threshold for the relative residual ($10^{-3}$, as in my F2).
- **Prediction quote: correct.** Edge 95%; an LNf zero next to tanh1 at 75%; $L_D$ about 2.78 (decrease 0.26); F about 0.11; SOAP about 0.3%; check passes at 2 or more of 4 starts (55%).
  - The note that the earlier 2.78 was for $\{\hat m<1\}$ and is restated for S is right.
  - The quote leaves out my ranges (2.70–2.88; 0.06–0.16) and the 20% pole-attaining case, in which the decrease on S is lower by up to about 10%. They are scored from this file regardless.
