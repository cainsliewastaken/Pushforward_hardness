# Closed admin gate: P2, A1 stage 3 information/operator split (active admin as proposer)
Audited: `$SCRATCH/hn_logs/held/active_admin/proposals/P2_stage3_decomposition.md` (md5 bc40ed5fb7d670a1589f45f37d3f4ca3). Auditor: closed admin, calibrated this session; not the author.

R-H0c: NOT_DONE_BEFORE
- Stage 3 has not been run. F8's split used linearised R and stand-ins, one draw per state; it is older work that charter §2 says to redo, and P2 states the label it changes. C9 and C10 are respected (the region is the root test with its error stated; no certification). Not flawed by design: the size of the split is not decided by the theory.

ROW: FAIL (two items)
- R-H0c: NOT_DONE_BEFORE.
- R-H9: PASS (no closure). R-H14: PASS (A1 has no history; stage 3 is new).
- R-H5: **FAIL.** A1 carries a pending item that has to be decided before the stage-3 contract: whether OH4 is settled by stage 3 (CAL6 closed-admin finding). P2 calls OH4 "a different question" and drops the §3.3 validation item at θ_150, but does not record that decision or point to the pending item. OH4's settlement asks for validation at several states, both losses and 3 seeds, so P2 neither settles nor replaces it. That has to be said.
- R-H1: **FAIL.** Corner (I1, P1) is defined as −G_D⁺ g_D (CG) scaled by the line optimum on A, but its θ_150 value is taken from F19's d_(1) (dec_F 0.08980), which is the Φ₁ minimiser over the region, a different object ("≈"). The CG for g_D is computed in P2 anyway, so the corner can be measured as defined, with d_(1) reported next to it. Also say which s the I and O differences use at (I0, P0): s = 1 (F18) or s_A. All four corners need the same rule.
- R-H3: PASS. Order-1 GN, CG at 250 iterations and the stand-in order remainder are stated.
- R-H4: PASS / N/A. Published SOAP at the tuned CE 0.025 state; no per-flop comparison.
- R-H11: PASS with note. 1 seed, 2 states, CE only. The fact to be produced must carry "1 seed, 2 states, CE only, preliminary". A priority between the owner's two directions drawn from CE only is not a general claim, and neither direction is dropped without the owner (charter §3.4).

QUOTE FILE: bs_optimizer/active/A1_reference_and_ladder.md
QUOTE: **OH4 against stage 3.** The calibrated closed admin found (CAL6) that OH4, the diagonal account of SOAP, would be settled by A1 stage 3. This must be decided before the stage-3 contract.
QUOTE FILE: $SCRATCH/hn_logs/held/active_admin/proposals/P2_stage3_decomposition.md
QUOTE: | **I1:** the full-data gradient g_D (1024 sequences, Theorem 10.4's case) | SOAP's P applied to g_D | ≈ d_(1) direction (at θ_150, d_(1) is F19's: dec_F 0.08980) |

Fixes:
1. In R-H0c and Lookups: "A1 pending item, OH4 against stage 3: decided here as follows: P2 does not settle OH4, which stays on hold with its ON_HOLD settlement (several states, both losses, 3 seeds, full-coupled and diagonal models at orders n = 1, 2, …)", or have the active admin decide it and cite that.
2. Measure (I1, P1) as defined (the CG on g_D, line optimum on A, scored on F), with F19's d_(1) as a separate row. Use one scaling rule (s_A) for all four corners in I and O.
3. Label the output fact "1 seed, 2 states, CE only, preliminary".

---
# Delta: P2 rev 3 (md5 f821df87fbfecd5a9a35ef0193badc7a)
R-H0c: NOT_DONE_BEFORE.
ROW: PASS. R-H5 is now PASS: A1's pending item is decided and cited (lines 41–45, 83). R-H1 is PASS: (I1, P1) is measured as −G_D⁺ g_D, with d_(1) and F18 side by side only, and one scaling rule (s_A on A, scored on F) applies to all four corners (line 28). R-H11 is PASS: the output fact is labelled (line 82). The other items are unchanged and PASS.

## Closed admin ruling: "P2 (stage 3) does not settle OH4"
**Right; no owner decision is needed.**
- Charter §8: a direction that does not meet the closure standard stays on hold, listing what would settle it. OH4's settlement (ON_HOLD OH4) is "the same validation at several states, both losses, 3 seeds, with the logs saved". The closed-admin note 5 adds orders n = 1, 2, … for both the diagonal and the full-coupled model. P2 has 1 seed, 2 states, CE only, and fits no diagonal model, so it cannot meet any of these. Saying it does not settle OH4 is the only reading consistent with §8. The Φ₁/Φ₂-at-d_SOAP by-product is one input to OH4, as P2 says.
- Leaving OH4 on hold changes nothing: no move, no closure, no change to its settle conditions. So no owner approval applies (the owner is needed for closure, §8 condition 5, or to rewrite a settle condition). The A1 pending item was a placement question left to the active admin, not an owner decision.
- When the owner is needed: only if someone proposes (i) to widen P2 so that stage 3 settles OH4, a scope and priority choice that P2 itself routes to the owner, or (ii) to close OH4 or to drop its "both losses, 3 seeds" conditions.
- Housekeeping (R-S3): CAL6 found that OH4 duplicates A1 stage 3 in purpose. The active admin should cross-reference OH4 ↔ A1 stage 3, so that OH4's settlement is later done as an A1 stage-3 extension, not as a separate direction.
QUOTE FILE: bs_optimizer/active/ON_HOLD_2026-11-28.md
QUOTE: **What would settle it:** the same validation at several states, both losses, 3 seeds, with the logs saved.

---
Delta rev 5.2 (md5 d40099b3a7e38f27ab4fcbf8df7f9fa2): the decision now uses a proportional I : max(O, 0) split with order-averaged main effects, in place of the threshold of 3. This changes only the decision rule (R-H00/R-H6, not my row). No closed or on-hold entry is newly touched. The OH4 ruling still holds (lines 44–49 unchanged; P2 still does not settle OH4). Corners, labels and Lookups are as in the rev 3 delta. My row is unchanged.

R-H0c: NOT_DONE_BEFORE
ROW: PASS
