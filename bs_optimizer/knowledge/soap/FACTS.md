# SOAP: what has been computed

**Optimizer.** Published SOAP (`$SCRATCH/swin_long24/code/optimizer/bench/third_party/soap/soap.py`, class `SOAP`, unmodified): betas (0.9, 0.95), precondition frequency 10, no weight decay, rate with linear decay to 0.

**Bench** (`bench/yardstick_seq.py`, md5 4e4526aa…): a transformer, 2 blocks, $D=48$, $T=32$ positions, vocabulary and outputs 256, 82 144 weights, tanh MLP, parameter-free LayerNorm, single-head causal attention. The teacher is the same architecture. Each step gets a fresh batch of 32 sequences (streaming), 600 steps. Seed 5 throughout.
- Cross-entropy (CE): floor 1.8415.
- Squared error (MSE): floor 1.28.

**Labels:** *measured*: the number as computed. *interpretation*: a reading, a hypothesis until explained. Everything below is **one seed**, so preliminary (USER_RULES D2), and kept out of explanations until repeated.

**Code location at run time.** The runs below used `bs_optimizer/bench_dev/`, now `bench/`. `diag.py` ran **before** its audit fixes. The pre-fix file was not kept; the current `bench/diag.py` (md5 e851081…) is the fixed version.

**Name convention.** "Line optimum" or `s_line` (the logs and some scripts call it `s_best` / "best in R") is the best multiple of one given direction on fresh data. It is a stand-in, **not** the best step.

## F1. Rate sweep, end loss ÷ floor at 600 steps (measured) — **the cells rerun at seed 5 are superseded by F1c**; the CE cells at 0.003, 0.05, 0.06 and 0.1 are not

Mean of the last 3 held-out evaluations (512 held-out sequences). Script `bench/bso.py` (`opt=soap`, md5 1b727493…).

| Rate | 0.003 | 0.01 | 0.015 | 0.02 | 0.025 | 0.03 | 0.04 | 0.05 | 0.06 | 0.1 | 0.3 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| CE | 1.6686ᵃ | 1.4157ᵃ | – | 1.3642ᵇ | – | 1.3680ᵃᶜ | 1.4699ᶜ | 1.4719ᶜ | 1.8007ᶜ | 2.0118ᵃ | – |
| MSE | 18.46ᵇ | 12.34ᵇ | 12.33ᶜ | 14.53ᶜ | 23.21ᶜ | 10.95ᶜ | – | 65.3ᵇ | – | 61.3ᵇ | 92.8ᵇ |

Sources:
- ᵃ `$SCRATCH/hn_logs/bso_soap_ce.log`.
- ᵇ An earlier sweep printed to the session output only; the log was not saved, so these are **not traceable to a file**.
- ᶜ `$SCRATCH/hn_logs/bso_controls_{ce,mse}.json`.

*Interpretation (superseded by F1b):* MSE is not monotone in the rate, which suggested a large seed-to-seed spread.

## F1b. Tuned rate at 3 seeds (measured; A1 stage 0, 2026-11-28) — **superseded by F1c**

Published SOAP, 600 steps, end loss ÷ floor. Logs: `$SCRATCH/hn_logs/bso_A1_sweep0/` (with `provenance.txt`: login35; md5 of `bso.py` 1b727493…, `yardstick_seq.py` 4e4526aa…, `soap.py` d90c23e2…; `series.py` (imported by `bso.py`, not used by the SOAP arms) 3ee90f93… was not recorded at run time and is the current file). The 10 F1 values at seed 5 that the sweep repeated matched at printed precision (4 decimals), which is consistent with deterministic runs but does not prove it. The session-only values ᵇ at MSE 0.01 and 0.05 and CE 0.02 now have logs; **MSE 0.003, 0.1 and 0.3 were not rerun and remain untraceable**. The md5 of `sweep0.sh` was not recorded at run time, and the `sweep0.sh` of that time did not record `series.py` (the current one does). This provenance gap is permanent; a rerun with full provenance is proposed (A1 stage 0b). The run predates `runq.sh`. A seed changes the student's start, the teacher, the batch stream and the held-out set.

