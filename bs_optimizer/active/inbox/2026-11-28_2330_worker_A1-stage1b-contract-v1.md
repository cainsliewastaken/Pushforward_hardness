# A1 stage 1b: contract v1 (worker submission, 2026-11-28)

**Status:** not audited. Nothing runs before PASS from all four admins. Phase B (the edge solves) also needs the owner's yes, because its projection is over 1 h (§9).

**Basis:** the owner's decision, 2026-11-28, "Yes, use source zeros" (A1 lines 149–157; `closed/README.md#c9`). R comes exactly from BEST_STEP Theorem 3, and the root test is only a cross-check. The parts of "What it means for stage 1b" that still apply (A1 lines 134–138: items 1, 3, 4, with $r_u$ in place of $\hat\rho$) are built in.

## Restatement

- **Goal** (charter §1): an optimizer that beats SOAP on accuracy per flop, reached by understanding SOAP against the best step.
- **Reference** (charter §2): the best step, the lowest loss of the summed series inside R (BEST_STEP §4, Theorem 5), on the finite set $D$.
- **Stage** (charter §3): stage 1, part b. Compute the reference at one state, with the edge of R searched.

## 1. Objects and names

- **State and data, as in 1a:**
  - CE, published SOAP at rate 0.025, seed 5, $\theta_{150}$, and $d_{\rm SOAP}=\theta_{151}-\theta_{150}$, loaded from the 1a tensors with md5s checked (§10);
  - $D$: 1024 sequences, seed 31001; $F$: 2048, seed 31002, for reporting only;
  - objective $J=L_D$: CE with no penalty, float64; complex128 wherever $\tau$ is complex.
- **Objects:**
  - $m(d)=\max_ur_u(d)$ on $D$;
  - the set $S=\{m<1\}$. It lies inside R [exact, Theorem 3.2]. Under G′, R lies between $S$ and $\{m\le1\}$ [Theorem 3.3];
  - the lowest $L_D$ on $S$ from 4 starts, together with its optimality check.
- **Names:**
  - "**$d^*$** (1 seed, 1 state, preliminary; necessary conditions only, BEST_STEP §8)" is used only when all of these hold:
    - the point is the lowest end point;
    - E1 passes, and E2 or E3 passes (§6);
    - (S) and G′ hold at its active sources (§5).
  - If G′ fails at its active sources: "**lowest found in $\{m<1\}$ (stand-in; a subset of R)**".
  - Otherwise: "**lowest found (stand-in)**".
  - At an edge point with an active LayerNorm source, also: "edge point; membership in R undecided (BEST_STEP §8)".

## 2. Sources of the bench model (yardstick_seq.py lines 36–70: T=32, V=O=256, D=48, NB=2, MLP width 4D=192)

The rows are the source types. The columns are the singular set, the function $h_u$ whose zeros are the source's $\tau_u$, and the count on $D$ (N = 1024).

| Source | Singular set of the input | $h_u$ | Count on $D$ |
|---|---|---|---|
| tanh in block $b$, unit $j$, position $t$ | $z\in i\pi(\mathbb Z+\tfrac12)$ | $\cosh z_u(\tau)$, entire in $z$ | 2·192·32·1024 = 12 582 912 |
| softmax denominator, block $b$, row $t$ | $s=0$ | $s_u(\tau)=\sum_{j\le t}e^{S_{tj}(\tau)-m_0}$, with $m_0$ fixed at θ (l2fast.py lines 64–72) | 2·32·1024 = 65 536; row 0 is a single exponential with no zero, so 2 048 have $r_u=0$ [exact] |
| LayerNorm variance (LNa0, LNm0, LNa1, LNm1, LNf), position $t$ | $\mathrm{var}+\epsilon=0$, $\epsilon=10^{-6}$ | $\mathrm{mean}(c^2)+\epsilon$ | 5·32·1024 = 163 840 |
| **Total** | | | **12 812 288** (12 512 per sequence; 25 624 576 on $F$) |

