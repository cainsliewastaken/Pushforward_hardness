# Machinery request: the post-job check brings back files the dispatcher removed, and fails the other jobs for it

Proposer: code role (propose_next job 20261214-000755_NONE_propose_next_b673; swarmd.py read at HEAD b251e1f, 2026-12-14).

## Why (decision value)
Next decision: whether audit, draft and follow-up jobs on open tasks can finish, or keep failing for files they did not
write (at 00:10:13 an MCOS audit and the LSORD draft went to held this way). Precision: exact (a job passes or it does
not). Effort: small (one rule and one test in node/swarm/, CPU only). Swarm machinery, not optimizer work.

## What happens
1. Job A runs and leaves a file in its write set.
2. Job B starts; its snapshot (`dirty_snapshot`) records A's uncommitted file.
3. A ends non-ok; `finish` calls `_restore_writes`, which moves A's untracked file to quarantine/A.
4. B is reaped. A is no longer running, so A's path is not in B's allowed set. The second loop of `post_job_diff`
   ("tracked files that were dirty before and are now clean") sees the file missing, copies it back from B's snapshot,
   records a violation and ends B as bad_form.

The loop does not test whether the file was tracked, or who removed it. `committed_since` (20f8543) does not cover it:
the file was never committed.

## Observed (SW = $SCRATCH/hn_logs/swarm)
| file (untracked, in the tree again) | writer, removed by dispatcher | jobs then blamed (alarms.log) |
|---|---|---|
| theory/inbox/2026-12-14_0003_propose-next_theory.md | 23a1, held 00:07:08 (copy in SW/quarantine) | a1ad MCOS audit (00:07:49); 97f4 LSORD draft, b673 (00:10:13) |
| closed/inbox/2026-12-14_0005_propose-next_closed.md | 9774, held 00:08:48 (copy in SW/quarantine) | 5124 MCOS audit, 97f4, b673 (00:10:13) |

Each file in the tree carries the mtime of its quarantine copy's original (00:06:11, 00:08:03; `copy2` keeps it).
Consequences: a job loses its result and pays a retry for another job's rejection; the rejected file returns to the
tree as an orphan that no job commits; the next job ending can be blamed again if anything removes it.

The dispatcher process (pid 989106) started 23:46:09, before 20f8543 was committed (00:07:00), so it may still run the
older code. That does not change this defect.

## Proposed fix (for the chat that maintains node/; jobs never write node/)
1. The restore loop never acts on a path that the dispatcher itself removed or restored. `_restore_writes`,
   `post_job_diff` and `clean_orphans` append `{path, time, by}` to one list in SW; the loop skips a path listed after
   the job's t0.
2. Also skip a snapshot path that lies in the write set of any job that ran during this job's life, not only of jobs
   running at reap time.
3. Once, at install: move the two files above to their writers' quarantine folders, and requeue the jobs held only
   because of them (5124, 97f4, if nothing else is against them).
4. Test: A writes an untracked file; B starts; A ends bad_form; B ends ok. The file stays absent and B is done. The
   test must fail on b251e1f.

## Not checked
- Whether other held bad_form jobs have the same cause; only the two files above were traced.
- Whether a running job can still be blamed through the first loop (porcelain) after the fix.
