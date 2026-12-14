# BGKSTEP — theory admin, full first round (theory_admin:tm5, expert fork theory2, 2026-12-01)
Brief: lean administrator tm5. FORK_CHECKLIST items 1–12 applied in full. Contract read in full. Checked line by line against its source request, active/inbox/2026-12-01_1300_theory-admin_bestgain-ksteps-why.md (tm5). The BESTGAIN grid jsons and the OH1 v4 trajectory jsons were read on CPU only. No run, no GPU, no commit.
RULES_AT: 100f12d HEAD: 608b322 FRAME_DIFF: read (CHARTER/SWARM_SETUP: "Everything new is a knowledge fact"; debt tracked by code; the gate requires an outcome fact before the next run; the debt_check fix goes in now. None changes a theory-row item.)
CONTRACT: bs_optimizer/active/inbox/2026-12-01_1304_active-admin-am4_BGKSTEP-rev1.md md5 274764cf9c46c5bf355407fcf9360884 (verified)
DECISION: is "the one-step best gain loses over several steps" (owner answer section 4(a); knowledge R14) a per-step artifact (sign handling of prior and reading, the gain's estimator, the readout, or code), so that one-step targets stay valid for the memory design (BESTGAIN, BGPRIOR, D4, D6, DERIV S2), or a path effect that needs a multi-step target from theory?
QUOTE: bs_optimizer/active/inbox/2026-12-01_1304_active-admin-am4_BGKSTEP-rev1.md | Read only if all of these hold, each stated in writing in the result note
QUOTE: best_step/BEST_STEP.md | Anything about more than one step or about the final loss.

## RULINGS (BEST_STEP.md, verbatim; obeyed?)
- L9: "The only cap is the edge of $R$ (§3). There is no ball, damping, radius, fraction or trust level, and no frozen kernel; nothing is truncated." Obeyed: every arm's step is the design's step, capped at the labelled estimate 0.999·ρ̂₃₂ ("cap-set", never "inside R"; contract L96, L100).
- L21: "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." Obeyed: the order-1 fits (A4, the same-sign and family fits) are labelled truncations that choose a step. Every decision reads real-loss contrasts on F.
- L22: "Null space: nothing in the kernel's null space is fitted; the kernel is the one at the end of the step." Obeyed as a labelled truncation (kernel at θ_t), the design's own.
- L23: "No distributional form (no Gaussian) is assumed. No per-mode trust levels." Obeyed: moments and paired contrasts only, one scalar g or two coefficients per step, no per-mode weight. The 3.18 factor (t₃) is a disclosed convention (E12 (e)) and no probability is read from it.
- §8 L191: "Anything about more than one step or about the final loss." The trajectories and cross-arm differences are fact-based (contract L83). The within-state readings are one-step computations. A "path effect" outcome is routed to theory as new mathematics, never called a theory result (L74). Obeyed.
- §8 L189: "The per-mode form of the expected residual for cross-entropy." Not used: α and every step are weight-space scalars.

## Carried from the request unchanged? (line by line)
- Start θ_0, K = 100, fitter (oh1.py arm code path), the four arms, the replay check, the sets, F (seed 31021), the stop markers, the predictions (L101–L163) and the outcome meanings: carried (contract L24–L28, L44–L74, L98–L101). Every transcribed PREDICT range matches the request's value or its rounding interval: L45–L51 ↔ L108–L114, L54–L56 ↔ L118–L119, L60–L69 ↔ L133–L143.
- Changes, all in the request's "Open for the active proposer" list: 0.45 → 0.5 in the grid; 8/4 readout batches; tolerance 1e-6 → 1e-9; a wrapper; A4 runs on MSE. Additions beyond the request: the same-sign/family and prespecified contrasts (from BGPRIOR M1, M4), and the cause-ordered path conditions (L15–L22). Both are improvements and change no prediction.
- Omission (WORDING W1): request L78 logs, at every A3 step, "the F contrast at that g against 0.1". The contract's per-step table (L13) lists gain, η̂*, cap flag, ρ̂₃₂ and α_t, but not this contrast. Cause 4b (L20) needs the F score at g†_t anyway, so add "J̄_F(g†_t) − J̄_F(0.1) on the step's batch" to L13.

## R-H0p (premise), whole contract
- The objects are the design's own steps, with the cap labelled an estimate. The arms are rules, not theory objects. The only theory statement used to choose a step is MEMORY_GAIN §11.2 [exact for Φ₁]. Allowed.
- Reading rules against CHARTER L426 as amended ("Tests run in parallel"). The cause order is written (L15–L22), and the path reading is made last, only after conditions (i)–(v). Four gaps let an outcome be read as a path effect, or misnamed, while a per-step reading at the arm's own states could still explain it. These are must M1 to M4 below.
  1. **Not per loss (my BGPRIOR M7 lesson).** L22's conditions and L74's outcome table read one outcome for the task. The per-step causes differ by loss: α < 0 (prior uphill) is resolved only at CE (BGPRIOR; MSE 0 of 176 negative-scale cells). A CE per-step outcome would then be read as answering the MSE misses (the oh1v4mse_* and bestgain_grid_mse WHY-OPENs), or the reverse.
  2. **Condition (iii) reads the wrong rule for A2, and A4 has no own-state reading.** A2 takes ĝ_t, not g = 0.5 or 1.0, so "0.1 is beaten by the prespecified contrasts" at A2's states does not show that A2's own rule wins per step there. The per-step reading that rules out the estimator for A2 is J̄(ĝ_t) − J̄(0.1) (cause 4a). A4's states are not read (L31), so a path row involving A4 (the CE path pattern) has no within-state reading at A4's states.
  3. **Thresholds.** (ii) "not resolved < 0 at ≥ 5 of 10" lets a path reading stand with up to 4 resolved sign items, 2 of them possibly in the window. (iv) has no count. On MSE, with 3 batch dof, the contract does not say which count (2 SE or 3.18 SE) decides each condition.
  4. **CE grid censoring mixes two per-step items.** In BESTGAIN the CE one-step best gain was censored at g = 1 at all three states. J̄(0.1) − J̄(1.0) was +0.0174, +0.0167 and +0.0051 at k = 60, 100, 300, with argmin 1.0 (grid_ce/grid_k*.json). So A3 on CE is "greedy in the design family [0, 1]". "A3 > A1 while A4 ≤ A1" can then come from the opposite-sign half of span{a, b} (the sign item) or from same-sign steps with g > 1 (the gain-range item), which I flagged in BGPRIOR M1. The CE row "per-step artifact, sign handling" (L74) names the sign item without the within-state reading that separates the two.
- No reference is a bar, and no ranking. End losses are fact-based. No forecast from early training. Allowed.

## Owed by theory
**(1) Mark rule for the two pattern tables.** Each pattern table is scored as ONE prediction per loss: the modal row. The prediction is held if the outcome row recorded under the contract's rules for that loss (after M1–M4) is the modal row, and missed otherwise. An "indeterminate" outcome is a miss of the modal row; it triggers seed 6 on that loss (L77) and is routed by me. The other rows' probabilities are recorded, not scored. The outcome is not one printed number, so it is scored by the theory admin by hand (node/FORMAT.md "What stays with the theory admin"), with each condition (i)–(v) quoted.
- My probabilities restated under the amended, stricter conditions (written now, before any run; they replace the request's L121–L127 and L144–L150 for scoring):
  - MSE: path 45%, per-step 35%, indeterminate 20%. Modal: path. Reason: at A2's own state t = 100 (= BESTGAIN MSE k = 100, same trajectory) ĝ already beats 0.1 by −0.658 (SE 0.065); α ≥ 0 on MSE; 3 dof raises indeterminacy.
  - CE: per-step 50% (sign item 35%, gain range g > 1 15%), path 20%, indeterminate 30%. Modal: per-step. Reason: CE seed spread (A2 − A1 at k = 100 is 0.018 / 0.052 / 0.036 over seeds 5–7) is as large as the effects.
**(2) "α < 0".** It means **resolved**, as in BGPRIOR (its α predictions and M3's sign rule count only resolved readings): at a readout state, α_F = mean over F's 2048 sequences of the per-sequence ḡ_i·G̃⁺m⁻, and "α < 0" iff α_F + 2·SE_seq < 0. SE_seq is the per-sequence SE (E12 (a) item 4; α depends on the state and F only, so there is no batch component and no batch count). The KG1 floor does not apply: α is not a loss. n_alpha_neg_<arm> counts resolved readouts and decides. n_alpha_negpt_<arm> (point mean < 0) and the per-step xsep proxy α_t are readouts only.
**(3) PREDICT lines:** below, numeric, each with its probability and basis. Lines marked [known readout] are values already in saved data. They are kept as checks and labelled so they are not credited as predictions.

## Confirmations of the proposer's choices
- **A4's memory = A2's ppool:** confirmed. A4 then differs from A2 only in how the step combines prior and reading, which is the sign/range item. For CE the clean step contrast is A4 against A2 (same memory). The replayed A2 − A1 = +0.0181 at K (known) is then part of the CE sign row (M4).
- **The greedy grid {0, …, 0.5, …, 1}:** confirmed for MSE (BESTGAIN brackets [0.52, 0.72] at k = 100 and [0.45, 0.55] at k = 300 lie inside). On CE, a grid capped at 1 is adequate only with a label and with the within-state decomposition reading the g > 1 part (M4). Adding a g > 1 point is not required: the same-sign contrast reads it per state, and adding the point would make A3 no longer the design family.
- **Readouts every 10 steps, CE 8 batches, MSE 4 batches:** confirmed. The E12 (b) SE is batch component/B + sequence component/|F|, so halving B raises the SE by at most √2. From BESTGAIN's 8-batch SEs the 4-batch MSE SE is at most 0.092 at k = 100 and 0.0028 at k = 300. The contrasts there are J̄(ĝ) − J̄(0.1) = −0.658 and −0.0171 (≥ 7.2 and 6.0 SE), and J̄(0.1) − J̄(1.0) = +0.477 and +0.0141 (≥ 5.2 and 5.0 SE). All stay resolved even at the 3.18-SE count. Contrasts much smaller than these (the sign and g > 1 items on MSE) may not be resolved at 4 batches. That is acceptable, because those conditions need an absence (M3 uses the 2-SE count there).
- **TF32 and replay tolerance:** confirmed. The logged held-out values are float32 (e.g. mse_s5_a1 t10 = 155.2528076171875; relative spacing about 6e-8 at that size), and the .log lines print end/floor to 4 decimals. So "relative ≤ 1e-9 on the json values" means bitwise float32 equality. State it so (WORDING W2). BESTGAIN's replays at the same setting gave 0. Readouts score F at bestgain_grid.py's flag, as its sets are drawn (L35); say so (W2).
- **Wrapper, oh1.py untouched:** confirmed. Code-trace items for the code round (R-H1b, carried to cam): (a) A1 and A2 are the logged runs. The replay compares the held-out at t = 10…100 bitwise AND every logged diag row (η, χ, R, capped at k = 10…100 in mse/ce_s5_a{1,2}.json). The diag check is free and catches a wrapper that changes a step but not the held-out at the readout points. (b) The pool hashlist equals the logged POOLS md5s. (c) A3's taken step = design_cap(u(g†_t)) with g† selected on xsep only. (d) A4's 2×2 fit uses Ĝ by JVP on the same xsep as the numerator, the cap is applied to the combined direction, and cond > 1e8 falls back (counted). (e) Every key in the PREDICT lines below is printed exactly as `<key> = <value>`.

## Cost check and compute saved
- The arithmetic checks: CE run 2.3 + 2.3 + 5.3 + 3.2 = 13.1 min; CE read 240 × 10.1 cells × 0.5 s = 20 min; MSE a12 2 × 100 × 5.1 s = 17 min; MSE a3 100 × (5.1 + 9 × 0.4 × 3.7) s = 30.7 min; MSE a4 100 × 8.8 s = 14.7 min; MSE reads 10 × 4 × 9.6 × 3.7 s = 23.7 min (a2 +1 cell: 26.1). Total ≈ 173 min. The 0.4-cell selection cost is an assumption (±50%; the smoke measures it).
- **Can be saved without losing the decision:** bgkstep_mse_a4 (≈ 15 min). The MSE sign item is read within state, at A1's, A2's and A3's MSE states (J̄(free) − J̄(same-sign)). The A4 MSE trajectory carries only "A4 − A1 positive, 60%", and I predict A4 ≈ A3 on MSE. Recommend making it conditional: run only if J̄(free) − J̄(same-sign) is resolved < 0 at ≥ 2 MSE readouts (I put that at 20%). Expected saving ≈ 12 min. Nothing else can be cut without changing the "of 10" counts. The MSE t = 10–40 readouts feed (iii)'s ≥ 7 of 10.
- **Order that gives a usable answer earliest** (recommendation to the active proposer; the RUN PLAN is theirs):
  - bgkstep_mse_a12 (the MSE replay is the code check on the loss that carries the owner's question; 17 min);
  - bgkstep_ce_run (the CE replay, which exercises the A3/A4 hooks cheaply; 13 min);
  - bgkstep_mse_read_a2 (the ppool arm's own states, the first per-step answer for the MSE miss; about 70 min in);
  - bgkstep_mse_read_a1;
  - bgkstep_mse_a3;
  - bgkstep_mse_read_a3;
  - bgkstep_ce_read;
  - bgkstep_mse_a4 (conditional).

## Findings
- **M1 (STRUCTURAL; R-H0p, CHARTER L426, BGPRIOR M7 lesson; L22, L74).** In L22, after "Read only if all of these hold", insert "**for that loss**", and read every condition (i)–(v) at the states of that loss. Replace L74's first words "**Outcome table**" with "**Outcome table, read per loss** (a CE outcome says nothing about MSE, and vice versa; each loss gets its own row and its own routing of the WHY-OPENs it answers: MSE → oh1v4mse_*, bestgain_grid_mse; CE → bestgain_grid_ce, ohce_*)".
- **M2 (STRUCTURAL; R-H1, R-H0p; L22 (iii), L31, L74).** Replace L22's (iii) with: "(iii) at the arm's own states its OWN rule beats 0.1 at ≥ 7 of 10 readouts: A2, J̄(ĝ_t) − J̄(0.1) resolved < 0; A3, J̄(g†_t) − J̄(0.1) resolved < 0 (g† selected on xsep, scored on F); the prespecified J̄(0.1) − J̄(0.5), J̄(0.1) − J̄(1.0) are readouts". Add to L31: "A4 gets no path reading: its own states are not read; on CE its path row reads the free-sign step at A2's and A3's states (J̄(free) − J̄(own rule) resolved < 0) instead".
- **M3 (STRUCTURAL; R-H2a; L22 (ii), (iv), L31).** Replace (ii) with: "(ii) the sign-handling contrast J̄(free) − J̄(same-sign) is resolved < 0 at no readout of that arm in the loss's window (MSE t = 50…100; CE t = 10…100)". Replace (iv) with: "(iv) the selection-to-F gap at g†_t is resolved > 0 at ≤ 1, and α on F is resolved < 0 (this note's rule (2)) at ≤ 1, of the window's readouts". Add to L31: "On MSE (3 dof), a condition that needs a resolved effect ((iii), (v)) is counted at 3.18 SE; a condition that needs the absence of a per-step cause ((ii), (iv)) is counted at 2 SE. So a per-step cause is not missed, and a path reading is not made on a 3-dof false positive".
- **M4 (STRUCTURAL; R-H0p, R-H1; L33, L74 CE rows).** In L33 add: "A3 is 'greedy in the design family [0, 1]'; its censoring count (g† = 1) is printed per loss". Replace L74's first row with two rows, CE (and MSE, per M1):
  - "**per-step, sign handling**: J̄(free) − J̄(same-sign) resolved < 0 at ≥ 5 of 10 readouts at A2's or A3's states, and A4 ≤ A1 at K, with A2 > A1 at K (replay; same memory as A4) and A3 > A1";
  - "**per-step, gain range (g > 1, outside the design family)**: J̄(same-sign) − J̄(family) resolved < 0 at ≥ 5 of 10 at those states, and the sign contrast not". The next item named is the gain range, not the free-sign step.

WORDING (non-blocking): W1 above (per-step F contrast at g† vs 0.1, L13). W2: L35 "relative ≤ 1e-9" → "bitwise on the float32 json values (relative ≤ 1e-9); max relative difference printed", plus "readout scoring on F at bestgain_grid.py's TF32 setting". W3: L57, L69, L70 "owed by theory" → "theory: BGKSTEP_theory.md (mark rule, α rule)". W4: the contract's PREDICT copies (L45–L69) are citations; the counting lines are in this note.

## Theory admin's prediction (R-H8; written before any run; seed 5; preliminary)
Transcribed from the contract, ranges unchanged, plus the owed lines. Keys must be printed exactly (code item (e)). Counts are of 10 readouts, "resolved" = 2 SE on CE and on MSE as printed (n_*), plus `_t3` variants on MSE at 3.18 SE (readout).
Sign conventions: d_* = arm − A1 held-out ÷ floor (positive = A1 lower). dJ contrasts on F: d01_05 = J̄(0.1) − J̄(0.5), d01_10 = J̄(0.1) − J̄(1.0) (positive = the larger gain lowers the loss more). selgap = ΔL_xsep(g†) − ΔL_F(g†) as loss changes, positive = xsep more optimistic. dth_rel = ‖θ_t(Ai) − θ_t(A1)‖ / ‖θ_t(A1) − θ_0‖. dm_rel = ‖m⁻_t(Ai) − m⁻_t(A1)‖ / ‖m⁻_t(A1)‖.

### MSE trajectories (contract L45–L51, unchanged)
PREDICT: bgkstep_mse_a12 | d_A2_A1_t10 | 4.155 4.165 | request L108, 95% [known readout: replay of mse_s5_a{1,2}.json, 4.15626]
PREDICT: bgkstep_mse_a12 | d_A2_A1_t100 | 24.005 24.015 | request L109, 95% [known readout: replay, 24.01033]
PREDICT: bgkstep_mse_a3 | d_A3_A1_t10 | -5 5 | request L110, 65% [fact]
PREDICT: bgkstep_mse_a3 | d_A3_A1_t100 | 0 inf | request L111, 70% [fact]
PREDICT: bgkstep_mse_a3 | d_A3_A1_t100 | 10 40 | request L112, 55% [fact]
PREDICT: bgkstep_mse_a3 | d_A3_A2_t100 | -10 10 | request L113, 60% [fact]
PREDICT: bgkstep_mse_a4 | d_A4_A1_t100 | 0 inf | request L114, 60% [fact] (label conditional if the proposer adopts the saving above)
### MSE within state (contract L54–L56, unchanged; the A2/A3 pair is one prediction, held only if both hold)
PREDICT: bgkstep_mse_read_a2 | n_gdag_neg_A2 | 7 10 | request L118, 75% [fact; t = 100 is BESTGAIN k = 100's state: one of 10 readings is a known readout]
PREDICT: bgkstep_mse_read_a3 | n_gdag_neg_A3 | 7 10 | request L118, 75% [fact]
PREDICT: bgkstep_mse_read_a1 | n_gdag_neg_A1 | 7 10 | request L119, 60% [fact]
### MSE owed: own rule, prespecified contrasts, sign/family, selection gap, α
PREDICT: bgkstep_mse_read_a2 | n_ghat_neg_A2 | 7 10 | this note M2: J̄(ĝ_t) − J̄(0.1) resolved < 0 at A2's states, 70% [fact: BESTGAIN k=100 −0.658 SE 0.065, k=300 −0.0171; t=100 known]
PREDICT: bgkstep_mse_read_a2 | n_d01_05_pos_A2 | 7 10 | 70% [fact: BESTGAIN k=100 J(0.1)−J(0.47) +0.62, k=300 +0.018]
PREDICT: bgkstep_mse_read_a2 | n_d01_10_pos_A2 | 5 10 | 60% [fact: k=100 +0.477, k=300 +0.014]
PREDICT: bgkstep_mse_read_a3 | n_d01_05_pos_A3 | 6 10 | 65% [fact: A3's g† near 0.5–0.7 keeps it near BESTGAIN's states]
PREDICT: bgkstep_mse_read_a1 | n_d01_05_pos_A1 | 6 10 | 60% [fact: the fixed arm's lower loss puts it later in the curve, where 0.45–0.55 still wins at k=300]
PREDICT: bgkstep_mse_read_a1 | n_free_vs_same_neg_A1 | 0 2 | 80% [fact: MSE α ≥ 0, 0 of 176 negative-scale cells; BGPRIOR (b) at any MSE state 15%]
PREDICT: bgkstep_mse_read_a2 | n_free_vs_same_neg_A2 | 0 2 | 80% [as above]
PREDICT: bgkstep_mse_read_a3 | n_free_vs_same_neg_A3 | 0 2 | 80% [as above]
PREDICT: bgkstep_mse_read_a2 | n_same_vs_fam_neg_A2 | 0 3 | 65% [fact: MSE one-step optimum inside [0.45, 0.72] at k=100, 300]
PREDICT: bgkstep_mse_read_a2 | n_alpha_neg_A2 | 0 1 | 80% [fact: BGPRIOR L46, MSE α > 0 or unresolved 80%]
PREDICT: bgkstep_mse_read_a3 | n_selgap_pos_A3 | 0 3 | 60% [fact: winner's curse on a 9-point grid near a flat optimum; xsep and F are iid draws, so only the selection bias is systematic]
### MSE state distances (trajectory labels)
PREDICT: bgkstep_mse_a12 | dth_rel_A2_t100 | 0.2 1.0 | 60% [fact: the held-out gap reaches 24 × floor by t=100 with a common start; no saved distance exists]
PREDICT: bgkstep_mse_a12 | dm_rel_A2_t100 | 0.5 3 | 60% [fact: the memories are built by gains 0.1 vs ~0.7 on the same readings]
PREDICT: bgkstep_mse_a3 | dth_rel_A3_t100 | 0.2 1.0 | 55% [fact: as A2, A3's g† near ppool's early level]
### CE trajectories (contract L60–L65, unchanged)
PREDICT: bgkstep_ce_run | d_A2_A1_t10 | 0.10935 0.10945 | request L133, 95% [known readout: replay of ce_s5_a{1,2}.json, 0.109376]
PREDICT: bgkstep_ce_run | d_A2_A1_t100 | 0.01805 0.01815 | request L134, 95% [known readout: replay, 0.018133]
PREDICT: bgkstep_ce_run | d_A3_A1_t10 | 0.05 0.2 | request L135, 65% [fact]
PREDICT: bgkstep_ce_run | d_A3_A1_t100 | 0.01 0.06 | request L136, 60% [fact]
PREDICT: bgkstep_ce_run | d_A4_A1_t10 | -inf 0 | request L137, 55% [derived: MEMORY_GAIN §11.2 + fact]
PREDICT: bgkstep_ce_run | d_A4_A1_t100 | -inf 0 | request L138, 50% [derived + fact]
PREDICT: bgkstep_ce_run | dth_rel_A2_t100 | 0.1 0.8 | 55% [fact: CE gap +0.018 × floor at t=100, small against MSE's]
PREDICT: bgkstep_ce_run | dm_rel_A2_t100 | 0.3 2 | 55% [fact]
PREDICT: bgkstep_ce_run | dth_rel_A3_t100 | 0.2 1.0 | 55% [fact: A3 censored at g = 1 follows the reading in full]
PREDICT: bgkstep_ce_run | censor_top_A3 | 50 100 | 70% [fact: CE g† = 1 at all three BESTGAIN states; percent of steps with g† = 1]
### CE within state (contract L68–L69, unchanged)
PREDICT: bgkstep_ce_read | n_free_vs_gdag_neg_A3 | 5 10 | request L139, 60% [derived + fact]
PREDICT: bgkstep_ce_read | n_alpha_neg_A2 | 5 10 | request L143, 60% [fact; rule (2): resolved at 2 SE_seq]
### CE owed: A1's states (the fixed arm), own rule, prespecified, sign/family, selection gap
PREDICT: bgkstep_ce_read | n_gdag_neg_A1 | 5 10 | 55% [fact: BESTGAIN J(0.1)−J(1.0) +0.017/+0.017/+0.005 at the ppool states; at the fixed arm's states the prior is less uphill (BGPRIOR: arm-2 α < 0 resolved 20%), so fewer]
PREDICT: bgkstep_ce_read | n_d01_10_pos_A1 | 4 10 | 55% [as above]
PREDICT: bgkstep_ce_read | n_alpha_neg_A1 | 0 4 | 65% [fact: BGPRIOR L46, arm 2 α > 0 resolved 45%, unresolved 35%]
PREDICT: bgkstep_ce_read | n_free_vs_same_neg_A1 | 0 4 | 60% [fact: the sign item binds where α < 0]
PREDICT: bgkstep_ce_read | n_ghat_neg_A2 | 5 10 | 60% [fact: BESTGAIN J(ĝ)−J(0.1) −0.0079/−0.0030/−0.00013, all resolved; t=60, 100 are those states (known readouts)]
PREDICT: bgkstep_ce_read | n_d01_05_pos_A2 | 7 10 | 65% [fact: BESTGAIN J(0.1)−J(0.47) +0.0134/+0.0123/+0.0045]
PREDICT: bgkstep_ce_read | n_d01_10_pos_A2 | 7 10 | 65% [fact: +0.0174/+0.0167/+0.0051; t=60, 100 known readouts]
PREDICT: bgkstep_ce_read | n_d01_10_pos_A3 | 5 10 | 55% [fact]
PREDICT: bgkstep_ce_read | n_free_vs_same_neg_A2 | 4 10 | 55% [fact: BGPRIOR c_a < 0 on ≥ 6/8 batches at arm-1 k=100 65%; J(free) − J(same) resolved < 0 50%]
PREDICT: bgkstep_ce_read | n_free_vs_same_neg_A3 | 4 10 | 55% [as A2]
PREDICT: bgkstep_ce_read | n_same_vs_fam_neg_A2 | 3 10 | 45% [fact: BGPRIOR the g > 1 part resolved < 0 45%]
PREDICT: bgkstep_ce_read | n_selgap_pos_A3 | 0 3 | 60% [fact: as MSE; at g† = 1 censoring the selection bias is smaller, because the choice is often forced]
### Patterns (scored by hand, rule (1))
- MSE modal row: path (45%; per-step 35%, indeterminate 20%). CE modal row: per-step (50%: sign 35%, gain range 15%; path 20%, indeterminate 30%).

## Row
- R-H0p FAIL (M1, M2, M3, M4: the path reading and the per-step rows are not yet guarded per loss, by each arm's own rule, by window thresholds and by the sign-vs-range split).
- R-H0 PASS: Decision (L8–L13, with "Expected effort: medium" and a reason, L12), Needed? (L79–L83) and Lookups (L91–L96) are present.
- R-H0a PARTLY_ANSWERED: MEMORY_GAIN §11.2 gives the reachable sets and that the free-sign set contains every single-sign step [exact for Φ₁]; Lemma 0(ii) and Thm 5 give the per-step excess. The real-loss contrasts at the arms' states and the trajectories are measurements (§8 L191).
- R-H00 PASS: next decisions, precision (signs and counts; sizes to a factor 2) and effort with a reason are all present (checklist 4).
- R-H1 FAIL (M2: A2's condition reads a rule A2 does not take; M4: the CE sign row is named without the reading that separates it from g > 1).
- R-H1b N/A until the code round (traces (a)–(e) above, for cam).
- R-H2 PASS: cap-set labelled, ρ̂₃₂ an estimate, divergences per E10 item 5.
- R-H2a FAIL (M3).
- R-H3 PASS: order-1 fits, kernel at θ, finite K are labelled.
- R-H6 PASS: floor 1e-4, the 3.18 factor and the 0.4-cell cost are disclosed conventions or assumptions; no decision rests on an underived constant.
- R-H7 PASS (checklist 1): the branches read replayed logs and their own readings. The open misses (oh1v4mse_*, bestgain_grid_*) are what this task tests; nothing is built on them. BGPRIOR runs in parallel and no branch waits for its result.
- R-H8 PASS: numeric predictions above, flops and walls checked.
- R-H11 PASS: seed 5, preliminary; second-seed trigger per loss (L77).
- R-H14 PASS: new item.
- Checklist 2 (first-order breakdowns): the A4 2×2 Gram near-singular is guarded (cond > 1e8 fallback); η̂* with den → 0 is the zero-step event (MEMORY_GAIN §11.4), printed; at 3 dof the SE is itself uncertain, which M3 handles. Checklist 9′: A3's selection on xsep with the xsep numerator, by design, is stated and printed (L38); readouts select on xsep and score on F; α on F is independent. Note only.
VERDICT: BLOCK (M1–M4 STRUCTURAL)
R-H0a: PARTLY_ANSWERED
SIGN gate=BGKSTEP role=theory rule=R-H0a verdict=PARTLY_ANSWERED by=theory_admin:tm5 contract_md5=274764cf9c46c5bf355407fcf9360884 items=R-H0a
ROW: FAIL
SIGN gate=BGKSTEP role=theory rule=ROW verdict=FAIL by=theory_admin:tm5 contract_md5=274764cf9c46c5bf355407fcf9360884 items=R-H0p,R-H1,R-H2a

## Follow-up of "Owed by theory" (theory expert fork, job 20261213-160440_BGKSTEP_followup_6690)
DECISION: is "the one-step best gain loses over several steps" (owner answer section 4(a); knowledge R14) a per-step artifact (sign handling of prior and reading, the gain range, the gain's estimator, the readout, or code), so that one-step targets stay valid for the memory design, or a path effect that needs a multi-step target from theory? Decided separately for MSE and for CE.
The three owed items (mark rule, the "α < 0" definition, the PREDICT lines) were delivered in this note at 605fe11, and BGKSTEP rev 2 adopts all three: its L2, L57 and L124–L126 cite owed items (1)–(3).
FOLLOW-UP: FU-91f44a8bbd -> contract bs_optimizer/active/inbox/2026-12-01_1320_active-admin-am4_BGKSTEP-rev2.md
FOLLOW-UP: FU-8bcab9b390 -> contract bs_optimizer/active/inbox/2026-12-01_1320_active-admin-am4_BGKSTEP-rev2.md
FOLLOW-UP: FU-33d0f30339 -> contract bs_optimizer/active/inbox/2026-12-01_1320_active-admin-am4_BGKSTEP-rev2.md
FOLLOW-UP: FU-cca051ff58 -> contract bs_optimizer/active/inbox/2026-12-01_1320_active-admin-am4_BGKSTEP-rev2.md

## Rev 2 audit (theory expert, dispatcher fork; job 20261213-204308_BGKSTEP_audit_8148, HEAD 3db1f43)
CONTRACT: bs_optimizer/active/inbox/2026-12-01_1320_active-admin-am4_BGKSTEP-rev2.md md5 9d097bcef0c0c8bdf825fbdb83cc1f99
contract_md5=9d097bcef0c0c8bdf825fbdb83cc1f99
Version audited: the one the job pins (commit 796df37). While this job ran, the file was revised (commit fe55237, md5 625a40c1). That diff changes run specs only (bgkstep_smoke listed, commands, run_bgk.sh interface, CHANGES item 11); no arm, reading, threshold, decision rule or prediction. M5 below applies to both. No SIGN line is written: this is a block, and the file on disk is no longer the audited md5.
DECISION: is "the one-step best gain loses over several steps" (owner answer section 4(a); knowledge R14) a per-step artifact (sign handling of prior and reading, the gain range, the gain's estimator, the readout, or code), so that one-step targets stay valid for the memory design, or a path effect that needs a multi-step target from theory? Decided separately for MSE and for CE.
QUOTE: bs_optimizer/active/inbox/2026-12-01_1320_active-admin-am4_BGKSTEP-rev2.md | Read for a loss only if all of these hold for that loss

### RULINGS (BEST_STEP.md, verbatim; obeyed?)
- L9 "The only cap is the edge of $R$ (§3). There is no ball, damping, radius, fraction or trust level, and no frozen kernel; nothing is truncated." Obeyed: cap-set labelled, never "inside R".
- L21 "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." Obeyed: the order-1 fits choose steps and are labelled; decisions read real-loss contrasts on F.
- L23 "No distributional form (no Gaussian) is assumed. No per-mode trust levels." Obeyed.
- §8 L191 "Anything about more than one step or about the final loss." Obeyed: trajectories are fact-based, a path outcome goes to theory as new mathematics.

### Delta on round 1
- M1 (per loss) met: path conditions, outcome table, routing and seed trigger read per loss.
- M2 (own rule; A4 no path reading) met.
- M3 (window thresholds, MSE SE multiples) met as I wrote it; its wording for (v) does not work, see M5.
- M4 (design-family label, censoring, sign against gain-range rows, gain-range contrast) met.
- Floor change met: no nat floor on contrasts (contract §Decision, code item (f)); now THEORY.md §8(d).
- Owed items (mark rule, "α < 0", PREDICT lines) adopted by reference. The PREDICT keys and labels still match rev 2's arms.

### R-H0p on the whole contract
- Objects are the design's own steps; the cap is the labelled estimate; no reference is a bar; no ranking; no forecast from early training; the end loss is fact-based. Allowed.
- FAIL on the reading rule: the per-loss outcome row, which is the contract's decision and the thing the mark rule scores, is not a function of the printed numbers in three cases (M5). M2 and M3 are partly my own text; I missed this in round 1.

### M5 (STRUCTURAL; R-H0p, R-H00): the outcome row is not determined by the readings
- (a) Which arm. Conditions (ii) and (v) say "that arm"/"the arm"; the row is one per loss. A2 can meet all five while A3 fails (iii) or (v), and no rule says whether that loss reads "path".
- (b) Condition (v), "grows positive over steps 50–100", has no numerical rule and no key. Its SE is a per-sequence SE over F1c's 512 sequences, so it has no batch dof and no `_t3` count, although §"MSE counting" says (v) is counted with `_t3`.
- (c) No row for the own rule losing at its own states. If J̄(ĝ_t) − J̄(0.1) (or J̄(g†_t) − J̄(0.1) at A3) is resolved > 0 at many readouts, (iii) fails, so no path reading; the artifact row lists only selection gap, α and replay; the result falls to "Indeterminate: seed 6". That spends a second seed on a resolved per-step result and names no next item, although the Decision asks for one.
- Minimal fix. (a) "A loss reads path only if (i), (iv) hold and (ii), (iii), (v) hold for BOTH A2 and A3" (or name one arm). (b) "(v) d_arm_A1 at t = 100 minus d_arm_A1 at t = 50 > 0 and d_arm_A1 at t = 100 > 0, each at 2 SE_seq of the paired per-sequence difference, both losses"; print both. (c) Add a row "per-step, gain target or estimator at the design's own scale and cap: own rule against 0.1 resolved > 0 at ≥ 4 of 10 readouts of A2 or A3 (so (iii) cannot hold); next item: the gain, BGPRIOR's (a)". The count 4 is the complement of (iii)'s 7 of 10, not a new constant.
- Scoring: my modal rows (MSE path 45%, CE per-step 50%) stand. The new row of (c), if added, counts as per-step on its loss; I put it at 5% MSE and 10% CE, taken from the indeterminate share. Written before any run.

### Non-blocking
- W5: §"Per-step causes" says A4's CE row reads J̄(free) − J̄(own rule), but no row of the outcome table uses that contrast; call it a readout or name it in the sign row.
- W6: a path outcome's "decomposition" should name the carried prior. msegap_B (A2's states, one batch, preliminary) has the fixed-gain shadow memory ahead of ppool's step at k = 60, 100, while BESTGAIN at a shared prior has ĝ ahead of 0.1 at k = 100; THEORY.md §10.9 leaves the prior m⁻ open. A difference through the prior is a path effect through the memory, so the path label stays right; a shadow-prior contrast at A2's states would separate memory from θ. Proposer's choice; not required.
- W7: cite theory by its current ids (theory/history/ID_MAP.md): MEMORY_GAIN §11.2 = Theorem 4.10(2), Lemma 0(ii) = Lemma 4.1(2), E10 item 5 = Theorem 6.1, E12 = §8, ESTIMATORS floor note = §8(d).

### Row
- R-H0p FAIL (M5).
- R-H0 PASS (Decision, Needed?, Lookups present).
- R-H0a PARTLY_ANSWERED, as round 1: Theorem 4.10(2) and Lemma 4.1(2) give the one-step order-1 statements; real-loss contrasts at the arms' states and the trajectories are measurements.
- R-H00 FAIL (M5: in case (c) no next decision is named).
- R-H1 PASS (arms and contrasts are what the text says; every stand-in named).
- R-H1b N/A until the code round (traces carried as code items (a)–(e)).
- R-H2 PASS. R-H2a PASS (3 batch dof handled; no floor). R-H2b N/A (no run). R-H3 PASS. R-H6 PASS. R-H7 PASS. R-H8 PASS (predictions in this note, before any run). R-H11 PASS (seed 5, preliminary). R-H14 PASS (rev 2 has new content).
R-H0a: PARTLY_ANSWERED
ROW: FAIL
VERDICT: BLOCK (M5 STRUCTURAL)

## Rev 2 audit at md5 625a40c1 (theory expert, dispatcher fork; job 20261213-232335_BGKSTEP_audit_804f)
CONTRACT: bs_optimizer/active/inbox/2026-12-01_1320_active-admin-am4_BGKSTEP-rev2.md md5 625a40c1f654fcacd4c25d5a29de418f (md5sum checked)
contract_md5=625a40c1f654fcacd4c25d5a29de418f
DECISION: is "the one-step best gain loses over several steps" (owner answer section 4(a); knowledge R14) a per-step artifact (sign handling of prior and reading, the gain range, the gain's estimator, the readout, or code), so that one-step targets stay valid for the memory design, or a path effect that needs a multi-step target from theory? Decided separately for MSE and for CE.
QUOTE: bs_optimizer/active/inbox/2026-12-01_1320_active-admin-am4_BGKSTEP-rev2.md | the selection-to-F gap (xsep loss change at g†_t minus F loss change at g†_t)
QUOTE: bs_optimizer/active/inbox/2026-12-01_1320_active-admin-am4_BGKSTEP-rev2.md | cross-arm difference of the arm against A1 grows positive over steps 50–100

### RULINGS (BEST_STEP.md, verbatim; obeyed?)
- L9 "The only cap is the edge of $R$ (§3). There is no ball, damping, radius, fraction or trust level, and no frozen kernel; nothing is truncated." Obeyed: cap-set labelled, never "inside R".
- L21 "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." Obeyed: the order-1 fits choose steps and are labelled; decisions read real-loss contrasts on F.
- L23 "No distributional form (no Gaussian) is assumed. No per-mode trust levels." Obeyed.
- §8 L191 "Anything about more than one step or about the final loss." Obeyed: trajectories are fact-based; a path outcome goes to theory as new mathematics.

### Scope
Since md5 9d097bce (my last audit) the diff (796df37..fe55237) is run specs only: bgkstep_smoke listed, commands, run_bgk.sh interface, CHANGES item 11. No arm, reading, threshold, decision rule or prediction changed. So M5 stands unchanged. R-H0p was re-run on the whole contract and found M6.

### M5 (STRUCTURAL; R-H0p, R-H00; contract L65–L72, L136–L148): still open, the revision does not answer it
The text and minimal fix are in the section above (job 20261213-204308): (a) "that arm" is undefined with one row per loss; (b) "grows positive" has no numerical rule or key, and its per-sequence SE has no `_t3` count; (c) no row when the arm's own rule loses to 0.1 at its own states. Added:
- (d) The rows have no precedence: the sign (or gain-range) row and the artifact row (selection gap or α beyond the counts) can both hold, and the mark rule scores one row. Fix: the artifact row is read first (an estimator or readout fault is fixed before the target rows are read), then sign, then gain range.

### M6 (STRUCTURAL; R-H0p, R-H1; contract L56, L69, L146): the selection-to-F gap has the wrong sign
- The contract defines the gap as xsep loss change minus F loss change, and reads "resolved > 0" as the winner's curse. A loss change is loss after minus before (negative = a decrease; J̄ is a loss, L123). g† is picked to minimise the xsep loss, so an optimistic xsep gives xsep change < F change: the gap as written is NEGATIVE.
- So condition (iv) "resolved > 0 at ≤ 1" passes however large the winner's curse is, the artifact row never fires on it, and a selection bias can be read as a path effect.
- Minimal fix (L56): "the selection-to-F gap: F loss change at g†_t minus xsep loss change at g†_t (loss change = after minus before; positive = xsep more optimistic)". (iv), the artifact row and the key n_selgap_pos then stand.
- This is partly my text: this note's definition read "ΔL_xsep(g†) − ΔL_F(g†) as loss changes, positive = xsep more optimistic", which contradicts itself. That definition (line 71) is superseded here, before any run: selgap = F loss change minus xsep loss change at g†. The PREDICT lines n_selgap_pos (0–3, MSE and CE) predict resolved optimism counts and are unchanged.

### Non-blocking
W5–W7 of the section above stand.

### Row
- R-H0p FAIL (M5, M6).
- R-H0 PASS (Decision, Needed?, Lookups present).
- R-H0a PARTLY_ANSWERED: THEORY.md Theorem 4.10(2) and Lemma 4.1(2) give the one-step order-1 statements; real-loss contrasts at the arms' states and the trajectories are measurements.
- R-H00 FAIL (M5: in case (c) no next decision is named).
- R-H1 FAIL (M6: the printed gap as defined is not the winner's curse the text names).
- R-H1b N/A until the code round (code items (a)–(h)).
- R-H2 PASS. R-H2a PASS. R-H2b N/A (no run). R-H3 PASS. R-H6 PASS. R-H7 PASS. R-H8 PASS (predictions in this note, before any run; modal rows MSE path 45%, CE per-step 50%). R-H11 PASS. R-H14 PASS.
R-H0a: PARTLY_ANSWERED
ROW: FAIL
VERDICT: BLOCK (M5, M6 STRUCTURAL)

## Rev 3 audit (theory expert, dispatcher fork; job 20261214-003340_BGKSTEP_audit_c8cc, HEAD b6a3321)
CONTRACT: bs_optimizer/active/inbox/2026-12-01_1320_active-admin-am4_BGKSTEP-rev2.md md5 9755552db1c69cc1094e5f73c7f4039a (md5sum checked)
contract_md5=9755552db1c69cc1094e5f73c7f4039a
DECISION: is "the one-step best gain loses over several steps" (owner answer section 4(a); knowledge R14) a per-step artifact (sign handling of prior and reading, the gain range, the gain's estimator, the readout, or code), so that one-step targets stay valid for the memory design, or a path effect that needs a multi-step target from theory? Decided separately for MSE and for CE.
QUOTE: bs_optimizer/active/inbox/2026-12-01_1320_active-admin-am4_BGKSTEP-rev2.md | a resolved selection gap or α uphill at more readouts than condition (iv) allows; or a replay failure
QUOTE: bs_optimizer/knowledge/facts/DF1.md | resolved negative (prior points uphill on fresh data) at k = 60 and 100 only

### RULINGS (BEST_STEP.md, verbatim; obeyed?)
- L9 "The only cap is the edge of $R$ (§3). There is no ball, damping, radius, fraction or trust level, and no frozen kernel; nothing is truncated." Obeyed: cap-set labelled, never "inside R".
- L21 "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." Obeyed: the order-1 fits choose steps and are labelled; decisions read real-loss contrasts on F.
- L23 "No distributional form (no Gaussian) is assumed. No per-mode trust levels." Obeyed.
- §8 L191 "Anything about more than one step or about the final loss." Obeyed: trajectories are fact-based.

### Delta on the md5 625a40c1 audit
- M5(a) met (both A2 and A3). M5(b) met (2 SE_seq rule and keys for (v)). M5(c) met (row 4). M5(d) met as I wrote it, but see M7.
- M6 met: selgap = F loss change minus xsep loss change (cause 4(b)); (iv), row 1 and n_selgap_pos stand.
- Readout check against DF1/DF2 (new): objects match (same states, F, batch seeds, design scale and cap).

### M7 (STRUCTURAL; R-H00, R-H0p; contract L138–L150): the artifact row, read first, takes the CE outcome before the run
- Row 1 holds when α on F is resolved uphill at ≥ 2 window readouts at A2's or A3's states, and it is read before the sign, gain-range and gain rows.
- An uphill carried prior is not an estimator or readout fault. It is the case the sign row is about (the step's best coefficients have opposite signs).
- It is nearly known at CE: DF1 has the prior-only scale resolved negative on A2's own states at t = 60 and 100, both inside the CE window (that reading is η̂* on xsep, not α on F, so this is strong evidence, not a certainty). My own PREDICT n_alpha_neg_A2 is 5–10.
- So CE records "artifact", which names no next item ("named and fixed per step", and there is nothing to fix in a prior's sign), and rows 2–4 are masked. The Decision's sign against gain-range question is then not answered on CE, and my CE modal row (sign 35%, gain range 15%) cannot be recorded.
- This comes partly from my M5(d) ("artifact first"), which I wrote without removing the α clause from that row.
- Minimal fix: (i) row 1 reads "a resolved selection gap at more readouts than condition (iv) allows, or a replay failure" (drop "or α uphill"); (ii) add after row 4: "per-step, carried prior: α on F resolved < 0 at more than 1 window readout at A2's or A3's states, and rows 2–4 do not hold; next item: the prior's form (D6, D4); one-step targets stay valid." Condition (iv) keeps its α clause, so a path reading is still blocked. Order: artifact, sign, gain range, gain, carried prior, path, indeterminate. No arm, reading, key or PREDICT line changes.
- Scoring with the fix: the modal rows stand (MSE path 45%, CE per-step 50%, per-step = rows 1–4 and the carried-prior row). The gain row of M5(c) stays at 5% MSE, 10% CE.

### Non-blocking
- W8 (code round): `design()` is nested inside a function of bestgain_grid.py (L220), so it cannot be imported; bgk_read.py has to reproduce it (design_cap, L119, imports). Code item (i)'s readout check is what tests the copy; also run it on ρ̂₃₂ and η̂* for the pool cap set on MSE.
- W9: print n_selgap_pos_A2 and n_alpha_neg_A3 too; condition (iv) and row 1 read them and the key list does not name them.
- W10: the MSE bullet under the outcome table says the sign row reads A1's, A2's and A3's states; row 2 says A2's or A3's. Say A1's is a readout.

### Row
- R-H0p FAIL (M7: an uphill prior is read as an estimator or readout artifact).
- R-H0 PASS (Decision, Needed?, Lookups present).
- R-H0a PARTLY_ANSWERED: THEORY.md Theorem 4.10 and Lemma 4.1(2) give the one-step statements; contrasts at the arms' states and the trajectories are measurements.
- R-H00 FAIL (M7: on CE the recorded row names no next decision).
- R-H1 PASS (M6 fixed; stand-ins named). R-H1b N/A until the code round (items (a)–(j), W8).
- R-H2 PASS. R-H2a PASS. R-H2b N/A (no run). R-H3 PASS. R-H6 PASS. R-H7 PASS. R-H8 PASS (predictions in this note, before any run). R-H11 PASS. R-H14 PASS (new content).
R-H0a: PARTLY_ANSWERED
ROW: FAIL
VERDICT: BLOCK (M7 STRUCTURAL)

## Rev 4 audit (theory expert, dispatcher fork; job 20261214-012351_BGKSTEP_audit_1dc0, HEAD 6b9dfda)
CONTRACT: bs_optimizer/active/inbox/2026-12-01_1320_active-admin-am4_BGKSTEP-rev2.md md5 8976d3887f86b2215f1ed28365424f72 (md5sum checked)
contract_md5=8976d3887f86b2215f1ed28365424f72
DECISION: is "the one-step best gain loses over several steps" (owner answer section 4(a); knowledge R14) a per-step artifact (sign handling of prior and reading, the gain range, the gain's estimator, the readout, or code), so that one-step targets stay valid for the memory design, or a path effect that needs a multi-step target from theory? Decided separately for MSE and for CE.
QUOTE: bs_optimizer/active/inbox/2026-12-01_1320_active-admin-am4_BGKSTEP-rev2.md | so the xsep loss change at g†_t is optimistic. This is by design
QUOTE: bs_optimizer/active/inbox/2026-12-01_1320_active-admin-am4_BGKSTEP-rev2.md | a resolved selection gap at more readouts than condition (iv) allows; or a replay failure

### RULINGS (BEST_STEP.md, verbatim; obeyed?)
- L9 "The only cap is the edge of $R$ (§3). There is no ball, damping, radius, fraction or trust level, and no frozen kernel; nothing is truncated." Obeyed: cap-set labelled, never "inside R".
- L21 "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." Obeyed: the order-1 fits choose steps and are labelled; decisions read real-loss contrasts on F.
- L23 "No distributional form (no Gaussian) is assumed. No per-mode trust levels." Obeyed.
- §8 L191 "Anything about more than one step or about the final loss." Obeyed: trajectories are fact-based; a path outcome goes to theory as new mathematics.

### Delta on the rev 3 audit
- M7 met: row 1 no longer holds on an uphill α; row 5 "per-step, carried prior" reads it after the sign, gain-range and gain rows; (iv) keeps its α clause. "Per-step" in the mark rule is rows 1–5.
- W9 (keys n_selgap_pos_A2, n_alpha_neg_A3) and W10 (A1's states a readout in the MSE sign row) met. W8 stays with the code round.
- The diff against 9755552d changes nothing else. R-H0p was re-run on the whole contract and found M8.

### M8 (STRUCTURAL; R-H0p, R-H1, R-H00; contract L69, L119, L138): an in-sample optimism the design has by construction is read as an artifact, ahead of every target row
- The gap is F loss change minus xsep loss change at g†_t, and the scale numerator reads the same xsep. At order 1, cap not binding, with d the unscaled direction, μ = ∇L·d and ξ = ḡ_xsep·d − μ: the step is −((μ+ξ)/d^TGd) d, and the expected gap is E ξ²/d^TGd > 0 at every g, with or without selection among gains (THEORY.md Lemma 3.5: a scale must be read apart from what it is scored on). No forecast that it is small exists: DF1 finds the per-batch CE scale sign mixed at 2/15 to 6/15 gains, so the noise is of the order of the signal at some states.
- So a resolved positive gap at 2 or more window readouts is expected with nothing wrong. Row 1 is read first: the loss then records "artifact", which names no next item (there is nothing to fix in a by-design in-sample reading), and rows 2–5 (sign, gain range, gain, prior) are masked. This is M7's failure with the gap in place of α. L119 says the bias "enters a decision only through condition (iv)", which row 1 contradicts.
- Nor is the gap a path blocker: every deciding contrast is on F, which the selection never sees. A selection bad enough to matter shows as the own rule losing to 0.1 on F, which (iii) and row 4 already read.
- This comes from my own text: M5(d) "artifact first" with the gap in that row, and M6, whose sign fix made the row able to fire. I did not re-check the row after that fix.
- Minimal fix: (i) row 1 reads "a replay or check failure (cause 1)"; (ii) drop the selection-gap clause from (iv) and keep its α clause; (iii) L119: "The bias is printed as the selection-to-F gap (cause 4b), a readout; it enters no decision. Its consequence is read on F by (iii) and row 4." Cause 4(b), the keys and the PREDICT lines stay. No arm, run or reading changes.
- My n_selgap_pos lines (0–3) stay as written, before any run. Their stated basis ("only the selection bias is systematic") is wrong: the scale fit is in-sample too, so a miss on the high side would not be a surprise. The modal rows stand (MSE path 45%, CE per-step 50%).

### Non-blocking
- W11: the path conditions do not name the gain-range contrast. A resolved J̄(same-sign) − J̄(family) < 0 favours a larger g, so it cannot explain 0.1 ending lower; print its counts at A2's and A3's states beside any path outcome.
- W12: (ii) and (iv) count window readouts (MSE t = 50…100), but the printed n_* keys count all 10. The window count is read from the per-readout table; print it as its own key.
- W13: row 2 and the seed trigger use A4 − A1 at K on CE, but se_d is printed for A2 and A3 only; print se_d_A4_A1_t100.
- W14: citations. "Per-step causes first" is CHARTER L409 (L426 is "Tests run in parallel"). "Never login05" (L271) is superseded by the owner's 2026-12-07 clarification (pick a close-to-empty node). L24 calls the E12(d) floor "under review"; THEORY.md §8(d) now sets no floor by default.
- W15: R-H8 asks for flops; L268 defers them to the code round. The walls are given; state the printed flops in the RUN NOTE.

### R-H0p on the whole contract
Objects: the design's own one-step rules; R enters only through the labelled cap estimate; best gain, ĝ and g†_t keep separate names; no reference is a bar; no ranking; no forecast from early training; end losses are fact-based; per-step causes precede the path reading and the tests run in parallel as the owner ruled. The one reading rule the theory does not allow is M8.

### Row
- R-H0p FAIL (M8: an expected in-sample optimism read as an artifact).
- R-H0 PASS (Decision, Needed?, Lookups present).
- R-H0a PARTLY_ANSWERED: THEORY.md Theorem 4.10(2) and Lemma 4.1(2) give the one-step order-1 statements; real-loss contrasts at the arms' states and the trajectories are measurements.
- R-H00 FAIL (M8: the likely recorded row names no next decision).
- R-H1 FAIL (M8: the gap measures in-sample scale fit plus selection, not the winner's curse alone that L56 names).
- R-H1b N/A until the code round (items (a)–(j), W8). R-H2 PASS. R-H2a PASS. R-H2b N/A (no run). R-H3 PASS. R-H6 PASS. R-H7 PASS. R-H8 PASS (predictions in this note, before any run; walls given; W15). R-H11 PASS (seed 5, preliminary). R-H14 PASS (rev 4 answers M7 with new content).
R-H0a: PARTLY_ANSWERED
ROW: FAIL
VERDICT: BLOCK (M8 STRUCTURAL)

## Rev 5 audit (theory expert, dispatcher fork; job 20261214-020303_BGKSTEP_audit_8797, HEAD 23f3a64)
CONTRACT: bs_optimizer/active/inbox/2026-12-01_1320_active-admin-am4_BGKSTEP-rev2.md md5 55ef2ec739538258f8c085840047cfff (md5sum checked; diffed against the rev 4 text at d2368fa, md5 8976d388)
contract_md5=55ef2ec739538258f8c085840047cfff
DECISION: is "the one-step best gain loses over several steps" (owner answer section 4(a); knowledge R14) a per-step artifact (sign handling of prior and reading, the gain range, the gain's estimator, the readout, or code), so that one-step targets stay valid for the memory design, or a path effect that needs a multi-step target from theory? Decided separately for MSE and for CE.
QUOTE: bs_optimizer/active/inbox/2026-12-01_1320_active-admin-am4_BGKSTEP-rev2.md | The selection-to-F gap is a readout that decides nothing; its consequence is read on F by (iii) and row 4.
QUOTE: bs_optimizer/active/inbox/2026-12-01_1320_active-admin-am4_BGKSTEP-rev2.md | A replay or check failure (cause 1):** a code fault; it is named and fixed before any other row is read.

### RULINGS (BEST_STEP.md, verbatim; obeyed?)
- L9 "The only cap is the edge of $R$ (§3). There is no ball, damping, radius, fraction or trust level, and no frozen kernel; nothing is truncated." Obeyed: cap-set labelled, never "inside R".
- L21 "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." Obeyed: the order-1 fits choose steps and are labelled; decisions read real-loss contrasts on F.
- L23 "No distributional form (no Gaussian) is assumed. No per-mode trust levels." Obeyed.
- §8 L191 "Anything about more than one step or about the final loss." Obeyed: trajectories are fact-based; a path outcome goes to theory as new mathematics.

### Delta on the rev 4 audit
- M8 met, as the minimal fix: row 1 reads only a replay or check failure; (iv) keeps its alpha clause only; the selection-to-F gap is a readout (contract L119, L124). Keys, PREDICT lines, arms and runs unchanged.
- A winner's curse in g†_t is still read per step: g† is selected on xsep and scored on F, so (iii) and row 4 see it before any path reading.
- THEORY.md changed since rev 4's audit (bb998bf: new §5.14, §10.2 replaced). The contract cites neither and makes no per-flop decision. No bearing.

### R-H0p on the whole contract
Objects are the design's own one-step rules; R enters only through the labelled cap estimate; ĝ and g†_t keep their names apart from the best gain; no published optimizer is run or ranked; no forecast from early training; end losses are fact-based; per-step readings come before the path reading, per loss; the runs in parallel with BGPRIOR follow the owner's ruling. Every recordable row names a next step (R-H00): rows 2-5 an item, row 6 owner and theory, row 7 seed 6, row 1 a code fix. PASS.

### Before any run: scoring of the modal rows (mark rule, owed item (1))
Row 1 is now only a code fault, so it is not a scored outcome. "Per-step" for the pattern score is rows 2-5 (contract L129 says 1-5). If row 1 holds, the fault is fixed, the runs are redone, and the row recorded then is scored. Probabilities unchanged: MSE path 45%, CE per-step 50%.

### Non-blocking (no revision needed for these)
- W16: L129 "rows 1-5" should read "rows 2-5" (as above).
- Still open from rev 4: W11 (print the gain-range counts beside a path outcome), W12 (print window counts for (ii) and (iv)), W13 (se_d_A4_A1_t100), W14 (citations; "never login05" at L271 is superseded), W15 (flops in the RUN NOTE). W8 is for the code round.

### Row
- R-H0p PASS.
- R-H0 PASS (Decision, Needed?, Lookups present).
- R-H0a PARTLY_ANSWERED: THEORY.md Theorem 4.10(2) and Lemma 4.1(2) give the one-step order-1 statements; real-loss contrasts at the arms' states and the trajectories are measurements.
- R-H00 PASS. R-H1 PASS. R-H1b N/A until the code round (code items (a)-(j), W8).
- R-H2 PASS. R-H2a PASS. R-H2b N/A (no run). R-H3 PASS. R-H6 PASS. R-H7 PASS. R-H8 PASS (predictions in this note, before any run; walls given; W15). R-H11 PASS (seed 5, preliminary). R-H14 PASS (rev 5 answers M8 with new content).
R-H0a: PARTLY_ANSWERED
ROW: PASS
VERDICT: PASS

## Rev 6 audit (theory expert, dispatcher fork; job 20261214-033201_BGKSTEP_audit_6cdd, HEAD e0004d2)
CONTRACT: bs_optimizer/active/inbox/2026-12-01_1320_active-admin-am4_BGKSTEP-rev2.md md5 39000479615a09dc4cf25068d97f3655 (md5sum checked; word-diffed against the rev 5 text at bd71415, md5 55ef2ec7)
contract_md5=39000479615a09dc4cf25068d97f3655
DECISION: is "the one-step best gain loses over several steps" (owner answer section 4(a); knowledge R14) a per-step artifact (sign handling of prior and reading, the gain range, the gain's estimator, the readout, or code), so that one-step targets stay valid for the memory design, or a path effect that needs a multi-step target from theory? Decided separately for MSE and for CE.
QUOTE: bs_optimizer/active/inbox/2026-12-01_1320_active-admin-am4_BGKSTEP-rev2.md | replays steps 1–50 with the g† values a3a recorded
QUOTE: bs_optimizer/active/inbox/2026-12-01_1320_active-admin-am4_BGKSTEP-rev2.md | that name the label bgkstep_mse_a3 are scored on bgkstep_mse_a3b

### RULINGS (BEST_STEP.md, verbatim; obeyed?)
- L9 "The only cap is the edge of $R$ (§3). There is no ball, damping, radius, fraction or trust level, and no frozen kernel; nothing is truncated." Obeyed: cap-set labelled, never "inside R".
- L21 "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." Obeyed: the order-1 fits choose steps and are labelled; decisions read real-loss contrasts on F.
- L23 "No distributional form (no Gaussian) is assumed. No per-mode trust levels." Obeyed.
- §8 L191 "Anything about more than one step or about the final loss." Obeyed: trajectories are fact-based; a path outcome goes to theory as new mathematics.

### Delta on the rev 5 audit (passed)
- Changes are run cost only: minutes, A3 (MSE) in two labels, cost table, owner's yes. Arms, sets, readings, conditions, outcome table and PREDICT ranges are unchanged.
- The split does not change the measured object: a3b replays A3 from θ_0 with a3a's recorded g† and checks θ and m⁻ at t = 50 to the replay tolerance, so steps 1-100 are one trajectory under the same rule. A mismatch stops.
- THEORY.md since rev 5's audit: Proposition 5.12a and the corollary of Proposition 5.10 (a comparison of gains or memories states the scale each arm is stepped at). The contract states it: each arm and each contrast is at the design's own scale and cap. No bearing on the reading rules.

### PREDICT lines for the renamed label (contract: the theory admin renames them; this note is append-only, so they are re-stated here; ranges, references and probabilities unchanged, written before any run)
PREDICT: bgkstep_mse_a3b | d_A3_A1_t10 | -5 5 | request L110, 65% [fact]
PREDICT: bgkstep_mse_a3b | d_A3_A1_t100 | 0 inf | request L111, 70% [fact]
PREDICT: bgkstep_mse_a3b | d_A3_A1_t100 | 10 40 | request L112, 55% [fact]
PREDICT: bgkstep_mse_a3b | d_A3_A2_t100 | -10 10 | request L113, 60% [fact]
PREDICT: bgkstep_mse_a3b | dth_rel_A3_t100 | 0.2 1.0 | 55% [fact: as A2, A3's g† near ppool's early level]
The five lines above that name bgkstep_mse_a3 are superseded; that label no longer exists and they are not scored.

### Non-blocking
- W16 and W11-W15 of the earlier audits stand as written. W8 stays with the code round.
- W17 (code round): bgkstep_mse_a3b needs A2's per-sequence held-out as well as A1's from bgkstep_mse_a12 (d_A3_A2_t100); the contract's New-code line names only A1's.

### Row
- R-H0p PASS (objects unchanged: the design's own one-step rules, R only through the labelled cap estimate, no reference is a bar, no forecast from early training, per-step readings before the path reading, per loss).
- R-H0 PASS (Decision, Needed?, Lookups present).
- R-H0a PARTLY_ANSWERED: THEORY.md Theorem 4.10(2) and Lemma 4.1(2) give the one-step order-1 statements; real-loss contrasts at the arms' states and the trajectories are measurements.
- R-H00 PASS. R-H1 PASS. R-H1b N/A until the code round. R-H2 PASS. R-H2a PASS. R-H2b N/A (no run). R-H3 PASS. R-H6 PASS. R-H7 PASS. R-H8 PASS (predictions in this note, before any run; walls restated; W15). R-H11 PASS (seed 5, preliminary). R-H14 PASS (rev 6 answers the code finding with a changed run plan).
R-H0a: PARTLY_ANSWERED
ROW: PASS
VERDICT: PASS

### Score: bgkstep_smoke (job 20261214-052521_BGKSTEP_score_judgement_646e)
SCORED: bgkstep_smoke | contract rev 2: the nine labels run with YSMOKE=1 on CPU and print `BGKSTEP OK (bgkstep_smoke)` last; no PREDICT line names this label | 9 of 9 STEP lines exit 0; `BGKSTEP OK (bgkstep_smoke)`; PROVENANCE UNCHANGED ($SCRATCH/hn_logs/node/bgkstep_smoke.log L496; md5 59654960) | check | not scorable: cut-size CPU smoke (3 steps, F 256, 2 batches), code paths only, no number read

### Score: bgkstep_mse_a12 (job 20261214-063629_BGKSTEP_score_judgement_1e7a)
SCORED: bgkstep_mse_a12 | request L108, L109 (d_A2_A1_t10, d_A2_A1_t100; known readouts) | d_A2_A1_t10 = 4.15625 in [4.155, 4.165]; d_A2_A1_t100 = 24.0103 in [24.005, 24.015] ($SCRATCH/hn_logs/bso_BGKSTEP/bgkstep_mse_a12/run.log L244-L245; REPLAY OK for A1 and A2, L119-L120, L230-L231) | held | the replayed arms are the logged runs; seed 5, preliminary
SCORED: bgkstep_mse_a12 | this note, dth_rel_A2_t100 0.2 to 1.0 (60%) | dth_rel_A2_t100 = 0.79133 (run.log L259) | held | seed 5, preliminary
SCORED: bgkstep_mse_a12 | this note, dm_rel_A2_t100 0.5 to 3 (60%) | dm_rel_A2_t100 = 7.6337 (run.log L260) | missed | cause readout (the normalisation): the distance is divided by the norm of m-(A1), which falls from 31.3 (t=30) to 1.84 (t=100) while m-(A2) stays 11.5 to 24.6 (CPU read of out/states_A1, states_A2 m_weight); divided by m-(A2) it is 0.98 at t=100; the value was 0.45 to 0.97 up to t=60 (run.log L249-L254). Post hoc. No decision, condition (i)-(v) or theory statement reads this key, so no new task

### Score: bgkstep_ce_run (job 20261214-093239_BGKSTEP_score_judgement_86e6)
SCORED: bgkstep_ce_run | this note and request L133-L138 (the bgkstep_ce_run PREDICT lines) | none: the pre-run reproduction check did not print REPRO OK (the Shifter image failed to mount on login13), so no arm ran ($SCRATCH/hn_logs/node/bgkstep_ce_run_repro.log L1; check_repro_2026-12-14_165439_2302405_Rqoy_login13.log L1-L5; bgkstep_ce_run.done: exit=REPRO_FAIL) | check | not scorable: no prediction tested, all stay open for a rerun under the same RUN line; a node or filesystem failure, not a reading of the code or of the theory

## Rev 7 audit (theory expert, dispatcher fork; job 20261214-121918_BGKSTEP_audit_2079, HEAD 50895f22)
CONTRACT: bs_optimizer/active/inbox/2026-12-01_1320_active-admin-am4_BGKSTEP-rev2.md md5 ff025e24dbe168dbc6b760527c52aafa (md5sum checked; word-diffed against the rev 6 text at 5e32b643, md5 39000479)
contract_md5=ff025e24dbe168dbc6b760527c52aafa
DECISION: is "the one-step best gain loses over several steps" a per-step artifact (sign handling, gain range, estimator, readout, code), so that one-step targets stay valid for the memory design, or a path effect that needs a multi-step target from theory? Decided separately for MSE and for CE.

### RULINGS (BEST_STEP.md)
- L9 "The only cap is the edge of R": obeyed; cap-set labelled, never "inside R".
- L21 "no partial sum is a result": obeyed; order-1 fits are design stand-ins and are labelled.
- L23 "No distributional form": obeyed.
- §8 L191 "Anything about more than one step or about the final loss": obeyed; trajectories are fact-based.

### The rev 7 change
Two labels renamed (bgkstep_ce_run2, bgkstep_smoke2) after a container mount failure before any arm ran; the measured walls recorded. Arms, sets, readings, conditions, outcome table and ranges unchanged. No objection. The measured 38 min for bgkstep_mse_a12 against 32 stated puts a3b near 48 min at the same ratio, still under the 55-min split line (not blocking).

### Re-check of the whole contract against facts made since the rev 6 audit (DF79, DF82, DF97, DF105, DF88)
M9 (STRUCTURAL; R-H0 wrong answer, R-H00). The Needed? block says these readings are not measured ("none is measured yet", L195; L190-L193 list alpha on F and the free-sign and same-sign fits as absent). DF82 (CE, OH1 v4 arm 1 = A2 at k = 60, 100, arm 2 = A1 at k = 60, 100; F seed 31021, batches 41000-41007, signfit.py) and DF97 (MSE, A2 at k = 100) hold them.
M10 (STRUCTURAL; R-H00, R-H8). DF82 has alpha on F at A2's states -0.556515 (SE 0.0638) at k = 60 and -1.20842 (SE 0.052) at k = 100: resolved < 0 at two window readouts, so condition (iv) fails on CE whatever the other labels print (given the replay, which DF105 already reproduced for this run). So on CE no path reading is possible, and with a passing replay the outcome cannot be indeterminate: row 5 holds when rows 2-4 do not. The contract still asks CE's per-step-against-path question (L24), scores "CE per-step (50%)" as a prediction (L134) and keeps a CE indeterminate trigger. What the CE labels still decide is which per-step row holds, hence the next item (free sign, gain range, gain, or prior's form). Minimal fix, no arm, run, reading or rule changed: cite DF79, DF82, DF97, DF105, DF88 as known readouts at those points; state that CE's path row is excluded by DF82 and that row 5 is the known fallback, not a product of these runs; mark the CE modal row as known in advance.

### Theory's own prediction lines, marked (written before bgkstep_ce_run2; ranges unchanged)
- "CE modal row: per-step (50%)" is decided by DF82 as above: it is known and is not scored.
- Known readouts inside the CE counts (2 of 10 each, t = 60, 100 at A2's states): n_alpha_neg_A2 (both resolved < 0); n_free_vs_same_neg_A2 (neither resolved < 0); n_same_vs_fam_neg_A2 (k = 100 resolved < 0, k = 60 not); n_d01_05_pos_A2 and n_d01_10_pos_A2 (both positive). At A1's states (DF82 arm 2): n_alpha_neg_A1 has k = 100 negative and k = 60 positive.
- MSE, A2 at t = 100 (DF97): alpha > 0 and free = same = family are known readouts; its contrasts were read on 8 batches, the contract's 4 among them.

### PREDICT lines for the renamed label (contract: the theory admin renames them; this note is append-only, so they are re-stated here; ranges, references and probabilities unchanged, written before any run of the label)
PREDICT: bgkstep_ce_run2 | d_A2_A1_t10 | 0.10935 0.10945 | request L133, 95% [known readout: replay of ce_s5_a{1,2}.json, 0.109376]
PREDICT: bgkstep_ce_run2 | d_A2_A1_t100 | 0.01805 0.01815 | request L134, 95% [known readout: replay, 0.018133]
PREDICT: bgkstep_ce_run2 | d_A3_A1_t10 | 0.05 0.2 | request L135, 65% [fact]
PREDICT: bgkstep_ce_run2 | d_A3_A1_t100 | 0.01 0.06 | request L136, 60% [fact]
PREDICT: bgkstep_ce_run2 | d_A4_A1_t10 | -inf 0 | request L137, 55% [derived: MEMORY_GAIN §11.2 + fact]
PREDICT: bgkstep_ce_run2 | d_A4_A1_t100 | -inf 0 | request L138, 50% [derived + fact]
PREDICT: bgkstep_ce_run2 | dth_rel_A2_t100 | 0.1 0.8 | 55% [fact: CE gap +0.018 × floor at t=100, small against MSE's]
PREDICT: bgkstep_ce_run2 | dm_rel_A2_t100 | 0.3 2 | 55% [fact]
PREDICT: bgkstep_ce_run2 | dth_rel_A3_t100 | 0.2 1.0 | 55% [fact: A3 censored at g = 1 follows the reading in full]
PREDICT: bgkstep_ce_run2 | censor_top_A3 | 50 100 | 70% [fact: CE g† = 1 at all three BESTGAIN states; percent of steps with g† = 1]
The ten lines above that name bgkstep_ce_run are superseded; that label measured nothing (scored as check) and they are not scored again.

QUOTE: bs_optimizer/active/inbox/2026-12-01_1320_active-admin-am4_BGKSTEP-rev2.md | MSE arm 1 k = 100); none is measured yet.
QUOTE: bs_optimizer/knowledge/facts/DF82.md | | a1 k60 | −0.556515 | 0.0638 |
QUOTE: bs_optimizer/knowledge/facts/DF82.md | | a1 k100 | −1.20842 | 0.052 |

### Row
- R-H0p PASS (objects unchanged: the design's own one-step rules, R only through the labelled cap estimate, no reference is a bar, no forecast from early training, per loss).
- R-H0 FAIL (M9). R-H0a PARTLY_ANSWERED: THEORY.md Theorem 4.10(2) and Lemma 4.1(2) give the one-step order-1 statements; the real-loss contrasts at the arms' states and the trajectories are measurements.
- R-H00 FAIL (M10). R-H1 PASS. R-H1b N/A (code round; run_bgk.sh labels). R-H2 PASS. R-H2a PASS. R-H2b PASS (the three runs so far are scored). R-H3 PASS. R-H6 PASS. R-H7 PASS. R-H8 FAIL (M10: the CE modal row is scored as a prediction though decided). R-H11 PASS (seed 5, preliminary). R-H14 PASS.
R-H0a: PARTLY_ANSWERED
ROW: FAIL
VERDICT: BLOCK (M9, M10 STRUCTURAL)

## Rev 8 audit (theory expert, dispatcher fork; job 20261214-123927_BGKSTEP_audit_4a56, HEAD c89d9a23)
CONTRACT: bs_optimizer/active/inbox/2026-12-01_1320_active-admin-am4_BGKSTEP-rev2.md md5 7b4e9b6344804ae17bf3e20849637414 (md5sum checked; word-diffed against the rev 7 text at 8d51f1d3, md5 ff025e24)
contract_md5=7b4e9b6344804ae17bf3e20849637414
DECISION: is "the one-step best gain loses over several steps" a per-step artifact (sign handling, gain range, estimator, readout, code), so that one-step targets stay valid for the memory design, or a path effect that needs a multi-step target from theory? Decided separately for MSE and for CE.
QUOTE: bs_optimizer/active/inbox/2026-12-01_1320_active-admin-am4_BGKSTEP-rev2.md | CE has no path reading and no indeterminate outcome: it is per-step, and row 5 (carried prior) is the row that holds if rows 2–4 do not.
QUOTE: bs_optimizer/active/inbox/2026-12-01_1320_active-admin-am4_BGKSTEP-rev2.md | it is recorded as known and is not scored as a prediction, whatever CE's labels print.

### RULINGS (BEST_STEP.md)
- L9 "The only cap is the edge of R": obeyed; cap-set labelled, never "inside R".
- L21 "no partial sum is a result": obeyed; order-1 fits are design stand-ins and are labelled.
- L23 "No distributional form": obeyed.
- §8 L191 "Anything about more than one step or about the final loss": obeyed; trajectories are fact-based.

### M9, M10 (rev 7 block)
- M9 met: DF79, DF82, DF97, DF105, DF108, DF88 are cited and their readouts marked known; "none is measured yet" is gone. The values quoted from DF82 (alpha and the three A2 contrasts at k = 60, 100; alpha at A1's states) and DF97 (alpha 51.325, SE 1.53) match the fact files.
- M10 met: CE's path and indeterminate rows are excluded by DF82 (condition (iv) fails at A2's two resolved readouts, so row 5 holds when rows 2-4 do not, given the replay); the CE labels are justified by rows 2-5 naming different next items; the CE modal row is known and not scored. Rows 2-4 are still open on CE (2 of 10 A2 readouts known, A3 unread). W16 is met ("per-step" is rows 2-5).
- Arms, sets, readings, conditions, outcome rows, stops and PREDICT ranges are unchanged. MSE's question and modal row are untouched: DF97 and DF88 decide none of conditions (ii)-(iv) over the window.

### Theory's own prediction lines, marked (ranges unchanged; before bgkstep_ce_run2)
- DF82 also holds A1's contrasts at k = 60, 100, so n_d01_10_pos_A1 and n_free_vs_same_neg_A1 each contain 2 known readouts of 10 (as n_alpha_neg_A1 does). Known: J(0.1) - J(1.0) resolved > 0 at both; J(free) - J(same) resolved < 0 at neither.

### Non-blocking
- W18: the title still says "rev 7"; the status line says rev 8.
- W19: the "Known readouts" line for A1 lists alpha only; the two contrasts above are known there too.
- W20: DF108's MSE state: bgprior_grid_mse_a2 was launched at 12:37 and had written no grid at 12:46 ($SCRATCH/hn_logs/bso_BGPRIOR/grid_mse_a2 empty), so A1's MSE readout at t = 100 is still unmeasured, as the contract says.
- W11-W15, W17 stand. W8 is for the code round. run_bgk.sh still pins the rev 6 md5 (L52); the contract lists that edit as owed.

### Row
- R-H0p PASS (objects unchanged: the design's own one-step rules, R only through the labelled cap estimate, no reference is a bar, no forecast from early training, per-step readings before the path reading, per loss).
- R-H0 PASS. R-H0a PARTLY_ANSWERED: THEORY.md Theorem 4.10(2) and Lemma 4.1(2) give the one-step order-1 statements; the real-loss contrasts at the arms' states and the trajectories are measurements.
- R-H00 PASS. R-H1 PASS. R-H1b N/A until the code round. R-H2 PASS. R-H2a PASS. R-H2b PASS (the runs so far are scored). R-H3 PASS. R-H6 PASS. R-H7 PASS. R-H8 PASS (predictions in this note before the runs they concern; known readouts marked). R-H11 PASS (seed 5, preliminary). R-H14 PASS (rev 8 answers M9, M10).
R-H0a: PARTLY_ANSWERED
ROW: PASS
VERDICT: PASS
