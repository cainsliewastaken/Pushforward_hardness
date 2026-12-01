# Proposal D6 (rev 4.8): does the order-1 GN-diagonal transported prior add one-step decrease over SOAP's carried m when the step's scale is not set by the memory itself (active admin am4-proposer (fork), 2026-11-30)
**Why question:** at a state along published SOAP, does the transported prior m + G̃d_{k−1} (DESIGN M2, §4 "Transport" (a)) add one-step decrease over the carried m, at the prior weight the next memory design uses, when both directions are scaled by an O4 step whose numerator is independent of the memory that defines the direction?
Parent: rev 4.7 (…_1933_…-rev4.7.md, 8d8f9dc4; rows: active BLOCK bd458d4, theory FAIL 34bd166, knowledge PASS, closed BLOCK 792e7d0). Rev 4.6 ran (d6_replay_ce_s5, d6_onestep_ce_s5; scored D6_theory.md L598–612): BRANCH CE (C) via the precondition, dec_a negative (k=150 −0.01571 SE 0.0017; k=500 −0.05845 SE 0.0025), most arm steps cap-set (k=150 64/60/64/60, k=500 53/56/52/56 of 64; onestep.log L6, L15). Cause (tm5 L607): O4's numerator a₁ = ⟨mix, u⟩, u = −P̃·mix (bench/d6_onestep.py L489–492), the mix's self-projection, inflates η* to the cap (E10 class (i)). Rev 4.6 answered only a comparison of capped directions. The why-test ran: SCORED d6_test_etaD held (D6_theory.md L656; held/D6/test_etaD/TEST_RESULT.md, script 787cc838): with an independent numerator η_D is cap-set 0/32 (self 32/32) and dec_a > 0 on every arm and batch (4-batch CPU subset, preliminary).

