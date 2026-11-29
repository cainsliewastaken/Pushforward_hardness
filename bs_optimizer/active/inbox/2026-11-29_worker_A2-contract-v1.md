# A2 contract v1: SOAP's MSE failures above rate 0.02, against Theorem 3.2's subset of R

Written by a worker, 2026-11-29, for `active/A2_explain_mse_instability.md`. **Unaudited.** Nothing has run for it. Any run needs the owner's yes; it goes through `bench/runq.sh` on one login node, after the A1 stage 1b reduced chain releases the lock.

## Decision (R-H00)

- **Next decision this changes:** whether "keep SOAP's step inside R" is a theory-backed candidate design for MSE. The design would be an order-$k$ scale along SOAP's direction, capped by the radius $1/m$ (DESIGN O5, Theorem 3.2). It would be recorded as a candidate for stage 4, and its contract would wait for A1 stages 1–3 (charter §3).
  - The alternative outcome is that the failure is not decided by one-step membership of the step in R. Then it lies outside BEST_STEP's scope ("anything about more than one step or about the final loss", §8): it is recorded as a fact, and no R-based design is pursued for it.
- **What it is worth (preliminary, from F1c):** the best run per seed is 10.95 (seed 5, rate 0.03), 8.70 (seed 6, 0.025) and 11.03 (seed 7, 0.015). Their mean is 10.23, against 10.88 at the tuned rate. So removing the failures could be worth about 6% of end ÷ floor on MSE at 600 steps. This is an indication only: the best rate is chosen after the fact, one run per cell.
- **Precision that decision needs:** a classification per pair (below), not a number. $m$ is needed to about ±20%, so the uncertified Newton path is enough. The sign of the one-step change in the probe loss is needed only where its size exceeds 1e-3 of the loss.
- **Expected effort: small.** The logs already show where the failures happen (§3). The measurement reuses published SOAP and `srcR.py`'s uncertified $m$, on 8 short runs of 150 steps: about 10–30 min on one login node.
- **Stop condition:** the four pairs of §4, steps 1–150, are computed, and one branch of §6 is read off. Nothing is extended (more steps, seeds, rates, $\hat m$, root test) inside this contract.

## Restatement (charter §6)

- **Goal:** the best optimizer per flop. Tuned published SOAP is the reference point.
- **Reference:** R as the owner defines it (BEST_STEP §3). Here it is used only through the guaranteed subset $S=\{m<1\}\subseteq R$ of Theorem 3.2.
- **Stage:** stage 3 ("why the existing optimizer works"), on SOAP's MSE runs above its tuned rate. It decides the priority of one stage-4 candidate; it builds nothing.

## Needed? (R-H0)

- **R-H0a, theory.**
  - BEST_STEP does not decide the question. The failure is in the end loss after 600 steps, and §8 lists "anything about more than one step or about the final loss" as not proved. No theorem says that a step outside R raises the loss: R bounds where the best step is sought (Theorem 5), and nothing more.
  - What the theory gives exactly, as a computation, is whether a given step lies in the guaranteed subset $S$. $m(d)=\max_ur_u(d)$ from the source zeros (Theorem 3), $m<1\Rightarrow d\in R$ (Theorem 3.2), and $r_u(sd)=s\,r_u(d)$ (Theorem 3.1).
  - On this pre-LN model $R\supseteq\{\hat m<1\}\supseteq S$ (`theory/H1_removable_sources.md`, E1). A step with $m\ge1$ is therefore **not shown to be outside R**. It is labelled "outside S (membership in R undecided)", never "outside R".
  - $\hat m$ needs the certified path that C10 stopped for the reference step. It is not used here (§6, branch B).
  - The task computes $m$ (theory) and measures what the theory does not decide: whether being outside $S$ goes with the failure.
