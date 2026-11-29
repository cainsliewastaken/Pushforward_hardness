# A1 stage 1a: contract v5 (worker submission, 2026-11-28)

**v5 changes from v4** (audits `active/audits/v4_{closed,theory,knowledge}.md`):
- **theory V4-1 (R-H1):** the exit rule now uses the feasibility definition: no continuation clause, and order 32 is checked at the last order-24-feasible check, stepping back if it fails. L-BFGS `max_eval` is set explicitly.
- **knowledge V4-A (R-H12):** the validation compares `radius` with the saved $\hat\rho$ of the run itself, checks the md5s of the saved files, and runs `rootR` before importing `tf_check.py`.
- **knowledge V4-B (R-H12), closed note 1:** the `ceiling` settings are corrected to match `stepgap.py` lines 144–170.
- **knowledge improvements:**
  - 1: the `sys.modules` check is a subset check;
  - 2: the wrapper aborts as in `sweep0b.sh`;
  - 3: only norm vectors are saved, plus one full array, and the disk use is stated;
  - 4: a manifest goes in `results.json`;
  - 5: the `tf_check.py` md5 is pinned;
  - 6: "independent draws".
- **closed notes:** 2 (the `lbmin` name says "capped at the linearised edge"); 3 (the same as V4-1). The closed admin's condition was based on a stale audit copy. On Perlmutter, `STATUS.json` cites F1c and A1 records MALA (line 108), committed in 56334ee.

The rest of this file is v4 with those edits.

v4 applied the required fixes of the v3 audits:
- theory admin (`active/audits/v3_theory.md`): T1 (no $d^*$ label in 1a), T2 (exit rule and recount);
- knowledge admin (`active/audits/v3_knowledge.md`): K1 (validation provenance), K2 (the RNG and settings of `ceiling`), K3 (log capture), K4 (the `lbmin` fact defined, elevated to required).

It also applies the non-blocking improvements marked [Ti] / [Ki] below. The closed admin passed v3 (`active/audits/v3_closed.md`); its notes are applied (MALA recorded in A1; STATUS cites F1c).

The owner's decisions of 2026-11-28 are unchanged:
- the cheap parts first;
- if Slurm is used later, one locked run may use all 4 GPUs;
- the tolerances are approved as listed.

## Restatement

- **Goal** (charter §1): an optimizer better than SOAP on accuracy per flop, reached by understanding why SOAP works against the best step.
- **Reference** (charter §2): the best step, the lowest loss of the summed series inside R (BEST_STEP §4, Theorem 5), for a finite data set $D$.
- **Stage** (charter §3): stage 1, part a. It measures how far SOAP's own step is from the edge of R. It also finds whether a checked interior stationary point exists at this state, and which feasible point is the lowest found. **It does not compute the best step**: the edge is not searched in 1a (T1). Prerequisite: published SOAP tuned with full provenance (F1c).

## Scope (stage 1a only)

One state: **CE, $\theta_{150}$, seed 5**. Measured:

1. **SOAP's own step against R** (F2's open question, at this state): $\hat\rho_D(d_{\rm SOAP})$ and $\hat\rho_F(d_{\rm SOAP})$ by the root test at $K_{\rm rt}=24$ and $32$.
2. **The 4 starts.** For each: $L_D$, $L_F$, the one-step decrease on $F$, and $\hat\rho_D$ at 24 and 32.
   - **$0$:** $\hat\rho=\infty$ exactly (all coefficients beyond order 0 are zero); reported as `inf` [Ti6].
   - **$d_{\rm SOAP}$.**
   - **`lbmin`:** `stepgap.py` `ceiling` on $D$, i.e. inner Adam constrained to the linearised edge. Its settings are those of `stepgap.py` lines 144–170, recorded in `provenance.txt` (V4-B):
     - the Adam rate grid (1e-3, 3e-3, 1e-2), 1500 iterations per rate;
     - minibatches of 256 sequences from $D$, drawn from the global torch RNG, **seeded with `torch.manual_seed(31003)` immediately before `ceiling`**;
     - every 10 iterations, the linearised edge is checked on $D$[:256], and the point is projected to 0.999 of it if beyond;
     - the final rescale to 0.999 of the linearised edge uses all of $D$;
     - the rate is chosen by the lowest $L_D$ on all of $D$.
   - **pcg2:** the 2-iteration preconditioned Gauss–Newton step, with the line search of `stepgap.py` `line`. The grid is $[10^{-4},1]\cdot s_{\max}$ with $s_{\max}=0.999/r_{\rm lin}$, where $r_{\rm lin}$ is the linearised edge **on $D$**, and the grid is **scored on $D$** [Ti1]. The start's $\hat\rho_D$ is reported either way.
