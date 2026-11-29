# A3 contract v2: tune published Adam, then compare Adam's and SOAP's steps with their line optima (worker, 2026-11-29)

**Status:** v2, under delta audit. It supersedes v1 (md5 12f81ad0…). Nothing has been run beyond the debug runs listed under "Stage 1 code". Every run of the sweep needs the owner's yes.

**Changes from v1** (the audits are in `active/audits/a3_v1_{theory,active,closed,knowledge}.md`):
1. **Theory F1 (required).** "`frac` is unchanged" was wrong. Only the decrease at the line optimum is invariant under a rate multiplier. `frac` at any multiplier follows from the measured line profile. $s_{\rm line}\cdot m(d)$ is invariant.
2. **Theory n1.** O5 holds on CE on $[0,(1-\delta)/m(d)]$, a closed sub-interval.
3. **Theory n2.** The information/operator split of 2b is labelled a reading, not a theorem.
4. **Theory n3.** The decision rule no longer lets the schedule-decayed tail trigger stage 2b by itself.
5. **Theory P1–P6.** The theory admin's predictions are copied into the slots.
6. **Active fix 1.** $1/m(d)$ is report-only in 2a. It does not gate 2a, and 2a can run without it.
7. **Active fix 2.** SOAP's betas are corrected to (0.9, 0.95), the project's fixed values, which are not the SOAP class defaults.
8. **Closed N1.** OH6 and C8 are cited in Lookups.
9. **Closed N2.** The "consequence of the untuned rate" clause is marked as an interpretation.
10. **Knowledge notes.**
    - AF4 carries its scope.
    - F1c's files are pinned by md5 in the summary script.
    - The flop convention is stated in AF4.
    - The SOAP line-optimum fact gets the next free F id.
11. **$K_A$ is 828, not 827.** It comes from SOAP's exact logged total, 375 313 408 000 flops, divided by $3F_{\rm FWD}=452\,984\,832$, as computed by `sweepA3.sh`.
12. **Stage 1's code is written and debug-tested.** See "Stage 1 code".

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
  - About 72–96 arms of 600–828 steps, about 10 min on one login-node GPU (projected from the debug runs; see Cost).
- **Stop condition:** each loss has a best rate inside the range, with the 3-seed mean at both neighbours worse, and the equal-flop comparison at that rate has been reported. If the best rate is still at an end after two extensions of the grid, stop and report that (no third extension without the main agent).

**Stage 2, line optima at the tuned rates (starts only after stage 1 is merged)**
- **Next decision this changes:** whether a correction of the step's overall scale is worth opening as a design task in the operator direction, on top of the bar optimizer, and what its per-step ceiling is.
  - The candidate correction is the line factor of DESIGN O4 (order 1) or O5 (order k).
  - **Ceiling:** at each checkpoint, the decrease at `s_line` minus the decrease at $s=1$ is the most any scale correction of that step can gain at that state.
  - **The rule is read on the early and mid phases** (steps 5–85 and 105–485), at the actual step ($c=1$). If mean `frac` is at least 0.9 in both phases at the tuned rates, for both optimizers and both losses, no scale-correction task is opened.
  - **The tail is read differently** (505–585; theory n3). The schedule factor, 0.16 down to 0.027, makes every step short by an exact factor, so a low tail `frac` follows from the line profile and is not a property of the optimizer. The tail is therefore read through the profile: $s_{\rm line}\times(1-(k-1)/K)$ is compared across the optimizers. It does not trigger stage 2b by itself.
  - A one-step line optimum ignores later steps (BEST_STEP §8), so a decayed tail may be right for training.
  - *Interpretation, to be kept apart from the measured numbers in the fact (closed N2):* if the rule is met, AF1's pattern reads as a consequence of the untuned rate and the schedule (see R-H0a).
- **Precision needed:**
  - `frac`, averaged over three phases (steps 5–85, 105–485, 505–585), to ±0.1 across seeds;
  - `s_line` to a factor of 1.5;
  - no finer precision.
- **Effort:**
  - Stage 2a is small: 12 measure-only runs, about 10–20 min.
  - Stage 2b (conditional, below) is small. It gets its own delta contract.
- **Stop condition:**
  - **Stage 2a** ends when the 12 runs are reported. It stops there if the `frac` criterion above is met.
  - **Stage 2b** runs only if a gap persists across the 3 seeds: mean `frac` below 0.8 in the early or mid phase, for one optimizer and loss. It stops when one of two things happens:
    - the order-k line model predicts `s_line` within 20% at 80% or more of the gap checkpoints, for the lowest such $k$;
    - $k=8$ still does not predict it. That miss then goes to the theory admin (R-H2b).

