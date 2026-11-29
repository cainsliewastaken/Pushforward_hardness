# A2 contract v2: SOAP's MSE failures above rate 0.02, against Theorem 3.2's subset of R

Written by a worker, 2026-11-29, for `active/A2_explain_mse_instability.md`. **Unaudited as v2** (delta audit asked for). Nothing has run for it apart from the light debug runs of the code, which measured nothing (§4). Any measuring run needs the owner's yes. It goes through `bench/runq.sh` on one login node, after the srcR $m(d)$ path is fixed, committed and code-audited (active audit, "Dependency").

**What v2 changes against v1** (md5 aba548ce…; audits `active/audits/a2_v1_{closed,theory,knowledge,active}.md`):
- **closed (BLOCK, fixed).**
  - Branch A now requires a separation beyond B's 1.5× rate-ratio band. $m$ grows with the step by homogeneity (Theorem 3.1), so the comparison is made on $m_B/\eta_t$ (§6). The branches are exclusive: a pair that meets B is never read as A.
  - The default "no" on $\hat m$ in branch B is grounded on decision value (charter §6), not on C10, whose scope is the reference step's certification only.
- **theory (n1, n2).**
  - An exact code check: at the first non-zero step, $m$ of the two runs of a pair must be in the rate ratio. Published SOAP skips its update at step 1 (`soap.py`, "first step is skipped"), so that step is step 2 (§4).
  - The attaining source kind is reported, with a pole-type flag. A separation that rests only on pole-type attaining sources is recorded as "separates on S, not shown on R" (§6).
  - The theory admin's P1–P7 are copied into §5 unchanged.
- **knowledge (N1, N2).** F12's agreement is marked "(at CE θ_150 only)", and the worth figures cite [F1c]. The §3 reading is submitted as a fact: `knowledge/inbox/2026-11-29_1700_worker_A2-mse-plateau-fact.md`. It adds that the failure is not monotone in the rate.
- **active.** The fixes to the stale task file are listed at the end, for the active admin. The code exists now (§4), and the srcR dependency is stated.

## Decision (R-H00)

- **Next decision this changes:** whether "keep SOAP's step inside R" is a theory-backed candidate design for MSE. The design would be an order-$k$ scale along SOAP's direction, capped by the radius $1/m$ (DESIGN O5, Theorem 3.2). It would be recorded as a candidate for stage 4, and its contract would wait for A1 stages 1–3 (charter §3).
  - The alternative outcome is that the failure is not decided by one-step membership of the step in R. Then it lies outside BEST_STEP's scope ("anything about more than one step or about the final loss", §8): it is recorded as a fact, and no R-based design is pursued for it.
- **What it is worth (preliminary):** the best run per seed is 10.9529 (seed 5, rate 0.03), 8.7015 (seed 6, 0.025) and 11.0251 (seed 7, 0.015) [F1c]. Their mean is 10.23, against 10.8754 at the tuned rate [F1c]. So removing the failures could be worth about 6% of end ÷ floor on MSE at 600 steps. This is an indication only: the best rate is chosen after the fact, one run per cell.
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
  - $\hat m$ (R itself on this model) is not computed. The reason is decision value: the design candidate this task screens caps at $S$, so $m$ is the object that decides it. C10 is not the reason; its scope is only the certification of the reference step in A1 1b (closed audit).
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
- **The failure is not monotone in the rate** (knowledge audit). Seed 5 is worse at 0.02 and 0.025 than at 0.03 and 0.04, then fails at 0.05. Seed 6 is better at 0.05 than at 0.03 and 0.04 [F1c].
- **Submitted** as a fact: `knowledge/inbox/2026-11-29_1700_worker_A2-mse-plateau-fact.md`, with the extraction command. It is 3 seeds, one run per cell, so each pair is one seed and preliminary. The numbers above are from that extraction.

## 4. What is computed and measured

**Runs.** Published SOAP (`soap.py` md5 d90c23e2…), settings as F1c (betas (0.9, 0.95), weight decay 0, precondition frequency 10, linear decay over K = 600), MSE. Each run is stopped after step 150, since the rate schedule still assumes K = 600. The eight runs are the pairs of §3: seed 6 at 0.025 and 0.03; seed 7 at 0.02 and 0.025; seed 5 at 0.04 and 0.05; seed 5 at 0.02 and 0.025.

