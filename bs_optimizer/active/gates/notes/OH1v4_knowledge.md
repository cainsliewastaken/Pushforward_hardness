

---
## OH1v4 first round (mid-audit version with late-phase readout): knowledge admin k5, round 4, R-H0p on the whole contract, then earlier findings, then the full row
RULINGS: the verbatim BEST_STEP §0–§1 rulings and §8 non-results this contract touches, with line numbers, are in the RULINGS block of the audit below; k5's full list is `$SCRATCH/hn_logs/held/knowledge_admin5/RULINGS.md`.
Contract: `$SCRATCH/hn_logs/held/active_admin/proposals/`, md5 d9b9ae31b3dc8c4a0c9bbff41c7a5900.
Method: one sub-auditor (KNOWLEDGE AUDITOR; brief `$SCRATCH/hn_logs/held/knowledge_admin5/BRIEF_r4.md`) drafted the audit below (`drafts/r4/OH1v4_knowledge.md`); I own the verdict. I re-read the cited lines for the FAILs I rely on: line 146 (late g_t CE 0.05–0.2 "consistent with F5"): confirmed, uncompared with r3 arm 9 (0.033–0.270) or pi1 (0.41–0.58); lines 90–92: see the overrule.

**Admin overrule (k5):** the draft's R-H0p/R-H2 FAIL on line 92 ("a non-finite loss after a finite real step is a software or arithmetic bug") is **not upheld**. BEST_STEP L79: off R, J "is the network's own objective; it is continuous on $\mathbb R^P$", so a non-finite loss at finite real weights is an arithmetic or software fault wherever the step lies. This is consistent with E10 (ii) and the owner's answer. Line 90 already labels every step "unclassified as to R". The other FAILs stand, so the verdict is unchanged.

# OH1 v4: knowledge-row audit, round 4, first round (knowledge admin k5 sub-auditor, 2026-11-29)

Audited file: `$SCRATCH/hn_logs/held/active_admin/proposals/OH1_v4.md`, **md5 d9b9ae31b3dc8c4a0c9bbff41c7a5900** (188 lines; this version adds the late-phase readout, lines 81–87, and the 250F cost, line 159). It replaces the md5 8d232aa7e1ef2f91b0fc4fa8db6119de version, which was checked at the start of this audit (180 lines). It changed mid-audit, so the whole file was re-read and R-H0p was redone on all of it. Contract line numbers below refer to d9b9ae31.
Read for this audit: BEST_STEP.md (all 199 lines), AUDIT_RUBRIC.md, RULINGS.md (k5), theory/MEMORY_GAIN.md (all 383 lines), ESTIMATORS E10, ON_HOLD OH1 section, closed/README.md and closed/SUMMARY.md OH1 entries, CHARTER.md:380, STATUS.json OH1 and owner_decisions, knowledge SUMMARY, soap/adam/muon FACTS (F1c, F2, F3, F5, F16, F17, F20, AF1–AF4), and RUNS.md (Flags and Divergences classified sections in full, plus every OH1/OH1r3/P3/P1 row). I also checked the logs directly: `bso_OH1_v2_*/summary.txt`, `bso_OH1_v3_ce/*.json` (χ series), `dbg_oh1_gpu1/log.txt`, and bench `bso.py` / `oh1.py` (gain branches).
This is the first k5 round on this contract, so there are no earlier k5 findings.

## RULINGS (BEST_STEP.md, verbatim, with line numbers; and whether the contract obeys each)
- **L9:** "The best step is the lowest-loss step inside the region of convergence $R$ ... The only cap is the edge of $R$. There is no ball, damping, radius, fraction or trust level, and no frozen kernel; nothing is truncated." **Obeyed.** The cap is 0.999·ρ̂₃₂ (the owner allows the guard), and the estimate is never called R (contract L5, L49, L90).
- **L13:** "The batch best step is the same formula with the expected objective given what the step sees: the batch, the full kernel, and the uncertainty on each true kernel mode (what a method with perfect memory could track)." **Obeyed** (L6). But L19 ties "what perfect memory gives" to F20 without F20's stand-in label (R-H0b below).
- **L19:** "The only cap is the edge of the region of convergence: \"there should be no ball or anything similar\"." **Obeyed.** There is no cap/no-cap option.
- **L21:** "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." **Obeyed.** Orders 1, ktr = 1 and m = 1 are labelled truncations (L7, L63–69).
- **L23:** "... No distributional form (no Gaussian) is assumed. No per-mode trust levels. ..." **Obeyed.** The estimator is moment-based, and Theorem 7 is not used (L8, L132).
- **L24:** "... practical optimizers are compared with the expansion truncated where appropriate ... That is a limit of computation, not of the theory." **Obeyed.** Divergences and rises are not read as theory facts (L91, L93).
- **L189 (§8):** "The per-mode form of the expected residual for cross-entropy." **Obeyed.** The gain is never called Theorem 12's χ_k, on CE or anywhere else (L6, L124).
- **L191 (§8):** "Anything about more than one step or about the final loss." **Obeyed.** End-loss predictions are labelled fact-based (L9, L139), and the late-phase readings are one-step only, with "No end-loss claim ... (F17)" (L87).
- **Owner decisions:**
  - cap = edge of R: obeyed.
  - no bar: obeyed (L13, L151).
  - older work redone: obeyed (cited as context).
  - **OH1 held until P3: respected.** CHARTER.md:380 says "OH1 waits for P3's derived memory gain estimator". MEMORY_GAIN is audited (t6) and checked (t7). STATUS.json:382 (owner_decisions) records "OH1 hold condition met ... OH1 v4 contract to be drafted and gated". The contract asks for confirmation (L14, L114) and plans no run before the gate.
  - Stale: L2 says "one line-236 fix pending", but it is merged (git c2c0439, "MEMORY_GAIN line 236 corrected"). The cited commit 6dc6e3d is no longer the current MEMORY_GAIN.

