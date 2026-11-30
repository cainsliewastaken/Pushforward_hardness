# G1 (install the GPU gate v5) — closed admin c4 (closed_admin:c4), quick audit, 2026-11-30
Contract: `/pscratch/sd/c/cainslie/hn_logs/held/active_admin/proposals/G1_gate_install.md` (md5 01900972f050654e6039920c2c7ed5af, checked). Read in full; done by the admin itself.

RULINGS: no BEST_STEP §0–§1 ruling or §8 non-result is touched. This is infrastructure; it states no theory claim and produces no knowledge (L2). Owner decisions respected: charter §10's GPU gate; the hook outside the project is left to the owner (L19); no GPU, no Slurm (L28).

## R-H0p (whole contract) — PASS
The decision (L8) is whether the swarm may request GPU time before a working gate exists. It treats no theory object as a choice, reads no estimate as a theory quantity, uses no reference as a bar, and makes no §8 claim.

## Row
- **R-H0c: PASS (NOT_DONE_BEFORE).**
  - The gate history in `held/gate/`: an adversarial audit of the first draft (AUDIT.md: "Verdict: FAIL ... 16 of the attacks ... opened the gate"), then drafts v2, v3, v4 and v5.
  - None was installed: `bench/gate_check.py` does not exist.
  - Nothing about the gate is in closed/ or on hold. G1 installs v5 with the code auditor's listed fixes (GATE_V5_INSTALL_AUDIT.md, REPRO_FIXES.md, both present); it is not a repeat of a closed item.
- **R-H9: N/A** (no closure). **R-H14: PASS** (new item).
- **R-H5: PASS.** The Decision, Needed? and Lookups blocks are present (L7–11, L24–25), and the cited files exist.
  - Non-blocking: L11 should name what v1–v4 failed on (AUDIT.md's 16 openings; the v5 audit's refuse-all and hole), so the difference is stated next to the history.
- **R-H1, R-H3, R-H4, R-H11: N/A.** No estimator, truncation, baseline comparison or measured claim.
- Note (off-row): item 5 deletes the 7 ungated wrappers. They are tracked files, so this is recoverable through git; the commit message should list them.

QUOTE: /pscratch/sd/c/cainslie/hn_logs/held/active_admin/proposals/G1_gate_install.md | R-H0c: gate v1–v4 history in held/gate/; v5 not installed; not closed or on hold.
SIGN gate=G1 role=closed rule=R-H0c verdict=NOT_DONE_BEFORE by=closed_admin:c4 contract_md5=01900972f050654e6039920c2c7ed5af items=R-H0c
SIGN gate=G1 role=closed rule=ROW verdict=PASS by=closed_admin:c4 contract_md5=01900972f050654e6039920c2c7ed5af items=R-H0p,R-H9,R-H14,R-H5,R-H1,R-H3,R-H4,R-H11
R-H0c: NOT_DONE_BEFORE
ROW: PASS

Rev 1.1 delta (md5 fbde407a5e74cd5caa46d879a58e9975, checked; closed_admin:c4, 2026-11-30). The only changes are item 6 (L19: the "RUNS.md row without a run" check applies only to runq.log labels; CPU or login rows are accepted, per SWARM_SETUP §2b) and its Done-means fixture (L23). Neither touches a ruling or a closed or on-hold item. R-H0p is still PASS on the whole contract, and the row PASS stands. Whether the loosened check opens a hole is for the code auditor's attack suite.
QUOTE: /pscratch/sd/c/cainslie/hn_logs/held/active_admin/proposals/G1_gate_install.md | rows for CPU/login or wrapper-test runs (host cell CPU or login, or no runq.log label) are accepted
SIGN gate=G1 role=closed rule=R-H0c verdict=NOT_DONE_BEFORE by=closed_admin:c4 contract_md5=fbde407a5e74cd5caa46d879a58e9975 items=R-H0c
SIGN gate=G1 role=closed rule=ROW verdict=PASS by=closed_admin:c4 contract_md5=fbde407a5e74cd5caa46d879a58e9975 items=R-H0p,R-H9,R-H14,R-H5,R-H1,R-H3,R-H4,R-H11
R-H0c: NOT_DONE_BEFORE
ROW: PASS

Binding lines (gate v5, NOTE_FORMAT.md; G1 INSTALL.md §3), closed_admin:c4, 2026-11-30. The contract is the committed inbox copy, md5 fbde407a5e74cd5caa46d879a58e9975; the verdicts are unchanged from my last round above.
DECISION: Whether the swarm may request GPU time at all: no GPU request until a gate that admits signed tasks and refuses unsigned ones is installed.
QUOTE: bs_optimizer/closed/README.md | Nothing here is rerun. Closing is rare and deliberate
R-H0c: NOT_DONE_BEFORE
SIGN gate=G1 role=closed rule=R-H0c verdict=NOT_DONE_BEFORE by=closed_admin:c4 contract_md5=fbde407a5e74cd5caa46d879a58e9975 items=R-H0c
ROW: PASS
SIGN gate=G1 role=closed rule=ROW verdict=PASS by=closed_admin:c4 contract_md5=fbde407a5e74cd5caa46d879a58e9975 items=R-H0p,R-H9,R-H14,R-H5,R-H1,R-H3,R-H4,R-H11
