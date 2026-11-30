# A1-T-rootlin rev 2 (rescope, = T-a): the root-test estimate of the edge against the LayerNorm source radius at early MSE states and at F2's and F8's points (rev 2, AUTHOR active_admin:am (fork, proposer), 2026-11-30)
RULES_AT: 1919c28 HEAD: 4bcbb31 FRAME_DIFF: read
**Why question:** SOAP's early MSE steps lie 40–480× beyond the root-test estimate of the edge (F15) and 2–60× beyond the linearised one (F2), yet the loss falls. Why: is the estimate far below the radius the theory defines there, or are the steps beyond R? The same estimator (root test on a held-out pool) caps OH1 v4's MSE design step.
Status: rescope of `active/A1-T-rootlin.md` (STATUS.json A1-T-rootlin: proposed, no moves) from routing proposals rev 3 T-a (`active/inbox/2026-11-30_1301_active-admin-am_routing-proposals.md`, d28a77f; checked CONFIRMED in `gates/notes/HOUSEKEEPING_active.md`). For the four admins. The old file's certification parts (argument-principle counts, monodromy at inner LayerNorms, old L34) are dropped (R-H2a); its CE-only linearised question is stale since P1 (F21).

## Restatement
Goal: the highest accuracy per flop the theory allows, no bar (charter §1). Reference: the best step, the lowest-loss step inside R; the cap is the edge of R (BEST_STEP L9, L19; E10). Stage: charter §3 stage 4, the operator direction's cap (feeding OH1v4_MSE).

