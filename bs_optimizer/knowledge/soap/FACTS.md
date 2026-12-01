# SOAP: what has been computed

**Single-problem** (CHARTER appendix, 2026-11-30, "Do not optimize for one problem"): every fact in this file is for one problem, the synthetic teacher-sequence bench `bench/yardstick_seq.py` (CE and MSE are two losses on it), and is labelled single-problem; the other problems in `$SCRATCH/training_data` are not measured here. Flops: see fact FL1 below in this file [FL1].

**Optimizer.** Published SOAP (`$SCRATCH/swin_long24/code/optimizer/bench/third_party/soap/soap.py`, class `SOAP`, unmodified): betas (0.9, 0.95), precondition frequency 10, no weight decay, rate with linear decay to 0.

**Bench** (`bench/yardstick_seq.py`, md5 4e4526aa…): a transformer, 2 blocks, $D=48$, $T=32$ positions, vocabulary and outputs 256, 82 144 weights, tanh MLP, parameter-free LayerNorm, single-head causal attention. The teacher is the same architecture. Each step gets a fresh batch of 32 sequences (streaming), 600 steps. Seed 5 throughout.
- Cross-entropy (CE): floor 1.8415 (seed 5, on the GPU). *Note (knowledge admin, 2026-11-29, run ledger):* CPU debug runs at seed 5 print CE floors 1.7920 and 1.8440 (`$SCRATCH/hn_logs/held/oh1/v3/dbg/t7*.log`, `t3c*.log`), so the teacher draw, and with it the floor, depends on the device and code path (the kind of effect KG2 describes). CPU numbers are not compared with GPU facts.
- Squared error (MSE): floor 1.28.

**Labels:** *measured*: the number as computed. *interpretation*: a reading, a hypothesis until explained. Everything below is **one seed** unless its section says otherwise (F1b, F1c, F14–F17 have three), so preliminary (USER_RULES D2), and kept out of explanations until repeated.

**Code location at run time.** The runs below used `bs_optimizer/bench_dev/`, now `bench/`. `diag.py` ran **before** its audit fixes. The pre-fix file was not kept; the current `bench/diag.py` (md5 e851081…) is the fixed version.

**Name convention.** "Line optimum" or `s_line` (the logs and some scripts call it `s_best` / "best in R") is the best multiple of one given direction on fresh data. It is a stand-in, **not** the best step.

## F1. Rate sweep, end loss ÷ floor at 600 steps (measured) — **the cells rerun at seed 5 are superseded by F1c**; the CE cells at 0.003, 0.05, 0.06 and 0.1 are not

Mean of the last 3 held-out evaluations (512 held-out sequences). Script `bench/bso.py` (`opt=soap`, md5 1b727493…).

| Rate | 0.003 | 0.01 | 0.015 | 0.02 | 0.025 | 0.03 | 0.04 | 0.05 | 0.06 | 0.1 | 0.3 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| CE | 1.6686ᵃ | 1.4157ᵃ | – | 1.3642ᵇ | – | 1.3680ᵃᶜ | 1.4699ᶜ | 1.4719ᶜ | 1.8007ᶜ | 2.0118ᵃ | – |
| MSE | 18.46ᵈ | 12.34ᵈ | 12.33ᶜ | 14.53ᶜᵈ | 23.21ᶜ | 10.95ᶜ | – | 65.3ᵈ | – | 61.3ᵈ | 92.8ᵈ |

Sources:
- ᵃ `$SCRATCH/hn_logs/bso_soap_ce.log`.
- ᵇ An earlier sweep printed to the session output only; the log was not saved, so these are **not traceable to a file**.
- ᶜ `$SCRATCH/hn_logs/bso_controls_{ce,mse}.json`.
- ᵈ `$SCRATCH/hn_logs/bso_soap_mse.json` (2026-11-28 13:33, md5 b7c89cb7cc0ef204fdfe53caeeaf1e36), mean of the last 3 held-out values ÷ floor: 18.458, 12.3372, 14.5319, 65.3068, 61.3461, 92.7876 at rates 0.003, 0.01, 0.02, 0.05, 0.1, 0.3. *(Correction, knowledge admin, 2026-11-29, from the run ledger: these MSE cells were marked ᵇ, "not traceable", but the file exists and matches. Only CE 0.02 (ᵇ) has no file of its own; F1c reruns it.)*

*Interpretation (superseded by F1b):* MSE is not monotone in the rate, which suggested a large seed-to-seed spread.

## F1b. Tuned rate at 3 seeds (measured; A1 stage 0, 2026-11-28) — **superseded by F1c**

Published SOAP, 600 steps, end loss ÷ floor. Logs: `$SCRATCH/hn_logs/bso_A1_sweep0/` (with `provenance.txt`: login35; md5 of `bso.py` 1b727493…, `yardstick_seq.py` 4e4526aa…, `soap.py` d90c23e2…; `series.py` (imported by `bso.py`, not used by the SOAP arms) 3ee90f93… was not recorded at run time and is the current file). The 10 F1 values at seed 5 that the sweep repeated matched at printed precision (4 decimals), which is consistent with deterministic runs but does not prove it. The session-only values ᵇ at MSE 0.01 and 0.05 and CE 0.02 now have logs; **MSE 0.003, 0.1 and 0.3 were not rerun** (*correction 2026-11-29:* they are not untraceable; their seed-5 values are in `bso_soap_mse.json`, F1 source ᵈ). The md5 of `sweep0.sh` was not recorded at run time, and the `sweep0.sh` of that time did not record `series.py` (the current one does). This provenance gap is permanent; a rerun with full provenance is proposed (A1 stage 0b). The run predates `runq.sh`. A seed changes the student's start, the teacher, the batch stream and the held-out set.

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
  - steps 205–505: `s_line` 0.445–1.0;
  - steps 525–585: `s_line` 1.13, 1.38, 1.89, 3.5, so SOAP's late MSE steps are also short. *(Correction, knowledge admin, 2026-11-29: the fact said "from step 205: 0.45–1.0"; `bso_diag/mse-soap-0.01.log` (md5 735ce904…) lines 30–33 give the last four.)*
- **Caveat (diag audit S3):** the grid could pin `s_line` at its ends.

*Note (2026-11-29):* F16 measures SOAP's CE line optimum at the tuned rate 0.025, 3 seeds, scored on an independent set, with an uncapped grid. Different rate and states, so it complements F3 and does not supersede it.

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

 *(Label, knowledge admin k5, 2026-11-29, RULINGS L23/L189):* this is the pooled weight-basis estimator $1-\sum\varsigma^2/\sum\nu^2$ (ESTIMATORS E4), a stand-in; it is **not** BEST_STEP Theorem 12's per-kernel-mode $\chi_k$, whose per-mode form is proved for squared error only (BEST_STEP §8, line 189), so on CE it has no theory counterpart.

 *(Code check, knowledge admin k5, 2026-11-30; flagged by the P7 worker.)* `bench/diag.py`:75–76 (md5 e8510814…, the fixed file; the pre-fix file that ran is not kept) bias-corrects SOAP's first moment with exponent `step − 1`. Published `soap.py` (d90c23e2…) skips its first call without counting it (lines 129–153) and then folds exactly `state["step"]` updates into `exp_avg` (lines 163–166). So the correct exponent is `step`, and F5's prior is one correction step off: the factor is $1/(1-0.9^{k-3})$ in place of $1/(1-0.9^{k-2})$ at loop step k. **At F5's steps (k ≥ 105) this changes the prior by 2e-6 relative or less, so F5's numbers are not materially affected.** Readings at k = 5 (43%) and k = 25 (1.1%) would be; none of them is in a fact. Adam's path (`tp = step`) is correct, so AF2 and the F5-against-AF2 comparison stand.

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

*Label (knowledge admin k5, 2026-11-29):* here $\lambda_k$ is an estimate of diag G in SOAP's basis (4 sampled-output readings), and $\chi_k$, $\varsigma_k^2$ are per-weight-basis-direction estimates inside the failed diagonal model: stand-ins, not Theorem 12's per-kernel-mode $\chi_k$ or Theorem 11's $\varsigma_k^2$.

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

*Interpretation (open, one draw per state):* the quality of the gradient estimate dominates the per-step decrease. At CE 150 / 300 / 500 and MSE 500, a sharper operator on the batch gradient alone gets worse with more iterations, which is consistent with BEST_STEP Theorems 9, 10 and 12. *(k5, 2026-11-29: Theorem 12 is a squared-error, per-kernel-mode statement; on the CE states it is not a theory result, BEST_STEP §8 line 189, so the CE part of this reading rests on Theorems 9–10 only.)* This is **not** universal: CE 50 is flat (2.0 / 2.0 / 1.7) and MSE 150 rises (0.9 / 1.3 / 2.5). The 1024-sequence gradient uses 32× the data, so it is not what memory gives.

