# BGKSTEP — knowledge note

## Rev 2, knowledge row (knowledge dispatcher fork, job 20261213-232335_BGKSTEP_audit_0fbc)
HEAD: afd90ff
CONTRACT: bs_optimizer/active/inbox/2026-12-01_1320_active-admin-am4_BGKSTEP-rev2.md md5 625a40c1f654fcacd4c25d5a29de418f
DECISION: is "the one-step best gain loses over several steps" (owner answer section 4(a); knowledge R14) a per-step artifact (sign handling of prior and reading, the gain range, the gain's estimator, the readout, or code), so that one-step targets stay valid for the memory design, or a path effect that needs a multi-step target from theory? Decided separately for MSE and for CE.

RULINGS: (the two the knowledge items touch)
- BEST_STEP.md L9: "The only cap is the edge of R." Obeyed: cap-set steps are labelled "cap-set (at 0.999 ρ̂₃₂)", never "inside R".
- BEST_STEP.md L191: "Anything about more than one step or about the final loss." Obeyed: the trajectories are read as facts; no theory claim is made about them.

## R-H0b (first): PARTLY_MEASURED
Searched knowledge/INDEX.md and knowledge/ASSETS.md whole; opened DF1, DF2, DF24, DF26, DF33, DF35, DF36, DF39, DF42; grepped knowledge/RUNS.md and knowledge/facts for bgprior, bgkstep, free-sign, greedy, same-sign; read BGPRIOR rev 5; checked that no bso_BGKSTEP or bso_BGPRIOR run folder exists.

Not measured: any trajectory from θ_0 under a greedy or free-sign rule; readings at the A3 states; readouts at the A1 and A2 states at t = 10…50 and 70…90, and at MSE t = 60. The task stands.

Measured, and the contract says it is not:
- DF1 (run bestgain_grid_ce): J̄(ĝ), J̄(0.1), J̄(1) and J̄(ĝ) − J̄(0.1) with E12 (b) SE at OH1 v4 CE arm-1 states k = 60 and 100 (also 300), on F 2048 seed 31021 with batches 41000–41007, at the design's scale and cap. OH1 v4 arm 1 is this contract's A2, so these are A2's own states at t = 60 and 100 and the same contrasts, batches and F as bgkstep_ce_read.
- DF2 (run bestgain_grid_mse): the same at the MSE arm-1 state k = 100 (A2 at t = 100; 8 batches, against 4 here), J̄(ĝ) − J̄(0.1) = −0.6583 (SE 0.0648).
- The saved states exist: `$SCRATCH/hn_logs/bso_BESTGAIN/states_ce/a1/state_k{60,100}.pt`, `states_ce/a2/state_k{60,100}.pt` (arm 2 = this contract's A1) and `states_mse/state_k100.pt` (ASSETS, state-file table).
The contract's Needed? block L178 says no within-state reading at the arms' own states between t = 10 and 100 exists other than msegap_B's, and L172 says the grids are cited and not re-measured. Its own why question (L7–L8) quotes three of those readings (and two at k = 300).

Planned, and not listed: BGPRIOR (rev 5, not yet run) makes products this contract also makes.
- bgprior_grid_ce_a2: J̄(g) at OH1 v4 CE arm 2 states k = 60, 100 (A1's states at t = 60, 100).
- bgprior_align and bgprior_align_mse: α on F, the same-sign and free-sign fits and the 0.1 contrasts at CE arm-1 and arm-2 states k = 60, 100 and the MSE arm-1 state k = 100.
- bgprior_replay_mse_a2 (conditional): replays OH1 v4 MSE arm 2 to k = 100 and saves the state, which is bgkstep_mse_a12's arm A1 (BGPRIOR rev 5 L95).
L3 and L203 name BGPRIOR as parallel and earlier work, but the R-H0b answer names none of these products, which run shares them, or what BGKSTEP's copy adds.

The fix is small and changes no arm: cite DF1, DF2 and the saved states; say at which (arm, t, contrast) the reading already exists or is planned by BGPRIOR; reuse it or state what differs (4 MSE batches against 8, TF32, one shared code path for the count over 10 readouts); and use the existing grid numbers as a check of bgk_read.py where state, batches and F coincide.

## Row
- R-H0b+ PASS: no quantity the design estimates contradicts a measured value in knowledge/. The replay and SCALE CHECK guard the logged values.
- R-H2 PASS: ρ̂ is a labelled estimate; no step is read as inside R.
- R-H11 PASS: seed 5, labelled preliminary, with what one seed supports stated (L150–L162).
- R-H12 PASS, wording: the reused numbers cite line ranges and file paths, not fact ids or run commits. Cite DF1, DF2, DF24, DF26, DF39, DF42 and DF35.
- R-H14 PASS: no directory move; rev 2 is a new content version.
- R-H15 PASS: SUMMARY's R14 bullet already records the several-step part as COVERED: BGKSTEP.
- R-S1 PASS.
- R-S2 FAIL: the absence claim at L178 is wrong (above); it is part of the R-H0b finding.
- Numbers checked against facts: the BESTGAIN contrasts (DF1, DF2), +7.36 / +6.69 (DF39), the gap opening at steps 50–80 (DF35), 11.6658 against 11.3533 (DF26), msegap_B −1.06 and −1.80 (DF24). All agree.
- Knowledge-side upkeep, not a contract finding: the ASSETS planned rows for BGKSTEP still name rev 1 and rev 1's folder names (ce_run, mse_a12); rev 2 writes `<root>/<label>/`.

QUOTE: bs_optimizer/active/inbox/2026-12-01_1320_active-admin-am4_BGKSTEP-rev2.md | any within-state reading at the arms' own states between t = 10 and 100, other than msegap_B's k=60 and 100
QUOTE: bs_optimizer/knowledge/facts/DF1.md | States: OH1 v4 CE arm 1 (gain = ppool) at k = 60, 100, 300, replayed exactly (DF3).
QUOTE: bs_optimizer/active/inbox/2026-12-01_1415_active-admin-am4_BGPRIOR-rev5.md | replays OH1 v4 MSE arm 2 (mse_s5_a2.json d9fc47f0), seed 5, K 600, stop and save at 100
R-H0b: PARTLY_MEASURED
ROW: FAIL

## Rev 3, knowledge row (knowledge dispatcher fork, job 20261214-003340_BGKSTEP_audit_2775)
HEAD: f0220de
CONTRACT: bs_optimizer/active/inbox/2026-12-01_1320_active-admin-am4_BGKSTEP-rev2.md md5 9755552db1c69cc1094e5f73c7f4039a
DECISION: is "the one-step best gain loses over several steps" (owner answer section 4(a); knowledge R14) a per-step artifact (sign handling of prior and reading, the gain range, the gain's estimator, the readout, or code), so that one-step targets stay valid for the memory design, or a path effect that needs a multi-step target from theory? Decided separately for MSE and for CE.

RULINGS: (the two the knowledge items touch)
- BEST_STEP.md L9: "The only cap is the edge of R." Obeyed: cap-set steps are labelled "cap-set", never "inside R".
- BEST_STEP.md L191: "Anything about more than one step or about the final loss." Obeyed: the trajectories are read as fact-based measurements.

### R-H0b (first): PARTLY_MEASURED
The rev 2 finding is answered. L175 now cites DF1, DF2, their saved states and grids; L179 names the shared points and why they are read again; L184 limits the absence claim to what DF1, DF2 and msegap_B do not hold; L227-L231 add a readout check against them.
Checked for rev 3: INDEX and ASSETS changes since rev 2's audit (DF55, DF56, edits to DF1, DF2, DF13): none measures or holds a product of this task. No bso_BGKSTEP or bso_BGPRIOR run folder exists.
Readout check inputs checked on disk: grid_ce/grid_k60.json, grid_k100.json and grid_mse/grid_k100.json hold i.info[g].J (batch mean), .es and .r32 (8 per-batch values) for g = 0.100000, ghat and 1.000000; no per-batch J. So L230-L231 can be run as written. The states of L228 are in ASSETS' state-file table.
Not measured: any trajectory under a greedy or free-sign rule, any reading at A3's states, any fitted free-sign or same-sign step, alpha on F.

### Row
- R-H0b PASS.
- R-H0b+ PASS: no quantity the design estimates contradicts a measured value in knowledge/.
- R-H2 PASS: cap estimates are labelled; no step is read as inside R.
- R-H11 PASS: seed 5, preliminary, with what one seed supports (L153-L165).
- R-H12 PASS: reused numbers are tied to DF1, DF2, DF24, DF26, DF35, DF39, DF42 (L174-L177, L210).
- R-H14 PASS: no directory move; rev 3 is a new content version.
- R-H15 PASS: SUMMARY's R14 bullet keeps the several-step part COVERED: BGKSTEP.
- R-S1 PASS. R-S2 PASS.
- Numbers checked against facts: the grid contrasts of L7-L8 (DF1, DF2), DF35's gap and early band, the CE seed differences of L160, DF24's -1.06 and -1.80, DF26's 11.6658 and 11.3533. All agree.

### Wording, not blocking
- L186: BGPRIOR rev 5 also plans a CE grid at arm 2's states and, conditionally, a replay of MSE arm 2 to k = 100 with its saved state (rev 5 L95), which is this contract's A1 state at t = 100. Name them, so that whichever runs second reuses the state.
- L228: arm 2's saved states at k = 60, 100 (states_ce/a2, ASSETS) are A1's own states at t = 60, 100 and could check A1's theta and prior the same way.
- L268: "never login05" (CHARTER L432) is no longer the node rule; the charter now excludes no node by name.
Knowledge-side upkeep, not a contract finding: the ASSETS planned rows for BGKSTEP still name rev 1 and its folder names.

QUOTE: bs_optimizer/active/inbox/2026-12-01_1320_active-admin-am4_BGKSTEP-rev2.md | They are read again so that all 10 readouts of a count come from one code path
QUOTE: bs_optimizer/knowledge/facts/DF1.md | States: OH1 v4 CE arm 1 (gain = ppool) at k = 60, 100, 300, replayed exactly (DF3).
R-H0b: PARTLY_MEASURED
ROW: PASS

## Rev 4, knowledge row (knowledge dispatcher fork, job 20261214-012351_BGKSTEP_audit_c44d)
HEAD: 6b9dfda
CONTRACT: bs_optimizer/active/inbox/2026-12-01_1320_active-admin-am4_BGKSTEP-rev2.md md5 8976d3887f86b2215f1ed28365424f72
DECISION: is "the one-step best gain loses over several steps" (owner answer section 4(a); knowledge R14) a per-step artifact (sign handling of prior and reading, the gain range, the gain's estimator, the readout, or code), so that one-step targets stay valid for the memory design, or a path effect that needs a multi-step target from theory? Decided separately for MSE and for CE.

RULINGS: (the two the knowledge items touch)
- BEST_STEP.md L9: "The only cap is the edge of R." Obeyed: cap-set steps are labelled "cap-set", never "inside R".
- BEST_STEP.md L191: "Anything about more than one step or about the final loss." Obeyed: the trajectories are read as fact-based measurements.

### R-H0b (first): PARTLY_MEASURED
Diff against rev 3 (9755552d, 136ccee): outcome row 1 loses its uphill-α clause, new row 5 "carried prior" reads it, two more printed keys, W9/W10. No arm, run, product or cost changes.
Checked on the whole contract against what knowledge/ gained since rev 3's audit (f0220de): DF57-DF62, KG2's reading rule and the cover lines in DF24, DF26, DF39, DF42. None measures or holds a product of this task. DF60 and DF61 are 100-step T6 runs of OH1 v4 arms 1-3 with K = 100 steps; this contract's arms run the 600-step schedule stopped at 100 (L77), so they are not its trajectories. No bso_BGKSTEP or bso_BGPRIOR run folder exists.

### Row
- R-H0b PASS.
- R-H0b+ PASS: no quantity the design estimates contradicts a measured value in knowledge/.
- R-H2 PASS; R-H11 PASS (seed 5, preliminary); R-H12 PASS (reused numbers tied to DF facts); R-H14 PASS (no directory move; new content version).
- R-H15 PASS: SUMMARY's R14 bullet keeps the several-step part COVERED: BGKSTEP.
- R-S1 PASS. R-S2 PASS.

### Wording, not blocking
- Row 5 and condition (iv) on CE: DF1 already has the carried prior pointing uphill, resolved, at two of this contract's CE window states of A2 (t = 60, 100). DF1's reading is the sign of the per-batch scale on the prior direction (8 batches), not this contract's α on F with a per-sequence SE, so it does not decide the count. If α on F agrees, (iv) fails at CE (no CE path reading) and the CE row is row 5 unless rows 1-4 hold first. Say so next to the CE modal row (L128), citing DF1.
- L189, L230, L271 as in rev 3's wording items (BGPRIOR's arm-2 products; arm 2's saved states as an A1 check; "never login05" is no longer the node rule).
Knowledge-side upkeep, not a contract finding: the ASSETS planned rows for BGKSTEP still name rev 1 and its folder names.

QUOTE: bs_optimizer/active/inbox/2026-12-01_1320_active-admin-am4_BGKSTEP-rev2.md | at more than 1 window readout at A2's or A3's states, and rows 2–4 do not hold.
QUOTE: bs_optimizer/knowledge/facts/DF1.md | resolved negative (prior points uphill on fresh data) at k = 60 and 100 only
R-H0b: PARTLY_MEASURED
ROW: PASS

## Rev 5, knowledge row (knowledge dispatcher fork, job 20261214-020303_BGKSTEP_audit_82f0)
HEAD: 23f3a64
CONTRACT: bs_optimizer/active/inbox/2026-12-01_1320_active-admin-am4_BGKSTEP-rev2.md md5 55ef2ec739538258f8c085840047cfff
DECISION: is "the one-step best gain loses over several steps" (owner answer section 4(a); knowledge R14) a per-step artifact (sign handling of prior and reading, the gain range, the gain's estimator, the readout, or code), so that one-step targets stay valid for the memory design, or a path effect that needs a multi-step target from theory? Decided separately for MSE and for CE.

RULINGS: (the two the knowledge items touch)
- BEST_STEP.md L9: "The only cap is the edge of R." Obeyed: cap-set steps are labelled "cap-set", never "inside R".
- BEST_STEP.md L191: "Anything about more than one step or about the final loss." Obeyed: the trajectories are read as fact-based measurements.

### R-H0b (first): PARTLY_MEASURED
Diff against rev 4 (8976d388, d2368fa): condition (iv) drops the selection-gap clause, outcome row 1 reads only a replay or check failure, the selection-to-F gap becomes a readout. No arm, run, reading, product or cost changes.
Checked on the whole contract against what knowledge/ gained since rev 4's audit (6b9dfda): DF63 (D4 one-step at published SOAP's states k = 150-550) and the FL1 note on SOAP's logged flop count. DF63 holds no OH1 trajectory, state or readout of this task, and the contract uses no published-SOAP flop total. No bso_BGKSTEP or bso_BGPRIOR run folder exists. No knowledge/ fact measures a selection-to-F gap at a greedy gain.

### Row
- R-H0b PASS.
- R-H0b+ PASS: no quantity the design estimates contradicts a measured value in knowledge/.
- R-H2 PASS; R-H11 PASS (seed 5, preliminary); R-H12 PASS (reused numbers tied to DF facts); R-H14 PASS (no directory move; new content version).
- R-H15 PASS: SUMMARY's R14 bullet keeps the several-step part COVERED: BGKSTEP.
- R-S1 PASS. R-S2 PASS.

### Wording, not blocking (rev 4's items, still open)
- Say next to the CE modal row (L128) that DF1 already has the carried prior pointing uphill, resolved, at two of A2's CE window states (t = 60, 100); its reading is the per-batch scale sign, not this contract's alpha on F, so it does not decide condition (iv) or row 5.
- L186-L189: name BGPRIOR's arm-2 CE grid and its conditional MSE arm-2 replay to k = 100 (A1's state at t = 100), so that whichever runs second reuses them.
- L228: arm 2's saved states at k = 60, 100 (states_ce/a2, ASSETS) could check A1's theta and prior the same way.
- L271: "never login05" is no longer the node rule.
Knowledge-side upkeep, not a contract finding: the ASSETS planned rows for BGKSTEP still name rev 1 and its folder names.

QUOTE: bs_optimizer/active/inbox/2026-12-01_1320_active-admin-am4_BGKSTEP-rev2.md | The selection-to-F gap is a readout that decides nothing
QUOTE: bs_optimizer/knowledge/facts/DF1.md | resolved negative (prior points uphill on fresh data) at k = 60 and 100 only
R-H0b: PARTLY_MEASURED
ROW: PASS

## Rev 6, knowledge row (knowledge dispatcher fork, job 20261214-033201_BGKSTEP_audit_9d17)
HEAD: e0004d2
CONTRACT: bs_optimizer/active/inbox/2026-12-01_1320_active-admin-am4_BGKSTEP-rev2.md md5 39000479615a09dc4cf25068d97f3655
DECISION: is "the one-step best gain loses over several steps" (owner answer section 4(a); knowledge R14) a per-step artifact (sign handling of prior and reading, the gain range, the gain's estimator, the readout, or code), so that one-step targets stay valid for the memory design, or a path effect that needs a multi-step target from theory? Decided separately for MSE and for CE.

RULINGS: (the two the knowledge items touch)
- BEST_STEP.md L9: "The only cap is the edge of R." Obeyed: cap-set steps are labelled "cap-set", never "inside R".
- BEST_STEP.md L191: "Anything about more than one step or about the final loss." Obeyed: the trajectories are read as fact-based measurements.

### R-H0b (first): PARTLY_MEASURED
Diff against rev 5 (55ef2ec7, bd71415): run cost only (two label times, A3 split into a3a and a3b, totals, plan, smoke list, dependencies, owner's yes). No arm, set, reading, condition or prediction changes. a3b re-runs a3a's steps 1-50 to resume; it makes no second copy of a product (states t = 10..50 from a3a, 60..100 from a3b).
Checked on the whole contract against what knowledge/ gained since rev 5's audit (23f3a64): DF64-DF70 and their ASSETS rows. None holds a trajectory, saved state or gain contrast of this task (DF69 reads order-1 and order-2 line scales on u_c and u1 at MSEgap_B states; D4, E9R, Tb and q1.r1 facts are other states or optimizers). No bso_BGKSTEP run folder exists. BGPRIOR has CPU smokes only (bso_BGPRIOR_smoke: cut sizes, not gated), so none of its planned products is made.

### Row
- R-H0b PASS.
- R-H0b+ PASS: no quantity the design estimates contradicts a measured value in knowledge/. The new step times agree with the code review's figures (records/pipeline/BGKSTEP/review_1a6e3f43.json: a12 29 min, ce_run 19-21, A3 64 in one label).
- R-H2 PASS; R-H11 PASS (seed 5, preliminary); R-H12 PASS (reused numbers tied to DF facts; the new minutes cite the review in the status line and are marked as estimates to be replaced by printed wall times); R-H14 PASS (no directory move; new content version).
- R-H15 PASS: SUMMARY's R14 bullet keeps the several-step part COVERED: BGKSTEP.
- R-S1 PASS. R-S2 PASS.
- Sums checked: the eight unconditional labels give 229 min, 244 with mse_a4.

### Wording, not blocking
- Earlier items still open: DF1's uphill carried prior next to the CE modal row; BGPRIOR's arm-2 CE grid and conditional MSE arm-2 replay as shared products; arm 2's saved states as an A1 check; L279 "never login05" is no longer the node rule.
- BGPRIOR's CPU smoke log (node/bgprior_align_smoke.log) prints an alpha at CE arm-1 k = 60 on 64 F sequences: a smoke line, not a measurement, and it decides nothing here.
Knowledge-side upkeep, not a contract finding: the ASSETS planned rows for BGKSTEP still name rev 1 and its folder names (and now one mse_a3 label).

QUOTE: bs_optimizer/active/inbox/2026-12-01_1320_active-admin-am4_BGKSTEP-rev2.md | Arms, sets, readings, conditions, outcome table and PREDICT ranges are unchanged.
QUOTE: bs_optimizer/knowledge/facts/DF1.md | resolved negative (prior points uphill on fresh data) at k = 60 and 100 only
R-H0b: PARTLY_MEASURED
ROW: PASS

## bgkstep_smoke (job 20261214-052521_BGKSTEP_fact_b3c5)
NOT-A-RESULT: bgkstep_smoke | cut-size CPU smoke of code paths (3 steps, F 256, 2 batches): nine STEP lines exit 0 and BGKSTEP OK, no number read, no reusable product ($SCRATCH/hn_logs/node/bgkstep_smoke.log L495-L496, md5 59654960)

## bgkstep_ce_run (job 20261214-093239_BGKSTEP_fact_55cc)
NOT-A-RESULT: bgkstep_ce_run | check_repro did not print REPRO OK before the run (done.txt L304 exit=REPRO_FAIL, login13), so no arm ran and no product was made; the planned ASSETS row stays planned ($SCRATCH/hn_logs/node/bgkstep_ce_run.log L1, md5 b7199501; bgkstep_ce_run_repro.log L1, md5 e23307ef)

## Rev 7, knowledge row (knowledge dispatcher fork, job 20261214-121918_BGKSTEP_audit_e751)
HEAD: 50895f22
CONTRACT: bs_optimizer/active/inbox/2026-12-01_1320_active-admin-am4_BGKSTEP-rev2.md md5 ff025e24dbe168dbc6b760527c52aafa
DECISION: is "the one-step best gain loses over several steps" (owner answer section 4(a); knowledge R14) a per-step artifact (sign handling of prior and reading, the gain range, the gain's estimator, the readout, or code), so that one-step targets stay valid for the memory design, or a path effect that needs a multi-step target from theory? Decided separately for MSE and for CE.

RULINGS: (the two the knowledge items touch)
- BEST_STEP.md L9: "The only cap is the edge of R." Obeyed: cap-set steps are labelled "cap-set", never "inside R".
- BEST_STEP.md L191: "Anything about more than one step or about the final loss." Obeyed: the trajectories are read as fact-based measurements.

### R-H0b (first): PARTLY_MEASURED
Rev 7's own change (relabel after the REPRO_FAIL stop) is right: the cited check_repro logs, the two later REPRO OK 1.3642 and the absent bgkstep_ce_run folder are as stated.
On the whole contract, the Needed? block is now false against facts made after rev 6's audit (DF79, DF82, DF97, DF105, DF88).

1. BGPRIOR has run. The contract says of its products "none is measured yet" (L195) and lists as not measured "α on F" and any free-sign or same-sign fitted step (L192).
- DF82 (bgprior_align): α on F with per-sequence SE, the free, same-sign and family fits, and g = 0.1 / 0.5 / 1, at CE arm 1 (= A2) k = 60, 100 and arm 2 (= A1) k = 60, 100, on F seed 31021 (2048) and batches 41000–41007, through the same bench/signfit.py that bgk_read.py imports.
- DF97 (bgprior_align_mse): the same at the MSE arm-1 state k = 100 (A2 at t = 100; 8 batches, this contract reads 4 of them).
- DF79: the gain grid at CE arm 2's states k = 60, 100 (A1 at t = 60, 100).
- DF105 and ASSETS: saved states at those points; bgprior_replay_mse_a2 (done.txt L310, exit 0) saved the MSE arm-2 state folder (A1 at t = 100).
So A1's and A2's readouts at CE t = 60, 100 and A2's at MSE t = 100 are known. They are to be cited, marked known, and used in the readout check, or what differs stated.

2. DF82 already decides part of the CE outcome. At A2's states α on F is −0.556515 (SE 0.0638) at k = 60 and −1.20842 (SE 0.052) at k = 100: both "resolved < 0" under cause 4(c)'s rule. Condition (iv) allows that at ≤ 1 window readout, so (iv) fails on CE whatever the remaining labels print: no CE path reading; CE can only be one of rows 1–5 (row 5 if rows 2–4 do not hold), never indeterminate. The contract's CE modal row "per-step" (L134) and its seed-6 trigger on an indeterminate CE outcome must say so. This holds if bgkstep_ce_run2's A2 replays the logged run, as DF105's replay of the same run did.
On MSE nothing is decided: DF97's A2 prior at k = 100 is downhill. DF88 (bgkstep_mse_a12) already gives A2's half of condition (v) on MSE (growth t = 50 to 100: 21.8194, SE 0.1044).

Minimal fix, no arm changed: cite DF79, DF82, DF97, DF105 and DF88 in R-H0b and Lookups; delete L195's "none is measured yet" and correct L190–L193; state that the CE per-step-against-path question is answered by DF82 (condition (iv)) and that the CE labels now ask which per-step row; theory marks the CE modal-row prediction as known in advance. Whether the CE labels are still worth their minutes is the active role's R-H00 call: rows 2–4 against row 5 name different next items.

### Row
- R-H0b FAIL (items 1 and 2).
- R-H0b+ PASS: no quantity the design estimates contradicts a measured value in knowledge/.
- R-H2 PASS; R-H11 PASS (seed 5, preliminary); R-H12 PASS (the stop section's log claims checked); R-H14 PASS (no directory move; new content version).
- R-H15 PASS: SUMMARY's R14 bullet keeps the several-step part COVERED: BGKSTEP.
- R-S1 PASS.
- R-S2 FAIL: the absence claims at L190–L195 are wrong (part of the R-H0b finding).
Knowledge-side upkeep, not a contract finding: the ASSETS planned rows for BGKSTEP still name ce_run/ and label bgkstep_ce_run; the run is now bgkstep_ce_run2.

QUOTE: bs_optimizer/active/inbox/2026-12-01_1320_active-admin-am4_BGKSTEP-rev2.md | none is measured yet. This contract reads them itself so that its counts come from one code path.
QUOTE: bs_optimizer/knowledge/facts/DF82.md | | a1 k60 | −0.556515 | 0.0638 |
QUOTE: bs_optimizer/knowledge/facts/DF82.md | | a1 k100 | −1.20842 | 0.052 |
R-H0b: PARTLY_MEASURED
ROW: FAIL

## Rev 8, knowledge row (knowledge dispatcher fork, job 20261214-123927_BGKSTEP_audit_403c)
HEAD: c89d9a23
CONTRACT: bs_optimizer/active/inbox/2026-12-01_1320_active-admin-am4_BGKSTEP-rev2.md md5 7b4e9b6344804ae17bf3e20849637414
DECISION: is "the one-step best gain loses over several steps" (owner answer section 4(a); knowledge R14) a per-step artifact (sign handling of prior and reading, the gain range, the gain's estimator, the readout, or code), so that one-step targets stay valid for the memory design, or a path effect that needs a multi-step target from theory? Decided separately for MSE and for CE.

RULINGS: (the two the knowledge items touch)
- BEST_STEP.md L9: "The only cap is the edge of R." Obeyed: cap-set steps are labelled "cap-set", never "inside R".
- BEST_STEP.md L191: "Anything about more than one step or about the final loss." Obeyed: the trajectories are read as fact-based measurements.

### R-H0b (first): PARTLY_MEASURED
Both rev 7 findings are answered. R-H0b and Lookups cite DF79, DF82, DF97, DF105, DF108 and DF88; "none is measured yet" is gone; the readouts already known are listed and marked as not predictions; CE's path and indeterminate rows are excluded by DF82 and the CE modal row is recorded as known and not scored.
Numbers of the new "Known readouts" and "Decision" text checked against DF82 (alpha at a1/a2 k60, k100; free minus same; same minus family; the 0.1 contrasts) and DF97 (alpha 51.325, SE 1.53): all agree, with the arm naming (contract A1 = OH1 v4 arm 2, A2 = arm 1) applied correctly. The row 5 inference (two resolved alpha < 0 at A2 against at most 1 allowed) follows.
Checked against what knowledge/ and the run log gained since rev 7's audit (50895f22): DF108-DF111 and the two theory submissions in knowledge/inbox/. None holds a trajectory under a greedy or free-sign rule, an A3 reading, or an A1/A2 readout at a cadence step listed as not measured. bgpu1_read (BGPRIOR.u1, done, no fact yet) reads states at k = 60, 100, 300 only, so it adds no cadence point. No bgkstep_ce_run2 or ce_read folder exists.

### Row
- R-H0b PASS.
- R-H0b+ PASS: no quantity the design estimates contradicts a measured value in knowledge/.
- R-H2 PASS; R-H11 PASS (seed 5, preliminary); R-H12 PASS (reused numbers tied to DF facts); R-H14 PASS (no directory move; new content version).
- R-H15 PASS: SUMMARY's R14 bullet keeps the several-step part COVERED: BGKSTEP.
- R-S1 PASS. R-S2 PASS.

### Wording, not blocking
- L191 says A1's MSE k = 100 grid and alignment have not run. bgprior_grid_mse_a2 started during this audit (bso_BGPRIOR/grid_mse_a2_wrap/grid.log); it and bgprior_align_mse_a2 are BGPRIOR's planned products at A1's t = 100 state, one of bgkstep_mse_read_a1's states. Name them as shared and print their values beside the label's, as for DF82 and DF97.
Knowledge-side upkeep, not a contract finding: the ASSETS planned rows for BGKSTEP's CE labels still name rev 1's folders (ce_run/, ce_read/); the run is bgkstep_ce_run2.

QUOTE: bs_optimizer/active/inbox/2026-12-01_1320_active-admin-am4_BGKSTEP-rev2.md | it is recorded as known and is not scored as a prediction
QUOTE: bs_optimizer/active/inbox/2026-12-01_1320_active-admin-am4_BGKSTEP-rev2.md | its grid and alignment have not run
QUOTE: bs_optimizer/knowledge/facts/DF82.md | | a1 k60 | −0.556515 | 0.0638 |
R-H0b: PARTLY_MEASURED
ROW: PASS
