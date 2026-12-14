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

## Followup on R18-R20 (job 20261213-233349_R18-R20_followup_776b, HEAD 7d5c93f; unaudited)
- **Still unheld.** ASSIGNMENTS.json and STATUS.json have no E24 or E25. Both exist only as proposed lines (active/gates/FOLLOWUP_2026-12-01.md L343-L344) with FOLLOW-UP lines at L440-L442. One request to active is filed with this job. closed/inbox/2026-12-13_2332_propose-next_closed.md covers the same missing entries across all E numbers; one answer can serve both.
- **R19 narrowed.** theory/THEORY.md L580 (E12 (d)): the default is no floor and no measurement is owed for the draw of F; draws of D, A and the batches are handled per contract. KG1's label correction (theory/inbox/merged/2026-12-01_1315_theory-admin_T6clip-and-E12floor.md, "What is knowledge fact") and the KG1 bullet of SUMMARY.md are for the merge.
- **R20 partly answerable from saved files.** `$SCRATCH/hn_logs/bso_D4/repro_r22/states/state_k150.pt` and `state_k500.pt` hold SOAP's `exp_avg` (read on CPU: keys and step counters only, 149 and 499). These are two of F22's six states; the counters show m before the call at k, so a contract checks the indexing against F22's (the files also hold that call's gradient `gB`). g_D is not saved there. The 2026-12-01 answer looked only at the D3 state folders.
- **R18.** Not rechecked beyond the assignment; whether solve iterates were saved is still unread.
- The R18-R20 bullets of SUMMARY.md stay REQUESTED.

PROPOSE: followup | R18-R20 | check E24/E25 and request the missing assignments; at merge, DF13 relabel (R17 explained) and SUMMARY bullets for R16/A3 and R17 | bs_optimizer/knowledge/inbox/2026-12-13_2331_propose-next_knowledge.md
