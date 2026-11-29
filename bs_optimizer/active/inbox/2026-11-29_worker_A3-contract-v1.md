# A3 contract v1: tune published Adam, then compare Adam's and SOAP's steps with their line optima (worker, 2026-11-29)

**Status:** draft, unaudited. Submitted to `active/inbox/` for the four-admin audit (charter §9). Nothing has been run. No code has been written. Every run needs the owner's yes.

**Restatement (charter §6).** Goal: the highest accuracy per flop, as close as the best step allows; tuned published SOAP is the reference point (charter §1). The reference object of the theory is the best step $d^*$ inside R (BEST_STEP Theorem 5). This task does not compute $d^*$. Stage 1 is the baseline prerequisite of charter §3, applied to Adam (§4, R-H4). Stage 2 is charter §3 stage 3, "why the existing optimizer works", restricted to one line: each optimizer's own step direction. The line optimum `s_line` is a stand-in and is never called "best".

## Decision (R-H00)

**Stage 1, tuning Adam and comparing it per flop**
- **Next decision this changes:** which published optimizer is the bar on each loss for every later per-flop comparison (charter §1, §4), and whether A1's reference states need an Adam track.
  - If tuned Adam beats tuned SOAP at equal flops on a loss, the main agent tells the owner. Charter §4 names SOAP as the baseline, so changing the bar is the owner's decision.
  - Otherwise, SOAP stays the bar and the knowledge gap "which is better" [AF1, F1c] is closed with a fact.
- **Precision needed:**
  - the sign of the paired (by seed) difference of mean end ÷ floor at equal flops, at 2 paired standard errors;
  - the tuned rate located to one grid step (neighbouring rates differ by a factor of 1.5 or less);
  - no finer precision.
- **Effort:** small.
  - One new arm in `bench/bso.py` (published `torch.optim.Adam`, about 25 lines, mirroring `run_soap`), and a copy of `sweep0b.sh` with Adam's rate lists.
  - About 75 runs of 600–830 steps, about 20 min on one login-node GPU.
- **Stop condition:** each loss has a best rate inside the range, with the 3-seed mean at both neighbours worse, and the equal-flop comparison at that rate has been reported. If the best rate is still at an end after two extensions of the grid, stop and report that (no third extension without the main agent).

**Stage 2, line optima at the tuned rates (starts only after stage 1 is merged)**
- **Next decision this changes:** whether a correction of the step's overall scale is worth opening as a design task in the operator direction, on top of the bar optimizer, and what its per-step ceiling is.
  - The candidate correction is the line factor of DESIGN O4 (order 1) or O5 (order k).
  - **Ceiling:** at each checkpoint, the decrease at `s_line` minus the decrease at $s=1$ is the most any scale correction of that step can gain at that state.
  - If `frac` is at least 0.9 on average over the run at the tuned rates, for both optimizers and both losses, no scale-correction task is opened, and AF1's pattern is recorded as a consequence of the untuned rate and the schedule (see R-H0a).
- **Precision needed:**
  - `frac`, averaged over three phases (steps 5–85, 105–485, 505–585), to ±0.1 across seeds;
  - `s_line` to a factor of 1.5;
  - no finer precision.
- **Effort:**
  - Stage 2a is small: 12 measure-only runs, about 10–20 min.
  - Stage 2b (conditional, below) is small. It gets its own delta contract.
- **Stop condition:**
  - **Stage 2a** ends when the 12 runs are reported. It stops there if the `frac` criterion above is met.
  - **Stage 2b** runs only if a gap persists across the 3 seeds (mean `frac` below 0.8 in some phase, for one optimizer and loss). It stops when one of two things happens:
    - the order-k line model predicts `s_line` within 20% at 80% or more of the gap checkpoints, for the lowest such $k$;
    - $k=8$ still does not predict it. That miss then goes to the theory admin (R-H2b).

## Needed? (R-H0)

