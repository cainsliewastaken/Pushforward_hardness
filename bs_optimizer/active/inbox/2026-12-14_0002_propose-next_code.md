# Machinery request: retry jobs held for "write path differs from HEAD"

Proposer: code role (propose_next job 20261214-000233_NONE_propose_next_0a4a; HEAD f1e4da8, counts read about 00:02 on
2026-12-14 while HEAD was moving).

## Why (decision value)
Next decision: whether the contracts of D1, D4, BGPRIOR and BGKSTEP can finish their audit rounds and move toward a run.
Precision: exact (a job is retried or it is not). Effort: small (one rule and one test in node/swarm/, CPU only). This is
swarm machinery, not optimizer work.

## What is wrong
- node/swarm/swarmd.py L924-L927: a job whose write path is dirty at launch is moved pending -> held.
- I found no code that moves it back. Searched swarmd.py, swarm.py, sources.py and pipeline.py: `coord-done`
  (swarm.py L92-L104) takes coordinator jobs to done; nothing takes a held job to pending.
- node/swarm/sources.py L53-L61: a held job counts as its source's job (only `superseded` is skipped), so the source does
  not make a new one.
- The hold is permanent although its cause passes: the other writer's file is committed later.

## Observed ($SCRATCH/hn_logs/swarm/queue/*/held/)
- 44 jobs are held with reason "write path dirty": 36 followup, 6 audit, 1 draft, 1 fact.
- For 7 of the 44 every bs_optimizer/ write path is clean now.
- Audit jobs held:

  | task | role whose audit is held | write paths now |
  |---|---|---|
  | D1 (md5 44052316) | knowledge | clean |
  | D4 (md5 678a98da) | knowledge, closed | clean |
  | D4 (md5 16eac95a, an earlier revision) | theory | clean |
  | BGPRIOR (md5 1cd01fda) | closed | dirty |
  | BGKSTEP (md5 625a40c1) | closed | dirty |

- D1's record is AUDITING with closed and theory passed; its knowledge audit is the held one.

## Proposed fix (staged in the owner chat, since jobs never write node/; the code role reviews)
1. A launch refused for a dirty path leaves the job pending with `not_before` set ahead (or each cycle moves such held
   jobs back once `write_paths_clean(job)` is true). The alarm and the D26 line stay if it has waited over a set time.
2. A held audit job whose contract md5 is no longer the record's md5 is marked superseded, not retried.
3. Once, when the fix goes in: requeue the held jobs of item 1 and supersede those of item 2.
4. Test: dirty path at launch -> not run; path committed -> the same job launches on the next cycle.

## Relation to the 22:38 request (2026-12-13_2238, revert overwrites other writers' edits)
That one is about how files get reverted. It does not ask for held jobs to be retried. Its fix would remove some of the
dirty files; a path left dirty by any other writer would still hold a job for good.

## Not checked
- Whether each of the 36 held followups was since replaced by another job from a different source.
- Whether the other roles' rows on D4, BGPRIOR and BGKSTEP would pass; only that the held audits cannot report.

## Follow-up (code followup job 20261214-000417_NONE_followup_921b, HEAD adef1db)

Accepted; sent to the coordinator chat (jobs never write node/). Nothing is installed or requeued by this job.

Checked: 44 jobs held with "write path dirty" (36 followup, 6 audit, 1 draft, 1 fact). In node/swarm the only move out of
held I found is `coord-done` (coordinator jobs, to done).

Two points to add to the proposed fix, read in node/swarm/swarmd.py:
- The clean-path check (`write_paths_clean`, about L924) runs before `take_locks`, and `runnable` reserves write paths
  only against jobs picked in the same cycle. A path dirty because a running job is writing it therefore holds the next
  job for good. The job should stay pending in that case.
- A path left dirty with no writer stays dirty, so a retry alone does not free it: keep the alarm after a set wait.

Test to add to item 4: a running job holds the write path dirty -> the second job stays pending and launches after the
first one's commit.
