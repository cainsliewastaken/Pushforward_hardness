# Proposal P2: A1 stage 3, SOAP's step split into information and operator at CE θ_150 and θ_500 (active admin as proposer, 2026-11-29)
Status: proposal. Not audited. It goes to the closed, knowledge and theory admins and to a separate calibrated active instance.

**Restatement.** The goal is the highest accuracy per flop the theory allows, with no bar (charter §1). Reference: the best step (BEST_STEP Theorem 5). At these states its computable stand-ins are d_(1) and the lowest point found in {ρ̂₃₂ > 1} [F18, F19]; neither is d*. Stage: charter §3 stage 3, "why the existing optimizer works": the information / operator / order split, reported as loss.

## Decision (R-H00)
- **Next decision this changes:** which of the owner's two directions gets the next design effort (charter §3.4, "Prioritise by loss value"). The predicted OH1-r3 outcome (b) says the per-step gain limits, but not which part of it.
  - **Memory** (information): a better estimate of the full-data gradient from batches, e.g. M2 transport plus M3 gain, or per-mode a₁ noise (Theorem 12).
  - **Operator:** a closer Gauss–Newton solve than SOAP's preconditioner.
- **Rule** (order-averaged main effects, so the verdict does not depend on the bookkeeping order; theory admin 3). Corners a, b, c, d = (I0,P0), (I1,P0), (I0,P1), (I1,P1), each dec_F at s_A. At each state:
  - information effect I = ½[(b − a) + (d − c)];
  - operator effect O = ½[(c − a) + (d − b)];
  - interaction X = (d − b) − (c − a), reported.
  - **The decision:** design effort is split between memory and operator in the ratio I : max(O, 0), averaged over the two states. If O ≤ 0 at both states, all of it goes to memory; if I ≤ 0 at both, all of it goes to the operator. No threshold constant is involved. The labels "memory first" (I ≥ 3·O) and "operator first" (O ≥ I) are descriptive only, and no decision rests on the 3 (R-H6 as corrected 2026-11-29: the decision must not depend on an underived constant).
  - The verdict under each fixed order (I at P0 with O at I0, and I at P1 with O at I1) is also reported. Where they disagree, the averaged rule decides and the disagreement is stated.
  - Why the averaged rule: O measured only at I0 applies O1's operator to an unfiltered reading. G⁺ amplifies its noise (Theorem 12 with O1), so that O is held down by the information, and a fixed-order rule leans toward "memory" by construction. d − b measures the operator at good information, which is what a design gets once memory improves.