**Layer order** (upstream to downstream): LNa0 → smx0 → LNm0 → tanh0 → LNa1 → smx1 → LNm1 → tanh1 → LNf.
- `head` and `hb` come after LNf (yardstick_seq.py line 70), so no $r_u$ depends on them [exact].
- LNa0's input is linear in $\tau$, so $h_u$ is quadratic there, with conjugate roots of modulus $\sqrt{C/A}$ (series.py lines 69–73) [exact]. This is a closed-form check of the Newton step.

## 3. Computing $\tau_u$, $r_u$, $\nabla r_u$ (port of l2bar.py `sources()`, lines 46–90, to this model; torch, float64/complex128)

1. **Discs, layer by layer [exact; Theorem 3's definition, BEST_STEP line 56].** Each (sequence, position) carries $\rho$, the smallest $|\tau_v|$ over the upstream sources, starting at ∞. The rules follow the graph:
   - every LayerNorm and linear map mixes all features at a position, so one scalar per position suffices;
   - LN at $(n,t)$: its disc is $\rho_h(n,t)$;
   - softmax row $t$: its disc is the minimum of $\rho$ over the query at $t$ and the keys and values at $s\le t$ (a prefix minimum);
   - after each operation, $\rho\leftarrow\min(\rho,|\tau_u|)$, and the residual stream takes the minimum.

   This gives every source its own upstream disc, not a global one, so each $r_u$ is Theorem 3's own.
2. **Guess and screen [truncation: the Taylor series of each $h_u$ at order $K_g=16$, a parameter; it only chooses starting points and candidates, and the accepted $\tau_u$ never comes from it].**
   - The series is series.py's Cauchy-product pass (lines 54–121), adapted to record the series of $h_u$:
     - the variance (line 68);
     - the denominator $s$ (line 91);
     - the tanh pre-activation $z$ (line 112).
   - **Screen:** $s_{\rm lb}(u)$ is the smallest $s$ with $\sum_{k=1}^{K_g}|a_k|s^k=\delta_u$. Here $\delta_u$ is $h_u(0)$ for LN and softmax, and $\sqrt{z_0^2+\pi^2/4}$ for tanh. It is a lower bound on $|\tau_u|$ [exact for the full series; truncation: the tail beyond $K_g$ is dropped].
   - **Candidates:**
     - every $u$ with $s_{\rm lb}<1.02\,U$, where $U$ is the smallest Newton-verified $|\tau|$ among the 64 smallest $s_{\rm lb}$;
     - every $u$ that can enter the smoothing set $A$ of §6.
   - **Newton seeds:** up to 3 nearest roots of the order-$K_g$ polynomial inside 0.9 of the source's disc. For tanh, the equations are $z(\tau)=i\pi/2$ and $z(\tau)=3i\pi/2$; the conjugates follow from the real coefficients. Roots near the edge of the disc are partial-sum artefacts (Jentzsch, quoted).
3. **Newton on the network [the exact $h_u$].**
   - Each candidate's sequence gets a complex forward pass at $\theta+\tau d$, with its own $\tau$ per row: $Wx+\tau(dW\,x)$, and the same for `emb`/`pos`.
   - $h_u'$ comes from a central difference with $\delta=10^{-7}\max(1,|\tau|)$ (l2bar.py lines 61–62).
   - **Stop rule:** $|\Delta\tau|<10^{-13}\max(1,|\tau|)$ and $|h_u(\tau)|\le10^{-12}|h_u(0)|$, at most 40 iterations (l2bar.py lines 57–66).
   - **Accepted** only if $|\tau|$ is strictly inside the disc and the branch check passes.
   - An unconverged candidate whose $s_{\rm lb}$ is below the accepted minimum makes the evaluation **fail**: the point is not accepted and no number is reported for it.
4. **Branch check.**
   - torch's `sqrt` takes the principal branch, but $\theta+\tau d$ needs the continuation along $[0,\tau]$.
   - For every accepted $\tau_u$ in $A$ or at an end point, the candidate's sequence is evaluated at 32 points along the segment. Every LayerNorm's $\mathrm{var}+\epsilon$ must keep its unwrapped phase inside $(-\pi,\pi)$; otherwise the point is recomputed with the tracked sign.
   - l2fast.py line 107 states this check as a comment only.
5. **Guard against a missed nearer zero [exact up to a checked quadrature; argument principle, quoted].**
   - At every accepted point: complex forward passes of all of $D$ at $M=512$ points on $|\tau|=0.98\,\rho^*$ ($\rho^*=1/m$), tracking the branch along the circle, with a winding number for every source.
   - It is valid because every $h_u$ is analytic on $|\tau|\le0.98\rho^*$, since that is below every disc.
   - **$M$ is adequate** if every phase increment is below $\pi/2$; otherwise $M$ is doubled, up to 4096.
   - **Pass:** every winding number is 0.
   - **The annulus up to $1.02\rho^*$:** a source with winding > 0 there must already be in the Newton set. For each sequence holding such a source, every source downstream of it in that sequence is also solved by Newton, from its own series roots. This covers the LayerNorm zeros created next to a pole (H1, §5).
6. **Gradient [exact under (S); BEST_STEP line 131].**
   - $\nabla r_u=-\mathrm{Re}(\overline{\tau_u}\,\partial\tau_u/\partial d)/|\tau_u|^3$, with $\partial\tau_u/\partial d=-(\partial h_u/\partial d)/h_u'(\tau_u)$.
   - For a weighted sum $\sum_uw_u\nabla r_u$ over $A$: one real backward pass of $\mathrm{Re}\sum_uc_uh_u$, with $c_u=w_u\overline{\tau_u}/(|\tau_u|^3h_u'(\tau_u))$.
   - At end points the gradients of the active sources are computed one by one, in batches.
7. **Validation** (`validate_srcR.py`, its own process):
   - (a) LNa0: Newton against the closed-form roots, to $10^{-10}$ relative;
   - (b) Euler, $\nabla r_u\cdot d=r_u$ (Theorem 3.1), to $10^{-8}$ relative at every gradient of Phase A;
   - (c) a finite difference of $r_u$ for the attaining source along 3 random unit directions, $h=10^{-6}|d|$, at $d_{\rm SOAP}$, at the rescaled pcg2 start and at each end point, to $10^{-5}$ relative;
   - (d) Newton residuals logged;
   - (e) 100 random accepted sources recomputed from order-24 seeds, to $10^{-10}$.

## 4. Cross-check against the root test (Phase A; the 1a numbers in F10/F12)

- **Points:**
  - $d_{\rm SOAP}$ on $D$ and on $F$: $\hat\rho$ 2.560/2.447 and 2.618/2.451 at orders 24/32;
  - the `lbmin` start: 1.0125/0.9184;
  - the pcg2 start: 0.8389/0.8394;
  - the three 1a check-1 points: 0.207/0.201, 0.208/0.204 and 0.210/0.202 (run.log lines 31–42).
- **Pass:**
  - $|\rho_{\rm src}/\hat\rho_{32}-1|\le0.10$ at every point;
  - $\le0.03$ at the pcg2 start, where orders 24 and 32 agree to 0.06% (F12).

  10% covers the estimator's drift (4–9%, F10, F12) and the H1 margin.
- **A failure stops the run:** Phase B does not start until it is explained (a missed zero, a branch error, or G′).
- For A1-T-rootlin, the linearised rates (series.py) are reported next to the exact $r_u$ of the top sources. No conclusion is drawn here.

## 5. G′, and points on the boundary

- **Test at every attaining source,** and at every active source of the end points. On that sequence, $\hat Y$ is evaluated on circles $|\tau-\tau_u|=\varepsilon|\tau_u|$, $\varepsilon\in\{10^{-2},10^{-3},10^{-4}\}$, with $M=64$ and the branch tracked.
  - **Pole type** (tanh, softmax): the residue is estimated as $\oint\hat Y\,d\tau/2\pi i$.
    - "Removable" if $|{\rm res}|\le10^{-8}\max|\hat Y|\,\varepsilon|\tau_u|$ at all three $\varepsilon$ and $\max|\hat Y|$ stays bounded (it changes by less than 2× across $\varepsilon$).
    - "Genuine" if the residue is stable and non-zero.
  - **LayerNorm** (branch point): monodromy. "Genuine" if one loop changes $\hat Y$ by at least $10^{-6}\max|\hat Y|$.
  - **G′ holds at a point** if some attaining source is genuine. Then the radius is exactly $1/m$ (Theorem 3.3).
- **H1. A hazard derived for this contract.** It is not audited and it is in neither BEST_STEP nor `theory/`. It goes to `theory/inbox/` as its own submission, and nothing rests on it until it is merged. Here it is only predicted and tested.
  - In this model every read of the residual stream $h$ goes through the LayerNorm without parameters, $c/\sqrt{{\rm mean}(c^2)+\epsilon}$.
  - Suppose $h$ has a simple pole at $\tau_*$ with centred residue $p$, ${\rm mean}(p^2)\ne0$. Then $LN(h)=\pm(p+(\tau-\tau_*)q)/\sqrt{{\rm mean}((p+(\tau-\tau_*)q)^2)+\epsilon(\tau-\tau_*)^2}$, which is analytic at $\tau_*$.
  - tanh poles (through `w2`) and softmax-denominator zeros (through `o`) enter $h$ only as such poles. So generically they are **removable singularities of every output, and G′ fails wherever such a source attains $m$**. BEST_STEP then gives only $S\subseteq R$.
  - Each such pole also creates zeros of the next LayerNorm's $\mathrm{var}+\epsilon$ at about ${\rm rms}(p)/{\rm rms}(q)$ from $\tau_*$. That is about 0.1, or about 4% of $|\tau_*|$ at $d_{\rm SOAP}$ [estimate from the init scales]. These zeros are genuine branch points. One inside $|\tau|<|\tau_*|$ is a Theorem 3 source, found by step 5.
- **Branch point on the boundary** (an LN source active at an edge point): the point's membership in R is not decided (BEST_STEP lines 59 and 186).
  - The best value is unaffected: under G′, $\inf_RJ=\inf_SJ$, since $\{m\le1\}$ is the closure of $S$ (Theorem 3.1) and $J$ is continuous [exact].
  - The point is labelled as in §1. This does not block anything.

## 6. The edge solve (Phase B)

- **Problem:** $\min L_D(\theta+d)$ over $S$.
- **Method:** a barrier, as in l2bar.py (lines 93–97 and 118–128), but on the maximum: the sum of $-\log(1-r_u)$ over 12.8 M sources would need every source's gradient at every iteration.
  - $\Phi_\mu=L_D-\mu\log(1-m_\kappa)$, with $m_\kappa=\kappa^{-1}\log\sum_{u\in A}e^{\kappa r_u}$ and $A=\{u:r_u\ge m-40/\kappa\}$ [truncation: terms below $e^{-40}$ dropped].
  - $m\le m_\kappa\le m+\log|A|/\kappa$, so a finite $\Phi_\mu$ means $m<1$: **every iterate is feasible** [exact].
  - **Schedule:** $\mu_j=10^{-2-j}$ for $j=0..6$, with $\kappa_j=10/\mu_j$. These are solver devices; only the limit $\mu\to0$ is the object (Fiacco–McCormick, quoted, local). The result is judged only by E1–E3, which use none of them (charter §5.4 is not touched).
- **Solver:**
  - a hand-written two-loop L-BFGS with history 20 and Armijo backtracking ($c_1=10^{-4}$);
  - a trial with $m_\kappa\ge1$, or a failed $r$ evaluation, is rejected and the step is halved;
  - a curvature pair is skipped if $s\cdot y\le10^{-12}|s||y|$;
  - torch's strong-Wolfe search is not used: in 1a it left R within its first block (F12).
- **Stop rules:**
  - each stage stops at $|\nabla\Phi_\mu|\le10^{-6}|\nabla L_D(\theta)|$, or when $\Phi$ falls by less than $10^{-13}$ over 5 iterations, or at 100 iterations;
  - at most 700 iterations and 1 h of wall time per start.
- **Starts** (1a tensors):
  - 0;
  - $d_{\rm SOAP}$;
  - the `lbmin` start and the pcg2 start, rescaled by $0.95/m$ when $m\ge0.95$ [exact, Theorem 3.1].

  Phase A also rescales the three check-1 points to $m=0.95$ and evaluates $L_D$, $L_F$ and a confirming root test for each (A1 item 3). The lowest becomes a 5th start only if its $L_D$ is below that of every start.
- **End checks:**
  - **E1:** $m<1$; the guard of §3.5 passes; the root test at 24/32 at the end point is reported.
  - **E2, interior** (Theorem 6.1, necessary): $m\le1-10^{-3}$ and $|\nabla L_D|\le10^{-4}|\nabla L_D(\theta)|$.
  - **E3, edge** (Theorem 8.1; under G′ failure it is the KKT condition of the problem on $S$, with Mangasarian–Fromovitz holding by homogeneity, BEST_STEP line 140):
    - the active set is $A_e=\{r_u\ge m(1-10^{-5})\}$;
    - (S) is checked: $|h_u'|>0$; on that sequence the count between radii $(1\pm10^{-4})|\tau_u|$ is 2 (the conjugate pair only); the finite differences of §3.7(c) agree;
    - non-negative least squares gives $\lambda_u\ge0$ with $\nabla L_D\approx-\sum\lambda_u\nabla r_u$;
    - **pass:** relative residual $\le10^{-3}$, and $\nu=\sum\lambda_u$ agrees with $-\nabla L_D\cdot\bar d$ to $10^{-3}$ (Theorem 8.2). The barrier's own estimate $\mu w_u/(1-m_\kappa)$ is reported next to it.
  - **head/hb:** no $r_u$ depends on them, so E3 needs $\nabla_{\rm head,hb}L_D=0$. Report its relative size, and the run-off $|\Delta{\rm head}|$, $|\Delta{\rm hb}|$ as in 1a. CE has no penalty, so a best step may not exist (BEST_STEP line 184).
  - **Losses:**
    - $L_D$ and $L_F$, and the decreases on $D$ and on $F$;
    - the ratio of the two decreases. That is the sufficiency item of A1 line 40, against the 5%/10% that 1a named (contract v5 line 214, for the owner to confirm);
    - $m$ on $F$, for information.
  - **Ties** (§5.1): the spread in loss and in $d$ across the starts is reported, with no threshold.

## 7. Predictions (blind, written before any run; 1 seed, 1 state)

The rows are the predicted quantities. The columns give the prediction, with its range or probability, and its basis.

| # | Quantity | Prediction | Basis |
|---|---|---|---|
| P1 | sources on $D$ | 12 812 288 (2 048 with $r_u=0$) | the code [exact] |
| P2 | $1/m$ at $d_{\rm SOAP}$ on $D$ / on $F$ | 2.42 (2.25–2.60) / 2.41 (2.25–2.60) | F10 order 32, drifting down |
| P3 | the layer attaining $m$ at $d_{\rm SOAP}$ | tanh1, or an LN downstream of a tanh1 pole (80%) | F10 linearised top source tanh1 0.396 |
| P4 | $1/m$ at the pcg2 start | 0.84 (0.81–0.87) | F12, stable |
| P5 | $1/m$ at the `lbmin` start | 0.89 (0.83–0.95): outside R | F12, 24→32 drift |
| P6 | $1/m$ at the check-1 points | 0.20 (0.18–0.215) | run.log lines 31–42 |
| P7 | G′ at an attaining source | pole type: removable (90%); LN: genuine (90%) | H1 (unaudited) |
| P8 | validation (a)–(e) and the guard | pass (85%) | l2bar FD and Euler checks to 1e-9 (BEST_STEP line 199) |
| P9 | the edge active at all 4 end points | 90% | 1a branch (b); BEST_STEP §9 |
| P10 | lowest $L_D$ found | 2.70 (2.55–2.85); a decrease of 0.34 | 1a starts outside R: pcg2 2.879, `lbmin` 2.831 |
| P11 | $L_F$ there | 2.965 (2.90–3.05); a decrease of 0.08 (0.0–0.15); sufficiency fails (95%) | F11/F12: $D$ overstates $F$ by 73–96% |
| P12 | E3 passes | at ≥2 of 4 starts (55%) | BEST_STEP §9: no converged capped optimum in 196 weights |
| P13 | spread of end $L_D$ across starts | 0.02–0.15 nats | 1a run-off, ties |
| P14 | $\nabla_{\rm head,hb}$ at E3-passing points | ≤1e-4 relative (80%) | E3 |
| P15 | $\hat\rho$ at the end points, orders 24/32 | 0.95–1.10 | estimator drift, H1 |
| P16 | wall time | Phase A 15 min (10–30); Phase B 1.7 h (0.8–4) | §9 |

**What each outcome changes next:**
- **O1:** G′ and E2 or E3 pass, at the lowest point. That point gets the $d^*$ label. Next: the stage-2 contract, and the owner decides on the other states and seeds.
- **O2:** G′ fails at the active sources (H1 confirmed). The point is a stand-in on $S$. Next: H1 goes to `theory/inbox/`, and the owner decides on an audited extension of Theorem 3 (removable sources do not bound the discs; continuation past them) in contract v2.
- **O3:** the cross-check, the validation or the guard fails. Phase B does not run; the bug is found first.
- **O4:** E3 fails at every start. The point is "lowest found (stand-in)", and the residuals are reported. Next: change the solver (the radial map $z/\sqrt{1+m(z)^2}$, l2fast.py lines 154–156).
- **O5:** an interior stationary point is found. It is compared with the edge points under §1.
- **O6:** sufficiency fails. The owner decides on the $N=2048$ rerun (A1 line 110).

## 8. Points where BEST_STEP does not decide

1. **G′ in this architecture (H1). This blocks the $d^*$ label at affected points.** Theorem 3.3 needs G′, and §8 (line 185) lists it as not proved beyond one hidden layer of tanh. If H1 holds, R is not given exactly by any statement in BEST_STEP when a pole-type source attains $m$.
2. **A branch point on the boundary:** membership is undecided, but the value is not affected (§5). This does not block.
3. **Existence with CE and no penalty** (line 184): `head`/`hb` are not limited by R. This damages the result only if $L_D$ keeps falling while |head| grows (P14 tests it).
4. **Continuity of $r_u$:** Theorem 3's layer-by-layer $r_u$ can jump when an upstream zero crosses it. That breaks (S)'s hypothesis locally, and E3 reports it.
5. **Sufficiency:** Theorems 6–8 are necessary conditions only (line 188). The label rests on them plus being the lowest of the starts.

## 9. Cost and compute

**Measured bases** (1a `run.log`):
- the series of the outputs on $D$: 1.4 s at order 24 and 2.1 s at order 32 (lines 31, 33);
- one $L_D$ plus gradient: about 0.064 s (lines 24–32: 28 evaluations and one 1.4 s root test in 3.2 s);
- the whole pilot: 94 s (line 55).

**Assumption:** a complex forward pass costs about 4× a real one, about 0.085 s on all of $D$. The smoke test replaces these estimates by measured times.

The rows are the cost items; the columns give the expected and the worst case.

| Item | Expected | Worst |
|---|---|---|
| One $r$ evaluation on $D$: series to $K_g=16$, 0.6 s (the 1.4 s scaled by $(16/24)^2$); screen 0.1 s; Newton on 256 candidates × 8 iterations, about 1 s (worst 4096 × 40, 80 s); gradient and branch checks, about 1 s | 3 s | 85 s |
| Guard (2 circles × 512 complex passes) | 87 s | 700 s (M = 4096) |
| **Phase A:** 9 points × (r + guard), 18 finite-difference evaluations, G′ tests, validation | 15 min | 2 h |
| **Phase B, per start:** 280 iterations × about 1.3 evaluations × 4 s, plus 8 one-circle guards | 25 min | 1 h cap + guards |
| **Phase B, 4 starts** | about 1.7 h | about 5 h (hard abort) |

**Smoke test, the same code path, first** (both phases): $N=64$, $N_F=128$, $M=64$, 2 stages × 5 iterations, starts 0 and $d_{\rm SOAP}$, one guard, one G′ test, one finite-difference direction, the validation. Under 5 min. It reports:
- the time per evaluation;
- the candidate count and $|A|$;
- the peak GPU memory;
- the projected time of each phase, expected and worst.

If the projection is over 3 h, Phase B does not start, and the projection goes to the owner.

**Memory and disk caps:**
- GPU memory at most 40 GB, otherwise abort. The $h_u$ series on $D$ take 1.7 GB, in chunks of 256 sequences.
- Disk at most 2 GB, expected under 0.5 GB: no full coefficient arrays, only the root-test norm vectors.

**Compute:**
- one login node, through `runq.sh`, after `check_repro.sh` prints `REPRO OK` on that node;
- the smoke test and Phase A are short login-node runs, which the owner allows;
- **Phase B is projected over 1 h, so it needs the owner's explicit yes**;
- no Slurm.

## 10. Provenance, outputs, commands

**Wrapper:** `bench/run_a1s1b.sh`, built on `run_a1s1a.sh`:
- it never mixes runs (lines 8–9);
- it aborts on a dirty `bs_optimizer/` tree (line 34);
- it aborts unless the `check_repro` log of the node shows end/floor 1.3642 (lines 36–37). It writes that log's `REPRO OK` line and the dtypes (float64/complex128) into `provenance.txt` (1a suggestion, A1 line 145);
- md5s are recorded for `run_a1s1b.sh`, `a1s1b.py`, `srcR.py`, `validate_srcR.py`, `series.py`, `rootR.py`, `stepgap.py`, `bso.py`, `yardstick_seq.py` and `soap.py`;
- the md5s of the 1a inputs are checked against the 1a manifest, and the wrapper aborts on a mismatch:
  - `theta_150` 9fd7c960…, `d_soap` 6c6fbf1a…, `start_lbmin` 1cbad90a…, `start_pcg2` 11784225…;
  - the check-1 points 071811b0…, 369a8958… and 66fe2cde…;
- the import subset check (lines 49–57), and START/END blocks that must be identical (lines 59–64);
- `A1S1B OK` only when every program exits 0.

`l2bar.py`, `l2fast.py` and `tf_check.py` are not imported (numpy/scipy, and they set the default dtype). The md5 of `l2bar.py`, 1f8e0722…, is recorded as the source the code was adapted from.

**Outputs:** `$YOUT/` holds:
- `run.log`, `validate.log`, `provenance.txt`;
- `results.json`, with every number and a manifest;
- `tensors/`: end points and stage ends;
- `src/`: for each point, its attaining and active sources (layer, sequence, position, unit), with $\tau_u$, $r_u$, $h_u'$, the residual, the guard verdict and the G′ verdict;
- `coeffs/`: the root-test norm vectors.

**Commands** (inputs from `$SCRATCH/hn_logs/bso_A1s1a_pilot`):
1. `./check_repro.sh` must print `REPRO OK`.
2. Smoke test: `./runq.sh A1s1b_smoke env YLOSS=ce YSEED=5 YLR=0.025 YK=600 YSTATE=150 YN=64 YNF=128 YKG=16 YM=64 YMU=2 YITERS=5 YPHASE=AB YIN=$SCRATCH/hn_logs/bso_A1s1a_pilot YOUT=$SCRATCH/hn_logs/bso_A1s1b_smoke bash run_a1s1b.sh`
3. Phase A: the same with `YN=1024 YNF=2048 YM=512 YPHASE=A YOUT=$SCRATCH/hn_logs/bso_A1s1b_A`.
4. Phase B, after the owner's yes: `YPHASE=B YMU=7 YITERS=700 YOUT=$SCRATCH/hn_logs/bso_A1s1b_B`. It aborts unless Phase A passed.

## 11. Tolerances

- **Already approved (1a):** interior gradient $10^{-4}$; radius stability 5%, which now applies to the root-test cross-check only.
- **New, for the owner to approve:**
  - cross-check 10% (pcg2: 3%);
  - E3 residual $10^{-3}$, and $\nu$ $10^{-3}$;
  - active set $10^{-5}$;
  - interior margin $10^{-3}$;
  - Euler $10^{-8}$; finite differences $10^{-5}$;
  - Newton $10^{-13}$ / $10^{-12}$;
  - guard radius 0.98, with phase steps below $\pi/2$;
  - residue $10^{-8}$; monodromy $10^{-6}$.

## Lookups (WORKER_GUIDE §4, lines 75–83)

- **Theory relied on:**
  - BEST_STEP Theorem 1 (lines 42–45);
  - Theorem 3: the definition of $\tau_u$ (line 56), items 1–3 (lines 57–59), the proof (line 61);
  - (O) (line 84), and Theorem 5 (lines 90–96);
  - Theorem 6.1 (line 121);
  - condition (S) (line 131), and Theorem 8 with Mangasarian–Fromovitz by homogeneity (lines 133–140);
  - §8 (lines 184–188);
  - §9, transformer (line 199);
  - the LayerNorm with $\epsilon$ in the networks of §2 (line 35).

  Quoted classical results: the argument principle; Fiacco–McCormick barrier convergence; Jentzsch's theorem; KKT.

  New mathematics: **H1 (§5), to be submitted to `theory/inbox/`; nothing rests on it before it is merged.** The disc propagation and the screen bound follow from Theorem 3's definition and the triangle inequality [exact].
- **Facts used:** F10 (lines 267–278), F11 (lines 280–298), F12 (lines 300–314), F13 (lines 316–321), and their common provenance (lines 252–265). All are preliminary (1 seed, 1 state).

  **Facts this task will produce:** exact $r_u$ at SOAP's step on $D$ and $F$ (to `knowledge/inbox/`); the G′ verdicts; the edge-solve outcome (to `active/inbox/`). All preliminary.
- **Tried before:**
  - C9, the root test as the edge, closed: here it is a cross-check only;
  - 1a, branch (b), with every iterate checked only every 25 iterations: here every iterate is feasible by construction;
  - l2bar.py on a 196-weight model with 72 sources: here there are 82 144 weights and 12.8 M sources, and the barrier is on the smoothed maximum;
  - A1-T-rootlin, coordinated: it receives the exact $r_u$ next to the linearised rates.
- **Movement history checked:** A1 (STATUS.json line 10) and A1-T-asym (line 11). This is a new stage with new evidence, not a stuck loop.
- **Code consulted:**
  - yardstick_seq.py lines 36–70;
  - series.py lines 54–121;
  - l2bar.py lines 19–128;
  - l2fast.py lines 64–83, 107, 128–129, 154–156;
  - rootR.py; run_a1s1a.sh lines 8–64; runq.sh; check_repro.sh line 8;
  - the 1a `run.log` lines 16–55, and the `results.json` manifest;
- **Rules consulted:**
  - charter §2 (lines 19–22), §4 (line 42), §5.4 (line 52), §6 (lines 62–72), §9 (lines 234–238 and 275);
  - USER_RULES B2 (line 63), D2 (line 98), A9 (lines 35–43);
  - the 1a contract v5: names (lines 59–64), provenance (lines 117–140), cost (lines 154–173), tolerances (lines 208–214).