## Decision (R-H00)
DECISION: whether the D4 line (5W gain × SOAP × O4) carries the GN-diagonal transport term, read with an O4 scale whose numerator is independent of the direction-defining memory.
- **CE now; MSE leg on hold** for MSEgap (rev 4.6 L5, R-H7). Branches (CE now; MSE by the post-MSEgap revision).
- **Branches (as rev 4.6):** paired per batch, Z_i^A = gain_i − 0.05·dec_a,i, Z_i^B = gain_i − 0.01·dec_a,i (gain = dec_b − dec_a, b = transported prior), crossed SE over 64 batches and F's 2048 sequences; dec_a resolved first (mean − 2 SE > 0 at both states), else (C). (A) Z^A > 0 at both states, T0 guard holding; (B) Z^B < 0 at both; else (C). Guard: T0 a_q < 2 share ≥ 95% on all 64 batches (90/99% read).
- **Agreement rule (replaces rev 4.7's 25% threshold; answers active R-H6(c) and theory S-E1):** at each state the branch statistics are read four ways: numerator from each half of D (D₁, D₂, 512 sequences each) × {all 64 batches, only batches whose steps are not cap-set in either arm}. A state counts toward (A) or (B) only where all four readings agree; otherwise the state reads (C). No threshold constant; disagreement can only withhold a decision.
- **Precision:** a factor 2 in the gain relative to dec_a. **Effort: small:** a CPU r_η completion of the TEST, then one GPU one-step readout.
- **Stop condition:** the CE branch under the agreement rule.

## Needed? (R-H0)
- **R-H0a: PARTLY_ANSWERED.** O4 (exact for Φ₁) needs ḡ·u; a numerator built from the direction's own memory is its self-projection (D3_theory.md L426, L478). Not given: transport's one-step gain at an independent scale.
- **R-H0b: PARTLY_MEASURED.** Rev 4.6's run: capped arms only. TEST (d6_test_etaD): 4 batches, no SE, CPU stream. D3 fact (km3, 1920): η*_D/s_A 0.76–1.23 at resolvable states (d3.log L22–55). Not measured: transport's gain with a resolved SE at an independent scale.
- **R-H0c: NOT_DONE_BEFORE.** Not a repeat of rev 4.6 (R-H5): the numerator changes, the object rev 4.6 could not read. OH2/OH3 stay on hold.
- **So the task is:** a measurement of what the theory leaves open, at a scale that is not the confound.

## Method
1. **TEST completion (CPU, login node, quick):** test_etaD gains D's per-sequence SE_η and r_η = SE_η/|η*_D| (E12 (c); per-sequence ḡ_i·u from 32 passes × 3 F ≈ 96 F per state, W14), r_max = √0.1 as D3. Outcomes → numerator:
   - (T1) η*_D [truncation: order 1, R dropped] resolved (r_η ≤ r_max) and below the cap on ≥ 3 of 4 batches at both states → ḡ_D numerator (the 3-of-4 admission count is a disclosed convention: it only selects the numerator; the branch is decided by the agreement rule either way).
   - (T2) otherwise → SOAP's own step length along each direction as the common scale for both arms at that state (a readout scale held equal across arms, not a cap or step rule; BEST_STEP L9, L21). Rev 4.7's radius-fraction s_c is removed, so no OWNER QUESTION arises.
   - (T3) dec_a < 0 at every scale tried below the cap → see Routing; no GPU readout.
   The TEST's batches, F and D are fresh draws on the CPU stream (D seed 63000 in test_etaD.py L11), not rev 4.6's batches nor the readout's D; overlap hashes printed.
2. **Readout (GPU, after T1/T2):** rev 4.6's d6_onestep with the numerator replaced as selected, D = seed 31003 split into D₁, D₂ (disjoint from F 31002, batches 61000–61063, G̃ 62000–62003, the ρ̂ sequences and shadow draws; overlap check printed); all else unchanged (states read by md5, 64 batches, F, guard, crossed SE). Steps capped at ρ̂₂₄ stay labelled "cap-set (estimate; may have left R)", never "inside R"; the cap-set count per arm is printed.
- **Truncations:** GN; transport order 1 (a parameter); diagonal G̃ in SOAP's basis; 4-reading G̃; w_a, w_b stand-ins; ḡ_D a 1024-sequence (2 × 512) estimate with its SE.

## Routing (answers closed S1)
- (T3), or (C) at both states: `MISS-ROUTED: d6_onestep_ce_s5_branch | no task: transport's one-step gain not resolved at an independent scale on 1 seed, CE, 2 states; D4's transport term stays undecided (not closed) | revive: a second seed or state, the MSE leg after MSEgap, or BENCH2 problems (Problem set)`.

## Predictions (proposer, facts-based; the theory admin's in its note)
- TEST: T1 80% once r_η is computed. Readout: dec_a > 0 resolved at both states 90%; branch (C) 70%, (B) 15%, (A) 15%.

## Cost ([FL1]: 1 F = 1.51e8 flops)
- TEST completion: CPU, ≈ 96 F per state; minutes on the login CPU.
- Readout: rev 4.6's onestep (≈ 8.3e4 F) + the second half-D numerator and F evaluation per arm/batch (≈ 8e4 F) + ḡ_D (≈ 1e2 F per state) ≈ 1.6e5 F ≈ 2.5e13 flops, ≈ 8–12 min on one login GPU (rev 4.6 onestep 235 s). No replay.

## RUN PLAN (RUN lines come from the code note; GPU runs on the one GPU node, CHARTER "One node runs code at a time")
1. `d6_test_etaD_cpu` (login CPU): pass `ETAD TEST DONE outcome=T1|T2|T3`; stop INVESTIGATE.
2. `check_repro`, then `d6_onestep48_ce_s5` (GPU, only if T1 or T2): pass `ONESTEP DONE`, `BRANCH CE`, `D6 OK`; stop INVESTIGATE, STATE MD5 MISMATCH, OVERLAP, ABORT, PROVENANCE CHANGED. Wrapper sources bench/wrap_common.sh; non-finite values stop the run (never rewritten).
- Code-audit items: numerator path (ḡ_{D₁}, ḡ_{D₂} or SOAP's step) and SE; D's disjointness; the four-way agreement readout; cap-set counts; wrapper. tm5's R-H1b trace of the numerator.

## Problem set (restored from rev 4.6 L41–42; answers F-G2)
Synthetic bench, CE now; MSE after MSEgap (no MSE RUN line). If branch A or C on CE, the same one-step on BENCH2's CIFAR-100 and FineWeb-Edu problems once their harness and tuned SOAP exist (BENCH2 rev 2 deliverable 2).

## Lookups
- Theory: DESIGN M2, O4, §T0; ESTIMATORS E10, E12 (c); MEMORY_GAIN Thm 5; BEST_STEP L9, L21, §8 L191. New mathematics: none.
- Facts: rev 4.6 run (RUNS d6_replay_ce_s5, d6_onestep_ce_s5); d6_test_etaD (RUNS row pending, km3); D3 onestep fact; F5, F9, F20.
- Tried before: rev 4.6 (capped comparison only); OH2/OH3 (on hold). Different: the numerator. Movement history: D6 active; no move. Stuck loop: no.

## Labels on the result
1 seed, 2 states, CE only, one bench: preliminary, single-problem. Conditional on the 4-reading G̃, on w_a, w_b, on the selected numerator, and on the ppool gain (g_a, g_b from the shadow): open BESTGAIN; T6BIAS CE provisionally the comparator. Reading for DERIV and BESTGAIN (preliminary): η*_D-scaled arm decreases exceed SOAP's own step's at the TEST (k=150 ≈ 0.008 vs 0.0012; k=500 ≈ 0.0010 vs 0.0008).

## CARRY-TO-RUN-NOTE
tm4 W21; W11; W12; per-sequence F losses logged; cm W10 (E12 for crossed and ratio SE); cm W11 (rough R suffices, CHARTER L401); km3 W27-type note: RUNS L477 shows the failed first d6_replay_ce_s5 attempt (exit 6), the rerun row is knowledge's.

## CHANGES (rev 4.8; findings on rev 4.7)
1. STRUCTURAL (active, theory; active R-H6(c), theory S-E1, theory W3): the 25% cap-set threshold and the single-draw ḡ_D are replaced by the four-way agreement rule (D₁/D₂ × with/without cap-set batches).
2. STRUCTURAL (closed, active; closed S1): (T3)/(C) routing written as a full MISS-ROUTED line (label d6_onestep_ce_s5_branch, D4 transport undecided, revive triggers).
3. STRUCTURAL (theory, active; closed OWNER QUESTION): (T2) radius-fraction scale s_c removed; T2 uses SOAP's own step length as a common readout scale.
4. STRUCTURAL (theory, active, knowledge; theory W2): TEST completion step computes r_η before T1 can be declared; cost restated (+8e4 F readout, ≈ 96 F/state ḡ_D).
5. STRUCTURAL (theory): predictions replaced.
6. WORDING (active F-G2): Problem set section restored from rev 4.6.
7. WORDING: W-G1 (rev 4.7's rewrite of the Why, carried unchanged here, listed); W-G3 (3-of-4 admission labelled a convention); tm5 W1 (D seeds 63000 TEST / 31003 readout), W4 (ppool label), W5 (reading vs SOAP's step); km3 W11 (cap-set counts), W12 (0.76–1.23), W13 (CPU stream), W14 (SE_η method, ≈ 96 F), W15 (readout scale); cm W25 (truncation label beside η*_D), W26 (counts, not "every arm"), W27 (RUNS L477 note).