- **R-H0b, knowledge.** Not measured.
  - F2 gives only `edge_lin` (linearised, batch-only, an estimate) at MSE rates 0.01 and 0.03, one seed (5). There is no $m$, and no failing-against-fine comparison.
  - F3 (MSE 0.01): `s_line` 0.017–0.47 at steps 25–105, a stand-in. F8 (MSE 50): SOAP's step was 26× past the linearised edge, and every direction kept inside the *estimated* R got only 0.05–0.80 of SOAP's decrease. Both are one seed, at a rate that does not fail.
  - F1c gives the end losses (3 seeds) and, in its logs, the held-out trajectories used in §3.
  - No fact gives $m$ at any MSE state.
- **R-H0c, closed.**
  - C9: the root test is not used as the edge. It is not computed here.
  - C10: no certification. Only the uncertified $m$, labelled as such.
  - `closed/SUMMARY.md`: no linearised estimate is used as R or as a cap.
  - C6: the runs use published SOAP, not `bso.py`'s re-implementation.
  - OH2 (transport on MSE, 62.6 against 10.60) concerns a different object, so it is not a repeat.
  - Nothing closed or on hold covers this question.
- **So the task is:** a computation of what the theory gives ($m$ along SOAP's actual steps), plus a measurement of what it does not decide (whether being outside $S$ separates the failing runs from the fine ones).

## 3. Lookup that reshapes the task (existing logs, nothing run)

**Source:** `$SCRATCH/hn_logs/bso_A1_sweep0b/mse_s{5,6,7}.json`, field `hl` (step, cumulative flops, held-out MSE every 10 steps). md5s: `mse_s5.json` a9c0fb6c…, `mse_s6.json` f2552509…, `mse_s7.json` 70bcfd39…. The values are raw held-out MSE (floor 1.28), read off by hand.

**Reading (interpretation, to be audited):** the "failures" are not blow-ups. In each clear case the run stays on the early plateau (held-out about 100–125) far longer than at the next rate down. It then keeps falling slowly to step 600, and the gap set early is never made up.

| Pair (seed: fine → failing rate) | step 20 | step 50 | step 100 | step 600 | F1c end ÷ floor |
|---|---|---|---|---|---|
| seed 6: 0.025 → 0.03 | 117.49 → 120.25 | 83.08 → 114.28 | 36.07 → 100.04 | 11.11 → 32.69 | 8.70 → 25.57 |
| seed 7: 0.02 → 0.025 | 121.05 → 121.64 | 109.99 → 115.38 | 81.36 → 98.06 | 15.33 → 34.64 | 12.00 → 27.11 |
| seed 5: 0.04 → 0.05 | 125.16 → 129.49 | 102.75 → 126.87 | 55.04 → 123.62 | 14.22 → 83.51 | 11.15 → 65.31 |
| seed 5: 0.02 → 0.025 (milder) | 126.79 → 126.09 | 116.70 → 116.61 | 87.82 → 93.55 | 18.56 → 29.65 | 14.53 → 23.21 |

- The gap opens between steps 20 and 100 in the three clear pairs. The fourth pair has no early stall: it descends more slowly and flattens later (step 300: 29.58 against 39.10).
- No failing run shows a jump upward of the 10-step held-out loss in this window. Non-monotone stretches do appear elsewhere, for example seed 6 at 0.04, steps 290–310: 45.97, 51.72, 54.79.
- **Consequence for the plan:** the window is steps 1–150, not the whole run. The question is whether the plateau steps of the failing runs lie outside $S$ where the fine run's steps do not.
- This reading should go to `knowledge/inbox/` as a fact candidate (the knowledge admin decides). It is 3 seeds, one run per cell, so each pair is one seed.

## 4. What is computed and measured

**Runs.** Published SOAP (`soap.py` md5 d90c23e2…), settings as F1c (betas (0.9, 0.95), weight decay 0, precondition frequency 10, linear decay over K = 600), MSE. Each run is stopped after step 150, since the rate schedule still assumes K = 600. The eight runs are the pairs of §3: seed 6 at 0.025 and 0.03; seed 7 at 0.02 and 0.025; seed 5 at 0.04 and 0.05; seed 5 at 0.02 and 0.025.

**Per step $t=1..150$,** with $d_t=\theta_{t+1}-\theta_t$ (SOAP's actual step):
1. $m_B(d_t)$ on the step's own 32-sequence batch: Theorem 3's $\max_ur_u$ via `srcR.evaluate(certify=False)` and `theorem3_inv_m`, as in `bench/a1s1b_red.py`. Also the attaining source (kind, block, position). **[exact as a definition; root-finding uncertified, labelled]**
2. Every 5 steps, $m_P(d_t)$ on a fixed probe set $P$ of 256 fresh sequences (its own seed per run). This is the data set as a parameter. Sources are per sequence, so $m$ on $B\cup P$ is $\max(m_B,m_P)$.
3. The one-step change $\Delta L_P(t)=L_P(\theta_{t+1})-L_P(\theta_t)$, in float64 on the exact cast of the float32 state, as in A1 1a.
4. The rate $\eta_t$ and $\|d_t\|$.
5. The held-out loss at steps 10, 20, …, 150, as the reproduction gate. It must match the F1c json values to 4 decimals; if it does not, stop and explain.

**Not computed:**
- $\hat m$ (H1): certification, C10;
- the root test (C9);
- `edge_lin`: an estimate, and $m$ is affordable (R-H2a);
- $\eta p\lambda$ (F9): it rests on the diagonal model that failed validation (OH4);
- anything after step 150, any line optimum, any reference step.

**Code.** A new small driver, `bench/a2_steps.py`, with `bench/run_a2_steps.sh`. It runs the published-SOAP loop as `bso.py` does and imports `srcR.py` (md5 ac8f2526…) and, if reused, `a1s1b_red.py`'s wrappers. It needs a code audit before the smoke test. Provenance is as in `sweep0b.sh`: md5s of every imported file, the commit, a clean tree, start and end blocks, and `check_repro.sh` → `REPRO OK` first. Logs go to `$SCRATCH/hn_logs/bso_A2_steps/`.

**Unresolved points.** A step where Newton fails to resolve the attaining zero is counted "unresolved". A pair is classified only if fewer than 10% of its steps are unresolved.

## 5. Predictions (slots for the theory admin; written before any run)

The worker's own expectations, as the contract requires. They are not predictions.
- In the fine runs, steps 10–100 are mostly outside $S$, with median $m_B$ of order 10. F2's `edge_lin` at MSE 0.01 is 59.6 at step 25 and 6.9 at step 85. That is an estimate, but it agreed with the root test at a SOAP-sized step in F12.
- Median $m_B$ in the failing run is within 1.5× the rate ratio of the fine run's over that window.
- So branch B, about 65%.

| Id | Quantity | Theory admin's prediction (number, reasoning, theory or facts) |
|---|---|---|
| P1 | Fraction of steps 1–150 with $m_B\ge1$, fine run, per pair | |
| P2 | The same, failing run, per pair | |
| P3 | Median and max of $m_B$ over steps 20–100, fine and failing, per pair | |
| P4 | $m_P/m_B$ (median over the sampled steps) | |
| P5 | In the failing runs' plateau (steps 20–100): fraction of steps with $\Delta L_P>0$, and its correlation in sign with $m_B\ge1$ | |
| P6 | Branch of §6 (A, B or C), with probability | |
| P7 | Reproduction: held-out at steps 10–150 matches F1c to 4 decimals | |

## 6. Branches (how the result is read)

- **A, $S$ separates:** in at least 3 of the 4 pairs (all three clear pairs included), two things hold over steps 20–100:
  - the failing run's median $m_B\ge1$, and the fine run's is $<1$;
  - or both are $\ge1$, but the failing run's fraction of steps outside $S$ exceeds the fine run's by at least 0.3, and those steps carry at least 70% of its non-negative $\Delta L_P$.

  Then the "inside R" scale (DESIGN O5 with radius $1/m$) is recorded as a stage-4 candidate for MSE, citing this result. It is not built here.
- **B, no separation:** in at least 3 of the 4 pairs, both runs leave $S$ over the same window with comparable $m_B$: medians within 1.5× the rate ratio, and fractions outside $S$ within 0.3.
  - A cap at $S$ would then also cut the fine runs' steps, consistent with F8's MSE 50 note.
  - The failure is recorded as not decided by one-step membership in $S$, and no task is opened by default.
  - Whether $\hat m$ (R proper on this model) would separate them is a question for the main agent and the owner only. Given C10, the default is no.
- **C, mixed:** recorded as a preliminary fact; no task.

## 7. Cost (estimates; no run allowed without the owner's yes)

- **$m$ evaluations:**
  - Scaled from the A1 reduced contract: about 3 s and about 1e12 flops per $m(d)$ on 1024 sequences, linear in the number of sequences.
  - $m_B$: 8 × 150 evaluations at about 0.1 s and 3e10 flops each, so about 2 min and 4e13 flops.
  - $m_P$: 8 × 30 at about 0.75 s and 2.5e11 flops each, so about 3 min and 6e13 flops.
- **Training to step 150:** 8 × 9.4e10 = 7.5e11 flops (F1c: 3.75e11 flops for 600 steps, about 13 s per run).
- **Probe losses:** about 3e12 flops.
- **Total:** about 1e14 flops and about 10 min of compute. With a 3× allowance for Newton restarts, at most about 30 min, on one login node through `runq.sh`.
  - A hard stop at 1 h (`timeout`), with partial results written per run.
  - A smoke test first (1 run, 5 steps), whose projection gates the full run.
  - No Slurm.

## Lookups

- **Theory relied on:**
  - BEST_STEP §3 (definition of R), Theorem 3.1 (homogeneity), Theorem 3.2 ($m<1\Rightarrow d\in R$; no G′ needed) and Theorem 5 (R bounds the best step only). §8 ("more than one step or the final loss" not proved) is the reason the failure itself is measured, not derived.
  - `theory/H1_removable_sources.md` E1 ($S\subseteq\{\hat m<1\}\subseteq R$), which is why $m\ge1$ is labelled undecided.
  - DESIGN O5, cited only as the candidate a branch-A result would point to.
  - Hypotheses checked: Theorem 3.2 needs none beyond analyticity, which holds for this model.
  - New mathematics submitted: none.
- **Facts used:**
  - F1c (3 seeds; its MSE tuned rate is preliminary) and its logs, for §3;
  - F2, F3 and F8, one seed, preliminary, used only for the worker's expectation and the reading of branch B.
- **Facts this task will produce:**
  - per-pair profiles of $m_B$, $m_P$ and $\Delta L_P$ over steps 1–150 at 4 pairs over 3 seeds. Each pair is one seed, so a per-pair claim is preliminary, and the pattern is a 3-seed result only if all three seeds agree;
  - the §3 trajectory reading, as a fact candidate.
- **Tried before:**
  - closed C6, C9, C10 and `closed/SUMMARY.md`;
  - on hold OH1, OH2, OH4 and OH6;
  - active: A1 (its reduced stage 1b uses the same $m$ code; it holds the lock now), A1-T-rootlin ($\hat m$ at F2's and F8's own seed-5 states, MSE rate 0.01; it does not cover the failing rates), A6 (re-measures F2–F9 at the tuned rates; A2 re-measures none of them) and A5 (CE only).
  - What is different: $m$ from source zeros instead of `edge_lin`, at failing-against-fine pairs over 3 seeds, which no fact covers. That can change the answer, because F2's estimate cannot say whether the failing and fine runs differ in membership of $S$.
- **Movement history checked:** A2 in `STATUS.json` has no moves (status proposed). Stuck loop: no.
