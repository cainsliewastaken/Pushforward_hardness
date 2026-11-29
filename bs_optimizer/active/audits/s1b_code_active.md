# A1 stage 1b code audit, active-admin items only (R-H8 cost, R-H10 compute)

Auditor: active-admin instance (calibrated this session, CAL20/CAL23/CAL27, `audits/backlog_fix_active2.md`). Read-only; nothing run; nothing committed. 2026-11-28.
Checked: `bench/run_a1s1b.sh` (104 lines), `bench/a1s1b.py` (647 lines), the parts of `bench/srcR.py` they call for cost (`circle_count`, `_circle`, `evaluate`, `certify_counts`, `gprime`, `darboux`, `screen_all`), `bench/runq.sh`, and `bench/validate_srcR.py` (header), against contract v3.1 §9–§10 (`active/inbox/2026-11-28_2500_worker_A1-stage1b-contract-v3.1.md`).

```
VERDICT: BLOCK (R-H8 and R-H10; fixes are small and touch no exact check)
```

## R-H10 compute

| Item | Contract v3.1 | Code | Result |
|---|---|---|---|
| One login node, through runq.sh | §9 caps, §10 commands 2–4 | commands launch `./runq.sh … bash run_a1s1b.sh`; one python process at a time; runq.sh holds the project lock | PASS |
| No Slurm | §9 | no `sbatch`/`srun`/`salloc`/`subprocess`/`os.system` in a1s1b.py, srcR.py, validate_srcR.py or the wrapper (grep) | PASS |
| REPRO OK first | §9, §10 | wrapper line 50–52: aborts unless this node's check_repro log shows 1.3642 | PASS |
| Phase A gate ≤ 2400 s | §9 | wrapper lines 64–70: reads `"phaseA_s"` from `$YSMOKE/results.json`, aborts if missing, NaN/Inf (no number matched) or > 2400 | PASS (logic) |
| Phase B gate ≤ 10800 s | §9 | same, `"phaseB_s"` ≤ 10800; Phase B also needs YINA/YAMD5, the Phase A verdict and validation | PASS (logic) |
| Phase B hard cap | §9 "about 5 h (hard abort)" | TCAP 18000 s; `timeout` at TCAP + 600 | PASS (with the −k note below) |
| **Phase A hard abort at 40 min, with partial results** | §9 gate, §10 "Phase A only: the wall clock passes 40 min (it aborts and writes partial results, labelled)" | a1s1b.py checks `TMAX` only **after each point completes** (line 232); the rescaled-start section after the loop (root tests, losses) is not checked; the wrapper's `timeout` is TCAP + 600 = **3000 s (50 min)**, TERM only, no `-k`. A point in progress can run past 40 min, and the 50-min kill leaves no `results.json` | **FAIL** |
| **GPU memory ≤ 40 GB** | §9 caps | no limit set and nothing logged (no `max_memory_allocated`, no `set_per_process_memory_fraction`) | **FAIL** |
| **Disk ≤ 2 GB** | §9 caps | no check in either file. Expected use is small (parameter tensors about 0.6 MB each, norm vectors, JSON), but the cap is not enforced or recorded | **FAIL** |

Notes (not FAILs):
- Contract §10 commands 3 and 4 do not set `YSMOKE`, which the wrapper requires for Phase A and B (line 65). As written they abort safely. Add `YSMOKE=$SCRATCH/hn_logs/bso_A1s1b_smoke` to both commands.
- For the smoke (`YPHASE=AB`), the wrapper's TCAP is 1200 s, but a1s1b.py's `TMAX` falls back to 18000 because the wrapper does not export `YTMAX`. Export `YTMAX=$TCAP` so the two agree.
- `validate_srcR.py` runs outside any `timeout` (wrapper line 85). Put it under the same cap.
- The wrapper does not itself check that it runs under the runq lock. This is acceptable because every contract command uses runq.

## R-H8 cost

| Item | Result |
|---|---|
| **Flop count logged per phase** (§9 counting method) | **FAIL.** Only wall times are logged (`timing.phase_A_s`, `phase_B_s`, per-point `seconds`, `t_eval_mean`). No flop count exists anywhere in a1s1b.py or srcR.py, and the smoke projection has no flop figure, which the owner's Phase B request needs (§9 (c): "the measured projection, in flops and wall time"). |
| **Smoke projection, Phase A** (`projection()`, lines 632–643) | **FAIL (inconsistent scaling).** `tA = pA × (1024/N) × (512/YM) × 8`. Here `pA` is the whole smoke d_SOAP point: the m̂ evaluation, the certified count at YM, G′, and the **Darboux circles at YMD**. The smoke command sets YM=64 but not YMD, so the Darboux circles run at their full default (YMD=256) and are still multiplied by 512/64 = 8. The Darboux share is therefore overstated about 8×, and the gate can stop Phase A falsely. The rescaled-start section and start-up are left out (small). The count of 8 D-units (6 points on D, plus d_SOAP on F at twice the rows) matches the code's 7 points. The contract table's "9 points" is stale. |
| **Smoke projection, Phase B** | **FAIL (understates).** `tB` counts 4 starts × 280 × 1.3 evaluations plus 32 one-circle counts at `pA/3`. It leaves out: (i) the end checks of every start (`end_checks`: a full two-circle certified count, the (S) annulus counts with `maxM=16384`, G′, m̂ on F at 2048 rows, an order-32 root test, and the Darboux near/far circles); (ii) the possible fifth start (`start5`, line 612). `pA/3` as the cost of one circle is not derived. |

