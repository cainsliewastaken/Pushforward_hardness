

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