## 1. R-H0p on the whole contract (BEST_STEP terms)
- **R and its edge:** the cap is a root-test estimate (batch-only, order 32, ×0.999 guard), labelled an estimate and checked on a 256-sequence pool. Allowed (E10; the owner allows the guard). One overstatement: L49, "ρ̂ on the batch can only overstate the full-data radius". The batch's true radius is ≥ the full-data radius (fewer sources), but ρ̂ is a root-test estimate with an unvalidated error (KG3; F18/F20: 24→32 spread 5.0–12.5%). So ρ̂ itself can fall on either side (R-S2).
- **Best step / batch best step:** the reference only, not computed. Allowed.
- **Φ_k:** η* is the order-1 O4 scale [truncation]. Allowed.
- **χ_k and the gain:** ppool is MEMORY_GAIN §7's per-tensor pooled estimator, whose target is g* = trP/trS (Theorem 5). It is named "M3's per-direction analogue, not Theorem 12's χ_k" (L6, L124). On CE it is never called χ_k. Allowed.
- **Reference optimizers:** side by side, no bar. Allowed.
- **Errors of estimates:** the 2-paired-SE resolution is the decision's measured resolution. The ppool estimator's own sd, √(v_pool/T), is not compared with the predicted g ranges (R-H0b+ below).
- **Divergence classification: FAIL (misquotes E10).** Contract L92, class (ii): "A non-finite loss after a finite real step is a software or arithmetic bug (E10 ...)". ESTIMATORS.md:104 makes (ii) "a non-finite loss from a step **known to be inside R**". ESTIMATORS.md:103 puts every step that "left R, or may have", or whose R is "known only by an estimate without an error bound", in (i). The contract's own L90 says no step can be certified inside R, so under E10 no step qualifies for (ii). The contract's (ii) also conflicts with the merged ledger classification (RUNS.md:384, "OH1 grid arms 14, 16, 19 (end nan) ... (i) most likely ... (uncapped jvp scale)"). The per-step logging needed for (i) is present (L72: η*, η_t, ρ̂₂₄, ρ̂₃₂, bind flag), which satisfies RUNS.md:389's "for future rows" requirement.

## 2. Earlier k5 findings on this contract
None (first round).

## 3. The row

**R-H0 (Decision, Needed?, Lookups present): PASS.** Decision is at L22–42, Needed? at L95–119, and Lookups at L167–181.

**R-H0b: FAIL** (R-H0b: PARTLY_MEASURED; the contract's own label is right).
- *"Not measured" (L112): "the predictable time-averaged pool over a training run, on either loss". TRUE after the search.*
  - `ppool` appears in no script or log under `$SCRATCH/hn_logs` or the bench; the only hit is the contract itself.
  - The time-averaged gains that were run are not this object:
    - grid arm 9 `gain=ema` (`bso_slurm/arm9`, CE 1.3733, RUNS.md:23) is per direction, vema = 0.95, and includes the current reading (oh1.py:185–191; bso.py:254–259);
    - `gain=pool` (grid arm 8, r3 arm 9, F5, AF2, bso_controls "gain") is per step, current reading included (oh1.py:183; bso.py:252–253);
    - pi1 is per direction and stuck (MEMORY_GAIN Prop. 2).
- *Cited numbers, checked against RUNS.md and the logs. All correct:*
  - r3 step 1 arm 1: 1.4971 / 1.4476 / 1.4597 (RUNS.md:329, :312, :320);
  - arm 9: 1.3741, s5 (RUNS.md:348);
  - arm 10: 1.4987 (RUNS.md:346, s5);
  - v2 const jvp xfit, CE: 1.3321 / 1.2900 / 1.3016 (`bso_OH1_v2_ce*/summary.txt`);
  - v2 MSE: 5.29 / 7.57 / 5.67 (5.2880 / 7.5699 / 5.6717);
  - debug: 1.8978 vs 1.7572 (`dbg_oh1_gpu1/log.txt:13, :23`, verified);
  - F5: CE 0.046–0.224 at rate 0.02 and MSE 0.077–0.681 at rate 0.01 (soap/FACTS.md:108–110);
  - AF4: −0.0194 (adam/FACTS.md:96);
  - F1c rates: CE 0.025 / MSE 0.015;
  - Muon: no facts (muon/FACTS.md, "No facts yet").
- *Labels:*
  - **FAIL, F20 label incomplete (L19).** "F20: 0.954 of SOAP's one-step split is information, at 1 seed, 2 states, CE, preliminary". F20's 0.954 is I : max(O, 0), and "O at both states rests on corner c, which is not a G⁺ solve" (soap/FACTS.md, F20 label of 2026-11-29: "required before any F20 rerun or P5 uses O"). The corners are also stand-ins inside the root-test estimate. The contract uses the number as context for "what perfect memory gives" and for branch (b)'s "operator (F20, P5)" (L25) without the corner-c label.
  - Arm 10 (L107) has no seed label (s5, one run). Arms 9 and 10 are not marked preliminary on their own lines; only the blanket statement at L177 covers them.
  - L160, "P1's measured throughput": P1 never ran on GPU (RUNS.md:339–354 are CPU tests only). The throughputs are k5's t4 and v2 readings (1.27e11 flops in 4.0 s; 2.43e11 in 14.5 s; `active_admin/proposals/P1_mse_scale_vs_cap.md:150`).
  - L47, "lean=1 differs by 2.4e-4 at step 3": the source says 2.4e-4 **relative** (P1_code.md:11), and P1 test_klen gives max rel held 0.00123 (RUNS.md:339).
- *Repeat: FAIL.* Arm 3 re-measures r3 diag arm 9's estimator (per-step pool) on the same base. The contract says what arm 3 separates (L28), but not the label it changes or why that change can alter the answer. The change is 1 run at seed 5, CE only, no cap, to 3 seeds × 2 losses with a fresh per-step ρ̂₃₂ cap.
- *Relevant measurements not cited (no FAIL by themselves; they feed R-H0b+):*
  - grid arms 7 / 8 / 9 (const 1.3600, pool 1.3600, ema 1.3733; CE s5, one run each, RUNS.md:19, 20, 23);
  - `bso_controls_{ce,mse}` gain vs variant at 4 rates per loss (e.g. CE 0.03: 1.3453 vs 1.3459; MSE 0.02: 9.7136 vs 9.7268; RUNS.md:48–49). These are earlier pool-vs-fixed-β₁ readings that bear on the branch-(b) probability.
  - the pi1 χ̂ readings: step 1 0.41–0.58 (jsons: s5 0.412–0.491, s6 0.448–0.584, s7 0.420–0.489); dev runs 0.45–0.52 (FLAG-4); grid 0.50 / 0.44 / 0.42 (`bso_grid_ce.log:5`); arm 10 0.428–0.485.
  - arm 9's pooled χ̂: 0.033–0.270 from k = 110 (verified in `ce_s5_a9.json`; 0.033–0.258 for k > 300).
  - The P3 simulations (RUNS p3_sim, p3_sim2) show the clipped single-reading w depends on the law (sparse 0.34 vs Gaussian 0.64). The contract uses no single-law number, which is correct, and its pi1 shadow is a control only.
- *Late-phase readout (L81–87):*
  - Its "captured fraction" is the F3 / AF1 `frac` quantity taken along the design's step, inside 0.999·ρ̂₃₂ and scored on held-out data.
  - L85, "Its counterpart for SOAP's step is given by P7", is incomplete. SOAP's counterpart is already measured, uncapped and with "membership in R not checked":
    - F3: CE rate 0.02, frac 0.50–1.00 at steps 105–405, s_line 1.9–8 from step 505; MSE late s_line 1.13–3.5;
    - F16: tuned rate, 3 seeds, s_A > 1 throughout from k_x = 495, preliminary;
    - AF1: Adam CE frac 0.17–1.00.
  - None of these is cited.
  - F17 is cited correctly, for "no end-loss claim".
  - The owner's "kernel should be changing the slowest" late: no kernel-drift reading exists in RUNS.md or the facts (searched for "kernel", "drift" and "transport"; only the C2 transport rows and the grid's "transport bug in gain=const arms"). The contract neither claims nor measures kernel drift, so nothing is false. Note that the readout does not measure the owner's premise.
  - F2 / AF1 give late estimated edges far inside (`edge_lin` CE 0.05 SOAP / 0.03 Adam at step 505).

