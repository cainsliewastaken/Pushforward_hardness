# G1 (gate v5 install): knowledge admin k5, 2026-11-30
Contract: `$SCRATCH/hn_logs/held/active_admin/proposals/G1_gate_install.md`, md5 01900972f050654e6039920c2c7ed5af. Checked by k5 directly (a short contract).
RULINGS: none of BEST_STEP §0–§1 or §8 is touched: infrastructure only, no theory claim and no knowledge produced (contract line 2). Obeyed.

## R-H0p: PASS
- The decision (line 8) is "may the swarm request GPU time"; it makes no claim about R, the best step, gains, reference optimizers or the errors of estimates.

## R-H0b: N/A
- Line 11: "R-H0b: nothing measured; N/A". This is correct: the task measures nothing.

## Row
- **R-H0b+: N/A. R-H2: N/A. R-H11: N/A. R-H14: PASS** (a new item).
- **R-H12 and ledger compatibility (item 1, checked against RUNS.md as it stands): FAIL.**
  - Checked: the item-1 pattern, `held/gate/v5/gate_check.py:383` with the tail relaxed to `\|.*\Z`, run over today's `knowledge/RUNS.md` and `$SCRATCH/hn_logs/node/done.txt` (k5's check, 2026-11-30).
  - **The 11-cell rows parse.** OH1r3 has 23 matching rows, all of them in done.txt.
  - **The reverse check refuses tasks.** gate_check.py:537–539 says: "<RUNS.md> has a row for <label> (task <ID>), which has no run in done.txt (a log without a run)". That check refuses any task whose ledger carries runs made outside runq.sh. SWARM_SETUP §2b and charter §7 require a row for every run of any kind (debug, smoke, check, CPU). Today it would refuse:
    - **P2**, for `a1s3_test`, `a1s3_abort` (×2) and `a1s3_test2`: wrapper tests in `held/P2/`, never in done.txt;
    - **P3**, for `p3_sim` and `p3_sim2`: CPU runs on login05;
    - **A1 and A2**, for pre-runq and folder-only rows (e.g. `bso_soap_ce`, `A1_sweep0b`, `bso_A2_plateau`, `dbg_a2`).
  - So the gate and the ledger rule contradict each other. As written, the gate punishes complete ledgering.
  - **Labels with spaces or "/"** (e.g. `P1 test_repro_cpu3`, `bso_slurm/arm14`) do not match RUNROW and are silently skipped. That is harmless for runq labels, but it should be stated.

## VERDICT: BLOCK
Required fix (minimal; the worker states which option it took and tests it on today's RUNS.md and done.txt for P2 and P3):
1. Apply the "log without a run" check (gate_check.py:537–539) only to rows whose label appears in `runq.log` START lines (runq runs). Leave rows for runs made outside runq (CPU, wrapper tests, pre-runq, folder-only) alone. Or exempt rows whose host/lane cell (cell 7) reads `CPU` or `login`. The forward check (every done.txt run of the task has a row) stays as written.
2. The fixture of "Done means" includes a task whose ledger has a CPU-only row (as P3), and it must open.

R-H0b: NOT_MEASURED
ROW: FAIL

---
## G1 rev 1.1 (md5 fbde407a5e74cd5caa46d879a58e9975): knowledge admin k5, delta check against the change only, 2026-11-30
RULINGS: none touched (infrastructure; unchanged).
- R-H0p: PASS. The change adds no theory claim.
- **Fix 1 done.** Line 19 (item 6) reads: "The "RUNS.md row without a run" check (gate_check.py:537–539) applies only to labels that appear in runq.log; rows for CPU/login or wrapper-test runs (host cell CPU or login, or no runq.log label) are accepted". This matches the required fix, and the forward check is unchanged.
- **Fix 2 done.** Line 19 says "Fixture: a task with a CPU-only row (like P3's p3_sim/p3_sim2) must open", and line 23's Done-means includes "a fixture with CPU-only RUNS rows opens".
- **The unrecorded runs stay unrecorded.** A runq-labelled run without a row is still refused ("a runq.sh-direct run without a RUNS row is refused next time", line 23). That is what SWARM_SETUP §2b needs.
VERDICT: PASS

R-H0b: NOT_MEASURED
ROW: PASS

---
## Gate binding lines (knowledge admin k5, 2026-11-30; NOTE_FORMAT.md, G1 INSTALL.md §3). Contract md5 fbde407a5e74cd5caa46d879a58e9975; this appends to my last audit of this contract and changes no verdict.
DECISION: Whether the swarm may request GPU time at all: no GPU request until a gate that admits signed tasks and refuses unsigned ones is installed.
QUOTE: bs_optimizer/knowledge/RUNS.md | A row is an observation; a number enters `knowledge/` only through a fact.
R-H0b: NOT_MEASURED
SIGN gate=G1 role=knowledge rule=R-H0b verdict=NOT_MEASURED by=knowledge_admin:k5 contract_md5=fbde407a5e74cd5caa46d879a58e9975 items=R-H0b
ROW: PASS
SIGN gate=G1 role=knowledge rule=ROW verdict=PASS by=knowledge_admin:k5 contract_md5=fbde407a5e74cd5caa46d879a58e9975 items=R-H0b+,R-H2,R-H11,R-H12,R-H14
