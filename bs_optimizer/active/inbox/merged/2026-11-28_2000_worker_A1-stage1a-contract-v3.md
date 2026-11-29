# A1 stage 1a: contract v3 (worker submission, 2026-11-28)

v3 applies the 11 required fixes and the relevant improvements of the consolidated v2 audit (`active/audits/v2_consolidated.md`). It also applies the owner's decisions of 2026-11-28:
- **the cheap parts first** (this contract, "stage 1a"); the edge solves are decided after the owner has seen these results;
- if Slurm is used later, one locked run may use all 4 GPUs;
- **the disclosed tolerances are approved as listed**.

## Restatement

- **Goal** (charter §1): an optimizer better than SOAP on accuracy per flop, reached by understanding why SOAP works against the best step.
- **Reference** (charter §2): the best step, the lowest loss of the summed series inside R (BEST_STEP §4, Theorem 5), for a finite data set $D$.
- **Stage** (charter §3): stage 1, part a. It establishes whether the best step at this state is interior or on the edge, and how far SOAP's own step is from the edge of R. Prerequisite: published SOAP tuned with full provenance (F1c).

## Scope (stage 1a only)

One state: **CE, $\theta_{150}$, seed 5**. Measured:
1. **SOAP's own step against R** (the answer to F2's open question at this state): $\hat\rho_D(d_{\rm SOAP})$ and $\hat\rho_F(d_{\rm SOAP})$ by the root test at $K_{\rm rt}=24$ and $32$.
2. **The 4 starts**:
   - $0$;
   - $d_{\rm SOAP}$;
   - `lbmin`, the radial projection onto the linearised edge, from `stepgap.py` `ceiling` on $D$;
   - the 2-iteration preconditioned Gauss–Newton step, with its line search on $D$.
   
   For each start: $L_D$, $L_F$, the one-step decrease on $F$, and $\hat\rho_D$.
3. **Interior solves:** L-BFGS on $L_D$ from each start, in float64, at most 300 iterations; $\hat\rho_D$ is evaluated every 25 iterations and at the end.
   - **Interior candidate** (Theorem 6.1): $\hat\rho_D>1$ at both orders and $|\nabla L_D|\le10^{-4}|\nabla L_D(\theta)|$.
   - **Naming (fix 2):** $d^*$ only if it is the lowest-$L_D$ feasible point found across all 4 runs and it passes the check. A passing point that is not the lowest is "a stationary point (not $d^*$)". If $\hat\rho_D(d_{\rm SOAP})>1$ and $L_D(\theta+d^*)>L_D(\theta+d_{\rm SOAP})$, the point is relabelled "lowest found (stand-in)".
4. **Not in 1a:**
   - the edge solves;
   - the $N=2048$ sufficiency rerun;
   - the other 7 states;
   - the MALA cross-check, recorded in A1 as pending its own contract, with Theorem 5.2's criterion on $\mathbb E_{\mu_\beta}J$ and on outputs, because (U) fails under ties (§5.1).

   Each needs its own contract or the owner's decision after 1a.

## States and indexing (fix 1)

- **The state:** $\theta_k$ is the state of **published SOAP at the tuned rate** after $k$ bench steps: **CE rate 0.025** (knowledge F1c), linear decay over $K=600$, betas (0.9, 0.95), precondition frequency 10, weight decay 0. SOAP's step at $\theta_k$ is bench call $k+1$. The run takes $\theta_{150}$ and $d_{\rm SOAP}=\theta_{151}-\theta_{150}$.
- **Refresh timing:** refreshes come after the updates of calls whose internal step is a multiple of 10 (calls 11, 21, …). Call 151 updates with call 141's basis. The script prints `state["step"]` before and after.
- **Fail-safe:** `a1s1a.py` requires `YLR` and `YK` to be set, and fails otherwise, so it cannot fall back to `stepgap.py`'s default of 0.02. Both values go into `provenance.txt`.

## Data