**Note (2026-11-28, A1 stage 1a; added, F8 unchanged):**
- F8's points were not root-tested. At CE θ_150, rate 0.025, 0.999 of the linearised edge along the pcg2 direction lies outside the root-test estimate ($\hat\rho_D$ 0.839 / 0.839 at orders 24 / 32). Along `ceiling`'s step, the position is undetermined (1.0125 / 0.9184) [F12]. So the qualifier "inside the *estimated* R" matters, and F8's ratios may include steps beyond R. Whether they do at F8's own states, against R from the exact source zeros, is task A1-T-rootlin (rescoped).
- F11 is a different quantity from F8's `lbmin` column (decrease at the capped `ceiling` step on $F$, no line optimum; rate 0.025; seed 31003). F11's 297.7 and F8's 107 at CE 150 must not be read as a change.

(Label, knowledge admin km3, 2026-11-30, E12): every value in F8's table is a ratio to SOAP's one-step decrease, from one draw per state with no SE over F's sequences. Under theory/ESTIMATORS.md E12 (a) item 4 a ratio is a **readout only**, never a decision term; a comparison against a threshold is decided only by the paired contrast Z = N − c·Dn over F with its SE, after E12 (d)'s resolvability test [KG1]. The numbers are unchanged.

## F9. $\eta p\lambda$ per direction along SOAP (measured; the maximum is noise-inflated)

Here $\eta p$ is SOAP's per-direction step size and $\lambda$ an estimate of diag G in SOAP's basis from 4 sampled-output readings (a stand-in for the Gauss–Newton diagonal) (diag audit S2).
- **CE, rate 0.02:** max 0.015–4.04.
- **MSE, rate 0.01:** max 1.0–29.2 (29.2 at step 125).

On the diagonal quadratic model (derived, audit S7; that model failed validation at one state, OH4):
- SOAP's average with $\beta_1=0.9$ is stable for $\eta p\lambda<2(1+\beta_1)/(1-\beta_1)=38$.
- With transport added, it is stable only for $\eta p\lambda<2$.

## Not yet computed (active/A1)

