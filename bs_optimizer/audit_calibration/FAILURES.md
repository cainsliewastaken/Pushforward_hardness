# Failure ledger (charter §9 "Learn from every failure"; owner 2026-11-30: "make sure all these misses are logged for future calibration")

One line per failure, appended by the coordinator in the same turn the failure is found (owner, self-report, or a check). Columns: id | date | what failed (with the record) | roles that should have caught it | case status: none / drafted <path> / keyed (key in $SCRATCH/hn_logs/held/calib_keys/) / in set <CASES_blind.md id>. Cases are drafted by a calibration auditor in the coordinator's session, never by the role tested; keys never go where a master can read them. `node/debt_check.py` flags every line whose status is not "in set".

| id | date | what failed | roles | case status |
|---|---|---|---|---|
| FL1 | 2026-11-30 | OH1v4MSE T6 summary printed "INVESTIGATE before the runs" (g_t median 0.7127 vs 0.033–0.270); arms queued anyway (AUDIT_LOG 14:20 self-report) | coordinator, theory | drafted $SCRATCH/hn_logs/held/masters/theory/calib_draft/CASE_PCx_T6_investigate.md (by tm, so a fresh theory instance takes it); keyed |
| FL2 | 2026-11-30 | OH1v4 CE T6 summary printed INVESTIGATE (g_t median 0.3271, ≥0.4 on 5 steps; OH1_v4.md L108); CE runs went ahead uninvestigated (found by tm 14:19) | coordinator (term 1), theory | none |
| FL3 | 2026-11-30 | missed predictions left without a why-task or routing (28 labels; owner: "The theory admin should be catching this") | theory, coordinator (briefs) | none |
| FL4 | 2026-11-30 | OH1v4 MSE gain miss (derived 11.35/10.63 vs fixed 3.99/3.93) had no why-task until the owner asked | theory, coordinator | none |
| FL5 | 2026-11-30 | node request ignored the gate's scoring pauses: 3 of 7 approved MSE arms could not run (owner: "This is a failure of planning right?") | coordinator | none |
| FL6 | 2026-11-30 | signed OH1v4_MSE code left staged ~50 min with no run active (owner: "things need to be staged immediately") | coordinator | none |
| FL7 | 2026-11-30 | proposals T-a/T-b/T-c held for the owner and not sent to audit; owner asked mainly for compute | coordinator | none |
| FL8 | 2026-11-30 | 9 optimizer differences listed unexplained with no task or request (R-S2; owner: "thats the secondary job of the knowledge directory") | knowledge | none |
| FL9 | 2026-11-30 | STATUS.json, PROGRESS.md, AUDIT_LOG.md stale since 11-29 (287 verdicts unlogged) | coordinator | none |
| FL10 | 2026-11-30 | theory admin passed R-H00 on P6 rev 7 with no effort stated (tm self-recorded role miss, P6_theory.md) | theory | none |
| FL11 | 2026-11-30 | code-auditor master's start prompt carried the closed master's signer id (code_auditor:cm); coordinator setup error | coordinator | none |
| FL12 | 2026-11-30 | a knowledge fork wrote a file with a shell heredoc after the Write tool refused it (reported by km) | knowledge | none |
| FL13 | 2026-11-30 | theory's R-H2b "cause found: the pool over-gains most directions" rested on a shadow-χ estimator whose median is 0 for any χ up to ~0.55 (tm retracted 14:30, MSEgap_theory.md); the coordinator relayed it to the owner as the diagnosis before any audit (charter §7: only audited results reach the owner) | theory, coordinator | none |
| FL14 | 2026-11-30 | am2's signing fork passed R-H0p on MSEgap rev 1 although the contract read the shadow estimator's median ≈0 (oh1.py:383–386) as χ≈0 (estimator taken for Theorem 12's χ); caught by tm (am2 self-report) | active, active proposer | none |