**R-H0b+: FAIL.**
1. **Late g_t (L146): "CE 0.05–0.2, MSE 0.08–0.5, consistent with F5".**
   - F5 is a different estimator on a different trajectory: a per-step pool with the current reading included, prior = SOAP's m with no transport, gradient-energy weighted across tensors, rate 0.02 / 0.01, one run.
   - MEMORY_GAIN predicts that ppool sits **below** a current-reading pool: the coupling is (1 − χ)((k_ν − 1) − c)·a₀, which is 2a₀ at χ = 0 (A4, L236), and the clip bias drops from ½√v_pool to ½√(v_pool/T) (Prop. 6, §7). The prediction takes over F5's range unchanged.
   - It ignores the on-base reading of that estimator: r3 arm 9, 0.033–0.258 for k > 300 at s5, which is arm 3's estimator.
   - It does not state how the range aggregates per-tensor g_t (F5 is energy-weighted).
   - It states no estimator error, sd √(v_pool/T), against the range.
2. **Bind frequency (L149): "0.3–0.7 of steps on CE, higher on MSE" is not compared with the measured binds.**
   - v2 (carried estimate, rint = 10): CE 37 / 40 / 43 of 600 (0.06–0.07); MSE 328 / 217 / 100 of 600 (0.17–0.55) (`bso_OH1_v2_*/summary.txt`, "capped" column).
   - T2 measured carried ρ̂ ÷ fresh ρ̂₂₄ at 1.91–7.01 (RUNS.md:149), which is the stated reason a fresh cap should bind more. It is not used.
   - The CE prediction sits 4–10× above the only measured bind rate, with no argument.
3. **No dry run or smoke check before the runs compares ppool's g_t with arm 9 / F5 / the pi1 readings.**
   - The smoke (L163) prints the fields but compares nothing, which is the R-H0b+ worked example (pi1 0.47 vs F5).
   - The pi1 shadow has no predicted χ̂ value against the measured 0.41–0.58.

**R-H2: FAIL** (through the E10 misquote, §1). Otherwise PASS:
- no estimate is called R ("inside the root-test estimates (unclassified as to R)", L90);
- the gain is not χ_k (L6, L124);
- T* is labelled a plug-in (L62).
- The class-(ii) text turns "inside R" (E10:104) into "after a finite real step". That states a condition on the estimate's side as if it settled R membership.

**R-H11: PASS, with notes.** One-run results are covered by L177, F20 is labelled preliminary, and MSE is labelled preliminary (L29, L145). Notes:
- arm 10's seed is unlabelled (L107);
- F20, which is preliminary and rests on a stand-in, is used in the Restatement and in branch (b) as motivation. Keep it out of the explanation, or label it (see R-H0b).