**Per step $t=1..150$,** with $d_t=\theta_{t+1}-\theta_t$ (SOAP's actual step):
1. $m_B(d_t)$ on the step's own 32-sequence batch: Theorem 3's $\max_ur_u$, as $1/$`theorem3_inv_m` from `srcR.evaluate(certify=False)`, as in `bench/a1s1b_red.py`. **[exact as a definition; root-finding uncertified, labelled]**
   - Also the attaining source: the zero of smallest modulus among all resolved sources (kind, block or LayerNorm name, sequence, position).
   - A **pole-type flag**: whether it is a tanh or softmax source. In this model those poles are removable under (N_LN) (H1 Corollary), so they bound $S$ and not R.
   - **`m_B/eta`:** $m_B(d_t)/\eta_t$. This is $m$ of the step per unit rate, the quantity the branches compare (§6).
2. Every 5 steps, $m_P(d_t)$ on a fixed probe set $P$ of 256 fresh sequences (its own seed per run). This is the data set as a parameter. Sources are per sequence, so $m$ on $B\cup P$ is $\max(m_B,m_P)$.
3. The one-step change $\Delta L_P(t)=L_P(\theta_{t+1})-L_P(\theta_t)$, in float64 on the exact cast of the float32 state, as in A1 1a.
4. The rate $\eta_t$ and $\|d_t\|$.
5. The held-out loss at steps 10, 20, …, 150, as the reproduction gate. It must match the F1c json values to 4 decimals; if it does not, stop and explain.
6. **Homogeneity check (theory n1; exact; a mismatch is a bug).** Published SOAP skips its update at step 1, so $d_1=0$ and $m(d_1)=0$. At step 2, both runs of a pair are still at $\theta_0$ with the same batch and the same optimizer statistics. Their rate factor $1-1/K$ is also the same. So $d_2^{\rm fail}=(\eta^{\rm fail}/\eta^{\rm fine})\,d_2^{\rm fine}$, and by Theorem 3.1 $m(d_2^{\rm fail})/m(d_2^{\rm fine})$ equals the rate ratio.
   - The code checks both: the steps per unit rate agree to relative 1e-5 in norm (float32 rounding of the states; 5.4e-7 in the debug run), and the $m$ ratio agrees with the rate ratio to 1e-4 relative.
   - It also makes one exact check of srcR itself: $m(\rho\,d_2^{\rm fine})=\rho\,m(d_2^{\rm fine})$ to 1e-6, at the cost of one extra evaluation per pair.
   - The pair passes only if all three hold. A failure is a bug and blocks the reading.
   - Over the next steps, while the states still nearly coincide, this ratio is also the baseline for branch B.

**Not computed:**
- $\hat m$ (H1): certification, C10;
- the root test (C9);
- `edge_lin`: an estimate, and $m$ is affordable (R-H2a);
- $\eta p\lambda$ (F9): it rests on the diagonal model that failed validation (OH4);
- anything after step 150, any line optimum, any reference step.

**Code** (written, uncommitted, not code-audited): `bench/a2_steps.py` (md5 c20267b2c8705437d4c0fc85c6367970) and `bench/run_a2_steps.sh` (md5 1119f578c873601f60cbba9486b1151b).
- **What the driver does:**
  - It runs one seed per process, because `yardstick_seq` fixes the teacher and the held-out set at import from `YSEED`.
  - It uses `bso.make_pool(600)` and the loop of `bso.run_soap`, line for line.
  - It imports `srcR` (`Set`, `evaluate(certify=False)`) and nothing from `a1s1b_red.py`.
  - An $m$ evaluation over `YEVALMAX` s (default 120) is stopped by an alarm and counted "unresolved".
- **The wrapper:**
  - It aborts unless it was launched by `runq.sh`, the tree is clean, a `check_repro` log on this node shows 1.3642 and is newer than HEAD, and the three F1c json md5s match.
  - It runs the driver under `timeout 1h`, then checks the import md5s and writes START/END provenance blocks. It prints `A2_STEPS OK`.
- **Debug runs, made under the coordinator's permission:** on login31, through `runq.sh`, with `timeout 10m`, at tiny sizes, outputs in `$SCRATCH/hn_logs/dbg_a2_*`.
  - $m$ was stubbed as $\|d\|$ (`YMSTUB=1`; homogeneous of degree 1, **not** $m$), since srcR's $m(d)$ path is under repair by another agent.
  - They tested only the loop, the reproduction gate, the homogeneity check and the output. Nothing measured is kept.
  - **`dbg_a2_stub1`** (seed 6, rates 0.025 and 0.03, 20 steps, stub; `A2_STEPS OK (DEBUG)`):
    - the held-out losses at steps 10 and 20 equal the F1c json exactly (relative 0.0) at both rates;
    - $d_1=0$ at both rates (SOAP's skipped first update);
    - at step 2 the steps per unit rate agree to 5.4e-7, and the stub's ratio is 1.2000000 against the rate ratio 1.2.
  - **`dbg_a2_real1`** (the same seed, 3 steps, real srcR, `YEVALMAX` 90 s): the evaluation at step 2 was cut by the alarm at 90.06 s and recorded "unresolved", as designed. That is consistent with srcR's $m(d)$ path still hanging. The run was then stopped by hand (process killed; the run lock was released).
- **`bso.py`** has uncommitted edits by another agent (A3's `run_adam`, md5 567a977a…, against 1b727493… at HEAD). They do not touch `make_pool`, `F_FWD`, `rot_flops` or `run_soap`, which are all this driver uses, and the stub run reproduced F1c exactly with them. It is pinned at the committed version before the smoke test, like srcR.
- **Pins** for `srcR.py` and `a1s1b_red.py` are left open on purpose. They are pinned to the fixed, committed versions in a delta note before the smoke test (active audit, "Dependency").
- Provenance is as in `sweep0b.sh`. Logs go to `$SCRATCH/hn_logs/bso_A2_steps/`.

**Unresolved points.** A step where Newton fails to resolve the attaining zero is counted "unresolved". A pair is classified only if fewer than 10% of its steps are unresolved.

## 5. Predictions (slots for the theory admin; written before any run)

The worker's own expectations, as the contract requires. They are not predictions.
- In the fine runs, steps 10–100 are mostly outside $S$, with median $m_B$ of order 10. F2's `edge_lin` at MSE 0.01 is 59.6 at step 25 and 6.9 at step 85. That is an estimate, but it agreed with the root test at a SOAP-sized step in F12 (at CE θ_150 only).
- Median $m_B$ in the failing run is within 1.5× the rate ratio of the fine run's over that window.
- So branch B, about 65%.

**The theory admin's predictions**, copied unchanged from `active/audits/a2_v1_theory.md`. The theory audit says they stand for v2. [T] theory, [F] facts.

| Id | Prediction | Basis |
|---|---|---|
| P1 | Fine runs: fraction of steps 1–150 with $m_B\ge1$ is 0.85–1.0 in every pair (80%) | [F] F2 `edge_lin` at MSE 0.01: 59.6 at step 25 and 6.9 at step 85 (an estimate; linearised and exact agreed within 0.99–1.19 at CE θ_150, M3). Extrapolated, that is about 0.7 at step 150 at rate 0.01. [T] By homogeneity, rates 0.02–0.04 multiply it by 2–4, so it stays above 1 through step 150 |
| P2 | Failing runs: 0.9–1.0 (85%) | [T] the same, times the rate ratio (1.2–1.25) |
| P3 | Steps 20–100: fine-run median $m_B$ 5–40 and maximum 50–300 (early steps); failing-run median 1.0–2.0 times the fine run's, i.e. within 1.5× the rate ratio in at least 3 of 4 pairs (70%) | [T] homogeneity while the states are close; [F] F2 magnitudes |
| P4 | $m_P/m_B$ median 1.15 (1.02–1.4), and at least 1 at 80% or more of the sampled steps | [T] a maximum over more sequences (256 against 32; it is exactly at least 1 only for nested sets); [F] D against F at CE θ_150 differed by about 0–2% for 2× the sequences (F10/F12, root-test estimates) |
| P5 | Failing plateau (steps 20–100): $\Delta L_P>0$ at 35–50% of steps; sign correlation with $m_B\ge1$ about 0 (absolute φ below 0.2), since almost every step has $m_B\ge1$ | [T] P2 leaves no variance in the indicator; [F] the §3 trajectories (slow plateau, no jumps) |
| P6 | Branch B 70%, C 20%, A 10% | [T] P1–P3: both runs far outside $S$ with comparable $m$; [F] F8 MSE 50 (capped directions got 0.05–0.80 of SOAP's decrease) |
| P7 | Held-out losses at steps 10–150 match F1c to 4 decimals in all 8 runs (90%) | [F] F1c reproduced F1 exactly on the same code path |

Added by v2 (the theory admin may predict it; the worker's expectation is 100%): **P8.** At step 2, the homogeneity check of §4 item 6 passes in all four pairs. This is exact by Theorem 3.1, so a failure is a bug.

## 6. Branches (how the result is read; exclusive)

**Quantities, per pair, over steps 20–100.**
- $\rho=\eta_0^{\rm fail}/\eta_0^{\rm fine}$, the rate ratio: 1.2 or 1.25.
- $q$ = (median of $m_B/\eta_t$, failing run) ÷ (median of $m_B/\eta_t$, fine run). Dividing by the rate removes the part of $m$ that homogeneity gives (Theorem 3.1), so $q=1$ when the two runs take the same steps per unit rate. $q\le1.5$ is the same band as v1's "raw medians within 1.5× the rate ratio".
- $f_{\rm fine}$: the fraction of the fine run's steps with $m_B\ge1$.
- $f_{\rm fail}^{\rho}$: the **rate-matched** fraction of the failing run, the fraction of its steps with $m_B/\rho\ge1$. This is what that step would have been at the fine rate.

**The branches:**
- **B, no separation:** in at least 3 of the 4 pairs, $q\le1.5$ and $|f_{\rm fail}^{\rho}-f_{\rm fine}|<0.3$.
  - A cap at $S$ would then cut the fine runs' steps as much as the failing ones', consistent with F8's MSE 50 note.
  - The failure is recorded as not decided by one-step membership in $S$, and no task is opened by default.
  - **Default "no" on $\hat m$:** whether $\hat m$ (R itself on this model) would separate the runs is not asked by default. The reason is decision value (charter §6, "stop when it is enough"): the candidate this task screens caps at $S$, and a branch-B result already rules it out. A design capped at $\hat m$ would need the certified zeros at every step, and no decision now waits on it. Only the main agent, with the owner, can open it.
- **A, $S$ separates:** in at least 3 of the 4 pairs, all three clear pairs included, all of the following hold:
  - $q>1.5$, beyond B's band, so the separation is more than the rate ratio explains;
  - the failing run's median $m_B\ge1$;
  - either the fine run's median $m_B<1$, or $f_{\rm fail}^{\rho}-f_{\rm fine}\ge0.3$ and the failing run's steps with $m_B/\rho\ge1$ carry at least 70% of its non-negative $\Delta L_P$.

  A pair that meets B is never read as A. Then the "inside S" scale (DESIGN O5 with radius $1/m$) is recorded as a stage-4 candidate for MSE, citing this result. It is not built here.
  - **Pole-type label (theory n2):** if, in the separating steps, the attaining source is pole-type (tanh or softmax) in more than half of them, the pair is recorded as "separates on S, not shown on R". Those poles are removable in this model (H1 Corollary), so the candidate is then described as a cap at $S$, not at R.
- **C, mixed:** anything else, for example 2 pairs A and 2 pairs B, or more than 10% of steps unresolved in a pair. Recorded as a preliminary fact; no task.

## Fixes to the task file `active/A2_explain_mse_instability.md` (listed for the active admin, who edits it)

1. **Line 5** ("What is unexplained (knowledge F1b, F2, F3)"): F1b is superseded by F1c. Cite F1c.
2. **Line 6** ("**F1b:** at rates 0.025–0.05, single MSE runs jump…"): cite **F1c**, the same numbers. Add that the jumps are in the end loss. In time, the failing runs stall on the early plateau and then fall slowly, and the failure is not monotone in the rate (`knowledge/inbox/2026-11-29_1700_worker_A2-mse-plateau-fact.md`, once merged).
3. **Line 13** ("One candidate measurement is the root-test radius along SOAP's actual steps…"): this contradicts C9 and charter §2. Replace it with: $m$ from the exact source zeros (Theorem 3), the guaranteed subset $S=\{m<1\}\subseteq R$ of Theorem 3.2; root test not used. Point to this contract.
4. **Line 10** ("BEST_STEP §3 and Theorem 8 for the edge of R; F9 for the per-direction stability"), optional. F9's stability bound comes from the diagonal model that failed validation (OH4), so it cannot support an account. Suggested: "BEST_STEP §3 and Theorem 3.2 for $S\subseteq R$; F9 only as a preliminary, on-hold reading (OH4)".
5. **Line 1** title "abrupt": "abrupt" in the end loss across rates (see 2). Optional.
6. **Status line 3:** contract v1 audited (closed BLOCK, three PASS); v2 submitted.

## 7. Cost (estimates; no run allowed without the owner's yes)

- **$m$ evaluations:**
  - Scaled from the A1 reduced contract: about 3 s and about 1e12 flops per $m(d)$ on 1024 sequences, linear in the number of sequences.
  - $m_B$: 8 × 150 evaluations at about 0.1 s and 3e10 flops each, so about 2 min and 4e13 flops.
  - $m_P$: 8 × 30 at about 0.75 s and 2.5e11 flops each, so about 3 min and 6e13 flops.
- **Training to step 150:** 8 × 9.4e10 = 7.5e11 flops (F1c: 3.75e11 flops for 600 steps, about 13 s per run).
- **Probe losses:** about 3e12 flops.
- **Total:** about 1e14 flops and about 10 min of compute. With a 3× allowance for Newton restarts, at most about 30 min, on one login node through `runq.sh`.
  - A hard stop at 1 h (`timeout`), with partial results written per run.
  - A smoke test first (`YSTEPS=5`: the 8 runs at 5 steps each), whose projection (`full_run_s`, limit 3600 s in the wrapper) gates the full run.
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
