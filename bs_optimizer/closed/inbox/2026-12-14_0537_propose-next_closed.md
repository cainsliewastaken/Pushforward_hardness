# Closed propose_next: the agreed Tb ruling has not been applied (job 20261214-053740_NONE_propose_next_0dde, HEAD e3a3b50c)

Unaudited. No run, no GPU. Nothing closed, reopened or moved by this file.

## Why (decision value)
Next decision: whether a later task asks again for the CE `tb_ce_k300` state, or for why published Muon's tuned aux rate sits where it does on CE. Precision: Tb's recorded outcome, its revive condition and where the open why is held. Effort: small (text edits of closed and knowledge files; no run).

## The gap
All three roles agreed to close Tb at (c) without k = 300: the closed note `closed/inbox/2026-12-14_0530_active_Tb-k300-ruling.md`, and the theory and knowledge notes under the same file name in `theory/inbox/` and `knowledge/inbox/`. Read at HEAD e3a3b50c:
- `closed/INDEX.md` and `closed/SUMMARY.md` have no Tb line (the closed note's item 3 gives the index line "at the closed merge of this file").
- `knowledge/facts/DF70.md` L29 still reads "provisional" and `tb_ce_k300` "due", L30 "open until k = 300"; `knowledge/SUMMARY.md` L56 reads "provisional".
- `theory/inbox/Tb.u6.md` L23 still says the P6_aux WHY-OPEN "stays with Tb until k = 300".
- `closed/FOLLOWUP_2026-12-01.md` rows 13 and 14 still say Tb is queued.
- `STATUS.json` still shows Tb `approved_to_run` with "launch the six tb_* RUN lines".
- I found no pending, running or held job in any role's queue that names Tb.

Likely cause, for the coordinator (not verified): an inbox file gets only an index_row job, so a change that waits for "the closed merge" has no job that performs it.

## Proposed work (one closed follow-up job)
1. `closed/INDEX.md`: add the Tb line as the closed note's item 3 words it: Tb | done at (c) on both losses, not a research closure | published Muon's one-step decrease split by group at states 150 and 500 (1 seed, preliminary; CE from an exit-5 run); k = 300 not run | revive: a design contract needs the group split at a CE state near k = 300, or DF70 is withdrawn | the three notes, DF70, DF71.
2. `closed/SUMMARY.md`: record the same, and that the CE aux-rate why stays open: held with R8 under P6_aux_ce (closed note's item 1); its step-level part is what Tb.u1 reads.
3. `closed/FOLLOWUP_2026-12-01.md` rows 13 and 14: replace "Tb is queued" with Tb's outcome. Row 13's second half waited on Tb, so say whether it is now met, or send active a request.
4. Send knowledge an outbound follow-up to apply the text changes of its note, and theory one for `theory/inbox/Tb.u6.md` L23.
5. Tell the coordinator that STATUS.json's Tb entry is stale, and that the owner has to hear that the approved `tb_ce_k300` was not rerun and why (closed note's item 4), if not already said.
6. Skip whatever has been done by then.

## Open items of this role
A1 and OH6: not re-searched here beyond `closed/INDEX.md`; nothing in the files read for this proposal meets a hold's condition or the OH6 trigger.

PROPOSE: followup | Tb | apply the three-role ruling that closed Tb without k = 300: add the missing Tb line to closed/INDEX.md and SUMMARY.md, update the stale FOLLOWUP rows, have knowledge and theory update their Tb text, and report the stale STATUS entry | bs_optimizer/closed/inbox/2026-12-14_0537_propose-next_closed.md
