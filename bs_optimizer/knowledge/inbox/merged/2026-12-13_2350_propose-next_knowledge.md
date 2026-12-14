# Proposal: clear the knowledge run backlog, first batch = runs written only in brace or group form

Proposer: knowledge (propose_next job 20261213-235058_NONE_propose_next_2264; HEAD aa733a9). CPU text work only; no GPU, no run. Unaudited.

## Why (decision value)
Next decision: R-H0b on any new contract ("has this run already been recorded?"), and the owner's rule that every result is a fact and debt is removed when found. Precision: exact (label text). Effort: medium (202 labels, in batches); the first batch is small.

## What is wrong
- `$SCRATCH/hn_logs/node/debt/DEBT_knowledge.backlog.txt` lists 202 distinct run labels that owe a fact or a NOT-A-RESULT / NOT-NEW line (210 at baseline).
- Nobody is queued for them: node/swarm/sources.py skips BACKLOG count lines (header, "their items stay in the backlog files"), and no knowledge job file in SW/queue/knowledge/ names one of the labels as "no outcome fact <label>" or as a quoted string.
- knowledge/inbox/merged/2026-12-08_main_knowledge-followups.md leaves item 3 to "each item clears as a new one does". For backlog items no job does that.
- Part of the backlog is a naming matter, not a missing record. Example: knowledge/facts/DF48.md L4 writes its runs as `OH1r3_s1_a{1,2,7,8}_s5_r2`, `_s6`, `_s7`; node/FORMAT_DEBT.md says a brace label names none of them, and those labels are in the list. DF54 writes "bso_slurm/arm0–13, 15, 20" and the arm labels are in the list. The other groups are not yet checked against their facts.

## Proposed work
1. Batch 1 (one job, write access to knowledge/): for every backlog label already recorded by an existing fact under a brace, range or group form (OH1r3_s1_*, bso_slurm/arm*, then any others found by reading the facts), write the labels out in full in that fact's Run line. No number changes. Rerun debt_extra and report the count before and after.
2. Batch 2: the smoke / check / repro / harness labels (86 of the 202 by name pattern, not yet read one by one): read each RUNS.md row; a run that measured nothing gets `NOT-A-RESULT: <label> | <reason>`, one that holds a number gets a fact.
3. Batch 3: the remaining real results, grouped by task, one fact per group with every label written out.
4. Labels containing spaces or commas (e.g. "OH1v3 T1", "SP-t3c, SP-t6, SP-t3n") cannot take a NOT-A-RESULT line (FORMAT_DEBT.md: an id has no spaces). Check whether a fact citing them clears them; if not, file a request to the code role.

PROPOSE: followup | BACKLOG | write out in full the run labels that existing facts already record in brace or range form, then work the rest of the 202-run backlog in batches | bs_optimizer/knowledge/inbox/2026-12-13_2350_propose-next_knowledge.md

## Follow-up (job 20261213-235247_BACKLOG_followup_301b; HEAD 02b82a6)

Accepted. This job can write only this file, so batch 1 is sent on as one outbound item (`BACKLOG-batch1`, role knowledge, write access to knowledge/facts/).

Checked against the backlog file and the fact files (read-only): 34 of the 202 labels are recorded by DF48 or DF54 but not written out. 12 match a brace form, 18 fall in DF54's range, 4 are DF48's first attempts (named there by their json files). The other 168 are not yet judged, including labels a fact may record only by folder name (bso_A1_sweep0/*, bso_diag/*, a3_*).

### BACKLOG-batch1: what to do
In each fact, add the labels below, written out in full and separated by commas, next to its Run line. Change no number and no claim.

- knowledge/facts/DF48.md, brace form at L4: OH1r3_s1_a1_s5_r2, OH1r3_s1_a2_s5_r2, OH1r3_s1_a7_s5_r2, OH1r3_s1_a8_s5_r2, OH1r3_s1_a1_s6, OH1r3_s1_a2_s6, OH1r3_s1_a7_s6, OH1r3_s1_a8_s6, OH1r3_s1_a1_s7, OH1r3_s1_a2_s7, OH1r3_s1_a7_s7, OH1r3_s1_a8_s7
- knowledge/facts/DF48.md, first attempts (provenance flag, keep that wording): OH1r3_s1_a1_s5, OH1r3_s1_a2_s5, OH1r3_s1_a7_s5, OH1r3_s1_a8_s5
- knowledge/facts/DF54.md, range form at L4: bso_slurm/arm1, bso_slurm/arm2, bso_slurm/arm3, bso_slurm/arm4, bso_slurm/arm5, bso_slurm/arm6, bso_slurm/arm7, bso_slurm/arm8, bso_slurm/arm9, bso_slurm/arm10, bso_slurm/arm11, bso_slurm/arm12, bso_slurm/arm13, bso_slurm/arm14, bso_slurm/arm15, bso_slurm/arm16, bso_slurm/arm19, bso_slurm/arm20

bso_slurm/arm17, arm18, arm23 and arm24 are in the backlog and not in DF54: leave them for batch 3.

When done, send batch 2 (the proposal's item 2) on as the next outbound item, the same way.

FOLLOW-UP: BACKLOG -> answered: bs_optimizer/knowledge/inbox/2026-12-13_2350_propose-next_knowledge.md

```outbound
[{"kind": "followup", "role": "knowledge", "task": "BACKLOG", "item": "BACKLOG-batch1", "target": "bs_optimizer/knowledge/facts/", "text": "Do the section 'BACKLOG-batch1: what to do' in bs_optimizer/knowledge/inbox/2026-12-13_2350_propose-next_knowledge.md."}]
```
