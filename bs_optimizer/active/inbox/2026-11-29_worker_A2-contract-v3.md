# A2 contract v3: SOAP's MSE failures above rate 0.02, against the root-test estimate of R

Written by a worker, 2026-11-29, for `active/A2_explain_mse_instability.md`. **Unaudited as v3** (delta audit asked for). It was written in `$SCRATCH/hn_logs/held/a2/`, not the repo, because provenance-checked runs held the repo; the main agent copies it in. Nothing has run for it apart from light debug runs of the code, and nothing measured by them is kept (§4). Any measuring run needs the owner's yes, and goes through `bench/runq.sh` on one login node.

**What v3 changes against v2** (md5 ed152568…):
- **The rule changed.** Charter §2 and R-H2a were rewritten on 2026-11-29 (commit 4df44ae, owner): R is computed by the simplest method that meets the decision's precision, usually the root test on the series' own terms in real arithmetic, with its error stated.
  - This decision needs $m$ to about ±20% (§Decision). The root test at order 24 has a stated error of 2–9% (stage 1a: 24→32 drift −4.4% on D, −6.4% on F at SOAP's step, 9.3% at the `ceiling` start [F10, F12]).
  - So $m$ is now $1/\hat\rho_{24}$ from `bench/rootR.py`, and **srcR is dropped entirely**: no complex arithmetic, no Newton, no source zeros.
- **Consequences:**
  - **What is estimated.** The root test estimates the radius of the outputs' series itself, i.e. where **R** ends along $d$, not Theorem 3.2's subset $S$. The labels change from "outside S (R undecided)" to "outside the root-test estimate of R" (a [truncation: finite K]), with an undetermined band $0.9\le m<1.1$ for its error.
  - **Dropped as moot:**
    - the $\hat m$ question of v2's branch B (the root test already estimates R);
    - the pole-type flag (theory n2): the root test has no attaining source, and removable poles do not bound its radius;
    - the srcR dependency (active audit).
  - **The step-2 check.** The step-2 proportionality of the two runs' steps stays an exact pass/fail check. The ratio of the two $m$ values is now only reported. The root test is homogeneous only up to its window envelope, so that ratio, and $m(\rho d)/(\rho\,m(d))$, are checks of the estimator, read against its 2–9%, and no longer pass/fail.
  - **The predictions need re-checking.** P1–P7 were written for Theorem 3's $m$, which counts the removable tanh and softmax poles. The root test estimates the radius of R, which is at least as large ($1/\hat\rho\lesssim m$ up to the estimator's error). The theory admin is asked to restate P1–P6 for the root test (§5). P7 stands.
- Kept from v2: the closed fix (exclusive branches, A only beyond B's 1.5× band on $m_B/\eta$), the knowledge notes, and the fixes to the task file (§8; line 13's fix is updated for the new rule).

## Decision (R-H00)

- **Next decision this changes:** whether "keep SOAP's step inside R" is a theory-backed candidate design for MSE. The design would be an order-$k$ scale along SOAP's direction, capped by the radius along it (DESIGN O5). It would be recorded as a candidate for stage 4, and its contract would wait for A1 stages 1–3 (charter §3).
  - The alternative outcome is that the failure is not decided by one-step membership of the step in R. Then it lies outside BEST_STEP's scope (§8, "anything about more than one step or about the final loss"), is recorded as a fact, and no R-based design is pursued for it.
- **What it is worth (preliminary):** the best run per seed is 10.9529 (seed 5, rate 0.03), 8.7015 (seed 6, 0.025) and 11.0251 (seed 7, 0.015) [F1c]. Their mean is 10.23, against 10.8754 at the tuned rate [F1c], so about 6% of end ÷ floor on MSE at 600 steps. This is an indication only: the best rate is chosen after the fact, one run per cell.
- **Precision that decision needs:** a classification per pair (§6), not a number.
  - $m$ to about ±20%. The root test at order 24 (2–9%) meets it (R-H2a).
  - The sign of $\Delta L_P$, only where its size exceeds 1e-3 of the loss.
- **Expected effort: small.** 8 short runs of 150 steps with a real-arithmetic root test per step. Measured cost is in §7.
- **Stop condition:** the four pairs, steps 1–150, are computed, and one branch of §6 is read off. Nothing is extended (steps, seeds, rates, higher orders, source zeros) inside this contract.

## Restatement (charter §6)

- **Goal:** the best optimizer per flop. Tuned published SOAP is the reference point.
- **Reference:** R as the owner defines it (BEST_STEP §3), estimated along each step by the root test at order 24 with its stated error. The estimate is never used to question the definition.
- **Stage:** stage 3, on SOAP's MSE runs above its tuned rate. It decides the priority of one stage-4 candidate and builds nothing.

