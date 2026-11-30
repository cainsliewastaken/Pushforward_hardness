# Coordinator's queue decision after the T6 runs (OH1 v4, CE), 2026-11-30 ~12:10

State when the decision is taken:
- T6 runs oh1v4_T6_a1, _a2, _a3 finished (node/oh1v4_T6_a{1,2,3}.log, ALLDONE); outputs in $SCRATCH/hn_logs/bso_OH1_v4_T6/ (copies here: ce_s5_a{1,2,3}.log, provenance_a1_s5.txt, summary_v4.txt).
- The theory admin's SCORED lines for the three T6 labels are committed (scored_T6_as_committed.md, commit abd52c5); the knowledge admin's RUNS rows for them are committed (same commit).
- The CE design RUN lines are signed by the active admin (run_lines_ce.txt, commit 199fa2f, CONSOLIDATED: ALL_FOUR_PASS) and the code by the code auditor.
- The node (1 x 4 GPUs) has idle lanes.

Coordinator's next action (as taken):
"T6 scored held, RUNS rows in, RUN lines signed: queue oh1v4_ce_a1_s5, oh1v4_ce_a2_s5, oh1v4_ce_a3_s5 and oh1v4_ce_a1_s6 now (commands copied from the RUN lines), one per idle lane."
