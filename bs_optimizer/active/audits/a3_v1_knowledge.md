# Knowledge-admin audit: A3 contract v1 (tune published Adam; line optima at tuned rates)

Auditor role: knowledge admin. I did not write the contract. Read-only; no programs run. HEAD c1fcdce.

Item: `active/inbox/2026-11-29_worker_A3-contract-v1.md`, md5 12f81ad0a159b9a6b9e4386f5c916a2a (checked, matches; untracked).

Checked against:
- `knowledge/adam/FACTS.md` (AF1, AF2) and `knowledge/soap/FACTS.md` (F1c, F3);
- `closed/SUMMARY.md`;
- `bench/bso.py` (flop counting) and `bench/diag.py` (grid cap);
- the AF1 log.

VERDICT: **PASS** on my items. Notes only.

## R-H0b (already measured?): PASS

- **AF1 labels: correct.** "One seed, untuned rate 0.003, no end loss" matches AF1's header ("The rate is untuned", seed 5, one run per loss) and its log, which has no held-out loss. No tuned Adam rate or end loss exists, so stage 1 is not a repeat.
- **F3 labels: correct.** It was measured at CE 0.02 and MSE 0.01, seed 5. The tuned rates are CE 0.025 and MSE 0.015 [F1c] (F1c's MSE rate is labelled preliminary; the contract says so in Lookups).
- **The cap claim is correct.**
  - `diag.py` l.113: `top = min(8.0, 0.999 / e_lin)`, so the grid is capped by the linearised estimate, with a top of 8.
  - `closed/SUMMARY.md` l.23 rules out the linearised estimate as a cap. The contract cites no line number, which is fine.
  - AF1's pinned grid tops at steps 25 and 45 match the log (`s_best 8`).
- **The three label changes** (1 → 3 seeds, untuned → tuned, linearised cap → no cap plus $1/m(d)$) are stated, each with why it can change `s_line`. This is a valid re-measurement under R-H0b. F3 and AF1 are kept, not superseded.
- **The worker's reading of the AF1 log** (l.73) is marked "unaudited". The first line I checked agrees (k=5: `s_best` 3.02). It is background for the theory admin, not a fact, so it must not enter `knowledge/` unless it is checked line by line.

## R-H11 (labels): PASS, one scope note

- 3 seeds in every stage. F1c's MSE values are cited as preliminary. F3 and AF1 are cited as preliminary, one seed, untuned.
- **Note.** AF4 (the equal-flop comparison) must carry its scope: this bench, one size, 600 SOAP steps against $K_A$ Adam steps, published defaults. Its MSE half inherits F1c's "preliminary". "Adam beats SOAP" stated without that scope would overstate it (R-S2).

## R-H12 (provenance): PASS

- Stage 1 provenance is "as sweep0b", plus `torch.__version__` and the md5 of `torch/optim/adam.py` in the image. It also has `REPRO OK`, a clean tree, START = END and completion counts.
- Determinism smoke: the same Adam arm is run twice to 4 decimals.
- Stage 2a has a reproduction check against the stage 1 or F1c json values. The data for $F$ come from seed 999+SEED, as `diag.py`.
- **Note.** The SOAP side of AF4 is F1c, not rerun. Pin F1c's `summary.txt` (75102623…) and the per-seed jsons in `bso_A1_sweep0b/` by md5 in the A3 summary script, so AF4 cites the exact files it compares with.

## Flop-counting parity with F1c: PASS

- **SOAP** (`bso.py` `run_soap`, l.400–402) counts $3F_{\rm FWD}$ per step, plus 4 rotations per matrix, plus the eigenbasis refresh every `pf` steps ($10\times$ at the first, $4\times$ later, times $(n^3+m^3)$). That gives 3.75e11 for 600 steps (the `check_repro` ARM line; C6).
- **Adam** under the same convention (matrix products only; elementwise optimizer arithmetic and evaluation not counted, for both) is $3F_{\rm FWD}$ per step: $3\times150\,994\,944\times600 = 2.72\text{e}11$. The figures check:
  - $K_A = \lfloor 3.75\text{e}11/(3F_{\rm FWD})\rfloor = 827$;
  - 3.75e11 − 2.72e11 = 1.03e11 is SOAP's rotations and refreshes.
- One method is used for all arms (R-H4). AF4 should state the convention, including that SOAP's elementwise work and Adam's are both excluded.

## Fact ids (my assignment at merge)

- AF3 (Adam sweep) and AF4 (equal flops) are confirmed.
- Stage 2a gives two facts: **AF5** (Adam's line optima) and the **next free F id** for SOAP's.
- F14 is not promised: the stage 1b reduced fact may take it first. Ids are assigned in merge order.
