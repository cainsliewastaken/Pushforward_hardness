# Proposal D6 (rev 4.7): does the order-1 GN-diagonal transported prior add one-step decrease over SOAP's carried m when the step's scale is not set by the memory itself (active admin am4-proposer (fork), 2026-11-30)
**Why question:** at a state along published SOAP, does the transported prior m + G̃d_{k−1} (DESIGN M2, §4 "Transport" (a)) add one-step decrease over the carried m, at the prior weight the next memory design uses, when both directions are scaled by an O4 step whose numerator is independent of the memory that defines the direction?
Parent: rev 4.6 (…_1744_active-admin_D6-GN-diag-transport-rev4.6.md, 0f3c2395; CONSOLIDATED ALL_FOUR_PASS). Rev 4.6 ran (d6_replay_ce_s5, d6_onestep_ce_s5; scored D6_theory.md L598–612, 59d9dc1): BRANCH CE (C) via the precondition, dec_a NEGATIVE (k=150 −0.01571 SE 0.0017; k=500 −0.05845 SE 0.0025), every arm cap-set. Cause (tm5 R-H2b, L607): O4's numerator a₁ = ⟨mix, u⟩ with u = −P̃·mix (bench/d6_onestep.py L489–492; rev 4.6 L22 stand-in) is the mix's self-projection, which inflates η* to the cap, where the arms raise L_F (E10 class (i)). Rev 4.6 thus answered only a comparison of capped directions; the transport question is unanswered (WHY-OPEN L610). Same mechanism as D3 (η*_m/η*_D = m·u/g_D·u = 5.7–17.6, D3_theory.md L478–480).

