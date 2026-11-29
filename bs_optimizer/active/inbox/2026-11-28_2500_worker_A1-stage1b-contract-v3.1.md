# A1 stage 1b: contract v3.1 (worker submission, 2026-11-28; v3 plus the "Needed?" block and F8 in "Tried before")

**Status:** not audited. **It runs only after H1 v3 is merged into `theory/`** (theory R-H7), after PASS from all four admins, and, for Phase B, after the owner's yes (§9). It replaces v2 (md5 a938de92…, kept unchanged).

**v3 applies the v2 audits** (`active/audits/s1b_v2_{theory,knowledge,active,closed}.md`):
- **theory:** B1 (iterates not certified), B2 (Theorem 5 named as the exact counterpart), B3 ("candidate for $d^*$"), B4 (H1 v3 merged first; corrected Darboux prediction in a new frozen file), N-b1 (the monodromy reading);
- **knowledge:** fix 1 (§6 wording), fix 2 (the P11 basis, in the predictions v3);
- **active:** R-H8 (flops), R-H10 (Phase A abort), and the stale citation;
- **closed:** N-a (the exemption covers §3.3 and §5).

**Pinned inputs:**
- H1 v3: `theory/inbox/2026-11-28_2345_worker_A1-1b-H1-removable-sources-v3.md`, md5 644f929fc744f3643f58da00624099a7. At run time its merged copy in `theory/` is pinned instead.
- The predictions: `active/inbox/2026-11-28_2430_worker_A1-stage1b-predictions-v3.md`, md5 c24a892894da9eecec3a8afa121d8db0 (`YPREDMD5`; the main agent commits it before any run).
- BEST_STEP: md5 3840590332a7191c9955fa8656912262.

## 0. R-H0: what the theory gives exactly, and what it does not decide

The rows are the quantities this contract computes. The columns give the exact statement, and how the contract uses it.

| Quantity | Exact statement | Used here |
|---|---|---|
| The edge of R along $d$ | H1 v3 E1: $\{\hat m<1\}\subseteq R$, with no hypothesis. E2: equality up to the boundary at an LNf source when ${\rm head}\cdot\bar h\ne0$. Inner LN: a conjecture, with monodromy per point | computed: $\hat m$ by Newton, certified by argument-principle counts **at the end points and at 8 points per start**. Iterates use tracked zeros, which are not certified (B1, §6) |
| Theorem 3's $m$ | BEST_STEP Theorem 3 (line 56); a lower bound on the radius (line 58) | computed; reported; not the constraint |
| $\nabla\hat r_u$ | (S) (line 131) via H1 v3 §3.6 | computed; finite differences and Euler as code checks |
| G′ at a source | tanh/softmax: removable (Corollary). LNf: genuine (E2). Inner LN: **not decided** | decided only by the §5 residue and monodromy tests |
| (S) at a point | **not decided** (line 185) | checked numerically (E3) |
| Boundary membership | LNf: E3. Inner LN: **not decided** (line 186) | a label only |
| The best value and step | **Theorem 5 gives $J^*$ and $d^*$ exactly** (lines 90–96) as the $\beta\to\infty$ limit of integrals over $\mathcal D$. That is unaffordable here: integrals in 82 144 dimensions. The MALA cross-check alone costs about 2.5e16 flops at 1e4 proposals (A1 line 108), and it is pending its own contract. Theorems 6–8 are necessary only (line 188) | a **stand-in** for Theorem 5: the lowest of 4 local barrier solves on $\{\hat m<1\}$, checked by E1–E3 and named "candidate for $d^*$" (B2, B3) |
| Existence (CE, no penalty) | **not decided** (line 184) | the run-off is reported |
| Root-test values | the Darboux prediction from the computed $\zeta_q$, $C_q$ (H1 v3 §4) [truncation: leading term] | a cross-check only; never the edge; never blocks |
| Whether D stands for the data | **not decided** (a charter §2 criterion) | measured; tolerance in §11 |
| Losses, cost | not theory quantities | measured |

