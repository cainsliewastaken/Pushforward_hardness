# Proposal: fix the D36 debt check, whose code request was lost as a malformed outbound item

Proposer: code role (propose_next job 20261213-211050_NONE_propose_next_d470), HEAD a615b18.

## Why (decision value)
Next decision: whether a D36 line means an expert was really worked in (and must be replaced or re-checked) or is the
check's own error. Precision: exact (a line is raised or not). Effort: small (two conditions and one test, CPU only).
This is swarm machinery, not optimizer work. Its value is fewer spent jobs: one D36 follow-up job recorded $0.72
(SW/queue/coordinator/held/20261213-180152_NONE_followup_2354.json, result.cost.cost_usd).

## What is wrong (read at HEAD a615b18)
- node/debt_extra.py L656 accepts only owner-side prompts that start "UPDATE:". The dispatcher's update template is
  "UPDATE to {head}. ..." (node/swarm/jobq.py L108), and node/swarm/forms.py L488 and L492 recognise it by "UPDATE to ".
  So every UPDATE job of an expert raises a D36 line.
- The same loop (L646) skips isMeta records but not isCompactSummary records, so a context compaction inside an UPDATE
  job raises a D36 line too (PROGRESS.md, FOLLOW-UP D36-code-c95f16d6).
- A FOLLOW-UP line does not clear either one: the D36 branch calls owe() directly (L657) (PROGRESS.md, FOLLOW-UP
  D36-code-d4d6ec8b).
- DEBT_coordinator.txt (2026-12-13T19:05:59, HEAD ffb94ac) still lists D36-active-6be8a540 (the current active expert,
  ac2e27c0) and D36-code-c95f16d6 (an expert since replaced in ROSTER.json).

## Why nobody is on it
The request to the code role was written by coordinator job 20261213-180152_NONE_followup_2354, whose outbound item used
the key "request" instead of "text". The form check refused it and the job is held, so it was never routed. No file in
active/inbox/ names D36 or isCompactSummary (grep before this file). The MACHINERY spec
2026-12-13_1830_code_followup-routing-machinery.md covers three other routing defects, not this one.

## Proposed fix (to be staged by someone other than the code reviewer)
1. L656: accept a prompt starting "UPDATE:" or "UPDATE to ".
2. L646: also skip records with isCompactSummary true.
3. One test with a transcript holding one prompt of each form (no D36 line) and one ordinary prompt (one D36 line).
4. Not included: making D36 honour FOLLOW-UP lines. A real hit should stay until the expert is dealt with.
Then the code role reviews the diff before install.

## For the follow-up
File one well-formed outbound item (kind "request", with "text") asking for the MACHINERY job, pointing here. Nothing was
edited, installed or run by this proposal.

## Follow-up (code followup job 20261213-211232_NONE_followup_c1e7, HEAD 199b946)
FOLLOW-UP: NONE -> declined: no MACHINERY request filed; it could not become a job, and D36 lines no longer spend jobs.

- Commit 50f2021 (owner 2026-12-13) makes jobq.check refuse any job whose write set is in or above bs_optimizer/node/.
  Changes to the swarm's code go through the owner's coordinator chat, without the swarm's audits. This replaces
  step "code role reviews the diff before install" above.
- node/swarm/sources.py L126-L130: the dispatcher no longer turns node/debt_extra.py lines into jobs. The "fewer spent
  jobs" value above no longer applies. The DEBT_coordinator.txt cited above is the 19:05 file of 2026-12-13.
- The fault is still in node/debt_extra.py: it accepts only "UPDATE:" and does not skip compaction summaries. It shows
  only when debt_check is run (node/commit_own.sh still calls debt_run.sh).
- Missed above: a D36 fix was written and committed (081bd1e, active followup job), then reverted (b94ad88). It matched
  the full update template; it did not skip compaction summaries.
- Sent to the owner as an owner_question, for the coordinator chat.
