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
