# BGKSTEP — code role note

## Review of held/BGKSTEP/code_r01/ (MD5SUMS 348d0d1f11d3a1774cc6db4a10b436a7; code expert dispatcher fork, job 20261214-024029_BGKSTEP_code_review_7c3e, HEAD 8d3b3c3)
Contract: bs_optimizer/active/inbox/2026-12-01_1320_active-admin-am4_BGKSTEP-rev2.md md5 55ef2ec739538258f8c085840047cfff (the file holds rev 5). Files: bgk_run.py ddb3dd58, bgk_read.py 6f4b9d64, signfit.py d56f681f, run_bgk.sh 35bdfbb3. Pins on disk match: oh1.py, bestgain_grid.py, bso.py, yardstick_seq.py, series.py, rootR.py, and the six BESTGAIN state and grid files of the readout check.

### R-H1 (objects and arithmetic): no defect found
- Arms: A1/A2 take the logged ARM dicts (md5-pinned); A3 forces the gain through ppool_gain (bgk_run.py L282-L287), g = 1 at the first Kalman step, g† chosen on xsep only (L355-L363) at the design's scale and two-sided cap; A4 fits on the step's xsep, caps the combined direction and replaces the applied step before apply (L393-L421), so the transport follows it; cond > 1e8 falls back and is counted.
- The hooks' copies of m-, nu, lambda^ follow oh1.py direction() (L313-L339); SCALE CHECK compares u, lambda^, eta*, rho^_32 and eta with oh1's at every step of every arm.
- signfit.py: r and H are the order-1 model of the loss for MSE and CE; the free, same-sign and family fits are the minima on their sets when cond(H) <= 1e8.
- bgk_read.py: U CHECK; fits and g† on xsep only; scoring on F; alpha = g_F.G~+m- with its per-sequence SE; e12_crossed with no floor; 2 SE and, on MSE, 3.18 SE counts; selgap = F change minus xsep change. The readout check's json keys ("i"/"info"/"0.100000", "ghat", "1.000000"; es, r32, J as a loss change) and state keys exist in the pinned files. The check itself has not run (GPU only).
- Code items (a)-(j): present. Every PREDICT key of BGKSTEP_theory.md is printed in the form "<key> = <value>".
- Wrapper: refusals precede writes; pass markers, the smoke-md5 check, the manifest chain and the mse_a4 condition match the contract. The interface matches the task record's run specs.

### Must: the MSE trajectory labels cannot finish inside their limits (R-H10)
- bgk_run.py L383 adds one design cell (a second kR = 32 series on pool + xsep) at every step of every arm; L357-L361 adds nine more per step in A3. The contract's cost row counts no SCALE CHECK cell and takes a selection cell as 0.4 of a grid cell [its own assumption]. On flops a selection cell is a whole grid cell: the series is 99% of it (held/BGKSTEP/check_r02/mse_a4.log and check_r01/mse_read.log), and one hook cell costs as much as oh1's whole step (check_r01/mse_a12.log: A1 hooks 2.908e11 for 2 cells, oh1's run 2.935e11 for 2 radius steps).
- Measured: oh1 MSE 5.0 s/step (bestgain_replay_mse.log, 300 steps in 1497 s); a grid cell <= 3.9 s (bestgain_grid_mse, about 330 cells in 1291 s).
- At 3.7 s per cell (estimate from those logs, no new GPU run): mse_a12 = 200 x 8.7 s = 29 min against 17 stated, killed by run_task.py at 25.5 min; mse_a3 = 100 x 42 s = 70 min against 31 stated, above the 46.5-min limit and run_bgk.sh L137's 55 min. At 2.5 s per cell mse_a3 is still 50 min. mse_a12 is the first GPU label, so the plan stops there and leaves a non-empty folder that the wrapper refuses to reuse.
- The other MSE labels fit, by the same estimate: read_a2 about 32 min (limit 40.5), read_a1/a3 about 30 (37.5), mse_a4 about 21 (22.5). CE labels not measured on the GPU.
- Fix (the minutes and the split are contract fields, so the active role revises with the code round): state about 30 min or more for mse_a12; split mse_a3 (70 min is past the contract's 55-min split line), which needs resume support in bgk_run.py, or raise its limit with the owner's yes for a run over 1 h. Dropping the duplicate cell of g† in A3 (cells[gd] is the same cell as L383's) saves about a tenth and does not by itself solve it.

### Non-blocking
1. The CE checks of check_r01 ran an earlier bgk_run.py (a7d72979); the MSE cross-arm path of mse_a3 was not exercised (check_r02/mse_a34 stopped on a check-harness cadence mismatch, KeyError 2, not reachable through run_bgk.sh). The planned bgkstep_smoke runs both with the installed bytes.
2. The smoke prints wall time per arm, not per cell, and no GPU peak memory (contract §Cost); a CPU smoke cannot give the latter.
3. For A4, oh1's own per-step record (eta, cls, pool and late readouts) describes the design step, not the applied free-sign step; bgk_run's step line has the applied eta and its cap flag. Read A4 from the latter.

CODE: FAIL

DECISION: is "the one-step best gain loses over several steps" (owner answer section 4(a); knowledge R14) a per-step artifact (sign handling of prior and reading, the gain range, the gain's estimator, the readout, or code), so that one-step targets stay valid for the memory design, or a path effect that needs a multi-step target from theory? Decided separately for MSE and for CE.
QUOTE: bs_optimizer/active/inbox/2026-12-01_1320_active-admin-am4_BGKSTEP-rev2.md | Read for a loss only if all of these hold for that loss
