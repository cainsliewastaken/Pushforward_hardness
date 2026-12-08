# Adam: what has been computed

**Single-problem** (CHARTER appendix, 2026-11-30, "Do not optimize for one problem"): every fact in this file is for one problem, the synthetic teacher-sequence bench `bench/yardstick_seq.py` (CE and MSE are two losses on it), and is labelled single-problem; the other problems in `$SCRATCH/training_data` are not measured here. Flops: see fact FL1 in `knowledge/soap/FACTS.md` [FL1].

**Optimizer.** `torch.optim.Adam`, betas (0.9, 0.999), eps 1e-8, rate 0.003 with linear decay. **The rate is untuned** (AF1 and AF2 only; AF3 tunes it: CE 0.02, MSE 0.01 at 600 steps).

**Bench:** as in `knowledge/soap/FACTS.md`. Seed 5, one run per loss, so preliminary.

**Script:** `bench_dev/diag.py` **before** its audit fixes. The pre-fix file was not kept; the current `bench/diag.py` is the fixed version.

**Logs:** `$SCRATCH/hn_logs/bso_diag/ce-adam-0.003.log` and `mse-adam-0.003.log`.

"Line optimum" / `s_line` (`s_best` in the logs) is the best multiple of Adam's own step on fresh data. It is a stand-in, not the best step.

## AF1. Edge of the estimated R and line optimum (measured)

