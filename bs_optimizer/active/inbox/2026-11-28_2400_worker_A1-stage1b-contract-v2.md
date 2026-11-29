# A1 stage 1b: contract v2 (worker submission, 2026-11-28)

**Status:** not audited. Nothing runs before PASS from all four admins and the merge of H1 v2. Phase B also needs the owner's yes (§9).

**v2 applies every item of three audits:**
- **closed** (`active/audits/s1b_v1_closed.md`): fixes 1–4, N3, N4;
- **knowledge** (`active/audits/s1b_v1_knowledge.md`): fixes 1–4 (R-H12a–c, R-S2), and improvements 1–4;
- **theory** (`active/audits/s1b_H1_theory.md`): F0–F4, through H1 v2.

**Inputs:**
- `theory/inbox/2026-11-28_2345_worker_A1-1b-H1-removable-sources-v2.md`, md5 81e0fbfe6fd667464dee345c37e33f13 (**R rests on it; it must be merged first**);
- the predictions `active/inbox/2026-11-28_2400_worker_A1-stage1b-predictions.md`, md5 c3228b8ab0cc4d61bbb97d52e1ebc988 (pinned, §10);
- BEST_STEP md5 3840590332a7191c9955fa8656912262 (its line numbers are cited).

v1 (md5 819f70b0…) stays as it was.

## 0. R-H0: what the theory gives exactly, and what it does not decide

The rows are the quantities this contract computes. The columns give the statement that gives each one exactly, and how it is computed here; a quantity the theory does not decide is measured, with its prediction.

| Quantity | Exact statement | How it is used here |
|---|---|---|
| The edge of R along $d$ | H1 v2 E1: $\{\hat m<1\}\subseteq R$, with no hypothesis. E2: equality up to the boundary when an LNf source attains, if ${\rm head}\cdot\bar h\ne0$. Inner LNs: a conjecture, decided per point by monodromy | computed: $\hat m$ by Newton, certified by argument-principle counts (H1 v2 §4) |
| Theorem 3's $m$ | BEST_STEP Theorem 3 (line 56); a lower bound on the radius, Theorem 3.2 (line 58) | computed and reported; it is not the constraint |
| $\nabla\hat r_u$ | (S) formula (line 131), via H1 v2 §3.6 | computed; finite differences and Euler as code checks |
| G′ at a source | tanh/softmax: removable (H1 v2 Corollary). LNf: genuine (E2). Inner LN: **not decided by the theory** | decided only by the §5 residue and monodromy tests |
| (S) at a point | **not decided** (BEST_STEP line 185) | checked numerically (§6, E3) |
| Boundary membership | LNf zeros: E3 (in R for simple zeros, not in R for higher odd orders). Inner LN: **not decided** (line 186) | a label only; the value is unaffected (H1 v2 §3.5) |
| The best value / step | BEST_STEP §4 and Theorem 5 define it. Theorems 6–8 are necessary conditions only (line 188). Which local minimum is reached is **not decided** | computed: min $L_D$ on $\{\hat m<1\}$ from 4 starts, checked by E2/E3 |
| Existence (CE, no penalty) | **not decided** (line 184) | the run-off of head/hb is reported |
| The root-test values | the Darboux prediction from the computed $\hat\tau_q$ and $C_q$ (H1 v2 §4), [truncation: leading term] | a cross-check only; never the edge; never blocks |
| Whether D stands for the data | **not decided by the theory**; it is a charter §2 criterion | measured, with the tolerance in §11 |
| $L_F$, the losses, the cost | not theory quantities | measured |

## Restatement

- **Goal** (charter §1): an optimizer that beats SOAP on accuracy per flop, reached through the best step.
- **Reference** (charter §2): the lowest loss of the summed series inside R, on a set that stands for the data, with R exact.
- **Stage:** stage 1, part b. The reference at one state, with the edge searched.

## 1. Objects and names

- **State and data, as in 1a:**
  - CE, published SOAP rate 0.025, seed 5, $\theta_{150}$, $d_{\rm SOAP}$, from the pinned 1a tensors (§10);
  - $D$: 1024 sequences, seed 31001; $F$: 2048, seed 31002;
  - $J=L_D$, CE with no penalty; float64, and complex128 at complex $\tau$.
