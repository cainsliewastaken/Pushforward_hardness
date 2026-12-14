# BENCH.f2: knowledge role audit (job 20261214-030911_BENCH.f2_audit_eae7, 2026-12-14)

CONTRACT: bs_optimizer/active/inbox/2026-12-14_BENCH.f2.md, md5 a704ddace05b551430745230fed163f7 (checked on disk).
HEAD: 8456779. Read only; nothing run on a GPU. This fork wrote only this file.

QUOTE: bs_optimizer/active/inbox/2026-12-14_BENCH.f2.md | So the task is: not a measurement; a change to the swarm's own code.

RULINGS: no BEST_STEP §0–§1 ruling or §8 non-result is touched; no theory object enters.

## R-H0b (first): PASS
- Nothing is measured, and no state, trajectory, reading or baseline is made or remade. INDEX and ASSETS (the expert's copy plus the DF56–DF68 lines) hold no fact or asset about the field gate, re-signing or an exit=77 label.
- Existing code: node/swarm/pipeline.py:558 resign_others queues a review only; no re-sign record that rebinds installed_files is made or planned elsewhere. The change is carried by the coordinator follow-up 20261214-030854_D4.m1_followup_b16d, pending at this audit.
- Reused, not repeated: the m1_regress_r02 smoke (D4MSE_code.md:63) and the review job 20261214-030219_D4.m1_followup_7033, still running, with no RESIGN line in D4.m1_code.md.

## Facts checked against disk
- done.txt line 229 is the only d4m1 row: d4m1_smoke_cpu exit=77, 03:00:16, "installed file ... d4_onestep.py changed since install". bench/d4_onestep.py is cbef2c26. BENCH_code.md:240 holds the finding.

## Row
- R-H0b+: N/A (no estimator).
- R-H2: N/A (no R or definition).
- R-H11: PASS (no measurement claimed).
- R-H12: PASS (md5s, run label, job id, files and HEAD named). A refused run owes no knowledge fact.
- R-H14: PASS (new task, no earlier move).
- R-H15: N/A (no optimizer difference).
- R-S1: PASS. R-S2: PASS, with wording note 1.

## Non-blocking (wording; no round)
1. L34 "it passed on cbef2c26": what passed is the review smoke m1_regress_r02 on the D4.m1 path (L12), not the label d4m1_smoke_cpu, which has never run.
2. Change (b) removes a label from the task's runs: its done.txt row and log should stay, and a history event should record the removal, so the refusal stays traceable (unstart() already records one, node/swarm/run_task.py:40 onward). For the code audit of the swarm change.

## VERDICT (knowledge): pass