**CE** (the floor differs per seed: 1.8415, 1.7430, 1.8213):

| Rate | 0.01 | 0.015 | 0.02 | 0.025 | 0.03 | 0.04 |
|---|---|---|---|---|---|---|
| seed 5 | 1.4157 | 1.3811 | 1.3642 | 1.3604 | 1.3680 | 1.4699 |
| seed 6 | 1.3749 | 1.3406 | 1.3275 | 1.3168 | 1.3181 | 1.4275 |
| seed 7 | 1.4048 | 1.3678 | 1.3530 | 1.3486 | 1.3625 | 1.4582 |
| mean | 1.3985 | 1.3632 | 1.3482 | **1.3419** | 1.3495 | 1.4519 |

- **Tuned rate 0.025.** Paired by seed, it beats 0.02 by 0.0063 (all three seeds; about 3 paired standard errors) and 0.03 by 0.0076 (all three; about 2 standard errors).
- Prediction (best rate in [0.015, 0.03], mean 1.36 ± 0.03): **met**.

**MSE** (floor 1.28 for every seed):

| Rate | 0.005 | 0.01 | 0.015 | 0.02 | 0.025 | 0.03 | 0.04 | 0.05 |
|---|---|---|---|---|---|---|---|---|
| seed 5 | 14.15 | 12.34 | 12.33 | 14.53 | 23.21 | 10.95 | 11.15 | 65.31 |
| seed 6 | 11.75 | 10.18 | 9.27 | 8.98 | 8.70 | 25.57 | 23.83 | 18.27 |
| seed 7 | 13.06 | 11.48 | 11.03 | 12.00 | 27.11 | 36.99 | 53.81 | 47.37 |
| mean | 12.99 | 11.33 | **10.88** | 11.84 | 19.67 | 24.50 | 29.60 | 43.65 |

- **Tuned rate 0.015** (preliminary). Paired by seed, it beats 0.01 by 0.46 (all three seeds; about 1.8 paired standard errors) and 0.02 by 0.96 (two of three seeds; about 1.3 standard errors).
- Prediction (large spread, best rate in [0.01, 0.03], mean in [9, 13]): **met**.

*Interpretation (open):* on MSE, SOAP fails abruptly and seed-dependently above about 0.02: individual runs jump to 1.6–5.9× their loss at the next rate down. Seed 5's minimum at 0.03 is one of these irregular runs, not the trend. This fits the steps that go far past the estimated edge early in MSE training (F2), but it is not explained.

## F2. How far SOAP's steps go toward the edge of the *estimated* R (measured)

`edge_lin` is the largest linearised source rate of the actual step on the training batch; 1 means the step reaches the estimated edge. `edge_rt` is 1/radius from the order-8 root test on the batch read-out coefficients. Logs `$SCRATCH/hn_logs/bso_diag/`.

**CE, rate 0.02:**
- `edge_lin` 1.41 at step 5 (`edge_rt` 1.08).
- 0.30 at step 105 (0.24), then 0.21 / 0.14 / 0.13 / 0.05 at steps 205 / 305 / 405 / 505.

**MSE, rate 0.01:** past the estimated edge early, then inside it:
- 59.6 at step 25, 17.1 at step 45, 6.9 at step 85, 2.12 at step 105;
- then 0.28 / 0.10 / 0.08 / 0.04 at steps 205 / 305 / 405 / 505.

**At 3× the rate:**
- CE 0.06: 21.8 to 14 875 at every checkpoint.
- MSE 0.03: above 1 through step 245, peaks 134 at step 25 and 143 at step 65, down to 0.017 later.

**Open:** these are estimates of R (linearised, batch only); the true R is defined by the series (BEST_STEP §3, Theorem 5). SOAP's MSE steps at rate 0.01 (the rate measured; the tuned rate is 0.015, F1b) go far past the estimated edge early and still lower the fresh loss (F3); unexplained.