- **Precision that decision needs:** a factor of about 2 on I and on O. The expected ratio is about 3–4, near the threshold. That is acceptable because the third branch splits effort in proportion to I:O, so a near-threshold result still sets the allocation; only the label "memory first" needs the margin. Decreases are scored on F (2048 fresh sequences) and are about 1e-4 to 1e-1 nats, so F's noise is not limiting.
  - The open F13/F18 difference (SOAP's dec_F 3.616e-4 against 3.2356e-4, 11%) is well inside that. F18's code path is used throughout, and the difference is noted, not resolved here.
- **Expected effort: small to medium.** One new script, about 150 lines, built from `bench/stepgap.py` (`big_grad`, `Gv`, `cg`, `line`) and `a1s1b_red.py` (root test, set draws, the θ_150 pins). The θ_500 state comes from the late-state code once committed (13 s). About 15 min per state on one lane (Compute below).
- **Stop condition:** the 2 × 2 table at both states, with I, O and the order remainder. Nothing tightened.

## The four corners (per state; all scaled by the line optimum on a separate set A of 1024 fresh sequences, inside {ρ̂₃₂ > 1}, and scored on F)
The step sees the batch targets. Everything target-free (the full kernel, so G on D, and R) counts as known (BEST_STEP §7 setting). So "information" is the gradient the step uses, and "operator" is how it turns that into a step.

| | P0: SOAP's preconditioner (its basis and second moments at that state) | P1: order-1 Gauss–Newton on D, u = −G_D⁺ g (CG, 250 iterations; O1) |
|---|---|---|
| **I0:** SOAP's own first moment m (what its memory read) | SOAP's step direction (its actual step and its line optimum) | −G_D⁺ m: O1's operator on an unfiltered reading (not O1's filtered ḡ, so not "the GN step") |
| **I1:** the full-data gradient g_D (1024 sequences, Theorem 10.4's case) | SOAP's P applied to g_D | −G_D⁺ g_D (measured as defined; not F19's d_(1)) |

- **Order remainder** (side by side; not part of the decision): the lowest found in the region minus d_(1), on F. Rule: "lowest found" is the lowest-L_D end point, as F18 defines it, never one chosen on F. At θ_150 that is lbmin's 0.10045 − 0.08980 = 0.01065. All four F18 starts are also reported (dec_F 0.09118 / 0.10249 / 0.10045 / 0.10638). Label: "INCONCLUSIVE 1b, stand-ins, order of magnitude only". At θ_500 it is not computed: only Φ₁ and Φ₂ against L_D are reported at each corner's step. F19 gives order 2 within 3.2e-6 at SOAP's step at θ_150.
- **One scaling rule for all four corners:** each direction is scaled to its line optimum s_A on set A, inside {ρ̂₃₂ > 1}, and scored on F. I and O are computed only from these four numbers.
- **Side-by-side only, not part of I or O:** SOAP's actual step at s = 1 [F18], and F19's d_(1) (the lowest found of Φ₁ in the region, dec_F 0.08980). d_(1) is a different object from the CG direction −G_D⁺ g_D scaled on A.
- **Reported:** dec_F at s_A for each corner, with m = 1/ρ̂₃₂ and whether s_A sits on the region's edge, plus the CG residual |G_D u + g| / |g| at 64 and 250 iterations for corners c and d [truncation: G⁺ by CG, iteration count a parameter].

## Needed? (R-H0)
- **R-H0a, theory.** The sizes of I and O are not decided by the theory.
  - Theorem 10 says the batch best step is best given the batch. Theorem 10.4 says that with the targets known it is the full-data best step. Neither gives the size of the split at a state, so it is measured.
  - The **validation item** of charter §3.3 (which order-n model predicts SOAP's decrease) is answered at θ_150 by F19: order 2 is within 3.2e-6 at SOAP's own step. It is dropped there, and reported as a by-product at θ_500 (Φ₁, Φ₂ at d_SOAP).
- **R-H0b, knowledge.** Partly measured.
  - At θ_150, related objects exist: SOAP's actual step [F18: dec_F 3.2356e-4] and d_(1) [F19: dec_F 0.08980]. They are cited side by side. All four corners are measured under the one scaling rule, since none of them is F18's or F19's object.
  - F8's interpretation (verbatim: "the quality of the gradient estimate dominates the per-step decrease"; open, one draw per state, "**not** universal") used linearised R and stand-ins, and is older work. Charter §2 says redo, and the label this changes is "linearised stand-in, one draw" → "root-test region, two states at the tuned rate".
  - F3 / F16 give SOAP's line optimum along its own step on fresh data (CE 0.025, F16: s_A > 1 after k ≈ 495). These predict corner (I0, P0) at θ_500.
- **R-H0c, closed / on hold.**
  - **A1's pending item "OH4 against stage 3"** (A1_reference_and_ladder.md: "This must be decided before the stage-3 contract"). Proposed decision, for the owner or the closed admin to confirm: **P2 does not settle OH4.**
    - OH4 (the diagonal order-1 account of SOAP) stays on hold with its ON_HOLD settlement: validation at several states, both losses and 3 seeds, with full-coupled and diagonal models at orders n = 1, 2, ….
    - P2 has 1 seed, 2 states and CE only. It does not fit a diagonal model; it uses the full GN operator, which F6 found accurate at SOAP-sized steps.
    - Its by-product at θ_500 (Φ₁ and Φ₂ at d_SOAP) is one input to OH4, not its settlement.
    - If the owner wants stage 3 to settle OH4, P2 must be widened to OH4's settlement before it runs. That is routed to the owner through the main agent.
    - **Confirmed by the closed admin** (`held/closed_admin/gate_P2.md`, "Closed admin ruling: P2 (stage 3) does not settle OH4"): OH4 stays on hold with its settle conditions unchanged, and no owner approval is needed. Per that note's R-S3 housekeeping, OH4 is cross-referenced to A1 stage 3, so that its settlement is later done as a stage-3 extension.
  - C9 / C10: no root-test stability study and no edge certification. The region is the root-test estimate with its error stated.
  - F17 caution: one-step gains do not predict end-loss effects (a greedy tail line optimum raised the end loss). So this task sets priority between directions, not a design rule.
- **So the task is:** a measurement of what the theory does not decide (the per-step split at two states). All four corners are measured under one scaling rule. F18's SOAP step and F19's d_(1) are side by side only.

## Predictions (dec_F in nats; written before the run; 1 seed, CE)
- **θ_150:**
  - (I0, P0) at s_A: 3e-4 to 8e-4 (SOAP's actual step at s = 1 is 3.24e-4 [F18], side by side) (F3: SOAP gets 0.5–1.0 of its line optimum's decrease mid-run).
  - (I1, P0): 0.02–0.06. SOAP's P is a reasonable diagonal-in-basis GN surrogate, and g_D removes the batch noise.
  - (I0, P1): −2e-3 to +2e-3. G_D⁺ amplifies m's batch noise in small-λ directions (DESIGN's xfit argument), and the line optimum limits the loss.
  - (I1, P1), −G_D⁺ g_D at s_A: 0.05–0.10. The unconstrained order-1 direction scaled on A, near but not equal to d_(1)'s 0.0898 [F19].
  - Proposer's θ_150 midpoints: a 5e-4, b 0.04, c 0, d 0.075.
- **θ_500:**
  - (I0, P0) at s_A: 5e-4 to 3e-3 (F16: s_A > 1 late);
  - (I1, P0): 0.005–0.03;
  - (I0, P1): −1e-3 to +1e-3;
  - (I1, P1): 0.01–0.08.
  - Proposer's θ_500 midpoints: a 1.5e-3, b 0.015, c 0, d 0.04.
- **Proposer, under the averaged rule:**
  - θ_150: I 0.057, O 0.017 (ratio 3.4);
  - θ_500: I 0.027, O 0.012 (ratio 2.3).
  - So **"both, memory-weighted"** is the most likely verdict. P(memory at both states) 40%; P(operator at both) 5%; P(both) 55%.
  - Interaction X > 0 at both states: 80%.
- **Theory admin 3** (`held/theory_admin3/gate_P2.md`, before the run):
  - corners (90% ranges): θ_150 a 4.5e-4 (3e-4–9e-4), b 0.050 (0.025–0.070), c 1.5e-3 (−5e-4–6e-3), d 0.083 (0.06–0.10); θ_500 a 1.0e-3 (4e-4–3e-3), b 0.012 (0.005–0.03), c 5e-4 (−5e-4–2e-3), d 0.020 (0.008–0.05);
  - c is positive at θ_150, against the proposer's ≈ 0 (F8: 8-iteration batch GN still 7.3× SOAP at CE 150; F4: m's noise energy 0.20 of the batch gradient's);
  - the rev-3 fixed-order rule would give memory at 90% / 80%;
  - order-averaged ratios: 3.9 at θ_150 and 4.1 at θ_500; P(ratio ≥ 3 at both) = 55%;
  - interaction > 0 at both: 85%;
  - −G_D⁺ g_D at s_A within ±20% of d_(1)'s 0.0898: 75%.
- **Proposer and theory differ** at θ_500 (ratio 2.3 against 4.1) and on c. Both predictions stand as written; the result scores both (R-H2b).

## Cost
- **Per state:**
  - g_D: 1 forward and backward on 1024 sequences, about 3 × 4.8e9 flops.
  - CG for two right-hand sides (m, g_D): 2 × 250 GN products at about 3 forwards on D each, about 7e12. This is the main term. If CG converges earlier, its snapshots allow stopping at 64 iterations: about 1.8e12.
  - Line grids: 4 directions × 20 points on A, about 4e11.
  - Root tests: about 8 at order 32 on 1024 rows, about 4e12.
  - Total ≤ 1.2e13 flops per state, ≤ 2.4e13 for both.
- **Wall:** ≤ 15 min per state on one lane, if the root test takes 2.5–12 s as in F18. The 191 s root test in held/edge_solver's aborted log is unexplained: the smoke must time one root test, and the run stops if one exceeds 60 s.
- **Compute (R-H10).** No allocation exists (job 62254066 was released at 14:11).
  - **Primary:** one lane (one GPU) of a shared 4-GPU interactive node that also runs P1 and OH1-r3 in its other lanes. The allocation is requested once from the owner for all three tasks (interactive QOS; account m5326 used so far, the owner confirms it). P2 uses one lane for about 45 min.
  - **Fallback:** the login05 GPU through `bench/runq.sh`'s default lock, one state at a time.
    - The smoke includes a memory check: free GPU memory must exceed the smoke's measured peak (scaled from N = 64 to 1024) plus 2 GB. login05 had 36.9 of 40 GB in use; if the check fails, the run waits.
    - There is an overall timeout of 45 min.
  - **Order:** the gate; `bench/check_repro.sh` printing REPRO OK (CLAUDE.md step 3, R-H13); a smoke of the exact command (N = 64, 10 CG iterations, one timed root test); then θ_150, then θ_500.

## Lookups
- **Theory relied on:**
  - BEST_STEP Theorems 5, 10 and 10.4 and the §7 setting (target-free quantities known);
  - DESIGN O1 (u = −G⁺g) and O3 (G-norm);
  - the root-test estimate of R (charter §2, error 2–9%).
  - New mathematics: none.
- **Facts used:** F18 and F19 (θ_150 corners, preliminary); F3 and F16 (SOAP's line optimum along its step); F6 (GN quadratic accurate at SOAP-sized steps; preliminary); F8 (older split, to be redone); F17 (the one-step-to-end caution); F1c (state and rate).
- **Facts this task will produce:** "SOAP's per-step information/operator split at CE θ_150 and θ_500 (1 seed, 2 states, CE only; preliminary; region = root-test estimate of R, error 2–9%; corners are stand-ins, never d*)", for `knowledge/inbox/` (a fact about SOAP).
- **Tried before:** F8 / OH4 / OH6 (stand-ins, linearised R); A1's pending item "OH4 against stage 3" (decided above, to be confirmed); A1 stages 1b and 2 (related objects, side by side); A5 (late line optima).
- **What is different, and why it can change the answer:** a 2 × 2 split with the full GN operator and the full-data gradient, scored on fresh data inside the root-test region, at the tuned rate and two states. F8's dominance reading may not survive a real operator corner.
- **Movement history checked:** A1 (stage 3 not yet created; no loop).

## Not proposed (proposer's R-H0 check)
- **Why the equal-flop Adam − SOAP difference has opposite signs on CE and MSE [AF4]:** not proposed here, and **not** a duplicate. knowledge/SUMMARY.md lists it as "no task yet; A3 stage 2a measures line optima at the tuned rates, one part of it". Left out of this round because P1 and P2 serve the two design decisions in hand. It is a candidate task for the next round, to be proposed with its own Needed? block.
- **The order-2/3 ladder:** answered by the theory (Φ_k → the real loss on R, DESIGN §1; CAL31).

## CHANGES (rev 2, 2026-11-29, after the closed admin's audit, held/closed_admin/gate_P2.md)
1. **R-H5:** A1's pending item "OH4 against stage 3" is decided in R-H0c: P2 does not settle OH4, which stays on hold. The item is cited in Lookups. Widening P2 to settle OH4 is routed to the owner.
2. **R-H1:** corner (I1, P1) is now −G_D⁺ g_D, measured as defined. F19's d_(1) and F18's SOAP step at s = 1 are side-by-side only. One scaling rule (line optimum on A, inside the region, scored on F) for all four corners, and the predictions are restated to match.
3. **Label:** the output fact is labelled "1 seed, 2 states, CE only; preliminary".

## CHANGES (rev 3, 2026-11-29, after the knowledge admin's audit, held/knowledge_admin/gate_P2.md)
4. **R-H1** (as closed fix 2): (I1, P1) is measured as defined. F19's d_(1) (unconverged along the edge) is side by side only.
5. **Order remainder:** chosen by a stated rule (lowest L_D, F18's definition; lbmin 0.01065), with all four starts reported and labelled "INCONCLUSIVE 1b, stand-ins, order of magnitude only"; not part of I or O.
6. **F8 quote** made verbatim.
7. **AF4:** "covered by A3 stage 2a (duplicate)" was wrong (knowledge/SUMMARY: "no task yet"). It is now listed as an open candidate for the next round, and "beats" is dropped.

## CHANGES (rev 4, 2026-11-29, after the theory admin's audit, held/theory_admin3/gate_P2.md)
8. **R-H00:** the rule now uses order-averaged main effects, I = ½[(b−a)+(d−c)] and O = ½[(c−a)+(d−b)], with the interaction and both fixed-order verdicts reported. The near-threshold ratio is handled by the proportional third branch. No new run.
9. **R-H1 note:** corner c is named "O1's operator on an unfiltered reading". The CG residuals are reported, with the iteration count as a truncation parameter.
10. **Predictions:** the theory admin's corner, ratio and interaction predictions are recorded. The proposer's are restated under the averaged rule (both, memory-weighted, 55%).

## CHANGES (rev 5, 2026-11-29, after the second active instance's audit, held/active_admin2/gate_P2.md)
11. **R-H10:** the compute plan is rewritten. Primary: one interactive allocation from the owner (see item 15). Fallback: the login05 GPU through runq.sh's default lock, with a memory check in the smoke and a 45-min overall timeout.
12. **R-H13:** check_repro is added to the run order.
13. The stale "reusing two measured corners" line is corrected.
14. The closed admin's ruling "P2 does not settle OH4" is cited, with the OH4 ↔ A1 stage 3 cross-reference.
15. **Rev 5.1** (owner correction: a node always comes with 4 GPUs and costs the same whether 1 or 4 are used): the primary is one lane of a shared 4-GPU interactive node that also runs P1 and OH1-r3, requested once from the owner for all three; about 45 min on that lane. Text only; R-H10 wording.
16. **Rev 5.2** (the constants rule as corrected 2026-11-29, R-H6(c)): the threshold 3 was an underived constant the decision depended on. The decision is now the proportional split I : max(O, 0), with the threshold kept only as a descriptive label. The predictions are unchanged: the proposer's 3.4 / 2.3 and theory's 3.9 / 4.1 give splits of about 3–4 : 1 and 2.3 : 1.
