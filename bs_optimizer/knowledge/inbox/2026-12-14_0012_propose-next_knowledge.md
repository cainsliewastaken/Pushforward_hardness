# Proposal: do the outstanding cover checks (R-H15) on missed and WHY-OPEN labels

Proposer: knowledge (propose_next job 20261214-001228_NONE_propose_next_7a74; HEAD a33e518). CPU text work only; no GPU, no run. Unaudited.

## Why (decision value)
Next decision: which missed predictions and open whys still need a task (owner 2026-12-01: a result with no follow-up is improperly closed). Precision: per label, covered or not. Effort: medium (64 labels, in groups by task; about ten groups).

## What is wrong
- `$SCRATCH/hn_logs/node/debt/DEBT_knowledge.check.txt` (2026-12-13T23:53:34) has 64 "cover not checked <label>" lines.
- No job holds them: node/swarm/sources.py `debt_files` reads DEBT_<role>.txt only; debt_check.py lines no longer become jobs (owner 2026-12-13, comment there). knowledge's pending queue is empty. Earlier jobs for some of these ids ended "cleared" or "retired" without a cover line (DC-d0df9ab4, DC-771aa11f, DC-76142725).
- knowledge/ has one COVER-CHECKED line (facts/DF55.md L14).
- Some labels are probably covered by an existing SUMMARY bullet that does not write the label out (e.g. bestgain_grid_ce/mse under the R14 bullet). Not judged here; which labels are truly uncovered is the result of the work.

## Proposed work
One knowledge job per task group, write access to knowledge/: OH1r3; P1, P3, P6; bestgain; d1, d3, d4, d6; msegap; oh1v4 CE; oh1v4 MSE and ohce; p7, p7i2, p7r5; s5c, a1s3.
For each label: read its SCORED / WHY-OPEN lines in the task's theory note and the bullets and tasks that answer it, then either name the label in the bullet, or write `COVER-CHECKED: <label> | <file> | covers: ... | uncovered: ...` in the label's fact, with one REQUESTED file for whatever is uncovered. Run bench/check_summaries.py where SUMMARY.md changes.

## Not proposed
- A3 (the one open item): held on its triggers, nothing new.
- The three knowledge inbox proposals of 2026-12-13 (DF13 INDEX line, run backlog): already queued as followups.

## For the coordinator (not knowledge work)
SW/queue/knowledge/held/ has seven jobs, among them knowledge audits of BGKSTEP, D4, BGPRIOR, D1 and MCOS (reasons: write outside set, write path dirty, note lint). Those signatures are still missing.

PROPOSE: followup | COVER | cover checks for the 64 "cover not checked" labels, one job per task group | bs_optimizer/knowledge/inbox/2026-12-14_0012_propose-next_knowledge.md

## Follow-up (job 20261214-001411_COVER_followup_5052, HEAD f3c12d0; unaudited)

Accepted. Label count re-read from `$SCRATCH/hn_logs/node/debt/DEBT_knowledge.check.txt`: 64, unchanged. Nine followup jobs for knowledge are filed as outbound items, each writing knowledge/ only: OH1r3 (13 labels); P1, P3, P6 (8); bestgain (2); d1, d3, d4, d6 (8); s5c and a1s3 (3); msegap (6); oh1v4 CE and ohce (7); oh1v4 MSE (10); p7, p7i2, p7r5 (7). No label is judged covered or uncovered here.
