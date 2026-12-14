# Proposal: bring knowledge's gap records up to date with the 2026-12-01 answers (R16/A3, R17, R18-R20)

Proposer: knowledge (propose_next job 20261213-233110_NONE_propose_next_0939; HEAD f048618). CPU text work only; no GPU, no run. Unaudited.

## Why (decision value)
Next decision: which unexplained differences still need a task. knowledge/SUMMARY.md reads R16 and R17 as unanswered, and no assignment holds R18-R20. Precision: exact (file text). Effort: small (one fact, a few bullets, at most one outbound request).

## What is wrong
1. **A3 / R16.** The answer of record holds A3 stage 2a with triggers T-R16a and T-R16b (active/inbox/2026-12-01_1340_active-admin-am4_followup-answers.md L32-L36). closed/TRIGGERS_2026-12-01.md section 4 gives triggers (a)-(c). The R16 bullet of knowledge/SUMMARY.md (L67) cites neither set and still ends REQUESTED, "no task covers it". The two sets differ, so the bullet should name both or ask active which one holds.
2. **R17.** The same answers file (L38-L42) explains the seed-6 bias_lw gap: row masking, two definitions of one readout, both logged values reproduced. knowledge/facts/DF13.md still says "unexplained" (L6), "Open" (L9), and states no definition label. The label is owed to knowledge (FU-K17, E3; active/gates/FOLLOWUP_2026-12-01.md L320).
3. **R18, R19, R20** (knowledge's own requests). The answers file marks them ASSIGNED, E24 (R18, R19) and E25 (R20) (L43-L49). Neither E24 nor E25 appears in active/gates/ASSIGNMENTS.json or STATUS.json (grep, 2026-12-13), so as recorded nobody holds them. R15's E23 has the same gap and is left out: the closed role has a followup on it (commit 9cf5fff).

## Proposed work
- This followup: check E24/E25 again; if still absent, file one outbound request to active to open them or decline them with a reason. The bullets stay REQUESTED until then.
- At the merge of this file: rewrite DF13 in place (cause of the seed-6 gap; match_mse drops the whole NaN-gw row, oh1v4_summary.py keeps sig2/nu2; status explained) and its INDEX.md line; remove the R17 bullet as explained [DF13]; make the R16 bullet cite its held triggers; run bench/check_summaries.py before the commit.

PROPOSE: followup | R18-R20 | check E24/E25 and request the missing assignments; at merge, DF13 relabel (R17 explained) and SUMMARY bullets for R16/A3 and R17 | bs_optimizer/knowledge/inbox/2026-12-13_2331_propose-next_knowledge.md
