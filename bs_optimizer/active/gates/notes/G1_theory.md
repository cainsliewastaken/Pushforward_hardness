# Gate note: G1 (install the GPU gate v5 with the code auditor's fixes) — theory admin t6, 2026-11-30
- **Audited:** `$SCRATCH/hn_logs/held/active_admin/proposals/G1_gate_install.md`, md5 01900972f050654e6039920c2c7ed5af (28 lines). Calibration PASS 12/12 this session. Not the author. Done directly (short contract).

RULINGS: none of BEST_STEP §0–§1 or §8 is touched. The contract makes no claim about R, the best step, a gain, an estimator, a reference optimizer or the end loss. Owner decisions touched: charter §10 (runs are gated before GPU time), which G1 implements; local git without approval (charter appendix), which covers the one commit and the wrapper deletions inside the project.
OWNER QUESTION: none.
QUOTE: /pscratch/sd/c/cainslie/hn_logs/held/active_admin/proposals/G1_gate_install.md | Infrastructure; produces no knowledge and no theory claim.
R-H0p: PASS. The only option is whether the swarm may request GPU time before a working gate exists. No reading rule concerns a theory object. Nothing is called theory, no estimate stands for a quantity, and no reference is a bar.
- R-H0: PASS (Decision, Needed? and Lookups present). R-H0a: N/A (no theory question).
- R-H00: PASS (the decision is whether GPU time can be requested at all; the precision is the attack suites plus signed and unsigned fixtures).
- R-H1, R-H1b, R-H2, R-H2a, R-H3, R-H6: N/A (no theory quantity, estimator, R or truncation is computed).
- R-H7: PASS (it fixes the code auditor's open findings before use).
- R-H8: N/A for a prediction (no knowledge produced); the cost is stated (CPU, seconds).
- R-H2b0: N/A (no run of a task). The gate's new done.txt scoring is what enforces R-H2b0 for later tasks.
- R-H11: N/A. R-H14: PASS (gate v1–v4 history; v5 not installed; not a loop).
- Theory-side note for item 1 (non-blocking): my notes end with column-0 `R-H0a:`, `ROW:` and `SIGN …` lines, and since 2026-11-29 also `VERDICT:` and appended rounds. The parser must take the last occurrence of each line, so that an appended round supersedes earlier ones. Use one real t6 note as the fixture (for example P6_theory.md, last round ROW: PASS).
R-H0a: NOT_ANSWERED
SIGN gate=G1 role=theory rule=R-H0a verdict=NOT_ANSWERED by=theory_admin:t6 contract_md5=01900972f050654e6039920c2c7ed5af items=R-H0a
ROW: PASS
SIGN gate=G1 role=theory rule=ROW verdict=PASS by=theory_admin:t6 contract_md5=01900972f050654e6039920c2c7ed5af items=R-H0p,R-H0,R-H00,R-H7,R-H14
- Rev 1.1 (md5 fbde407a5e74cd5caa46d879a58e9975) adds item 6: the RUNS.md "row without a run" check applies only to labels in runq.log, so CPU/login rows are accepted (SWARM_SETUP §2b: a row for every run), with a CPU-only fixture. It makes no theory claim and touches no ruling; it keeps every run visible for R-H2b0 scoring. My PASS stands.
R-H0a: NOT_ANSWERED
SIGN gate=G1 role=theory rule=R-H0a verdict=NOT_ANSWERED by=theory_admin:t6 contract_md5=fbde407a5e74cd5caa46d879a58e9975 items=R-H0a
ROW: PASS
SIGN gate=G1 role=theory rule=ROW verdict=PASS by=theory_admin:t6 contract_md5=fbde407a5e74cd5caa46d879a58e9975 items=R-H0p,R-H0,R-H00,R-H7,R-H14

---
# theory_admin:t6, gate v5 binding lines (2026-11-30; append only, per NOTE_FORMAT.md and G1 INSTALL.md §3)
DECISION: Whether the swarm may request GPU time at all: no GPU request until a gate that admits signed tasks and refuses unsigned ones is installed.
QUOTE: best_step/BEST_STEP.md | Anything about more than one step or about the final loss.
R-H0a: NOT_ANSWERED
SIGN gate=G1 role=theory rule=R-H0a verdict=NOT_ANSWERED by=theory_admin:t6 contract_md5=fbde407a5e74cd5caa46d879a58e9975 items=R-H0a
ROW: PASS
SIGN gate=G1 role=theory rule=ROW verdict=PASS by=theory_admin:t6 contract_md5=fbde407a5e74cd5caa46d879a58e9975 items=R-H0p,R-H0,R-H00,R-H7,R-H14
