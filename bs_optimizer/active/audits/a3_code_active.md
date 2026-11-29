# Active admin code check: A3 stage 1 (compute and cost only)

Files: `bench/sweepA3.sh` (md5 9679e09256b7d3cb97dd8b494b1b31dc) and `bench/bso.py` (md5 567a977ac9d93cb6a6525179399a6761; uncommitted at HEAD 4cba4de). Both md5s were checked on Perlmutter.
Auditor: second active-admin instance. Read-only; nothing was run. 2026-11-29.

```
VERDICT: PASS (notes only)
- No Slurm: PASS. There is no sbatch, srun or salloc in either file (grep).
- One node: PASS. The 6 runs (3 seeds × 2 losses) run one after another in one shell on the launching host, plus 2 for a smoke.
- runq: PASS by the launch convention only. The header says "Launch through runq.sh, after check_repro.sh", but nothing enforces it (see note 1).
- No overwrite of finished runs: PASS. Line 35 aborts if `$OUT/completion.txt` exists. That file is written by every finished path (ALLDONE, COMPLETION FAILED, SMOKE DETERMINISTIC/FAILED). A3_DEBUG is confined to `$SCRATCH/hn_logs/dbg_a3_*`. The clean-tree abort applies otherwise.
- SOAP path unchanged: PASS. The bso.py diff adds `run_adam` and replaces the dispatch line with `{"soap": run_soap, "adam": run_adam}.get(opt, run_bso)`. That gives the same function as before for 'soap' and for the default (bso). `run_soap` and the rest of the file are untouched. `run_adam` uses the same start, batches, linear decay and evaluation, and torch.optim.Adam at published defaults.
- Cost: PASS. 54 arms of 600 steps (8 CE + 10 MSE rates × 3 seeds) at 3 F_FWD per step, the same matrix-product count as SOAP. Flops are logged per arm on the ARM line and in the json. The worker's measured ~10 min on one login-node GPU fits a light run of this size.
```

Notes:
1. **runq and REPRO are not enforced.** The script does not check that it runs under the runq lock or after `check_repro.sh` (it only records REPRO_LOG, "not given" by default). This matches sweep0b.sh, so it is not new. Copying `run_a1s1b_red.sh` lines 41–51 (the lock-owner check, and a REPRO log newer than HEAD) would close it cheaply.
2. **The overwrite guard covers finished runs only.** A run killed before `completion.txt` is written can be rerun into the same `$OUT`, which overwrites its partial json, logs and provenance. That is acceptable for an unfinished run; say so in the header, or require a new `A3_OUT`.
3. **No timeout around the sweep.** It is light (about 10 min), but a hung arm would hold the runq lock indefinitely. Wrapping the loop in `timeout 1h` would bound it.
4. **eqflop.** K_A is computed from CE seed 5's first arm, and the same K is used for MSE. That holds only if SOAP's flops per step are equal across the losses (same F_FWD). State it, or compute K_A per loss.
5. **bso.py's md5 changes** (from 1b727493… in F1c). The SOAP path is identical, so F1c is unaffected. `check_repro.sh` should still print REPRO OK with the new file before the sweep, as a free confirmation.