## Restatement

- **Goal:** an optimizer that beats SOAP on accuracy per flop, reached through the best step.
- **Reference:** the lowest loss of the summed series inside R, on a set that stands for the data.
- **Stage:** stage 1b. A candidate for the reference at one state, with the edge searched.

## 1. Objects and names

- **State and data, as in 1a** (the pinned tensors, §10): CE, published SOAP rate 0.025, seed 5, $\theta_{150}$, $d_{\rm SOAP}$; $D$ seed 31001 (1024 sequences); $F$ seed 31002 (2048).
- **Objective:** $J=L_D$, with no penalty; float64, and complex128 at complex $\tau$.
- **Objects:**
  - $\hat m$ on $D$; the region $\hat S=\{\hat m<1\}\subseteq R$ [exact, E1];
  - the lowest of the 4 end points (5 with the optional start).
- **Names** (theory B3; never "$d^*$", since the stand-in for Theorem 5 is labelled as such):
  - "**lowest KKT point found (candidate for $d^*$; 4 starts; 1 seed, 1 state)**", when all of these hold:
    - E1 with its certified count;
    - E2 or E3;
    - (S) and G′ at the active sources (§5);
    - D stands for the data (§11).
  - If all hold except the last: "**candidate for $d^*$ on D (stand-in)**".
  - If G′ is not shown at an active source: "**lowest found in $\{\hat m<1\}$ (stand-in; a subset of R)**".
  - **An end point that fails its certified count gets no name** (B1).
  - Otherwise: "**lowest found (stand-in)**".
  - **Edge labels** (E3): "in R" for a simple LNf zero; "not in R; limit of R" for a higher odd order or for poles; "membership undecided" for an inner LN.

## 2. Sources (yardstick_seq.py lines 36–70)

- **tanh:** 12 582 912. **Softmax rows:** 65 536, of which 2 048 have no zero. **LayerNorm:** 163 840. **Total:** 12 812 288 on $D$.
- **Layer order:** LNa0 → smx0 → LNm0 → tanh0 → LNa1 → smx1 → LNm1 → tanh1 → LNf.
- `head` and `hb` come after LNf. LNa0 is quadratic in $\tau$, with roots of modulus $\sqrt{C/A}$ (series.py lines 69–73), a closed-form check.

## 3. Computing $\hat\tau_u$, $\hat r_u$, $\nabla\hat r_u$ (H1 v3 §§3–4; port of l2bar.py `sources()`, lines 46–90)

1. **Discs:**
   - one minimum of $|\hat\tau_v|$ over the upstream LayerNorm sources per (sequence, position);
   - softmax rows use the prefix minimum;
   - pole-type sources never bound a disc;
   - Theorem 3's $m$ is computed with its own discs, for the report.
2. **Zeros:**
   - the pole list (zeros of $\cosh z$ and $\sigma$), and the LN zeros of the pole-cleared $N_u$;
   - seeds: order-16 Taylor roots, $\tau_*+1/w$, and circle minima;
   - Newton on the network (rows with their own $\tau$; central difference; stop at $10^{-13}$ / $10^{-12}$; at most 40 iterations);
   - an unresolved candidate makes the point fail.
3. **Branch rule:** the phase of $h_u$ is unwrapped along the path from 0, with steps $<\pi/2$.
4. **Certified count** (H1 v3 §4), at the end points, at Phase A's points and at the 8 count points per start:
   - the pole list, matched one to one;
   - the zeros of $N_u$;
   - 0 inside $(1-0.02)/\hat m$; the resolved count in the annulus up to $(1+0.02)/\hat m$;
   - the sampling acceptance $|f'/f|\Delta\ell<\pi/2$, otherwise up to 4096 points. This is a sampling criterion, not exact (H1 v3 a2).
