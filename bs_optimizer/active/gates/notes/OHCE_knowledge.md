# OHCE rev 1 — knowledge admin audit (knowledge_admin:km3, 2026-11-30; brief from active_admin:am3, socket 1205759)

CONTRACT: bs_optimizer/active/inbox/2026-11-30_1745_active-admin_OHCE-ce-gain-tie-why-rev1.md md5 c3f52a2304838ec41cfc607fd91f4e30 (verified with md5sum; committed e6e3b5e)
RULES_AT: cb34432 HEAD: 896bca6 FRAME_DIFF: read

Frame diff cb34432..HEAD: CHARTER +1 line (owner, 2026-11-30: rankings of published optimizers are not results). OHCE ranks no published optimizer; SOAP's flops appear only as the log's stand-in normaliser. No other frame file changed.

## RULINGS (BEST_STEP.md, verbatim from held/masters/RULINGS_current.md) and whether OHCE obeys them
- L9: "The only cap is the edge of R. There is no ball, damping, radius, fraction or trust level, and no frozen kernel; nothing is truncated." — OBEYED: the cap in the logs is "cap-set at 0.999 rho^_32" (summary L6), the labelled numerical guard on the root-test estimate (CHARTER L391/L395); no fraction is an option. Wording item W3 below.
- L21: "No damping value, radius or fraction as an input. ... no partial sum is a result." — OBEYED.
- L23: "No distributional form (no Gaussian) is assumed. No per-mode trust levels." — OBEYED: 2 SE is E12 (e)'s labelled convention; the gain is per tensor, not per mode.
- L189 (§8): "The per-mode form of the expected residual for cross-entropy." — OBEYED: g is "a per-tensor stand-in for DESIGN M3's gain" (L3), never Theorem 12's χ_k.
- L191 (§8): "Anything about more than one step or about the final loss." — OBEYED: "The end-loss tie is a multi-step fact (BEST_STEP §8 L191), never a theory result" (L6); "an end-loss reading stays fact-based" (L20).

