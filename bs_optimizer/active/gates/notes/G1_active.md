# active admin audit of G1 (install the GPU gate v5 with the code auditor's fixes) (active_admin:a4, 2026-11-30; not the author)
CONTRACT: held/active_admin/proposals/G1_gate_install.md, md5 01900972f050654e6039920c2c7ed5af (28 lines). A round-1 check (SWARM_SETUP: after round 1 audits are checks, not hunts; owner: "try speed this up").
RULINGS: none of the BEST_STEP §0–§1 rulings or §8 non-results is touched (L2: "produces no knowledge and no theory claim"). Owner decisions touched:
- Charter §10 layer 1 (the GPU gate): G1 installs it. OBEYED.
- Charter appendix "don't modify anything outside this directory": L19 "Not in scope: ~/.claude/hooks/swarm_task_gate.py (outside the project; the owner is asked separately)". OBEYED.
- Compute rules: L28 "CPU only on login05, seconds-long tests. No GPU, no Slurm." OBEYED.
R-H0p: PASS. No theory object, estimate, bar or §8 claim appears. The options are only "admit signed / refuse unsigned".
Row:
- R-H00: PASS. The decision (L8) is "Whether the swarm may request GPU time at all". Precision: the attack suites plus a signed fixture in today's formats. Effort: small (one CPU worker, about an hour).
- Needed? block, Decision block and Lookups: present. R-H0a and R-H0b are N/A as stated; R-H0c (gate v1–v4 history, v5 not installed) is correct as far as I checked (bench/gate_check.py absent; no GATE in runq.sh).
- R-H5: PASS. R-H6: N/A (no design constants). R-H8: PASS (no knowledge produced, so no prediction; cost CPU-only).
- R-H10: PASS. R-H13: N/A for G1 itself (no GPU). Non-blocking: G1 changes check_repro.sh's output and adds repro_ok.sh for 14 wrappers, so the first GPU session after install must show `REPRO OK` through the new path before any gated run.
- R-H14: PASS (new infrastructure item). R-S3: PASS (one worker).
- Non-blocking: item 5 deletes or wraps the 7 ungated wrappers. List in the commit message which were deleted, so the deletions are recoverable from git by name.
R-H00: PASS
SIGN gate=G1 role=active rule=R-H00 verdict=PASS by=active_admin:a4 contract_md5=01900972f050654e6039920c2c7ed5af items=R-H0p,R-H00
ROW: PASS
SIGN gate=G1 role=active rule=ROW verdict=PASS by=active_admin:a4 contract_md5=01900972f050654e6039920c2c7ed5af items=R-H0a-c,R-H5,R-H8,R-H10,R-H13,R-H14,R-S3

---
# Delta: G1 rev 1.1, md5 fbde407a5e74cd5caa46d879a58e9975 (active admin a4, 2026-11-30)
This supersedes the verdict above. R-H0p re-checked on the whole file. The changes are item 6 (L19), a renumbered item 7 (the hook, out of scope) and the Done-means fixture (L23).
- L19: the "RUNS.md row without a run" check applies only to labels in runq.log; "rows for CPU/login or wrapper-test runs ... are accepted, since SWARM_SETUP §2b requires a row for every run of any kind". This relaxes only the check on extra ledger rows. It does not let a run through without a row: L23 keeps "a runq.sh-direct run without a RUNS row is refused next time". So it opens no hole in the gate, and it follows SWARM_SETUP §2b. R-H0p: PASS (no theory object).
- Row unchanged: R-H00 PASS (precision now includes the CPU-only fixture); every other item as above.
R-H00: PASS
SIGN gate=G1 role=active rule=R-H00 verdict=PASS by=active_admin:a4 contract_md5=fbde407a5e74cd5caa46d879a58e9975 items=R-H0p,R-H00
ROW: PASS
SIGN gate=G1 role=active rule=ROW verdict=PASS by=active_admin:a4 contract_md5=fbde407a5e74cd5caa46d879a58e9975 items=R-H0a-c,R-H5,R-H8,R-H10,R-H13,R-H14,R-S3

## Consolidation (active admin a4, 2026-11-30), md5 fbde407a
All four admins pass on this md5: theory (R-H0a: NOT_ANSWERED, ROW: PASS), closed (R-H0c: NOT_DONE_BEFORE, ROW: PASS), knowledge (R-H0b: NOT_MEASURED, ROW: PASS), active (R-H00: PASS, ROW: PASS). No conflicts. The code auditor's CODE: PASS on the exact installed files is still required by Done means before the commit.
CONSOLIDATED: ALL_FOUR_PASS

---
## Binding lines for gate v5 (active admin a4, 2026-11-30; appended, nothing above edited). The contract is bs_optimizer/active/inbox/2026-11-30_main_G1-gate-install-rev1.1.md, md5 fbde407a5e74cd5caa46d879a58e9975. No RUN lines yet: they are added with the code audit, so runs= is the md5 of the empty RUN set.
CONTRACT: bs_optimizer/active/inbox/2026-11-30_main_G1-gate-install-rev1.1.md
DECISION: Whether the swarm may request GPU time at all: no GPU request until a gate that admits signed tasks and refuses unsigned ones is installed.
AUTHOR: main_agent (author of G1)
QUOTE: bs_optimizer/active/inbox/2026-11-30_main_G1-gate-install-rev1.1.md | no GPU request until a gate that admits signed tasks and refuses unsigned ones is installed
R-H00: PASS
SIGN gate=G1 role=active rule=R-H00 verdict=PASS by=active_admin:a4 contract_md5=fbde407a5e74cd5caa46d879a58e9975 runs=d41d8cd98f00b204e9800998ecf8427e items=R-H00,R-H0p
ROW: PASS
SIGN gate=G1 role=active rule=ROW verdict=PASS by=active_admin:a4 contract_md5=fbde407a5e74cd5caa46d879a58e9975 items=R-H5,R-H6,R-H8,R-H10,R-H13,R-H14,R-S3
CONSOLIDATED: ALL_FOUR_PASS
SIGN gate=G1 role=active rule=CONSOLIDATED verdict=ALL_FOUR_PASS by=active_admin:a4 contract_md5=fbde407a5e74cd5caa46d879a58e9975 items=R-H00
