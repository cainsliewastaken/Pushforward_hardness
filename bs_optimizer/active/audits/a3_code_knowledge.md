# Knowledge-admin code check: A3 stage 1 (provenance and traceability only)

Auditor role: knowledge admin. I wrote none of the code. Read-only. I ran no programs, only `grep` and `md5sum` on the logs. HEAD 4cba4de.

Files (md5 checked):
- `bench/sweepA3.sh` 9679e09256b7d3cb97dd8b494b1b31dc;
- `bench/a3_summary.py` be8bda8bce32a8bc41c97846db430afb;
- `bench/bso.py` 567a977ac9d93cb6a6525179399a6761 (working tree; `git diff` is only the new `run_adam` plus one dispatch line);
- contract v2 `active/inbox/2026-11-29_worker_A3-contract-v2.md` 202eb6a8….

VERDICT: **NOT READY on one item (K-C1, R-H13), a three-line fix.** Everything else passes.

| Item | Check | Verdict |
|---|---|---|
| F1c pins | `a3_summary.py` PIN: ce_s5 a9cde7cf…, ce_s6 e07255da…, ce_s7 f386912d…, mse_s5 a9c0fb6c…, mse_s6 f2552509…, mse_s7 70bcfd39…, summary 75102623…. These equal `md5sum` of `bso_A1_sweep0b/`. On a mismatch it prints REFERENCE MD5 MISMATCH and `sweepA3.sh` exits 6. The wrapper's START/END also md5s the reference | PASS |
| F1c reproduced | the summary recomputes SOAP's means from the pinned jsons' `end` fields. ce_s5 has 1.4157, 1.3811, 1.3642, 1.3604, 1.3680, 1.4699 at rates 0.01–0.04, which match F1c's seed-5 CE cells. The best rate comes out of the same min-mean rule F1c used (0.025 CE, 0.015 MSE), so the SOAP side is F1c itself, not a retyped number | PASS |
| Equal-flop steps | K = ⌊`hl[-1][1]` of ce_s5 res[0] / (3 F)⌋. The logged 600-step SOAP total is 375 313 408 000 (identical in every arm, since the count does not depend on the rate), and 3F = 452 984 832, so K = ⌊828.55⌋ = **828**. This matches contract v2. A non-numeric K aborts | PASS |
| `run_adam` | published `torch.optim.Adam` (0.9, 0.999, 1e-8, wd 0), the same start, pool, linear decay and evaluation as `run_soap`. Flops are $3F_{\rm FWD}$ per step (the same convention). `run_soap` and `run_bso` are untouched | PASS |
| START/END, clean tree | commit, branch and status, md5 of the 5 scripts, the torch version, the image's `adam.py` md5 and the F1c files. START ≠ END gives exit 4. The clean-tree abort applies unless DEBUG. `bso.py` is currently uncommitted, so a real run aborts until it is committed, as intended | PASS |
| DEBUG stamp | `A3_DEBUG` is refused unless `A3_OUT` is under `$SCRATCH/hn_logs/dbg_a3_*`, and writes "DEBUG RUN, NOT ADMISSIBLE (clean-tree check skipped)" into `provenance.txt` | PASS (note N1) |
| Completion | per-file arm counts, and every arm `opt == adam`. ALLDONE is written to `completion.txt`, and the script refuses to overwrite a finished directory | PASS |

## Blocking

- **K-C1 (R-H13).** check_repro is not enforced. The script only echoes `REPRO_LOG` ("not given" by default) and never checks it, as in `sweep0b.sh`. F1c's REPRO OK was matched by hand.
  - The contract's Verification says "REPRO OK before the first run". The rubric requires it in the session that ran the work.
  - Fix: copy the gate of `run_a1s1b_red.sh` l.21 and l.47–51. Take the newest `check_repro_*_$(hostname).log`, require ARM end/floor 1.3642 and an mtime later than the HEAD commit, abort otherwise, and write `REPRO OK (…)` to `provenance.txt`. Put it after the clean-tree check.

## Notes (not blocking)

- **N1.** In DEBUG mode the stamp is only in `provenance.txt`. `completion.txt` and `summary.txt` still say ALLDONE, and the script prints "SWEEPA3 OK". Add "(DEBUG, NOT ADMISSIBLE)" to `completion.txt` and the final line, so that a copied summary cannot lose it.
- **N2.** `a3_summary.py` prints the Adam and SOAP flop totals and their ratio in eqflop mode. AF4 should quote that printed ratio (828 × 3F against 3.753e11, ≈ 0.9993).
- **N3.** The summary's "INSIDE the range" requires both neighbours to be worse in mean, which matches the contract's stop rule. AF3 should quote the paired differences from `summary.txt` (the md5 of `a3_summary.py` is in the provenance).
