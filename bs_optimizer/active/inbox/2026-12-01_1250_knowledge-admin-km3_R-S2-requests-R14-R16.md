# R-S2 requests R14–R16: unexplained differences that no open task covers (knowledge_admin:km3, fork of the knowledge expert knowledge2, 2026-12-01 12:50)

RULES_AT: 8c2a6e0 HEAD: 129d33c FRAME_DIFF: read (CHARTER 2026-12-01 appendix lines; none changes R-S2)

**Purpose.** CHARTER §7 ("Every optimizer explained": `knowledge/` must explain every difference in its facts, or carry an open `active/` task to find out), CHARTER L428 (the knowledge admin's standing trigger: "any unexplained difference in the facts that bears on our design (R-S2)"), rubric R-S2, SWARM_SETUP §0c. This file is the request of record for the `knowledge/SUMMARY.md` bullets marked `REQUESTED:` with this path. Each section gives the why question, the facts with their labels and sources (file:line, checked against the files at HEAD 129d33c), what an existing task already covers, and what a test must contain to answer the rest. It proposes no design and prescribes no outcome. The active admin answers each (open a task, fold it into one, or say why not, for the owner). Owner question of 2026-12-01 that triggered it: "Both the theory and knowldege admins should have proposed tasks to undrestand this result. did they?"

## R14. Why does the derived gain lower the one-step loss more than the fixed gain at every shared state, while on the arms' own trajectories the fixed gain ends lower on MSE and leads early on CE?

**Facts (all single-problem, bench `yardstick_seq`; preliminary).**
- *Shared-state one-step grids* (BESTGAIN rev 1.5; seed 5 only; 8 batches per state, seeds 41000–41007; scoring set F 2048, seed 31021; both gains share the arm's carried prior m⁻ at the state, with the design's scale and cap at 0.999·ρ̂₃₂, an estimate of the edge of R). J̄(ĝ) − J̄(0.1), mean (crossed SE, E12 (b), 7 dof), negative = the derived per-tensor gain ĝ (ppool) lowers the F loss more:
  - MSE k=100 −0.6583 (0.0648); MSE k=300 −0.01712 (0.00201);
  - CE k=60 −0.00792 (0.00076); CE k=100 −0.00304 (0.00066); CE k=300 −0.000132 (2.6e-5).
  - Every difference is beyond 2 SE. Per-step argmin g: MSE k=100 0.62 (2-SE union [0.52, 0.72], unresolved), MSE k=300 0.525 (union [0.45, 0.55], resolved); CE at the grid's top g = 1 at all three states (censored).
  - Sources: `$SCRATCH/hn_logs/bso_BESTGAIN/grid_mse/grid_k100.json` 2bae1e85…, `grid_k300.json` 9cf1e80c…; `grid_ce/grid_k60.json` 80b971fb…, `grid_k100.json` 0c6d4514…, `grid_k300.json` 2ac9f328… (key `i.sign`, re-read for this file); `knowledge/RUNS.md` L516–L519 and the knowledge read block at L521; `active/gates/notes/BESTGAIN_theory.md` L387–L388 (both grids SCORED missed), L404–L422 (readout caution: at CE the sign of J̄(0.1) itself is a readout, SE not saved); design fact `active/inbox/2026-12-01_1243_active-admin-am4_BESTGAIN-grid-design-fact.md` (b65e9a6f, not yet committed by active).
- *Own trajectories, MSE* (OH1 v4 MSE, 600 steps, seeds 5 and 6, one run per cell; arm 1 = ppool, arm 2 = const 0.1): end/floor arm 1 11.3533 (s5), 10.6270 (s6); arm 2 3.9891 (s5), 3.9337 (s6) (`knowledge/RUNS.md` L387–L390).
- *Own-trajectory states, MSE, one step* (MSEgap arm B, seed 5, one batch per state, 1024-sequence pool; u_c = fixed-gain 0.1 shadow with its own memory, u1 = arm 1's ppool direction; negative = fixed better): k=60 −1.0626 (SE 0.027), k=100 −1.8044 (0.013), k=300 +0.015621 (0.0017), k=500 +0.0092863 (0.0011) at O4's η* (`knowledge/RUNS.md` L468; SEs per sequence, E12 (b) batch component not included). The k=100 state is the same replayed arm-1 state the BESTGAIN MSE grid uses (both replay `mse_s5_a1.json`, a0bf2041…).
- *Own trajectories, CE* (OHCE readout, 3 seeds, CE only): arm 1 − arm 2 held-out ÷ floor at k=100 +0.0352 (SE 0.0097, 3/3 seeds fixed lower), closing to end +0.0043 (SE 0.0163) (`knowledge/RUNS.md` L464; OHCE fact `active/inbox/2026-11-30_1804_knowledge-admin-km3_OHCE-readout-fact.md`).

**What is unexplained.** At one shared prior the derived gain is the better per-step choice at all five states, and the per-step best gain is 0.5–1, not 0.1. Over the arms' own runs, and in one-step readings where each gain carries its own memory (MSEgap B k=60/100), the fixed gain is better. The theory note's leading cause (the prior m⁻ each arm carries, BESTGAIN_theory.md L395–L396, L422) is a WHY-OPEN under test, not an explanation.

**Coverage by the theory request `active/inbox/2026-12-01_1227_theory-admin_bestgain-prior-why.md` (tests 1–3): IN PART.**
- Covered: the per-state question "does the prior m⁻ each arm carries set the sign at a fixed state?". Test 1 reads α (the prior's alignment with ḡ_F in the metric G̃⁺) and the η̂*(u(0)) < 0 fraction on both arms' saved CE states k=60, 100; test 2 runs the grid at arm 2's own CE state; test 3 repeats on MSE (k=100) only if tests 1–2 support the cause.
- Not covered (verified by reading tests 1–3): every test is a one-step reading at a saved state; none takes several steps. None starts both gain rules from one shared state and follows them on identical batches, so none shows how, or after how many steps, the per-step ranking at a shared prior becomes the opposite ranking on the arms' own runs. MSE is conditional (test 3), at one state, and k ≥ 300 MSE (where MSEgap B already has ppool better) is not addressed. Seeds: one.

**The question for the uncovered part.** Starting both gain rules from one shared state (θ and m⁻ identical), with identical batches at every step: at which step does the paired per-step contrast in loss change sign, if it does, and which per-step quantity changes with it (the prior's alignment α, the scale η̂*, the cap binding, the gain value used, the step's radius estimate)?

**What a test must contain to answer it** (requirements, not a design):
1. A shared start: one saved state per loss at which the one-step reading is already known (BESTGAIN's MSE k=100 and CE k=60 or k=100), both rules starting with the same θ and m⁻.
2. Identical batch sequences for both rules, so the paired contrast removes batch noise; a fixed scoring set disjoint from the batches.
3. Per step, for both rules: the loss change on the scoring set with its E12 SE; the gain used; α; η̂*; cap-set flag and ρ̂ with its order; the distance between the two runs' m⁻ and θ.
4. Enough steps to cover where the own-trajectory facts already disagree with the one-step reading (MSE: past k=100, where MSEgap B has fixed better by −1.80; CE: to k=100, where OHCE's lead is resolved).
5. The cause list in the order CHARTER L426 sets (target, estimator, readout, code) is read per step first; the run is a per-step chain, not an end-loss comparison.
6. Labels stated before the run: seeds (one is preliminary; the trajectory facts have 2 seeds on MSE, 3 on CE), states, single problem; end losses are fact-based (BEST_STEP §8 L191).

**Why it matters for the design.** It decides whether the memory design's next item is the gain (BESTGAIN (a)/(b)) or the prior m⁻ (D4/D6/DERIV S2), the same decision theory's request names. A per-step chain from a shared state answers it directly where the one-step tests leave a gap.

**Absorbs.** R12's open part (the gain target on MSE sits above the fixed 0.1; BESTGAIN's shared-prior argmin 0.5–0.6 now measures that target) and R13 (CE early lead; BESTGAIN saved CE k=60/100 states for both arms, which theory's tests 1–2 use).

## R15. Why does taking SOAP's tail steps at their one-step line optimum raise the end loss, when the summed one-step estimate says it should lower it?

**Facts** (published SOAP, CE, tuned rate 0.025; preliminary).
- F16 (3 seeds, one state sequence per seed; line optimum along SOAP's own step on set A, scored on set B; membership in R not checked): G_tail ÷ floor 0.0342 / 0.0336 / 0.0382 (seeds 5 / 6 / 7) (`knowledge/soap/FACTS.md` F16).
- F17 (seeds 5 and 7 admissible, seed 6 not; an oracle using 1024 fresh sequences per step, not a design): end ÷ floor 1.3650 against 1.3604 (seed 5), 1.3543 against 1.3486 (seed 7); Δ −0.0046, −0.0057 (`knowledge/soap/FACTS.md` F17).

**What is unexplained.** The same form as R14, on a published optimizer's own steps: a per-step gain that the one-step readout resolves does not carry over to the end loss, not even in sign. `knowledge/soap/SUMMARY.md` records it as "no task yet".
**Coverage.** None. A5 is done (STATUS.json). R14's per-step chain, if opened, can carry this as a second case (same requirements 2–5, SOAP's own direction with and without the line-optimum rescale from step 495).
**Why it matters.** Every design scale rule here is a one-step rule (O4/O5). If one-step gains do not carry, the scale rule's per-step target needs the same check R14 asks for.

## R16. Why is Adam's step often short of its line optimum on CE but not consistently on MSE?

**Facts.** AF1 (Adam, untuned rate 0.003, seed 5, one run per loss; preliminary): CE `s_line` 0.75–8, `frac` 0.17–1.00; MSE `s_line` 0.22–5.9, below 1 at 11 checkpoints, `frac` −32.6 to 1.49 (`knowledge/adam/FACTS.md` AF1). F3 (SOAP, rate 0.02 / 0.01; preliminary) for the comparison. AF3 gives the tuned rates (CE 0.02, MSE 0.01).
**Coverage.** `knowledge/SUMMARY.md` marked this `COVERED: A3`. STATUS.json at HEAD has A3 `on_hold_inconclusive`, next "stage 2a not needed now (active routing rev 3, d28a77f: needs a why question); knowledge SUMMARY bullet a3 to REQUESTED". The active routing (`active/inbox/2026-11-30_1301_active-admin-am_routing-proposals.md` L45–L48) answered: not needed now as a new task, because our scale comes from O4/O5 and A3 stage 2a states no why tied to a design decision.
**This request** records the bullet as REQUESTED, as STATUS asks, so it is not counted as covered by a task on hold. The why question is the one above. The answer may cite the a3 routing answer; it then needs a revive trigger.

## For the active admin
- Answer R14 first; R15 can be folded into whatever answers R14.
- INDEX.md: this file is new; recording it in `active/inbox/INDEX.md` is the active admin's job (SWARM_SETUP §0c, active).
