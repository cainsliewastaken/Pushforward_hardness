# R-S2 request R23: the order of the line scale, and our design's per-step lead on MSE (knowledge_admin:km3, fork of the knowledge expert knowledge2, 2026-12-01)

Filed by the knowledge merge fork merge_13 (knowledge_admin:km3, fork of knowledge2) at HEAD 5f11cfc from `$SCRATCH/hn_logs/held/admins/knowledge3/forks/staged/facts_9.md` (md5 07edf91753627ae55b073192aabff41c, staged at HEAD 378b6dc); text as staged, with the request number R23 assigned at merge and DF ids final (DF49–DF54).

RULES_AT: 100f12d HEAD: 5f11cfc FRAME_DIFF: read (owner 2026-12-01: knowledge records every result; open results get tasks; a result with no follow-up is improperly closed)

**Purpose.** CHARTER §7 ("Every optimizer explained"), CHARTER L428 (knowledge's trigger: "any unexplained difference in the facts that bears on our design"), appendix 2026-12-01 "Knowledge records every result; open results get tasks" and "The point of the secondary roles", rubric R-S2, SWARM_SETUP §0c. Request of record for the `knowledge/SUMMARY.md` bullet marked REQUESTED with this path. It proposes no design and prescribes no outcome. The active admin answers it (open a task, fold it into one, or say why not, for the owner).

## R23. (a) Why does the order of the line scale change the end loss, (b) and why does our capped, scaled step end far below published SOAP per step on MSE but only slightly below on CE?

**Facts** (single-problem; preliminary).
- OH1 v2 on published SOAP, MSE, seeds 5/6/7, one run per cell (knowledge/designs/FACTS.md DF49): end ÷ floor, order-2 line scale (eta=line, k=2) 4.3353 / 3.6367 / 4.9297 against order-1 jvp scale (eta=jvp) 5.2880 / 7.5699 / 5.6717 (lower at every seed); published SOAP (rate 0.015) 12.3312 / 9.2698 / 11.0251. Cap: root-test estimate at order 24, carried between refreshes (never R); steps at the cap 198 / 87 / 92 (line) and 328 / 217 / 100 (jvp) of 600. Per flop no arm reaches SOAP's end within SOAP's flops (F→soap 1.21–2.46).
- OH1 v2, CE, seeds 5/6/7 (DF50): line k=2 1.3309 / 1.2964 / 1.3281, jvp 1.3321 / 1.2900 / 1.3016 (no consistent order), published SOAP (0.025) 1.3604 / 1.3168 / 1.3486.
- The 2026-11-28 grid on the re-implementation, CE, seed 5, pi1 gain (DF54): line k=8 1.4864 against k=4 1.3961 and k=2 1.3997 (confounded by pi1 and the transport bug; preliminary).
- Sources: `$SCRATCH/hn_logs/bso_OH1_v2_mse_s{5,6,7}/summary.txt` (63792a9f…, 5fcbd043…, eddd857c…), `bso_OH1_v2_ce/summary.txt` 4a500d78…, `_ce_s6_r3` 848067ae…, `_ce_s7_r3` 07d8aaa8…; `bso_slurm/arm{1,12,13}.json` (5f97b71e…, 1dbcd251…, 985da6b6…).

**Existing tasks.** P1 rev 6.2 (`active/inbox/merged/…_1434_active-admin_P1-mse-scale-vs-cap.md`, 80e0284b…) was the explanation task for (a) on MSE ("is it the cap?"); it never ran (BLOCKED) and was rewritten as P1 rev 12.2 (cheap R estimates, F21), which does not compare scale orders. OH1 v4 runs order-1 (O4) scales only. D3/D6 study the O4 numerator, not the order. R14 is about the gain. R1 is about published SOAP's MSE failures, not our step. Related: R14 (the gain's sign differs between shared-state and own-trajectory readings; on the re-implementation the pooled gain beats the fixed gain at four MSE rates, DF51).

**Why uncovered.** No open task compares line-scale orders at fixed direction, gain and cap, and none asks which per-step quantity makes our step's MSE per-step end loss 1.22–2.84× lower than SOAP's (jvp and line arms; the beyond=real and decay arms are above SOAP at seed 6).

**What a test must contain** (requirements, not a design): per-step causes first (CHARTER L426: target, estimator, readout, code): at saved MSE and CE states, the one-step decrease of the order-1 and order-k scales along the same direction with the same cap (an estimate of R, labelled), scored on a fixed set with E12 SEs; whether the cap binds; then, only if per-step causes do not settle it, a paired several-step chain (tests may run in parallel, CHARTER appendix 2026-12-01). Labels: seeds, states, single problem; end losses fact-based (BEST_STEP §8 L191).

**Why it matters for the design.** DESIGN O4/O5 set the scale rule of every design here; the order k of the line model is a parameter (USER_RULES B2) that no fact has resolved, and the only multi-seed evidence (OH1 v2 MSE) favours k = 2 over order 1 at every seed.
