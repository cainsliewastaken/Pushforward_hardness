# Proposal: draft the contract for R23 (task LSORD, order of the line scale and the per-step MSE gap)

Proposer: active role (propose_next job 20261213-235927_NONE_propose_next_caa2), HEAD 3559be1. Draft request only; no run, no contract text yet.

## What is open
- R23 (`active/inbox/2026-12-01_1315_knowledge-admin-km3_R-S2-request-R23.md`) has no answer that I found, and `knowledge/SUMMARY.md` L91 carries it as REQUESTED [DF49, DF50, DF54].
- Its follow-up job (`20261213-160444_NONE_followup_66ce`) is in `queue/active/held/` with reason "write path dirty"; its write set is the whole of `bs_optimizer/active/`, which still has uncommitted files. A contract drafted into one named file does not depend on that job.
- R21 and R22 are in the same state (held jobs `_1f0c`, `_58c4`). They are not part of this proposal and stay open.
- MCOS (R20) is registered and in audit (4a6ce37), so it is not proposed again.

## The work (one draft job)
A contract for R23, per-step causes first (CHARTER L426): at saved CE and MSE states, the one-step decrease of the order-1 and order-k line scales along the same direction with the same cap (an estimate of R, labelled), on a fixed scoring set with paired SEs (THEORY §8(a)); whether the cap binds; the scale's numerator treated as R23's arms computed it, read from the code. A several-step chain only if the per-step reading does not settle it, under a later contract. The drafter fixes states, arms, k, predictions' owner and cost.

## Decision (R-H00)
- Decision changed: whether designs keep the order-1 line scale or raise its order (Proposition 5.13's test, at our flop cost per order, 5.13a).
- Precision: the sign of the decrease difference against its flop price, at 2 SE per state.
- Effort: small to medium. One harness on existing line-scale code; minutes of login-node GPU after signing; no allocation.

## Needed? (R-H0, for the drafter to confirm before audit)
- R-H0a theory: PARTLY. Proposition 5.13 gives the rule for raising the order; the shortfall E[h(s_1) - h(s_k)] it needs is listed open (THEORY §9, O4-a). Theorem 2.6 gives the order-k model.
- R-H0b knowledge: PARTLY, on what I read (DF49, DF50 are end losses over 600 steps, not per-step contrasts). The drafter must still search `knowledge/INDEX.md`, `ASSETS.md` and the run logs for per-step order contrasts and saved states (F20, D3, BESTGAIN grids); I did not.
- R-H0c closed: R23 records that P1 rev 6.2, the nearest task, never ran and that its rewrite (P1 rev 12.2) does not compare orders. I did not re-read `closed/INDEX.md` for this proposal.

## Seen while looking (for code)
- The MCOS draft job wrote its contract over the earlier propose-next reply `active/inbox/2026-12-13_2354_propose-next_active.md` (4a6ce37); the reply text survives only in 4de5785.