- **Objects:**
  - $\hat m(d)$ on $D$, and the region $\hat S=\{\hat m<1\}$. $\hat S$ lies inside R [exact, E1], and equals R up to the boundary under G′;
  - the lowest $L_D$ on $\hat S$ from the starts, with its optimality check;
  - $m$ (Theorem 3), reported alongside.
- **Names:**
  - "**$d^*$** (1 seed, 1 state, preliminary; necessary conditions only)", only when all hold:
    - the lowest end point;
    - E1, and E2 or E3 (§6);
    - (S) and G′ at its active sources, by the §5 tests;
    - **D stands for the data** (§11).
  - If all of those hold except the last: "**$d^*$ on D (stand-in)**".
  - If G′ is not shown at an active source (inner-LN monodromy inconclusive): "**lowest found in $\{\hat m<1\}$ (stand-in; a subset of R)**".
  - Otherwise: "**lowest found (stand-in)**".
  - **Edge labels** (H1 v2 E3):
    - "edge point in R" for a simple LNf zero;
    - "edge point not in R; limit of R" for an LNf zero of higher odd order, or for poles only;
    - "membership undecided (BEST_STEP §8)" for an inner LN.

## 2. Sources (yardstick_seq.py lines 36–70)

- **tanh:** 2·192·32·1024 = 12 582 912. Singular set $z\in i\pi(\mathbb Z+\frac12)$; the function is $\cosh z$.
- **Softmax rows:** 2·32·1024 = 65 536. Row 0 has no zero [exact]; $m_0$ is fixed at θ (l2fast.py lines 64–72).
- **LayerNorm** (LNa0, LNm0, LNa1, LNm1, LNf): 5·32·1024 = 163 840. The function is ${\rm mean}(\bar h^2)+\epsilon$, $\epsilon=10^{-6}$.
- **Total:** 12 812 288 on $D$ (25 624 576 on $F$).
- **Layer order:** LNa0 → smx0 → LNm0 → tanh0 → LNa1 → smx1 → LNm1 → tanh1 → LNf.
- `head` and `hb` come after LNf [exact]. LNa0 is quadratic in $\tau$, with roots of modulus $\sqrt{C/A}$ (series.py lines 69–73) [exact], which serves as a closed-form check.

## 3. Computing $\hat\tau_u$, $\hat r_u$, $\nabla\hat r_u$ (H1 v2 §3–4; port of l2bar.py `sources()`, lines 46–90)

1. **Discs [exact].**
   - Each (sequence, position) carries the minimum $|\hat\tau_v|$ over the upstream LayerNorm sources.
   - Softmax rows use the prefix minimum over keys and values at $s\le t$.
   - Pole-type sources never bound a disc (H1 v2 §3.1).
   - Theorem 3's $m$ is computed with its own discs, for the report.
2. **Pole-type zeros** (the pole list) and **LayerNorm zeros** of the pole-cleared variance $N_u$:
   - **seeds:** Taylor roots at order $K_g=16$ inside 0.9 of the series disc, and $\tau_*+1/w$ next to each pole [truncations: seeds only];
   - **Newton** on the network: complex forward per row with $Wx+\tau(dW\,x)$; central difference $10^{-7}\max(1,|\tau|)$; stop at $|\Delta\tau|<10^{-13}\max(1,|\tau|)$ and residual $\le10^{-12}|h(0)|$; at most 40 iterations;
   - an unresolved candidate makes the point **fail** (no number is reported).
3. **Branch rule [exact]:** the phase of every $h_u$ is unwrapped along the path from 0, with steps $|\Delta\arg|<\pi/2$, refined otherwise (yardstick_seq.py line 58 takes the principal branch).
4. **Certified count, mandatory at every reported point** (H1 v2 §4, F3):
   - argument-principle counts on $|\tau|=(1\mp0.02)/\hat m$, for every position;
   - the zeros of $\cosh z$ and $s$ (the pole list, matched one to one with Newton);
   - the zeros of $N_u$ (the winding of $h_u$ plus $\sum2k_*$);
   - 0 inside, and the resolved count in the annulus;
   - sources with smaller discs are counted on their own sequence;
   - phase steps $<\pi/2$, with the number of points doubled up to 4096.

   This is what defines "nearest zero found". It replaces v1's optional guard.