## Items
- **R-H0p: PASS.** Restated: g_t (gain=ppool, MEMORY_GAIN Thm 5's per-tensor estimator) is a stand-in for the gain of the information term, labelled so (L3, L6); gain=const is β₁ 0.9 (g = 0.1), the control. bind32 is the fraction of steps cap-set at 0.999·ρ̂₃₂, a root-test estimate of R, not R. Readings (i)–(iv) (L22) are fact-based readings of logged paired held-out contrasts; none treats a theory object as a design option, an estimator as χ_k, or a reference optimizer as a bar.
- **R-H0b: PARTLY_MEASURED.** Every cited number, checked against `$SCRATCH/hn_logs/bso_OH1_v4_ce/summary_v4.txt` (md5 8db039df937caf9d2a5ff9d837103161, 340 lines):
  - F/step: arm 1 253.4 (L4 "F/step 253.4"; the same at L94, L184), arm 2 248.9 (L274; the same at L289, L304) — MATCH.
  - Parts: arm 1 "train 5.1 rot 2.2 perseq 3.0 jvp 3.0 series_x 106.2 pool 87.5 late 46.4" (L5, L95, L185); arm 2 "rot 0.7 perseq 0.0" (L275, L290, L305). Gain cost rot +1.5 and perseq +3.0 = 4.5 = 253.4 − 248.9 — MATCH. "holds 240 F/step fixed": the shared parts sum to 248.2 (train + rot 0.7 + jvp + series_x + pool + late); "about 240" is a rounding (W2).
  - g_t medians, k ≤ 100: 0.3271 (L32), 0.502 (L122), 0.4064 (L212); 100 < k ≤ 300: 0.1376 (L61), 0.1864 (L151), 0.1496 (L241); k > 300: 0.09552 (L90), 0.1196 (L180), 0.09486 (L270) — MATCH (contract rounds 0.138/0.186/0.150 and 0.0955/0.1196/0.0949). Ratios: 3.3–5.0× and 1.4–1.9× const, k > 300 within 0.0196 of 0.1 — MATCH. The INVESTIGATE flags on L32/L122/L212 are resolved (OH1v4_theory.md L253 INVESTIGATED).
  - bind32, arm 1, k ≤ 100: 0.273 (L6), 0.192 (L96), 0.141 (L186) — MATCH; "0.000–0.005 later" (L35, L64, L125, L154, L215, L244) — MATCH for arm 1. Unbound 72.7–85.9% — MATCH ("73–86%").
  - Paired arm1 − arm2: −0.0229 / +0.0333 / +0.0026, mean 0.004346, SE 0.01626 (2 dof) (L340) — MATCH.
  - code: bench/oh1.py md5 7a18b61a0b670211844dea48c6d59982 (matches); L983–990 is the series_x root test (`fresh` per `rint`, `fparts["series_x"]`); L1141–1154 is pool_check and late_readout every pchk — MATCH.
  - RUNS.md L370–379: oh1v4_ce rows exist with json md5s (s5 a1 9827064c…, a2 2f8618a8…; s6 a1 63248db7…, a2 ada9d536…; s7 a1 b9d3ca82…, a2 9fee4404…). OH1v4_active.md (active/gates/notes/) MISS-ROUTED oh1v4_ce_paired_s5/s6 "no task" — MATCH with L2.
  - Search for a fact that already answers the question: knowledge/soap/FACTS.md FL1 item 5 (L584–585) records the per-part F/step of arm 1 and arm 2 (item 1 of the contract) as a cost fact; nothing in knowledge/ (soap/adam/muon FACTS, SUMMARY), active/inbox (incl. 2026-11-30_1731 MSEgap arm-A result, MSE only) or the RUNS rows computes held-out paired differences at k = 100/300 or the per-phase reading. Item 4 (held-out at k = 100/300, paired per seed) is not computed anywhere; the data exist (ce_s5_a1.json: res[0].hl, 60 entries; res[0].info.steps_log, 600 entries). So PARTLY_MEASURED is right; cite FL1 for item 1 (W1).
- **R-H0b+: PASS (with W4).** No design estimator is introduced; the logged g_t medians sit against F5's CE range 0.046–0.224 on the same lines (L32 ff.), with k ≤ 100 above it at all three seeds (0.3271/0.502/0.4064), as the contract's 3–5× says. W4: item 3 cites bind32 for arm 1 only; arm 2 (the control) binds more early: 0.394 (L276), 0.263 (L291), 0.323 (L306), and 0.020/0.005/0.005 at 100 < k ≤ 300 (L280, L295, L310), 0.010 at k > 300 seed 5 (L284). The argument "the gain difference reaches the decrease only on the unbound 73–86%" must use both arms' unbound fractions (61–74% for arm 2). The method's per-arm bind32 table covers it; the text in item 3 should not be read without it.
- **R-H2: PASS (with W3).** ρ̂₃₂ is a root-test estimate; the log's classes ("left the estimate", "unclassified (inside the root-test estimates at K=24/32)") are kept, no step called inside R. W3: item 3 and L15 write "the cap binds"; write "cap-set at 0.999·ρ̂₃₂ (bind32)" as the log does.
- **R-H11: PASS.** "3 seeds, one bench, preliminary" (L3, L8); the per-phase medians are per seed; the end-loss reading stays fact-based (L20). Single-problem label (CHARTER L408): implied by "one bench"; carry "single-problem" in the result (part of W1).
- **R-H12: PASS (with W1, W2).** Every number has its log path and line; oh1.py md5 given; json md5s via RUNS.md L370 ff.; the read-only script's md5 is to be recorded (L40). W2: give summary_v4.txt's md5 (8db039df937caf9d2a5ff9d837103161, as FL1 does) and write "248.2 F/step shared" instead of "240".
- **R-H14: PASS.** New item; OH1v4's CE paired result was routed "no task" and returns as a task on a new owner question (L2) with new computations (item 4): changed, not a loop.
- **R-S1: PASS.** "gain", "per-tensor stand-in", "phase"; no "mode", no "curvature".
- **R-S2: PASS (with W5).** W5: "a tie is expected for that half" (L14) is a reading, not a log result; label it "(reading)". Effect on knowledge/SUMMARY.md: OHCE is within one design (OH1 v4 arm 1 vs arm 2), so it COVERS no "Unexplained differences" bullet; it bears on R5 (measured gain vs fixed 1−β₁, SOAP/Adam stand-in) only as background.
- **Note for the theory row (not a knowledge finding):** E12 is stated for "a one-step measurement" (theory/ESTIMATORS.md L166); the contract applies E12 (a)/(e) to multi-step held-out contrasts with seed as unit (L20). Whether that use is covered is for the theory admin.

## WORDING findings (no round needed; for the author)
- W1: cite [FL1] (knowledge/soap/FACTS.md L584–585) for item 1's F/step parts; label the result single-problem.
- W2: give summary_v4.txt's md5 8db039df…; "240" → "248.2" shared F/step.
- W3: "the cap binds" → "cap-set at 0.999·ρ̂₃₂ (bind32)".
- W4: item 3 should report arm 2's bind32 (0.394/0.263/0.323 at k ≤ 100) beside arm 1's.
- W5: label "a tie is expected for that half" as a reading.

QUOTE: bs_optimizer/active/inbox/2026-11-30_1745_active-admin_OHCE-ce-gain-tie-why-rev1.md | Both arms cost about the same: arm 1 253.4 F/step, arm 2 248.9 F/step (L4, L274)
DECISION: whether the early-phase gain (k ≤ 300) is worth its 4.5 F/step on CE, or a fixed gain does as well there
R-H0b: PARTLY_MEASURED
SIGN gate=OHCE role=knowledge rule=R-H0b verdict=PARTLY_MEASURED by=knowledge_admin:km3 contract_md5=c3f52a2304838ec41cfc607fd91f4e30 items=R-H0b
ROW: PASS
SIGN gate=OHCE role=knowledge rule=ROW verdict=PASS by=knowledge_admin:km3 contract_md5=c3f52a2304838ec41cfc607fd91f4e30 items=R-H0p,R-H0b+,R-H2,R-H11,R-H12,R-H14,R-S1,R-S2
