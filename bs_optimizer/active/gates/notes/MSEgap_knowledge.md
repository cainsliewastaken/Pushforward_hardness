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