**R-H12: PASS.**
- No numbers are entered by this contract.
- The planned provenance (L165) covers the md5s of oh1.py, run_oh1.sh, bso.py, series.py, rootR.py, yardstick_seq.py, soap.py, the pinned contract, MEMORY_GAIN and the check_repro log, plus the commit and clean tree.
- Note: the late-phase line-optimum scorer (L85) must be in a pinned script. If it is new code, add its md5 to L165.
- Note: L2's commit 6dc6e3d is superseded by c2c0439 for MEMORY_GAIN.
- Note: the planned fact is for active/inbox, not knowledge, which is correct.

**R-H14: PASS.**
- STATUS.json OH1 history: active→closed (C1), closed→on hold (CAL6), on hold→active (charter §3 change), active→on hold (r3 miss, owner option 2).
- The proposed on hold→active carries new content: MEMORY_GAIN audited and checked, owner_decisions:382 "hold condition met", and a new contract.
- This matches contract L181.

**R-S1: PASS.**
- "kernel mode" is used only for Theorem 12's χ_k;
- weight-basis "directions" is used for the gain;
- Gauss–Newton is not called curvature.

**R-S2: FAIL (soft).**
- L49: "can only overstate" (see §1).
- L160: "P1's measured throughput" (not measured by P1).
- L2: "fix pending" is stale.

## 4. Off-row (cost and code facts, brief)
- **Cost is inconsistent after the late-phase edit:**
  - L158 still says "Total about 210F per step", while L86 and L159 use 250F.
  - L160's wall time (1–1.8 s/step, 10–18 min/run, 50–90 min) is for 210F. At 250F the same throughputs give about 1.2–2.2 s/step, 12–23 min/run, and about 60–115 min for 5 rounds, which is close to the 120-min timeout.
  - L152, "about 28× SOAP per step", covers only the 115F step. 210F is about 51× and 250F about 60× the 4.14F.
  - The 4.1e14 arithmetic itself checks: 18 × 600 × 250 × 1.51e8 = 4.08e14.
- **L163, T3c-style reproduction:** "arm 2 at edge=R with carry against v2's logged values". v2's const arm ran with xfit = 1, and v4's base uses xsep = 1, so the reproduction must be run at v2's settings (xfit). Say so.
- **Code fact:** current oh1.py has no ppool, and its `pool` and `ema` branches include the current reading (oh1.py:183–191). This needs the code audit, as L36 says.

VERDICT: BLOCK
1. **Class (ii), L92:** restate E10:104 exactly ("from a step known to be inside R"). Under L90, every non-finite loss is then (i) "left R or unclassified" and still stops the run as a possible bug. Cite RUNS.md:384 (arms 14, 16, 19: undetermined, most likely (i)).
2. **L146:** derive the predicted late g_t from MEMORY_GAIN, not by copying F5's range:
   - state the expected offset of ppool below a current-reading pool (A4 coupling; clip bias ½√v_pool vs ½√(v_pool/T));
   - cite r3 arm 9's measured 0.033–0.258 (k > 300, s5, one run) as the on-base reading of arm 3's estimator;
   - say how the per-tensor g_t is aggregated (F5 is energy-weighted);
   - give the estimator's sd √(v_pool/T) against the range.
3. **L149:** compare the bind prediction with v2's measured binds (CE 37 / 40 / 43 of 600; MSE 328 / 217 / 100 of 600; carried cap) and T2's carried ÷ fresh ratio 1.91–7.01, or revise it.
4. **L163:** add a pre-run check, in T6 or the smoke, that prints ppool's g_t and the pi1-shadow χ̂ against arm 9 (0.033–0.270), F5 (0.046–0.224 CE) and pi1 (0.41–0.58), with the stated error.
5. **L19 / L25:** add F20's label: O rests on corner c, a CG(250) iterate, not a G⁺ solve; required to be fixed before any use of O.
6. **L28 / L57:** state, for arm 3, the label it changes relative to r3 arm 9 (1 run, s5, CE, no cap → 3 seeds × 2 losses, fresh ρ̂₃₂ cap) and why that can change the reading.
7. **L85:** cite F3, F16 and AF1 as SOAP's and Adam's measured `frac` / s_line, labelled uncapped and with membership in R not checked. Say what P7 adds beyond them.
8. **Minor:**
   - L107: arm 10 is s5;
   - L160: the throughputs are k5's t4 and v2 readings, not P1's;
   - L47: the 2.4e-4 is "relative";
   - L49: drop "can only overstate" for ρ̂;
   - L2: the line-236 fix is merged (c2c0439);
   - L152 / L158 / L160: make the cost consistent at 250F.

R-H0b: PARTLY_MEASURED
ROW: FAIL


---
## OH1v4 rev 2: knowledge admin k5, round 5 (2026-11-30), R-H0p on the whole contract, then each round-4 finding, then the full row
RULINGS: the verbatim BEST_STEP §0–§1 rulings and §8 non-results this contract touches, with line numbers, are in the RULINGS block of the audit below; k5's full list is `$SCRATCH/hn_logs/held/knowledge_admin5/RULINGS.md`.
Contract: `$SCRATCH/hn_logs/held/active_admin/proposals/`, md5 2d802d1f3788….
Method: one sub-auditor (KNOWLEDGE AUDITOR; brief `$SCRATCH/hn_logs/held/knowledge_admin5/BRIEF_r5.md`) drafted the audit below (`drafts/r5/OH1v4_knowledge.md`); I own the verdict. Flop convention: matrix products only, `series_flops` (`$SCRATCH/hn_logs/held/knowledge_admin5/FLOP_RULING_2026-11-30.md`). I re-read the cited lines for the items I rely on: lines 101–107: the pre-run check lists pi1's 0.41–0.58 among the bands for ppool's g_t, so a current-reading-biased g_t near 0.5 would pass; confirmed. Line 53: T2's carried ÷ fresh 1.91–7.01 is used unlabelled (RUNS.md OH1v3 T2: a 60-step CPU debug on cut arms, not scored), and "the fresh cap binds more often" is stated as fact; confirmed (R-H11). Line 182: "within √(v_pool/T)" of the per-step pool, against the contract's own A4/Prop 6 offset; confirmed. Line 191: by the flop ruling, "the code's counter" (a1s1b_red) is an upper bound, not the project method.

