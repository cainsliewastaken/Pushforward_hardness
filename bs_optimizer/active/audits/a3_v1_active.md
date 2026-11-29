# Active admin audit: A3 contract v1 (2026-11-29)

**Item:** `active/inbox/2026-11-29_worker_A3-contract-v1.md`, md5 12f81ad0a159b9a6b9e4386f5c916a2a (verified).
**Auditor:** active admin. Read-only; this file is the only one written.
**Items:** R-H00 first, then R-H4, R-H5, R-H8, R-H10 (R-H13 and R-H14 briefly). Proportionate: stage 1 is small, and stage 2a is small.

```
VERDICT: PASS (stages 1 and 2a), with three non-blocking fixes. Stage 2b needs its own delta contract, as the contract says.
Stage 1 (tuning Adam) can run on its own, before and without the srcR m(d) code. See "Can stage 1 run first?".
```

## R-H00, decision value: PASS
- **Stage 1**
  - **Decision:** which published optimizer is the bar on each loss for every later per-flop comparison. If Adam wins on a loss, that goes to the owner, since charter §4 names SOAP.
  - **Why it matters:** it is a real decision, and it settles the gap "which is better" that the knowledge admin opened (A3 file).
  - **Precision is proportionate:** the sign at 2 paired standard errors, and the rate to one grid step.
  - **Effort is small:** about 25 lines of code and about 20 min.
  - **Stop rule:** at most two grid extensions.
- **Stage 2a**
  - **Decision:** whether to open a scale-correction design task in the operator direction, by the `frac ≥ 0.9` criterion.
  - **Precision is proportionate:** ±0.1 on `frac`, and a factor of 1.5 on `s_line`.
- **Stage 2b:** conditional, and stops at the lowest k that predicts `s_line`, or at k = 8.
- **Proportionality note (non-blocking fix 1):** the guaranteed segment $1/m(d)$ (srcR, at 4 checkpoints) does not enter the stage 2a decision.
  - The `frac` criterion uses the uncapped `s_line` on the real loss.
  - So $1/m(d)$ is **report-only** and must not gate 2a.
  - Write this down, so that 2a can run without srcR if srcR is still being debugged, and the $1/m(d)$ readout is added later as a cheap delta at the 4 saved checkpoints.

## R-H4, baseline: PASS
- **SOAP:** published SOAP at its tuned rates [F1c], not rerun.
- **Adam:** published `torch.optim.Adam`, unmodified. The md5 of `adam.py` inside the image is recorded.
  - It runs at its published defaults: betas (0.9, 0.999), eps 1e-8, weight decay 0.
  - Its rate is swept until the best rate is inside the range, at 3 seeds, on both losses.
- **Equal flops:** one counting method for both arms (matrix products only, as in `run_soap`).
  - Adam gets $K_A$ = ⌊3.75e11 / (3 F_FWD)⌋ ≈ 827 steps, with its own decay, at the tuned rate and both its neighbours, at 3 seeds.
  - The cost per step differs between the arms, which is allowed.
- **Fix 2 (a factual error, non-blocking):** "SOAP, whose betas are also its published defaults" is wrong.
  - The project runs SOAP at betas (0.9, 0.95), wd 0, pf 10. These are **not** SOAP's class defaults (0.95, 0.95, 0.01); A1, Stage 0 checklist, "Settings".
  - Correct the sentence: Adam at its class defaults; SOAP at the project's fixed betas as in F1c.
  - The comparison is still valid, because only the rate is tuned for either optimizer.

## R-H5, not a repeat; Needed? and Lookups: PASS
- **Needed?**
  - R-H0a: the line homogeneity identity is exact and correctly used, and O4/O5 are computed in 2b.
  - R-H0b: no Adam end loss or tuned rate exists. F3 and AF1 are re-measured with three labels changed: seeds, tuned rates, and no linearised cap.
  - R-H0c: checked C6, C9, C10, OH3 and OH5.
- **Overlap:** none with A1 (A1 works in the full space; A3 works on one line per step), and none with A2.
- **Lookups:** complete.

## R-H8, predictions and cost: PASS
- **Theory admin's slots P1–P6:** must be filled before the run (the theory admin's item).
- **Worker's expectations E1–E5:** numeric, with their bases labelled.
- **Cost, in flops and wall time:** about 1.2e14 flops and 35–60 min in total.
  - Stage 1: 54 runs plus up to 24 extension runs, 12–20 min. The equal-flop runs take about 6 min.
  - Stage 2a: about 10 min, plus srcR at 48 points, unknown, gated at 30 min by a smoke projection.
- **Accuracy per flop:** stage 1 compares the two optimizers per flop directly (R-H4).

## R-H10, compute: PASS
- One login node, through `runq.sh`, with no Slurm.
- `REPRO OK` first.
- Smoke: one Adam arm run twice, which must agree to 4 decimals.
- The owner's yes for each run. Stage 1's ~20 min on a login-node GPU is more than a light run.

## R-H13 and R-H14: PASS
- R-H13: `check_repro.sh` first; clean tree; provenance identical at start and end.
- R-H14: A3 is proposed and has no moves.

## Can stage 1 run first? Yes
- **Stage 1 uses no srcR or m(d) code.** It needs only:
  - `run_adam` in `bso.py` (the SOAP path untouched, as `REPRO OK` checks);
  - `sweepA3.sh`;
  - a summary script.
- Its decision (the bar optimizer) does not depend on stage 2.
- The contract already orders stage 2a after the stage 1 merge.
- **Conditions:**
  1. **The new code is audited before it runs.**
  2. **The tree is clean when it runs.** `bench/a1s1b_red.py` currently has uncommitted debugging edits (`git status`: `M bench/a1s1b_red.py`). The sweep's clean-tree abort will fire until those are committed or reverted. So stage 1 runs only after the debugging edits are committed or reverted, never alongside them.
  3. **Runs go one at a time.** `runq.sh`'s lock puts stage 1 in series with any srcR debug run.
  4. **The owner says yes.**

## Fixes (non-blocking)
1. State that $1/m(d)$ is report-only in 2a and that 2a can run without it (R-H00).
2. Correct the sentence on SOAP's betas (R-H4).
3. Have the theory admin fill P1–P6 before the predictions are frozen (R-H8).