**Note (2026-11-28, A1 stage 1a; added, F2 unchanged):** F10 measures SOAP's step at CE rate 0.025, step 150, by the root test at orders 24/32 on 1024 and 2048 fresh sequences: $1/\hat\rho$ 0.39–0.41. That differs from F2 in rate, state, order and data (F2: order 8, a 32-sequence batch), so it is not a check of F2. There, the root test and the linearised rate (0.396) agree for SOAP's step (F12), while F2's order-8 batch values put the root-test estimate above the linearised one. Explaining the difference is task A1-T-rootlin.

## F3. SOAP's actual step against its line optimum on fresh data (measured)

`s_line` is the multiple of SOAP's step that minimises the real loss on 1024 fresh sequences. `frac` is SOAP's decrease ÷ the decrease at `s_line`.
- **CE, rate 0.02:**
  - steps 105–405: `s_line` 0.59–1.33, `frac` 0.50–1.00 (0.50 at step 225);
  - steps ≥ 505: `s_line` 1.9 up to 8, the grid top (6.51 at step 565, 8 at step 585), so SOAP's steps are too short late.
- **MSE, rate 0.01:**
  - steps 25–105: `s_line` 0.017–0.47, with `frac` above 1 (e.g. 52) because the grid excluded $s=1$. SOAP's step was 2–60× too long there, yet it lowered the loss.
  - steps 125–185: `s_line` 1.1–2.2.
  - from step 205: `s_line` 0.45–1.0.
- **Caveat (diag audit S3):** the grid could pin `s_line` at its ends.

## F4. SOAP's averaged gradient against the full-data gradient (measured; one state: CE, rate 0.02, step 105)

$|m-\bar g|^2/|\hat g-\bar g|^2=0.20$ summed over tensors, where:
- $m$ is SOAP's bias-corrected first moment;
- $\hat g$ is the batch gradient;
- $\bar g$ is the mean of 32 fresh batches.

The component of $(m-\bar g)$ along $\bar g$ is −1% to −8% of $|\bar g|$ per tensor (staleness). Script `bench/xmodel.py`: the run used the file before a label rename (not kept); the current file is md5 e26d0094…. **Session output only, not saved; rerun needed for a file record.**

## F5. Gain measured along SOAP (measured; from step 105 on)

$\chi=1-\sum\varsigma^2/\sum\nu^2$ pooled per tensor, weighted by gradient energy across tensors. The prior is SOAP's $m$, with no transport.
- **CE, rate 0.02:** 0.046–0.224.
- **MSE, rate 0.01:** 0.077–0.681.

Compare SOAP's $1-\beta_1=0.1$. Logs `bso_diag/`.

## F6. A per-direction (diagonal, weight-basis) order-1 model of SOAP fails validation (measured; one state: CE, rate 0.02, step 105)

Predicted against measured one-step decrease on 2048 fresh sequences:

| Step | Measured | Diagonal model | Full GN quadratic |
|---|---|---|---|
| SOAP actual | +5.95e-3 | +1.22e-2 | +5.52e-3 |
| raw (SOAP's sizes on $\hat g$) | −8.34e-2 | +1.08e-1 | −8.90e-2 |
| diagonal model's optimum (a stand-in, **not** the best step) | −3.73 | +0.69 | −7.39 |

- The diagonal model has the wrong sign for 2 of 3 steps.
- The full Gauss–Newton quadratic is within about 7% for the two SOAP-sized steps and off by a factor of 2 for the large step.
- *Interpretation (open, one state):* the coupling between SOAP's basis directions through $G$ dominates, and the order-1 GN quadratic is adequate only at SOAP-sized steps.

Script `bench/xmodel.py` (as F4). **Session output only, not saved.**

## F7. Within the diagonal model, which failed validation at one state (on hold, OH4), SOAP's per-direction step is far shorter than that model's optimum (measured; same state)

$x_k=a_k\lambda_k/\chi_k$, weighted by attainable decrease, has quantiles 0.0125 / 0.023 / 0.044 / 0.081 / 0.14 (10/25/50/75/90%).

Weighted log-log slopes against $\lambda$: $\varsigma^2$ 0.98, $\bar g^2$ 1.10, $x$ 0.44, $\chi$ 0.07.

*Interpretation (open):*
- SOAP's global rate is limited by the coupled Gauss–Newton quadratic, which the diagonal cannot see.
- The batch noise scales with the Gauss–Newton diagonal (Fisher ≈ Gauss–Newton).

Script `bench/xmodel.py`. **Session output only, not saved.**

## F8. One-step decreases of candidate directions at SOAP states (measured)

Each value is the decrease ÷ SOAP's actual one-step decrease, each direction at its line optimum inside the estimated R, on 2048 fresh sequences. One draw per state. Script `bench/stepgap.py` (md5 8d397113…, after its audit fixes); logs `$SCRATCH/hn_logs/bso_gap/`. Directions:
- **soapP_b:** SOAP's preconditioner on the batch gradient.
- **soapP_L:** the same on a 1024-sequence gradient (32× the data).
- **gn_L CG peak:** conjugate-gradient Gauss–Newton on that gradient.
- **pcg2_L:** CG preconditioned with SOAP's Gauss–Newton diagonal, 2 iterations.
- **pcgB n:** the same with $n$ iterations on the training batch only.
- **lbmin:** the real loss (all orders) minimised on the same 1024 sequences by an inner Adam solve, kept inside the *linearised estimate* of R (scaled to 0.999 of the estimated edge; not checked by the root test), scored on fresh data. A stand-in, not the best step.

| State | soapP_b | soapP_L | gn_L CG peak | pcg2_L | pcgB 1 / 2 / 8 | lbmin |
|---|---|---|---|---|---|---|
| CE 50 | 1.9 | 6.1 | 11.4 | 7.7 | 2.0 / 2.0 / 1.7 | 9.3 |
| CE 150 | 14.8 | 70 | 108 | 93 | 13.6 / 10.7 / 7.3 | 107 |
| CE 300 | 5.1 | 21 | 34 | 35 | 4.5 / 3.6 / 1.5 | 37 |
| CE 500 | 4.0 | 29 | 41 | 35 | 3.5 / 2.2 / 1.3 | 46 |
| MSE 50 | 0.09 | 0.28 | ≤0.34 | 0.55 | 0.12 / 0.34 / 0.80 | 0.14 |
| MSE 150 | 0.9 | 2.1 | 5.6 | 4.2 | 0.9 / 1.3 / 2.5 | 1.77 |
| MSE 300 | — | — | — | — | — | — |
| MSE 500 | 6.1 | 12.9 | 64 | 22.7 | 4.9 / 4.2 / 2.8 | 58.6 |

Notes:
- MSE 300: SOAP's own decrease was negative there, so the ratios are meaningless.
- MSE 50: SOAP's actual step was 26× past the estimated edge (rate 25.8), and every direction kept inside the estimated R got only 0.05–0.80 of SOAP's decrease. That cuts against using the estimated R as a cap (USER_RULES A7: reported).

*Interpretation (open, one draw per state):* the quality of the gradient estimate dominates the per-step decrease. At CE 150 / 300 / 500 and MSE 500, a sharper operator on the batch gradient alone gets worse with more iterations, which is consistent with BEST_STEP Theorems 9, 10 and 12. This is **not** universal: CE 50 is flat (2.0 / 2.0 / 1.7) and MSE 150 rises (0.9 / 1.3 / 2.5). The 1024-sequence gradient uses 32× the data, so it is not what memory gives.

**Note (2026-11-28, A1 stage 1a; added, F8 unchanged):**
- F8's points were not root-tested. At CE θ_150, rate 0.025, 0.999 of the linearised edge along the pcg2 direction lies outside the root-test estimate ($\hat\rho_D$ 0.839 / 0.839 at orders 24 / 32). Along `ceiling`'s step, the position is undetermined (1.0125 / 0.9184) [F12]. So the qualifier "inside the *estimated* R" matters, and F8's ratios may include steps beyond R. Whether they do at F8's own states, against R from the exact source zeros, is task A1-T-rootlin (rescoped).
- F11 is a different quantity from F8's `lbmin` column (decrease at the capped `ceiling` step on $F$, no line optimum; rate 0.025; seed 31003). F11's 297.7 and F8's 107 at CE 150 must not be read as a change.

## F9. $\eta p\lambda$ per direction along SOAP (measured; the maximum is noise-inflated)

Here $\eta p$ is SOAP's per-direction step size and $\lambda$ the Gauss–Newton diagonal from 4 sampled-output readings (diag audit S2).
- **CE, rate 0.02:** max 0.015–4.04.
- **MSE, rate 0.01:** max 1.0–29.2 (29.2 at step 125).

On the diagonal quadratic model (derived, audit S7; that model failed validation at one state, OH4):
- SOAP's average with $\beta_1=0.9$ is stable for $\eta p\lambda<2(1+\beta_1)/(1-\beta_1)=38$.
- With transport added, it is stable only for $\eta p\lambda<2$.

## Not yet computed (active/A1)

The best step $d^*$ with R from the exact source zeros along it (BEST_STEP Theorem 3; root test as a cross-check; charter §2, 2026-11-28); the series ladder $d_{(n)}$ for $n\ge2$; SOAP's place on it. `lbmin` (F8) is the nearest existing stand-in.

## F1c. Tuned rate at 3 seeds, with full provenance (measured; A1 stage 0b, 2026-11-28; supersedes F1b and the F1 cells it reruns)

Published SOAP (`$SCRATCH/swin_long24/code/optimizer/bench/third_party/soap/soap.py`, md5 d90c23e2…): betas (0.9, 0.95), weight decay 0, precondition frequency 10, linear decay; 600 steps; end loss ÷ floor (mean of the last 3 held-out evaluations).

**Logs:** `$SCRATCH/hn_logs/bso_A1_sweep0b/` (`*_s{5,6,7}.json`, `*.log`, `summary.txt` md5 75102623…, `provenance.txt`, `completion.txt`).

**Provenance** (`provenance.txt`):
- host login35; GPU NVIDIA A100-PCIE-40GB; Shifter image ef965abd… (nersc/pytorch:26.01.01);
- git commit e4910df on branch bs-optimizer, with a clean `bs_optimizer/` tree;
- md5s: `sweep0b.sh` 383a882a…, `sweep_summary.py` 9881d8cf…, `bso.py` 1b727493…, `series.py` 3ee90f93…, plus `yardstick_seq.py`, `soap.py` and the F1b reference json files;
- the start and end blocks are identical (`PROVENANCE UNCHANGED`);
- reproduction check `REPRO OK` (log `check_repro_2026-11-28_174605_login35.log`).

Every derived number below is from `sweep_summary.py`.

**CE** (floors per seed 1.8415, 1.7430, 1.8213):

| Rate | seed 5 | seed 6 | seed 7 | mean |
|---|---|---|---|---|
| 0.01 | 1.4157 | 1.3749 | 1.4048 | 1.3985 |
| 0.015 | 1.3811 | 1.3406 | 1.3678 | 1.3632 |
| 0.02 | 1.3642 | 1.3275 | 1.3530 | 1.3482 |
| **0.025** | 1.3604 | 1.3168 | 1.3486 | **1.3419** |
| 0.03 | 1.3680 | 1.3181 | 1.3625 | 1.3495 |
| 0.04 | 1.4699 | 1.4275 | 1.4582 | 1.4519 |

**Tuned rate 0.025.** Paired by seed, the other rates minus the tuned one, as mean (standard error), with every seed favouring the tuned rate:

| Rate | Difference |
|---|---|
| 0.01 | +0.0565 (0.0008) |
| 0.015 | +0.0212 (0.0014) |
| 0.02 | +0.0063 (0.0022) |
| 0.03 | +0.0076 (0.0036) |
| 0.04 | +0.1100 (0.0004) |

**MSE** (floor 1.28):

| Rate | seed 5 | seed 6 | seed 7 | mean |
|---|---|---|---|---|
| 0.003 | 18.4580 | 15.3589 | 16.9054 | 16.9074 |
| 0.005 | 14.1468 | 11.7496 | 13.0576 | 12.9847 |
| 0.01 | 12.3372 | 10.1775 | 11.4816 | 11.3321 |
| **0.015** | 12.3312 | 9.2698 | 11.0251 | **10.8754** |
| 0.02 | 14.5319 | 8.9789 | 12.0001 | 11.8370 |
| 0.025 | 23.2068 | 8.7015 | 27.1079 | 19.6721 |
| 0.03 | 10.9529 | 25.5671 | 36.9928 | 24.5043 |
| 0.04 | 11.1451 | 23.8333 | 53.8144 | 29.5976 |
| 0.05 | 65.3068 | 18.2686 | 47.3712 | 43.6489 |
| 0.1 | 61.3461 | 75.2296 | 83.8191 | 73.4649 |
| 0.3 | 92.7876 | 62.9485 | 90.2779 | 82.0047 |

**Tuned rate 0.015, preliminary.** Paired by seed, the neighbouring rates minus the tuned one:
- 0.01: +0.4567 (standard error 0.2603), all three seeds favouring the tuned rate;
- 0.02: +0.9616 (standard error 0.7193), two of three seeds.

Rounded, for summaries: CE tuned mean 1.3419; MSE means 10.88 at 0.015, 19.67 at 0.025 and 43.65 at 0.05. Seed values at MSE: 14.53, 8.98 and 12.00 at 0.02; 8.70 and 27.11 at 0.025; 25.57 at 0.03. Above about 0.02, single MSE runs jump to 1.6–5.9× their loss at the next lower rate (e.g. seed 5: 11.15 at 0.04, then 65.31 at 0.05).

**Reproduction.**
- `sweep_summary.py` counts 42 match, 0 mismatch against the F1b json files at 4 decimals.
- Seed 5 at the three rates never logged before matches F1's session-only figures (18.46, 61.3 and 92.8) at their printed precision. That comparison was made by hand, since those figures have no json.
- These 4-decimal matches are consistent with deterministic runs; they do not prove it.

**Predictions** (A1 stage 0b contract), all met:
- the worker's: the repeated values match, and the tuned rates are unchanged;
- the theory auditor's: MSE 0.003 at seeds 6 and 7 "about 15.3 and 16.9", measured 15.3589 and 16.9054; MSE 0.1 and 0.3 at seeds 6 and 7 "about 50–90", measured 62.9485–90.2779, the top value 0.3 above that range.

*Interpretation (open, task A2):* SOAP fails abruptly and seed-dependently on MSE above about 0.02.

## Common provenance of F10–F13 (A1 stage 1a pilot, 2026-11-28)

- **Labels:** measured; **1 seed (5), 1 state (CE θ_150, published SOAP, rate 0.025), preliminary** (USER_RULES D2), kept out of explanations.
- **Logs:** `$SCRATCH/hn_logs/bso_A1s1a_pilot/` (`results.json`, `run.log`, `validate.log`, `provenance.txt`). Worker submission: `active/inbox/2026-11-28_1920_worker_A1-stage1a-result.md` (moved to `active/inbox/merged/` on merge).
- **Provenance** (`provenance.txt`):
  - git commit dccb369 on branch bs-optimizer, with a clean `bs_optimizer/` tree; the start and end blocks are identical (`PROVENANCE UNCHANGED`, `A1S1A OK`);
  - md5s: `a1s1a.py` 5b9155a5…, `run_a1s1a.sh` 68bfb046…, `rootR.py` 2b5086e0…, `validate_rootR.py` 2755019a…, `stepgap.py` 8d397113…, `series.py` 3ee90f93…, `diag.py` e8510814…, `bso.py` 1b727493…, `yardstick_seq.py` 4e4526aa…, `soap.py` d90c23e2…, `best_step/verification/tf_check.py` e6ac4df6…;
  - host login39, GPU A100 80GB PCIe, image ef965abd… (nersc/pytorch:26.01.01).
- **Reproduction check:** `check_repro_2026-11-28_190902_login39.log`. SOAP at 0.02 gives end/floor 1.3642, matching F1c seed 5. The match was made by hand; the log quotes no `REPRO OK` line.
- **The state** reproduces F1c's held-out loss 3.050065 exactly (relative difference 0).
- **Data:**
  - $D$ is 1024 fresh sequences (seed 31001) and $F$ is 2048 fresh sequences (seed 31002); they share 0 sequences.
  - Losses, gradients, series and L-BFGS are in float64, on the exact cast of the float32 state (`th64` in `a1s1a.py` at the md5 above). The logged `default_dtype` float32 is only torch's global default.
- **Radii:** accepted after `VALIDATION PASSED`. 19 norm-vector radii and 2 full-array radii agree with `tf_check.radius` to 1e-10. The full-array and saved norms differ by 1.3e-15.

## F10. SOAP's own step against the root-test estimate ρ̂ (measured; CE θ_150, rate 0.025)

$\hat\rho$ is the root-test radius along SOAP's actual step $d_{\rm SOAP}=\theta_{151}-\theta_{150}$ (the step is at $\tau=1$), from the read-out coefficients at orders $K_{\rm rt}$ = 24 and 32 on the set. Above 1 means the step is inside the root-test estimate. $1/\hat\rho$ uses F2's `edge_rt` convention. *Note (knowledge admin, 2026-11-28; values unchanged, wording revised):* every $\hat\rho$ in F10–F12 is the root-test estimate [truncation: finite $K_{\rm rt}$], a cross-check only, and is never R. R itself comes from the exact source zeros (BEST_STEP Theorem 3; charter §2; `closed/README.md#c9`), extended to this pre-LN model by the theory note `theory/inbox/2026-11-28_2345_worker_A1-1b-H1-removable-sources.md` (theory audit `active/audits/s1b_H1_theory.md`; not yet merged). R has not yet been computed at any point in F10–F12.

| Set | ρ̂ at 24 | ρ̂ at 32 | 1/ρ̂ at 24 | 1/ρ̂ at 32 | Change 24→32 |
|---|---|---|---|---|---|
| D | 2.5602 | 2.4465 | 0.3906 | 0.4087 | −4.4% |
| F | 2.6182 | 2.4514 | 0.3819 | 0.4079 | −6.4% (over the 5% tolerance: unstable) |

- SOAP's step is inside the root-test estimate on both sets, at about 0.4 of the distance to the estimated edge along its own direction.
- Top linearised sources (an estimate): on $D$, tanh1 0.396, tanh0 0.258, smx1 0.247; on $F$, tanh1 0.396, smx1 0.274, tanh0 0.259. No LayerNorm source is in the top three.
- *Open, about the estimator only (A1-T-asym is closed, `closed/README.md#c9`; the root test is a cross-check):* the change from order 24 to 32 (−4.4% on D, −6.4% on F) is larger than an isolated branch point gives, and it depends on the direction (F12), not on the distance to the edge. Where R lies along these directions is for A1 stage 1b, which computes R from the exact source zeros (contract `active/inbox/2026-11-28_2330_worker_A1-stage1b-contract-v1.md`), and for A1-T-rootlin as rescoped (the linearised edge against the exact source zeros).

## F11. `lbmin` decrease ratio at CE θ_150, under the A1 K4 definition (measured; **not the F8 quantity**)

**Definition (A1 K4), exactly:** the decrease on $F$ at `ceiling`'s step on $D$, capped at 0.999 of the linearised edge on $D$ (no line optimum, no line search on $F$), ÷ SOAP's own decrease on $F$; rate 0.025; `ceiling` seed 31003.

`ceiling` settings (`stepgap.py` 144–170):
- Adam at rates (1e-3, 3e-3, 1e-2), 1500 iterations each;
- minibatches of 256 from $D$, from the global torch RNG;
- every 10 iterations, the linearised edge is checked on $D$[:256] and the point is projected to 0.999 of it;
- the final rescale to 0.999 and the choice of rate use all of $D$.

**Value: 297.7.**
- The decrease on $F$ is 0.10764 nats.
- On $D$, $L_D$ goes from 3.041658 to 2.831298, a decrease of 0.2104. That is about twice the decrease on $F$.

Scope:
- A stand-in, not an R-bounded optimum: the point has not been checked against R (exact source zeros), and the root-test estimate leaves its position undetermined (F12).
- F8 takes the line optimum on fresh data, with stepgap's own draws, at rate 0.02. F8's CE-150 value of 107 is a different quantity, so it is not a change.
- A6 may reuse F11 only if A6 adopts this definition.
- The denominator is small (F13).

## F12. Root-test estimate ρ̂ against the linearised edge (measured; CE θ_150, rate 0.025, on $D$)

The rows are the points. The columns are the largest linearised per-source rate (1 = the estimated edge); $\hat\rho_D$ at orders 24 and 32; the ratio $(1/\hat\rho_D)$ ÷ the linearised rate at each order (above 1 means the root-test estimate is smaller than the linearised estimate); and the reading.

| Point | Linearised rate | ρ̂_D at 24 | ρ̂_D at 32 | Ratio at 24 / 32 | Reading |
|---|---|---|---|---|---|
| SOAP's step | 0.396 | 2.560 | 2.447 | 0.99 / 1.03 | inside; the two estimates agree |
| `ceiling` start (0.999 of the linearised edge) | 0.999 | 1.0125 | 0.9184 | 0.99 / 1.09 | **undetermined**: inside at 24, outside at 32; 24 and 32 differ by 9.3%, over the 5% tolerance |
| pcg2 start (0.999 of the linearised edge) | 0.999 | 0.8389 | 0.8394 | 1.19 / 1.19 | **outside** the root-test estimate, stable: the estimate ends at about 0.84 of the linearised edge along this direction |

- The pcg2 start used 2 PCG iterations with SOAP's Gauss–Newton diagonal on the $D$ gradient (relative residual 1.03, so in effect a preconditioned gradient direction). The line search on $D$ ended at the top of its grid, s = smax = 0.355.
- Decreases at the pcg2 start: 0.0940 nats on $F$ (260.0× SOAP's) and 0.1627 on $D$.
- L-BFGS on $L_D$ from 0, from $d_{\rm SOAP}$ and from the `ceiling` start left the root-test estimate within its first 25 iterations at every run: $\hat\rho_D$ 0.20–0.21 at both orders, with $L_D$ 2.265 / 2.269 / 2.159 and the gradient at 0.54–0.71 of its start.
- The lowest point inside the root-test estimate among those tested is the zero step. That is an artefact of checking only every 25 iterations, not a fact about the best step.
- *Interpretation (open, one state, task A1-T-rootlin):* the linearised estimate tracks the root test at SOAP-sized steps and lies beyond the root-test estimate near the edge along pcg2. F2's order-8 batch values went the other way.

## F13. SOAP's one-step decrease at CE θ_150, rate 0.025 (measured)

- **On F:** $L_F$ 3.045327 → 3.044965, a decrease of **3.616e-4 nats**.
- **On D:** $L_D$ 3.041658 → 3.041670, an **increase of 1.3e-5**. The sign rests on float64 evaluation: the float32/float64 gap is about 1.4e-5 at the pcg2 point.
- The step is from a 32-sequence batch. The ÷ SOAP ratios at this state (F11: 297.7; pcg2: 260.0) are large partly because this denominator is small, so absolute decreases in nats are the headline numbers.
- After the first L-BFGS block, which is outside the root-test estimate, $L_F$ was 3.0143 from 0, 3.0030 from $d_{\rm SOAP}$ and 3.0601 from the `ceiling` start (worse than θ's 3.045327), while $L_D$ fell to 2.159–2.269.