| Quantity | CE | MSE |
|---|---|---|
| `edge_lin` (linearised source rate of the actual step) | 0.33 at step 5, falling to 0.03 at step 505 | past the estimated edge early: 1.88 at step 25, 1.56 at step 65; 0.04 by step 505 |
| `s_line` | 0.75–8 (8 is the grid top at steps 25, 45, 565, 585) | 0.22–5.9 |
| `frac` (Adam's decrease ÷ decrease at `s_line`) | 0.17–1.00 | −32.6 to 1.49 (one value nan) |

*Interpretation (open):* on CE, Adam's step is often short of its line optimum at this rate. On MSE it is not consistently short: `s_line` is below 1 at steps 25, 65, 145, 225, 285, 325, 345, 365, 385, 425 and 565 (*corrected 2026-11-29 from `mse-adam-0.003.log`, md5 19f25791…: the list omitted 225, 325, 385, 425 and 565*).

(Label, knowledge admin km3, 2026-11-30, E12): `frac` is a ratio of one-step decreases on fresh data, one draw per state, with no SE. Under theory/ESTIMATORS.md E12 (a) item 4 it is a **readout only**, never a decision term. The numbers are unchanged.

## AF2. Measured gain (pooled per tensor; prior = Adam's first moment; from step 105 on)

- **CE:** 0.038–0.241.
- **MSE:** 0.016–0.741.

Compare Adam's $1-\beta_1=0.1$.

 *(Label, knowledge admin k5, 2026-11-29, RULINGS L23/L189):* this is the pooled weight-basis estimator $1-\sum\varsigma^2/\sum\nu^2$ (ESTIMATORS E4), a stand-in; it is **not** BEST_STEP Theorem 12's per-kernel-mode $\chi_k$, whose per-mode form is proved for squared error only (BEST_STEP §8, line 189), so on CE it has no theory counterpart.

## AF3. Published Adam, rate swept at 3 seeds, 600 steps (measured; A3 stage 1)

**Optimizer:** `torch.optim.Adam` from the Shifter image (torch 2.10.0a0+a36e1d39eb.nv26.01, `torch/optim/adam.py` md5 8216551e…), unmodified: betas (0.9, 0.999), eps 1e-8, weight decay 0, linear decay to 0 over K steps. Harness `bench/bso.py` `run_adam` (same start, `make_pool` batches, held-out set and end ÷ floor as F1c). **Labels:** 3 seeds (5, 6, 7), one bench, one size; CE tuned rate located; **MSE preliminary** (the tuned rate is within one standard error of its lower neighbour, and the spread is large, as for SOAP in F1c).

**Provenance.**
- `$SCRATCH/hn_logs/bso_A3_sweep_r2/` (CE 0.001–0.02, MSE 0.0005–0.03): host login31, A100-PCIE-40GB; commit ac220ff, clean tree at start and end; `REPRO OK` (1.3642, `check_repro_2026-11-29_105932_login31.log`); `PROVENANCE UNCHANGED`; `ALLDONE`; `summary.txt` md5 33a06b12….
- `$SCRATCH/hn_logs/bso_A3_ext1/` (CE 0.03, 0.04; MSE grid rerun): commit 4df44ae, clean, `REPRO OK` (`check_repro_2026-11-29_110957_login31.log`), `PROVENANCE UNCHANGED`, `ALLDONE`; `summary.txt` 4ef78d66…. Its MSE rows equal sweep_r2's at 4 decimals (a reproduction across commits).
- md5s in both: `sweepA3.sh` 92f808d8… (the contract v2 listed 9679e092…; the committed fix ac220ff is the file run), `a3_summary.py` be8bda8b…, `bso.py` 567a977a…, `series.py` 3ee90f93…, `yardstick_seq.py` 4e4526aa…; F1c's six jsons and `summary.txt` pinned (`reference pinned: all 7 files match`).
- Derived numbers from `a3_summary.py`, except the CE comparison across the two directories (0.03 against 0.02), which no script printed: computed by the knowledge admin from the two tables (marked †).

**CE** (end ÷ floor; floors 1.8415, 1.7430, 1.8213):

| Rate | seed 5 | seed 6 | seed 7 | mean |
|---|---|---|---|---|
| 0.001 | 2.0490 | 1.9322 | 2.0201 | 2.0004 |
| 0.002 | 1.8047 | 1.7091 | 1.7756 | 1.7631 |
| 0.003 | 1.6857 | 1.6054 | 1.6632 | 1.6514 |
| 0.005 | 1.5692 | 1.5061 | 1.5520 | 1.5424 |
| 0.007 | 1.5105 | 1.4542 | 1.4942 | 1.4863 |
| 0.01 | 1.4578 | 1.4121 | 1.4462 | 1.4387 |
| 0.015 | 1.4150 | 1.3727 | 1.4018 | 1.3965 |
| **0.02** | 1.3932 | 1.3519 | 1.3793 | **1.3748** |
| 0.03 | 1.4083 | 1.3743 | 1.3882 | 1.3903 |
| 0.04 | 1.5193 | 1.4908 | 1.5122 | 1.5074 |

- **Tuned CE rate 0.02**, inside the range. Paired, minus 0.02: 0.015 +0.0217 (se 0.0005, 3/3 seeds); 0.03 +0.0155† (se 0.0039†, 3/3 seeds: +0.0151, +0.0224, +0.0089).

**MSE** (floor 1.28):

| Rate | seed 5 | seed 6 | seed 7 | mean |
|---|---|---|---|---|
| 0.0005 | 96.0850 | 92.1550 | 91.8170 | 93.3523 |
| 0.001 | 74.1320 | 69.3668 | 69.7752 | 71.0913 |
| 0.002 | 41.0552 | 37.6659 | 39.0636 | 39.2616 |
| 0.003 | 29.9212 | 26.2254 | 27.4553 | 27.8673 |
| 0.005 | 21.1992 | 18.4869 | 20.0171 | 19.9011 |
| 0.007 | 18.0162 | 16.0486 | 16.7002 | 16.9217 |
| **0.01** | 20.6194 | 13.9854 | 14.2777 | **16.2942** |
| 0.015 | 33.3656 | 53.0756 | 12.0156 | 32.8189 |
| 0.02 | 39.4962 | 14.1603 | 10.7472 | 21.4679 |
| 0.03 | 57.6134 | 64.1954 | 59.6369 | 60.4819 |

- **Tuned MSE rate 0.01, preliminary.** Paired, minus 0.01: 0.007 +0.6275 (se 1.6187, 2/3 seeds); 0.015 +16.5248 (se 12.0860, 2/3); 0.02 +5.1737 (se 6.9346, 2/3).
- Not monotone in the rate above 0.01 at single seeds (seed 6: 53.0756 at 0.015, 14.1603 at 0.02; seed 7: 12.0156 at 0.015, 10.7472 at 0.02).

**Side by side with published SOAP per step** (both 600 steps; SOAP F1c; flops differ: Adam 2.718e11, SOAP 3.753e11): CE Adam 0.02 1.3748, SOAP 0.025 1.3419, Adam minus SOAP +0.0329 (se 0.0013, 0/3 seeds with Adam lower); MSE Adam 0.01 16.2942, SOAP 0.015 10.8754, +5.4188 (se 1.4955, 0/3).

**Predictions** (A3 contract, theory admin P1/P2): P1 CE rate 0.005–0.01 — missed (0.02); mean 1.36–1.42 — met (1.3748). P2 MSE rate 0.003–0.01 — met (0.01); mean 11–16 — missed (16.2942). Recorded for the theory admin (R-H2b), not judged here. *(Label, knowledge admin k5, 2026-11-29, RULINGS L191):* BEST_STEP gives no statement about the end loss (§8, line 191), so these end-loss predictions are predictions from facts and judgement, not theory results; "met"/"missed" scores them as such.

*Interpretation (open):* Adam's MSE runs show the same kind of non-monotone, seed-dependent rise above the tuned rate that F1c and F14 show for SOAP; whether it has the same cause is not known (task A2 covers SOAP only).

## AF4. Published Adam against published SOAP at equal training flops (measured; A3 stage 1, eqflop)

**Scope (stated by the contract):** this bench, one size; Adam $K_A=828$ steps (with its own linear decay over 828) against SOAP's 600 steps (F1c, not rerun); Adam's published defaults, SOAP at the project's fixed betas (0.9, 0.95); flop convention: matrix products only, both optimizers' elementwise work excluded, SOAP's rotations and eigenbasis refreshes included (Adam 3.714e11, SOAP 3.753e11, ratio 0.9897); memory reported, not judged (Adam 2P; SOAP 2P plus its per-matrix factors). **Labels:** 3 seeds; CE as F1c; **MSE preliminary**.

**Provenance** (`$SCRATCH/hn_logs/bso_A3_eqflop_r2/`): host nid200345, A100-SXM4-80GB; commit cfd9594, clean tree at start and end; `REPRO OK` (1.3642, `check_repro_2026-11-29_113004_nid200345.log`); `PROVENANCE UNCHANGED`; `ALLDONE`. md5s as AF3 (`sweepA3.sh` 92f808d8…, `a3_summary.py` be8bda8b…, `bso.py` 567a977a…, `series.py`, `yardstick_seq.py`, `adam.py` 8216551e…, F1c pins all matching). `summary.txt` 153acdb620fa3e9bdf5d304ba0394391; jsons `ce_s{5,6,7}` 4a7ad1f3…, a4bafeaa…, 3019cea3…; `mse_s{5,6,7}` 94997453…, bcd149e2…, 52a9d45e….

| Loss | Adam rate | Adam seeds 5 / 6 / 7 | Adam mean | SOAP (F1c) rate, mean | Adam minus SOAP (se) | seeds with Adam lower |
|---|---|---|---|---|---|---|
| CE | 0.015 | 1.3593 / 1.3201 / 1.3442 | 1.3412 | | | |
| CE | **0.02** | 1.3396 / 1.3026 / 1.3252 | **1.3225** | 0.025, 1.3419 | **−0.0194 (0.0028)** | 3/3 |
| CE | 0.03 | 1.3715 / 1.3421 / 1.3473 | 1.3537 | | | |
| MSE | 0.007 | 14.3306 / 12.6868 / 12.8874 | 13.3016 | | | |
| MSE | **0.01** | 13.3604 / 11.1395 / 11.2451 | **11.9150** | 0.015, 10.8754 | **+1.0396 (0.4762)** | 0/3 |
| MSE | 0.015 | 16.0930 / 14.2524 / 12.3295 | 14.2250 | | | |

- Best Adam rate at $K_A$ is inside the three-rate range on both losses (CE: 0.015 +0.0187, se 0.0007; 0.03 +0.0312, se 0.0050; MSE: 0.007 +1.3866, se 0.2100; 0.015 +2.3100, se 0.6225; all 3/3 seeds).
- **Predictions** (A3 P3: CE SOAP lower by 0.01–0.05 at 2 SE; MSE undecided): CE missed (Adam lower by 0.0194, 3/3 seeds); MSE missed (SOAP lower by 1.0396, about 2.2 se, 0/3). For the theory admin (R-H2b). *(Label, knowledge admin k5, 2026-11-29, RULINGS L191):* BEST_STEP gives no statement about the end loss (§8, line 191), so these end-loss predictions are predictions from facts and judgement, not theory results; "met"/"missed" scores them as such.

*Interpretation (open):* none yet. The difference on each loss, and why its sign differs between CE and MSE, is unexplained (see SUMMARY: needs an active task).
