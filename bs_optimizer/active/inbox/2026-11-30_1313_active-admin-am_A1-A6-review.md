# A1 and A6: do they still serve a decision? (R-H00 review for the owner batch) — rev 2
2026-11-30, HEAD 4bcbb31. Proposal by active_admin:am (fork), unaudited; nothing moved. STATUS.json is not edited (coordinator only). Rev 2 applies the fix list of "Check of A1/A6 review 2026-11-30_1313" (active/gates/notes/HOUSEKEEPING_active.md) and the coordinator's settlement (COORD term 2): A1 is not held; A6 not needed now.
RULES_AT: 1919c28 HEAD: 4bcbb31 FRAME_DIFF: read (CHARTER: node-approval lines, "signed work moves at once"; SWARM_SETUP §0c: proposed tasks with nothing assigned are active debt)

Rule applied (CHARTER §6): a task exists only if a plausible outcome changes the next decision toward the goal; a task that only re-measures, with no "why", is not opened (owner on P5, CHARTER L396). Older work is redone only where a decision needs it (L25).

## A1 (best step and series ladder at SOAP states): SETTLED — A1 continues (charter §3); it waits on the OH1 v5 draft for its next stage task
**Settlement (coordinator, COORD term 2):** A1 is not held. CHARTER §3 L28–30 (owner, 2026-11-29): "stages 1–3 below are worked on at the same time, in parallel; neither waits for the other". The rev-1 proposal to hold A1 set that ruling aside and is withdrawn; with it go its settle conditions (including condition 1's carry-over of P1's factor-2 tolerance, CHARTER L397, which is for design guidance, not for a reference ladder; a reopened stage carries the R precision its own decision needs, R-H00, R-H2a).
Where it stands (active/A1_reference_and_ladder.md L3; FACTS F10–F13, F18–F20): stage 1a done; 1b reduced INCONCLUSIVE (F18); stage 2 reference-free, orders 2–3 never moved, stop rule not met (F19); stage 3 on CE done as P2 (F20).

