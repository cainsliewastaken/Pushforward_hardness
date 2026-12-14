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

## Edit spec (follow-up job 20261214-054221_Tb_followup_0551, HEAD 4cc146f8)

Condition met: the closed, theory and knowledge notes `2026-12-14_0530_active_Tb-k300-ruling.md` (under `closed/inbox/`, `theory/inbox/`, `knowledge/inbox/`) all say AGREE. Skip any part already done. If a note has moved to `inbox/merged/`, cite the path that exists.

**§A, `closed/INDEX.md`.** Add one row to the item table:

| Tb | done at (c) on both losses; not a research closure (no direction closed) | Published Muon's one-step decrease split by parameter group at states 150 and 500 (1 seed, preliminary) | Outcome (c): no per-group design task opened. CE is from an exit-5 run and its k = 300 state was not run, since no third state can change (c). The CE aux-rate why stays open (R8, P6_aux_ce) | a design contract needs the group split at a CE state near k = 300, or DF70 is withdrawn | `closed/inbox/2026-12-14_0530_active_Tb-k300-ruling.md`, `theory/inbox/2026-12-14_0530_active_Tb-k300-ruling.md`, `knowledge/inbox/2026-12-14_0530_active_Tb-k300-ruling.md`, `knowledge/facts/DF70.md`, `knowledge/facts/DF71.md` |

**§B, `closed/SUMMARY.md`.** Add under "Reviews of single open questions":

- **Tb, done at (c) on both losses (not a research closure):** published Muon's one-step group split opened no per-group design task; CE's k = 300 state was not run because no third state can change (c). On CE the per-step line scale does not account for the tuned aux rate, and that why stays open under R8 (P6_aux_ce); on MSE the per-step test passed, one step and one seed, nothing about end loss. Preliminary [DF70, DF71].

**§C, `closed/FOLLOWUP_2026-12-01.md`.** Correct in place:
- Row 13 (R9): Tb is done at (c) and split Muon's step by group on Muon's own states. R9 itself is superseded under the owner rule that rankings of published optimizers are not results (`knowledge/SUMMARY.md` L126), so nothing further is owed to active. Decision: stays closed (owner rule).
- Row 14 (R11, P6_aux_ce, P6_aux_mse): Tb is done at (c). P6_aux_mse: its per-step test passed (`knowledge/facts/DF71.md` L33). P6_aux_ce: open, held with R8. R8's end-loss part and R11's rest stay requested, held by Tb.u4 (`theory/inbox/Tb.u4.md`); its T1 can no longer fire; T2, T3 and Tb.u6's T4 remain.

**§D, knowledge.** Apply the numbered text changes of `knowledge/inbox/2026-12-14_0530_active_Tb-k300-ruling.md` (their condition is met).

**§E, `theory/inbox/Tb.u6.md`.** Replace "the P6_aux WHY-OPEN stays with Tb until k = 300" with: the CE why (P6_aux_ce) stays open, held with R8, and no longer waits on k = 300; its step-level part is read by Tb.u1. Apply the same correction wherever `theory/THEORY.md` or a later theory note repeats the old wording.

**§F, coordinator.** (1) STATUS.json still shows Tb `approved_to_run` with its RUN lines to launch; the task is done at (c) and `tb_ce_k300` is not to be launched. (2) The owner is to hear that the approved `tb_ce_k300` was not rerun and why, if not already told. (3) Tooling: the `followup` job template in `node/swarm/jobq.py` has no `{quote}`, so the text of a routed follow-up does not appear in the job the receiving fork gets.