The best step $d^*$ (R by the root test where its error is within what the decision needs, charter §2 as of 2026-11-29); a converged series ladder $d_{(n)}$ for $n\ge2$ (F19's orders 2 and 3 did not move); SOAP's place on it. F18's lowest found point is the nearest stand-in, and its run was INCONCLUSIVE.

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
- Seed 5 at the three rates not rerun in F1b matches F1's figures (18.46, 61.3 and 92.8) at their printed precision. That comparison was made by hand. *Correction (2026-11-29):* those figures do have a json, `bso_soap_mse.json` (F1 source ᵈ), which matches F1c's seed-5 values 18.4580, 61.3461, 92.7876 to 4 decimals.
- These 4-decimal matches are consistent with deterministic runs; they do not prove it.

**Predictions** (A1 stage 0b contract), all met. *(Label, knowledge admin k5, 2026-11-29, RULINGS L191):* BEST_STEP gives no statement about the end loss (§8, line 191), so these end-loss predictions are predictions from facts and judgement, not theory results; "met"/"missed" scores them as such.
- the worker's: the repeated values match, and the tuned rates are unchanged;
- the theory auditor's: MSE 0.003 at seeds 6 and 7 "about 15.3 and 16.9", measured 15.3589 and 16.9054; MSE 0.1 and 0.3 at seeds 6 and 7 "about 50–90", measured 62.9485–90.2779, the top value 0.3 above that range.

*Interpretation (open, task A2):* SOAP fails abruptly and seed-dependently on MSE above about 0.02.

*Note (2026-11-29, F14):* in time, the failing MSE runs stall on the early plateau and then fall slowly, with no upward move of the held-out loss in steps 10–150, and the failure is not monotone in the rate at seeds 5 and 6 [F14]. *Reproductions (2026-11-29):* the published-SOAP arm at rate 0.025 in OH1 v2 gave 1.3604 (seed 5, `bso_OH1_v2_ce`), 1.3168 (seed 6, `bso_OH1_v2_ce_s6_r3`) and 1.3486 (seed 7, `bso_OH1_v2_ce_s7_r3`), and at MSE rate 0.015 gave 12.3312, 9.2698 and 11.0251 (`bso_OH1_v2_mse_s{5,6,7}`), equal to F1c at 4 decimals; A3's `a3_summary.py` pinned all seven F1c files by md5 (`reference pinned: all 7 files match`).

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

$\hat\rho$ is the root-test radius along SOAP's actual step $d_{\rm SOAP}=\theta_{151}-\theta_{150}$ (the step is at $\tau=1$), from the read-out coefficients at orders $K_{\rm rt}$ = 24 and 32 on the set. Above 1 means the step is inside the root-test estimate. $1/\hat\rho$ uses F2's `edge_rt` convention. *Note (knowledge admin, 2026-11-28; values unchanged, wording revised):* every $\hat\rho$ in F10–F12 is the root-test estimate [truncation: finite $K_{\rm rt}$], a cross-check only, and is never R. R itself comes from the exact source zeros (BEST_STEP Theorem 3; charter §2; `closed/README.md#c9`), extended to this pre-LN model by the theory note `theory/inbox/2026-11-28_2345_worker_A1-1b-H1-removable-sources.md` (theory audit `active/audits/s1b_H1_theory.md`; not yet merged). R has not yet been computed at any point in F10–F12. *Set label (2026-11-29, KG2):* the sets of F10–F13 were drawn with TF32 on; F18 reproduces the ρ̂ values along $d_{\rm SOAP}$ (ρ̂32 to 5 digits, ρ̂24 to 4) on its own (TF32-off) sets.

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
- **Set label (knowledge admin, 2026-11-29; KG2):** D and F here were drawn with TF32 on (the F13 path). Every loss and decrease in F11, and the ratio 297.7, belong to that path; none is divided by or compared with an F18–F20 number until KG2 is settled.
- (Label, knowledge admin km3, 2026-11-30, E12): the ratio 297.7 is a **readout only** (theory/ESTIMATORS.md E12 (a) item 4); the decreases 0.10764 (F) and 0.2104 (D) are point values on one draw of D and F with no SE over F's sequences. The numbers are unchanged.

## F12. Root-test estimate ρ̂ against the linearised edge (measured; CE θ_150, rate 0.025, on $D$)

The rows are the points. The columns are the largest linearised per-source rate (1 = the estimated edge); $\hat\rho_D$ at orders 24 and 32; the ratio $(1/\hat\rho_D)$ ÷ the linearised rate at each order (above 1 means the root-test estimate is smaller than the linearised estimate); and the reading.

| Point | Linearised rate | ρ̂_D at 24 | ρ̂_D at 32 | Ratio at 24 / 32 | Reading |
|---|---|---|---|---|---|
| SOAP's step | 0.396 | 2.560 | 2.447 | 0.99 / 1.03 | inside; the two estimates agree |
| `ceiling` start (0.999 of the linearised edge) | 0.999 | 1.0125 | 0.9184 | 0.99 / 1.09 | **undetermined**: inside at 24, outside at 32; 24 and 32 differ by 9.3%, over the 5% tolerance |
| pcg2 start (0.999 of the linearised edge) | 0.999 | 0.8389 | 0.8394 | 1.19 / 1.19 | **outside** the root-test estimate, stable: the estimate ends at about 0.84 of the linearised edge along this direction |

- The pcg2 start used 2 PCG iterations with SOAP's Gauss–Newton diagonal on the $D$ gradient (relative residual 1.03, so in effect a preconditioned gradient direction). The line search on $D$ ended at the top of its grid, s = smax = 0.355.
- Decreases at the pcg2 start: 0.0940 nats on $F$ (260.0× SOAP's) and 0.1627 on $D$. *Set label (KG2):* the F13 path (D and F drawn with TF32 on); these decreases and the ratio 260.0 are not comparable with F18–F20 numbers until KG2 is settled.
- L-BFGS on $L_D$ from 0, from $d_{\rm SOAP}$ and from the `ceiling` start left the root-test estimate within its first 25 iterations at every run: $\hat\rho_D$ 0.20–0.21 at both orders, with $L_D$ 2.265 / 2.269 / 2.159 and the gradient at 0.54–0.71 of its start.
- The lowest point inside the root-test estimate among those tested is the zero step. That is an artefact of checking only every 25 iterations, not a fact about the best step.
- *Interpretation (open, one state, task A1-T-rootlin):* the linearised estimate tracks the root test at SOAP-sized steps and lies beyond the root-test estimate near the edge along pcg2. F2's order-8 batch values went the other way.
- (Label, knowledge admin km3, 2026-11-30, E12): the ratio 260.0× SOAP's decrease is a **readout only** (theory/ESTIMATORS.md E12 (a) item 4); the pcg2 decreases (0.0940 on F, 0.1627 on D) are point values on one draw of D and F with no SE over F's sequences. The numbers are unchanged.

## F13. SOAP's one-step decrease at CE θ_150, rate 0.025 (measured)

- **On F:** $L_F$ 3.045327 → 3.044965, a decrease of **3.616e-4 nats**.
- **On D:** $L_D$ 3.041658 → 3.041670, an **increase of 1.3e-5** (no reliable sign: below the set-to-set difference, KG2; F10–F13's sets were drawn under TF32 on). The sign rests on float64 evaluation: the float32/float64 gap is about 1.4e-5 at the pcg2 point.
- The step is from a 32-sequence batch. The ÷ SOAP ratios at this state (F11: 297.7; pcg2: 260.0) are large partly because this denominator is small, so absolute decreases in nats are the headline numbers.
- After the first L-BFGS block, which is outside the root-test estimate, $L_F$ was 3.0143 from 0, 3.0030 from $d_{\rm SOAP}$ and 3.0601 from the `ceiling` start (worse than θ's 3.045327), while $L_D$ fell to 2.159–2.269.
- *Note (2026-11-29):* F18 and F19, at the same state and set seeds but a different code path, give θ's $L_F$ 3.045070 and SOAP's decrease on F 3.2356e-4; the difference from F13 is not yet explained (F18).

## F14. SOAP's MSE failures above rate 0.02, in time: early-plateau stalls, no upward moves in steps 10–150 (measured; from F1c logs, nothing rerun)

**Source:** worker A2 submission `knowledge/inbox/2026-11-29_1700_worker_A2-mse-plateau-fact.md`. **Labels:** measured; 3 seeds but one run per (seed, rate) cell, so each pair below is one seed: **preliminary** (USER_RULES D2). Interpretation separate.

**Provenance.**
- Logs: `$SCRATCH/hn_logs/bso_A1_sweep0b/mse_s{5,6,7}.json` (F1c; commit e4910df, clean tree, `PROVENANCE UNCHANGED`, `REPRO OK`); md5s a9c0fb6c…, f2552509…, 70bcfd39… (re-checked 2026-11-29).
- Extraction: `$SCRATCH/hn_logs/bso_A2_plateau/extract.sh`, md5 788cc68dcd3b1b045d72d054fc0ce10c (read-only `tr`/`grep`/`awk`; outside the repo, md5 recorded); output `extract_out.txt`, md5 41968a7f0af0b1bbb98833a18e300b01 (both re-checked).
- Field `hl`: [step, cumulative flops, held-out MSE] every 10 steps on 512 held-out sequences; floor 1.28.

**Held-out MSE (raw), fine rate → failing rate, same seed:**

| Pair | step 20 | step 50 | step 100 | step 300 | step 600 | F1c end ÷ floor |
|---|---|---|---|---|---|---|
| seed 6: 0.025 → 0.03 | 117.49 → 120.25 | 83.08 → 114.28 | 36.07 → 100.04 | 13.98 → 42.09 | 11.11 → 32.69 | 8.7015 → 25.5671 |
| seed 7: 0.02 → 0.025 | 121.05 → 121.64 | 109.99 → 115.38 | 81.36 → 98.06 | 22.25 → 45.55 | 15.33 → 34.64 | 12.0001 → 27.1079 |
| seed 5: 0.04 → 0.05 | 125.16 → 129.49 | 102.75 → 126.87 | 55.04 → 123.62 | 26.23 → 103.62 | 14.22 → 83.51 | 11.1451 → 65.3068 |
| seed 5: 0.02 → 0.025 (milder) | 126.79 → 126.09 | 116.70 → 116.61 | 87.82 → 93.55 | 29.58 → 39.10 | 18.56 → 29.65 | 14.5319 → 23.2068 |

**Upward 10-step moves of the held-out loss, steps 10–150:** none in any of the four failing runs. Over all MSE cells they occur only at rate 0.3 (all three seeds), at rate 0.1 at seeds 6 and 7 (not seed 5), and at seed 7, rate 0.04 (step 60, +0.2822). *(Corrected by the knowledge admin from `extract_out.txt`: the submission said "rates 0.1 and 0.3, at every seed"; seed 5 at rate 0.1 has none.)*

**Not monotone in the rate** (end ÷ floor, F1c): seed 5 is at 14.5319 (0.02) and 23.2068 (0.025), against 10.9529 (0.03) and 11.1451 (0.04), then 65.3068 (0.05). Seed 6 is at 18.2686 at 0.05, against 25.5671 (0.03) and 23.8333 (0.04).

*Interpretation (open, one seed per pair):* in the three clear pairs the failing run stays on the early plateau (held-out about 100–125) longer than the fine run, the gap opening between steps 20 and 100, and then falls slowly to step 600 without closing it; the milder pair has no early stall. Read with the non-monotone rates, this is consistent with a delayed, seed- and rate-dependent escape from the early plateau, not with a rate threshold or a blow-up. Task A2.

## F15. SOAP's steps in the MSE failure pairs against the root-test estimate of R (measured; A2, steps 1–150)

**Source:** `active/inbox/2026-11-29_worker_A2-result.md`. **Labels:** measured; each pair is one seed: **preliminary**. $m_B=1/\hat\rho_{24}$ is the **root-test estimate** of where R ends along SOAP's step [truncation: finite $K=24$], on the batch. Its 2–9% 24→32 change (a self-consistency spread, not an error bound against R; KG3) was measured at a step inside the estimate ($\hat\rho\approx2.5$, F10/F12); it is **not validated** at the radii here ($\hat\rho$ down to about 1e-3), so values in the hundreds are orders of magnitude, not numbers. Never "R".

**Provenance** (`$SCRATCH/hn_logs/bso_A2_steps/provenance.txt`): host nid200345; commit 4bec5b8 on bs-optimizer, clean `bs_optimizer/` tree at start and end; `REPRO OK` (1.3642, `check_repro_2026-11-29_112043_nid200345.log`); `F1C JSON OK`; `PROVENANCE UNCHANGED`; `A2_STEPS OK`. md5s: `run_a2_steps.sh` 2941ce24…, `a2_steps.py` 1af79b5a…, `rootR.py` 2b5086e0…, `series.py` 3ee90f93…, `bso.py` 567a977a…, `yardstick_seq.py` 4e4526aa…, `soap.py` d90c23e2…; contract v3 `active/inbox/2026-11-29_worker_A2-contract-v3.md` c6ad8864…. Results `results_s{5,6,7}.json` 6c0e624e…, 72cff280…, 7977863b… (re-checked). Analysis `$SCRATCH/hn_logs/held/a2/analyze_a2.py` 38e2f2f8732e77f9e29caaf25a094a07 (outside the repo; md5 recorded), output `analyze_a2_out.txt` 51266b5fe00b33bf88205da93e5a7d13 (re-checked). Reproduction gate: held-out at steps 10–150 equal to F1c (relative 0.0) in all 8 runs. **Audit status:** no audit of contract v3 is on file in `active/audits/` (the worker says so too).

| Pair (seed: fine → failing) | share of steps 1–150 with $m_B\ge1.1$, fine / failing | median $m_B$ (steps 20–100), fine / failing | q (contract v3 §6) | fine steps with $m_B<0.9$ | failing steps with $\Delta L_P\ge0$ | pair branch |
|---|---|---|---|---|---|---|
| seed 6: 0.025 → 0.03 | 0.360 / 0.993 | 0.837 / 484 | 440.6 | 43 of 81 | 0.07 | A |
| seed 7: 0.02 → 0.025 | 0.993 / 0.993 | 148 / 312 | 1.655 | 0 | 0.05 | C |
| seed 5: 0.04 → 0.05 | 0.993 / 0.993 | 40.9 / 157 | 3.247 | 0 | 0.16 | C |
| seed 5: 0.02 → 0.025 | 0.993 / 0.993 | 171 / 239 | 1.157 | 0 | 0.02 | B |

- The only step inside the estimate in every run is step 1 (zero).
- $m_P/m_B$ (median, a set four times larger): 0.918, 0.650, 1.720, 0.458; at least 1 at only 30–60% of steps — one sign that the estimator is unreliable this far out.
- Pre-written rule (contract v3 §6): pairs A, C, C, B → overall **C** (mixed).

*Interpretation (open, preliminary):* in 3 of 4 pairs the fine runs are also outside the root-test estimate on 99% of steps (median $m_B$ 40.9–171) and still leave the plateau, so these numbers give no support for "steps outside the estimate cause the stall"; seed 6 is the one pair where the fine run stays near or inside the estimate. The theory admin's v1 predictions (made for Theorem 3's $m$, a different object) missed on P1 (seed 6), P3 and P5; that comparison is R-H2b work for the theory admin.

## F16. SOAP's late CE steps against the real-loss line optimum along its own step, at the tuned rate (measured; A5 stage 1; complements F3, does not supersede it)

**Labels:** measured; **3 seeds (5, 6, 7), one state sequence per seed, CE only, preliminary** for any explanation (one run per seed). Every line optimum here is "the real-loss line optimum along SOAP's step (membership in R not checked)" — a stand-in, never "best". $G_{\rm tail}$ is **[truncation: one step at a time, additive over steps, interpolated over 10-step gaps]**.

**Setting:** published SOAP (`soap.py` d90c23e2…), CE, $\eta_0$ 0.025 (F1c tuned), betas (0.9, 0.95), weight decay 0, precondition frequency 10, linear decay, K 600. Checkpoints every $k\equiv5 \pmod{10}$ (60 per run). Line grid $s\in[0.064,64]$ (45 log points plus $s=1$), **no cap**. $s_A$ chosen on set A (1024 fresh sequences, generator 41000+seed), scored on set B (42000+seed), disjoint from each other, the pool and the held-out set.

**Provenance** (`$SCRATCH/hn_logs/bso_A5_line_r2/provenance.txt`): host login31, A100-PCIE-40GB, image ef965abd…; commit ac220ff, clean tree at start and end; `PROVENANCE UNCHANGED`; `A5 STAGE1 OK`; all seeds exit 0. md5s: `run_a5_line.sh` 4e13c147… (the contract v2 listed 0096dc86…; the committed file at ac220ff is the one run), `a5_line.py` b8847d2c…, `series.py` 3ee90f93…, `yardstick_seq.py` 4e4526aa…, `soap.py` d90c23e2…, F1c `ce_s{5,6,7}.json` a9cde7cf…, e07255da…, f386912d…. Per-seed reproduction: 60 held-out values match F1c to ≤ 1e-6 (`REPRO OK` in each log). The wrapper's `check_repro` gate is the log `check_repro_2026-11-29_105932_login31.log` (ARM line 1.3642); **the provenance file itself has no `REPRO OK` line**. Results `ce_s{5,6,7}.json` 85436eb1…, 0ab8f6ba…, 32c2adc6….

| Seed | $k_x$ (first checkpoint after which $s_A>1$ throughout) | $G_{\rm tail}$ on B (nats) | $G_{\rm tail}$ ÷ floor | $G_{\rm tail,A}$ (same set) | bias A − B |
|---|---|---|---|---|---|
| 5 | 495 | 0.06293 | 0.0342 | 0.07523 | 0.01230 |
| 6 | 495 | 0.05849 | 0.0336 | 0.07288 | 0.01439 |
| 7 | 495 | 0.06963 | 0.0382 | 0.07307 | 0.00344 |

Mean $G_{\rm tail}$ ÷ floor 0.0353 (computed by the knowledge admin from the three SUMMARY lines). It is above the contract's stage-2 trigger 0.0063, so stage 2 ran (F17). The trigger compares a summed one-step estimate with an end-loss difference; no end-loss conclusion rests on F16.

## F17. Taking each tail step at its one-step line optimum (an oracle using 1024 fresh sequences per step) gives a *higher* end loss than published SOAP (measured; A5 stage 2)

**Labels:** measured; CE, rate 0.025; seeds 5 and 7 admissible, **seed 6 not admissible** (below); **preliminary**. An oracle diagnostic, not a design. Line optima: "membership in R not checked".

**Setting:** identical to F16 up to $k_x=495$; from step 495 to 600 (106 steps), after each `opt.step()` the step is rescaled to $s_C$ chosen on a new fresh set C (1024 sequences, generator 43000+seed) on the same uncapped grid. Reported: end ÷ floor (mean of the last 3 held-out evaluations) and $\Delta$ = F1c tuned − stage 2, paired per seed.

**Provenance** (`$SCRATCH/hn_logs/bso_A5_tail/provenance.txt`): host nid200345, A100-SXM4-80GB; commit f8d312d, clean tree at start and end; `PROVENANCE UNCHANGED`. md5s: `run_a5_tail.sh` 3a334cec…, `a5_tail.py` 6caf1f32…, `yardstick_seq.py` 4e4526aa…, `soap.py` d90c23e2…, F1c and F16 jsons. **Flags:** (i) the two scripts live in `$SCRATCH/hn_logs/held/a5/`, outside the repo, so the clean-tree check does not cover them (md5s recorded); no code audit of `a5_tail.py` is on file, though contract v2 required one before stage 2; (ii) no `REPRO OK` line in the provenance (the `check_repro_2026-11-29_115652_nid200345.log` ARM line shows 1.3642) and no wrapper OK line; (iii) **seed 6 exited 4**: `FRESH SETS OVERLAP 6` (6 sequences of C shared with the pool or held-out set, 8 duplicates within C), so its own gate failed and it printed no `REPRO OK`. Results `ce_s{5,6,7}.json` 33ae3f18…, eb11a7e6…, f50f370b….

| Seed | end ÷ floor, stage 2 | F1c tuned (0.025) | $\Delta$ (F1c − stage 2) | median $s_C$ | $s_C$ at grid top | reproduction before $k_x$ |
|---|---|---|---|---|---|---|
| 5 | 1.3650 | 1.3604 | −0.0046 | 2.02 | 1 of 106 | 49 values ≤ 1e-6 |
| 6 (not admissible) | 1.3227 | 1.3168 | −0.0059 | 1.73 | 1 of 106 | not printed (exit 4) |
| 7 | 1.3543 | 1.3486 | −0.0057 | 2.02 | 2 of 106 | 49 values ≤ 1e-6 |

- Flops: training 2.72e11 per seed; line search 2.41e13 per seed (89× the training flops).
- Contract decision rule ($\Delta\ge0.0063$ on all three seeds → design target): not met; $\Delta$ is negative on both admissible seeds (seed 6, not admissible, is also negative; it is not counted).
- Side by side: the one-step estimate $G_{\rm tail}$ ÷ floor was 0.0342 / 0.0382 (seeds 5 / 7, F16); the measured end-loss change is −0.0046 / −0.0057 ÷ floor in the other direction.

*Interpretation (open):* a greedy one-step line optimum in the tail raises the end loss at this rate and schedule; the one-step, additive estimate of F16 does not predict the end-loss effect, not even its sign. BEST_STEP §8 covers nothing about more than one step. The prediction comparison (worker P7, P8) is the theory admin's.

## F18. SOAP's one-step decrease at CE θ_150 against the lowest loss found inside the root-test estimate of R (measured; A1 reduced stage 1b, verdict INCONCLUSIVE)

**Labels:** measured; **1 seed (5), 1 state (CE θ_150, published SOAP, rate 0.025), preliminary**. The region is $\{\hat\rho_{32}>1\}$, the **root-test estimate of R at order 32** (order 24 reported), not R. Its "error 2–9%" is the 24→32 drift at the seven 1a points (SOAP's step, and the `ceiling` and pcg2 starts at 0.999 of the linearised edge), not a bound; at this fact's end points the 24→32 gap is 1.1% (from 0), 4.5% (from $d_{\rm SOAP}$), 12.5% (`lbmin`) and 6.0% (pcg2), so no validated error holds at the edge [KG3]. "Lowest found" is a stand-in for the best step, never "best". The run's own verdict: **INCONCLUSIVE** (starts in the region 4/4; spread of the decrease on D across starts 0.251 > 0.10; the lowest start's check failed).

**Provenance** (`$SCRATCH/hn_logs/bso_A1s1b_rt/provenance.txt`): host nid200345; commit cfd9594, clean tree at start and end; `REPRO OK` (1.3642, `check_repro_2026-11-29_113004_nid200345.log`); `PROVENANCE UNCHANGED`; `A1S1B_RED OK`. md5s: `run_a1s1b_red.sh` 30840582…, `a1s1b_red.py` cb81eb88…, `rootR.py` 2b5086e0…, `series.py` 3ee90f93…, `stepgap.py` 8d397113…, `bso.py` 567a977a…, `diag.py` e8510814…, `yardstick_seq.py` 4e4526aa…; contract `active/inbox/2026-11-29_1900_main_A1-stage1b-reduced-contract-v3.md` f69c1ec1…; inputs from `bso_A1s1a_pilot` (results.json b4d03042…, theta_150.pt 9fd7c960…, d_soap.pt 6c6fbf1a…, the four start tensors). Output `results.json` bf58409fcc9263e3613557a8d301bd2b (re-checked); end tensors in `tensors/`. Float64; D 1024 fresh sequences (seed 31001), F 2048 (seed 31002).

| Point | $L_D$ | $L_F$ | decrease on D | decrease on F | $m=1/\hat\rho_{32}$ | $\hat\rho_{24}$ | on the region's edge | check |
|---|---|---|---|---|---|---|---|---|
| θ_150 | 3.040952 | 3.045070 | — | — | — | — | — | — |
| SOAP's step | 3.040949 | 3.044746 | 2.97e-6 | 3.2356e-4 | 0.4087 | 2.5603 | no | — |
| end from 0 | 2.896997 | 2.953885 | 0.1440 | 0.09118 | 0.9766 | 1.0350 | yes | pass |
| end from $d_{\rm SOAP}$ | 2.872371 | 2.942582 | 0.1686 | 0.10249 | 0.9961 | 1.0493 | yes | pass |
| end from `lbmin` (lowest $L_D$) | 2.848693 | 2.944617 | 0.1923 | 0.10045 | 0.9698 | 1.1601 | no | **fail** |
| end from pcg2 | 2.867569 | 2.938689 | 0.1734 | 0.10638 | 0.99998 | 1.0601 | yes | pass |

- SOAP's decrease on F ÷ that of the lowest-$L_D$ point: 0.0032.
- Every solve stopped on "3 reverts in a row" (8, 19, 3 and 7 iterations).
- **Difference with F13 (same state, same set seeds; probable cause in KG2: TF32 off at F18's draws, on at F13's):** here θ's $L_D$ / $L_F$ are 3.040952 / 3.045070 and SOAP's decrease on F is 3.2356e-4 and on D 2.97e-6 (a decrease); F13 has 3.041658 / 3.045327, 3.616e-4, and an increase of 1.3e-5 on D. The root-test values along SOAP's step agree with F10: ρ̂32 to 5 digits (2.44652 against 2.44649), ρ̂24 to 4 (2.56028 against 2.56017). Until this is explained (different set draw, cast or evaluation path), F13 and F18 are not to be read as the same measurement. Also seen in F19 (same code path). *Note (2026-11-29):* F20 reproduces F18's θ_150 values in the same code path (θ $L_D$ 3.040952, $L_F$ 3.045070; SOAP's decrease on F 3.2356e-4).
- (Label, knowledge admin km3, 2026-11-30, E12): the one-step decreases above are point values on one draw of D and F, with no SE over F's sequences. Under theory/ESTIMATORS.md E12 (a) and (d), every comparison read from them (the order of the solve ends, SOAP's decrease against theirs) is **not decided under E12** until an SE over F exists. The ratio 0.0032 is also a readout only (E12 (a) item 4). SOAP's decrease on D, 2.97e-6, is below the KG1 floor, so it is indeterminate (E12 (d)). The numbers are unchanged.

## F19. The order-n series at SOAP's own step, and the order-1 rung of the ladder, at CE θ_150 (measured; A1 stage 2, reference-free run)

**Labels:** measured; **1 seed, 1 state (CE θ_150, rate 0.025), preliminary; no 1b reference (1b inconclusive, F18)**. $d_{(n)}$ is "the lowest found of $\Phi_n$ in $\{\hat\rho_{32}>1\}$" [truncation: order n; region = root-test estimate of R at order 32; the 24→32 gap at $d_{(1)}$ is 2.3%, and the 2–9% error of 1a is not validated at edge points, KG3]; a stand-in, never $d^*$.

**Provenance** (`$SCRATCH/hn_logs/bso_A1s2_full_r6/provenance.txt`): host nid001005 (A100-SXM4-40GB); commit d55805d, clean tree at start and end; `REPRO OK` (1.3642, `check_repro_2026-11-29_133501_nid001005.log`); `PROVENANCE UNCHANGED`; `A1S2_LADDER OK`; `YNOREF=1` (owner option 2). md5s: `run_a1s2_ladder.sh` f9c3c1ba…, `a1s2_ladder.py` 11efddf3…, `a1s1b_red.py` 974d947d… (**differs from the cb81eb88… that produced F18**; committed at d55805d), `rootR.py` 2b5086e0…, `series.py` 3ee90f93…, `stepgap.py` 8d397113…, `bso.py` 567a977a…, `diag.py` e8510814…, `yardstick_seq.py` 4e4526aa…; contract v4 `active/inbox/2026-11-29_1400_main_A1-stage2-ladder-contract-v4.md` 8faab252…; inputs F18's results.json bf58409f… and `end_lbmin.pt` 86e222ac…. Output `results.json` 552b11314c8d87d7bd951d4c51668687.

**The series at SOAP's own step** ($\Phi_n(d_{\rm SOAP})-L_D(\theta+d_{\rm SOAP})$): n = 1: 3.21e-4; n = 2: 3.20e-6; n = 3: −1.26e-6; n = 4: 1.30e-7; n = 5: 6.19e-8; n = 6: −3.30e-9. Side by side: SOAP's own decrease is 2.97e-6 on D and 3.2356e-4 on F (F18's code path).

**Ladder** (orders 1, 2, 3; start (a) = the previous rung):

| n | $\Phi_n$ at $d_{(n)}$ | $L_D$ | $L_F$ | decrease on D | decrease on F | $m$ | accepted steps | eligible for the stop rule |
|---|---|---|---|---|---|---|---|---|
| 1 | 2.899801 | 2.900360 | 2.955274 | 0.14059 | 0.08980 | 0.99953 | yes (best iteration 5 of 8) | yes |
| 2 | 2.899474 | 2.900360 | 2.955274 | 0.14059 | 0.08980 | 0.99953 | **none** (3 reverts at iteration 3) | no |
| 3 | 2.900408 | 2.900360 | 2.955274 | 0.14059 | 0.08980 | 0.99953 | **none** | no |

- $d_{(1)}$ is on the edge of the region and not converged along it (tangential |grad| / |grad| 0.582 > 0.01); check pass.
- Orders 2 and 3 never moved from $d_{(1)}$, so the stop rule (two consecutive eligible orders within 10%) was **not met**; the run says nothing yet about whether orders 2–3 change the rung. It is not "orders 1–3 agree".
- SOAP's decrease on F ÷ $d_{(1)}$'s: 0.0036. Series check at SOAP's step and at the rescaled F18 point: pass; at the F18 point itself the gate does not apply (rate 0.937).

*Interpretation (open, one state):* at SOAP's own step the order-1 series misses the real loss by 3.21e-4 nats, about the size of SOAP's decrease on F, while order 2 is within 3.2e-6. The theory admin compares this with its v3 notes.

(Label, knowledge admin km3, 2026-11-30, E12): the ladder's one-step decreases (0.14059 on D, 0.08980 on F) and SOAP's decrease on F are point values on one draw of D and F, with no SE over F's sequences. Every comparison read from them, including the ratio 0.0036 (a readout only, E12 (a) item 4), is **not decided under E12** (theory/ESTIMATORS.md E12 (a), (d)) until an SE over F exists. The series values Φ_n − L_D at SOAP's step are evaluations on a fixed D, not one-step decreases compared across draws, and this label does not cover them. The numbers are unchanged.

## F20. SOAP's one-step decrease split into information and operator at CE θ_150 and θ_500 (measured; A1 stage 3, P2)

**Labels:** measured; **1 seed (5), 2 states (CE θ_150 and θ_500, published SOAP, rate 0.025), CE only, preliminary**. The four corners are directions scaled to their line optimum $s_A$ on set A (1024 fresh sequences, seed 31021), inside $\{\hat\rho_{32}>1\}$, the **root-test estimate of R** (order 32; the 24→32 gap at the corners is 5.0–11.8%, so the 2–9% of 1a is not validated here, KG3), and scored on F (2048 sequences, seed 31002). They are stand-ins, never $d^*$. P1 is order-1 Gauss–Newton on D, $-G_D^+v$, by CG [truncation: order 1; CG, 250 iterations]. The decision reading (memory share) belongs to the active admin. "Nats" is the primary reading; the contract does not say which reading to use, and the run flags that.

**Provenance** (`$SCRATCH/hn_logs/bso_A1s3_r1/provenance.txt`): host nid003973; commit 94f1d63 (bench last changed at c429151); scoped clean tree (`bs_optimizer/bench` + pinned files) at start and end; `REPRO OK` (1.3642, `check_repro_2026-11-29_150642_nid003973.log`); `SMOKE OK`; every step exit 0; `PROVENANCE UNCHANGED`; `A1S3 OK`.
- md5s: `run_a1s3.sh` e87d66ca…, `a1s3_split.py` dd0ce4ed…, `a1late_state.py` c823921c…, `a1s1b_red.py` 974d947d…, `rootR.py` 2b5086e0…, `series.py` 3ee90f93…, `stepgap.py` 8d397113…, `bso.py` 567a977a…, `diag.py` e8510814…, `yardstick_seq.py` 4e4526aa…, `soap.py` d90c23e2….
- Pinned inputs: contract `active/inbox/2026-11-29_1434_active-admin_P2-stage3-decomposition.md` (rev 5.2) d40099b3…; F10–F13's `bso_A1s1a_pilot` results.json b4d03042…, theta_150.pt 9fd7c960…, d_soap.pt 6c6fbf1a…; F18's results.json bf58409f…; F19's results.json 552b1131….
- θ_500 (`state500/`, `a1late_state.py`), checked against the manifest: `theta_500.pt` abecb63c0f48c130eec4fb0405605ad8, `d_soap.pt` 76869d38a2a48430850006cc36e6c4e8, `dlo_standin.pt` 50443195…. Its held-out loss 2.5505597591400146 equals F1c's at that state exactly.
- Outputs: `combined.json` f70a8d3e012b7a1f4aa044e0ed154ef1; `s150/results.json` 4a822ed3…; `s500/results.json` 10aea5cc…; corner tensors in `s{150,500}/tensors/` (md5s in each manifest).

**Corners** (decrease on F, in nats, at $s_A$; "edge" = the line optimum sits on the edge of the region):

| State | a = (I0,P0) SOAP's direction | b = (I1,P0) SOAP's P on $g_D$ | c = (I0,P1) stand-in: CG(250) iterate on m (not $-G_D^+m$) | d = (I1,P1) $-G_D^+g_D$ |
|---|---|---|---|---|
| θ_150 | 0.001883 ($s_A$ 0.527) | 0.06896 ($s_A$ 1.063, edge) | 0.006499 ($s_A$ 0.001, edge) | 0.06659 ($s_A$ 0.0732, edge) |
| θ_500 | 0.000984 ($s_A$ 1.894) | 0.01709 ($s_A$ 4.313) | 0.000622 ($s_A$ 0.0025) | 0.02314 ($s_A$ 0.0745, edge) |

- **SOAP's actual step at s = 1 (side by side only):** decrease on F 3.2356e-4 at θ_150 (= F18) and 8.715e-4 at θ_500.
- **Order-averaged effects:** I = ½[(b−a)+(d−c)] and O = ½[(c−a)+(d−b)].
  - θ_150: I 0.06358, O 0.001126.
  - θ_500: I 0.01931, O 0.002847.
  - Interaction X: −0.00698 (θ_150) and +0.00642 (θ_500).
- **Memory share I : max(O, 0):** 0.954 in nats (means over the states), 0.927 in shares (per state 0.983 and 0.872).
- **Fixed-order readings (stated, not resolved):** I at P0 with O at I0 gives 0.947 (nats). I at P1 with O at I1 gives 0.932. Every reading puts the information part above the operator part at both states.
- **The gradient SOAP's memory reads:** cos(m, $g_D$) is 0.049 at θ_150 and 0.075 at θ_500. *(Label, knowledge admin km3, 2026-11-30): extended to six states, with the same values at these two, in F22.*
- **CG and corner c (code audit `$SCRATCH/hn_logs/held/P2/CODE_AUDIT.md`, no code bug):** the relative residual after 250 iterations is 3.41 (θ_150) and 0.77 (θ_500) for corner c, against 0.053 and 0.072 for corner d. m has 8.1% (θ_150) and 2.5% (θ_500) of its norm in the exact symmetry null directions of $G_D$, and the system is badly conditioned. So **corner c is a stand-in, a CG(250) iterate on m, not $-G_D^+m$**; corners a, b and d are unaffected ($g_D$ and d converge with the same operator). **Label (2026-11-29): O at both states rests on corner c, which is not a $G^+$ solve (theory/ESTIMATORS.md E9):** $m$ has components along $G$'s exact null directions (attention q/k and v/o symmetries, LayerNorm scale) that $g_D$ does not, so CG on $m$ does not converge. The fix (project $m$ onto range($G$) before the solve) is required before any F20 rerun or P5 uses O.
- **O at θ_150 (0.001126) is undetermined in sign:** it is smaller than corner c's own uncertainty (c = 0.006499 enters O with weight ½). I moves by at most about 5%. At θ_500, c (0.000622) is small against I and O.
- **Edge binding (P2 after-run, theory admin):** at θ_150, corners b, c and d are on the region's edge ($m$ 0.9965 / 0.9765 / 0.9764), and at θ_500 corner d is ($m$ 0.9857). So O at θ_150 (d − b = −0.0024 at fixed I1) compares which ray reaches lower inside the region estimate, not the operator's value alone, and I at θ_150 is also set by the region estimate. Label: **O and I at θ_150 are edge-bound** [KG3].
- **The memory share holds:** 0.954 as measured; with c at θ_150 anywhere from 0 to 2× its value it is 0.92–0.97.
- **Before corner c or O at θ_150 is cited as an operator effect,** c is redone: m projected onto range($G_D$) (the `project` of `cgchk.py`), MINRES or the best-residual iterate, residuals reported at 64, 250 and 1000 iterations (about 30 s of GPU per state).
- **Series at the corners (θ_500 only):**
  - At SOAP's step (s = 1): $\Phi_1-L_D$ 8.0e-6 and $\Phi_2-L_D$ 9.8e-10.
  - At corner d: $\Phi_1-L_D$ −0.00602 and $\Phi_2-L_D$ −0.00487, against a decrease on D of 0.1663.
- **Order remainder (θ_150, side by side, INCONCLUSIVE 1b, stand-ins, order of magnitude only):** 0.10045 (F18's lowest-$L_D$ start) − 0.08980 (F19's $d_{(1)}$) = 0.01066.
- **Contract delta:** the run pinned P2 rev 5.2; the knowledge admin's delta check of rev 5–5.2 (CHANGES 11–16) found nothing in its items (`active/gates/notes/P2_knowledge.md`).
- **Consistency flag (probable cause in KG2: TF32 on in `a1late_state.py`'s draws, off in the stage-3 path):** at θ_500 the stage-3 code gives $L_D(\theta)$ 2.548147 and SOAP's decrease on D at s = 1 6.56e-4. `a1late_state.py` gives 2.549817 and 6.07e-4 at the same state and D seed. This is the same kind of code-path difference as F13 against F18; it is not explained.

*Interpretation (open, 1 seed, 2 states):* at both states, most of what the step could gain over SOAP's one-step decrease comes from replacing its first moment with the full-data gradient (the information part). Whether replacing SOAP's preconditioner with an order-1 Gauss–Newton solve adds anything is not established here: at θ_150 the operator comparison is edge-bound and read through corner c, a stand-in; at θ_500, with good information, d − b is 0.00606 (X > 0). Both full-data corners reach the region's edge or stay near it. F17's caution applies: one-step gains do not predict end-loss effects.

(Label, knowledge admin km3, 2026-11-30, E12): the corner decreases are point values on F with no SE over F's sequences, and so are I, O and X built from them. Under theory/ESTIMATORS.md E12 (a) and (d), every comparison read from them (I against O, "the information part above the operator part", d − b) is **not decided under E12** until an SE over F exists. The memory share 0.954 is a ratio and a readout only (E12 (a) item 4). O at θ_150 was already undetermined in sign. The numbers are unchanged.

## F21. Cheap estimates of ρ(u) against the order-32 pool-and-batch root test, along SOAP's step and the order-1 GN direction (measured; P1 rev 12.2)

**Labels**
- **Estimate-relative:** every number is a ratio ρ̂_candidate / ρ̂_ref.
- ρ̂_ref is the order-32 root test on 256 held-out sequences plus the step's batch. It is an estimate with no error bound against R at these points (ACCOUNTS (7)). It is never R.
- 1 seed (5); published SOAP at F1c settings (CE 0.025, MSE 0.015), replayed bit-exact to states k ∈ {10, 50, 150, 300, 500}.
- Directions: SOAP's step and the order-1 batch GN line direction −G_B⁺g_B (CG 64, least squares per E9).
- 4 batches per state, so 40 points per loss.
- **Preliminary.**

**Provenance:** `$SCRATCH/hn_logs/bso_P1_rough/`, run via runq on nid003861 under gate=P1.
- Run checks: `REPRO OK` 1.3642; `PROVENANCE UNCHANGED` (5 doc-only commits since start).
- Script md5s:
  - `p1_rough.py` 17d03d05…;
  - `run_p1.sh` 8d2a3376…;
  - `a1s1b_red.py` 974d947d…;
  - `rootR.py` 2b5086e0…;
  - `series.py` 3ee90f93…;
  - `stepgap.py` 8d397113…;
  - `bso.py` 6e264a04….
- Contract: `active/inbox/2026-11-30_P1-cheap-R-rev12.2.md`, md5 294b7e53884f96d1b11de82705ce623c.
- Outputs: `summary.log` f2bdc327…, `summary.json` a85740af….

**Ratios ρ̂_m / ρ̂_ref.** "Out" counts points outside [1/2, 2]; every out was > 2, i.e. the candidate overstated the reference.

| loss, direction | r_lin (excluded) | k12 | k24 | carry | k32 (batch) |
|---|---|---|---|---|---|
| CE, all 40 | median 1.158, max 2.036, out 1 | 2.152, 3.746, out 22 | 1.061, 1.818, out 0 | 1.148, 3.251, out 2 | 1.013, 1.829, out 0 |
| MSE, SOAP's step (20) | 1.142, 2.145, out 2 | 2.153, 5.543, out 11 | 1.048, 4.678, out 1 | 1.575, 22.57, out 7 | 1.00, 4.532, out 1 |
| MSE, GN direction (20) | 1.71, 28.15, out 9 | 5.617, 89.06, out 16 | 5.011, 76.49, out 12 | 3.985, 1120, out 12 | 4.867, 75.84, out 12 |

- **MSE by state (k32):** medians 17.16 (k = 10), 11 (50), 2.827 (150), 1.191 (300), 0.9978 (500). The large ratios are early.
- **Design cost per step** (series_flops, F): r_lin 3.0, k12 30.5, k24 72.0, carry 10.6, k32 106.3.
- **Choice under the contract's rule:** none passes, so k32 stays. Non-finite values: 0.

**Direction split (keep explicit):** along SOAP's step the MSE batch-only k32 ratio is median 1.00 and max 4.53 (1 of 20 points out), in F15's range; along the Gauss–Newton direction it reaches 75.84× (12 of 20 out), at the early states (k = 10, 50, 150).

**Against F15** (pool/batch ρ̂ medians 1.09 / 1.54 / 0.58 / 2.18 along SOAP's step, MSE failure pairs):
- Along SOAP's step, the batch-only k32 here (median 1.00, max 4.53) lies in the range F15 suggests.
- Along the GN direction early in MSE training, the batch-only estimate overstates the pool-and-batch reference by up to 75.84×. No earlier fact measured that.

*Interpretation (open, one seed):* on MSE early in training, a batch-only root test is not a reliable cap estimate along a GN-preconditioned direction, while on CE order 24 or 32 on the batch stays within a factor 2 of the reference at all 40 points.

**Predictions:** scored by the theory admin (SCORED: P1_rough_choice, P1_rough_direction; commit c687ad2).

*Source:* `inbox/merged/2026-11-30_1220_knowledge-admin_P1-rough-fact-draft.md` (merged by knowledge admin k5, 2026-11-30).


## F22. The gradient SOAP's memory reads, at six states: cos(m, g_D) along published SOAP on CE (measured; D3 rev 3.6, d3_onestep; extends F20)

**Labels:** measured; **1 seed (5), 6 states, CE, preliminary, single-problem** (synthetic teacher-sequence bench). $g_D$ is the gradient on the 1024-sequence set D (seed 31001), a stand-in for $\bar g$ (KG1). $m$ is SOAP's bias-corrected first moment at the state (it includes step k's batch).

| k | 105 | 150 | 305 | 500 | 545 | 585 |
|---|---|---|---|---|---|---|
| cos(m, $g_D$) | 0.048 | 0.049 | 0.009 | 0.075 | 0.121 | 0.160 |
| d3.log line | L22 | L29 | L36 | L43 | L48 | L55 |

- **Settings:** published SOAP (`soap.py` md5 d90c23e2…, unmodified), CE, rate 0.025 (F1c's tuned rate), K 600, linear decay; states rebuilt bit-exact against the saved states (d3.log L14–L19) and F1c's trajectory checked at 58 held-out points, max rel 0 (L13); TF32 off (L20).
- **Consistency with F20:** F20 gives 0.049 at θ_150 and 0.075 at θ_500; F22 gives the same values at those two states (L29, L43).
- **Relation to F4 (not a contradiction):** F4 measures the error energy $|m-\bar g|^2/|\hat g-\bar g|^2=0.20$, not the angle. Its own along-$\bar g$ component (−1% to −8% of $|\bar g|$) gives $m\cdot\bar g\approx0.95|\bar g|^2$, so cos(m, $\bar g$) ≈ $|\bar g|/|m|$; a cosine near 0.05 needs only $|m|\approx20|\bar g|$, which fits a small F4 ratio when batch noise dominates the signal. F4 is one state at rate 0.02, step 105, preliminary, with no saved log. The log here does not print $|m|$, $|g_D|$ or $|\hat g|$, so the size of $|m|/|g_D|$ is not measured.
- **Provenance:** log `$SCRATCH/hn_logs/bso_D3/d3_onestep/d3.log` md5 0ab992b2e93e98a08118a19e8d12e148; `res/results.json` 1bc30d3da2d35878ed068a04153a94ce; `provenance.txt` 60e8ca03c7bd127182840c5d2a62a0fa (host login03, A100-PCIE-40GB, git f1d62806, clean scoped tree, check_repro `check_repro_2026-12-01_030804_92676_0Lib_login03.log` REPRO_RESULT 1.3642). Code md5s (d3.log L4–L12): `d3_scale.py` b54f8005…, `bso.py` 6e264a04…, `measerr.py` 4fda6844…, `rootR.py` 9cdfc153…, `series.py` 3ee90f93…, `yardstick_seq.py` 4e4526aa…. Pinned contract `active/inbox/2026-11-30_1810_active-admin_D3-o4-scale-on-soap-rev3.6.md` md5 93809a460ebdbe7c29380364ca64a0b9. RUNS rows d3_repro / d3_states / d3_onestep (L491–L493) and the knowledge read L495.
- **Status:** measured; open (why the cosine is this small is not measured, see below).

*Interpretation (marked; the theory side's reading, not a fact):* tm5's R-H2b diagnosis of D3's η*_B misses (`active/gates/notes/D3_theory.md` L478, md5 244a0449…) reads the small cosine as the reason O4's scale with m in the numerator is 5.7–17.6× the set-D scale: u is SOAP's preconditioned m, so m·u is m's self-projection while $g_D$·u is small. The design-side record is the D3 design fact (`active/inbox/2026-11-30_1920_knowledge-admin-km3_D3-onestep-fact.md`).

*Source:* knowledge admin km3, from the d3_onestep log, 2026-11-30, after tm5's SCORED lines (commit 0b0bae8).


## FL1. The flop convention: matrix products only, in units of F = one forward pass on the batch (computation and ruling; not a measurement)

**Scope and location:** FL1 covers SOAP, Adam, Muon and our OH1 designs; it lives in this file for want of a cross-optimizer facts file (moved here from `knowledge/flops/FACTS.md` by knowledge_admin:km2, 2026-11-30, coordinator term 2, route (a); text unchanged in substance). Written by knowledge_admin:km2, 2026-11-30, at the coordinator's request, so that contracts can cite the flop ruling from `knowledge/`.

**Single-problem** (CHARTER appendix, 2026-11-30, "Do not optimize for one problem"): every number here is for the one bench, `bench/yardstick_seq.py` (md5 4e4526aa…; 2 blocks, D 48, T 32, vocabulary and outputs 256, batch 32 sequences). Other problems in `$SCRATCH/training_data` have their own F.

**Status:** a convention fixed by a ruling, plus computations from the bench code. No number here is measured. Wall time is not a flop count.

**Source of the ruling:** `$SCRATCH/hn_logs/held/knowledge_admin5/FLOP_RULING_2026-11-30.md` (md5 16fd22eb3634f83de8a8dd48b521814e; knowledge admin k5, 2026-11-30; referred by the active admin from P4_active.md:63 and P7_active.md:59), quoted in `active/gates/notes/P7_active.md` line 115 and `active/gates/notes/P4_theory.md` line 252: "**Ruling: the project's one method is matrix products only**".

**Code (md5s at HEAD e8cf118):** `bench/bso.py` 6e264a0425cd…, `bench/oh1.py` 7a18b61a0b67…, `bench/a1late.py` b4d53f1f9131…, `bench/series.py` 3ee90f934c99…, `bench/yardstick_seq.py` 4e4526aa08ce….

**1. The unit F.** `bench/bso.py` lines 53–54:
- F_TOK = NB·(24·D² + 4·T·D) + 2·D·O, the matrix-product flops of one forward pass per token (attention scores and mix included; elementwise operations excluded). At NB 2, D 48, T 32, O 256: F_TOK = 147456.
- F = F_FWD = F_TOK · B · T, one forward pass on the batch of B = 32 sequences of T = 32 tokens: **F = 150994944 ≈ 1.51e8 flops**.

**2. What is counted.** Matrix products only. Elementwise optimizer arithmetic and the held-out evaluation are not counted (`bso.py` line 419, `run_adam` docstring: "matrix products only; elementwise optimizer arithmetic and evaluation not counted"; the same convention as AF4). A forward plus backward on the batch is 3 F.

**3. Per-step cost of the published optimizers in F** (computed from their logged totals and F):
- **SOAP** (F1c, published settings, precondition frequency 10): 3 F per step plus 4 basis rotations per 2-D tensor and the eigenbasis refresh every 10 steps (`bso.py` `run_soap`); F1c's 600-step total 3.753e11 gives **4.14 F per step** (3.753e11 / 600 / 150994944 = 4.1425).
- **Adam** (AF3, AF4): **3 F per step** (`bso.py` line 419). AF4's 3.714e11 is the count at step 820, its last held-out evaluation: 3 × 150994944 × 820 = 3.7145e11.
- **Muon** (MF1–MF3): 5.193e8 flops per step (MF1), **3.44 F per step** (5.193e8 / 150994944 = 3.4392), Newton–Schulz included.

**4. series_flops, the cost of an order-k Taylor pass, is in the same convention.** `bench/oh1.py` lines 165–167 and `bench/a1late.py` lines 177–179:
- series_flops(k) = [(1 + 2k)(1 − ATT) + (k + 1)(k + 2)/2 · ATT] · F, with ATT = NB·4·T·D / F_TOK = 12288 / 147456 = 0.0833 (`oh1.py` line 61), the attention share of a forward pass.
- Why: `series.taylor` does two matrix products per order in each linear layer (1 + 2k), and the Cauchy matrix product for the attention scores and mix ((k + 1)(k + 2)/2) (ruling, citing `series.py` lines 22–30, 106, 109). Elementwise Cauchy products (tanh, softmax, LayerNorm) are excluded, as above.
- Values: series_flops(24) = 72.0 F and series_flops(32) = 106.3 F, as F21's design-cost row (k24 72.0, k32 106.3).
- **Conversion:** series_flops is a count in units of F under the same matrix-products-only rule, so a cost in series_flops converts to flops by × 150994944, and it can be set side by side with the published optimizers' per-step costs above (4.14, 3, 3.44 F). *(This corrects the knowledge admin's scout-facts submission of 2026-11-30 16:06, which said no conversion exists.)*

**5. Our design's per-step cost in this convention (OH1 v4, from its run logs; computed, not measured):** `$SCRATCH/hn_logs/bso_OH1_v4_ce/summary_v4.txt` (md5 8db039df937c…) and `$SCRATCH/hn_logs/bso_OH1_v4_mse/summary_v4.txt` (md5 c356eea40f7d…), "F/step … (series_flops convention)":
- CE: arm 1 (gain ppool) 253.4 F per step, arm 2 (gain const) 248.9; parts of arm 1: train 5.1, rot 2.2, perseq 3.0, jvp 3.0, series_x 106.2, pool 87.5, late 46.4.
- MSE: arm 1 1085.6 F per step, arm 2 1081.1; the pool part is 851.6 (and chk1k 68.1), which is most of the difference from CE.
- These are about 61 (CE) and 262 (MSE) times SOAP's 4.14 F per step.
- *(Label, knowledge admin km3, 2026-11-30): the totals above are **incl. diagnostics**; they are not the design's step cost.* What each part is, from the code that counts it (`bench/oh1.py`, md5 7a18b61a0b670211844dea48c6d59982: the `fparts` dict at L888–890, the per-step cap series at L985–1005, the 1k check at L1124–1128, `pool_check` and the late readout at L1140–1154), with the numbers from the summary lines cited above (CE `summary_v4.txt` L4–L5 and L274–L275; MSE `summary_v4.txt` L4–L5 and L184–L185):
  - **CE (capset batch):** the step is train 5.1 + rot 2.2 + perseq 3.0 + jvp 3.0 + series_x 106.2 = **119.5 F per step design-only** for arm 1 (arm 2: 5.1 + 0.7 + 0.0 + 3.0 + 106.2 = 115.0). Of that, 106.2 is the per-step order-32 root test for the cap (series_x; `rint=1`). Pool 87.5 (the `pool_check` readout every pchk=10 steps on the 256-sequence pool) and late 46.4 (the late-phase readout) are **diagnostics**, 133.9 F per step. This agrees with the active admin's OHCE note (`active/gates/notes/OHCE_active.md` L17).
  - **MSE (capset pool): the CE split does not carry over.** Here the pool part mixes the step and a diagnostic. Every step, the cap is the root test on the 256-sequence pool together with the xsep set (oh1.py L1001–1005, "the cap's point set is the pool plus the xsep set"), so most of pool 851.6 is design cost. The summary does not print the split. From the code: series_flops(32) × 256/32 = 106.3 × 8 = 850.4 F per step for the cap's pool series, leaving about 1.2 F per step for `pool_check`. This is **computed from the code and the logged settings** (npool=256, kR=32, rint=1, pchk=10; `mse_s5_a1.log` L10), not printed by any log. The design-only step is then about 5.1 + 2.2 + 3.0 + 3.0 + 106.2 + 850.4 = **969.9 F per step** (arm 1; arm 2 about 965.4). The diagnostics are late 46.4 + chk1k 68.1 (the 1024-sequence check every 50 steps) + about 1.2 for `pool_check`, about 115.7 F per step. Consistency check: chk1k = 106.3 × 1024/32 ÷ 50 = 68.0 against the logged 68.1.
  - So the cost to carry into a per-flop comparison is the design-only figure: CE about 119.5 F (about 29 times SOAP's 4.14 F) and MSE about 969.9 F (about 234 times). The totals stay as logged.

**6. A counter that is not this convention.** `a1s1b_red.py` `flops()` charges every Taylor row at the quadratic rate (K + 1)(K + 2)/2, an upper bound: at K = 32 it gives 561 forward-equivalents per row against 106.3 by series_flops (ruling: "about 4.9× high"). F18's and F20's logged flop totals use it, so they are upper bounds; no fact quotes them. Mixing the two counters in one per-flop comparison is a FAIL (R-H4, per the ruling).

**Note on a stale citation:** the ruling cites `bso.py` lines 356–357 for series_flops; at HEAD `bso.py` has no series_flops function, and the formula is in `oh1.py` 165–167 and `a1late.py` 177–179.


## Known gaps in the facts (open; each cited by id where it applies)

## KG1. The 1024-sequence set D is used as "the data" and has never been checked as such (open)

F10–F13 and F18–F20 minimise or evaluate on $D$, 1024 fresh sequences (seed 31001), and score on $F$, 2048 (seed 31002); F8's `lbmin` and `soapP_L` use 1024 sequences. Charter §2 lets "a large fixed set stand for the data", but no fact measures how much the decreases change with another draw of D or F. Signs at the 1e-5 level differ between code paths (F13: $L_D$ rises by 1.3e-5 at SOAP's step; F18: it falls by 2.97e-6), so the sampling floor is at least that size. **What would settle it:** the same quantities with 2–3 other draws of D and F (or a per-sequence bootstrap of the saved losses), reported as a spread beside each number. Until then, differences below about 1e-4 nats in F10–F13 and F18–F20 are not read.

(Label, knowledge admin km3, 2026-11-30, E12): theory/ESTIMATORS.md E12 (d) takes this floor as its default. A one-step mean decrease is resolved only if D̄n > 0, D̄n ≥ 2 SE(Dn) and D̄n ≥ a floor; the floor is a contract parameter, by default about 1e-4 nat (citing this gap). Otherwise the outcome is "indeterminate". KG1 itself stays open: the floor is a convention set from code-path sign differences, not a measured spread of another draw of D or F.

## KG2. The F13 path and the F18/F19/F20 path give different losses at the same state and set seeds (open)

At θ_150: $L_D$ 3.041658 / 3.040952, $L_F$ 3.045327 / 3.045070, SOAP's decrease on F 3.616e-4 / 3.2356e-4 (F13 / F18). At θ_500: $L_D(\theta)$ 2.548147 in the stage-3 path against 2.549817 in `a1late_state.py` (F20). The root-test values along $d_{\rm SOAP}$ agree (ρ̂32 to 5 digits, ρ̂24 to 4). **Probable cause (knowledge number audit, code reading; not yet confirmed by a run):** the TF32 matmul flag differs when `ys.draw` samples the sets. `ys.draw` samples each next token from the float32 teacher by `softmax` then `multinomial` (`yardstick_seq.py`), so TF32 against full-FP32 teacher matmuls flips some sampled tokens and the rest of those sequences. TF32 is **on** at the draws in `a1s1a.py` (dccb369; F10–F13) and `a1late_state.py` (c429151; its θ_500 check). It is set **off** before the draws in `a1s1b_red.py` (cfd9594, line 392; F18, F19) and `a1s3_split.py` (c429151; F20). The θ cast, the loss (`sg.loss_on`, float64) and the generator seeds are the same in every path. The root test uses outputs only, not targets, which is why it agrees. *(Knowledge admin knowledge_admin4, 2026-11-29: checked by reading the code and the image, not by a run. The image `nersc/pytorch:26.01.01` reports `torch.backends.cuda.matmul.allow_tf32` True by default, and F20's results.json records `matmul_allow_tf32_in_state_loop: true`, so "on" in the paths that never set it is the image default. In `ys.draw` the first token `x[:, 0]` is uniform from the generator, independent of the teacher, so it is the same in both paths; later tokens can differ. The inputs, and so the outputs, differ too, so the agreement of ρ̂ needs a reason beyond "outputs only": it fits ρ̂ along $d_{\rm SOAP}$ being set by position-0 functions (the A1-T-asym check, `bso_A1Tasym_check/`), but that is not shown.)* **So "seed 31001/31002" does not name a set:** the TF32-on and TF32-off paths evaluate different sets of 1024/2048 teacher sequences. Both are real losses, on different sets. **Label on F13, F18, F19, F20 and every fact citing them:** "D/F drawn under TF32 on (F10–F13, a1late_state) / off (F18–F20); L values from different paths are not comparable, and SOAP's change of $L_D$ at θ_150 (|Δ| ≤ 1.3e-5) has no reliable sign." **To confirm:** one seconds-long GPU call, `ys.draw(1024, Generator(31001))` with `allow_tf32` True and False, counting the differing tokens. Until then, no number from one path is divided by or compared with a number from the other.

## KG3. The root test's error at edge and solver points is not validated (open)

The "2–9%" (orders 24 against 32) is the drift at the seven stage-1a points (F10/F12: SOAP's step, and the `ceiling` and pcg2 starts at 0.999 of the linearised edge; 9.3% at `ceiling`), not a validated bound. *Convention:* 1a states $(\hat\rho_{24}-\hat\rho_{32})/\hat\rho_{24}$; the gaps below are $\hat\rho_{24}/\hat\rho_{32}-1$ (on 1a's convention F18's 12.5% is 11.1%, and 1a's top 9.3% is 10.2% on this one); the conflict holds either way. At edge and solver points the 24→32 gap is: F18 end points 1.1% / 4.5% / 12.5% / 6.0%; F19's $d_{(1)}$ 2.3%; F20's corners 5.0–11.8%. A theory note (`active/audits/check_theory.md` n3, not merged into theory/) expects $\{\hat\rho_{32}>1\}$ to reach a few percent past R at the edge (up to about 3–10% in step size). So a "lowest found in the region" may lie outside R, and is not a guaranteed lower bound on the attainable decrease inside R.