5. **Gradient [exact under (S)]:** $\nabla\hat r_u=-{\rm Re}(\overline{\hat\tau_u}\,\partial\hat\tau_u/\partial d)/|\hat\tau_u|^3$. Sums over the smoothing set use one backward pass of ${\rm Re}\sum_uc_uh_u$.
6. **Code checks** (`validate_srcR.py`, own process; code correctness, not tolerances of a measurement):
   - (a) LNa0 against the closed form, $10^{-10}$;
   - (b) Euler $\nabla\hat r_u\cdot d=\hat r_u$, $10^{-8}$;
   - (c) a finite difference along 3 unit directions at $d_{\rm SOAP}$, the rescaled pcg2 start and the end points, $10^{-5}$;
   - (d) the Newton residuals;
   - (e) 100 sources recomputed from order-24 seeds, $10^{-10}$;
   - (f) $1/\hat m\ge1/m$ at every point (E1).

## 4. Cross-check against the root test (Phase A)

- **The reference values are read from the pinned 1a `results.json`** (md5 b4d0304246309797baa13dc571fe59bc) and the norm vectors from `coeffs/` checked against its manifest, never retyped. The points: $d_{\rm SOAP}$ on $D$ and $F$, the `lbmin` and pcg2 starts, and the three check-1 points.
- **The comparison:** the Darboux prediction of the order-24/32 root test and of the norms $n_k$ ($k\ge12$), from the computed LNf zeros and $C_q$ (H1 v2 §4), against the saved values. No band is used. An inner-LN attaining zero gets no prediction, and the comparison is reported only.
- **A disagreement** is explained in this order (R-H2b): (1) the estimator (finite $K$, the dropped Darboux terms, the window and the fit); (2) the object (the outputs' series); (3) a bug.
- **If the exact-side checks of §3.4–3.6 pass at that point, the disagreement is recorded as a property of the estimator (F10, F12, C9). It does not block Phase B, and no study of the estimator is opened (C9's scope)** (closed fix 1).
- The linearised rates are reported next to the exact $\hat r_u$ for A1-T-rootlin, with no conclusion drawn.
- At the rescaled check-1 points the root test is a cross-check only. It gates nothing (closed N3).

## 5. G′

- **G′ is decided only by these tests, never by agreement with the root test** (closed fix 2). On the source's sequence, the outputs are evaluated on circles $|\tau-\tau_u|=\varepsilon|\tau_u|$, $\varepsilon\in\{10^{-2},10^{-3},10^{-4}\}$, with the branch tracked.
  - **Pole type:** the residue $\oint\hat Y\,d\tau/2\pi i$ and $\max|\hat Y|$. Removable is predicted exactly by the Corollary; the test confirms it.
  - **LNf:** ${\rm head}(\hat\tau)\bar h(\hat\tau)\ne0$ decides it exactly (E2). Monodromy is reported as well.
  - **Inner LN:** monodromy. A non-trivial result proves genuine; a trivial one is inconclusive (§1 names).
- **Under no outcome is a root-test radius, or its agreement with anything, used as the edge of R or as a stand-in for it.** Any change to the definition of the edge comes only through an audited `theory/` statement (closed fix 2).

## 6. The edge solve (Phase B)

- **Problem:** $\min L_D(\theta+d)$ on $\hat S$.
- **Barrier:** $\Phi_\mu=L_D-\mu\log(1-\hat m_\kappa)$, with $\hat m_\kappa=\kappa^{-1}\log\sum_{u\in A}e^{\kappa\hat r_u}$ and $A=\{\hat r_u\ge\hat m-40/\kappa\}$ [truncation: terms below $e^{-40}$].
  - $\hat m\le\hat m_\kappa$, so **every iterate is feasible** [exact].
  - Schedule: $\mu_j=10^{-2-j}$, $j=0..6$, with $\kappa_j=10/\mu_j$. These are solver devices; the result is judged by E1–E3 only (Fiacco–McCormick, quoted).
- **Solver:**
  - a two-loop L-BFGS (history 20) with Armijo backtracking ($c_1=10^{-4}$);
  - a trial with $\hat m_\kappa\ge1$, or a failed evaluation, is rejected and the step halved;
  - an $(s,y)$ pair is skipped if $s\cdot y\le10^{-12}|s||y|$;
  - not torch's strong-Wolfe, since in 1a it left the root-test R (an estimate) within its first block (F12).
- **Stop rules:** each stage at $|\nabla\Phi_\mu|\le10^{-6}|\nabla L_D(\theta)|$, or a decrease below $10^{-13}$ over 5 iterations, or 100 iterations. At most 700 iterations and 1 h per start.
- **Starts:**
  - 0;
  - $d_{\rm SOAP}$;
  - the `lbmin` and pcg2 starts, rescaled by $0.95/\hat m$ when $\hat m\ge0.95$ [exact, homogeneity];
  - a 5th start: the lowest-$L_D$ rescaled check-1 point from Phase A, only if its $L_D$ is below every other start's. It is taken from Phase A's `tensors/` by its manifest md5 (§10).
- **E1:** $\hat m<1$ with the certified count; the root test is reported with its Darboux prediction.
- **E2, interior** (Theorem 6.1): $\hat m\le1-10^{-3}$ and $|\nabla L_D|\le10^{-4}|\nabla L_D(\theta)|$.
- **E3, edge** (Theorem 8 via H1 v2 §3.6):
  - active set $\hat r_u\ge\hat m(1-10^{-5})$;
  - (S) checked: a simple zero; the count on the source's sequence between radii $(1\pm10^{-4})|\hat\tau_u|$ is 2; finite-difference continuity;
  - non-negative least squares for $\lambda_u\ge0$;
  - pass: residual $\le10^{-3}$, and $\nu=\sum\lambda_u$ against $-\nabla L_D\cdot\bar d$ to $10^{-3}$. The barrier's estimate of $\lambda$ is reported next to it.
- **head/hb:** report $|\nabla_{\rm head,hb}L_D|$ (E3 needs it to be 0) and the run-off, as in 1a.
- **Losses:** $L_D$, $L_F$, the decreases, the ratio of the decreases (§11), and $\hat m$ on $F$ for information. Ties: the spread across starts, with no threshold.

## 7. Predictions

The predictions are in `active/inbox/2026-11-28_2400_worker_A1-stage1b-predictions.md`, pinned (§10). They are P1–P17 and O1–O6.

Changes from v1:
- P3 is split: P3a is the attaining $\hat m$ source (LNf at a tanh1-pole position, 80%); P3b is Theorem 3's.
- P5 is now $1/\hat m$ = 0.87.
- P7 is split by source type: removable at 98%; LNf genuine at 98%; inner-LN monodromy at 90%.
- P9 is the Darboux comparison.
- P11's basis is relabelled (root-test estimates), and P12's basis reads "73–95%".

## 8. What BEST_STEP and H1 v2 do not decide

1. **G′ at inner-LayerNorm zeros** (a conjecture). This is the one open item that can change the value: if G′ fails, R is larger. It is decided per point by monodromy when the test is non-trivial. An inconclusive test blocks the $d^*$ label at that point only.
2. **(S) at a point:** this decides only whether the certificate applies.
3. **Existence** with CE and no penalty (line 184).
4. **Sufficiency** of Theorems 6–8 (line 188).
5. **Boundary membership at inner LNs:** a label only.

## 9. Cost and compute

**Measured bases** (1a `run.log`):
- the output series on $D$: 1.4 s at order 24 and 2.1 s at order 32 (lines 31, 33);
- $L_D$ plus gradient: 0.064 s (lines 24–32);
- the pilot: 94 s (line 55);
- assumed: a complex forward pass costs about 4× a real one, about 0.085 s on $D$.

The rows are the cost items; the columns give the expected and the worst case.

| Item | Expected | Worst |
|---|---|---|
| One $\hat m$ evaluation: series 0.6 s, screen 0.1 s, Newton on about 256 candidates plus the pole-seeded LN zeros about 1.5 s, gradient and branch about 1.5 s | about 4 s | 110 s |
| Certified count (2 circles × 512 complex passes, all positions) | 90 s | 700 s |
| Darboux prediction per point | under 1 s | — |
| **Phase A:** 9 points, finite differences, G′ tests, validation | 20 min | 2.5 h |
| **Phase B:** 4 starts × (280 iterations × 1.3 × 4 s + 8 one-circle counts) | about 2.2 h | about 5 h (hard abort) |

**Smoke test first** ($N=64$, $N_F=128$, $M=64$, 2 stages × 5 iterations, starts 0 and $d_{\rm SOAP}$). Under 5 min. Its outputs go to no inbox. If it projects over 3 h, Phase B does not start.

**Caps:** GPU memory at most 40 GB; disk at most 2 GB.

**Compute:**
- one login node, through `runq.sh`, after `REPRO OK`;
- the smoke test and Phase A are short login-node runs;
- no Slurm.

**The owner's yes for Phase B (closed fix 4).** The request states:
- (a) the Phase A G′ verdicts at the attaining sources of every point;
- (b) P7 and P13: whether the result will be a stand-in on $\hat S$, and whether D is expected to fail the criterion (95%), so that the likely name is "$d^*$ on D (stand-in)";
- (c) the measured Phase B projection;
- (d) the alternatives: run Phase B now; or first the $N=2048$ rerun (O6 of v1, A1 line 110), so that the label can be $d^*$; or wait for the theory admin's ruling on any inconclusive inner-LN monodromy.

## 10. Provenance, pinning, outputs, commands

**Wrapper:** `bench/run_a1s1b.sh`, built on `run_a1s1a.sh` (lines 8–64). It aborts with `ABORT` written to `provenance.txt` if any of these holds:
- `bs_optimizer/` is not clean;
- `YOUT` already holds outputs;
- the node's `check_repro` log does not show end/floor 1.3642. Its `REPRO OK` line and the dtypes go into `provenance.txt`;
- **the predictions file** is not committed at HEAD (`git ls-files --error-unmatch` and `git diff --quiet HEAD --`), or its md5 is not `YPREDMD5` (R-H12a). The md5s of the predictions file, this contract and H1 v2 are recorded;
- **the 1a `results.json`** md5 is not `YRESMD5`=b4d0304246309797baa13dc571fe59bc, or any input tensor or `coeffs/` file named in §4 does not match its manifest entry (R-H12b):
  - `theta_150` 9fd7c960…, `d_soap` 6c6fbf1a…, `start_lbmin` 1cbad90a…, `start_pcg2` 11784225…;
  - the check-1 points 071811b0…, 369a8958…, 66fe2cde…;
  - the norm vectors, e.g. `d_soap_D_K32_norms` efa90e8b…;
- **Phase B only:** `YINA` (Phase A's `$YOUT`) is missing; or its `results.json` md5 is not `YAMD5`; or Phase A's verdict is not `EXACT CHECKS PASSED`; or the 5th-start tensor's md5 does not match Phase A's manifest (R-H12c).

**Also:**
- md5s of `run_a1s1b.sh`, `a1s1b.py`, `srcR.py`, `validate_srcR.py`, `series.py`, `rootR.py`, `stepgap.py`, `bso.py`, `yardstick_seq.py`, `soap.py`;
- the import subset check, and identical START/END blocks;
- recorded as adapted sources, not imported: `l2bar.py` 1f8e0722…, `l2fast.py` ac4a4f0d…, BEST_STEP 38405903….

**Outputs** (`$YOUT/`):
- `run.log`, `validate.log`, `provenance.txt`;
- `results.json` (every number, a manifest, and the Phase A verdict);
- `tensors/`;
- `src/` (per point: the attaining and active sources with $\hat\tau$, $\hat r$, the residuals, the certified counts, G′, and the Darboux $C_q$);
- `coeffs/`.

**Facts:**
- The exact-$\hat r$ fact gets a new id. It does not supersede F10, which is a root-test measurement and a different quantity (charter §9).
- Smoke outputs go to no inbox.

**Commands:**
1. `./check_repro.sh` must print `REPRO OK`.
2. Smoke test: `./runq.sh A1s1b_smoke env YLOSS=ce YSEED=5 YLR=0.025 YK=600 YSTATE=150 YN=64 YNF=128 YKG=16 YM=64 YMU=2 YITERS=5 YPHASE=AB YIN=$SCRATCH/hn_logs/bso_A1s1a_pilot YRESMD5=b4d0304246309797baa13dc571fe59bc YPREDMD5=<at commit> YOUT=$SCRATCH/hn_logs/bso_A1s1b_smoke bash run_a1s1b.sh`
3. Phase A: the same with `YN=1024 YNF=2048 YM=512 YPHASE=A YOUT=$SCRATCH/hn_logs/bso_A1s1b_A`.
4. Phase B, after the owner's yes: `... YPHASE=B YMU=7 YITERS=700 YINA=$SCRATCH/hn_logs/bso_A1s1b_A YAMD5=<Phase A results.json md5> YOUT=$SCRATCH/hn_logs/bso_A1s1b_B`.

## 11. Tolerances

- **Approved (1a):** interior gradient $10^{-4}$.
- **New, for the owner to approve:**
  - **D stands for the data** (closed fix 3; A1 line 40; 1a v5 line 214 named 5%/10%). Proposed: the ratio of the decrease on $F$ to the decrease on $D$ at the point lies within $[0.9,1.1]$, and $|L_D-L_F|$ at the point is within 10% of the decrease on $D$;
  - E3 residual $10^{-3}$, $\nu$ $10^{-3}$, active set $10^{-5}$, interior margin $10^{-3}$.
- **Code checks** (not measurement tolerances): Euler $10^{-8}$, finite differences $10^{-5}$, Newton $10^{-13}$/$10^{-12}$, closed form $10^{-10}$.
- **No root-test tolerance** (§4).

## Lookups (WORKER_GUIDE §4)

- **Theory:**
  - BEST_STEP (md5 38405903…): Theorem 1 (lines 42–45), Theorem 3 (lines 56–61), §4 (lines 65–67), (O) (line 84), Theorem 5 (lines 90–96), Theorem 6.1 (line 121), (S) (line 131), Theorem 8 (lines 133–140), §8 (lines 184–188), §9 (line 199);
  - H1 v2 (§0 table), unmerged: the contract rests on it;
  - quoted: the argument principle, the Darboux transfer, Fiacco–McCormick, KKT.
- **Facts:** F10–F13 (FACTS lines 252–321), preliminary. To be produced: a new exact-$\hat r$ fact to `knowledge/inbox/`; G′ and the solve outcome to `active/inbox/`.
- **Tried before:**
  - C9: the root test is a cross-check only, and §4 never opens an estimator study;
  - 1a branch (b): here every iterate is feasible;
  - l2bar on the BEST_STEP §9 transformer, where the radius was set by a LayerNorm variance and source zeros agreed with the root test. That is a prior consistent with P3a and P7;
  - **OH6**, which depends on this stage's $d^*$. Its label condition (D stands for the data) protects it (closed N4);
  - A1-T-rootlin, coordinated.
- **Movement history:** A1 (STATUS.json line 10), A1-T-asym (line 11). New content; not a stuck loop.
- **Rules:** charter §2 (lines 17–24, as changed 2026-11-28), §7; AUDIT_RUBRIC R-H0, R-H2a, R-H2b, R-H12, R-S2 (md5 b4eb247e…); USER_RULES B2, D2.
- **Not done by this contract:** A1 line 156 ("or by the root test agreeing") and the OH6 text that still reads "R from the series" (closed N1, N2) are for the active admin.
