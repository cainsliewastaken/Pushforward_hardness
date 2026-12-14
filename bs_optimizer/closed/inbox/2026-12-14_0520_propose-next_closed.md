# Closed propose_next: SUMMARY.md omits three held or kept-closed items that INDEX.md lists (job 20261214-052056_NONE_propose_next_9b75, HEAD 02fc3543)

Unaudited. No run, no GPU. Nothing closed, reopened or moved by this file.

## Why (decision value)
Next decision: whether a later task that asks the same question as one of these three is opened again. Charter §7 has `closed/SUMMARY.md` hold what was tried, learned and must not be repeated, and it opens with "Read this page instead of every file in `closed/`". Precision: the three items and their revive conditions. Effort: small (one edit of two closed files; no run).

## The gap
`grep -nE "LSORD|R15|RUN\.u3|RUN\.u5" closed/SUMMARY.md` returns nothing (read 2026-12-14 about 05:23).
- R15 (FU-K15b), on hold: in `closed/INDEX.md`, absent from the summary.
- LSORD.u1, on hold: in `closed/INDEX.md`, absent from the summary.
- RUN.u3, kept closed with revive conditions (commit 54b318c4 added the index line only): absent from the summary, whose list of single open questions is headed 2026-12-13.
- The summary's line "OH1v5, A1-T-rootlin and P7 are also on hold" names neither R15 nor LSORD.u1.

The LSORD.u1 index line also does not record that task RUN.u5 asked the same open cause again on 2026-12-14 with no new fact and left it on hold (`theory/THEORY.md` L704; `theory/inbox/RUN.u5.md`, which asks for the knowledge record to point to that line). Without it a third pass can be opened (R-H14).

## Proposed work (one closed follow-up job)
1. `closed/SUMMARY.md`: add R15 and LSORD.u1 under "On hold", and RUN.u3 under the reviews of single open questions, each with its revive condition as `closed/INDEX.md` states it and the fact ids of its record; no new numbers. Run `bench/check_summaries.py`.
2. `closed/INDEX.md`, LSORD.u1 line: add "asked again by RUN.u5 (2026-12-14), no new fact, stays here". No change of state or revive condition.
3. Skip whatever a closed job has already done by then.

## Looked at, nothing proposed
- A1: auditing. DF78 (A1 operator classes, one seed) meets no hold's condition that I found.
- OH6: on hold; I found no record that meets the owner's trigger.
- OH2, OH3: they wait on D6 rev 4.8, signed and queued behind S5COMMON, which is running.
- OH5, OH1v5, CR56: they wait on BGPRIOR, which is running. P7 waits on P7i2 (signed). R15 waits on BGKSTEP (running).
- RUN.u2 (done 05:18): the other half of DF74's open item is task RUN.u1, so no new hold line.

PROPOSE: followup | LSORD.u1 | add the missing R15, LSORD.u1 and RUN.u3 entries to closed/SUMMARY.md and note RUN.u5's repeat pass on the LSORD.u1 line of closed/INDEX.md | bs_optimizer/closed/inbox/2026-12-14_0520_propose-next_closed.md

## Follow-up (job 20261214-052335_LSORD.u1_followup_892f, HEAD 5abba36b)

This job may write only this file, so the two canonical edits are routed as closed follow-up jobs. Text to apply follows.

### For `closed/SUMMARY.md`
Under "Reviews of single open questions" (date in the heading: 2026-12-13 and 2026-12-14):

- **RUN.u3, kept closed with revive conditions:** where SOAP's tuned CE rate sits against the line optimum along its own run; no single multiple of the tuned rate is at the line optimum at all states of the run (preliminary, saved states), and why the end loss picks that rate stays open; it revives if a design contract takes a rate or schedule from a reference's tuned rate or chooses one over a training run, or if R15 or R8 revives (R15 has, so the question goes with that task) [DF75].

Under "On hold, and what would settle each":

- **R15 (FU-K15b), why SOAP's tail steps at their one-step line optimum raised the end loss (the open part):** on hold, not a closure, nothing run for that part; its revive condition (task BGKSTEP state INSTALLED) was met on 2026-12-14, so active writes the contract or declines it with a reason [F16, F17].
- **LSORD.u1, why the order-2 line-scale arm ends lower per step than the order-1 jvp arm on MSE:** on hold as inconclusive; settled by the per-step pair at OH1 v2's own states, then a paired several-step chain if that does not account for the end difference; revives on a design contract that needs this cause or whose order choice depends on the several-step MSE effect; RUN.u5 asked it again with no new fact [DF49, DF69].

### For `closed/INDEX.md`
- Line LSORD.u1, "how it ended": add "Asked again by RUN.u5 (2026-12-14), no new fact, stays here". Record cell: add `theory/inbox/RUN.u5.md`. No change of state or revive condition.
- Line R15 (FU-K15b): the trigger has fired. Task BGKSTEP went to INSTALLED and then RUNNING on 2026-12-14 (its task record's history). Replace the sentence saying its state is CODE and the trigger has not fired; state "on hold, trigger fired 2026-12-14, with active".

### R15's trigger (found while doing this job)
The trigger line is in `active/inbox/2026-12-13_2335_active_FU-K15b-followup.md`. The dispatcher's `src_triggers` (`node/swarm/sources.py`) acts only on HELD tasks, and R15 is not one, so no code job follows from it. Sent to active as a request.
