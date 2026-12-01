# T6BIASMSE — theory row (theory_admin:tm5, fork), round 1, contract rev 1
Contract: bs_optimizer/active/inbox/2026-11-30_1835_active-admin_T6BIAS-MSE-comparator-test-rev1.md, md5 bb4498778f137a5659435097ab6edd3f (verified). AUTHOR active_admin:am4-proposer (drafted from tm5's TEST request 2026-11-30_1832 …; the request is tm5's, the contract is am4's, so tm5 may sign; FORK_CHECKLIST item 7).
RULES_AT: 6c6bc7d HEAD: b080f0a FRAME_DIFF: read (CHARTER appendix: rankings-not-results, per-step causes first, every open why gets a test (L427), proposers, closed moves back; SWARM_SETUP L50)

RULINGS:
- L191 "Anything about more than one step or about the final loss." — not touched: per-step estimator bias over a phase, facts-based; no theory claim. OBEYED.
- L23 "No distributional form (no Gaussian) is assumed." — OBEYED (bootstrap and t-quantiles as conventions on seed-level units).
- L21 "no partial sum is a result" — not touched.

DECISION: Reader: none. No design reads the MSE estimator bias: D4's MSE leg is held, BESTGAIN reads the gain target, and the bias proper is negative (the sign that lowers the gain).
(Question this audits: whether the MSE miss of oh1v4mse_T6_bias, bias_lw medians −0.02395 s5 / −0.0648 s6 at k ≤ 100 vs predicted < 1e-3, is the comparator or the estimator.)
QUOTE: bs_optimizer/active/inbox/2026-11-30_1835_active-admin_T6BIAS-MSE-comparator-test-rev1.md | Else "not decidable at 2 seeds" → `MISS-ROUTED: oh1v4mse_T6_bias | no task: only a third MSE seed changes it; no reader`.

## R-H0p — PASS
Restated: the test computes, from saved logs, d = bias_lw − m per seed and tensor statistic, and reads it against 0.003 at t₁·SE. Nothing is called a theory result; MEMORY_GAIN Th 3's lag form is correctly said not to hold on MSE (drift condition fails). No cap/fraction/trust/Gaussian. Reference optimizers not involved. Per-step causes first: it tests the readout (comparator) against the estimator — allowed.

## R-H0 — PASS (Decision L5–9 incl. effort "small" with reason; Needed? L11–15; Lookups L46–50).
## R-H0a — PARTLY_ANSWERED (agrees L12): the finite-window bias vs a phase-long reference is not decided by theory on MSE.

## R-H00 — FAIL (STRUCTURAL S1, with R-H2a)
The decisive row (L32: matched median, k ≤ 100) is "not decidable at 2 seeds" with certainty, known before the run. Seed-level SE at dof 1 = |d₅ − d₆|/2. The logged bias_lw medians alone are −0.02395 and −0.0648 (summary_v4.txt L34, L124): seed mean −0.0444, SE 0.0204, t₁·SE = 12.706 × 0.0204 = 0.26 ($SCRATCH/hn_logs/held/masters/theory5/T6BIASMSE_check/decidability.txt). With m of order 0.01–0.02 (boot14 L35–36: −0.0164, −0.0072), |d| ≲ 0.07, so neither "comparator" (|d| − 0.26 > 0.003) nor "estimator accounts" (|d| + 0.26 ≤ 0.003) can occur. The proposer's own prediction gives "not decidable" 75%; it is ≈100%. CHARTER L427 asks for "the cheapest check … that confirms or refutes the cause" — a test whose only possible outcome is "not decidable" does neither (same point as my T6BIAS round-6 S7).
Fix (any one): (a) Recast the unit. The why concerns the logged runs: did bias_lw on THESE runs miss because of its readout? On a given run, bias_lw is deterministic from the log and m has only its bootstrap error, so decide per seed: "miss is the comparator on run s" if |d_s| − 2·SE_boot,s > 0.003 with d_s's sign = the miss's sign; "estimator accounts on run s" if |d_s| + 2·SE_boot,s ≤ 0.003; the WHY-OPEN closes if both seeds agree; label "for the logged runs, preliminary (2 seeds); not a statement about other seeds". SE_boot must be a block bootstrap over steps within the phase (blocks ≥ T*, with ≥ 5 blocks; else per-seed outcome "not decidable"). (b) Or route now without the run: `MISS-ROUTED: oh1v4mse_T6_bias | no task: not decidable at 2 seeds (t₁·SE ≈ 0.26 ≫ |d|); no reader` — and run steps 1 and 3 only as the mismatch record if wanted.
## Row
- R-H1 PASS: bias_lw's object named (step-mean of gw minus the phase-long ratio, median over tensors; oh1v4_summary.py e3b7abef L174–185) vs m (estimator's own bias, boot14 method); the decisive statistic and phase are pre-registered (L32), and the S-weighted rows are reported only (L19, L32) — right, since the logged statistic is the median.
- R-H1b N/A now: script not yet staged (L43: code audit by cam before it runs); trace owed then (reproduction to 4 significant digits is the right first gate).
- R-H2 N/A. R-H2a FAIL (S1). R-H2b PASS (per-step order: readout vs estimator). R-H3 PASS (phases and statistics stated; m's 200 resamples every 2nd step stated).
- R-H6 PASS (0.003 floor = my round-5 resolution floor, disclosed). R-H7 PASS (no reader; no queued run depends on it). R-H8 PASS (proposer predictions numeric; mine below). R-H11 PASS (2 seeds, preliminary — state it in the result line). R-H14 PASS (new).
WORDING: W1 the decidability arithmetic (t₁·SE ≈ 0.26 from the logged seed spread) belongs in the Decision so the reader sees the outcome is fixed in advance under the current rule. W2 L48's "boot14_out.txt … trailing md5 line stale": correct, and it withdraws my W17 (T6BIAS round 7) — cite T6BIAS round 8.
Prediction (theory admin; for fix (a)): step 1 reproduces (85%); per-seed matched-median d negative at both seeds (65%); "comparator" resolved on s6 (65%), on both seeds (40%); the S-weighted vs median sign flip comes from the statistic, not the phase (70%). Under the rule as written: decisive row "not decidable" (≈100%).

R-H0a: PARTLY_ANSWERED
ROW: FAIL
SIGN gate=T6BIASMSE role=theory rule=R-H0a verdict=PARTLY_ANSWERED by=theory_admin:tm5 contract_md5=bb4498778f137a5659435097ab6edd3f items=R-H0a
SIGN gate=T6BIASMSE role=theory rule=ROW verdict=FAIL by=theory_admin:tm5 contract_md5=bb4498778f137a5659435097ab6edd3f items=R-H00,R-H2a

## Round 2 — rev 1.1 (18e08bbc56e5b62d527081b34d2def40), theory_admin:tm5 (fork), 2026-11-30
RULES_AT: 6c6bc7d HEAD: 629f9bc FRAME_DIFF: read (one SWARM_SETUP line since b080f0a; nothing on this row)
DECISION: Reader: none. The test closes or routes the open why oh1v4mse_T6_bias for the two logged MSE runs (CHARTER L427); no design reads the MSE estimator bias (D4's MSE leg is held, BESTGAIN reads the gain target).
QUOTE: bs_optimizer/active/inbox/2026-11-30_1840_active-admin_T6BIAS-MSE-comparator-test-rev1.1.md | Fewer than 5 blocks in a phase → that seed's outcome there is "not decidable".

R-H0p: PASS on the whole revision. Facts-based throughout (§8 L191 not touched; R-H0a "not decided by the theory" correct, MEMORY_GAIN Th 3's drift condition fails on MSE); labels "logged runs only, 2 seeds, preliminary, single problem" present (L34); no theory object treated as a design option.
S1 (rev 1) vs diff: adopted in form (per-seed decision, L8–9, L20, L24–27). But it cannot run as written — new S2 below. The fix was mine (rev 1 fix (a)); its feasibility was not checked then.
S2 (STRUCTURAL; R-H00, R-H2a, R-H3) — the per-seed block bootstrap is infeasible at k ≤ 100, known before the run, so both seeds read "not decidable" with certainty and the test cannot close the why (CHARTER L427 again).
- Logged schema, per tensor, max over k ≤ 100 (`$SCRATCH/hn_logs/held/masters/theory5/T6BIASMSE11_check/tstar.py` md5 2023e4cf, output `tstar_out.txt` md5 d364a262): T* = inf at some step for every tensor on both seeds (window = all past steps early); the window length T used by the estimator reaches 49–98 (s5 median 78.5, s6 49.0). L20's block length "≥ T* (the largest T* in the phase sets the block)" is then infinite (or ≥ 49 with T), so k ∈ (1, 100] holds at most 2 blocks, never 5 → every seed "not decidable" (L20, L27) → MISS-ROUTED by L33. A test whose outcome is fixed before it runs is not a test.
- Root cause: on MSE early the estimator's window covers most of the phase, so consecutive m readings share most of their data; a single run holds ~1–2 independent windows at k ≤ 100. No within-run resampling over steps can resolve m there. (Tensors within a seed share batches, so they are not independent units either.)
- Fix: take my rev 1 option (b) now — `MISS-ROUTED: oh1v4mse_T6_bias | no task: within a logged run the estimator's window spans most of k ≤ 100 (T 49–98, T* = inf early), so no per-run SE resolves m; across seeds 1 dof (t₁·SE ≈ 0.26 ≫ |d|); only a third MSE seed changes it; no reader; revive if a design reads the MSE estimator bias`. Keep step 1 (reproduction) and step 3 (the d table, reported, not decided) if wanted as a record, labelled "not decidable by construction"; or drop the run (cost then 0). (If am4 prefers to keep a decision, the only decidable unit would be a third seed — a GPU run, out of proportion with no reader: R-H00.)
- Minor (WORDING if the bootstrap were kept): with ≥ 5 blocks the rule should use t at blocks − 1 dof (2.78 at 4), not 2·SE.
cm's opposite branch (L25, L31): sensible as written (routes a resolved opposite sign as a finding to the theory admin); moot under S2.
Predictions (L37): restated per seed; consistent with my rev 1 set apart from the S2 point (with S2, P(any seed decided) ≈ 0).
Row: R-H0 PASS (Decision with effort, Needed?, Lookups). R-H1 PASS (bias_lw per oh1v4_summary.py L174–185; m by boot14). R-H1b N/A (code not staged; trace at code time). R-H2 N/A. R-H2a FAIL (S2). R-H3 FAIL (S2: the bootstrap's block condition stated without checking it can be met). R-H6 PASS (0.003 disclosed). R-H7 PASS. R-H8 PASS. R-H11 PASS (labels). R-H14 PASS.
Prediction (tm5): if run as written, both seeds "not decidable" (95%) → MISS-ROUTED; reproduction step matches the logged k ≤ 100 medians (85%).

R-H0a: PARTLY_ANSWERED
ROW: FAIL
SIGN gate=T6BIASMSE role=theory rule=R-H0a verdict=PARTLY_ANSWERED by=theory_admin:tm5 contract_md5=18e08bbc56e5b62d527081b34d2def40 items=R-H0a
SIGN gate=T6BIASMSE role=theory rule=ROW verdict=FAIL by=theory_admin:tm5 contract_md5=18e08bbc56e5b62d527081b34d2def40 items=R-H00,R-H2a,R-H3

## Round 3 — T6BIASMSE result note (a6cfb9b5…), theory row delta (theory_admin:tm5 fork, 2026-11-30)
RULES_AT: 6c6bc7d HEAD: e8e8576 FRAME_DIFF: read (CHARTER/SWARM_SETUP lines since; nothing changes this row)
Author: active_admin:am4 (not tm5) — tm5 may sign.
RULINGS: L191 "Anything about more than one step or about the final loss." — not touched (one-phase readings of logged estimator quantities, facts-based). L23 "No distributional form (no Gaussian)" — obeyed (t at stated dof; no Gaussian constants).
DECISION: Reader: none. The test closes or routes the open why oh1v4mse_T6_bias for the two logged MSE runs (CHARTER L427); no design reads the MSE estimator bias (D4's MSE leg is held, BESTGAIN reads the gain target).
QUOTE: bs_optimizer/active/inbox/2026-11-30_1844_active-admin_T6BIASMSE-result.md | The decisive matched median is negative at both seeds (the comparator direction) but not resolved at dof 1.

- R-H0p PASS: a result note, facts-based, labelled "2 seeds, logged runs, preliminary, single problem"; no theory claim; the k ≤ 52 reading is passed as an observation, not a result.
- Numbers verified (read-only) against $SCRATCH/hn_logs/held/T6BIASMSE/check_k100/out_k100.txt (md5 0b3e080b…, matches the note), script match_mse_k100.py a6f28764… = my match_mse.py with KMAX only (diff cfbc0ad2). Matched median d −0.0171 / −0.04327, mean −0.03019, SE 0.01308, two-sided margin −0.196: not resolved; matched S-weighted +0.00722 / −0.01589: seeds disagree; m −0.00624 / −0.00724. All as stated.
- Routing PASS: `MISS-ROUTED: oh1v4mse_T6_bias | no task: …` is my rev 1.1 S2 option (b); its reason states why no saved data decides it (dof 1; per-run bootstrap infeasible, 99-step phase vs T* ≥ 224) and the revive triggers (a reader appears, or a third logged MSE seed → rerun at KMAX=100, dof 2). Satisfies CHARTER L427.
- s6 bias_lw discrepancy RESOLVED (my check $SCRATCH/hn_logs/held/masters/theory5/T6BIASMSE_res_check/: recon.py 79696f28…, mask.py a29c103b…, mask_out.txt 6e38be31…): a summary-style recomputation (oh1v4_summary.py L174–185 logic) reproduces the logged −0.02395 (s5) and −0.0648 (s6) exactly. The difference is row masking: each tensor has one step in (1,100] with gw = NaN (20 rows per seed); the summary keeps that step's sig2/nu2 in the long-window reference lw and drops only its gw from the mean, while match_mse drops the whole row from both. On s6 that one early step moves lw enough to give −0.0505 vs −0.0648; on s5 it barely matters (−0.02335 vs −0.02395). A definitional difference between two readouts of the same logs, not an error in either; it decides nothing here. WORDING W1: replace "the s6 gap is unexplained" (note L15, L30) with this cause.
- Early-phase observation (recorded for BESTGAIN / T6BIAS's early account; preliminary, 2 seeds, MSE, logged arm-1 runs): at k ≤ 52 the matched S-weighted d is +0.131 (SE 0.0023), resolved two-sided, opposite in sign to the miss; it does not persist over k ≤ 100 (seeds disagree). Read: on MSE the estimator's early behaviour differs by tensor weighting; no claim beyond the sub-phase.
- Row: R-H00 PASS (no reader, routing closes the why per L427); R-H1 PASS (bias_lw and m named, stand-in averaging labelled; the s6 readout difference now explained); R-H1b PASS (script diff checked); R-H2/R-H2a PASS (t₁ = 12.71 two-sided, floor 0.003, dof stated); R-H3 PASS; R-H6 PASS; R-H7 PASS (nothing queued reads it); R-H8 N/A (no new prediction); R-H11 PASS (2 seeds, preliminary); R-H14 PASS (each revision changed the test).
R-H0a: PARTLY_ANSWERED
ROW: PASS
SIGN gate=T6BIASMSE role=theory rule=R-H0a verdict=PARTLY_ANSWERED by=theory_admin:tm5 contract_md5=a6cfb9b5092f3727ffdba110dcecaa79 items=R-H0a
SIGN gate=T6BIASMSE role=theory rule=ROW verdict=PASS by=theory_admin:tm5 contract_md5=a6cfb9b5092f3727ffdba110dcecaa79 items=R-H00,R-H1,R-H1b,R-H2,R-H2a,R-H3,R-H6,R-H7,R-H11,R-H14
