# P6 rev 7.1 contract (active/inbox/2026-11-30_P6-muon-rev7.1.md, md5 d4ff631f83d03ab74f47189bc7ed56d9, signed CONSOLIDATED ALL_FOUR_PASS), verbatim excerpts (lines 1-4, the Decision block with its precision line elided, the Non-goals section)
# Proposal P6 (rev 7.1): published Muon with its auxiliary Adam rate tuned jointly with lr_M on this bench, then the equal-flop numbers (rev 7.1, AUTHOR active_admin:am (fork, proposer), 2026-11-30)
RULES_AT: 1919c28 HEAD: 47aa61e FRAME_DIFF: read
**Why question:** why does Muon's step (approximately the polar factor of the momentum; no estimate of G enters the update) do as well or as badly as it does against the computable reference d* (charter §2 L23)? Stage 3 can ask that only at settings where neither of Muon's two rates still moves the end loss. This contract locates that rate pair; it does not explain why the auxiliary rate's best lies so high (see Non-goals).
Status: rev 7.1 answers the round-7 consolidation (`active/gates/notes/P6_active.md`, 9 fixes; CHANGES below). It continues P6 rev 6.1 (`active/inbox/2026-11-30_P6-muon-rev6.1.md`, md5 eb7b0b3a…, signed; the record of the runs done). Everything not stated here is as in rev 6.1: `run_muon`, published `SingleDeviceMuonWithAuxAdam` (muon.py md5 94073fa1…, unmodified), the parameter split, provenance, the replay rule, the divergence classes, the labels. Rev 6.1's signed P6_eq_ce / P6_eq_mse lines are **withdrawn**: by its own rule (L50) they may not run once the aux rate has moved.
[...]
## Decision (R-H00)
- **Next decision this changes:** the rate pair per loss at which stage 3 places Muon's step (fact MF3, superseding MF1), and MF2's side-by-side equal-flop numbers at that pair. Label: "published Muon (composite: Muon group + auxiliary Adam group), unmodified; lr_M and aux rate tuned on this bench".
- **Reuse rule:** a cell (loss, lr_M, aux, seed, 600 steps) already in RUNS.md under P6 is cited, not rerun: CE lr_M 0.02 × aux {0.01, 0.02, 0.04, 0.08} and MSE lr_M 0.02 × aux {0.005, 0.01, 0.02, 0.04} (sweep_ce b8b07ff2…, sweep_mse a3efecfa…, auxcheck_ce 2dc728de…, auxcheck_mse 90e72280…), and the lr_M sweep cells at aux CE 0.02 / MSE 0.01.
- **Reproduction check** (why: AUXGRID is a new code path, and step A mixes its cells with cells from the sweep/auxcheck modes): AUXGRID reruns CE (lr_M 0.02, aux 0.08, seed 5) and MSE (lr_M 0.02, aux 0.04, seed 5); pass = equal to 4 decimals (1.2187, 3.5741). A fail stops the task (code fault, R-H7).
- **Step A (aux grid)** at lr_M 0.02: new cells CE aux 0.16, MSE aux 0.08, 3 seeds; edge rule as rev 6.1 (L44–45): while the best is at the top, add ×2 at 3 seeds, at most 3 extensions; if still at the end, report "best aux rate not located" and stop (no step B, no MF2).
- **Step B (lr_M re-sweep)** at step A's aux rate: lr_M ∈ {0.005, 0.01, 0.02, 0.04, 0.08}, 3 seeds (lr_M 0.02 reused from A), same edge rule.
- **Step C (consistency)** at step B's lr_M: aux ×0.5 and ×2, 3 seeds (cells reused where measured). Settled if neither is lower by more than 2 paired SE; otherwise A–C repeat once from the new pair; if still not settled, report "rates interact; pair not settled" with the full grids.
- **Best:** lowest seed-mean held-out end/floor; a neighbour within 1 paired SE → "preliminary" (AF3 precedent).
- **MF2:** only at a settled pair: equal-flop runs as rev 6.1 (tuned lr_M and both neighbours × 3 seeds × 2 losses, K_M 723, aux at the settled rate). **If the pair is not settled or not located, MF2 is not run:** MF3 records the grids with that label, and the next step (e.g. a joint grid) goes to the coordinator; an unsettled pair is not a tuned reference.
- **Precision:** [...]

[...]
## Non-goals and later steps (non-blocking items)
- Why the auxiliary group's best rate lies 4–8× above SOAP's and Adam's single tuned rates is not answered here; it is an explanation question for active/ (knowledge R-S2; routing proposal T-b, unopened).
- Stage 3 places the Muon-group and the auxiliary-group updates against d* separately (theory admin tm, non-blocking); MF2's label names the composite.