**Why no stage-3 item is drafted now (one paragraph, R-H00).** A stage-3 task is created only when a plausible outcome changes a named design decision (CHARTER §6), and the only design decision in reach is the OH1 v5 draft's, which does not yet exist (`active/inbox/2026-11-30_OH1-v5-contract-rev1.md` not written at HEAD 4bcbb31). The three candidate items each fail that test today. (1) The information/operator split at OH1 v4's own step (CE, θ_150/θ_500): OH1 v4's late gain reads close to SOAP's fixed 1 − β₁ = 0.1 (arm 1 late g_ew median 0.096 at seed 5, 0.120 at seed 6; OH1v4_theory.md SCORED L219, L228), and the paired arm 1 − arm 2 end difference over 3 seeds is +0.0043 with paired SE about 0.016 (L233), so the vector OH1 v4's operator acts on is near SOAP's first moment and F20's memory share (0.954; 0.92–0.97 with corner c from 0 to 2×, FACTS L485) is not expected to move far enough to reverse "memory first"; and the split cannot choose between the memory changes OH1 v5 weighs (transported mean, stored readings, gain; DESIGN M1–M4), which is that contract's own arm question. (2) An MSE split: that is P5, on hold by the owner for want of a why (CHARTER L396; ON_HOLD #p5); its revive condition is a why tied to a named design decision, which exists only once OH1 v5 names a per-loss choice, and OH1v4_MSE's leg (running) is its input. (3) The order part at P7's late states: no signed contract chooses a series order (OH1 v4 rev 3.1 uses DESIGN O4's order-1 scale η* capped at 0.999·ρ̂₃₂, L48, L51; OH1v4_MSE rev 2 changes only the cap's point set, L13; P7 rev 3 is a measurement contract), and at θ_500 F20 reads Φ₁ − L_D −0.006 against a decrease of 0.166 at corner d. **So A1 waits on the OH1 v5 draft:** when that draft names a choice whose outcome rests on the split (memory vs operator at OH1 v4's states, or per loss), the matching stage-3 contract is drafted the same turn (reuse `bench/a1s3_split.py`; OH1 v4 does not save states, so a state export from `oh1.py` is a gated code change; corner c redone with m projected onto range(G_D) first, F20 L486). This is waiting on a named input, not a hold.
- Open A1 records (unchanged): corner c redo before O at θ_150 is cited as an operator effect (F20 L486); the θ_500 L_D code-path difference (probable cause TF32, F20 L492).
- R-H14: no move (A1 stays proposed/active in active/). Not a stuck loop.
- R-H0p on this section: no bar; stand-ins stay stand-ins (F18/F19 corners, corner c a CG iterate, never d*); OH1 v4's end differences are fact-based, not theory (BEST_STEP §8 L191); the cap stays the edge of R, the estimate labelled. PASS.

## A6 (re-measure SOAP facts F2–F9 with seeds and logs): NOT NEEDED NOW (settled by the coordinator)
A6 is an umbrella re-measurement with no "why" (A6 L5–7: "The facts are preliminary"); its stated consumers have since measured what they needed under their own gates:
- **A1 stage 3:** F20 (tuned rate, 2 states) replaces F4's role only (cos(m, g_D) at two tuned states). Its operator part is undetermined in sign at θ_150 (F20 L483; corner c a stand-in), so it does not answer F6/F7's operator question; F6/F7 stay with OH4 (A1 L3: "P2 does not settle OH4").
- **A2:** F14, F15 (tuned rate, from F1c logs). **A5:** F16 (tuned rate, 3 seeds); F17 (tuned rate, 2 admissible seeds, 5 and 7; seed 6 not admissible; preliminary, FACTS L398). A6 L13 already handed F3-CE to A5.
- **F2/F8's R readings:** whether those old numbers say anything about R is T-a (A1-T-rootlin's rescope) in `2026-11-30_1301_active-admin-am_routing-proposals.md` (a2/a8), not a re-measurement.
- **F5 (pooled gain):** OH1 v4 reads g_t at the tuned rate in its pre-run check and arms (rev 3.1 L76–108); P7 item (e) reads the predictable gain at 0.025 (P7 rev 3 L93–95). Both cite F5 only as a band, labelled preliminary.
- **F6, F7 (diagonal model):** settlement is OH4's own condition (ON_HOLD #oh4: several states, both losses, 3 seeds). **F9 (ηpλ):** OH2's settlement (re-derive the bound on the full GN quadratic). Re-measuring them outside those holds would answer no open question.
- **F3 on MSE (A6 L13):** no current decision cites it; the early-MSE overshoot question is T-a's (a2).
**Revive rule (already enforced, nothing new):** a contract whose decision rests on one of F2–F9 re-measures that fact under its own gate and states which label it changes (R-H0b, R-H5).
- R-H0p: re-measuring at 3 seeds would change F2–F9 from "preliminary, one seed, untuned rate" to "3 seeds, tuned rate", but no current decision reads them as more than context or a band, so no answer changes. PASS.
- R-H14: no move between directories; A6 has no history. Not a stuck loop.

## Record disagreements (for the coordinator)
1. A1 L3 says "stage 1b/2 predictions never scored", while knowledge/RUNS.md L114 and L158 mark a1s1b_full and s2_full_r6 "scored: yes" (F18, F19) and flag the contradiction. The A1 line is stale.
2. STATUS.json A1 `next` ("stage 3 / an MSE late state ... re-point to MSE") is stale against P5's hold, P7, and this settlement (A1 waits on the OH1 v5 draft).
3. STATUS.json A6 `next` ("F8 reuse waits for A1-T-rootlin") and A6 L14–18 (cap from exact {m̂<1}, waiting on the never-run 1b code) predate the owner's simplest-method rule (CHARTER L24, 2026-11-29) and T-a's rescope.

## CHANGES (rev 1 → rev 2)
1. Check fix 1 (OWNER QUESTION on the A1 hold): moot — the coordinator settled A1 as not held per CHARTER §3 L28–30; the hold and its settle conditions are withdrawn.
2. Check fix 2 (settle condition 1's factor 2): dropped with the settle conditions; the A1 section says a reopened stage carries its own decision's R precision (R-H00, R-H2a).
3. Check fix 3 (old L11): designs in flight use DESIGN O4's order-1 scale capped at 0.999·ρ̂₃₂; P7 is a measurement contract; no signed contract chooses a series order.
4. Check fix 4 (old L23): F20 replaces F4's role only; its operator part is undetermined at θ_150; F6/F7 stay with OH4.
5. Check fix 5 (old L24): F17 has 2 admissible seeds (5, 7), preliminary.
6. New: the A1 paragraph (no stage-3 item drafted now; A1 waits on the OH1 v5 draft, with the trigger for drafting).
7. Check fix 6 (INDEX header count): applied in INDEX.md, not here.
