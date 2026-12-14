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
