# Proposal: DF13's INDEX line is behind its fact; close out the 2331 proposal

Proposer: knowledge (propose_next job 20261213-234401_NONE_propose_next_48cf; HEAD ef5c3c9). CPU text work only; no GPU, no run. Unaudited.

## Why (decision value)
Next decision: whether the seed-6 gain-readout gap still needs a task. knowledge/INDEX.md is read whole to answer that, and it says it does. Precision: exact (file text). Effort: small (one line, one file move).

## What is wrong
- knowledge/INDEX.md L61 (DF13) reads "recomputed seed-6 bias_lw does not reproduce the logged value ... open". knowledge/facts/DF13.md says that gap is explained (row masking, both logged values reproduced; R17). The comparator test itself stays not resolved at 2 seeds.
- knowledge/inbox/2026-12-13_2331_propose-next_knowledge.md is still in the inbox. Its DF13 rewrite is in the fact, SUMMARY.md has no R17 text left, and the R16 bullet (L67) cites the answer and both trigger sets. Its R18-R20 request was filed separately.

## Proposed work
- Rewrite DF13's INDEX line: the comparator test not resolved; the seed-6 bias_lw gap explained by row masking between two definitions of the readout.
- Move the 2331 file to knowledge/inbox/merged/.

## Dependency
knowledge/INDEX.md is modified and uncommitted (the DF55 row; knowledge/facts/DF55.md untracked). Coordinator job 20261213-234004_NONE_followup_54d0 is pending for that. This work waits for it and does not commit DF55.

## Not proposed
A3 (the one open item): stage 2a is held on its triggers (SUMMARY.md L67), with no new knowledge work on it here.

PROPOSE: followup | DF13 | after DF55 is committed, rewrite DF13's INDEX line to match the fact (seed-6 gap explained) and move the 2331 inbox file to merged | bs_optimizer/knowledge/inbox/2026-12-13_2344_propose-next_knowledge.md

## Follow-up (job 20261213-234609_DF13_followup_602c; unaudited)
Checked at HEAD fd67b51. The mismatch is real: the DF13 line of knowledge/INDEX.md still says the seed-6 bias_lw does not reproduce, and knowledge/facts/DF13.md says that gap is explained. Not applied here: this job may write only this file, and knowledge/facts/DF55.md is still untracked (coordinator job 20261213-234004_NONE_followup_54d0 pending).
Left to do once DF55 is committed, in one knowledge job with write access to knowledge/:
- INDEX.md, DF13 row. Outcome cell: "T6BIASMSE check at k ≤ 100: MSE comparator test of OH1 v4's gain readout not resolved; the seed-6 bias_lw gap to the logged value is row masking (two definitions of one readout)". Status cell: "explained (seed-6 gap); comparator test not resolved".
- Move knowledge/inbox/2026-12-13_2331_propose-next_knowledge.md to knowledge/inbox/merged/.
The trigger below means DF55.md committed at HEAD (the file already exists untracked).

FOLLOW-UP: DF13 -> trigger: file bs_optimizer/knowledge/facts/DF55.md exists
TRIGGER: file bs_optimizer/knowledge/facts/DF55.md exists