5. **Gradient [exact under (S)]:** $\nabla\hat r_u=-{\rm Re}(\overline{\hat\tau_u}\,\partial\hat\tau_u/\partial d)/|\hat\tau_u|^3$. Sums over the smoothing set use one backward pass.
6. **Code checks** (`validate_srcR.py`):
   - (a) LNa0 against the closed form, $10^{-10}$;
   - (b) Euler, $10^{-8}$;
   - (c) finite differences along 3 directions, $10^{-5}$;
   - (d) Newton residuals;
   - (e) 100 sources from order-24 seeds, $10^{-10}$;
   - (f) $1/\hat m\ge1/m$.

## 4. Cross-check against the root test (Phase A)

- **Reference values:** read from the pinned 1a `results.json` (md5 b4d0304246309797baa13dc571fe59bc), with the norm vectors in `coeffs/` checked against its manifest, never retyped. The points: $d_{\rm SOAP}$ on $D$ and $F$, the `lbmin` and pcg2 starts, and the three check-1 points.
- **The comparison:** the Darboux prediction of H1 v3 §4:
  - one zero per conjugate pair;
  - the $C_q$ exponent is $1/2$;
  - every certified LNf zero within $1.3/\hat m$;
  - the dropped-share bound reported;
  - $n_k$ predicted for every $k\ge K/2-7$, with the indices the envelope selects reported;
  - the measured low orders compared index by index, never spliced in;
  - the Lemma E0 bias factors.

  No band is used. An inner-LN attaining zero gets no prediction.
- **Disagreement:** explained in the order (1) estimator, (2) object, (3) bug.
- **If the exact-side checks of §3.3–3.6 and the §5 G′ test pass at that point** (closed N-a), the disagreement is recorded as a property of the estimator (F10, F12, C9). It does not block, and no study of the estimator is opened.
- The linearised rates are reported next to the exact $\hat r_u$, for A1-T-rootlin.
- The check-1 root tests gate nothing.

## 5. G′

- **G′ is decided only by these tests, never by agreement with the root test.** On the source's sequence, the outputs are evaluated on circles $|\tau-\tau_u|=\varepsilon|\tau_u|$, $\varepsilon\in\{10^{-2},10^{-3},10^{-4}\}$, with the branch tracked.
  - **Pole type:** the residue and $\max|\hat Y|$ (removable is predicted by the Corollary).
  - **LNf:** ${\rm head}(\hat\tau)\bar h(\hat\tau)\ne0$ (E2).
  - **Inner LN:** monodromy. **A non-trivial result proves a genuine singularity inside the circle**, so the radius is at most $(1+\varepsilon)|\hat\tau|$ (theory N-b1). It does not prove the singularity is at $\hat\tau$. A trivial result is inconclusive.
- **No root-test radius, nor its agreement with anything, is used as the edge of R or as a stand-in for it.** A change to the edge comes only through an audited `theory/` statement.

## 6. The edge solve (Phase B)