# OH1 v4 rev 2: knowledge-row audit, round 5 (knowledge admin k5 sub-auditor, 2026-11-30)

Audited file: `$SCRATCH/hn_logs/held/active_admin/proposals/OH1_v4.md`, **md5 2d802d1f37887e7b62d08a8f7422e8b1** (251 lines; header "Proposal OH1 v4 (rev 2)"). Line numbers below refer to this md5.
Read for this audit: BEST_STEP.md (all 199 lines), RULINGS.md (k5), AUDIT_RUBRIC.md (R-H0b, R-H0b+, R-H2, R-H2a, R-H11, R-H12, R-S2), theory/MEMORY_GAIN.md in full (383 lines, md5 ba2ff1b2f31aae8245a9107a19e95da3 = the contract's pin), ESTIMATORS E10 (lines 100–107), knowledge/RUNS.md (every OH1 / OH1r3 / P3 row; Flags and Divergences classified in full), soap/FACTS F3, F5, F16, F20; adam/FACTS AF1, AF2; STATUS.json OH1 history and owner_decisions; the last k5 section of `active/gates/notes/OH1v4_knowledge.md` (round 4, on md5 d9b9ae31). Logs checked directly: `bso_OH1_v2_{ce,ce_s6_r3,ce_s7_r3,mse_s5,mse_s6,mse_s7}/*.log` (ARM lines, "capped" column), `bso_OH1_v3_ce/ce_s5_a9.json` (diag χ series), `bench/oh1.py` flop counter (lines 103–105, 378–429). Git: c2c0439 (MEMORY_GAIN line 236) and 0c46487 (STATUS: hold met) exist.

## RULINGS (BEST_STEP.md, verbatim, with line numbers; and whether the contract obeys each)
- **L9:** "The best step is the lowest-loss step inside the region of convergence $R$ ... The only cap is the edge of $R$. There is no ball, damping, radius, fraction or trust level, and no frozen kernel; nothing is truncated." **Obeyed.** Cap 0.999·ρ̂₃₂ (owner allows the guard), labelled an estimate, never called R (L7, L49–52, L120).
- **L13:** "The batch best step is the same formula with the expected objective given what the step sees: the batch, the full kernel, and the uncertainty on each true kernel mode (what a method with perfect memory could track)." **Obeyed** (L8; F20 now carries its corner-c label, L19).
- **L19:** "The only cap is the edge of the region of convergence: \"there should be no ball or anything similar\"." **Obeyed** (no cap/no-cap option; L160).
- **L21:** "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." **Obeyed** (order 1, ktr = 1, m = 1 labelled truncations, L9, L45, L82–88).
- **L23:** "... No distributional form (no Gaussian) is assumed. No per-mode trust levels. ..." **Obeyed** (moment-based; Theorem 7 not used, L10).
- **L24:** "... practical optimizers are compared with the expansion truncated where appropriate ... That is a limit of computation, not of the theory." **Obeyed** (divergences/rises "not a theory reading", L124).
- **L79:** "Off $R$, $J$ is the network's own objective; it is continuous on $\mathbb R^P$." Touched by class (ii); see §1 (consistent with the round-4 admin overrule; not re-raised).
- **L189 (§8):** "The per-mode form of the expected residual for cross-entropy." **Obeyed** (gain never called χ_k; L8, L163).
- **L191 (§8):** "Anything about more than one step or about the final loss." **Obeyed** (end-loss readings and predictions fact-based, L11, L28, L117, L171).
- **Owner decisions:** cap = edge of R: obeyed; no bar: obeyed (L189–190); older work redone: obeyed (context only, labelled); OH1 held until P3: hold condition recorded met (STATUS.json owner_decisions/1, commit 0c46487), obeyed.

## 1. R-H0p on the whole contract (BEST_STEP terms)
- **R and its edge:** two-sided cap at 0.999·ρ̂₃₂ on the xsep point set, ρ̂₂₄/ρ̂₃₂ from one series; 24→32 a spread (L49–52, L116). "The exact radius on any subset of points is at least the full-data radius. The estimate is not shown to overstate it" (L51): correct, the round-4 overstatement is gone. Allowed.
- **Best step / batch best step:** reference only; the line-optimum denominator is named a stand-in, "not the room in R and not the best step" (L115). Allowed.
- **Φ_k:** η* is the order-1 O4 scale [truncation] (L46). Allowed.
- **χ_k and the gain:** ppool is MEMORY_GAIN §7's per-tensor pool, target g* = trP/trS (Theorem 5), "not Theorem 12's χ_k" (L8, L163); χ̂, N̂_eff, κ̂_u labelled estimates (L94–99). Allowed.
- **Reference optimizers:** numbers side by side, no bar (L189–191). Allowed.
- **Errors of estimates:** 2 paired SE (2 dof) stated; sd √(v_pool/T) stated (L70); bootstrap errors for ġ, v_pool, N_eff (L93). Allowed. (But see R-H0b+ 1: the stated sd/offset is not carried into the predicted range.)
- **Divergence classification:** (ii) now quotes E10:104 ("a non-finite loss from a step known to be inside R"); every non-finite loss is (i) and stops the run as a possible bug (L125–127); (iii) needs steps known inside R (L128). Matches ESTIMATORS.md:103–105. Per-step logging (η*, η_t, ρ̂₂₄, ρ̂₃₂, bind flag, L91) meets E10 item 5 and RUNS.md "For future rows". **PASS.**

## 2. Earlier k5 findings (round 4, md5 d9b9ae31) on this contract
1. Class (ii) restated from E10:104, every non-finite loss (i), RUNS.md:384 cited: **fixed** (L125–127; RUNS.md:384 checked, the "True divergences" line).
2. Late g_t derived from MEMORY_GAIN: **not fixed in substance.** The ingredients are now written (L68–72: A4 offset, clip bias ½√(v_pool/T) vs ½√v_pool, sd, energy weighting, arm 9's range), but the prediction at L182 does not apply them; see R-H0b+ 1.
3. Bind prediction against v2 and T2: **fixed** (L53, L185–187; v2 binds re-verified). New label problem with T2, see R-H0b.
4. Pre-run check: **added, but its rule is wrong** (L101–107); see R-H0b+ 2.
5. F20 corner-c label: **fixed** (L19).
6. Arm 3's label change against r3 arm 9: **fixed** (L81). Minor: arm 9 ran `lean=1` (`ce_s5_a9.json` arm dict), v4 uses lean=0 (L47); not stated.
7. F3, F16, AF1 cited with "uncapped, membership in R not checked": **fixed** (L149). Minor: F3 and AF1 are one seed; not said.
8. Minor items: arm 10 s5 (L143) fixed; throughputs "v2 and k5 t4, not P1's" (L201) fixed; "relative 2.4e-4" (L47) fixed; "can only overstate" removed (L51) fixed; line-236 fix merged (L3) fixed; cost made consistent at 251F (L77, L196) fixed, but see Off-row (new convention problem).

## 3. The row

**R-H0 (Decision, Needed?, Lookups present): PASS.** Decision L22–40, Needed? L131–157, Lookups L215–227.

**R-H0b: FAIL** (R-H0b: PARTLY_MEASURED; the contract's own label is right).
- *"Not measured" (L151): "the predictable time-averaged pool over a training run, on either loss". TRUE.* No `ppool` in bench/*.py or any log/json under `$SCRATCH/hn_logs`; every run gain (`pool`, `ema`, pi1, F5, AF2) includes the current reading or is per direction (oh1.py gain branches; round 4). P3's sims (p3_sim, p3_sim2) test the predictable estimator on synthetic finite populations only, not over a training run.
- *Cited numbers, re-checked against RUNS.md and logs. Correct:*
  - r3 step 1 arm 1: 1.4971 / 1.4476 / 1.4597 (RUNS.md OH1r3_s1_a1_s5_r2, _s6, _s7);
  - arm 9 1.3741 s5; late 0.033–0.258 (k > 300) and 0.033–0.270 (k ≥ 110): recomputed from `ce_s5_a9.json` diag: min 0.0328, max 0.2576 (k > 300), 0.2704 (k > 100);
  - arm 10 1.4987 s5;
  - v2 CE 1.3321 / 1.2900 / 1.3016 and MSE 5.2880 / 7.5699 / 5.6717; binds CE 37 / 40 / 43, MSE 328 / 217 / 100 of 600 (ARM lines, "capped" column, `bso_OH1_v2_*`);
  - pi1 debug 1.8978 vs 1.7572 (RUNS.md:118);
  - F5 CE 0.046–0.224 / MSE 0.077–0.681 (soap/FACTS F5);
  - pi1 0.41–0.58 (RUNS.md OH1r3 rows: s5 0.41–0.49, s6 0.45–0.58);
  - F3 s_line 1.9–8 from step 505; F16 k_x 495 (3 seeds); RUNS.md:384.
- *Labels: FAIL.*
  - **T2 (L53, L186) has no label.** RUNS.md:149: "OH1v3 T2 | ... debug: v3 cut arms (gne 4/10, kR 12, rsub/jsub 8/4, ashr 1), 60 steps CPU, YCHK | ... | no record found | not used". The contract uses its "carried ρ̂ ÷ fresh ρ̂24 1.91–7.01" as the basis of the bind prediction and of "the fresh cap binds more often" without: debug, CPU, 60 steps only, cut arms, fresh ρ̂ at K = 24 on a sub-batch (not v4's ρ̂₃₂ on the 32 xsep sequences), not scored.
  - L32 "On CE the v2/r3 paired spreads were about 0.003–0.01": no source given. Recomputed: sd of the per-seed paired difference, v2 jvp − line k2 0.014, jvp − SOAP 0.011, jvp − decay 0.006; r3 arm 1 − arm 2 0.008. The 0.003 is the r3 lean-twin σ_r (RUNS.md OH1r3_s1_a8_s5_r2), which is not an arm pair. Range should read about 0.006–0.014, with sources.
- *Repeat:* arm 3 vs r3 arm 9, label change stated (L81) — PASS (add lean=1 → 0).
- *Relevant measurements not cited (no FAIL alone; they bear on the (a)/(b)/(c) probabilities and arm 3):* the per-step pool vs const at 100 steps, `dbg_oh1_gpu1` pool 1.7699 vs const 1.7572 (RUNS.md:118) and `dbg_oh1_v2arms` const jvp xfit 1.7666 vs pool jvp xfit 1.7761 (RUNS.md:131); grid arms 7 / 8 const 1.3600 = pool 1.3600 (RUNS.md:19–20); SP-a const-arm pooled χ̂ 0.29→0.13 (20 steps, CPU); AF2 (Adam pooled gain, CE 0.038–0.241, MSE 0.016–0.741); the pi1 dev runs 0.45–0.52 (FLAG-4).

**R-H0b+: FAIL.**
1. **Late g_t (L182): "CE 0.03–0.2, MSE 0.08–0.5 (60%). The derivation above puts ppool at or below the per-step pool, within √(v_pool/T) of it."**
   - The derivation the contract itself writes (L69, MEMORY_GAIN §5 Prop. 6, §7 item 1, §4 L236/A4) gives an offset below the per-step pool of the clip-bias drop, up to ½√v_pool − ½√(v_pool/T), plus the current-reading coupling (1 − χ)((k_ν − 1) − c)·a₀ (2a₀ at χ = 0, a₀ = 1 for a one-step pool). ½√v_pool(1 − T^{-1/2}) exceeds √(v_pool/T) whenever T > 9, so "within √(v_pool/T)" contradicts the derivation.
   - The contract's own N̂_eff prediction (L183, 10–1000) with v = 2(1 + 1/31) = 2.06 at χ ≈ 0 (MEMORY_GAIN Theorem 3(ii)) gives v_pool 0.002–0.2 and a per-step-pool clip floor ½√v_pool of 0.02–0.23. Arm 9's late 0.033–0.258 can therefore be mostly floor, and ppool's late range should extend to 0 (clip), not stop at 0.03. The CE range is arm 9's range trimmed, not derived.
   - MSE 0.08–0.5 starts at F5's lower end (0.077) with no downward offset, and does not mention AF2's 0.016.
2. **Pre-run check (L101–107): "A g_t outside these ranges by more than its sd is investigated."** One band holds arm 9 (0.033–0.270), F5 (0.046–0.224) and pi1 (0.41–0.58). pi1 is a current-reading per-direction estimator whose level is the bias the design removes (MEMORY_GAIN Theorem 1, Prop. 2). With pi1's range in the band, a ppool g_t of 0.4–0.58 (the failure the check must catch, as in the R-H0b+ worked example) passes. Required: g_t against arm 9 / F5 (and the derived offset); the pi1-shadow χ̂ separately against 0.41–0.58 (dev 0.45–0.52), each with its stated error.

**R-H2: PASS.**
- No estimate called R: "No step can be shown inside R" (L120); "inside the root-test estimate at K = 24/32 on <point set>" (L123); the line-optimum denominator "is not the room in R and not the best step" (L115).
- Gain not χ_k (L8, L163); χ̂ "an estimator; χ not measured" (L98, L233); T* and v_pool plug-ins (L86, L173).

**R-H11: FAIL** (through the T2 label above: a one-run, 60-step CPU debug used to motivate the bind prediction and the per-step test, unlabelled). Otherwise: one-run results covered (L72, L142–143, L223); MSE preliminary (L145, L181); F20 labelled preliminary with corner c (L18–19). Minor: F3 and AF1 one seed (L149).

**R-H12: PASS.**
- No numbers entered now; planned provenance (L213) lists commit, clean tree, md5s of oh1.py, run_oh1.sh, bso.py, series.py, rootR.py, yardstick_seq.py, soap.py, the pinned contract, MEMORY_GAIN (ba2ff1b2…, verified) and the check_repro log; the planned fact goes to `active/inbox/` (L224).
- Note: the late-phase line-optimum scorer and the bootstrap code (L93, L114) must be in a pinned script; if new, add their md5s to L213.

**R-H14: PASS.** STATUS.json directions/8 history (active→closed C1, →on hold, →active, →on hold for P3; next "held until P3 ... then OH1 v4 on the derived gain"); owner_decisions/1 "OH1 hold condition met"; contract L227 matches.

**R-S1: PASS.** "kernel mode" only for Theorem 12; weight-basis "directions" for the gain; Gauss–Newton not called curvature.

**R-S2: FAIL (soft).**
- L53 "so the carried estimate overstated the fresh one, and the fresh cap binds more often": a prediction from a 60-step debug, stated as a fact.
- L182 "within √(v_pool/T) of it": not what the derivation gives (R-H0b+ 1).
- L193 "(by the code's own counter; one convention)", followed by two conventions (Off-row).
- L30 / L226: Theorem 1 and Proposition 2 are cited for the per-step pool's bias; for a per-step pool the relevant results are Proposition 6 (floor ½√v_pool) and §4 L236 (A4 coupling). Theorem 1 / Prop. 2 cover pi1 only.

## 4. Off-row (cost and code facts, brief)
- **Flop convention mixed (FAIL under the 2026-11-30 settlement).** L198 calls the a1s1b_red convention "the code's counter", and CHANGES 11 (L248) makes its 2e15 "primary". But oh1.py's own counter is `series_flops` (oh1.py:103–105, used at :413–423), i.e. the oh1 convention, which matches series.taylor; a1s1b_red's `flops()` is the ~5× upper bound. So T6's measured F/step (L200) will come out near the 251F figure, not 2e15. L191 "about 60× SOAP's 4.14F by the oh1 convention (more by the code's counter, below)" compares an a1s1b_red-convention arm-1 figure with SOAP's matmul-convention 4.14F: one comparison, two conventions. Cost by series_flops throughout; drop or relabel the 2e15 as an upper bound not used in any comparison.
- SOAP's 4.14F per step (L76, L191) has no source (not in knowledge/); cite the log or oh1.py run_soap count. (v2's const arm: 1.46e12 / 600 / 1.51e8 ≈ 16.1F per step, for scale.)
- Arithmetic checks: 106 + 9 = 115; (850 + 106)/10 ≈ 96; 115 + 96 + 40 = 251; 18 × 600 × 251 × 1.51e8 = 4.09e14. κ̂_u's 0.3F (L96) is not in the 251F (negligible, but say so). Wall: v2 1.46e12 flops in ~39 s and t4 1.27e11/4.0 s, 2.43e11/14.5 s give 1.0–2.3 s per step at 251F; the stated 1.2–2.2 s is about right.

VERDICT: BLOCK
1. **L182 (late g_t):** derive the range from L69's ingredients: ppool below arm 9 by up to ½√v_pool(1 − T^{-1/2}) plus the A4 coupling; with the contract's own N̂_eff 10–1000 (v ≈ 2.06) that is 0.02–0.23, so the CE lower end reaches 0 (clip). Drop "within √(v_pool/T)". Give the MSE range the same offset from F5 and cite AF2.
2. **L101–107 (pre-run check):** split the rule: g_t against arm 9 (0.033–0.270) / F5 (0.046–0.224) and the derived offset, with sd √(v_pool/T); the pi1-shadow χ̂ against 0.41–0.58 (dev 0.45–0.52, FLAG-4). pi1's range must not be an acceptance band for g_t.
3. **L53 / L186 (T2):** label T2: CPU debug, 60 steps, cut arms (kR 12, rsub/jsub 8/4), fresh ρ̂ at K = 24 on a sub-batch, not scored (RUNS.md:149). State the bind rise as a prediction, not a fact.
4. **L193–200, L191, L248 (flops):** oh1.py's counter is series_flops (the oh1 convention). Cost and every per-flop comparison in that one convention; label a1s1b_red's 2e15 an upper bound not used in comparisons; source SOAP's 4.14F.
5. **Minor:**
   - L32: source the paired spreads; recomputed about 0.006–0.014 (v2 pairs) and 0.008 (r3 arm 1 − arm 2); 0.003 is the lean-twin σ_r.
   - L30 / L226: cite Proposition 6 and §4 L236 (A4) for the per-step pool's bias; Theorem 1 / Prop. 2 for pi1.
   - L81: add arm 9's lean=1 (v4 lean=0).
   - L149: F3 and AF1 are one seed.
   - Optional context for the (a)/(b)/(c) probabilities: RUNS.md:118 (pool 1.7699 vs const 1.7572), :131 (const 1.7666 vs pool 1.7761), :19–20 (grid const = pool 1.3600).

R-H0b: PARTLY_MEASURED
ROW: FAIL

---
## OH1 v4 rev 3 (md5 e53c8b434b…): knowledge admin k5, round 6, R-H0p and confirmation of round-5 findings (k5 directly), 2026-11-30
RULINGS: as in round 5.

**R-H0p: PASS.**
- Line 167: "the gain is M3's per-direction analogue, not Theorem 12's χ_k".
- Lines 13, 122 and 168: "inside the estimates" is never read as inside R.
- Line 127: class (ii) quotes E10:104, and every non-finite loss here is class (i).
- Line 14 and line 164: no bar. Line 164: the cap is not an option.

**Round-5 findings:**
1. **Pre-run check: fixed.**
   - Line 108: ppool's g_t is checked against arm 9's 0.033–0.270 and F5's 0.046–0.224, shifted down by the bounded offset, with its sd. "A g_t of 0.4 or more, the current-reading level, is investigated."
   - Line 109: pi1's 0.41–0.58 is now a separate check on the pi1-shadow χ̂.
2. **Late g_t: fixed.** Line 186 gives CE 0.06 (0–0.15), derived with the innovation. MSE 0–0.5 cites F5's 0.077 and AF2's 0.016. Lines 73 and 186 state the A4/Prop 6 offset.
3. **T2: fixed.** Line 55 labels it "debug observation (RUNS.md:149: 60 steps, CPU, cut arms …; not scored)". Line 190 makes "the fresh cap binds more often" conditional ("if T2's debug ratio carries over (unshown)").
4. **Flop convention: fixed.** Line 197: "one convention: series_flops … for every arm and for SOAP's row". Line 260 labels the a1s1b_red figure an upper bound. Line 248 is the history of rev 2's CHANGES, superseded by line 260.

VERDICT: PASS

R-H0b: PARTLY_MEASURED
ROW: PASS

---
## OH1 v4 rev 3.1 (md5 8a2fa97a62…): knowledge admin k5, delta check (line 30 and CHANGES line 264 only), 2026-11-30
RULINGS: L191 obeyed: "An end-loss tie says nothing about a per-step limit (§8 L191)".

**R-H0p: PASS.** Branch (b) is a "fact-based reading" pointing to P7. No fact or label changes, so nothing on my row is touched.

VERDICT: PASS

R-H0b: PARTLY_MEASURED
ROW: PASS

---
## Gate binding lines (knowledge admin k5, 2026-11-30; NOTE_FORMAT.md, G1 INSTALL.md §3). Contract md5 8a2fa97a622da0dda1487d7a9c71fba9; this appends to my last audit of this contract and changes no verdict.
DECISION: which memory task opens next, and with what the derived gain is carried into it.
QUOTE: bs_optimizer/knowledge/soap/FACTS.md | pooled per tensor, weighted by gradient energy across tensors. The prior is SOAP's $m$, with no transport.
R-H0b: PARTLY_MEASURED
SIGN gate=OH1v4 role=knowledge rule=R-H0b verdict=PARTLY_MEASURED by=knowledge_admin:k5 contract_md5=8a2fa97a622da0dda1487d7a9c71fba9 items=R-H0b
ROW: PASS
SIGN gate=OH1v4 role=knowledge rule=ROW verdict=PASS by=knowledge_admin:k5 contract_md5=8a2fa97a622da0dda1487d7a9c71fba9 items=R-H0b+,R-H2,R-H11,R-H12,R-H14,R-S1,R-S2