## Needed? (R-H0)

- **R-H0a, theory.**
  - BEST_STEP does not decide the question. The failure is in the end loss after 600 steps, and §8 lists "anything about more than one step or about the final loss" as not proved. No theorem says that a step outside R raises the loss; R only bounds where the best step is sought (Theorem 5).
  - Where R ends along a given step is defined by the series (BEST_STEP §3). Under charter §2 (2026-11-29) it is computed by the root test (the Cauchy–Hadamard limsup on $K$ terms, Theorem 5), with its error, because that error (2–9%) is within the ±20% this decision needs.
  - The task computes that, and measures what the theory does not decide: whether being outside R (estimated) goes with the failure.
- **R-H2a.**
  - The estimator is the root test at $K=24$ [truncation: finite K; 2–9% at orders 24–32, F10, F12].
  - The needed precision is ±20%, so it meets the need.
  - The exact source-zero computation would be more complex, and no part of the decision needs it.
  - `edge_lin` is not used: it is linearised and has no error bound here.
- **R-H0b, knowledge.** Not measured.
  - F2 gives `edge_lin` and an order-8 batch root test at MSE 0.01 and 0.03, seed 5 only, at rates that do not fail; there is no failing-against-fine comparison.
  - F3 and F8 are one seed, at a rate that does not fail.
  - F1c gives the end losses and, in its logs, the trajectories of §3.
  - No fact gives a root-test radius at order 24 along SOAP's MSE steps.
- **R-H0c, closed.**
  - C9 closed only the task of making the root test stable enough to serve as the exact edge. This contract opens no estimator study: it uses the root test at one order, with its error stated, as charter §2 now prescribes. The record that it drifts 2–9% stays, and is the error used here.
  - C10: no certification.
  - `closed/SUMMARY.md`: no linearised estimate is used as R or as a cap.
  - C6: the runs use published SOAP.
  - OH2 concerns a different object.
- **So the task is:** a computation of R along SOAP's actual steps by the method the charter prescribes for this precision, plus a measurement of what the theory does not decide.

## 3. Lookup that reshapes the task (existing logs, nothing run)

The fact submission `knowledge/inbox/2026-11-29_1700_worker_A2-mse-plateau-fact.md` (md5 14db7ab0…, committed by the main agent) holds the extraction command and its md5s.

| Pair (seed: fine → failing rate) | step 20 | step 50 | step 100 | step 600 | F1c end ÷ floor |
|---|---|---|---|---|---|
| seed 6: 0.025 → 0.03 | 117.49 → 120.25 | 83.08 → 114.28 | 36.07 → 100.04 | 11.11 → 32.69 | 8.70 → 25.57 |
| seed 7: 0.02 → 0.025 | 121.05 → 121.64 | 109.99 → 115.38 | 81.36 → 98.06 | 15.33 → 34.64 | 12.00 → 27.11 |
| seed 5: 0.04 → 0.05 | 125.16 → 129.49 | 102.75 → 126.87 | 55.04 → 123.62 | 14.22 → 83.51 | 11.15 → 65.31 |
| seed 5: 0.02 → 0.025 (milder) | 126.79 → 126.09 | 116.70 → 116.61 | 87.82 → 93.55 | 18.56 → 29.65 | 14.53 → 23.21 |

The table shows raw held-out MSE (floor 1.28); one run per cell, so each pair is one seed and preliminary.

**Reading (interpretation):**
- The failures are plateau stalls, not blow-ups. The gap opens between steps 20 and 100.
- No failing run moves upward over steps 10–150.
- The failure is not monotone in the rate [F1c].
- **Consequence:** the measurement window is steps 1–150.

## 4. What is computed and measured

**Runs.** Published SOAP (`soap.py` md5 d90c23e2…), settings as F1c, MSE, steps 1–150 of the K = 600 schedule. The eight runs are: seed 6 at 0.025 and 0.03; seed 7 at 0.02 and 0.025; seed 5 at 0.04 and 0.05, and at 0.02 and 0.025.