3. **Interior solves:** L-BFGS on $L_D$ from each start, in float64.
   - `torch.optim.LBFGS(line_search_fn="strong_wolfe", history_size=20, max_iter=25, max_eval=625, tolerance_grad=0, tolerance_change=0)`. So one `step()` is one block of 25 iterations; the evaluation cap of 625 is set so that it never ends a block early (torch's default is 31). At most 12 blocks, 300 iterations [Ti2, V4 impr. 1]. `n_iter` and the evaluation count are logged per block. Strong-Wolfe descent makes $L_D$ non-increasing along a run.
   - **Check after each block:** $\hat\rho_D$ at $K_{\rm rt}=24$, and $|\nabla L_D|/|\nabla L_D(\theta)|$. $\theta$ is saved at every check (0.66 MB each).
   - **Exit rule (T2, V4-1):** a run stops at the first check with $\hat\rho_D(24)\le 1$.
     - Order 32 is evaluated there. It is the bracket's outer point, reported whatever its value. A 24/32 disagreement over 5% there is branch (e).
     - After the stop, order 32 is evaluated, from the saved $\theta$, at the last check with $\hat\rho_D(24)>1$. If that value is $\le1$, the check is not feasible, and the previous saved check (or the start) is tested the same way. The first one passing at both orders is the run's last feasible point and the bracket's inner point.
     - **The bracket:** the inner and outer points, with $L_D$, $L_F$ and $\hat\rho_D$ at both orders for each. It is recorded for every run; it is the input the owner needs to decide on 1b.
     - A run that never meets $\hat\rho_D(24)\le1$ ends at 300 iterations. Order 32 is then evaluated at the end, with the same step-back rule.
   - **Interior check (Theorem 6.1):** $\hat\rho_D>1$ at both orders and $|\nabla L_D|\le10^{-4}|\nabla L_D(\theta)|$. A run that meets it stops there.
4. **Names (T1).**
   - **Feasible point:** a start or a checked iterate with $\hat\rho_D>1$ at both $K_{\rm rt}=24$ and $32$.
   - **No point is labelled $d^*$ in 1a.**
   - A point that passes the interior check and has the lowest $L_D$ of all feasible points found: "**lowest interior stationary point found (candidate for $d^*$; edge not searched)**".
   - A passing point that is not the lowest: "a stationary point (not the lowest found)".
   - In every branch, the lowest feasible point found, if it is not such a candidate: "**lowest found (stand-in)**".
5. **Not in 1a** (each needs its own contract or the owner's decision after 1a):
   - the edge solves (stage 1b);
   - the $N=2048$ sufficiency rerun;
   - the other 7 states;
   - the MALA cross-check, recorded in A1 as pending its own contract, with Theorem 5.2's criterion on $\mathbb E_{\mu_\beta}J$ and on outputs, because (U) fails under ties (§5.1).

## States and indexing

- **The state:** $\theta_k$ is the state of **published SOAP at the tuned rate** after $k$ bench steps:
  - CE rate 0.025 (F1c);
  - linear decay over $K=600$;
  - betas (0.9, 0.95);
  - precondition frequency 10;
  - weight decay 0.

  SOAP's step at $\theta_k$ is bench call $k+1$. The run takes $\theta_{150}$ and $d_{\rm SOAP}=\theta_{151}-\theta_{150}$.
- **Refresh timing:** refreshes come after the updates of calls whose internal step is a multiple of 10 (calls 11, 21, …). Call 151 updates with call 141's basis. The script prints `state["step"]` before and after.
- **Fail-safe:** `a1s1a.py` requires `YLR` and `YK` to be set and fails otherwise. So it cannot fall back to `stepgap.py`'s default of 0.02.

## Data

- **$D$:** 1024 fresh sequences, generator seed 31001.
- **$F$:** 2048 fresh sequences, generator seed 31002. $F$ is used only for reporting: no start, line search, solver or tolerance uses it.
- **Independence:** $D$ and $F$ are independent draws from separate generators, also independent of the training stream. Independent draws can still repeat a sequence, so the script counts and logs the sequences shared between $D$ and $F$ [Ks].

## The root test

- **`bench/rootR.py`:** a torch port of `best_step/verification/tf_check.py` `radius`. **`a1s1a.py` never imports `tf_check.py`**, which is numpy-based and sets float64 as the default dtype at import.
- **Indexing [Ti6, Ki4]:** for "$K_{\rm rt}$" the series is computed to order $K_{\rm rt}$, i.e. $K_{\rm rt}+1$ coefficients, orders $0\ldots K_{\rm rt}$. `rootR` and `radius` receive the same array, and the length is logged. The fit uses `arange(len//2, len)`, as in `radius`. The other constants follow `radius` and are stated as parameters:
  - max-window width 8;
  - floor $10^{-300}$;
  - the rule that all envelope values $<10^{-280}$ give $\hat\rho=\infty$;
  - LayerNorm $\epsilon=10^{-6}$, as in the model.
- **What is saved (K1, V4 impr. 3):** `radius` uses the coefficients only through its first line, the per-order norm vector $n_k=\|c_k\|_2$. So for every root-tested point, `a1s1a.py` saves to `$YOUT/coeffs/`:
  - the norm vector at order 32, of which the order-24 vector is a prefix (float64, under 1 KB);
  - **the $\hat\rho$ it computed**, i.e. the number that goes into `results.json`.

  The full coefficient array is saved for one point only, SOAP's step on $D$ at order 32 (about 2.2 GB). That array validates the first line. **Disk use in `$YOUT`: about 2.3 GB**, with $\theta$ files about 0.1 GB, on `$SCRATCH` (13 PB free).
- **Validation (K1, V4-A), in its own process:** after `a1s1a.py` ends, `bench/validate_rootR.py` runs. In order:
  1. It checks the md5 of every `coeffs/` file against the md5 the run recorded.
  2. **Before importing `tf_check.py`**, it imports `rootR.py` and recomputes $\hat\rho$ from every saved norm vector, and from the full array, under the run's default dtype.
  3. It imports `tf_check.py`, which must have md5 **e6ac4df67602e01651ee5bd404af6394** (the audited copy; the wrapper aborts otherwise, V4 impr. 5).
  4. It computes `radius` on the full array, and on each saved norm vector. The norm vectors are passed as $(K,1)$ arrays, for which `radius`'s first line returns them unchanged.
  5. It requires `radius` to agree to $10^{-10}$ relative ($\infty$ with $\infty$) with **the $\hat\rho$ saved by the run** and with step 2.
  6. It also requires the full array's norm vector to agree with the saved norm vector for that point.

  It logs to `$YOUT/validate.log`. **No radius from the run is accepted unless the validation passes.**
- **[truncation: finite-$K_{\rm rt}$ estimate of a limsup; $K_{\rm rt}$ a parameter: 24 and 32.]** Homogeneity of degree −1 holds exactly for the true radius (Theorem 3.1) and approximately for the estimator [Ti5]. Nothing in 1a uses it.
- **Stability:** $\hat\rho$ at 24 and 32 within 5% (approved tolerance). Otherwise branch (e).
- **Reported for each accepted point:** which source type sets the radius (linearised per-source rates, labelled an estimate).
- **The envelope gradient:** the smoke test exercises it once, for 1b's timing only. No 1a number depends on it. Its correctness stays open for 1b [Ti7].

## Outputs and provenance (K1, K3)

- **Wrapper:** `bench/run_a1s1a.sh`, modelled on `sweep0b.sh` (md5 383a882a, the version F1c records). It runs outside the image, so `git` and `shifter` are available to it. In order:
  1. `mkdir -p $YOUT`. Then abort (nonzero exit, `ABORT` written to `provenance.txt` with `tee -a`) before any run, as in `sweep0b.sh`, if any of these holds [V4 impr. 2]:
     - `git status --porcelain` of `bs_optimizer/` is not empty;
     - the md5 of `tf_check.py` is not e6ac4df6….
  2. Write the start block of `$YOUT/provenance.txt`:
     - host, GPU, Shifter image digest;
     - git commit, and `git status --porcelain` of `bs_optimizer/`, which must be empty;
     - md5 of `run_a1s1a.sh`, `a1s1a.py`, `rootR.py`, `validate_rootR.py`, `series.py`, `stepgap.py`, `diag.py`, `bso.py`, `yardstick_seq.py`, the SOAP path, and `best_step/verification/tf_check.py`;
     - `YLR`, `YK`, the data seeds 31001/31002, the `ceiling` seed 31003 and settings;
     - the `check_repro.sh` log path.
  3. `shifter ... python -u a1s1a.py > $YOUT/run.log 2>&1` (stdout and stderr, tracebacks included).
  4. `shifter ... python -u validate_rootR.py > $YOUT/validate.log 2>&1`.
  5. Write the end block: the same items, which must be identical to the start. Otherwise it writes `PROVENANCE CHANGED` to `provenance.txt` (`tee -a`) and exits nonzero.
  6. It also requires both programs to exit 0.
- **Imports recorded mechanically [Ki1, V4 impr. 1]:** at start and at end, `a1s1a.py` writes the md5 of every module in `sys.modules` whose file lies under `bench/` or the SOAP path. `validate_rootR.py` does the same, with `best_step/verification/` added to the filter. The wrapper checks that **every imported file is in its list, with the same md5** (a subset check).
- **`$YOUT` contents:**
  - `run.log`, `validate.log`, `provenance.txt`;
  - `results.json`, with every reported number, and a manifest: the md5 of every `tensors/` and `coeffs/` file, and the $D$/$F$ overlap count [V4 impr. 4];
  - `coeffs/` (norm vectors, saved $\hat\rho$, one full array);
  - `tensors/`, holding $\theta_{150}$, $d_{\rm SOAP}$, each start, each bracket point and each run's final point (float64, with md5s) [Ki3].

  Stage 1b, OH6 and A6 can then start from recorded inputs.

### Commands (one login node, through `runq.sh`)

1. `bench/check_repro.sh` must print `REPRO OK` on that node.
2. **Smoke test, the same code path:** all 4 starts, the root test at 24 and 32, one L-BFGS block, the exit rule exercised, the validation process, and the envelope gradient once (timing only). Only $N$ and the iteration counts are reduced. **Smoke outputs go to no inbox [Ki6].**
   `./runq.sh A1s1a_smoke env YLOSS=ce YSEED=5 YLR=0.025 YK=600 YSTATE=150 YN=64 YNF=128 YKRT=24 YKRT2=32 YITERS=3 YCEIL=30 YOUT=$SCRATCH/hn_logs/bso_A1s1a_smoke bash run_a1s1a.sh`
3. **Pilot:**
   `./runq.sh A1s1a_pilot env YLOSS=ce YSEED=5 YLR=0.025 YK=600 YSTATE=150 YN=1024 YNF=2048 YKRT=24 YKRT2=32 YITERS=300 YCEIL=1500 YOUT=$SCRATCH/hn_logs/bso_A1s1a_pilot bash run_a1s1a.sh`
- **The smoke test reports:**
  - the time per $\hat\rho$ evaluation at each order, with and without the gradient;
  - the peak GPU memory;
  - the projected pilot time, both worst case and expected, under the rule below.

## Cost (T2: recounted under the exit rule)

Per evaluation, at about 4–9e10 flop/s for float64 series:
- root test on $D$: about 1.3e12 flops at order 24 and 2.3e12 at 32 (on $F$, ×2);
- full-set L-BFGS iteration: about 1.5 evaluations × 1.3e10 flops.

The rows are the cost items; the columns give the worst case (no run leaves R and none stops early) and the expected case (the theory admin's P3: every run exits by iteration 50), in flops.

| Item | Worst case | Expected |
|---|---|---|
| Starts: 4 × orders 24 + 32 on $D$ | 1.4e13 | 1.4e13 |
| SOAP's step on $F$: orders 24 + 32 | 7e12 | 7e12 |
| Run checks: 4 runs × 12 checks at order 24, plus order 32 at the end (worst); or 2 checks at 24 plus 1 confirmation at 32 (expected) | 7.2e13 | 2e13 |
| L-BFGS: 4 × 300 iterations (worst) / 4 × 50 (expected) | 2.3e13 | 4e12 |
| `lbmin` (`ceiling`, 1500 iterations) | 1e14 | 1e14 |
| Validation (numpy on saved coefficients) | negligible | negligible |
| Order 32 at each run's last order-24-feasible check (V4-1): 4 × 2.3e12 | 9e12 | 9e12 |
| **Total** | **about 2.25e14, about 0.7–1.6 h** | **about 1.54e14, about 0.5–1.1 h** |

Branch (a) adds at most one order-32 evaluation per run, and each step back adds one more. Disk use: about 2.3 GB; loading for the validation takes seconds. If the smoke test projects more than 3 h, the pilot does not start, and the projection goes to the owner. Nothing is cut without the owner's yes.

## Predictions

- **Theory admin's** (revised in `active/audits/v3_theory.md`, P1–P6; all 1 seed, 1 state):
  - $1/\hat\rho_D(d_{\rm SOAP})=0.32$ (0.25–0.40), so branch (c) is excluded at about 97%;
  - $1/\hat\rho_F$ is 1.02× that (0.97–1.08×);
  - `lbmin`: decrease on $F$ about 0.45 nats, about 90× SOAP's, with $\hat\rho_D\approx1.18$;
  - pcg2: about 80× SOAP's;
  - no interior candidate (about 90%); runs leave R by iteration 25–75;
  - the lowest feasible point is the `lbmin` start (about 55%);
  - branch (e) is not triggered (about 90%);
  - branch (b) about 85%.
- **Worker's:**
  - all 4 L-BFGS runs leave R before meeting the gradient test;
  - the lowest feasible point found is a start;
  - $1/\hat\rho_D(d_{\rm SOAP})$ lies in the theory admin's range;
  - $\hat\rho_F(d_{\rm SOAP})\le\hat\rho_D(d_{\rm SOAP})$. This is likely by extreme-value reasoning, since $F$ has twice as many sequences and so more chances to hold the extreme source; it is **not implied** by Theorems 3.2–3.3, because $D$ and $F$ are independent draws, not nested [Ti3, V4 impr. 6].
- **Theory admin's v4 revisions** (`active/audits/v4_theory.md`): P3 is restated in blocks: the first check with $\hat\rho_D(24)\le1$ comes in block 1 for `lbmin` and pcg2 (about 80%), and in blocks 1–3 for 0 and $d_{\rm SOAP}$ (about 75%). P5: the pilot is under the 3-hour gate at about 95%. P7 does not apply, since `max_eval` is set.

## Decision rule

- **(a)** A candidate "lowest interior stationary point found (candidate for $d^*$; edge not searched)" exists. 1a does not decide whether the closure of R holds a lower point. Report it with the brackets; the owner decides on 1b (T1).
- **(b)** No interior candidate, as predicted. Report the "lowest found (stand-in)" and the brackets. The edge solves (stage 1b) go to the owner as a contract with the measured costs.
- **(c)** $\hat\rho_D(d_{\rm SOAP})<1$: SOAP's own step lies outside R **by the root-test estimate at $K_{\rm rt}=24/32$** [Ks]. Report it; it bears on F2 and A2. It is not evidence about the solver.
- **(d)** The spread of the lowest feasible $L_D$ across the 4 runs is reported **without a threshold** [Ti8], with the run-off diagnostic (the size of the change in `head`/`hb`; CE has no penalty, BEST_STEP §4, §8). Its reading is left to the owner; it can suggest a solver failure but not decide it.
- **(e)** $\hat\rho$ is not stable from 24 to 32 at some accepted point: the root test is not usable there. Report it, and the owner decides.

**Labels and routing:** every number is "1 seed (5), 1 state, preliminary".
- **SOAP facts → `knowledge/inbox/`:**
  - $\hat\rho$ of $d_{\rm SOAP}$ on $D$ and $F$;
  - **the `lbmin` fact (K4), named exactly:** "the decrease on $F$ at `ceiling`'s step on $D$, capped at 0.999 of the linearised edge on $D$ (no line optimum, no line search on $F$) ÷ SOAP's own decrease on $F$; rate 0.025; `ceiling` seed 31003". It is labelled **"not the F8 quantity"**: F8 takes the line optimum on fresh data, with stepgap's own draws, at rate 0.02. **A6 may reuse it only if A6 adopts this definition.**
- **Solver results → `active/inbox/`.**
- Any consequence for stage 2 is provisional until seeds 6 and 7.

## Tolerances (approved by the owner, 2026-11-28)

- radius stability 5%;
- interior gradient $10^{-4}$;
- iteration cap 300.

Validation agreement $10^{-10}$ is a code check, not a tolerance of the measurement. Sufficiency 5%/10%, the edge margin, the edge residual and the N cap apply in stage 1b.

## Lookups (WORKER_GUIDE §4)

- **Theory relied on:**
  - BEST_STEP Theorem 5 (the explicit $\mathcal D$, root test);
  - Theorem 6.1, the interior check, a **necessary** condition only (§8: sufficiency not proved). Its hypotheses: a differentiable loss (met), and an interior point of R, which is what the check tests, not something assumed. Theorem 6.3 does not exclude an interior optimum here: the logit kernel has rank ≤ P = 82 144, far below the about 8.4e6 outputs, so it is not invertible [Ti4];
  - Theorem 3.1 (homogeneity; exact for the true radius, approximate for the estimator);
  - Theorems 3.2–3.3 (max over sources; monotone only for nested sets, so not used for $\hat\rho_F$ against $\hat\rho_D$);
  - §5.1 (ties: the spread in $d$ is expected; read the spread in loss);
  - §4 and §8 (no penalty on CE: the infimum may lie at the edge or at infinity; hence no $d^*$ label without the edge).

  New mathematics submitted: none.
- **Facts used:** F1c (tuned rate; MSE preliminary); F2, F6, F8, all preliminary (one seed). **Facts this task will produce:** SOAP's root-test radius at CE 150 on $D$ and $F$; the `lbmin` fact as defined above (not F8's); the interior-solve outcome with brackets. All preliminary.
- **Tried before:**
  - F8 `lbmin` (linearised R, rate 0.02, inner Adam, unconverged, line optimum on fresh data): here R comes from the root test; the solves are checked, from several starts, at the tuned-rate state; and the `lbmin` quantity is defined differently and labelled as such.
  - F2 `edge_rt` (order 8, a 32-sequence batch, rate 0.02, nearest cell step 105): here the orders are 24/32, on 1024 and 2048 sequences, at the tuned rate and step 150. It is a different state, not a check. $1/\hat\rho$ is also reported under F2's `edge_rt` convention [Ki5].
  - OH6 needs exactly this root test and shares `rootR.py`.
  - C6 and C8 are respected. A2 and A6 are coordinated (A6 reuses only under the stated definition).

  Why the differences can change the answer: the linearised estimate cut every capped step below SOAP's decrease at MSE 50 (F8 note), so the true R may differ materially from it.
- **Movement history checked:** A1 has none. v4 and v5 are revisions with new content (v4: fixes T1, T2, K1–K4; v5: V4-1, V4-A, V4-B), so they are not a stuck loop.