- **$D$:** 1024 fresh sequences, generator seed 31001.
- **$F$:** 2048 fresh sequences, generator seed 31002. $F$ is used only for reporting: no start, line search or tolerance uses it.
- $D$ and $F$ are disjoint from each other and from the training stream (separate generators); the seeds go into `provenance.txt`.

## The root test (fix 10; improvement N5)

- `bench/rootR.py` is a **torch port** of `best_step/verification/tf_check.py` `radius`. It is validated against `radius` on the same coefficients, with the check logged and required to agree to $10^{-10}$ relative. It does **not** import `tf_check.py`, which is numpy and sets float64 as the default dtype at import.
- Stated parameters:
  - the fit window $k\in[K_{\rm rt}/2,K_{\rm rt}]$;
  - the max-window width 8;
  - the floor $10^{-300}$;
  - LayerNorm $\epsilon=10^{-6}$, as in the model.
- **[truncation: finite-$K_{\rm rt}$ estimate of a limsup; $K_{\rm rt}$ a parameter: 24 and 32.]**
- **Stability:** $\hat\rho$ at 24 and 32 within 5% (approved tolerance); otherwise branch (e).
- **Reported for each accepted point:** which source type sets the radius (linearised per-source rates, labelled an estimate).

## Outputs and provenance (fixes 9, 10; improvement N6)

- **Output directory:** `$SCRATCH/hn_logs/bso_A1s1a_<label>/`.
- **Contents:**
  - the full log;
  - `results.json` with every reported number;
  - `provenance.txt` with start and end blocks, identical or the run fails (as `sweep0b.sh`):
    - host, GPU, Shifter image digest;
    - git commit, with a clean `bs_optimizer/` tree;
    - the md5 of every local file imported at run time: `a1s1a.py`, `rootR.py`, `series.py`, `stepgap.py`, `diag.py`, `bso.py`, `yardstick_seq.py`, `soap.py`;
    - `YLR`, `YK`, and the data seeds;
    - the `rootR`-against-`radius` validation;
    - the `check_repro.sh` log path.
- **Commands** (one login node, through `runq.sh`):
  1. `bench/check_repro.sh` must print `REPRO OK` on that node.
  2. **Smoke test, the same code path** (fix 7): all 4 starts, the root test at 24 and 32, the gradient through the envelope fit exercised once. Only $N$ and the iteration counts are reduced: `./runq.sh A1s1a_smoke env YLOSS=ce YSEED=5 YLR=0.025 YK=600 YSTATE=150 YN=64 YNF=128 YKRT=24 YKRT2=32 YITERS=3 YOUT=$SCRATCH/hn_logs/bso_A1s1a_smoke shifter --image=nersc/pytorch:26.01.01 python -u a1s1a.py`
  3. **Pilot:** `./runq.sh A1s1a_pilot env YLOSS=ce YSEED=5 YLR=0.025 YK=600 YSTATE=150 YN=1024 YNF=2048 YKRT=24 YKRT2=32 YITERS=300 YOUT=$SCRATCH/hn_logs/bso_A1s1a_pilot shifter --image=nersc/pytorch:26.01.01 python -u a1s1a.py`
- **The smoke test reports:**
  - the time per $\hat\rho$ evaluation, with and without the gradient;
  - the peak GPU memory;
  - the projected pilot time.

## Cost (fix 6)

At the measured throughput of about 4–9e10 flop/s for float64 series, roughly:
- **root tests:** about 16 evaluations × about 1.3–2.3e12 flops (orders 24 and 32) ≈ 3e13 flops, about 10–20 min;
- **L-BFGS:** 4 × 300 iterations × about 1.5 evaluations × about 1.3e10 flops (a full-set gradient on $D$) ≈ 2.4e13 flops, about 15–30 min;
- **`lbmin`:** about 1e14 flops, about 10–20 min.

**Total about 1.5e14 flops, about 1–1.5 h.** If the smoke test projects more than 3 h, the pilot does not start, and the projection goes to the owner. Nothing is cut without the owner's yes.

