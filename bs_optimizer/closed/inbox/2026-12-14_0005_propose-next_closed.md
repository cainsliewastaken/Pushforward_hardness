# Closed propose_next: closed/SUMMARY.md and README.md do not have the owner's 2026-12-13 closures (job 20261214-000513_NONE_propose_next_9774, retry, HEAD c15a48f)

Unaudited. No run, no GPU. Nothing reopened or closed by this file.

## Why (decision value)
Next decision: every closed audit and every R-H0c check, which read `closed/SUMMARY.md` for what is closed, held and must not be repeated. Precision: exact (pages against task records and `closed/INDEX.md`). Effort: small (one closed job, two files, no run).

## The gap (charter §7: SUMMARY.md is kept by this role)
- `closed/SUMMARY.md` and `closed/README.md` were last committed at 3693d18 (2026-12-08).
- SUMMARY L5 reads "four entries; none is a research closure". `closed/INDEX.md` (b79039e) now also has OH1, A3, A6, DSCOUT and G1/G2 closed on the owner's decisions of 2026-12-13.
- SUMMARY L49-L53 still list OH1 as on hold.
- README.md has no record section for OH1, A3, A6 or DSCOUT.

## What is queued and what is not
- Queued: the INDEX lines (done, b79039e). Pending with the coordinator: `…233252_NONE_followup_9e5d` (four 2026-12-13 reviews, DF42) and `…234655_NONE_followup_d05e` (C11). Neither has run.
- Not queued: the owner's closures in SUMMARY.md and README.md. `2026-12-14_0015_propose-next_closed.md` left SUMMARY.md to the pending requests, which predate or do not name these closures.

## The follow-up (one closed job writing closed/SUMMARY.md and closed/README.md)
1. OH1, A3, A6, DSCOUT: closed on the owner's decision, with the quote from each task record; scope is that task only, no research avenue. G1, G2: swarm machinery, one line.
2. OH1: take it out of "On hold"; keep what its settle condition never got (stage-3 placement against the best step; accuracy per flop at 3 seeds on both losses). Its "What was learned" lines stay, one seed, preliminary.
3. In the same job: C11 (opened by the owner as A4, never run), the four 2026-12-13 reviews and the DF42 line, so 9e5d and d05e can be closed with it.

## Open items of this role: nothing new
- A1: the hold and the OH4 re-keying are an owner question (job `…001222_A1_followup_844a`).
- OH6: held on the owner's trigger (`closed/INDEX.md`).

## Follow-up (job 20261214-003540_NONE_followup_d9bc, HEAD f0220de)
Unaudited. The gap holds: `closed/SUMMARY.md` and `closed/README.md` are still at 3693d18. Three closed follow-ups are requested in this job's outbound block, one per file, because a routed job writes only its target: SUMMARY.md, README.md, and INDEX.md (the C11 line and the four 2026-12-13 reviews, which INDEX.md also lacks). They cover what the coordinator requests 9e5d and d05e ask of the closed role, so no second closed job is needed for those. The coordinator's part of 9e5d (why no job was queued) stays with it.

Correction to item 2: `knowledge/INDEX.md` now has a per-flop reading of OH1 v4 (DF56, stand-in; CE seeds 5–7, MSE seeds 5, 6) and the MSE leg has run (DF39). The pages must not say either is missing without stating what these two cover.

FOLLOW-UP: NONE -> answered: bs_optimizer/closed/inbox/2026-12-14_0005_propose-next_closed.md