**R-H0a, theory.** Part of the question is answered exactly by the theory, and that part is computed, not measured:
- **Homogeneity of the line, exactly.** At a fixed state, the line through a step $d$ and the line through $c\,d$ are the same line. So $s_{\rm line}(c\,d)=s_{\rm line}(d)/c$, and `frac` is unchanged.
  - In both optimizers, the rate and the linear decay $(1-(k-1)/K)$ only multiply the step. Adam's and SOAP's directions do not depend on the rate at a given state.
  - So at one state, `s_line` at rate 0.003 is $\eta_{\rm tuned}/0.003$ times `s_line` at the tuned rate.
  - Late in training, the schedule factor makes every step short by the same exact factor. At step 585 of 600 that factor is $1-584/600=0.027$.
  - So AF1's "short of the line optimum" at an untuned rate, and the late shortfall of both optimizers [F3, AF1], are partly fixed by this identity. Only the comparison at tuned rates and the same schedule position says anything about the optimizers. This is why stage 1 comes first. The states themselves differ with the rate, so the identity does not settle the comparison.
- **The line factor at order 1** is given exactly for $\Phi_1$ by DESIGN O4, $\eta^*=-\bar g\cdot u/u^\top Gu$ [exact for $\Phi_1$ on $\mathbb R^P$; truncation: order 1, R dropped; for CE also the loss expanded to order 2].
- **The line factor at order k** is given by DESIGN O5, $\phi_k$ [exact; its minimisers converge to the true line minimiser inside $\rho(u)$ as $k\to\infty$].
  - O5 is stated for squared error. For CE, the order-k line objective is the real loss of the order-k output; this is used only as a computation, not as a theorem, and the theory admin is asked to confirm it (Lookups).
  - These are the theory's model for stage 2b. Stage 2b computes them and checks them against the measured `s_line`.
- **The cap from R along a line, exactly.** By BEST_STEP Theorem 3.1, each rate is homogeneous, $r_u(s\,d)=s\,r_u(d)$. So one evaluation of $m(d)=\max_u r_u(d)$ along the actual step gives the whole guaranteed segment $s<1/m(d)$ of Theorem 3.2, which lies inside R. In the pre-LN bench, H1's $\{m<1\}\subseteq\{\hat m<1\}\subseteq R$ still holds.
  - No linearised estimate and no root test is used (charter §2, "Exact before estimate"; C9).
  - The root-finding is uncertified, as in reduced stage 1b (C10). The result is labelled "inside the guaranteed subset of R", never "the edge of R".
- **Not decided by the theory:**
  - the tuned rates and end losses of either optimizer (training over many steps; BEST_STEP §8: nothing about more than one step);
  - `s_line` and `frac` at the tuned states.

  These are measured.

**R-H0b, knowledge.**
- **Adam** [AF1, AF2]: one seed, untuned rate 0.003, no end loss. There is no tuned Adam rate and no Adam end loss: not measured.
- **SOAP's line optimum** [F3] was measured at CE 0.02 and MSE 0.01, not at the tuned rates (CE 0.025, MSE 0.015 [F1c]), at one seed.
- **Both F3 and AF1:**
  - used a grid capped at $0.999/\texttt{edge\_lin}$, a linearised estimate of R used as a cap (`bench/diag.py` lines 113–116), which `closed/SUMMARY.md` now rules out;
  - had a grid top of 8 that pinned `s_line` (F3 caveat; AF1 at steps 25, 45, 565, 585).
- **The re-measurement in stage 2a changes three labels:**
  - one seed becomes 3 seeds;
  - untuned rates become tuned rates;
  - the linearised cap becomes no cap, plus the exact guaranteed segment $1/m(d)$.

  Each can change the answer: the rate changes `s_line` exactly (R-H0a), and the cap and grid top bound `s_line` at the ends.
