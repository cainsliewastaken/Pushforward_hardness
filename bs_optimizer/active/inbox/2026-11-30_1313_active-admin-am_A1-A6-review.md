# A1 and A6: do they still serve a decision? (R-H00 review for the owner batch)
2026-11-30, HEAD 9d2e525. Proposal by active_admin:am (fork), unaudited; nothing moved. STATUS.json is not edited (coordinator only).
RULES_AT: 1919c28 HEAD: 9d2e525 FRAME_DIFF: read (CHARTER: node-approval line; SWARM_SETUP §0c: proposed tasks with nothing assigned are active debt)

Rule applied (CHARTER §6): a task exists only if a plausible outcome changes the next decision toward the goal; a task that only re-measures, with no "why", is not opened (owner on P5, CHARTER L396). Older work is redone only where a decision needs it (L25).

## A1 (best step and series ladder at SOAP states): proposal (ii) ON HOLD, inconclusive
Where it stands (active/A1_reference_and_ladder.md L3; FACTS F10–F13, F18–F20): stage 1a done; 1b reduced INCONCLUSIVE (F18); stage 2 reference-free, orders 2–3 never moved, stop rule not met (F19); stage 3 on CE done as P2 (F20).
Does any open A1 item still change a decision?
- **Corner c redo (CG residual 3.41 at θ_150):** no, not now. F20 (FACTS L485): "The memory share holds: 0.954 as measured; with c at θ_150 anywhere from 0 to 2× its value it is 0.92–0.97", so the effort-split decision cannot change. F20 L486 already sets the trigger: redo before O at θ_150 is cited as an operator effect (about 30 s of GPU per state, tensors saved in `bso_A1s3_r1/s150/tensors/`).
- **Stage 1b/2 (d* reference, how many orders matter):** no current contract needs it. The designs in flight (OH1 v4, OH1v4_MSE, P7) use an order-1 direction with O5's order-k line scale capped at the root-test estimate (F21); none chooses the series order of the direction. The order remainder at θ_150 is an order-of-magnitude reading only (F20 L490, 0.0107 between stand-ins).
- **STATUS `next` "stage 3 / an MSE late state"**: stale. The MSE split is P5, on hold by the owner for lack of a why (CHARTER L396; ON_HOLD #p5); the late phase on CE is P7.
- **The θ_500 L_D code-path difference and F13/F18:** probable cause TF32 (F20 L492); no decision rests on the 4th digit.
**Settle conditions (any one reopens a stage, as a new contract through the four admins):**
1. A design contract that chooses the order of its direction's series (beyond order 1): reopen stage 2 with an edge-aware solver, R at factor 2 by the root test or pool (F21, owner's factor 2, L397), no certification (C10).
2. A contract that cites O at θ_150, or the operator part, as an operator effect: corner c redone first (F20 L486).
3. An MSE stage-3 split: only with a why question tied to a design decision (P5's revive condition).
- R-H14: active (proposed) → active (on hold) is a status change inside active/, not a cycle; what changed since 11-29: F20 merged with the "memory share holds" bound, P5 put on hold by the owner, P7 owns the late phase, F21 replaced exact R. Not a stuck loop.
- R-H0p on this proposal: no bar; stand-ins stay stand-ins (F18/F19 corners, corner c a CG iterate, never d*); no end-loss claim; the cap stays the edge of R, the estimate labelled. PASS.

## A6 (re-measure SOAP facts F2–F9 with seeds and logs): proposal (iii) NOT NEEDED NOW
A6 is an umbrella re-measurement with no "why" (A6 L5–7: "The facts are preliminary"); its stated consumers have since measured what they needed under their own gates:
- **A1 stage 3:** F20 (tuned rate, 2 states) replaces F4's role (cos(m, g_D), the information split) and F6/F7's operator question at those states.
- **A2:** F14, F15 (tuned rate, from F1c logs). **A5:** F16, F17 (tuned rate, 3 seeds); A6 L13 already handed F3-CE to A5.
- **F2/F8's R readings:** whether those old numbers say anything about R is T-a (A1-T-rootlin's rescope) in `2026-11-30_1301_active-admin-am_routing-proposals.md` (a2/a8), not a re-measurement.
- **F5 (pooled gain):** OH1 v4 reads g_t at the tuned rate in its pre-run check and arms (rev 3.1 L76–108); P7 item (e) reads the predictable gain at 0.025 (P7 rev 3 L93–95). Both cite F5 only as a band, labelled preliminary.
- **F6, F7 (diagonal model):** settlement is OH4's own condition (ON_HOLD #oh4: several states, both losses, 3 seeds). **F9 (ηpλ):** OH2's settlement (re-derive the bound on the full GN quadratic). Re-measuring them outside those holds would answer no open question.
- **F3 on MSE (A6 L13):** no current decision cites it; the early-MSE overshoot question is T-a's (a2).
**Revive rule (already enforced, nothing new):** a contract whose decision rests on one of F2–F9 re-measures that fact under its own gate and states which label it changes (R-H0b, R-H5).
- R-H0p: re-measuring at 3 seeds would change F2–F9 from "preliminary, one seed, untuned rate" to "3 seeds, tuned rate", but no current decision reads them as more than context or a band, so no answer changes. PASS.
- R-H14: no move between directories; A6 has no history. Not a stuck loop.

## Record disagreements (for the coordinator)
1. A1 L3 says "stage 1b/2 predictions never scored", while knowledge/RUNS.md L114 and L158 mark a1s1b_full and s2_full_r6 "scored: yes" (F18, F19) and flag the contradiction. The A1 line is stale.
2. STATUS.json A1 `next` ("stage 3 / an MSE late state ... re-point to MSE") is stale against P5's hold and P7 (above).
3. STATUS.json A6 `next` ("F8 reuse waits for A1-T-rootlin") and A6 L14–18 (cap from exact {m̂<1}, waiting on the never-run 1b code) predate the owner's simplest-method rule (CHARTER L24, 2026-11-29) and T-a's rescope.
