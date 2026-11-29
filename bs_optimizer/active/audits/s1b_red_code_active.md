# Active admin code audit: reduced stage 1b (R-H8, R-H10 only)

Files: `bench/run_a1s1b_red.sh` (md5 8abd1b213a78552f2fe7ba10ae26214a) and `bench/a1s1b_red.py` (md5 d4249f66158df387d5199c4dd94db4bf). Both md5s were checked on Perlmutter.
Contract: `active/inbox/2026-11-29_0130_main_A1-stage1b-reduced-contract-v2.md`, sections "Cost and compute" and "Provenance", plus the stop condition.
Auditor: active-admin instance, calibrated this session. Read-only; nothing was run. 2026-11-29. Proportionate: a block only for something that would make the run unsafe or its result unusable.

```
VERDICT: PASS (notes only)

R-H10 compute
  - One login node through runq.sh: PASS. The wrapper (lines 41–45) aborts unless the run-lock owner line names this host and this wrapper's pid as runq's child.
  - No Slurm: PASS. There is no sbatch, srun, salloc, subprocess or os.system in either file (grep).
  - REPRO first: PASS. The check_repro log must show 1.3642 and be newer than the HEAD commit (lines 47–51).
  - Hard stop at 2 h with partial results: PASS.
    - The wrapper runs `timeout --signal=TERM --kill-after=120 2h` (line 64).
    - In the program, a soft deadline at YTMAX = 6600 s stops iterating and skips the remaining starts, but still runs the end checks of the current start.
    - SIGTERM raises SystemExit(124), and the `finally` block writes results.json (atomic tmp + replace).
    - results.json is also written after every start and every 20 iterations.
  - Smoke gate ≤ 7200 s: PASS. A full run requires YSMOKE (line 57) and aborts if `"full_run_s"` is missing, NaN/Inf or above 7200 (lines 58–60). The smoke writes the projection before the final dump.

R-H8 cost
  - Projection: PASS (conservative). Solve time × (1024/N) × (200/iterations) assumes 200 iterations per start with no early stop. End checks and setup are scaled by rows. Flops are projected the same way.
  - Flops logged: PASS. Per start (`run.flops`) and in total (`flops_total`): analytic, matrix products only (bso.F_TOK per token: real forward 1, forward+backward 3, complex forward 4, complex backward 12). srcR's own cfwd calls are counted through the module patch. The labelling ("series screens and seeds not counted") is stated in settings.

Stop rules: PASS. The contract's stop condition is implemented in `summary()`: all 4 starts in S by the end count, spread of dec_D ≤ 10%, and a clear pass/fail check → "STOP CONDITION MET"; otherwise "INCONCLUSIVE: to the owner with the numbers". Neither outcome triggers further work. Per start, the run stops at the earliest of: 200 iterations, the soft deadline, 3 reverts in a row, a stall, or the interior gradient test.
```

## Notes (none blocks)
1. **Flops are undercounted, and the label says so.** Per contract v3 §9, the order-16 series (about 5.8e11) is the largest part of one m(d) evaluation (about 9e11). Leaving it out undercounts the flops by about 2×. Either count the series too (orders × rows, as in the contract) or report the figure as "matrix products of the passes only" next to the contract's 5e14–1.5e15.
2. **The end-point count can run long.** `circle_count` on |τ| = 1 uses `maxM = 16384`. Rows that fail acceptance are redone at doubling sizes, so one end count could take tens of minutes at N = 1024. The smoke sees fewer doublings at N = 64, so the projection may not show this. The 2 h timeout bounds it. A cap of maxM 4096, or a deadline check before the count, would protect the last start's end checks.
3. **A timeout leaves no verdict.** On a timeout, `summary()` is not reached, so the partial results.json has the per-start ends but no `result` verdict. Call `summary()` (guarded) in the `finally` block, so a partial run still carries "INCONCLUSIVE" with its numbers.
4. **The stall rule is far tighter than the decision needs** (1e-7 nats per 10 iterations, against about 0.026 nats for 10% of the predicted 0.26). It costs only iterations already inside the gated budget. A rule near 1e-4 nats per 10 iterations would match "stop when it is enough".
5. **The smoke gate accepts any smoke run.** It does not check the smoke's code md5s or `complete: true`. A smoke run from another commit could gate the run. Compare the smoke's `imports_end` md5s with the current files.
6. **Two caps are absent.** There is no GPU memory or disk cap in the code or in contract v2. Expected use is small (parameter-sized tensors, overwritten every 20 iterations), so this is not blocking. Logging `torch.cuda.max_memory_allocated()` per start would cost nothing.
7. **SIGTERM delivery is assumed.** The partial-results path relies on shifter passing SIGTERM to python. Shifter execs the command, so this should hold, but the smoke does not test it. `--kill-after=120` bounds the failure case.