- **Reading of the AF1 log** (`$SCRATCH/hn_logs/bso_diag/ce-adam-0.003.log`; the worker's reading, unaudited, one seed): on CE, `s_best` is 0.745–2.32 at steps 105–525. It is 3.0–8 at steps 5–85 and 545–585. So AF1's "often short" sits at the start and in the decayed tail, where the homogeneity identity already predicts long line optima at a low rate.

**R-H0c, closed.**
- **C6:** Adam is run as published `torch.optim.Adam`, unmodified. It is not a re-implementation.
- **C9, C10:** no root test as the edge of R, and no edge certification. Only one uncertified Theorem 3 evaluation per checkpoint, used as reduced stage 1b uses it.
- **OH3's lesson** (arms compared at different rates): this is why Adam is tuned before any comparison.
- **OH5** (measured gain) is not touched: AF2 and F5 are not re-measured here.
- **Duplication:**
  - A1 stage 3 places SOAP's step relative to $d^*$ in the full space. A3 works on one line per step and needs no $d^*$, so it does not duplicate A1.
  - A2 (SOAP's MSE failures) is not duplicated. Stage 1's MSE sweep gives A2 a cross-check, namely whether Adam fails abruptly above some rate, as a fact only.

**So the task is:**
- Stage 1: a measurement of what is not known.
- Stage 2a: a re-measurement that changes three labels.
- Stage 2b: a computation of what the theory gives (O4, O5), checked against the measurement, as charter §3 stage 3 requires before an explanation is built on.

## Stage 1: tune published Adam (protocol and flop counting as F1c)

**Optimizer.**
- `torch.optim.Adam` from the Shifter image `nersc/pytorch:26.01.01` (torch 2.10), unmodified.
- Published defaults: betas (0.9, 0.999), eps 1e-8, weight decay 0. These are the same defaults as AF1. Only the rate is swept, as for SOAP, whose betas are also its published defaults.
- The same linear decay to 0 over K steps as `run_soap`.

**Protocol.** Identical to F1c:
- `bench/bso.py` harness, 600 steps;
- the same `make_pool(K)` batches, start `ys.init(SEED)` and held-out set;
- seeds 5, 6, 7;
- end ÷ floor as the mean of the last 3 held-out evaluations;
- both losses.

**Rate grid**, spaced as SOAP's, with a factor of 1.5–2 between rates:
- CE: 0.001, 0.002, 0.003, 0.005, 0.007, 0.01, 0.015, 0.02 (8 rates);
- MSE: 0.0005, 0.001, 0.002, 0.003, 0.005, 0.007, 0.01, 0.015, 0.02, 0.03 (10 rates).

**Extension rule.** If the best 3-seed mean is at an end of the grid, add two rates beyond that end at the same spacing, at most twice per end. The tuned rate is the best 3-seed mean, with paired differences and standard errors to both neighbours, as in F1c's tables.

**Flop counting.** The same analytic convention as `run_soap`: matrix products only, with elementwise optimizer arithmetic and evaluation not counted for either optimizer.
- **Adam:** $3F_{\rm FWD}$ per step, with $F_{\rm FWD}=150\,994\,944$ (`bso.py` lines 48–49; the log prints 1.51e8). So 600 steps cost 2.72e11.
- **SOAP:** 3.75e11 for 600 steps (F1c logs, `ARM` lines). It is the same $3F_{\rm FWD}$ per step plus its rotations and eigenbasis refreshes.

**Equal flops (R-H4).**
- Adam gets $K_A=\lfloor 3.75\text{e}11/(3F_{\rm FWD})\rfloor\approx 827$ steps, computed at run time from SOAP's exact logged total.
- Adam runs at $K_A$ with its own linear decay over $K_A$ steps, at the tuned rate and its two neighbours, 3 seeds, both losses. It is compared with SOAP's F1c values at 600 steps; SOAP is not rerun.
- If the best rate at $K_A$ moves to an end of those three, the extension rule applies.
- Memory is the second concern and is reported, not judged:
  - Adam: $2P$;
  - SOAP: $2P$, plus its per-matrix factors and bases, counted from the shapes.

**Code needed** (written after this contract passes, then code-audited before any run):
1. **`run_adam` in `bench/bso.py`,** plus one dispatch line in `main()`. The SOAP and bso paths are untouched; `check_repro.sh` must still print `REPRO OK` (SOAP 0.02, seed 5, 1.3642).
2. **`bench/sweepA3.sh`,** a copy of `sweep0b.sh` with:
   - `opt=adam` and the rate lists above;
   - the K argument used for the $K_A$ runs;
   - provenance as sweep0b, plus `torch.__version__` and the md5 of `torch/optim/adam.py` inside the image;
   - a completion check on the arm counts.
3. **A summary script:** `sweep_summary.py` if it accepts runs without a reference, otherwise a small `a3_summary.py`. It prints paired differences and standard errors. The code audit decides which.

**Verification.**
- `REPRO OK` before the first run.
- Clean tree; provenance identical at start and end.
- Completion counts.
- Adam has no earlier end loss to reproduce: AF1's log prints no held-out loss. So the smoke test runs one Adam arm (CE, rate 0.003, seed 5) twice, and requires an identical end ÷ floor at 4 decimals (about 30 s).

**Facts to be submitted** to `knowledge/inbox/`:
- **AF3:** Adam's rate sweep at 3 seeds, both losses, tuned rates.
- **AF4:** Adam at equal flops, against F1c.

## Stage 2a: line optima at the tuned rates (measure-only)

**Runs.** 12 runs: Adam and SOAP, each at its tuned rate (Adam from AF3; SOAP CE 0.025 and MSE 0.015 [F1c]), seeds 5, 6, 7, both losses, 600 steps.
- The training loop is exactly the stage 1 or F1c run.
- Reproduction check: end ÷ floor equals the stage 1 or F1c json value at 4 decimals; any mismatch stops the run.

**Measured at checkpoints $k\equiv5\pmod{20}$** (30 per run, as `diag.py`), with $d$ the step actually taken and $F$ = 1024 fresh sequences (seed $999+\text{SEED}$, as `diag.py`, used for nothing else):
- **`s_line`:** the minimiser of the real loss $L_F(p+s\,d)$ over a log grid from $10^{-3}$ to 32 (about 50 points, plus $s=1$), with **no cap**. A pinned end is flagged.
  - The grid top is raised from 8 to 32 because F3 and AF1 pinned at 8.
  - $L_F$ is a 1024-sequence estimate of the full-data loss.
- **`frac`** $=(L_F(p)-L_F(p+d))/(L_F(p)-L_F(p+s_{\rm line}d))$.
- **The guaranteed segment $1/m(d)$,** from `srcR.evaluate(certify=False)` (as `a1s1b_red.py`), at steps 25, 105, 305 and 505 only (decision-proportionate). With it:
  - whether `s_line` lies inside $s<1/m(d)$;
  - the constrained minimiser on $[0,\min(32,1/m(d)))$.

**Not measured:** `edge_lin`, `edge_rt`, the gain $\chi$, and the stability shares of `diag.py`, which are estimates or OH5 material. The half-batch and sampled-output readings are dropped.

**Code needed:** a new measure-only `bench/a3line.py` (from `diag.py`'s loop, with the changes above), code-audited before running.

**Fact to be submitted:** **AF5/F14** (ids proposed; the knowledge admin assigns them): `s_line`, `frac` and $1/m(d)$ at the tuned rates, 3 seeds, superseding nothing. F3 and AF1 stay, with their labels.

## Stage 2b (conditional; its own delta contract)

**When it runs:** only if a phase has mean `frac` below 0.8 across the 3 seeds.

**At the gap checkpoints,** on $F$, along the actual step $u=d$:
- **O4's $\eta^*$:** one gradient on $F$ for $\bar g\cdot u$, and one Jacobian–vector product for $u^\top Gu$; for CE, $G$ includes the softmax Hessian.
- **O5's order-k minimiser** for $k=1,\dots,8$ (`series.taylor` on $F$), on $[0,1/m(d))$.

**Split of the predicted factor.** Write $u=-\eta P m$, where $m$ is the moment and $P$ the preconditioner. Then
$$\eta^*=\frac{\bar g\cdot Pm}{\eta\,(Pm)^\top G\,(Pm)}.$$
- The numerator is the information part: the alignment of the optimizer's moment, through $P$, with the full-data gradient.
- The denominator is the operator part: the curvature along the preconditioned direction.
- Orders above 1 are the order part.

This is the line version of charter §3 stage 3's split, reported as loss: the decrease at each model's minimiser on $F$. It is used only if the model predicts `s_line` (stop condition).

## Predictions (slots for the theory admin, R-H8; written before any run)

| Id | Quantity | Theory admin's prediction (number or outcome, and its basis) |
|---|---|---|
| P1 | Adam's tuned CE rate and its 3-seed mean end ÷ floor at 600 steps | |
| P2 | Adam's tuned MSE rate and its mean; whether Adam fails abruptly above some rate, as SOAP does [F1c] | |
| P3 | Adam against SOAP at equal flops ($K_A\approx827$ against 600), each loss: the sign and size of the paired difference | |
| P4 | Mean `frac` and median `s_line` per phase (5–85, 105–485, 505–585), per optimizer and loss, at the tuned rates | |
| P5 | Whether `s_line` lies inside the guaranteed segment $1/m(d)$ at steps 25, 105, 305, 505 | |
| P6 | (stage 2b, if run) the lowest $k$ at which the order-k line minimiser is within 20% of `s_line`; and O4's $\eta^*$ against `s_line` | |

**The worker's own expectations** (contract item; weak basis, marked as such):
- **E1** (no theory basis; a guess from the shared harness): Adam's CE rate is in [0.003, 0.01], with a mean of 1.36–1.45, worse than SOAP's 1.3419 [F1c].
- **E2** (no theory basis): Adam's MSE rate is in [0.002, 0.01], with a mean of 10–16.
- **E3** (no theory basis): at equal flops, SOAP still leads on CE. MSE is undecided at 3 seeds, given SOAP's spread [F1c].
- **E4** (basis: the exact homogeneity of R-H0a, plus AF1's mid-run values): mid-run (105–485), on CE, both optimizers have `s_line` in [0.5, 2] and mean `frac` ≥ 0.85. In the tail (505–585), both have `s_line` > 2, by the schedule.
- **E5** (basis: F3's MSE values at 0.01): SOAP's early MSE `s_line` is below 1, and its `frac` is the lowest of the four cases.

## Cost (one login node, through `bench/runq.sh`; no Slurm, no allocation; any run needs the owner's yes)

Training flops use the convention above; evaluation flops are listed separately. Wall times are from the same harness: a SOAP arm takes about 13 s per 600 steps (F1c logs), and a `diag.py` Adam run with 30 checkpoints takes 40 s (AF1 log).

| Part | Runs | Training flops | Evaluation flops | Wall (estimate) |
|---|---|---|---|---|
| `check_repro.sh` | 1 | — | — | about 1 min |
| Stage 1 sweep (600 steps) | 54 (+ up to 24 for extensions) | 1.47e13 (+6.5e12) | about 0.5× training (held-out every 10 steps) | 12–15 min (+5) |
| Stage 1, equal flops ($K_A\approx827$) | 18 | 6.75e12 | as above | about 6 min |
| Stage 2a | 12 | 3.9e12 | about 9e13 (30 checkpoints × about 52 evaluations × 32 $F_{\rm FWD}$) | about 10 min, plus `srcR` at 48 points (unknown; a smoke run projects it; if the projection is over 30 min, the main agent asks before running) |
| Stage 2b (conditional) | — | — | below 1e13 | below 5 min; costed in its delta contract |

**Total:** about 1.2e14 flops and 35–60 min of one login-node GPU, in sequence through the lock.

## Done means
- Stage 1: AF3 and AF4 are submitted with full provenance, and the stop condition is met or its failure reported.
- Stage 2a: AF5/F14 is submitted, and the scale-correction decision is answered by the `frac` criterion.
- Stage 2b: run only under its own passed delta contract.

## Lookups
- **Theory relied on:**
  - BEST_STEP Theorem 3.1 (homogeneity of $r_u$) and 3.2 ($\{m<1\}\subseteq R$). Hypotheses: analytic sources of the bench model, as used in reduced stage 1b.
  - `theory/H1_removable_sources.md` (the pre-LN chain of subsets).
  - DESIGN O3, O4 (order 1, R dropped; for CE, the loss expanded to order 2) and O5. O5 is stated for squared error; its use on CE is a question for the theory admin and carries no weight until answered.
  - TOOLS T1 is not used.
  - New mathematics submitted: none. The line-homogeneity identity of R-H0a is elementary, and is stated here for the theory admin to confirm or move to `theory/`.
- **Facts used:**
  - F1c: 3 seeds; MSE preliminary.
  - F3, AF1: preliminary; one seed; untuned rates; capped by the linearised estimate.
  - F6: preliminary; one state; it says only that the GN quadratic is adequate at SOAP-sized steps.
  - AF2 and F5: not used.
  - **Facts this task will produce:** AF3 (Adam rate sweep), AF4 (equal-flop comparison), AF5/F14 (line optima at tuned rates).
- **Tried before:**
  - C6, C9, C10, OH3 and OH5 were checked.
  - Active A1 (stages 1–3), A2 and A4 were checked for overlap: none.
  - What is different from AF1 and F3: tuned rates, 3 seeds, no linearised cap, a grid top of 32, and the exact guaranteed segment. Each can change `s_line` (R-H0b).
- **Movement history checked:** `STATUS.json` directions entry A3 ("proposed", no moves). Stuck loop: no.