- **Problem:** $\min L_D$ on $\hat S$.
- **Barrier:** $\Phi_\mu=L_D-\mu\log(1-\hat m_\kappa)$, with $A=\{\hat r_u\ge\hat m-40/\kappa\}$ [truncation: $e^{-40}$]; $\mu_j=10^{-2-j}$ for $j=0..6$; $\kappa_j=10/\mu_j$. These are solver devices, judged by E1–E3 (Fiacco–McCormick, quoted).
- **Feasibility (B1):**
  - Every iterate is feasible **for the tracked sources**: its $\hat m_\kappa$ is computed from Newton-tracked zeros, re-seeded at each iterate.
  - It is **not certified**. An untracked zero could come nearer between counts (a new pole-created LN zero, or another sequence's source).
  - Feasibility is certified only at the 8 count points per start (the end of each $\mu$ stage, and the start) and at the end point.
  - Certifying every iterate would cost about 360 evaluations × 90 s ≈ **9 h per start** (about 36 h for 4 starts). This is unaffordable and is not done. The owner is told in the Phase B request (§9).
  - If a count shows an untracked zero inside, the run returns to the last certified point, adds the zero to the tracked set, and continues; this is logged.
- **Solver:**
  - a two-loop L-BFGS (history 20) with Armijo backtracking;
  - infeasible or failed trials are halved;
  - an $(s,y)$ pair is skipped if $s\cdot y\le10^{-12}|s||y|$;
  - not strong-Wolfe: **in 1a it left the root-test estimate within its first block (F12)** (knowledge fix 1).
- **Stop rules:** each stage at $|\nabla\Phi_\mu|\le10^{-6}|\nabla L_D(\theta)|$, or a decrease below $10^{-13}$ over 5 iterations, or 100 iterations. At most 700 iterations and 1 h per start.
- **Starts:**
  - 0, $d_{\rm SOAP}$;
  - the `lbmin` and pcg2 starts, rescaled by $0.95/\hat m$ when $\hat m\ge0.95$ [exact, homogeneity];
  - optionally the lowest rescaled check-1 point from Phase A, by its manifest md5.
- **E1:** $\hat m<1$ with the certified count at the end point. The root test is reported with its Darboux prediction.
- **E2** (Theorem 6.1): $\hat m\le1-10^{-3}$ and $|\nabla L_D|\le10^{-4}|\nabla L_D(\theta)|$.
- **E3** (Theorem 8 via H1 v3 §3.6):
  - active set $\hat r_u\ge\hat m(1-10^{-5})$;
  - (S) checked: a simple zero, the count of 2 between $(1\pm10^{-4})|\hat\tau_u|$, finite-difference continuity;
  - non-negative least squares for $\lambda$;
  - residual $\le10^{-3}$, and $\nu$ against $-\nabla L_D\cdot\bar d$ to $10^{-3}$.
- **Also reported:**
  - $|\nabla_{\rm head,hb}L_D|$ and the run-off;
  - $L_D$, $L_F$, the decreases and their ratio (§11), and $\hat m$ on $F$;
  - the spread across starts, with no threshold.

## 7. Predictions

The predictions are `active/inbox/2026-11-28_2430_worker_A1-stage1b-predictions-v3.md`, pinned: P1–P17 and O1–O6.
- They are re-derived under H1 v3 a3–a6, with P2's basis corrected (K1) and P11's wording fixed.
- v2's predictions file stays frozen, and its P2, P4 and P6 are scored as written there (theory B4).

## 8. What BEST_STEP and H1 v3 do not decide

1. **G′ at inner-LN zeros:** a conjecture, and the one open item that can change the value. It is decided per point by monodromy when the result is non-trivial.
2. **(S)** at a point.
3. **Existence** with CE and no penalty.
4. **Sufficiency** of Theorems 6–8.
5. **Which local minimum:** Theorem 5 decides it, but it is unaffordable; the 4-start solve is a stand-in (§0).
6. **Boundary membership at inner LNs:** a label only.

## 9. Cost and compute

**Counting method (active R-H8).**
- **One real forward pass on $D$:** about 4.8e9 flops. Per position: about 73.7k multiply-adds (attention 4·48², MLP 2·4·48², head 48·256, scores 2·32·48 per block), × 32 positions × 1024 × 2.
- **Forward plus backward:** about 1.45e10.
- **A complex forward pass:** ×4, about 1.9e10.
- **A row with its own $\tau$:** ×2 for the separate $dW$ products, about 3.7e7 per sequence.
- **The output series to order 16:** about 5.8e11, scaled from 1a's 1.3e12 at order 24 (contract v5 line 157) by $(16/24)^2$.

**Per item:**
- **One $\hat m$ evaluation:**
  - series 5.8e11;
  - Newton: 256 candidates plus the pole-seeded LN zeros, about 8 iterations × 3 rows × 3.7e7, about 2.3e11;
  - gradient and branch rule: about 1e11;
  - **total about 9e11 flops; wall time about 4 s** (worst case about 2.5e13 flops, 110 s).
- **One certified count:** 2 circles × 512 complex passes, about 1.95e13 flops, about 90 s (worst, at 4096 points: 1.6e14, 700 s).

The rows are the phases. The columns give the expected flops and wall time, and the worst case.

| Phase | Expected flops | Expected wall time | Worst |
|---|---|---|---|
| Smoke ($N=64$, $M=64$, 2 starts × 10 iterations, 2 counts) | about 3e12 | under 5 min | about 1e13 |
| Phase A (9 points × (evaluation + count), 18 finite-difference evaluations, G′, Darboux, validation) | about 2.0e14 | 20 min | hard abort at 40 min |
| Phase B (4 starts × 280 iterations × 1.3 evaluations, plus 4 × 8 one-circle counts) | about 1.6e15 | about 2.2 h | about 5 h (hard abort) |

Throughput implied: about 2e11 flop/s, against 1a's about 9e11 on dense series. The difference comes from the small batches in Newton, and the smoke test measures it.

**Gates:**
- **Phase A:** a hard abort at 40 min (active R-H10). If the smoke projection for Phase A is over 40 min, Phase A does not start, and the projection goes to the owner for a yes.
- **Phase B:** if the smoke projection is over 3 h, Phase B does not start. In any case it needs the owner's yes.
- **Caps:** GPU memory at most 40 GB; disk at most 2 GB; one login node, through `runq.sh`, after `REPRO OK`; no Slurm.

**The owner's request for Phase B states:**
- (a) the Phase A G′ verdicts at the attaining sources;
- (b) P7 and P13. The likely name is "candidate for $d^*$ on D (stand-in)", since D is expected to fail the criterion (95%);
- (c) the measured projection, in flops and wall time;
- (d) that iterates are certified only at 8 points per start and at the end. Per-iterate certification would cost about 9 h per start;
- (e) the alternatives: run now; the $N=2048$ rerun first; or wait for a theory ruling on any inconclusive inner-LN monodromy.

## 10. Provenance, pinning, outputs, commands

**Wrapper:** `bench/run_a1s1b.sh`, built on `run_a1s1a.sh` (lines 8–64). It aborts with `ABORT` written to `provenance.txt` if any of these holds:
- `bs_optimizer/` is not clean;
- `YOUT` is not new;
- the node's `check_repro` log does not show 1.3642. Its `REPRO OK` line and the dtypes go into `provenance.txt`;
- the merged H1 v3 is not in `theory/` at HEAD with the pinned md5 (`YH1MD5`);
- **the predictions v3** are not committed at HEAD, unchanged, with md5 `YPREDMD5`. The md5s of the predictions, this contract and H1 v3 are recorded;
- **the 1a `results.json`** md5 is not `YRESMD5`=b4d0304246309797baa13dc571fe59bc, or a tensor or `coeffs/` file named in §4 does not match its manifest:
  - `theta_150` 9fd7c960…, `d_soap` 6c6fbf1a…, `start_lbmin` 1cbad90a…, `start_pcg2` 11784225…;
  - the check-1 points 071811b0…, 369a8958…, 66fe2cde…;
  - `d_soap_D_K32_norms` efa90e8b…, and the others in the manifest;
- **Phase B only:** `YINA` is missing, its `results.json` md5 is not `YAMD5`, its verdict is not `EXACT CHECKS PASSED`, or the 5th-start tensor does not match Phase A's manifest;
- **Phase A only:** the wall clock passes 40 min (it aborts and writes partial results, labelled).

**Also:**
- md5s of `run_a1s1b.sh`, `a1s1b.py`, `srcR.py`, `validate_srcR.py`, `series.py`, `rootR.py`, `stepgap.py`, `bso.py`, `yardstick_seq.py`, `soap.py`;
- the import subset check, and identical START/END blocks;
- recorded as adapted sources: `l2bar.py` 1f8e0722…, `l2fast.py` ac4a4f0d…, BEST_STEP 38405903….

**Outputs:** `run.log`, `validate.log`, `provenance.txt`; `results.json` (with a manifest and the Phase A verdict); `tensors/`; `src/` (with $\hat\tau$, $\hat r$, the residuals, the certified counts, G′, $C_q$, the envelope indices and the dropped-share bound); `coeffs/`.

**Facts:** the exact-$\hat r$ fact gets a new id; it does not supersede F10. Smoke outputs go to no inbox.

**Commands:**
1. `./check_repro.sh` must print `REPRO OK`.
2. Smoke test: `./runq.sh A1s1b_smoke env YLOSS=ce YSEED=5 YLR=0.025 YK=600 YSTATE=150 YN=64 YNF=128 YKG=16 YM=64 YMU=2 YITERS=5 YPHASE=AB YIN=$SCRATCH/hn_logs/bso_A1s1a_pilot YRESMD5=b4d0304246309797baa13dc571fe59bc YPREDMD5=c24a892894da9eecec3a8afa121d8db0 YH1MD5=<merged copy> YOUT=$SCRATCH/hn_logs/bso_A1s1b_smoke bash run_a1s1b.sh`
3. Phase A: the same with `YN=1024 YNF=2048 YM=512 YPHASE=A YTMAX=2400 YOUT=$SCRATCH/hn_logs/bso_A1s1b_A`.
4. Phase B, after the owner's yes: `... YPHASE=B YMU=7 YITERS=700 YINA=$SCRATCH/hn_logs/bso_A1s1b_A YAMD5=<Phase A results.json md5> YOUT=$SCRATCH/hn_logs/bso_A1s1b_B`.

## 11. Tolerances

- **Approved:** interior gradient $10^{-4}$.
- **New, for the owner:**
  - **D stands for the data:** the F/D decrease ratio within $[0.9,1.1]$, and $|L_D-L_F|$ at the point within 10% of the decrease on D;
  - E3 residual $10^{-3}$, $\nu$ $10^{-3}$, active set $10^{-5}$, (S) annulus $10^{-4}$, interior margin $10^{-3}$;
  - the Phase A cap of 40 min.
- **Code checks:** Euler $10^{-8}$, finite differences $10^{-5}$, Newton $10^{-13}$/$10^{-12}$, closed form $10^{-10}$.
- **No root-test tolerance.**

## Needed? (R-H0; answered by the proposer, WORKER_GUIDE §4; v3.1, 2026-11-28)

The only change from v3 is this block and the "Tried before" line below.

- **R-H0a, theory.**
  - BEST_STEP gives the question's objects exactly:
    - R through Theorem 3, extended past removable poles by `theory/H1_removable_sources.md` (E1–E3);
    - the edge condition through (S) and Theorem 8;
    - $J^*$ and $d^*$ through Theorem 5.
  - None of these is a number until it is computed at this state. Theorem 5's integral is unaffordable (§0).
  - Not decided by the theory: which local minimum the solve reaches; G′ at inner-LN zeros; (S) at a point; existence (CE, no penalty); whether D stands for the data (§0, §8).
- **R-H0b, knowledge.** No fact answers it.
  - **F8 `lbmin`** (8 SOAP states, rate 0.02; `knowledge/soap/FACTS.md` lines 138–167) is a different object:
    - the inner Adam solve is unconverged, with no optimality check;
    - it is capped at 0.999 of the *linearised estimate* of R, with no root test and no source zeros;
    - it is scored at the line optimum on fresh data;
    - FACTS calls it "a stand-in, not the best step".
    - F8's 1a note (the last note of F8) and F12 show that at CE θ_150 its kind of capped point lies outside the root-test estimate along pcg2 (0.839 / 0.839), or is undetermined along `ceiling` (1.0125 / 0.9184). So it is not known to be inside R.
  - **The stage 1a pilot** (F10–F13, preliminary) found no interior candidate, and the lowest feasible point was the zero step. The edge was not searched (A1 stage 1a result, branch (b)).
  - So no fact gives $\hat m$ from exact source zeros, nor a checked minimum on $\{\hat m<1\}$. What 1b changes: an estimate of R becomes the exact R (H1 E1), and an unconverged capped solve becomes a solve checked by E1–E3.
  - **The owner's decision** (charter §2, line 25, "Older work is redone, not reused"; owner, 2026-11-28: "to be honest, lets just redo it. there are too many errors in some of the older work"). F8 and the 1a pilot used stand-ins for theory quantities: the linearised or root-test estimate of R, and an unconverged solve. So they are redone under the current rules, not reused. Results from outside `bs_optimizer/` are not used as evidence.
  - The 1a pilot's tensors and saved root-test values still enter 1b, as **inputs only**: the state $\theta_{150}$ and the start directions, and the cross-check of the Darboux prediction. They are not evidence about R or about the best step.
- **R-H0c, closed.**
  - C9 closed only the root test as the edge, and 1b uses it only as a cross-check.
  - `closed/SUMMARY.md` lines 21 and 25 forbid the linearised estimate as R and calling `lbmin` "best". 1b uses neither.
  - OH6 depends on this stage's candidate.
  - Nothing closed or on hold answers the question, and the design is not flawed by measuring what the theory gives: R and the edge condition are computed, not estimated.
- **So the task is:** a computation of what the theory gives (R and the edge condition exactly; the minimum on $\{\hat m<1\}$ as a stand-in for Theorem 5, named "candidate for $d^*$"), plus measurement of only what the theory does not decide. F8 and the 1a pilot do not answer it.

## Lookups (WORKER_GUIDE §4)

- **Theory:**
  - BEST_STEP (md5 38405903…): Theorem 1 (lines 42–45), Theorem 3 (lines 56–61), §4 (lines 65–67), (O) (line 84), Theorem 5 (lines 90–96), Theorem 6.1 (line 121), (S) (line 131), Theorem 8 (lines 133–140), §8 (lines 184–188), §9 (line 199);
  - H1 v3 (merged first);
  - quoted: the argument principle, the Darboux transfer, Fiacco–McCormick, KKT;
  - Lemma E0 (A1-T-asym v2 §1; C9), used only for the estimator's bias.
- **Facts:** F10–F13 (FACTS lines 252–321), preliminary. To be produced: a new exact-$\hat r$ fact to `knowledge/inbox/`; G′ and the solve outcome to `active/inbox/`.
- **Tried before:**
  - F8 `lbmin`: the real loss on 1024 sequences, inner Adam, capped at the linearised estimate of R, unconverged, scored at the line optimum on fresh data, rate 0.02. Here R comes from exact source zeros, every end point is certified, the solve is checked by E1–E3, and the state is the tuned rate 0.025. This can change the answer, because F12 shows that such capped points can lie outside the root-test estimate;
  - C9 (the root test as a cross-check only); 1a branch (b); l2bar on the BEST_STEP §9 transformer (cited for its code only; not used as evidence, charter §2 line 25); OH6 (depends on this stage's candidate); A1-T-rootlin (coordinated).
- **Movement history:** A1 (STATUS.json line 10), A1-T-asym (line 11). New content; not a stuck loop.
- **Rules:** charter §2 (lines 17–24), §7; AUDIT_RUBRIC R-H0, R-H1, R-H2a, R-H2b, R-H7, R-H8, R-H10, R-H12, R-S2 (md5 b4eb247e…); USER_RULES B2, D2.
- **Left for the active admin** (stale root-test wording, not edited by this contract; the citation is corrected from v2's "A1 line 156", which is already fixed):
  - A1 lines 135 and 137 ("What it means for stage 1b", items 1 and 3);
  - OH6 in `active/ON_HOLD_2026-11-28.md`, lines 104, 171 and 173.