## Predictions

- **Theory admin's** (from `active/audits/v2_theory.md`, carried over; the theory admin may revise them in its v3 audit):
  - no interior candidate (about 90%);
  - $1/\hat\rho_D(d_{\rm SOAP})$ in 0.25–0.40, so SOAP's step is well inside R.
- **Worker's:**
  - all 4 L-BFGS runs leave R ($\hat\rho_D<1$) before meeting the gradient test;
  - the lowest feasible point found is a start, not an interior stationary point;
  - $1/\hat\rho_D(d_{\rm SOAP})$ is in the theory admin's range;
  - $\hat\rho_F(d_{\rm SOAP})\le\hat\rho_D(d_{\rm SOAP})$ (more data, more sources).

## Decision rule

**Branches:**
- **(a)** An interior $d^*$ is found (passes and is the lowest): edge solves are not needed at this state. Report it, and the owner decides on the next states.
- **(b)** No interior candidate, as predicted: the edge solves are needed. Their contract (stage 1b) goes to the owner with the measured costs.
- **(c)** $\hat\rho_D(d_{\rm SOAP})<1$: SOAP's own step lies outside R. Report it; it bears on F2 and A2. It is not evidence about the solver.
- **(d)** The loss spread over the starts is large: this *suggests* a solver failure but cannot decide it. Report it with the run-off diagnostic (the size of the change in `head`/`hb`; CE has no penalty, BEST_STEP §4, §8).
- **(e)** $\hat\rho$ is not stable from 24 to 32: the root test is not usable at this state; report it, and the owner decides.

**Labels and routing (improvements N1, N7):** every number is "1 seed (5), 1 state, preliminary".
- SOAP facts ($\hat\rho$ of $d_{\rm SOAP}$; `lbmin`'s fresh-set decrease, saved so that A6 does not rerun this cell) go to `knowledge/inbox/`.
- Solver results go to `active/inbox/`.
- Any consequence for stage 2 is provisional until seeds 6 and 7.

## Tolerances (approved by the owner, 2026-11-28)

- radius stability 5%;
- interior gradient $10^{-4}$;
- iteration cap 300.

Sufficiency 5%/10%, the edge margin, the edge residual and the N cap apply in stage 1b.

## Lookups (WORKER_GUIDE §4; fix 11)

- **Theory relied on:**
  - BEST_STEP Theorem 5 (the explicit $\mathcal D$, root test);
  - Theorem 6.1 (the interior check: zero gradient), whose hypotheses are an interior point of R and a differentiable loss, both met;
  - Theorem 3.1 (homogeneity of $r_u$, so $\hat\rho$ has degree −1);
  - §5.1 (ties: the spread in $d$ is expected; read the spread in loss);
  - §4 and §8 (the best step may not exist without a penalty; Theorems 6–8 are not proved sufficient, hence the lowest-candidate rule).
  
  No new mathematics is submitted.
- **Facts used:** F1c (tuned rate; MSE preliminary); F2, F6 and F8, all preliminary (one seed). **Facts to be produced:** SOAP's root-test radius at CE 150, `lbmin`'s fresh-set decrease at the tuned-rate state, and the interior-solve outcome, all preliminary.
- **Tried before:**
  - F8 `lbmin` (linearised R, rate 0.02, inner Adam, unconverged): here R comes from the root test, the solves are converged and checked, from several starts, at the tuned-rate state.
  - F2 `edge_rt` (order 8, a 32-sequence batch, rate 0.02): here it is order 24/32 on 1024 and 2048 sequences, at the tuned rate.
  - OH6: needs exactly this root test, and shares `rootR.py`.
  - C6, C8: respected.
  - A2 and A6: coordinated (A6 must not rerun this cell).
  
  Why the differences can change the answer: the linearised estimate cut every capped step below SOAP's decrease at MSE 50 (F8 note), so the true R may differ materially from it.
- **Movement history checked:** A1 has none; no stuck loop.