## Decision (R-H00)
DECISION: whether the D4 line (5W gain × SOAP × O4) carries the GN-diagonal transport term, read with an O4 scale whose numerator is independent of the direction-defining memory.
- **CE now; MSE leg on hold** for MSEgap, unchanged from rev 4.6 L5 (R-H7). It also settles DERIV's transport quantities (P as g·tr S, T*), already logged by rev 4.6's run and reusable (no rerun for them).
- **Branches (unchanged from rev 4.6):** paired per batch, Z_i^A = gain_i − 0.05·dec_a,i, Z_i^B = gain_i − 0.01·dec_a,i, crossed SE over the 64 batches and F's 2048 sequences; dec_a resolved first (mean dec_a − 2 SE > 0 at both states), else (C). (A) Z^A > 0 at both states with the T0 guard holding; (B) Z^B < 0 at both; else (C). Guard: T0 item 2's a_q < 2 share ≥ 95% on all 64 batches (90/99% also read).
- **Precision:** a factor 2 in the gain relative to dec_a (as rev 4.6). **Effort: small:** a CPU TEST from saved states, then one GPU one-step readout (≈ rev 4.6's onestep, 4 min).
- **Stop condition:** the CE branch at the numerator the TEST selects.

## Needed? (R-H0)
- **R-H0a: PARTLY_ANSWERED.** O4 (exact for Φ₁) needs ḡ·u; a numerator built from the direction's own memory is its self-projection (exact identity, D3_theory.md L426, L478). Not given: transport's one-step gain at an independent scale.
- **R-H0b: PARTLY_MEASURED.** Rev 4.6's run (RUNS row d6_onestep_ce_s5, 6bcdcdf): capped arms only. D3 (km3 D3-onestep fact, active/inbox/2026-11-30_1920_…_D3-onestep-fact.md): η*_D (set-D numerator) within ~0.8–1.5× of the real-loss line optimum s_A where resolvable. S5COMMON's D6-a/b rows use the same η* stand-in (label "conditional on D6's scale result"); they do not answer this. Not measured: transport's gain at an independent-numerator scale.
- **R-H0c: NOT_DONE_BEFORE.** Not a repeat of rev 4.6 (R-H5): the scale's numerator changes, the object rev 4.6 could not read; OH2/OH3 stay on hold as before.
- **So the task is:** a measurement of what the theory leaves open, at a scale that is not the confound.

## Method
1. **TEST (first; CPU; held/D6/test_etaD/, run by a separate worker fork):** from the saved states (state_k150.pt 5cdec3c8…, state_k500.pt 67f6af5b…), a 4-batch subset of rev 4.6's scored batches, both arms at w_a/w_b: η*_D = −ḡ_D·u/uᵀGu with ḡ_D the gradient on a fresh set D (1024 sequences, seed 31003, disjoint from F seed 31002, the batches 61000–61063, the G̃ seeds 62000–62003 and the shadow draws; overlap check printed), its SE_η from D's per-sequence spread (E12 (c), r_max = √0.1 as D3); per arm and state: η*_D, r_η, cap-set flag at ρ̂₂₄, dec on F. **Outcomes → numerator:**
   - (T1) η*_D resolved (r_η ≤ r_max) and below the cap on ≥ 3 of 4 batches at both states → **ḡ_D numerator** (preferred: the theory's ḡ·u estimated independently, no constant; CHARTER L24).
   - (T2) η*_D unresolved or cap-set on ≥ 2 of 4 at a state → **common fixed scale** s_c for both arms at that state, s_c = 0.5·min over batches of ρ̂₂₄(u) (disclosed constant, equal across arms; the branch is read at s_c and at 0.25·min ρ̂ and counted only where both agree, so no decision depends on its value, R-H6(c)).
   - (T3) dec_a < 0 at every scale tried below the cap → the transport question is not readable by one-step decrease at these states: MISS-ROUTED with that reason; no GPU readout.
2. **Readout (GPU, after T1/T2):** rev 4.6's d6_onestep with the numerator replaced as selected; all else unchanged (states read by md5, 64 batches, F, guard, crossed SE). Every step capped at ρ̂₂₄ stays labelled "cap-set (estimate; may have left R)", never "inside R"; the cap-set count per arm is printed and a branch read with > 25% of an arm's steps cap-set is reported as (C).
- **Truncations (as rev 4.6):** GN; transport order 1 (a parameter); diagonal G̃ in SOAP's basis; 4-reading G̃; w_a, w_b stand-ins; ḡ_D a 1024-sequence estimate with its SE.

## Predictions (proposer, from facts, not theory; the theory admin's in its note)
- TEST: (T1) at k = 500 (60%), at k = 150 (45%; early states closer to the cap, D3 k=150 η*_D/s_A 0.48); (T3) 15%.
- Readout: dec_a > 0 resolved at both states (60%); branch (C) 55%, (B) 30%, (A) 15%.

## Cost ([FL1]: 1 F = 1.51e8 flops)
- TEST: CPU, 2 states × 4 batches × 2 arms; ḡ_D once per state (≈ 70 F, estimate: 1024 sequences ≈ 16 batch passes × 4.14 F), minutes on the login CPU.
- Readout: as rev 4.6's onestep (≈ 8.3e4 F) + ḡ_D per state (≈ 1.4e2 F) ≈ 8.3e4 F ≈ 1.3e13 flops, ≈ 4–8 min on one login GPU (rev 4.6's onestep: 235 s). No replay (states saved).

## RUN PLAN (RUN lines come from the code note; one GPU node at a time, CHARTER "One node runs code at a time")
1. `d6_test_etaD_cpu` (login CPU, the TEST): pass `ETAD TEST DONE outcome=T1|T2|T3`; stop INVESTIGATE.
2. `check_repro`, then `d6_onestep47_ce_s5` (GPU, only if T1 or T2): reads the saved states by md5; pass `ONESTEP DONE`, `BRANCH CE`, `D6 OK`; stop markers INVESTIGATE, STATE MD5 MISMATCH, OVERLAP, ABORT, PROVENANCE CHANGED. The wrapper sources bench/wrap_common.sh (every refusal before any write; smoke switch refused under GATE); no bare nan/inf in gated output.
- Code-audit items: the numerator path (ḡ_D or s_c) and its SE; D's disjointness check; the cap-set count per arm; the wrapper. tm5's R-H1b trace of the numerator.

## Lookups
- Theory: DESIGN M2, O4, §T0 (ed04e4c); ESTIMATORS E10, E12 (c); MEMORY_GAIN Thm 5; BEST_STEP §8 L191. New mathematics: none.
- Facts: rev 4.6 run (RUNS d6_replay_ce_s5, d6_onestep_ce_s5; D6_theory.md L598–612); D3 onestep fact (km3, 1920); F5, F9, F20 (as rev 4.6).
- Tried before: rev 4.6 (capped comparison only); OH2/OH3 (on hold). Movement history: D6 active; no move. Stuck loop: no (new evidence: the scored run and its cause).

## Labels on the result
1 seed, 2 states, CE only, one bench: preliminary, single-problem. Conditional on the 4-reading G̃, on w_a, w_b, and on the TEST's selected numerator (stated).

## CARRY-TO-RUN-NOTE (from rev 4.6, unchanged)
tm4 W21 (crossed SE conservative by σ_e²/(64·2048)); W11 (MSE release event = MSEgap arms scored with R-H2b); W12 ("Branches (CE now; MSE by the post-MSEgap revision)"); per-sequence F losses logged; cm W10 (E12 cited for the crossed and ratio SE); cm W11 (the order-24 R estimate is about half of each arm's cost; a rough R suffices, CHARTER L401).

## CHANGES (rev 4.7; tm5 scoring of rev 4.6's run, D6_theory.md L598–612, 59d9dc1)
1. STRUCTURAL (theory, active; tm5 WHY-OPEN L610): O4's numerator replaced by an independent one, selected by a CPU TEST (T1 ḡ_D; T2 common fixed scale read at two values; T3 MISS-ROUTED).
2. STRUCTURAL (active, knowledge): the TEST added as step 1 from saved states; the GPU readout reuses the states (no replay); cost restated.
3. STRUCTURAL (theory): a branch read with > 25% of an arm's steps cap-set reports (C).
4. STRUCTURAL (theory): predictions replaced.
5. WORDING: rev 4.6's run cited as the capped-direction comparison (R-H5); wrapper rules (wrap_common, no bare nan/inf, one GPU node); RUN labels renamed (d6_test_etaD_cpu, d6_onestep47_ce_s5).
