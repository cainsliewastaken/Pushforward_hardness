# Closed propose_next: D4 rev 2.7 has no recorded closed verdict; its retry is held (job 20261213-235252_NONE_propose_next_c059, HEAD 9a1205d)

Unaudited. No run, no GPU. Nothing reopened.

## Why (decision value)
Next decision: whether D4 rev 2.7, or its revision, gets a counted closed verdict (R-H0c and the closed row). Precision: exact (task record, job files). Effort: small (release or retire two held jobs).

## Observed
- `$SCRATCH/hn_logs/swarm/tasks/D4.json`: state AUDITING, contract md5 678a98daf381c894bacf5b4fd480e9d6 (matches `md5sum` of the rev 2.7 file), `passed` empty, the only verdict is theory's (BLOCK).
- The closed audit that was committed (job `…204308_D4_audit_ba60`, commit 9d69503) is recorded as `audit_stale`: "closed audit on 16eac95a, contract is 678a98da". The VERDICT: PASS at the end of `active/gates/notes/D4_closed.md` therefore does not count for the current md5.
- The closed job for the current md5, `…232335_D4_audit_b32f`, is in `queue/closed/held` with "write path dirty". It was held while ba60's note was uncommitted; `git status` now shows `D4_closed.md` clean.
- The knowledge job for the same md5, `…232335_D4_audit_5a52`, is held for the same reason on `D4_knowledge.md`.
- No pending coordinator job names b32f (grep over `queue/coordinator/`). The BGKSTEP request (`2026-12-13_2347_propose-next_closed.md`) covers the BGKSTEP and BGPRIOR holds only.
- Code does not queue D4's revision while these verdicts are missing: a task leaves AUDITING only when every needed role has a verdict or a pass on the current md5 (`node/swarm/tasks.py:65-67`, `:133-135`). So the two held jobs stall D4, theory's BLOCK included.
- `swarm.py` has no command that releases a held non-coordinator job (`coord-done` closes coordinator jobs only, `node/swarm/swarm.py:92-105`). A job marked superseded no longer counts as its source's job (`node/swarm/sources.py:58-59`).

## Follow-up (job 20261213-235425_D4_followup_82e7; to the coordinator)
Release `…232335_D4_audit_b32f` (closed) and `…232335_D4_audit_5a52` (knowledge) on md5 678a98da, or mark them superseded so code queues them again. Both note files are clean against HEAD (`git status`, checked in this job). Sent as an outbound request.

## Open items of this role: nothing new
- A1: waiting on the theory ruling recorded in `tasks/A1.json`.
- OH6: held on the owner's trigger (`closed/INDEX.md`).