## Phase A re-projected from the code (the worker's concern)

Unit costs are from contract §9, which the code follows: one complex pass on D (1024 rows) ≈ 1.9e10 flops ≈ 0.088 s (1024 passes = 1.95e13 flops ≈ 90 s); m̂ evaluation ≈ 9e11 flops, 4 s; screen series at KG=16 ≈ 5.8e11, about 3 s. Each circle sample costs 2 passes (the point plus the forward difference, `_circle`).

Per D-unit (one point on D; d_SOAP on F counts 2):
- `evaluate(certify=True)`: 4 s, plus the count's 2 circles × 256 samples = 1024 passes, 90 s (one round);
- G′ (`gprime`): 3 radii × 65 one-row passes plus tracking, per active source: a few seconds;
- **Darboux** (`darboux`): screen again (about 3 s), LNf Newton (1–2 s), then circles at 1.3U and 2.0U with `MD = YMD/2 = 128` samples: 512 passes, **about 9.7e12 flops, 45 s**. `circle_count`'s default `maxM = 4096` applies, so rows that fail acceptance are redone at 256, 512, … 4096 samples;
- expected: about 150 s and 3.1e13 flops per D-unit.

| Case | Per D-unit | Phase A (8 D-units, plus about 1 min start-up and rescaled starts) |
|---|---|---|
| Expected (1 count round, no doubling) | about 150 s | **about 21–22 min, about 2.6e14 flops** |
| 2 count rounds; the far (2U) circle doubles twice for all rows (1792 passes) | about 395 s | **about 53 min: over the 40-min cap** |
| Far circle driven to maxM = 4096 for all rows (16 128 passes) | about 1500 s | hours |

The extra Darboux circles add about 6 min to the expected run (8 × 45 s), from the contract's 20 min to about 21–22 min. That stays inside 40 min. The cap becomes tight only because the Darboux circles have no budget: the far circle encloses more zeros and has twice the arc step, so acceptance doubling is likely there, and its `maxM` of 4096 is inherited from the certified counts.

**Ruling: keep the 40-min cap and change the circle budget.**
- Raising the cap would change the owner-facing gate and needs the owner's yes. It is also not needed.
- Darboux is a prediction of the root-test estimator, a cross-check that gates nothing (C9). The code already reports rows that fail acceptance as uncountable (`uncountable_positions_near/far`). Bounding it therefore costs no exact check.
- With `maxM = MD` in both Darboux circles (no doubling), the Darboux share is at most 512 passes per D-unit (45 s, 9.7e12 flops). Phase A is then bounded at about 22 min expected and about 33 min with 2 count rounds at every point. That leaves margin under 40 min.

## Required fixes (BLOCK)

1. **Phase A hard cap** (R-H10):
   - check the deadline before each point and before each Darboux call. Skip Darboux with a flag when elapsed time plus the projected cost exceeds `TMAX`, and write partial results through `finish(8)`;
   - in the wrapper, use `timeout -k 60 $TCAP` for Phase A, not TCAP + 600 TERM only;
   - check the deadline after the rescaled-start section as well.
2. **Darboux circle budget** (R-H8/R-H10): pass `maxM=cfg["MD"]` to both `circle_count` calls in `srcR.darboux`. Leave the certified counts' `maxM` unchanged. Record the budget in `settings`.
3. **Memory cap** (R-H10):
   - log `torch.cuda.max_memory_allocated()` per point and per phase in `results.json`;
   - abort above 40 GB, or set `torch.cuda.set_per_process_memory_fraction` to 40 GB of the device.
4. **Disk cap** (R-H10): in the wrapper, after a1s1b.py exits, run `du -sb $YOUT`, write the value to `provenance.txt`, and fail if it exceeds 2 GB. Optionally check free space on `$SCRATCH` before the run.
5. **Flops per phase** (R-H8):
   - count complex passes (by rows) in `_circle`/`cfwd`, series orders in `src_series`/`series.taylor`, and Newton row-iterations;
   - convert them with the §9 unit costs, and write `flops_A`/`flops_B` (and per point) to `results.json`;
   - add `phaseA_flops`/`phaseB_flops` to the projection.
6. **Projection** (R-H8):
   - time the Darboux part of the smoke point separately, and scale it by `YMDFULL/YMD` (or set YMD in the smoke command in the same ratio as YM);
   - add the per-start end-check cost (time one `end_checks` in the smoke) and the fifth start to `tB`;
   - replace `pA/3` with the measured one-circle count time from `certify_point(full=False)` in the smoke runs.

Non-blocking: add YSMOKE to the contract's commands 3 and 4; export `YTMAX` from the wrapper; put `validate_srcR.py` under the timeout; update the contract §9 table (7 points, not 9; the Darboux circles priced in).
