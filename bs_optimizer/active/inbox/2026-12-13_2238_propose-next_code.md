# Machinery request: the dispatcher's write-set revert overwrites other writers' edits (observed)

Proposer: code role (propose_next job 20261213-223857_NONE_propose_next_48b1, attempt 2, HEAD 84bc276).

## Why (decision value)
Next decision: whether record files can be committed or edited while jobs run, and whether a "wrote outside its write
set" refusal means the fork did it. Precision: exact. Effort: small (one function and two tests in
node/swarm/swarmd.py, CPU only). This is swarm machinery, not optimizer work; it protects recorded results.

## Observed
- bs_optimizer/PROGRESS.md was committed by another writer at 22:39:30 on 2026-12-13 (d0a40bd), while attempt 1 of
  this job ran (22:39:02 to 22:40:40). At 22:40:40 attempt 1 was refused for writing that file and it was "reverted"
  (alarms.log line 158). The revert put the start-of-job copy back over the committed text.
- The worktree still holds that old copy: `git diff --numstat` gives 11 added, 6 removed. Committing the file as it is
  would undo d0a40bd's entry.
- A plain `git checkout` is not safe either: the worktree copy has FOLLOW-UP lines (D36, D30, DC-93837957) that HEAD
  does not. The owner chat should merge the two: HEAD's entry plus those lines.
- Same pattern earlier: alarms.log lines 129-149 (six follow-up jobs refused for PROGRESS.md, TRIGGERS and others, one
  of them listing node/swarm/forms.py and sources.py). Code follow-up 20261213-183348_NONE_followup_f494 reports that a
  real edit of its own to forms.py was lost with a refusal.

## Cause (read in node/swarm/swarmd.py, `post_job_diff`, L316-L360)
1. A file dirty at job start is snapshotted. If its bytes differ at job end and it is outside the write sets of this
   job and of jobs still running, the snapshot is copied over it, even when the change was committed by someone else.
2. Any change after job start to a file outside those sets is charged to this job, whoever made it (`git checkout`,
   or deletion if untracked).

## Already asked, not acted on
Defect (2) of the item quoted in f494 is cause 2. That job is held (refused by the same check). Cause 1, which loses
committed content, I found in no request.

## Proposed fix (staged in the owner chat, since jobs never write node/; the code role reviews)
1. Never restore or `git checkout` a file on a tree diff alone. Take what the fork wrote from its own tool calls (its
   transcript or the guard log) and revert only those.
2. Until then: leave a changed file the fork did not write, and keep the job's result.
3. Tests: (a) file dirty at start, committed by another writer during the job: content stays, job accepted;
   (b) another writer's uncommitted edit during the job: same.
4. Until fixed, commit or edit the dirty files under bs_optimizer/ only when no job is running (nine besides
   PROGRESS.md; each differs from HEAD by added lines only).
