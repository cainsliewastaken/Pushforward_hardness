# A1 stage 0b: contract v3 (submitted to `active/inbox/`, 2026-11-28; v2 applies the fixes of the calibration audits)

## Restatement

- **Goal** (charter §1): an optimizer better than SOAP on accuracy per flop, reached by understanding why SOAP works against the best step.
- **Reference** (charter §2): the best step, the lowest loss of the summed series inside R (BEST_STEP §4, Theorem 5). On the bench it is the full-data best step $d^*$.
- **Stage** (charter §3): this is the stage-1 prerequisite (a tuned published baseline). It repairs the traceability of knowledge F1/F1b.

## What and why

Knowledge F1b has a permanent provenance gap: no md5 of the launcher, and `series.py` not recorded at run time. Three MSE values of the earlier one-seed sweep were never rerun and have no log: rates 0.003, 0.1 and 0.3. Rubric R-H12 requires every fact being entered to have its log and the md5 of every script it depends on. The tuned rate, which stage 1 depends on, should rest on a fully traceable record.

## The run

- Published SOAP, unmodified (`$SCRATCH/swin_long24/code/optimizer/bench/third_party/soap/soap.py`, md5 d90c23e2…), through `bench/bso.py` `opt=soap`:
  - betas (0.9, 0.95), weight decay 0, precondition frequency 10, linear decay;
  - 600 steps; seeds 5, 6, 7.
- **Rates:**
  - CE: 0.01, 0.015, 0.02, 0.025, 0.03, 0.04.
  - MSE: 0.003, 0.005, 0.01, 0.015, 0.02, 0.025, 0.03, 0.04, 0.05, 0.1, 0.3.
  - That is 51 runs.
- **Code:** `bench/sweep0b.sh` (a new file; `sweep0.sh` is not edited) and the analysis script `bench/sweep_summary.py`.
  - Before the first run, `provenance.txt` records the md5s of `sweep0b.sh`, `sweep_summary.py`, `bso.py`, `series.py`, `yardstick_seq.py` and `soap.py`. That is the full local import closure: `bso.py` imports `yardstick_seq` and `series`; `run_soap` imports `soap.py`; the rest is the Shifter image `nersc/pytorch:26.01.01`.
  - It also records the host, the git commit, and `git status --porcelain bs_optimizer`. The run aborts unless that status is empty. The same block is recorded again after `sweep_summary.py` has run, and the run fails (exit 4) unless both blocks are identical. So the commit is the code behind every number, and F1c cites both blocks.
  - The completion check computes the arm counts from the rate lists.
  - Every derived number (means, paired differences, standard errors, seed counts, reproduction matches) comes from `sweep_summary.py`, whose output is saved as `summary.txt`.
  - A non-finite end counts as worse than every finite value, and a mean with a non-finite seed is infinite.
- **Compute:**
  - `bench/check_repro.sh` runs first, as its own locked run, and must print `REPRO OK`;
  - then the sweep runs on one login node, through `bench/runq.sh` (label `A1_sweep0b`), not nested inside the check;
  - a smoke test of the exact command with $K=20$, one arm;
  - no Slurm.
- **Cost:** 51 runs × 3.75e11 flops (the run_soap count) ≈ 1.9e13 flops, about 20 minutes of wall time on an idle login-node GPU.

## Objects, orders, repeats

- **Objects compared:** published SOAP against itself across rates and seeds. No reference or stand-in is involved.
- **Series orders:** none.
- **Repeat check:** it repeats A1 stage 0 (F1b). What differs: full provenance, and the three MSE rates never rerun. Why that can change the answer: a value that does not reproduce exposes a nondeterminism or code change that F1b cannot rule out, and the three rates complete the record.

## Predictions

These are the worker's; the theory auditor adds its own.
- Every one of the 42 repeated values matches the F1b json files (`$SCRATCH/hn_logs/bso_A1_sweep0/*.json`) at 4 decimals, as checked by `sweep_summary.py`. Seed 5 at the 3 extra rates matches F1's session-only figures (18.46, 61.3 and 92.8) to their printed precision. Those three have no json; a mismatch there is reported, but it does not stop the work, because the earlier figures are untraceable.
- At seeds 6 and 7, the extra MSE rates are all above 10.88 (the 0.015 mean). So the tuned rates stay CE 0.025 and MSE 0.015.

## Done means

- All 51 values are logged, with the provenance above.
- A new fact **F1c** is submitted to `knowledge/inbox/`, citing only this run. It supersedes F1b, and the F1 cells it reruns: every CE and MSE cell at seed 5 in its rate lists. Those cells are marked "superseded by F1c", never deleted. F1's CE cells at 0.003, 0.05, 0.06 and 0.1 are not rerun; they keep their own logs and are not superseded. F1c states that the seed-5 comparison with F1's figures 18.46, 61.3 and 92.8 is made by hand, since those figures have no json.
- If any repeated value differs, the work stops and the difference is explained.

## Decision rule

The tuned rate is the best mean, compared with differences paired by seed, as in stage 0. If it changes, stage 1 waits for the owner.