## Needed? (R-H0)

**R-H0a, theory.** Part of the question is answered exactly by the theory, and that part is computed, not measured:
- **Homogeneity of the line, exactly** (as corrected by the theory audit, F1).
  - At a fixed state, the line through a step $d$ and the line through $c\,d$ are the same line. So $s_{\rm line}(c\,d)=s_{\rm line}(d)/c$.
  - The decrease at the line optimum is unchanged.
  - **`frac` is not unchanged.** Its numerator is the decrease of the step actually taken, so $\text{frac}(c)=\big(L_F(p)-L_F(p+c\,d)\big)/\big(L_F(p)-L_F(p+s_{\rm line}d)\big)$ [exact].
  - So at one state, the measured line profile $L_F(p+s\,d)$ gives `frac` for every rate multiplier and schedule position.
  - Stage 2a reports `frac` at $c=1$. The profile is saved, so that `frac` at any other $c$ can be read from it.
  - Under a quadratic line profile (O4's model), $\text{frac}=(2x-1)/x^2$ with $x=s_{\rm line}$. So `frac` ≥ 0.9 exactly when $x\in[0.76,1.46]$ [exact for the quadratic; a model, checked against the grid].
  - By Theorem 3.1, $m(c\,d)=c\,m(d)$. So $s_{\rm line}\cdot m(d)$ is invariant under the rate and the schedule factor at a fixed state: whether the line optimum lies inside the guaranteed segment depends only on the state and the direction.
  - In both optimizers, the rate and the linear decay $(1-(k-1)/K)$ only multiply the step. Adam's and SOAP's directions do not depend on the rate at a given state.
  - So at one state, `s_line` at rate 0.003 is $\eta_{\rm tuned}/0.003$ times `s_line` at the tuned rate.
  - Late in training, the schedule factor makes every step short by the same exact factor. At step 585 of 600 that factor is $1-584/600=0.027$.
  - So AF1's "short of the line optimum" at an untuned rate, and the late shortfall of both optimizers [F3, AF1], are partly fixed by this identity. Only the comparison at tuned rates and the same schedule position says anything about the optimizers. This is why stage 1 comes first. The states themselves differ with the rate, so the identity does not settle the comparison.
- **The line factor at order 1** is given exactly for $\Phi_1$ by DESIGN O4, $\eta^*=-\bar g\cdot u/u^\top Gu$ [exact for $\Phi_1$ on $\mathbb R^P$; truncation: order 1, R dropped; for CE also the loss expanded to order 2].
- **The line factor at order k** is given by DESIGN O5, $\phi_k$ [exact; its minimisers converge to the true line minimiser inside $\rho(u)$ as $k\to\infty$].
  - **O5 holds on CE on a closed sub-interval** $[0,(1-\delta)/m(d)]$, for a fixed $\delta>0$ (theory audit, Question 1).
    - The partial sums converge uniformly there, because $\rho(d)\ge1/m(d)$, and CE is continuous in the outputs.
    - So the minimisers of the order-k objective converge to the true line minimiser on that interval, when it is unique [exact].
    - Uniformity can fail at the open endpoint, so the open interval is not used.
    - Stage 2b uses $\delta=10^{-3}$, the margin of reduced 1b.
  - **O4 on CE** is the minimiser of the order-1 output model with the loss expanded to order 2 (Gauss–Newton with the softmax Hessian). It is not exact for $\Phi_1$ on CE.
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
- Published defaults: betas (0.9, 0.999), eps 1e-8, weight decay 0. These are Adam's class defaults, the same as AF1.
- SOAP runs at the project's fixed settings, as in F1c: betas (0.9, 0.95), weight decay 0, precondition frequency 10. These are not SOAP's class defaults (0.95, 0.95, 0.01); see A1, Stage 0 checklist, "Settings".
- Only the rate is tuned, for either optimizer, so the comparison is valid.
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
- Adam gets $K_A=\lfloor 375\,313\,408\,000/(3F_{\rm FWD})\rfloor=828$ steps. `sweepA3.sh` computes this from SOAP's exact logged total in F1c `ce_s5.json`; the debug check printed 828.
- Adam runs at $K_A$ with its own linear decay over $K_A$ steps, at the tuned rate and its two neighbours, 3 seeds, both losses. It is compared with SOAP's F1c values at 600 steps; SOAP is not rerun.
- If the best rate at $K_A$ moves to an end of those three, the extension rule applies.
- Memory is the second concern and is reported, not judged:
  - Adam: $2P$;
  - SOAP: $2P$, plus its per-matrix factors and bases, counted from the shapes.

**Stage 1 code** (written 2026-11-29 and uncommitted; it needs a code audit before the sweep):
1. **`bench/bso.py`,** md5 `567a977ac9d93cb6a6525179399a6761` (was 1b727493…; the diff is 27 insertions and 2 deletions).
   - **New `run_adam`:** `torch.optim.Adam(lr=lr0, betas=(0.9, 0.999), eps=1e-8, weight_decay=0)`, in the same loop as `run_soap`: same start, `make_pool` batches, linear decay and evaluation. It counts $3F_{\rm FWD}$ per step and reports state $2P$.
   - **Dispatch:** one line in `main()`, `{"soap": run_soap, "adam": run_adam}.get(opt, run_bso)`, plus one line in the docstring.
   - **The SOAP and bso paths are byte-identical.** The debug run gave SOAP 0.02, CE, seed 5, 60 steps: flops 3.81e10, as before. `check_repro.sh` must still print `REPRO OK` (1.3642) before the sweep.
2. **`bench/sweepA3.sh`** (new), md5 `9679e09256b7d3cb97dd8b494b1b31dc`, a copy of `sweep0b.sh`.
   - **Modes:** `sweep` runs 600 steps at the rate lists above. `eqflop` runs $K_A$ steps, computed from F1c, at the rates in `A3_CE_R` and `A3_MSE_R`.
   - **Grid extensions** override the lists through `A3_CE_R` and `A3_MSE_R`. It refuses to overwrite a finished directory.
   - **Provenance** is as sweep0b, plus `torch.__version__`, the md5 of the image's `torch/optim/adam.py` (8216551e…) and the md5s of the F1c files. Start and end must match. The clean-tree check aborts on any uncommitted change.
   - **Completion check:** arm counts, and every arm is `adam`.
   - **`SMOKE=1`** runs one CE arm twice and requires an identical end ÷ floor.
   - **`A3_DEBUG=1`** is allowed only with an output directory under `$SCRATCH/hn_logs/dbg_a3_*`. It skips the clean-tree abort and stamps "DEBUG RUN, NOT ADMISSIBLE".
3. **`bench/a3_summary.py`** (new), md5 `be8bda8bce32a8bc41c97846db430afb`.
   - **Per loss:** the table, the best rate with paired differences and standard errors as in `sweep_summary.py`, and whether the best rate is INSIDE the range or AT AN END.
   - **Against SOAP:** Adam minus F1c SOAP, paired by seed, with its reading at 2 SE. In sweep mode this is per step; in eqflop mode it is at equal flops, with both totals printed.
   - **F1c pinned** (knowledge note): the six F1c jsons and `summary.txt` (75102623…) are pinned by md5. Any mismatch prints `REFERENCE MD5 MISMATCH`, and `sweepA3.sh` exits 6.
   - `sweep_summary.py` was not reused, because it has no equal-flop comparison and no md5 pin.

**Debug runs** (2026-11-29, login31, through `runq.sh` under `timeout 10m`; outputs in `$SCRATCH/hn_logs/dbg_a3_{bso,time,smoke}/`; not results):
- **`dbg_a3_bso`:** CE, seed 5, 60 steps, Adam 0.003 twice and SOAP 0.02. Adam gave 2.5518 twice. SOAP gave flops 3.81e10. Total time 5 s.
- **`dbg_a3_time`:** MSE, seed 5, 100 steps, Adam at 0.003, 0.005, 0.007, 0.01 and SOAP at 0.02, 0.025. The cumulative stamps were 3, 4, 4, 5, 8 and 10 s, and the process wall time was 16.7 s.
  - Adam: about 0.67 s per 100 steps after the first arm (±0.33 s, from integer stamps).
  - SOAP: about 2.5 s per 100 steps.
  - Start-up (shifter, imports, batch pool): about 7–9 s per process.
- **`dbg_a3_smoke`:** `sweepA3.sh` with `SMOKE=1 A3_K=30 A3_DEBUG=1`. It printed `SMOKE DETERMINISTIC 3.0357 = 3.0357`. The provenance check correctly reported `PROVENANCE CHANGED`, because another agent added files to the tree during the run. That check works as intended. Total wall time 33 s.
- **`a3_summary.py`** run on F1c's own files reproduces F1c's tables and tuned rates exactly (CE 0.025, 1.3419; MSE 0.015, 10.8754), with all 7 md5 pins matching. The eqflop K check printed 828.

**Verification.**
- `REPRO OK` before the first run.
- Clean tree; provenance identical at start and end.
- Completion counts.
- Adam has no earlier end loss to reproduce: AF1's log prints no held-out loss. So the smoke test runs one Adam arm (CE, rate 0.003, seed 5) twice, and requires an identical end ÷ floor at 4 decimals (about 30 s).

**Facts to be submitted** to `knowledge/inbox/`:
- **AF3:** Adam's rate sweep at 3 seeds, both losses, tuned rates.
- **AF4:** Adam at equal flops, against F1c. Its scope is stated in the fact (knowledge note):
  - this bench, one size;
  - 600 SOAP steps against $K_A=828$ Adam steps;
  - published Adam defaults, and SOAP at the project's fixed betas;
  - the flop convention (matrix products only, with both optimizers' elementwise work excluded);
  - the MSE half is preliminary, as F1c is.

## Stage 2a: line optima at the tuned rates (measure-only)

**Runs.** 12 runs: Adam and SOAP, each at its tuned rate (Adam from AF3; SOAP CE 0.025 and MSE 0.015 [F1c]), seeds 5, 6, 7, both losses, 600 steps.
- The training loop is exactly the stage 1 or F1c run.
- Reproduction check: end ÷ floor equals the stage 1 or F1c json value at 4 decimals; any mismatch stops the run.

**Measured at checkpoints $k\equiv5\pmod{20}$** (30 per run, as `diag.py`), with $d$ the step actually taken and $F$ = 1024 fresh sequences (seed $999+\text{SEED}$, as `diag.py`, used for nothing else):
- **`s_line`:** the minimiser of the real loss $L_F(p+s\,d)$ over a log grid from $10^{-3}$ to 32 (about 50 points, plus $s=1$), with **no cap**. A pinned end is flagged.
  - The grid top is raised from 8 to 32 because F3 and AF1 pinned at 8.
  - $L_F$ is a 1024-sequence estimate of the full-data loss.
- **`frac`** $=(L_F(p)-L_F(p+d))/(L_F(p)-L_F(p+s_{\rm line}d))$.
- **The line profile** $L_F(p+s\,d)$ on the whole grid is saved per checkpoint, so `frac` at any multiplier can be read from it (F1).
- **The guaranteed segment $1/m(d)$, report-only** (active fix 1). It does not enter the stage 2a decision, which uses the uncapped `s_line` on the real loss, so 2a can run without it.
  - It comes from `srcR.evaluate(certify=False)` (as `a1s1b_red.py`), at steps 25, 105, 305 and 505 only.
  - If srcR is still being debugged when 2a runs, the 4 checkpoint states $p$ and steps $d$ per run are saved, and $1/m(d)$ is added later as a cheap delta.
  - With it are reported $s_{\rm line}\cdot m(d)$, which is invariant under the rate, and:
  - whether `s_line` lies inside $s<1/m(d)$;
  - the constrained minimiser on $[0,\min(32,1/m(d)))$.

**Not measured:** `edge_lin`, `edge_rt`, the gain $\chi$, and the stability shares of `diag.py`, which are estimates or OH5 material. The half-batch and sampled-output readings are dropped.

**Code needed:** a new measure-only `bench/a3line.py` (from `diag.py`'s loop, with the changes above), code-audited before running.

**Facts to be submitted:** **AF5** (Adam) and **the next free F id** (SOAP); the knowledge admin assigns the ids in merge order.
- They hold `s_line`, `frac` at $c=1$, the saved profiles, and $1/m(d)$ when it is available, at the tuned rates and 3 seeds.
- They supersede nothing. F3 and AF1 stay, with their labels.
- Interpretations are kept apart from the measured numbers.

## Stage 2b (conditional; its own delta contract)

**When it runs:** only if the early or mid phase has mean `frac` below 0.8 across the 3 seeds. The tail does not count (theory n3).

**At the gap checkpoints,** on $F$, along the actual step $u=d$:
- **O4's $\eta^*$:** one gradient on $F$ for $\bar g\cdot u$, and one Jacobian–vector product for $u^\top Gu$. For CE, $G$ includes the softmax Hessian, so this is order 1 with the loss expanded to order 2.
- **O5's order-k minimiser** for $k=1,\dots,8$ (`series.taylor` on $F$), on the closed interval $[0,(1-\delta)/m(d)]$ with $\delta=10^{-3}$ (theory n1). This needs $m(d)$, so 2b needs srcR.

**Split of the predicted factor.** Write $u=-\eta P m$, where $m$ is the moment and $P$ the preconditioner. Then
$$\eta^*=\frac{\bar g\cdot Pm}{\eta\,(Pm)^\top G\,(Pm)}.$$
- *Reading, not a theorem* (theory n2; both factors depend on $Pm$):
  - the numerator reads as the information part, the alignment of the optimizer's moment, through $P$, with the full-data gradient;
  - the denominator reads as the operator part, the curvature along the preconditioned direction.
- Orders above 1 are the order part.

This is the line version of charter §3 stage 3's split, reported as loss: the decrease at each model's minimiser on $F$. It is used only if the model predicts `s_line` (stop condition).

## Predictions (the theory admin's, R-H8; written before any run)

Copied from `active/audits/a3_v1_theory.md`. The theory admin's file is authoritative, and it may revise these for v2.

Bases: [T] theory, [F] facts, [W] weak (facts at other rates, no theory).

| Id | Prediction | Basis |
|---|---|---|
| P1 | Adam's tuned CE rate is 0.005–0.01 (60%). Its 3-seed mean end ÷ floor is 1.36–1.42, worse than SOAP's 1.3419 (75%) | [W] |
| P2 | Adam's tuned MSE rate is 0.003–0.01 (55%), with a mean of 11–16. It fails abruptly: a sharp rise within one or two grid steps above the tuned rate (60%) | [W] |
| P3 | At equal flops ($K_A$ against 600): on CE, SOAP is better by 0.01–0.05 at 2 SE (65%); on MSE, not decided at 2 SE (60%) | [W] |
| P4 | Early (5–85): median `s_line` 1–3, mean `frac` 0.6–0.95. Mid (105–485): median `s_line` 0.6–1.4, mean `frac` 0.8–0.95. Tail (505–585): median `s_line` 2–8, mean `frac` 0.3–0.8. SOAP's early MSE `frac` is the lowest of the four cases (55%). $\text{frac}\approx(2x-1)/x^2$ within 0.1 at 70% or more of mid-run checkpoints | [T] scaling and the quadratic; [F] AF1, F3 |
| P5 | $s_{\rm line}\,m(d)<1$ at steps 105, 305 and 505 (75% each), and at step 25 (50%) | [T] invariance; [F] reduced 1b |
| P6 | (2b) O4's $\eta^*$ is within 20% of `s_line` at 60% or more of the mid-run gap checkpoints, so $k=1$ there (65%). Where $s_{\rm line}>2$, the lowest $k$ is 2–3 (60%) | [F] F6; [T] O5 on CE |
| Decision | Under v1's rule, `frac` ≥ 0.9 is not met in every phase (85%), because of the tail; v2 reads the tail apart (n3). Mid-run alone, it is met for SOAP on CE (55%) | [T] |

**The worker's own expectations** (contract item; weak basis, marked as such):
- **E1** (no theory basis; a guess from the shared harness): Adam's CE rate is in [0.003, 0.01], with a mean of 1.36–1.45, worse than SOAP's 1.3419 [F1c].
- **E2** (no theory basis): Adam's MSE rate is in [0.002, 0.01], with a mean of 10–16.
- **E3** (no theory basis): at equal flops, SOAP still leads on CE. MSE is undecided at 3 seeds, given SOAP's spread [F1c].
- **E4** (basis: the exact homogeneity of R-H0a, plus AF1's mid-run values): mid-run (105–485), on CE, both optimizers have `s_line` in [0.5, 2] and mean `frac` ≥ 0.85. In the tail (505–585), both have `s_line` > 2, by the schedule.
- **E5** (basis: F3's MSE values at 0.01): SOAP's early MSE `s_line` is below 1, and its `frac` is the lowest of the four cases.

## Cost (one login node, through `bench/runq.sh`; no Slurm, no allocation; any run needs the owner's yes)

Training flops use the convention above; evaluation flops are listed separately.

**Wall times for stage 1** are projected from the debug runs.
- An Adam arm takes about 4 s per 600 steps (0.67 s per 100 steps, ±50% from integer stamps).
- Each process (one seed and loss) adds about 8–12 s of start-up.
- Each provenance block makes several shifter calls, about 30 s in total.
- The SOAP arm takes about 15 s per 600 steps in the same timing, consistent with F1c's 13 s.

**Later stages:** a `diag.py` Adam run with 30 checkpoints takes 40 s (AF1 log).

| Part | Runs | Training flops | Evaluation flops | Wall (estimate) |
|---|---|---|---|---|
| `check_repro.sh` | 1 | — | — | about 25 s (the runq log of 2026-11-29: 10:21:52–10:22:14) |
| Stage 1 sweep (600 steps) | 54 arms in 6 processes (+ up to 24 arms for extensions) | 1.47e13 (+6.5e12) | about 0.5× training (held-out every 10 steps) | about 5 min (6 × 10 s start-up + 54 × 4 s + 30 s); 3–7 min given the timing error; extensions +2 min |
| Stage 1, equal flops ($K_A=828$) | 18 arms in 6 processes | 6.75e12 | as above | about 3 min (6 × 10 s + 18 × 5.5 s + 30 s) |
| Stage 2a | 12 | 3.9e12 | about 9e13 (30 checkpoints × about 52 evaluations × 32 $F_{\rm FWD}$) | about 10 min, plus `srcR` at 48 points (unknown; a smoke run projects it; if the projection is over 30 min, the main agent asks before running) |
| Stage 2b (conditional) | — | — | below 1e13 | below 5 min; costed in its delta contract |

**Total:** about 1.2e14 flops. Stage 1 takes about 10 min, and stage 1 with stage 2a 25–50 min, of one login-node GPU, in sequence through the lock.

**Before the sweep:**
- `bench/a1s1b_red.py` has another agent's uncommitted edits, and the clean-tree abort fires until the main agent commits or reverts them (active admin, condition 2).
- The A3 code must be committed after its code audit.
- `check_repro.sh` must print `REPRO OK`.
- The owner says yes.

## Done means
- Stage 1: AF3 and AF4 are submitted with full provenance, and the stop condition is met or its failure reported.
- Stage 2a: AF5 and the SOAP fact are submitted, and the scale-correction decision is answered by the `frac` criterion.
- Stage 2b: run only under its own passed delta contract.

## Lookups
- **Theory relied on:**
  - BEST_STEP Theorem 3.1 (homogeneity of $r_u$) and 3.2 ($\{m<1\}\subseteq R$). Hypotheses: analytic sources of the bench model, as used in reduced stage 1b.
  - `theory/H1_removable_sources.md` (the pre-LN chain of subsets).
  - DESIGN O3, O4 (order 1, R dropped; for CE, the loss expanded to order 2) and O5.
  - O5 holds on CE on $[0,(1-\delta)/m(d)]$, as confirmed by the theory audit. The theory admin may add the one-line remark to DESIGN O5.
  - TOOLS T1 is not used.
  - New mathematics submitted: none. The line-homogeneity identities of R-H0a ($s_{\rm line}$ scaling, $\text{frac}(c)$ from the profile, invariance of $s_{\rm line}m(d)$) were confirmed by the theory audit and are elementary.
- **Facts used:**
  - F1c: 3 seeds; MSE preliminary.
  - F3, AF1: preliminary; one seed; untuned rates; capped by the linearised estimate.
  - F6: preliminary; one state; it says only that the GN quadratic is adequate at SOAP-sized steps.
  - AF2 and F5: not used.
  - **Facts this task will produce:** AF3 (Adam rate sweep), AF4 (equal-flop comparison, with its scope), and AF5 plus the next free F id (line optima at tuned rates).
- **Tried before:**
  - C6, C9, C10, OH3 and OH5 were checked.
  - **OH6** is the derivative-of-the-gap solve of SOAP's settings, whose $h$ contains an overall rate factor. A3 is not a repeat of it: A3 measures the line factor of each actual step (charter §3 stage 3), with no derivative solve over $h$.
  - **C8** is the rejected Plan v2, "tune settings first, then design". A3 is not a repeat of it either: it explains before any design, and tunes only the rate of the baseline (charter §4).
  - Any scale-correction task that follows from stage 2 must state how it differs from OH6's rate factor and from C8 (closed N1).
  - Active A1 (stages 1–3), A2 and A4 were checked for overlap: none.
  - What is different from AF1 and F3: tuned rates, 3 seeds, no linearised cap, a grid top of 32, and the exact guaranteed segment. Each can change `s_line` (R-H0b).
- **Movement history checked:** `STATUS.json` directions entry A3 ("proposed", no moves). Stuck loop: no.
