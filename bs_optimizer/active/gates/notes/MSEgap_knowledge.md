# MSEgap — knowledge admin note, round 1 (knowledge_admin:km2, fork of the calibrated knowledge master), 2026-11-30
Audited: active/inbox/2026-11-30_1417_active-admin_OH1v4-MSE-gain-gap-rev1.md, md5 64eb1dc31028302c891d652167af6883 (matches the brief's 64eb1dc3…).
Brief: COORD term 2 (socket 1946880), checked against ROSTER.json fd981f1.
RULES_AT: 1a605cf HEAD: bb21a57 FRAME_DIFF: read
(Frame diff: one SWARM_SETUP line, "Every missed prediction is routed"; this task is the routed "why" task for the oh1v4mse misses. It does not change this row's items.)

RULINGS: (BEST_STEP.md at 1a605cf)
- L191 §8: "Anything about more than one step or about the final loss." OBEYED: the contract says the end-loss gap "is explained fact-based, never called a theory result" (L6), and R-H0a lists "whether these account for the multi-step gap (§8)" as not decided (L19).
- L23 §1: "No distributional form (no Gaussian) is assumed. No per-mode trust levels." OBEYED: "moments only; no per-direction gain is proposed here (a heterogeneity-aware gain is an OWNER QUESTION for a later design, not this task)" (L7).
- L21 §1: "The infinite series is the result; no partial sum is a result." OBEYED: ppool is labelled "MEMORY_GAIN's m = 1, per-tensor truncation, a stand-in …, not BEST_STEP Theorem 12's per-kernel-mode χ_k" (L8).
- L9 §0 / L19 §1: "The only cap is the edge of R … no ball …" OBEYED: "the cap is the edge of R (estimated at 0.999·ρ̂₃₂, labelled cap-set). No step is read as inside R; logged class L/U is kept" (L9).
- L189 §8: "The per-mode form of the expected residual for cross-entropy." Touched only by the CE comparison (L13: "on CE the pool falls to ≈ 0.1"). That is a reading of a stand-in, not claimed as Theorem 12. OBEYED.

## R-H0p: PASS
Restated in BEST_STEP terms:
- The four causes (i)–(iv) are readings of a stand-in (the per-tensor pooled gain of DESIGN M3 / MEMORY_GAIN), never Theorem 12's χ_k.
- Cause (iii), the cap, is the estimate of R's edge, kept with its L/U classes.
- No option turns a theory object into a design choice. No reference optimizer is used as a bar. No divergence is involved (RUNS rows: non-finite none).
- The end-loss account is fact-based (§8 L191).
- The conditional run a3_s5 is an already-signed line.
- Recommendation "drop a1_s7, a2_s7": a seed-count choice for the coordinator and active admin (charter §3), not a theory claim.
- One wording to fix (R-S1 below): "Theorem 5's excess" (L13) means MEMORY_GAIN Theorem 5, not BEST_STEP Theorem 5 (the best step).

## R-H0b (already measured?): PARTLY_MEASURED — verdict correct, citations incomplete
- The contract says: "RUNS.md rows 383–390 …; SCORED lines OH1v4MSE_theory.md L114–131 (all four arms missed); F5 (… MSE rate 0.01: 0.077–0.681, CE 0.046–0.224). The per-step split by cause is not in any fact."
- Checked:
  - RUNS.md L383–390 are the T6/smoke/four-arm rows.
  - OH1v4MSE_theory.md L114–131 hold the SCORED lines, committed at d3af74a.
  - The F5 numbers and labels are correct.
  - No fact, observation, held/ or dbg_* item splits the gap by cause. So "not measured" holds for the split, and the task is a computation from logs already in hand, not a re-measurement.
- Verified against the logs:
  - End values from summary_v4.txt (md5 c356eea40f7d259b421d5666f96d33e0): L4 11.3533, L94 10.6270, L184 3.9891, L199 3.9337. Paired SE 0.3355 (L214).
  - CE tie: bso_OH1_v4_ce/summary_v4.txt L340, "mean 0.004346, SE 0.01626".
  - CE late gain: L67/157/247, 0.09552 / 0.1196 / 0.09486.
  - (a)'s ratios, recomputed from the jsons' hl (arm 1 ÷ arm 2):
    - seed 5: 1.236 at k = 70, 1.895 at k = 100;
    - seed 6: 1.662 at k = 70, 2.679 at k = 100;
    - k ≤ 50: 0.966–1.061.
    - These match the contract (1.24/1.66 and 1.90/2.68 are seed 5 / seed 6).
  - Bind counts 91/90 (s5), 93/77 (s6) at k ≤ 100 match the RUNS rows (0.919/0.909, 0.939/0.778).
  - Late η 0.013 vs 0.045 is OH1v4MSE_theory.md L138 (correct file; the contract's "L138" sits inside the theory-note citation).
  - oh1.py md5 e45a02ca8ce7dd9e3ea1c383ad80ead7 matches.
- Missing from the lookups (required fix 2), though each bears on causes (i)–(ii):
  - (1) The T6 pre-run check printed "g_t >= 0.4 on 99 steps (INVESTIGATE before the runs)" with energy-weighted g_t median 0.7127 at k ≤ 100 (bso_OH1_v4_mse_T6/summary_v4.txt L32). No note records that it was acted on.
  - (2) The runs' printed THEORY CHECKS missed their predictions: the corrected-estimator bias is −0.024 to −0.065, against a prediction of "< 1e-3"; the clip-bias bound is up to 0.067, against 0.002–0.04 (FLAGs 1–2 in OH1v4MSE_knowledge.md).
  - (3) AF2 (Adam, MSE 0.016–0.741).
  - (4) The T6 numbers "k = 100: const 26.8, ppool 50.8, pool 52.8 × floor" (L46) are single held-out values at k = 100 ÷ 1.28 (recomputed: 26.82 / 50.83 / 52.78). The T6 summary and the RUNS rows give the mean-of-last-3 end/floor 36.5039 / 60.1560 / 61.2987, so say which.

## R-H0b+ (estimates against measured facts): FAIL
- Cause (c) quotes the wrong logged quantity: "clip bias ½√(v_pool/T) (summary L32: 0.5755 at k ≤ 100, s5)".
  - summary_v4.txt L32 reads "here median 1/2 sqrt(v_pool) 0.5755, sd sqrt(v_pool/T) median 0.125": 0.5755 is ½√v_pool, the clip-floor scale (ERRATA T1), not ½√(v_pool/T).
  - The run's own THEORY CHECKS line gives "clip bias bound 1/2 sqrt(v_pool/T*) median 0.03473" for one block. The k ≤ 100, s5 value is 0.067 (FLAG 2 of OH1v4MSE_knowledge.md).
  - These differ by about an order of magnitude, and (c)'s rule ("supported if the clip floor alone lifts g by ≥ half of (g − 0.1)") is decided by this number. With 0.5755, (c) is near-automatically supported at k ≤ 100; with 0.03–0.07, it is not.
  - The prediction for (c) at k > 300 ("floor 0.115 vs g 0.41", summary L90) uses ½√v_pool again (L90: "median 1/2 sqrt(v_pool) 0.1152").
- The gain itself against the facts (context only; F5/AF2 are other optimizers at other rates, labelled stand-ins):
  - Early energy-weighted g 0.70–0.71 (k ≤ 100) is above F5's MSE top 0.681 and inside AF2's 0.016–0.741.
  - Late g (k > 300) is 0.4102 (s5, L90) and 0.300 (s6, theory note), inside both ranges.
  - The contract gives the late gain as "0.31–0.35" (L13). That matches neither seed's logged energy-weighted median; say which statistic it is (per-tensor median?) and its source.
- The shadow χ̂ (median 0, per-tensor 5/50/95 in summary L11 ff.) is a single-reading stand-in, and the contract labels it so ("a bracket, not a value"). PASS for that part.

## R-H2: PASS
- "estimated at 0.999·ρ̂₃₂, labelled cap-set"; "No step is read as inside R; logged class L/U is kept" (L9). The (a) reading "cap binds" refers to the cap-set estimate.
- No estimate of R or of χ is stated as the quantity: "shadow χ̂ is a stand-in; every bracket is stated with its width" (L29).

## R-H11: PASS (with a note)
- "Labels: 2 seeds, 1 bench, MSE preliminary" (L29). Any cause marked "supported" stays preliminary.
- Note for the active and coordinator reading of "Drop oh1v4mse_a1_s7 and a2_s7 … paired SE 0.34" (L38): charter §3 names MSE as the case where seed variance is known to be large (F1c: SOAP MSE seeds 8.70 / 27.11 at one rate). Two agreeing paired seeds (+7.36, +6.69) suffice for a hold (decision 1). They are not enough to adopt or close anything; label any cause as 2-seed.

## R-H12: FAIL
- Numbers entering active/ must carry a log path and the md5 of every script they depend on.
- The contract cites summary_v4.txt by path only (md5 c356eea40f7d259b421d5666f96d33e0, not given) and gives (a)'s held-out ratios and bind counts with no script that produced them.
- "One read-only script over four logged JSONs" (L15) is unnamed, with no path and no planned md5.
- The four jsons have md5s in the RUNS rows; cite them.

## R-H14: PASS
- STATUS.json: OH1v4 is "done" (CE); OH1v4_MSE is "running … next: score; R-H7 decision on a1_s7, a2_s7, a3_s5". MSEgap is a new item built on new evidence (the four scored misses), not a return.

## R-S1: FAIL (soft)
- "Theorem 5's excess" and "Theorem 3's b_T" (L13, L28) need the prefix "MEMORY_GAIN", since BEST_STEP has its own Theorems 3 and 5.
- "per-direction" is used for weight-basis directions and labelled; OK.

## R-S2: PASS
- Claims are scoped ("supported only if", "a bracket, not a value").

Required fixes:
1. (R-H0b+) In cause (c), use the right logged quantity and formula: either the clip-floor scale ½√v_pool (L32 0.5755; L90 0.1152) or the clip-bias bound ½√(v_pool/T*) (THEORY CHECKS lines, 0.035–0.067). State which one the rule tests and why. Restate the prediction "floor 0.115 vs g 0.41" in the same quantity.
2. (R-H0b lookups) Cite:
   - the T6 "INVESTIGATE before the runs" line (bso_OH1_v4_mse_T6/summary_v4.txt L32, g_t median 0.7127);
   - the runs' missed THEORY CHECKS (corrected-estimator bias −0.024 to −0.065 vs < 1e-3; clip bias up to 0.067 vs 0.002–0.04);
   - AF2's MSE range.
   Then say which statistic and source "0.31–0.35" (L13) is, given L90 0.4102 (s5) and 0.300 (s6), and whether the T6 "× floor" numbers (L46) are single values at k = 100 or the mean of the last 3.
3. (R-H12) Name the analysis script (path under bench/ or held/, md5 at commit). Give the md5 of summary_v4.txt and the four jsons (from the RUNS rows).
4. (R-S1, soft) Prefix "MEMORY_GAIN" on Theorems 3 and 5.
These are text and citation fixes. A delta check of the revision suffices unless fix 1 changes the rule for cause (c).

R-H0b: PARTLY_MEASURED SIGN by=knowledge_admin:km2
ROW: BLOCK SIGN by=knowledge_admin:km2

# Round 2 (rev 2) — knowledge admin note (knowledge_admin:km2, fork of the calibrated knowledge master), 2026-11-30
Audited: active/inbox/2026-11-30_1423_active-admin_OH1v4-MSE-gain-gap-rev2.md, md5 475ff2cb3409f5b88338a149cb67d4df (matches the brief's 475ff2cb…). Full round (method changed): R-H0p on the whole revision, then the round-1 findings, then the row.
Brief: COORD term 2 (socket 1946880), checked against ROSTER.json fd981f1.
RULES_AT: 1a605cf HEAD: 1ce9609 FRAME_DIFF: read
(Frame diff: SWARM_SETUP +4 lines — misses routed by the coordinator and by the theory scoring fork; node requests include gate pauses; run summaries read in full, INVESTIGATE lines resolved first. None changes this row's items; the last one bears on FLAG 1 of OH1v4MSE_knowledge.md, which rev 2 now cites.)

RULINGS: (BEST_STEP.md at 1a605cf)
- L191 §8: "Anything about more than one step or about the final loss." OBEYED: "L191 §8 end loss and multi-step not theory: obeyed (the gap is fact-based)" (L12); R-H0a lists "the multi-step gap (§8)" as not decided (L19).
- L23 §1: "No distributional form (no Gaussian) is assumed. No per-mode trust levels." OBEYED as a theory claim: (b)'s null uses a "moment-matched law [illustration]" (L26), labelled "not a result" (L12); no per-direction gain is proposed (L12). Note for the theory admin: (b)'s verdict ("heterogeneity supported/not") is read against that chosen law, so it is conditional on it and must say so (R-S2 below); whether an analysis null with a chosen law needs an OWNER QUESTION is the theory row's call.
- L21 §1: "The infinite series is the result; no partial sum is a result." OBEYED: "ppool is MEMORY_GAIN's m = 1 per-tensor truncation, a stand-in for DESIGN M3's gain, not BEST_STEP Theorem 12's χ_k" (L12).
- L9 §0 / L19 §1: "The only cap is the edge of R … there should be no ball or anything similar." OBEYED: "the cap is the edge of R, estimated at 0.999·ρ̂₃₂, steps labelled cap-set, class L/U kept, none read 'inside R'" (L12).
- L189 §8 (per-mode form for cross-entropy): touched only by the CE tie comparison (L2), a reading of the same stand-in, not Theorem 12. OBEYED.

## R-H0p: PASS
- Options and reading rules in BEST_STEP terms: (a)–(f) are readings of logged stand-ins (the per-tensor pooled gain, the pi1 shadow named "MEMORY_GAIN Theorem 1's clipped single reading, never χ", L6), the cap estimate of R's edge (L25), and the step map O4's η* (L29). No theory object is offered as a design option; no reference optimizer is a bar; no divergence is involved (RUNS rows 387–390: no non-finite values). Decisions (1)–(3) are a hold, a seed-count choice and a run choice (L15), none claimed from theory.
- The arm-2 noise stand-in (L29: "arm 2 logs only g, so its share uses arm 1's Σς̂² as a labelled stand-in") is named a stand-in, never Theorem 11's ς_k² or Theorem 12's χ_k (Σς̂² is the weight-basis within-batch spread). PASS on naming; its error is R-H0b+ below.

## Round-1 findings, checked against rev 2
1. R-H0b+ (clip bias quantity): FIXED. "(c) tests the clip-bias bound ½√(v_pool/T*) = 0.035–0.067 (THEORY CHECKS …), not ½√v_pool 0.5755" (L9); "(c) … logged clipb = ½√(v_pool/T*) (0.035–0.067) …; early phase separately, where ½√v_pool ≈ g (0.5755 vs 0.71)" (L27). Checked: summary_v4.txt THEORY CHECKS medians at k ≤ 100 are 0.06684 (s5, L34) and 0.03473 (s6, L124); over all phases and seeds 0.03225–0.06684 (L34, 63, 92, 124, 153, 182). "0.035–0.067" is the k ≤ 100 range; the later-phase minimum is 0.032 (text only: say "k ≤ 100" or widen to 0.032–0.067). ½√v_pool 0.5755 is now used only as the clip-floor scale, correctly named.
2. R-H0b lookups: FIXED. T6 line cited (L20: "g_t ≥ 0.4 on 99 steps (INVESTIGATE before the runs)" (bso_OH1_v4_mse_T6/summary_v4.txt L32)") — verified verbatim at T6 summary L32; missed THEORY CHECKS cited with numbers (L20); AF2 cited (L20, L42); late medians "0.41 / 0.30 (summary L9, L67, L99, L157)" (L20) — verified: L9 0.7127, L67 0.4102, L99 0.6999, L157 0.2995; T6 held-out "k = 100 … pool 52.78, ppool 50.83, const 26.82 × floor" (L15) now labelled as k = 100 held-out values. "0.31–0.35" removed.
3. R-H12: FIXED. Script named "bench/mse_gap_logs.py, new, read-only, md5 at commit" (L24); inputs pinned. md5s verified: mse_s5_a1.json a0bf2041…, mse_s5_a2.json d9fc47f0…, mse_s6_a1.json 18d2a1a1…, mse_s6_a2.json 0022cab0…, summary_v4.txt c356eea4…, T6 mse_s5_a{1,2,3}.json 93028a8a… / ffdef80e… / 49a02c61…, oh1.py e45a02ca… — all match. Text fix: the T6 summary cited at L20 has no md5 (ab1494012c9e5dd4fe6180ca586366af).
4. R-S1 prefixes: FIXED ("MEMORY_GAIN Theorem 5", L2; "MEMORY_GAIN Theorem 3", L15, L28).

## R-H0b (already measured?): PARTLY_MEASURED — verdict correct
- The contract: "R-H0b: PARTLY_MEASURED … Split by cause: not measured" (L20).
- Fresh search: knowledge/ facts (F5, AF2, F1c, F14, F15, F21, MF1), RUNS.md 383–390, bso_OH1_v4_mse/ and _T6/ summaries and jsons, OH1v4MSE_{theory,knowledge}.md, active/inbox observations, held/, dbg_*: no fact or observation splits the MSE gap by cause, measures heterogeneity of the per-direction gain, or logs arm 2's noise. The quantities (a)–(f) read are already logged (steps_log fields eta_star, eta, bind24/32, cls, Lb, g_ew, gain per tensor in arm 1); the task is a computation over them, not a re-measurement. Verified: (a)'s held-out ratios and bind counts (round 1), late η 0.013 vs 0.045 (OH1v4MSE_theory.md L138), OH1v4 CE tie (bso_OH1_v4_ce/summary_v4.txt L340).
- F5 and AF2 are labelled "pooled stand-ins at other optimizers, context only" (L20). Correct.

## R-H0b+ (estimates against measured facts): FAIL — the arm-2 noise stand-in
- (e): "arm 2 logs only g, so its share uses arm 1's Σς̂² as a labelled stand-in" (L29). Verified: arm 2's steps_log has no Σν² or Σς̂² (gain field is the constant 0.1005… per tensor, mse_s5_a2.json step 51).
- No error is stated for the stand-in against the decision's precision ("by sign and a factor 2 in per-step size, per phase", L16). The logged data say the two arms are in different states from k ≈ 75: batch loss Lb, arm 1 ÷ arm 2, recomputed from steps_log: s5 0.97 (k 25), 1.02 (50), 1.37 (75), 1.88 (100), 1.86 (200), 2.28 (300), 2.69 (450), 2.89 (599); s6 1.00, 1.06, 1.93, 2.62, 2.00, 2.20, 2.53, 2.60. On MSE the within-batch spread of the gradient grows with the residual, and the knowledge base's one reading of noise scaling (F7: ς² slope 0.98 against λ, one state, preliminary) says it tracks state. So arm 1's Σς̂² can misstate arm 2's by more than the factor 2 the decision allows, from k ≈ 75 on — exactly where (e) is read ("per-step held-out decrease at k 50–100", L29; "late", L29, L34).
- What would pass: state the stand-in's error (e.g. bracket arm 2's noise share by scaling arm 1's Σς̂² with the logged Lb ratio and with its square), and rule (e) "not resolved" in any phase where that bracket spans the factor 2; or restrict the arm-2 share to k ≤ 50, where Lb agrees within 6%. (Logging arm 2's noise would need a run, outside this contract.)
- Clip bias against measured values: PASS (see round-1 item 1). Gain against facts (context): early g 0.70–0.71 above F5's MSE top 0.681 and inside AF2's 0.016–0.741, late 0.41 / 0.30 inside both; cited correctly.

## R-H2: PASS
- "estimated at 0.999·ρ̂₃₂, steps labelled cap-set, class L/U kept, none read 'inside R'" (L12); "shadow and pool are stand-ins; every bracket with its width" (L31). No estimate is stated as the quantity.

## R-H11: PASS (note)
- "Labels: 2 seeds, 1 bench, MSE preliminary" (L31). Decision (2) "a hold not an adoption" (L15). Any cause marked "supported" stays 2-seed preliminary; it supports a hold, not an explanation used to build on (USER_RULES D2).

## R-H12: PASS
- Every number in the contract carries a log path and line; script named with md5 at commit; input md5s match (above). Text fix only: md5 of the T6 summary (ab149401…).

## R-H14: PASS
- STATUS.json: OH1v4 (CE, done; "MSE leg = OH1v4_MSE", L416), OH1v4_MSE (L435). MSEgap is a new item on new evidence (the four scored misses, the routed "why" task per SWARM_SETUP's new rule); OH5 reconciled, not moved (L21). No return to an earlier directory.

## R-S1: PASS
- "MEMORY_GAIN" prefixes present; "per direction" used for weight-basis directions with MEMORY_GAIN Theorem 3 (L15); no "mode" for weight-basis directions; Gauss–Newton not called curvature.

## R-S2: PASS (note)
- Claims scoped ("supported only if …", L25–26). (b)'s verdict should say "conditional on the moment-matched null law [illustration]".

Required fixes:
1. (R-H0b+) Give the arm-2 noise stand-in an error against the factor-2 precision, using the logged batch-loss ratio (1.4–2.9 from k ≈ 75, above), and rule (e) "not resolved" where the bracket spans a factor 2; or restrict arm 2's share to k ≤ 50.
Text (no re-audit needed): "0.035–0.067" is the k ≤ 100 range (all phases 0.032–0.067); md5 of bso_OH1_v4_mse_T6/summary_v4.txt (ab1494012c9e5dd4fe6180ca586366af); (b)'s verdict labelled conditional on its null law.
A delta check of fix 1 suffices.

R-H0b: PARTLY_MEASURED SIGN by=knowledge_admin:km2
ROW: BLOCK SIGN by=knowledge_admin:km2

## Round 3 (rev 3, 4afa6332) — knowledge admin km2 (fork), 2026-11-30, delta round: R-H0p on the whole revision, then round-2 findings against the rev 2 → rev 3 diff
Contract: active/inbox/2026-11-30_1428_active-admin_OH1v4-MSE-gain-gap-rev3.md, md5 4afa633202febfe3239d4855600f46a2 (verified).
RULES_AT: 1a605cf HEAD: 791af03 FRAME_DIFF: read
(Frame diff: SWARM_SETUP §0c gains four process bullets — miss routing, node requests with gate pauses, "Run summaries are read in full … an INVESTIGATE line is resolved first". Nothing on this row's calibration items; the last bullet bears on this task's T6 history and is consistent with the contract's citation of it.)

RULINGS:
- BEST_STEP L191 (§8): "Anything about more than one step or about the final loss." Touched (the end-loss gap; cause (e)'s multi-step reading). Obeyed: contract L9 "L191 §8 multi-step and end loss not theory: obeyed (fact-based)".
- BEST_STEP L23 (§1): "… No distributional form (no Gaussian) is assumed. No per-mode trust levels. …" Touched ((b)'s null laws; R1's per-direction χ̂_T). Obeyed: null laws "[illustration], outcomes conditional on them"; R1 "estimates τ² as a diagnostic only, no per-direction gain proposed" (L9, L24, L29).
- BEST_STEP L189 (§8): "The per-mode form of the expected residual for cross-entropy." Not touched (MSE only). Theorem 12 (L169) is not claimed: "a stand-in for DESIGN M3's per-direction gain, not Theorem 12's χ_k" (L29); "ppool … not BEST_STEP Theorem 12's χ_k" (L9).
- BEST_STEP L9 / L21 (cap = edge of R; no fraction): touched (cap-set steps). Obeyed: "cap = edge of R, estimated at 0.999·ρ̂₃₂, cap-set, class L/U kept, none 'inside R'" (L9); the 0.999 guard is the owner's labelled guard.

### R-H0p (whole revision): PASS
- (a)–(f) and R1/R2 restated: (a) the cap, read on cap-set steps of the 0.999·ρ̂₃₂ estimate — an estimate, not R; allowed. (b) a single-common-gain null with outcomes "supported" / "not resolved" only, "Conditional on the null laws" (L24) — a labelled illustration, not a theory result; allowed. (c), (f) logged clip-bias / lag quantities of the stand-in estimator; allowed. (d) code trace; allowed. (e) a fact-based per-step comparison, with arm 2's noise a bracketed stand-in, "Trajectory confound labelled" (L25); the derived η* ratio carries "[truncation: G-weighting of the noise dropped]"; allowed. R1/R2: "MEMORY_GAIN Theorem 3's predictable corrected χ̂_T … a stand-in for DESIGN M3's per-direction gain, not Theorem 12's χ_k" (L29); allowed. No reference optimizer as a bar; no end-loss theory claim; no spread used as an error bound (the bracket is reported as a bracket, and "not resolved" where it spans a factor 2).

### Round-2 findings against rev 3
1. **R-H0b+ (arm-2 noise stand-in): FIXED.** Rev 3 L25: "Arm 2 logs only g: its Σς̂² is arm 1's scaled by the logged Lb ratio arm 1/arm 2 (1.37–2.89 from k = 75), bracketed between ratio¹ and ratio²; 'not resolved' wherever that bracket spans a factor 2 (expected from k ≈ 75), → R2; trusted unbracketed only at k ≤ 50 (Lb within 6%)." Checked against the logs: arm 2 does log only g (steps_log keys; `gain` per tensor = 0.1000026…, no Σν²/Σς̂²), so the stand-in is needed and R2 measures arm 2's own noise. Lb ratio per step (mse_s{5,6}_a1.json ÷ _a2.json, info.steps_log Lb): within 0.95–1.05 at k ≤ 50 at both seeds (s5 min 0.95 at k 32; s6 1.05 at k 50) — "trusted unbracketed only at k ≤ 50" holds. Text item (author, no re-audit): the bracket (width = the ratio) spans a factor 2 from **k = 77 at s6 but only from k = 227 at s5** (s5 ratio 1.34 at k 75, 1.47 at k 80); per-step range at k ≥ 75 is 1.34–2.96 (s5) and 1.89–2.77 (s6). Give "1.37–2.89" its smoothing/source, and say "from k ≈ 77 (s6), 227 (s5)". The rule is per step, so the decision is unchanged.
2. **Text: clip-bias range: FIXED.** L23 "(0.035–0.067 k ≤ 100; 0.032–0.067 all phases)".
3. **Text: T6 summary md5: FIXED.** L17 "T6 summary L32, md5 ab149401…", L20 "ab149401…"; verified: bso_OH1_v4_mse_T6/summary_v4.txt md5 ab1494012c9e5dd4fe6180ca586366af. The four arm JSONs' md5s (a0bf2041…, d9fc47f0…, 18d2a1a1…, 0022cab0…) and summary c356eea4… verified.
4. **Text: (b) conditional on its null law: FIXED.** L24 "Conditional on the null laws."

### R-H0b: PARTLY_MEASURED — PASS
The contract: "Split by cause, τ² and arm 2's noise: not measured" (L17). Checked: no τ² or per-direction χ̂_T readout exists in bso_OH1_v4_mse*, knowledge/ or RUNS.md; arm 2's logs carry no noise sums (above). The measured parts are cited with labels (ε-bounds, κ̂_u "measured (preliminary)"; T6 INVESTIGATE; F5, AF2 "stand-ins, context only").

### R-H0b+: PASS
Clip bias ½√(v_pool/T) 0.035–0.067 (k ≤ 100) against the logged values: agrees (round 2 recomputation). Arm-2 stand-in bracketed against the logged Lb ratio (item 1). R1's target τ̂ ≤ 0.13 is a prediction, not a logged value restated.

### R-H2: PASS — no estimate of R called R ("cap-set", "none 'inside R'").

### R-H11: FAIL (text-only)
Rev 2 had "Labels: 2 seeds, 1 bench, MSE preliminary; shadow and pool are stand-ins; every bracket with its width." (rev 2 L31). Rev 3 deletes it, and no labels section replaces it (grep: "preliminary" appears only at L12 for decision (2) and L17 for ε-bounds). The stop condition marks causes (a)–(f) "supported / refuted" (L13) — explanations from 2 seeds, 1 bench — and R1/R2 are 1 seed, 100 steps; none is labelled preliminary. An unlabelled claim from < 3 seeds is a FAIL (rubric R-H11).
Fix: restore the Labels line, and add "R1/R2: 1 seed (5), 100 steps, MSE, preliminary; τ̂ conditional on T = 50".

### R-H12: FAIL (text-only)
R1/R2's output directory is not named. The given shape (L30) has no OUT_V4, so run_oh1.sh:66 defaults to `$SCRATCH/hn_logs/bso_OH1_v4_mse`, the directory holding this contract's pinned inputs; run_oh1.sh:181 then STOPs ("already has mse_s5_a1.json (use a new OUT)"). So as written the readout has no log path for its numbers. The hook bench/mse_tau_readout.py (not yet in bench/) must also enter the provenance md5 list (run_oh1.sh:125 lists run_oh1.sh, oh1.py, … but no hook).
Fix: set `OUT_V4=$SCRATCH/hn_logs/bso_MSEgap_R1` (R2: `…_R2`) in the exact line, and record mse_tau_readout.py's and mse_gap_logs.py's md5s in provenance. Code side, for the code auditor: check that YCONMD5 for this contract passes run_oh1.sh's MSE contract-md5 check.

### R-H14: PASS — "Movement: OH1v4, OH1v4_MSE; new item; stuck loop: no" (L38); new evidence (the four MSE runs), so not a loop.
### R-S1: PASS — "per weight-basis direction", χ̂_T a stand-in. ### R-S2: PASS.

### Required fixes (all text-only; a delta confirmation against the diff, no full round)
1. Restore the result labels (R-H11), including R1/R2 as 1 seed, preliminary.
2. Name OUT_V4 for R1/R2, and put both new scripts' md5s in provenance (R-H12).
3. Text: the Lb-ratio range and its source; the factor-2 crossing is k ≈ 77 at s6 and k ≈ 227 at s5.

R-H0b: PARTLY_MEASURED SIGN by=knowledge_admin:km2
ROW: BLOCK SIGN by=knowledge_admin:km2

## Round 4 (rev 4, 7db557ac) — knowledge admin km2 (fork), full round
Contract: active/inbox/2026-11-30_1431_active-admin_OH1v4-MSE-gain-gap-rev4.md, md5 7db557aca2642b96ab1c9fa25bea8051 (verified).
RULES_AT: 1a605cf HEAD: 85d522e FRAME_DIFF: read
Frame diff: SWARM_SETUP.md +4 lines (missed predictions routed; theory admin routes misses; node requests include gate pauses; run summaries read in full, INVESTIGATE resolved first). Nothing in it changes this row; noted that the T6 INVESTIGATE line now needs an `INVESTIGATED:` line in a gate note (coordinator's item).

RULINGS:
- BEST_STEP l.9 (§0): "The only cap is the edge of $R$. There is no ball, damping, radius, fraction or trust level, and no frozen kernel; nothing is truncated." — OBEYED: caps at "0.999·ρ̂₃₂ (root-test estimate, labelled)" (rev 4 L10), the owner-allowed labelled guard; no fraction swept.
- BEST_STEP l.21 (§1): "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." — OBEYED: "ppool is MEMORY_GAIN's m = 1 per-tensor truncation, a stand-in for DESIGN M3's gain, not Theorem 12's χ_k" (L10).
- BEST_STEP l.23 (§1): "No distributional form (no Gaussian) is assumed. No per-mode trust levels." — OBEYED: "all gains are one scalar per tensor" (L10); arm A's g = 0.41 is "a disclosed interim constant" (L23), a design constant, not a theory object.
- BEST_STEP l.191 (§8): "Anything about more than one step or about the final loss." — OBEYED: "every end-loss prediction below is fact-based" (L10); arm predictions marked "(fact-based)" (L23–25).
- BEST_STEP l.189 (§8): "The per-mode form of the expected residual for cross-entropy." — not touched (MSE only).

### R-H0p: PASS
- Arm A (L23): gain=const at b1 0.59 (g 0.41): a fixed per-tensor scalar memory rate, a design constant disclosed as interim; claims nothing about Theorem 12's χ_k. Allowed.
- Arm B (L24): one-step decreases at shared saved states of a deterministic replay: (i)/(ii) O4's η* (DESIGN O4, order-1, "exact for Φ₁" — a truncation, named), (iii) "line optimum of the real loss on [0, 0.999·ρ̂₃₂(u))" (ESTIMATORS E7, a stand-in computation, not d*); caps on each u's own estimate. One-step statements, no end-loss theory claim. Allowed.
- Arm C (L25): the signed per-step pool arm; no theory claim. Allowed.
- Divergence/non-finite handling: "classified (left R or unclassified, never 'inside R'; inside R would be a bug)" (L10). Obeys the owner's 2026-11-29 rulings.
- Decision readings (L14, "with arm 1" ≥ 9 / "with arm 2" ≤ 6) are fact-based thresholds at seed 5, not theory. No reference optimizer as a bar.

### Round-3 findings against rev 4
1. R-H11 labels: FIXED. L34 "Existing results '2 seeds, MSE preliminary'; every new arm '1 seed, preliminary'".
2. R-H12 OUT_V4 and hook md5: FIXED for the new ARMSET=gap block — L30 "OUT_V4 set explicitly to $SCRATCH/hn_logs/bso_MSEgap … new code md5s listed in provenance". NOT FIXED for arm C — see R-H12 below.
3. Text (Lb bracket crossing k≈77 / k≈227): MOOT — (e) and the Lb bracket are dropped (L7).

### R-H0b: PARTLY_MEASURED — PASS on the verdict, two citation fixes
Checked against $SCRATCH/hn_logs/bso_OH1_v4_mse/summary_v4.txt (md5 c356eea40f7d259b421d5666f96d33e0, as cited) and the run JSONs:
- "end at 11.35 / 10.63 × floor against 3.99 / 3.93" (L2): summary L4 11.3533, L94 10.6270, L184 3.9891, L199 3.9337 — correct.
- CE tie "paired +0.0043, SE 0.016; bso_OH1_v4_ce/summary_v4.txt L340": L340 "-0.0229 +0.0333 +0.0026 ; mean 0.004346, SE 0.01626 (2 dof)" — correct (CE 3 seeds).
- "paired SE 0.34" (L13): summary L214 "SE 0.3355 (1 dof)" — correct.
- **"the 0.41 late level"**: "Logged g: k ≤ 100 0.71, k 101–300 0.63, k > 300 0.41 (s5)" (L19) and "the logged s5 k > 300 energy-weighted median, summary L67" (L23): summary L9 0.7127, L38 0.626, L67 0.4102 (5–95% 0.3106–0.494) — correct and seed-labelled. Seed 6's are 0.6999 / 0.6024 / 0.2995 (L99, L128, L157): the contract does not claim 0.41 for both seeds, but its conditional seed-6 rerun of an arm landing "between" (L15) would run A at 0.41, which is not s6's late level (0.30). Text fix 2.
- "Cap-set on 91/99 vs 90/99 steps (s5, k ≤ 100)" (L19): summary bind32 0.919 / 0.909 of 99 — correct.
- **"Late η 0.013 vs 0.045 (k > 300)"** (L19): from mse_s5_a{1,2}.json diag (every 10 steps, k > 300, 30 points): arm 1 median 0.0138 (mean 0.0140), arm 2 median 0.0417 (mean 0.0405). 0.045 is neither; s6 gives 0.0150 / 0.0434. Text fix 3 (source and statistic).
- **T6 "held-out: pool 52.78, ppool 50.83, const 26.82 × floor … so per-step pooling vs windowed is answered to k = 100"** (L19): the numbers are the single held-out point at k = 100 ÷ 1.28 (T6 JSONs: a3 52.78, a1 50.83, a2 26.82), not T6's end/floor (summary ab149401… L4/L36/L43: 60.1560 / 36.5039 / 61.2987, mean of last 3). And RUNS.md rows 383–385 label each T6 run "timing run, not a result", 1 seed, K = 100. "Answered" overstates a timing run's single point (R-H11 / R-S2): label it "indicated (T6 timing run, 1 seed, k = 100 single point; not a result per RUNS.md 383–385)". Text fix 4. It does not change the decision, since arm C runs anyway.
- OH5 "9.71 vs 10.60, MSE rate 0.02" (L20): ON_HOLD L119 "MSE, rate 0.02: 9.71 against the variant's 10.60" — correct.
- Prior measurement of what the arms measure: searched RUNS.md (b1/β₁ variants, shadow, MSE const/ppool rows), knowledge/ (F5, AF2, F14, F15, F21), bso_OH1_v4_mse*, T6, held/ via the ledger. No fixed-gain run at a level other than 0.1 on MSE in OH1 v4, no shadow memory, no one-step direction-vs-scale test at shared states. Not measured: confirmed.

### R-H0b+: FAIL (decision-changing)
Arm A's constant against the measured level it stands for: the arm "Isolates the gain LEVEL from the derived estimator" (L23), with reading "with arm 2 → the estimator carries it". But arm 1's logged level is not 0.41 over the run: s5 0.7127 (k ≤ 100, 5–95% 0.5513–0.8179), 0.626 (100 < k ≤ 300, 0.4925–0.8064), 0.4102 (k > 300) (summary L9, L38, L67). The fixed 0.41 lies below the 5% point of both early phases, i.e. it matches arm 1's level only in the late phase. The held-out ratio arm 1 ÷ arm 2 is already 1.895 at k = 100 and 2.314 at k = 300 (s5, mse_s5_a{1,2}.json hl; 2.679 / 2.213 at s6), so most of the gap opens while arm 1's level is 0.63–0.71, not 0.41. An A result "with arm 2" would then not separate "the estimator" from "the early high level"; the reading rule attributes it to the estimator. Fix (either): (a) A uses arm 1's logged level schedule (the per-phase or per-10-step energy-weighted median of g from mse_s5_a1.json, fixed, no estimator), so A matches arm 1's level throughout; or (b) keep g = 0.41 and change A's reading to "with arm 2 → the estimator or the early level (0.63–0.71) carries it; not separated", and state which cause is then left open for decision (1).
Other estimators: B's shadow uses "oh1.py L450–455's update on the same readings" with g = 0.1 (arm 2's constant) — consistent with arm 2's logged "gain used … median 0.1" (L193, L197). B's η* and line optimum are computations at saved states; no measured value to compare. No other mismatch.

### R-H2: PASS
"estimated at 0.999·ρ̂₃₂ (root-test estimate, labelled)" (L10); "ρ̂ a root-test estimate" (L34); line optimum on [0, 0.999·ρ̂₃₂(u)) is a stand-in by E7. No estimate called R.

### R-H11: FAIL (text-only)
Labels present (L34). But the T6 reading "answered to k = 100 (window not the cause there)" (L19) rests on a 1-seed timing run that RUNS.md labels "timing run, not a result"; and "One seed (5) suffices" (L15) is argued from pairing (stable gap 7.36 / 6.69) — acceptable as a stated design choice for "with arm 1 / with arm 2", provided every arm result is labelled 1 seed, preliminary, which L34 does. Fix: text fix 4.

### R-H12: FAIL (text/command, not decision-changing)
Arm C: "No new code: the signed oh1v4mse_a3_s5" (L25) is not in the ARMSET=gap block, so no OUT_V4 is set for it (L30 sets it for "arm A; arm B's replay"). Run as signed (ARMSET=v4, ARMI=3), run_oh1.sh:66 gives OUT=$SCRATCH/hn_logs/bso_OH1_v4_mse, and run_oh1.sh:208–215 then rewrites $OUT/summary_v4.txt over all mse_s*_a*.json present. That replaces summary_v4.txt md5 c356eea4…, which this contract (L2) and RUNS.md rows 387–390 cite. Fix: give arm C its own OUT_V4 (e.g. $SCRATCH/hn_logs/bso_MSEgap_C), or copy and md5-pin summary_v4.txt before C runs; and state C's gate and ledger label (task OH1v4MSE vs MSEgap: L22 says every arm runs "with GATE=MSEgap").
New code (oh1.py shadowc/save, bench/mse_gap_onestep.py, the gap block): md5s "listed in provenance" (L30) — PASS as planned; the code auditor checks the recording.

### R-H14: PASS
"Movement: new item; stuck loop: no (method changed)" (L40); STATUS.json has no MSEgap entry yet; rev 4 brings a changed method (ablations) and new evidence since rev 1–3. Not a loop.

### R-S1: PASS — "one scalar per tensor", "per-tensor truncation", "direction" used for u; no "mode" misuse.
### R-S2: FAIL (soft) — "separate the causes by construction" (L6) overstates A (see R-H0b+); "answered to k = 100" overstates T6.

### Required fixes
1. (decision-changing, R-H0b+) Arm A: match arm 1's logged level over the whole run (logged schedule), or narrow A's reading so "with arm 2" does not name the estimator alone.
2. (text) Seed-6 conditional run of A: state the level used (s6's logged late level is 0.2995, L157) or why 0.41 is kept.
3. (text) "Late η 0.013 vs 0.045": medians are 0.0138 vs 0.0417 (s5, mse_s5_a{1,2}.json diag, k > 300); give source and statistic.
4. (text, R-H11) T6: state the numbers are held-out at k = 100 ÷ floor (end/floor 60.16 / 36.50 / 61.30) and label the reading "indicated by a 1-seed timing run (RUNS.md 383–385: not a result)", not "answered".
5. (command, R-H12) Arm C: own OUT_V4 (or md5-pinned copy of summary_v4.txt before it runs), and its gate and ledger label.
Fix 1 needs a delta round on A's design; fixes 2–5 are text/command and need only confirmation against the diff.

R-H0b: PARTLY_MEASURED SIGN by=knowledge_admin:km2
ROW: BLOCK SIGN by=knowledge_admin:km2

---
## Round 5 (rev 5, dbefbfe3) — knowledge admin km2 (fork), delta round, 2026-11-30
Contract: active/inbox/2026-11-30_1436_active-admin_OH1v4-MSE-gain-gap-rev5.md, md5 dbefbfe35bfcf47f9c23cd4c90b4c07c (verified). Diffed against rev 4 (…_1431_…-rev4.md).
RULES_AT: 1a605cf HEAD: e71f0c8 FRAME_DIFF: read
(Frame diff: SWARM_SETUP.md +5 lines — misses routed by the theory fork; node requests include gate pauses; run summaries read in full, INVESTIGATE resolved first; failure series in calibration. None changes this row's items for this contract.)

RULINGS:
- BEST_STEP L9 (§0): "The only cap is the edge of R. There is no ball, damping, radius, fraction or trust level" — obeyed: cap at 0.999·ρ̂₃₂ "(root-test estimate)", the guard labelled; B's line search on [0, 0.999·ρ̂₃₂(u)) is a numerical guard on an estimate, no result read from 0.999.
- BEST_STEP L23 (§1): "No distributional form (no Gaussian) is assumed. No per-mode trust levels." — obeyed: "one scalar gain per tensor in every arm; A's schedule is per tensor, not per direction".
- BEST_STEP L21 (§1): "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." — obeyed: E11 "order-1 value … cited", truncation named; ppool "a stand-in for DESIGN M3's gain, not Theorem 12's χ_k".
- BEST_STEP L191 (§8): "Anything about more than one step or about the final loss." — obeyed: "every end-loss prediction is fact-based, none is theory"; predictions labelled "(fact-based)".

R-H0p (whole revision): PASS. A: fixed per-tensor gain schedule copied from arm 1's log = a disclosed interim setting, not a theory object. B: one-step decreases at η* (O4/E11, order 1 cited) and at the real-loss line optimum (E7, a computation) — stand-ins named; g*_W "PENDING … nothing rests on it before merge". C: ppool with T = 10 fixed, disclosed. Non-finite values "classified (left R or unclassified; inside R would be a bug)". No reference optimizer used as a bar; no estimator called Theorem 11/12's object.

Round-4 findings against the diff:
1. R-H0b+ arm A level (decision-changing in r4): FIXED in kind — "constant 0.41 replaced by arm 1's logged per-tensor phase-median schedule (summary_v4.txt s5 tables L12–31, L41–60, L70–89, column g; s6 L102–121, L131–150, L160–179)". Checked: those line ranges are exactly the per-tensor tables for the three phases of each seed (header lines 11/40/69/101/130/159; emb … hb rows); summary_v4.txt md5 c356eea40f7d259b421d5666f96d33e0 matches the contract's c356eea4…. Energy-weighted phase medians quoted (s5 0.71 / 0.63 / 0.41; s6 0.70 / 0.60 / 0.30) match summary L21/L50/L79 (0.7127, 0.626, 0.4102) and L122/L151/L180 (0.6999, 0.6024, 0.2995). But see new finding N1 (within-phase match).
2. R-H12 arm C OUT_V4: FIXED — "OUT_V4=$SCRATCH/hn_logs/bso_MSEgap_<arm>" per arm (new folders; none is bso_OH1_v4_mse; run_oh1.sh L66 honours OUT_V4); C "own RUN label, gate MSEgap, own OUT_V4".
3. η medians: FIXED — "late η medians 0.0138 vs 0.0417 (mse_s5_a{1,2}.json diag, k > 300)".
4. T6 "indicated": FIXED — "T6 numbers 'indicated by a 1-seed timing run' (held-out at k = 100 ÷ floor 50.83 / 26.82 / 52.78; T6 end/floor 60.16 / 36.50 / 61.30 …; RUNS.md 383–385: not a result)". Checked: held-out at k = 100 ÷ 1.28 from bso_OH1_v4_mse_T6/mse_s5_a{1,2,3}.json = 50.83 / 26.82 / 52.78; RUNS 383–385 give 60.1560 / 36.5039 / 61.2987.
5. s6 level: FIXED — "A at s6 uses the s6 schedule"; s6 levels 0.70 / 0.60 / 0.30 stated.
6. Labels (R-H11): FIXED — "existing results 2 seeds, MSE preliminary; every new arm 1 seed, preliminary; A's schedule, C's T = 10, B's shadow disclosed interim settings; ρ̂ a root-test estimate."

New findings:
- **N1, R-H0b+: FAIL (text/schedule-file fix; not decision-changing for the seed-5 run).** The contract says the schedule "matches the level in every phase (incl. k 50–100, where the arms separate)". The schedule is constant within each phase, at the phase median. Computed from the per-step energy-weighted gain in the run logs (mse_s{5,6}_a1.json info.steps_log g_ew), the sub-phase medians are:
  - s5: k 1–50 0.697, k 51–100 0.735 (phase value 0.713: matches where the gap opens); k 101–200 0.731, k 201–300 0.538 (phase value 0.626: −0.10 / +0.09, about ±15%); k > 300 0.410.
  - s6: k 1–50 0.736, **k 51–100 0.569** against the phase value 0.700 (+0.13, +23%), in exactly the window where s6's held-out ratio a1/a2 rises 1.06 → 2.68 (k 50 → 100; diag); k 101–200 0.774, k 201–300 0.517 (phase 0.602); k > 300 0.299.
  So the claim holds for s5's separation window and fails for s6's. Since A at s6 runs only if s5 lands "between", this changes no s5 reading, but the s6 reading as written would be confounded. Fix: either build the schedule on finer phases (at least k 1–50 / 51–100 / 101–200 / 201–300 / >300) from the per-step logs, or keep phase medians and state the within-phase deviations above and that A(s6) does not match arm 1 at k 51–100. (The per-tensor values within those sub-phases are not in the summary; the steps_log has g_ew per step.)
- **N2, R-H12: FAIL (text fix).** "a schedule file bench/mse_gap_sched_s{5,6}.json generated from those lines (md5 at commit)": the generating script (or the hand-transcription procedure and its check) is not named, and its md5 is not in the provenance plan ("New code md5s in provenance" lists run_oh1.sh, oh1.py options and mse_gap_onestep.py). Name the generator and pin its md5, plus the input summary md5 (c356eea4…) and the steps_log jsons' md5s if N1 uses them.
- **N3, text (R-H0b, Lookups):** "RUNS L19" among the "g = 0.1 fixed-gain arms" is the OH1 grid arm 7, CE, re-implementation era ("bso_slurm/arm7 … gain=const CE … end 1.3600"); label it CE / re-implementation, or drop it from the MSE comparison context.
- Checked, no finding: B's pools — "line search on the 256 pool (seed 6065), scored on the 1024 pool (seed 16065), overlap 0 (mse_s5_a1.log L4–6)" matches the log (overlap 0, hashlist md5s). ESTIMATORS E11 exists (L122, "[exact for Φ₁ …; truncation: order 1, R dropped]"). MEMORY_GAIN Theorem 1(a) merged. g*_W is theory/inbox/2026-11-30_1437_theory-admin-tm_weighted-pool-gain.md, PENDING as stated.

Item verdicts:
- R-H0b: PARTLY_MEASURED — PASS (search: RUNS 383–390, T6, summary_v4.txt, steps_log; "No arm separating level, fluctuation, scale or lag is measured" is true; nothing in knowledge/ or held/ answers the ablations).
- R-H0b+: FAIL (N1).
- R-H2: PASS ("ρ̂ a root-test estimate"; "cap-set steps labelled").
- R-H11: PASS (labels restored; new arms 1 seed, preliminary).
- R-H12: FAIL (N2).
- R-H14: PASS (new item; method changed in rev 4; no move proposed).
- R-S1: PASS ("per tensor, not per direction"; no "mode" for weight-basis directions). R-S2: PASS except N1's "matches the level in every phase" (overstated for s6).

Required fixes (all text/command; a delta confirmation is enough, no full round):
1. N1: finer-phase schedule from the per-step logs, or state the within-phase deviations (s5 101–300 ±0.10; s6 51–100 +0.13) and drop "matches … in every phase" for s6.
2. N2: name the schedule-file generator and pin its md5 (and its inputs' md5s) in provenance.
3. N3: label RUNS L19 as CE / re-implementation.

R-H0b: PARTLY_MEASURED SIGN by=knowledge_admin:km2
ROW: BLOCK SIGN by=knowledge_admin:km2

---
## Round 5.1 (rev 5.1, c8c90794) — knowledge admin, delta confirmation (fork of km2), 2026-11-30

Contract: active/inbox/2026-11-30_1442_active-admin_OH1v4-MSE-gain-gap-rev5.1.md, md5 c8c90794d2c7d437a50ff3c42ef194c6 (verified). Diffed against rev 5 (2026-11-30_1436_…-rev5.md).
RULES_AT: 1a605cf HEAD: 83a911f FRAME_DIFF: read
Frame diff read: SWARM_SETUP +5 bullets (misses routed by the theory admin; node requests include gate pauses; run summaries read in full, INVESTIGATE resolved first; failure series in calibration). None changes this row's items.

RULINGS:
- BEST_STEP l.191 (§8): "Anything about more than one step or about the final loss." — obeyed: "every end-loss prediction is fact-based, none is theory"; predictions labelled "(fact-based)".
- BEST_STEP l.23 (§1): "No distributional form (no Gaussian) is assumed. No per-mode trust levels." — obeyed: one scalar gain per tensor in every arm; A's schedule is per tensor and per 50-step block, not per direction; no distributional model.
- BEST_STEP l.9 (§0): "The only cap is the edge of R. There is no ball, damping, radius, fraction or trust level" — obeyed: cap = edge of R estimated at 0.999·ρ̂₃₂ (the owner-allowed numerical guard), cap-set steps labelled.
- BEST_STEP l.189 (§8): "The per-mode form of the expected residual for cross-entropy." — not touched (MSE); ppool named "a stand-in for DESIGN M3's gain, not Theorem 12's χ_k".

R-H0p (whole rev 5.1): PASS. Options restated: A = a fixed per-tensor, per-block gain schedule taken from arm 1's log (a design stand-in, labelled interim setting), B = one-step comparison of arm 1's direction against a shadow const direction at O4's η* and at the real-loss line optimum inside 0.999·ρ̂₃₂ (stand-ins, estimate labelled), C dropped. No theory object is a design option; no estimator is called Theorem 11/12's object; end loss fact-based; divergences to be classified ("left R or unclassified; inside R would be a bug").

Round-5 findings against the diff:
1. R-H0b+ (arm A schedule fit): FIXED. QUOTE: "per tensor and per 50-step block (k 1–50, 51–100, …, 551–600), the fixed gain is the median of arm 1's logged per-step gain field g (mse_s5_a1.json steps_log `gain.<tensor>`…)". Checked from the logs (steps_log[].gain[t][schema.gain.index('g')]): energy-weighted g by block, s5: 0.697, 0.735, 0.767, 0.674, 0.569, 0.514, 0.468, 0.422, 0.403, 0.353, 0.399, 0.386; s6: 0.736, 0.569, 0.821, 0.662, 0.560, 0.493, 0.367, 0.399, 0.291, 0.280, 0.287, 0.268. The 50-step blocks follow s6 k 51–100 (0.569) and s5's k 101–300 drift (0.767 → 0.514), which the phases missed. Within-block per-tensor median absolute deviation of g: median over tensors 0.009–0.074, max 0.174 (s6); the script prints it and the deviation is "reported, not removed" — PASS.
2. R-H12 (generator script): FIXED as a plan. QUOTE: "written to bench/mse_gap_sched_s{5,6}.json by bench/mse_gap_sched.py (new, read-only; md5s of script and files at commit)". The script does not exist yet (new); its md5 and the schedule files' md5s go into provenance at commit. Inputs: mse_s{5,6}_a1.json md5s should be listed too (text).
3. Text, RUNS L19: FIXED in part. QUOTE: "RUNS L19 (CE)". RUNS.md L19 is bso_slurm/arm7, OH1 grid gain=const, CE, on the bso.py re-implementation, flag "transport bug in gain=const arms"; round 5 asked "CE / re-implementation". Text-only.

New findings
- **N4 (R-H0b+, decision-changing for arm A's code): the schedule contains exact zeros, and the const path cannot take g = 0.** At s5, k 51–100, the block median of g is 0.000 for b0.q (29 of 50 steps exactly 0; max 0.043) and b0.k (36 of 50 exactly 0; max 0.024). A's rule "per-tensor b1 = 1 − g" then gives b1 = 1, and the const path at oh1.py (md5 e45a02ca…) L454–455 computes `(1 - b1) / (1 - b1 ** t)` and `mh = ea / (1.0 - b1 ** t)`: 0/0 and division by zero. The run would be non-finite on those tensors (a bug, not a theory fact), or the code would add an undisclosed clamp (a new constant). The contract's own example of low-gain tensors, "g ≈ 0.02–0.03, b1 ≈ 0.97: b0.q, b0.k, b1.q", does not match the log: b0.q/b0.k are 0 in that block, and b1.q is 0.26–0.41 there (median 0.308) and is never at or below 0.05 in any block at s5 or s6. Fix: state what A does at g = 0 (for example: memory frozen at its prior with the corrected mean defined as the prior, or a floor with its value disclosed and the reading labelled conditional on it), make it a code-trace item, and correct the example.
- **N5 (R-H0b+ / R-S2, text-only but it changes how decision (2) is recorded): the lag bound is a median.** QUOTE: "the logged lag bias −(T+1)/2·ġ moves g by < 0.04 against a 0.2–0.6 gap". From the logs, |(T*+1)/2·ġ| over all tensor-steps: s5 median 0.038, p90 0.158, p95 0.241, max 1.04; s6 median 0.035, p90 0.141, p95 0.213, max 1.27 (theory note MSEgap_theory.md L564 gives 0.035 [0.16] at s5, k ≤ 100). "< 0.04" holds at the median, not as a bound; the upper tail reaches the gap's lower end. Fix: state the statistic ("median 0.035–0.038; p95 0.21–0.24 per tensor-step") and record the lag as "median shift below the gap; tails not excluded; preliminary", not "not carrying the gap".

R-H0b: PARTLY_MEASURED — unchanged: rows 383–390, T6 (1-seed timing run, not a result), logged g by phase and now by block; no arm separating level, fluctuation or scale is measured.
R-H2: PASS (ρ̂₃₂ a root-test estimate; ppool a stand-in).
R-H11: PASS (QUOTE: "existing results 2 seeds, MSE preliminary; every new arm 1 seed, preliminary"; C's lag account "preliminary").
R-H12: PASS as a plan (script and schedule md5s at commit); add the input jsons' md5s.
R-H14: PASS (new item; arm C dropped, not moved).
R-S1: PASS. R-S2: FAIL (soft), see N5.

Required fixes:
1. N4 (decision-changing for arm A's code): define A at g = 0 (b1 = 1), disclose any floor, add a code-trace item; correct the low-gain example (b0.q/b0.k 0 at s5 k 51–100; drop b1.q).
2. N5 (text-only): state the lag-bias statistic with its tail; reword the arm-C record.
3. Text: RUNS L19 "(CE, re-implementation, transport bug flagged)"; list the input jsons' md5s for the schedule.
A delta check of fix 1 is enough.

R-H0b: PARTLY_MEASURED SIGN by=knowledge_admin:km2
ROW: BLOCK SIGN by=knowledge_admin:km2

## Round 5.2 (rev 5.2, 090e6bf1) — knowledge admin km2 (fork), delta confirmation of Round 5.1, R-H0p on the whole revision
Contract: bs_optimizer/active/inbox/2026-11-30_1445_active-admin_OH1v4-MSE-gain-gap-rev5.2.md, md5 090e6bf1b5dbd359a3621ebb8bed9a23 (verified). Diffed against rev 5.1 (…_1442_…rev5.1.md).

RULES_AT: 1a605cf HEAD: 6874afa FRAME_DIFF: read
(Frame diff 1a605cf..6874afa: SWARM_SETUP.md only, 5 added bullets: missed predictions routed, the theory admin routes misses, node requests include gate pauses, run summaries read in full / INVESTIGATE resolved, failure cases join calibration. None changes the knowledge row's items for this contract.)

RULINGS: (BEST_STEP.md, verbatim, line numbers)
- L9: "The only cap is the edge of $R$. There is no ball, damping, radius, fraction or trust level, and no frozen kernel; nothing is truncated." Obeyed: the cap is "the edge of R, estimated at 0.999·ρ̂₃₂ (root-test estimate), cap-set steps labelled" (contract L18); no fraction or trust level is an option.
- L21: "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." Obeyed: ppool is named "MEMORY_GAIN's m = 1 per-tensor truncation, a stand-in for DESIGN M3's gain" (L18); the 0.999 factor is the allowed numerical guard.
- L23: "No distributional form (no Gaussian) is assumed. No per-mode trust levels." Obeyed: "one scalar gain per tensor in every arm; A's schedule is per tensor, not per direction" (L18).
- L189: "The per-mode form of the expected residual for cross-entropy." Not touched (MSE only; no χ_k claim).
- L191: "Anything about more than one step or about the final loss." Obeyed: "every end-loss prediction is fact-based, none is theory" (L18); predictions for A and B are labelled "(fact-based)" (L33, L34).

**R-H0p: PASS (whole revision).** Options and readings in BEST_STEP terms: A replaces the stand-in gain estimator by a logged schedule of the same stand-in (a design comparison between two stand-ins, no theory object treated as a design choice); B compares two directions at O4's scale and at the real-loss line optimum inside the root-test estimate of R (labelled estimate, ESTIMATORS E7), a one-step comparison; decision (2) is a hold, not an adoption, and rests on facts. No estimator is called Theorem 11/12's object; no end-loss claim is called theory; non-finite values are to be classified (L18).

**N4 (decision-changing, Round 5.1): FIXED.**
- Contract L31: "applied through the Kalman path with χ = the scheduled g (oh1.py L458–471 …); g = 0 holds the transported prior."
- Code at oh1.py (md5 e45a02ca8ce7dd9e3ea1c383ad80ead7): L459 `prior = ea + Tr if Tr is not None else ea.clone()`, L460 `nu = gp - prior`, L483 `ea.copy_(prior + chi * nu)`. With chi = 0: ea ← prior = ea + Tr (memory carried forward with the transport), no division, no NaN path; the const branch's (1 − b1)/(1 − b1^t) (L454) is not entered. With chi = the schedule, the update is ppool's own (L470 branch calls ppool_gain, then the same L483), so A differs from arm 1 only in the gain's source, as the contract says. ppool's init g = 1 at n = 0 (L308–310) confirmed in the logs: every tensor's first logged g is 1.0 at k = 2 (s5 and s6). The `sched` branch is not yet written (planned; code audit and the theory R-H1b trace cover it).
- Zero blocks recomputed from mse_s5_a1.json / mse_s6_a1.json (res[0].info.steps_log[k].gain[tensor][9], field "g" of GF_PP, oh1.py L154): s5 k 51–100 block median exactly 0 for b0.q (29/50 steps zero) and b0.k (36/50) — the contract's counts are exact; no other zero-median block at s5; none at s6.
- Low-gain example: now "b0.q, b0.k (0 at s5 k 51–100); b1.q (0.26–0.41) dropped": correct. (s5 b1.q block medians 0.288–0.46, never ≤ 0.05.)

**N5 (text): FIXED.** Contract L9 (CHANGES): lag bias |(T*+1)/2·ġ| "median 0.038 / 0.035 and p95 0.241 / 0.213 (s5 / s6)". Recomputed from the logged Tstar and gdot fields over tensor-steps: s5 median 0.0384, p95 0.2411 (n 10980); s6 median 0.0353, p95 0.2133 (n 10980). Exact. Labelled "[first order, MEMORY_GAIN Theorem 3(iv); plug-in, preliminary; indicative only, since the drift condition fails on MSE]", and the p95 caveat ("at p95 it can on a minority of tensor-steps") is stated.

**Text items: FIXED.** RUNS L19 "(CE, on the bso.py re-implementation, transport bug flagged)" (L45) — RUNS.md line 19 is bso_slurm/arm7, OH1 grid gain=const CE, flag "transport bug in gain=const arms": matches. Input jsons: mse_s5_a1.json a0bf2041cd0c170d2de88d482634c52c, mse_s6_a1.json 18d2a1a16840bfcb454a011b365f0909 — verified with md5sum.

**R-H0b: PARTLY_MEASURED (unchanged).** No arm separating level, fluctuation, scale or lag exists in the facts, RUNS.md (383–390) or the bso_OH1_v4_mse logs.
**R-H0b+: PASS.** The schedule values the contract states match the logs (above and Round 5.1).
**R-H2: PASS.** ρ̂ labelled a root-test estimate; ppool a stand-in.
**R-H11: PASS.** L39: "existing results 2 seeds, MSE preliminary; every new arm 1 seed, preliminary".
**R-H12: PASS.** Input md5s pinned and verified; new code and schedule-file md5s "at commit" / "in provenance" (L31, L37), checked by the gate.
**R-H14: PASS.** New item; L45 "stuck loop: no".
**R-S1: PASS.** **R-S2: PASS.**

New findings, text-only, for the author (no further round needed; confirm in the code audit):
1. The json path is stated as "mse_s5_a1.json steps_log `gain.<tensor>`" (L31); the field is res[0].info.steps_log[k].gain[<tensor>][9] (a list in GF_PP order, oh1.py L154, index 9 = "g"). bench/mse_gap_sched.py should read it by GF_PP's index of "g", not a hard-coded position.
2. Add to the stated deviations: in s5 k 51–100 the schedule sets b0.q and b0.k to g = 0 on all 50 steps, while arm 1's per-step g was non-zero on 21/50 (mean 0.0072) and 14/50 (mean 0.0040) steps. Small, but it is a deviation of the same kind as the two listed.
3. For context only (no change asked): at s5, b0.q and b0.k stay at block medians 0.027–0.040 for k 101–600 (s6: 0.11–0.67), so A holds these two tensors' memories nearly fixed for most of seed 5's run, as arm 1 did.

R-H0b: PARTLY_MEASURED SIGN by=knowledge_admin:km2
ROW: PASS SIGN by=knowledge_admin:km2

## Gate-format re-sign of Round 5.2 (rev 5.2, 090e6bf1), text only (knowledge_admin:km2, 2026-11-30)
Coordinator brief (COORD term 2): the Round 5.2 lines above (free-form "R-H0b: PARTLY_MEASURED SIGN by=..." / "ROW: PASS SIGN by=...") are not read by gate_check.py v5.1, which needs column-0 SIGN lines in the SIGN4 format. Same verdicts as Round 5.2; no re-audit. Contract md5 re-verified: md5sum bs_optimizer/active/inbox/2026-11-30_1445_active-admin_OH1v4-MSE-gain-gap-rev5.2.md = 090e6bf1b5dbd359a3621ebb8bed9a23.
RULES_AT: 1a605cf HEAD: 18340db FRAME_DIFF: read (5 SWARM_SETUP lines: miss routing, node-request pauses, run summaries read in full, failure-series calibration; none changes this verdict)
Decision (the active note's DECISION line, as audited): (1) whether OH1 v5's MSE leg may build on the derived pooled gain; (2) drop oh1v4mse_a1_s7 / a2_s7 and do not run oh1v4mse_a3_s5; (3) whether a design task on the gain's target under the step map (g*_W) or on O4's scale under a noisy memory is opened.
Items backing the ROW verdict (Round 5.2): R-H0b+ (N4 fix checked against oh1.py and the logged g blocks), R-H2 (ppool a stand-in, root-test estimate labelled), R-H11 (1 seed per new arm, preliminary), R-H12 (input-json md5s and the schedule generator pinned), R-H14 (no loop), R-S1, R-S2 (pass; text notes only).
QUOTE: bs_optimizer/knowledge/RUNS.md | 1 seed (5), MSE, 600 steps, preliminary, no ranking: arm 1, gain=ppool (derived gain), capset=pool
R-H0b: PARTLY_MEASURED
SIGN gate=MSEgap role=knowledge rule=R-H0b verdict=PARTLY_MEASURED by=knowledge_admin:km2 contract_md5=090e6bf1b5dbd359a3621ebb8bed9a23 items=R-H0b
ROW: PASS
SIGN gate=MSEgap role=knowledge rule=ROW verdict=PASS by=knowledge_admin:km2 contract_md5=090e6bf1b5dbd359a3621ebb8bed9a23 items=R-H0b+,R-H2,R-H11,R-H12,R-H14,R-S1,R-S2
