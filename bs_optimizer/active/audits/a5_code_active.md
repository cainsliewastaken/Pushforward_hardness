# Active admin code check: A5 stage 1 (compute and cost only)

Files: `bench/a5_line.py` (md5 b8847d2ce66aa857708d210857065c6b) and `bench/run_a5_line.sh` (md5 0096dc8674cc3ad5d494efe406654a63). Both md5s were checked on Perlmutter. Checked against contract v2 (`active/inbox/2026-11-29_1800_worker_A5-contract-v2.md`).
Auditor: second active-admin instance. Read-only; nothing was run. 2026-11-29.

```
VERDICT: PASS (notes only)
- No edge_lin cap: PASS. GRID = 64 · 10^(-3(1 - i/44)), i = 0..44, plus s = 1 (a5_line.py line 47). It is fixed and never depends on edge_lin. edge_lin is computed and written only as a cross-check column (rows, log). This matches contract v2 change 1.
- One node, no Slurm: PASS. The seeds run one after another in one shell on the launching host. There is no sbatch, srun, salloc, subprocess or os.system in either file.
- Timeout: PASS. Each seed runs under `timeout 15m`, so the total is at most 45 min, against the measured ~3 min for 3 seeds. A failed seed's exit code is recorded and propagated.
- No overwrite: PASS. The wrapper aborts unless YOUT is empty or new (line 10).
- REPRO: PASS. It aborts unless this node's check_repro log shows 1.3642 (lines 32–33).
- Cost: PASS. Effort is small, as stated. Training flops are logged (KSTOP × 3 F_FWD). There are 46 line-loss evaluations per set per checkpoint on 1024 sequences; at about 3 min measured, this is a light login-node run.
- runq: PASS by the launch convention (the header gives the `./runq.sh a5_line ./run_a5_line.sh` command). Not enforced: see note 1.
```

Notes:
1. **The wrapper does not check that it holds the runq lock**, and it does not require the REPRO log to be newer than HEAD. `run_a1s1b_red.sh` lines 41–51 do both and could be copied.
2. **Contract v2's flops figure.** The line-loss evaluations (2 × 46 forward passes on 1024 sequences per checkpoint) are not in the logged flops, which cover training only. Either add them, or label the logged number "training flops only".