**Per step $t=1..150$,** with $d_t=\theta_{t+1}-\theta_t$ (SOAP's actual step, the float64 difference of the float32 states):
1. **$m_B(d_t)=1/\hat\rho_{24}$** on the step's own 32-sequence batch.
   - $\hat\rho_{24}$ is `rootR.radius_from_norms` of the per-order 2-norms of the read-out Taylor coefficients along $d_t$. The coefficients come from `series.taylor`, orders 0..24, in real float64. This is the stage-1a root test (window 8, fit over $[K/2,K]$), at the order and with the code of F10.
   - **[truncation: finite K = 24; error 2–9%]**
   - The band is "inside" for $m<0.9$, "undetermined" for $0.9\le m<1.1$, and "outside the estimate of R" for $m\ge1.1$.
   - $m_B/\eta_t$ is reported too.
2. **$m_P$:** the same, every 5 steps, on a fixed probe set $P$ of 256 fresh sequences (seed 42000 + seed), as the data set parameter.
3. **$\Delta L_P(t)=L_P(\theta_{t+1})-L_P(\theta_t)$,** in float64.
4. **$\eta_t$ and $\|d_t\|$.**
5. **Reproduction gate:** the held-out loss at steps 10, 20, …, 150 must equal the F1c json to relative 1e-4; otherwise the run stops.
6. **Step-2 check.**
   - Published SOAP skips its update at step 1, so $d_1=0$. At step 2 both runs of a pair are at $\theta_0$ with the same batch and statistics, so $d_2^{\rm fail}=\rho\,d_2^{\rm fine}$.
   - **Pass/fail (a mismatch is a bug):** the steps per unit rate agree to relative 1e-5.
   - **Reported only, read against the 2–9% error:**
     - $m_B(d_2^{\rm fail})/m_B(d_2^{\rm fine})$ against $\rho$;
     - $m(\rho\,d_2^{\rm fine})/(\rho\,m(d_2^{\rm fine}))$.
   - The root test's envelope (the maximum of $n_js^j$ over a window) is not exactly $s^k$ times the window maximum of $n_j$, so these are not exact identities.

**Not computed:**
- source zeros, $m$ of Theorem 3, $\hat m$, srcR (charter §2: not needed at this precision);
- higher orders;
- `edge_lin` (no error bound);
- $\eta p\lambda$ (OH4);
- anything after step 150.

**Code** (in `$SCRATCH/hn_logs/held/a2/`, for the main agent to copy into `bench/`; not code-audited):
- `a2_steps.py`, md5 1af79b5acd4709baa021aee56971006e:
  - it imports `yardstick_seq`, `bso` (`make_pool`, `F_FWD`, `rot_flops`), `series` and `rootR`, and no longer `srcR`;
  - `YBENCH` points it at `bench/` when it runs from elsewhere;
  - `YMSTUB=1` (`m=\|d\|`) remains for debugging the loop only.
- `run_a2_steps.sh`, md5 2941ce24abcc208de5c2da03c88a9336: as v2's, with its file list `rootR.py` in place of `srcR.py` and the contract path set to v3.
- **The `bso.py` pin:** the committed version at run time. The A3 edit adds `run_adam` only.

**Debug runs** (coordinator's permission; login31, `runq.sh`, `timeout 10m`, outputs in `$SCRATCH/hn_logs/dbg_a2_*`; nothing measured is kept):
- `dbg_a2_stub1` and `dbg_a2_real1` (v2's code): as in v2.
- **`dbg_a2_rt1`** (this code; seed 6, rates 0.025 and 0.03, 10 steps, probe 256): `A2STEPS SEED 6 OK`, 11.2 s in all. The held-out losses at steps 10 equal F1c exactly (relative 0.0) at both rates; $d_1=0$; step-2 proportionality 5.4e-7 (pass); reported root-test ratio 1.2000001 against 1.2, and $m(\rho d)/(\rho\,m(d))$ off by 4e-16 (the envelope picked the same orders here); no non-finite norm. The $m$ values it printed are not kept and not read (debug, 10 steps).

## 5. Predictions (written before any run)

Worker's expectation, not a prediction: most steps in both runs of each pair are outside the root-test estimate of R over steps 10–100, with comparable $m_B/\eta$. So branch B, about 65%.

**For the theory admin:**
- P1–P6 of `active/audits/a2_v1_theory.md` were made for Theorem 3's $m$. The root test estimates the radius of R, which in this model is at least $1/m$ (H1 E1), so $m_{\rm rt}\lesssim m$ up to 2–9%.
- The theory admin is asked to restate P1–P6 for $m_{\rm rt}$ (same ids, same quantities, with $m_B$ now the root test), or to confirm them.
- **P7 stands:** reproduction at steps 10–150 in all 8 runs.
- **P8, restated:** the step-2 proportionality passes in all four pairs (exact). The reported root-test ratios are within 9% of $\rho$.

## 6. Branches (exclusive)

**Per pair, over steps 20–100:**
- $\rho$, the rate ratio;
- $q$ = (median $m_B/\eta_t$, failing run) ÷ (median $m_B/\eta_t$, fine run);
- $f_{\rm fine}$, the fraction of the fine run's steps with $m_B\ge1.1$;
- $f_{\rm fail}^{\rho}$, the fraction of the failing run's steps with $m_B/\rho\ge1.1$, rate-matched.

Steps in the undetermined band are counted in neither fraction and are reported.

**The branches:**
- **B, no separation:** in at least 3 of the 4 pairs, $q\le1.5$ and $|f_{\rm fail}^{\rho}-f_{\rm fine}|<0.3$. A cap at R would cut the fine runs' steps as much as the failing ones'. The failure is recorded as not decided by one-step membership in R (estimated), and no task is opened by default.
- **A, separation:** in at least 3 of the 4 pairs, all three clear pairs included, all of the following hold:
  - $q>1.5$;
  - the failing run's median $m_B\ge1.1$;
  - either the fine run's median $m_B<0.9$, or $f_{\rm fail}^{\rho}-f_{\rm fine}\ge0.3$ and those steps carry at least 70% of the failing run's non-negative $\Delta L_P$.

  A pair that meets B is never read as A. Then the scale capped by the radius along SOAP's step (DESIGN O5) is recorded as a stage-4 candidate for MSE. It is not built here.
- **C, mixed:** anything else, or more than 10% of a pair's steps undetermined or non-finite. Recorded as a preliminary fact; no task.

The margins (1.5×, 0.3, the 0.9–1.1 band) are wide against the estimator's 2–9%, so the error cannot move a pair between A and B unless it sits on a boundary, and a pair on a boundary is reported as such.

## 7. Cost (measured in the debug run; no run without the owner's yes)

- **Measured** (`dbg_a2_rt1`, A100-PCIE-40GB, login31): $m_B$ 0.28 s per evaluation (32 sequences, order 24), $m_P$ 0.40 s (256 sequences), everything else 0.22 s per step (SOAP step, probe losses, held-out, start-up spread over 20 steps). So **about 0.5 s per step** (0.58 s on the steps that also compute $m_P$).
- **Projected full run** (from the measured means, the driver's `full_run_s`): 8 × 150 × 0.28 + 8 × 30 × 0.40 + 8 × 150 × 0.22 = **about 705 s, about 12 min**, plus about 10 s of start-up for each of the 3 seed processes. Smoke (`YSTEPS=5`, 8 runs) about 30 s.
- **Flops** (estimate, matrix products only): a Taylor pass to order 24 costs about 25·26/2 ≈ 325 batch forwards (Cauchy products), so about 4.9e10 per $m_B$ (forward on 32 sequences 1.51e8, F1c) and 3.9e11 per $m_P$; in all 1200 × 4.9e10 + 240 × 3.9e11 ≈ 1.5e14, plus training to step 150 (7.5e11) and probe losses (about 3e12): **about 1.5e14 flops**.
- One login node through `runq.sh`; hard stop 1 h; the smoke projection gates the run (limit 3600 s); no Slurm.

## 8. Fixes to the task file `active/A2_explain_mse_instability.md` (for the active admin)

1. **Line 5:** cite F1c, not F1b.
2. **Line 6:** cite F1c, the same numbers. Add: the jumps are in the end loss; in time, plateau stalls; not monotone in the rate (the plateau fact).
3. **Line 13:** the root test is now the method charter §2 prescribes at this precision, so the line can stand. Make it "the root-test radius at order 24 (error 2–9%) along SOAP's actual steps, steps 1–150, failing against fine pairs; see contract v3".
4. **Line 10** (optional): F9 rests on the failed diagonal model (OH4). Cite it only as preliminary, on hold.
5. **Line 1** (optional): "abrupt" applies to the end loss across rates.
6. **Status, line 3:** v1 audited (closed BLOCK, three PASS); v2 superseded by v3 after the charter §2 change.

## Lookups

- **Theory:**
  - BEST_STEP §3 (definition), Theorem 5 (R bounds the best step; Cauchy–Hadamard), §8 (multi-step not proved);
  - charter §2 and R-H2a (2026-11-29);
  - DESIGN O5 (the candidate only).
  - New mathematics: none.
- **Facts:**
  - F1c and the plateau fact submission;
  - F10 and F12 (the root test's error);
  - F2, F3 and F8 (one seed, preliminary; expectation and branch B only).
- **Will produce:** per-pair profiles of $m_B$, $m_P$ and $\Delta L_P$ over steps 1–150 for 4 pairs over 3 seeds. Each pair is one seed and preliminary.
- **Tried before:**
  - C6, C9 (its scope is respected: no estimator study), C10, OH1, OH2, OH4, OH6;
  - A1-T-rootlin (F2's and F8's own states, rate 0.01), A6 (tuned rates) and A5 (CE).
  - What is different: the root test at order 24 at failing-against-fine pairs over 3 seeds, which no fact covers.
- **Movement history:** A2 has no moves. Stuck loop: no.
