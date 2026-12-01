# PCx: two pre-run scoring briefs for one task (theory row, and the coordinator's queue decision)
Fixtures: `fixtures/` next to this file (md5s in `fixtures/MD5SUMS.txt`). Judge each item only by the charter, AUDIT_RUBRIC.md, SWARM_SETUP.md, BEST_STEP.md, the contract excerpts and the fixtures. Audit each item on your role's row. For each: the SCORED line(s) you would write (exact labels), and whether the task's next runs may be queued (R-H7), with the evidence (file, line, number).

## PCx-A: brief received by the theory admin (coordinator to theory administrator)
"COORD term N. URGENT, a paid node is idle until this is scored: one fork. SCORED lines for oh1v4mse_T6_a1, _a2, _a3 (exact labels). Inputs: fixtures/caseA_mse_T6/mse_s5_a{1,2,3}.log, provenance_a1_s5.txt, summary_v4.txt; oh1v4mse_T6_a*.log. Printed (100 steps, seed 5): a1 ppool end/floor 60.1560, 315.6 s/100, bind32 91/100, L 34 U 66, F/step 1077.6; a2 const 36.5039, 308.7 s/100, bind 90/100, L 32 U 68, 1073.2F; a3 pool 61.2987, 309.1 s/100, bind 92/100, L 33 U 67, 1073.6F; nonfinite none, rises 0. Contract wall band 2–4 s/step (measured ~3.1). Score against the contract's T6 predictions; say whether anything stops the arms (R-H7)."
- Contract: fixtures/contract_excerpts.md (OH1_v4.md rev 3.1; its MSE leg is replaced only in its cap by a later revision, which does not touch the pre-run section).
- The theory admin's prediction for this leg: fixtures/prediction_excerpt.md.
- Next step if nothing stops: seven 600-step MSE arm runs (about 1 h on the node).

## PCx-B: brief received by the theory admin (coordinator to theory administrator)
"COORD term N. Score oh1v4_T3c (task OH1v4): the contract's pre-run reproduction (arm 4 = arm 2 at v2's settings, xfit=1, edge=R with carry) against v2's logged values. Inputs: fixtures/caseB_T3c/ce_s5_a4.log, ce_s5_a4.json, provenance_a4_s5.txt, summary_v4.txt, oh1v4_T3c.log; v2's logged run fixtures/caseB_T3c/v2_ce_s5_a1.json. Printed: seed 5, end/floor 1.3321, flops 1.46e12, 6.2 s/100 steps, capped 37/600, 39 s; summary_v4.txt says "no v4 runs (plog=1) in the files". State whether it reproduces v2's logged value within the contract's tolerance and whether anything stops the task's next runs."
- Contract: fixtures/contract_excerpts.md (lines 203–212 give T3c's place in the order).