## Decision (R-H00)
- **Next decision:** which estimate of ρ(u) the MSE design's cap uses at early MSE states (OH1v4_MSE's pool cap, signed; later MSE designs): keep the pool root test, or use 1/m̂ there.
- **Precision:** the owner's factor 2 on ρ (CHARTER L397), at points where a cap binds.
- **Readings** (1/m̂ ≤ ρ always, since {m̂ < 1} ⊆ R, H1 E1): ρ̂ < ½·(1/m̂) means the estimate is more than 2× below R at that point, whatever G′ says; ρ̂ within [½, 2]·(1/m̂) at a point where G′ is shown at the attaining (final) LayerNorm means "within factor 2"; ρ̂ > 2·(1/m̂) where G′ is not shown is "not decided" (1/m̂ only a lower bound there).
- **Effort: small to medium.** Existing code (`srcR.py` m̂ without certification, `rootR.py`, `p1_rough.py`'s pool routine, `stepgap.py`); states are rebuilt by replay (no MSE `.pt` states are saved: `bso_A2_steps/` holds only logs and jsons).
- **Stop condition:** at every point below, ρ̂ ÷ (1/m̂) with its G′ label and the verdict "within factor 2" / "not within factor 2" / "not decided"; F2 and F8 each marked "stands", "falls" or "not decided" as statements about R. Stop when recorded, either way; nothing is tightened beyond factor 2.

## Needed? (R-H0)
- **R-H0a: PARTLY_ANSWERED.** The definition and the radius 1/m̂ on this model are theory (BEST_STEP Theorems 1, 3; charter §2; `theory/H1_removable_sources.md` E1, E2). Whether the root-test estimate is within factor 2 of 1/m̂ at these points is a computation, not given. No end-loss or multi-step claim.
- **R-H0b: PARTLY_MEASURED.** F15 (MSE, m_B = 1/ρ̂₂₄ median 40.9–484, m_P/m_B 0.458–1.720: spreads, preliminary); F21 (L496: batch vs pool estimates, up to 76× early on MSE; estimate-relative, "ρ̂_ref ... is never R", no 1/m̂); F2 (linearised and order-8 batch estimates only); F8 (capped at the linearised estimate, "not root-tested"); KG3 (root test not validated at edge points). No 1/m̂ value exists at any MSE state or at F2's or F8's points.
- **R-H0c: NOT_DONE_BEFORE.** C9 (root test as the edge; no estimator study is opened here: the estimate is compared with the theory's radius at a factor the decision needs); C10 (certification where not needed: dropped here); OH1v4_MSE (uses the estimate; does not test it).
- **So the task is:** a computation of the estimate's error against the radius the theory gives, at a factor 2, at points no fact covers.

## Method
- **Points (26):** (i) F2's MSE points, published SOAP rate 0.01, steps 25, 45, 85, 105, along SOAP's step (4); (ii) F21's early MSE states, F1c MSE (0.015, seed 5), k = 10 and 50, along SOAP's step and −G_B⁺g_B (CG 64, E9), one batch each (4); (iii) F8's capped directions pcg2_L and lbmin at F8's CE and MSE states 50/150/300/500 (16), recomputed by a `stepgap.py` rerun at its logged settings; (iv) the 2 F21 points of largest batch/pool overstatement, if not already in (ii).
- **States:** replayed bit-exact where the logs allow (F21 states as P1; F8 via `stepgap.py` 8d397113…). F2's `diag.py` ran pre-fix and is not kept (FACTS L11): F2 states are replayed with published SOAP and checked against `bso_diag/mse-soap-0.01.log`'s fresh losses; a mismatch labels the point "rebuilt, not matched" and F2 is "not decided" there.
- **Per point:** 1/m̂ (`srcR.py`, LayerNorm sources, no certified counts) with the G′ label; ρ̂₂₄, ρ̂₃₂ on the 256 held-out pool plus the batch (OH1v4_MSE's estimator) and on the batch alone [truncation: finite K; spreads, not errors]; the step's (or capped direction's) length along u as a multiple of 1/m̂ (inside {m̂ < 1} or not).
- **Truncations stated:** finite K (24, 32); a 256-sequence pool for the data's inputs (§2); m̂ uncertified (no argument-principle counts; R-H2a: factor 2 needed).

## Predictions (Theory admin: in its note. Proposer, fact-based)
- The pool ρ̂₃₂ is within [½, 2]·(1/m̂) at ≥ 4 of 6 early MSE points of (i)–(ii) (50%).
- F2's steps at k ≤ 85 lie outside {m̂ < 1} (55%): F2 "stands" as a statement about R there.
- F8's capped points lie inside {m̂ < 1} at ≥ 12 of 16 (55%).
- Non-finite values 0 (90%).

## Cost (series_flops; FLOP_RULING 2026-11-30)
- 26 points × (m̂ ≈ 9e11, as A1-T-rootlin's old §Compute + pool root test (288/32) × 106F × 1.51e8 ≈ 1.44e11) ≈ 2.7e13; 2 `stepgap.py` reruns ≈ 8.4e13 each (469 s logged, at P7 item 2's 5.6e-12 s/flop) ≈ 1.7e14; 3 CG solves ≈ 1.1e13; replays ≈ 1.2e12. **Total ≈ 2.1e14 flops.**
- **Wall:** about 20–25 min on one lane (stepgap ≈ 16 min, the rest ≈ 5 min). Timeout 60 min.
- **Compute:** one lane of an owner-approved allocation (a new allocation needs the owner's yes, CHARTER L398), runq with GATE.

## Pre-run checks
REPRO OK; a smoke of the exact command at one point of (ii) printing 1/m̂, the G′ label, ρ̂₂₄/ρ̂₃₂ (pool, batch); the replay check against F21's and F8's logged values (1e-6 relative); gate record `active/gates/notes/A1Trootlin_*.md`.

## Lookups
- **Theory relied on:** BEST_STEP Theorems 1, 3 (3.1, 3.2), §8 L186; charter §2; `theory/H1_removable_sources.md` E1, E2; ESTIMATORS E7, E10; ACCOUNTS (7). New mathematics: none.
- **Facts used:** F2, F8 (preliminary, estimated R), F10, F12, F15, F21 (estimate-relative), F1c. Fact produced: "ρ̂ against 1/m̂ at early MSE states and at F2/F8 points (1 seed, preliminary)", to `knowledge/inbox/`, with notes on F2 and F8.
- **Tried before:** A1-T-rootlin rev 1 (certified m̂, CE, linearised; never run); C9; C10; P1 (F21); OH1v4_MSE. **Different:** an error against the theory's radius at factor 2 on MSE, where F21 shows the estimates disagree most. **Why it can change the answer:** if the pool estimate is more than 2× below R early, OH1 v4's MSE step is capped far short of its target.
- **Movement:** A1-T-rootlin (STATUS: proposed, no moves; rescoped in place). Stuck loop: no.

## Labels
1 seed, preliminary; every ρ̂ an estimate (finite K); 1/m̂ "lower bound on ρ(u)" where G′ is not shown; no point called "inside R" unless inside {m̂ < 1}.

## CHANGES (rev 1 → rev 2)
1. Scope: MSE early states plus F2/F8 (was CE linearised vs exact). 2. Certification dropped; factor 2 (owner). 3. "Beyond the root-test estimate", not "outside R". 4. F21 cited. 5. AF1 dropped (no Adam states saved). 6. Stop condition and decision added.
