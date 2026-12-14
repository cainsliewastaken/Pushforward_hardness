# BGKSTEP: closed note

## Rev 2 with run specs, closed row (closed dispatcher fork, job 20261213-232335_BGKSTEP_audit_43e9, 2026-12-14)
RULES_AT: afd90ff (job HEAD). No gate signature lines: the verdict goes to code in the job's record block.
CONTRACT: bs_optimizer/active/inbox/2026-12-01_1320_active-admin-am4_BGKSTEP-rev2.md md5 625a40c1f654fcacd4c25d5a29de418f (md5sum checked)
DECISION: is "the one-step best gain loses over several steps" (owner answer section 4(a); knowledge R14) a per-step artifact (sign handling of prior and reading, the gain range, the gain's estimator, the readout, or code), so that one-step targets stay valid for the memory design, or a path effect that needs a multi-step target from theory? Decided separately for MSE and for CE.

RULINGS: (BEST_STEP.md §0–§1 and §8 lines the contract touches)
- L9 "The only cap is the edge of R": obeyed; cap-set at 0.999·ρ̂₃₂ is labelled, never "inside R".
- L21 "no partial sum is a result": obeyed; the order-1 fits are design stand-ins, labelled order 1.
- L23 "No distributional form (no Gaussian) is assumed. No per-mode trust levels": obeyed; one scalar gain or two coefficients per step, moments and contrasts only.
- L191 "Anything about more than one step or about the final loss" is not proved: obeyed; trajectories are labelled fact-based measurements.

## R-H0c (has it been done before?)
Searched closed/INDEX.md whole, closed/SUMMARY.md, the OH entries, node/done.txt, knowledge/INDEX.md and ASSETS.md.
- No BGKSTEP or BGPRIOR label is in node/done.txt. No fact records a trajectory under a greedy or a free-sign rule. Not a repeat.
- OH1 (closed by the owner 2026-12-13, scope that task only): the contract runs none of the OH1-r3 lines; it runs OH1 v4's arm 1 and arm 2 lines, which is the successor work.
- OH5 (on hold): closed/INDEX.md records its revive condition as BGPRIOR reaching DONE, "why the derived gain beats fixed 0.1 in one step but loses over the arms' runs". BGKSTEP asks the several-step half of that question. It does not claim to settle OH5 (no published-SOAP 3-seed run), but its Lookups do not name OH5 (wording W1).
- Related per-step rules already run over 600 steps on CE: OH1 v4 arm 3, per-step pooled gain (DF42), and OH1-r3 arm 9, gain = pool (DF46). Neither selects g on xsep, so neither is A3 (wording W2).
R-H0c: NOT_DONE_BEFORE

## R-H0p (whole contract)
The why question (L6–L15) asks what BEST_STEP §8 leaves open (more than one step); the within-state readings are one-step quantities. No reading takes a run leaving R as evidence about the theory, no published optimizer is used as a bar, the cap is not a design option, and no branch closes anything. The one reading rule that does not say what it claims (L56) is scored under R-H1 below.

## Needed? and R-H5 (not a repeat; Lookups accurate): FAIL
M1. L176–L178 say that no within-state reading at the arms' own states between t = 10 and 100 exists other than msegap_B's. That is false.
- DF1 holds, at CE OH1 v4 arm-1 states (= A2's) k = 60 and 100, with 8 batches 41000–41007 and F 2048 seed 31021: J̄(0.1), J̄(ĝ), J̄(1) and J̄(ĝ) − J̄(0.1) with SE. These are the contract's own batches and F.
- DF2 holds the same at MSE arm-1 state k = 100 on 8 batches, which include the contract's 41000–41003.
- The states are saved (knowledge/ASSETS.md, states_ce_wrap and states_mse_wrap rows).
So the R-H0b answer in the Needed? block is wrong and the existing products are neither cited as reused nor distinguished. Remaking them in one code path is defensible; the contract has to say which points are shared, and use the DF1 and DF2 values as a check where state, batches and F coincide. No arm changes. The same finding is knowledge's (knowledge.1); it was checked here against the two fact files.

## R-H1 (object identity): FAIL
M2. L56 defines the selection-to-F gap as the xsep loss change at g†_t minus the F loss change at g†_t, and L69 reads "resolved > 0" as the winner's curse. A negative loss change is a decrease (L123), and g†_t is chosen to minimise the xsep loss, so an optimistic xsep gives a negative gap. Condition (iv) then passes however large the selection bias is, and a selection bias can be read as a path effect. Minimal fix: define the gap as F loss change minus xsep loss change. Same finding as theory's M6.
Stand-ins are otherwise named (ĝ, g†_t "greedy in the design family [0, 1]", order-1 fits); see W3 for "best gain".

## Other row items
R-H9 PASS: no closure in any outcome row; one seed is stated not to support closing or adopting (L156–L158).
R-H14 PASS: a new item revised inside active/; no directory move.
R-H3 PASS: the fits and the scale are labelled order 1; the trajectories are not extrapolated.
R-H4 PASS: no published optimizer is run or ranked and no per-flop claim is made.
R-H11 PASS: seed 5, preliminary, with a seed-6 trigger per loss.

## Wording (never blocks)
W1. Lookups "Tried before" and R-H0c (L181, L203) do not name OH5, whose recorded revive question this task half answers. Name it and say OH5 is not settled here.
W2. Cite the per-step pooled-gain trajectories (DF42 arm 3, DF46) as different rules.
W3. The title and L13 call ĝ and the greedy g†_t the "per-step best gain"; both are stand-ins and should carry their own names.
W4. L11–L13 give the CE lead from step 10 without saying that the two arms tie at step 600 (DF42: paired mean +0.0043, SE 0.0163). State that the CE several-step question is about the first 100 steps only.
W5. Cite DF35 for the trajectory numbers (L12–L13) in place of request line ranges.

QUOTE: bs_optimizer/active/inbox/2026-12-01_1320_active-admin-am4_BGKSTEP-rev2.md | any within-state reading at the arms' own states between t = 10 and 100, other than msegap_B's k=60 and 100
QUOTE: bs_optimizer/active/inbox/2026-12-01_1320_active-admin-am4_BGKSTEP-rev2.md | the selection-to-F gap (xsep loss change at g†_t minus F loss change at g†_t)
QUOTE: bs_optimizer/knowledge/facts/DF1.md | States: OH1 v4 CE arm 1 (gain = ppool) at k = 60, 100, 300, replayed exactly (DF3).
ROW: FAIL
VERDICT: BLOCK

## Rev 3, closed row (closed dispatcher fork, job 20261214-003340_BGKSTEP_audit_ff25, 2026-12-14)
RULES_AT: b6a3321 (job HEAD; contract md5 unchanged in the working tree). No gate signature lines: the verdict goes to code in the job's record block.
CONTRACT: bs_optimizer/active/inbox/2026-12-01_1320_active-admin-am4_BGKSTEP-rev2.md md5 9755552db1c69cc1094e5f73c7f4039a (md5sum checked)
DECISION: unchanged from the rev 2 section; the contract adds the gain range to the per-step causes.

RULINGS: (BEST_STEP.md §0–§1 and §8 lines the contract touches)
- L9 "The only cap is the edge of R": obeyed; cap-set at 0.999·ρ̂₃₂ is labelled, never "inside R".
- L21 "no partial sum is a result": obeyed; the order-1 fits are design stand-ins, labelled order 1.
- L23 "No distributional form (no Gaussian) is assumed. No per-mode trust levels": obeyed; one scalar gain or two coefficients per step.
- L191 "Anything about more than one step or about the final loss" is not proved: obeyed; trajectories are labelled fact-based measurements.

## R-H0c (has it been done before?)
closed/INDEX.md and SUMMARY.md, knowledge/INDEX.md and ASSETS.md, $SCRATCH/hn_logs/node/done.txt: no bgkstep or bgprior run; no fact records a trajectory under a greedy or free-sign rule; the BGKSTEP rows in ASSETS.md are planned products of this task. OH1 is closed by the owner (scope that task only; no revive condition); no OH1-r3 line is run. OH5 is on hold until BGPRIOR is DONE; the contract names it, says it is half answered here and not settled. Not a repeat.
R-H0c: NOT_DONE_BEFORE

## Findings of the rev 2 section (md5 625a40c1), checked on this text
M1 fixed: the Needed? block cites DF1, DF2 and their states, names the shared points as known readouts, and §"Sets and stops" adds a readout check against them with its own stop marker. The values match DF1.md and DF2.md; states_ce/a1/state_k60.pt, state_k100.pt and states_mse/state_k100.pt exist.
M2 fixed: the gap is F loss change minus xsep loss change, positive when xsep is more optimistic, so condition (iv) now fails on a resolved selection bias.
W1 (OH5), W2 (DF42 arm 3, DF46), W4 (CE tie at step 600) and W5 (DF35): applied. W3: applied in the why question; the title still says "per-step best gain".

## R-H0p (whole contract)
Path effect is read last and per loss, only after the per-step readings. No reading takes a run leaving R as evidence about the theory, no published optimizer is a bar, the cap is not a design option. The new gain row (own rule against 0.1 at 4 or more of 10) is the complement of condition (iii)'s 7 of 10, so the two cannot both hold.

## Other row items
R-H5 PASS: not a repeat; Lookups and the Needed? block now agree with the facts. R-H1 PASS: ĝ, g†_t and the order-1 fits carry their own names; the selection gap says what condition (iv) reads. R-H9 PASS: no outcome row closes anything. R-H14 PASS: revised inside active/; no directory move. R-H3 PASS: order 1 labelled; trajectories not extrapolated. R-H4 PASS: no published optimizer run or ranked. R-H11 PASS: seed 5, preliminary, seed-6 trigger per loss.

## Wording (never blocks)
W6. The title says "rev 3" in a file named rev2, and it keeps "per-step best gain" for stand-ins.

QUOTE: bs_optimizer/active/inbox/2026-12-01_1320_active-admin-am4_BGKSTEP-rev2.md | the selection-to-F gap, F loss change minus xsep loss change at g†_t
QUOTE: bs_optimizer/active/inbox/2026-12-01_1320_active-admin-am4_BGKSTEP-rev2.md | OH5 (on hold; its revive question is why the derived gain beats fixed 0.1 in one step and loses over the arms' runs) is half answered by this task and is not settled here.
QUOTE: bs_optimizer/active/inbox/2026-12-01_1320_active-admin-am4_BGKSTEP-rev2.md | They are read again so that all 10 readouts of a count come from one code path
ROW: PASS
VERDICT: PASS

## Rev 4, closed row (closed dispatcher fork, job 20261214-012351_BGKSTEP_audit_616c, 2026-12-14)
RULES_AT: 6b9dfda (job HEAD). No gate signature lines: the verdict goes to code in the job's record block.
CONTRACT: bs_optimizer/active/inbox/2026-12-01_1320_active-admin-am4_BGKSTEP-rev2.md md5 8976d3887f86b2215f1ed28365424f72 (md5sum checked; diffed against the rev 3 text at 136ccee, md5 9755552d)
DECISION: as rev 3; decision 1 now also names the carried prior's form (D6, D4) as a possible next one-step item.

RULINGS: (BEST_STEP.md §0–§1 and §8 lines the contract touches)
- L9 "The only cap is the edge of R": obeyed; cap-set at 0.999·ρ̂₃₂ is labelled, never "inside R".
- L21 "no partial sum is a result": obeyed; the order-1 fits are design stand-ins, labelled order 1.
- L23 "No distributional form (no Gaussian) is assumed. No per-mode trust levels": obeyed; one scalar gain or two coefficients per step.
- L191 "Anything about more than one step or about the final loss" is not proved: obeyed; trajectories are labelled fact-based measurements.

## R-H0c (has it been done before?)
Rev 4 changes no arm, run, reading or PREDICT line. Since the rev 3 audit: no bgkstep or bgprior run in node/done.txt; knowledge/INDEX.md and ASSETS.md hold no greedy or free-sign trajectory (only this task's planned rows); the closed/INDEX.md and SUMMARY.md changes concern A4 and q1.r1 (published SOAP), not this question. OH5 stays on hold until BGPRIOR is DONE, which the contract does not claim. The new row 5 routes to D6 and D4, which are live tasks in STATUS.json, and opens no duplicate of them. MSEgap:q2 (kept closed on this task's MSE k = 60 state and reading): both are kept.
R-H0c: NOT_DONE_BEFORE

## R-H0p (whole contract)
The artifact row no longer reads an uphill carried prior as an estimator or readout fault; row 5 reads it after the sign, gain-range and gain rows, and it is the complement of condition (iv)'s α clause (at most 1 readout at each arm's states), so a path row still cannot hold beside it. The path reading stays last and per loss. No reading takes a run leaving R as evidence about the theory, no published optimizer is a bar, the cap is not a design option.

## Row items
R-H9 PASS: no outcome row closes anything. R-H14 PASS: revised inside active/ with new content; no directory move. R-H5 PASS: not a repeat; Lookups agree with closed/ and the facts. R-H1 PASS: stand-ins carry their own names in the body. R-H3 PASS: order 1 labelled; trajectories not extrapolated. R-H4 PASS: no published optimizer run or ranked. R-H11 PASS: seed 5, preliminary, seed-6 trigger per loss.

## Wording (never blocks)
W6 (carried): the title keeps "per-step best gain" for stand-ins; the file is named rev2 and holds rev 4.
W7. L216 "rev 2 answers a first-round block" is stale: the current text is rev 4.

QUOTE: bs_optimizer/active/inbox/2026-12-01_1320_active-admin-am4_BGKSTEP-rev2.md | α on F resolved < 0 (cause 4(c)) at more than 1 window readout at A2's or A3's states, and rows 2–4 do not hold.
QUOTE: bs_optimizer/active/inbox/2026-12-01_1320_active-admin-am4_BGKSTEP-rev2.md | Nothing in closed/ or on hold takes several steps under a greedy or free-sign gain.
ROW: PASS
VERDICT: PASS

## Rev 5, closed row (closed dispatcher fork, job 20261214-020303_BGKSTEP_audit_9a16, 2026-12-14)
RULES_AT: 23f3a64 (job HEAD). No gate signature lines: the verdict goes to code in the job's record block.
CONTRACT: bs_optimizer/active/inbox/2026-12-01_1320_active-admin-am4_BGKSTEP-rev2.md md5 55ef2ec739538258f8c085840047cfff (md5sum checked; diffed against the rev 4 text at d2368fa, md5 8976d388)
DECISION: as rev 4.

RULINGS: (BEST_STEP.md §0–§1 and §8 lines the contract touches)
- L9 "The only cap is the edge of R": obeyed; cap-set at 0.999·ρ̂₃₂ is labelled, never "inside R".
- L21 "no partial sum is a result": obeyed; the order-1 fits are design stand-ins, labelled order 1.
- L23 "No distributional form (no Gaussian) is assumed. No per-mode trust levels": obeyed; one scalar gain or two coefficients per step.
- L191 "Anything about more than one step or about the final loss" is not proved: obeyed; trajectories are labelled fact-based measurements.

## R-H0c (has it been done before?)
Rev 5 changes no arm, run, key or PREDICT line. No bgkstep or bgprior run in $SCRATCH/hn_logs/node/done.txt. Since the rev 4 audit, knowledge/ adds DF63 (D4 one-step gains at published SOAP states: another question and other states) and closed/ adds CR56 (carried-prior alignment, on hold until BGPRIOR is DONE: not this question, nothing run). OH5 stays on hold. Not a repeat.
R-H0c: NOT_DONE_BEFORE

## R-H0p (whole contract)
The selection-to-F gap, positive in expectation by design, no longer decides a row or a path condition. A winner's curse in g†_t is still read per step: g†_t is selected on xsep and scored on F, so condition (iii) and row 4 see its consequence before any path reading. The path reading stays last and per loss. No reading takes a run leaving R as evidence about the theory, no published optimizer is a bar, the cap is not a design option, and no outcome closes anything.

## Row items
R-H9 PASS: no outcome row closes anything. R-H14 PASS: revised inside active/ with new content (outcome row 1 and condition (iv)); no directory move. R-H5 PASS: not a repeat; Lookups agree with closed/ and the facts. R-H1 PASS: stand-ins carry their own names in the body. R-H3 PASS: order 1 labelled; trajectories not extrapolated. R-H4 PASS: no published optimizer run or ranked. R-H11 PASS: seed 5, preliminary, seed-6 trigger per loss.

## Wording (never blocks)
W6 (carried): the title keeps "per-step best gain" for stand-ins; the file is named rev2 and holds rev 5.
W7 (carried): "rev 2 answers a first-round block" in Lookups is stale.
W8. L128 still counts rows 1–5 as "per-step" for the modal-row score, and row 1 is now only a replay or check failure. A code fault should not score as a held "per-step" prediction: say rows 2–5.

QUOTE: bs_optimizer/active/inbox/2026-12-01_1320_active-admin-am4_BGKSTEP-rev2.md | The selection-to-F gap is a readout that decides nothing; its consequence is read on F by (iii) and row 4.
QUOTE: bs_optimizer/active/inbox/2026-12-01_1320_active-admin-am4_BGKSTEP-rev2.md | Nothing in closed/ or on hold takes several steps under a greedy or free-sign gain.
ROW: PASS
VERDICT: PASS

## Rev 6, closed row (closed dispatcher fork, job 20261214-033201_BGKSTEP_audit_f017, 2026-12-14)
RULES_AT: e0004d2 (job HEAD). No gate signature lines: the verdict goes to code in the job's record block.
CONTRACT: bs_optimizer/active/inbox/2026-12-01_1320_active-admin-am4_BGKSTEP-rev2.md md5 39000479615a09dc4cf25068d97f3655 (md5sum checked; diffed against the rev 5 text at bd71415, md5 55ef2ec7)
DECISION: as rev 4.

RULINGS: (BEST_STEP.md §0–§1 and §8 lines the contract touches)
- L9 "The only cap is the edge of R": obeyed; cap-set at 0.999·ρ̂₃₂ is labelled, never "inside R".
- L21 "no partial sum is a result": obeyed; the order-1 fits are design stand-ins, labelled order 1.
- L23 "No distributional form (no Gaussian) is assumed. No per-mode trust levels": obeyed; one scalar gain or two coefficients per step.
- L191 "Anything about more than one step or about the final loss" is not proved: obeyed; trajectories are labelled fact-based measurements.

## R-H0c (has it been done before?)
Rev 6 changes run cost only: two minute figures, A3 split into bgkstep_mse_a3a and bgkstep_mse_a3b, and what depends on the split. Arms, sets, readings, conditions, outcome table and PREDICT ranges are unchanged. No bgkstep run in $SCRATCH/hn_logs/node/done.txt. The only bgprior entries are two smokes (bgprior_grid_ce_a2_smoke, bgprior_align_smoke), so the contract's "none is measured yet" for BGPRIOR's shared readings still holds. Since the rev 5 audit knowledge/ adds DF64–DF70 (D4 one-step gains, Tb, E9R, q1.r1, LSORD): other questions or one-step readings at published-SOAP or other states, no trajectory under a greedy or free-sign gain. closed/ changes concern P5 and A2:q1 (now q1.r1), not this question. OH1 is closed by the owner (that task only). OH5 stays on hold until BGPRIOR is DONE. MSEgap:q2 is kept closed on this task's MSE k = 60 state and reading: rev 6 keeps both.
a3b's replay of steps 1–50 re-runs a3a's steps on purpose, to rebuild the state at t = 50 with a check; it is not a second measurement.
R-H0c: NOT_DONE_BEFORE

## R-H0p (whole contract)
The path reading stays last and per loss. No reading takes a run leaving R as evidence about the theory, no published optimizer is a bar, the cap is not a design option, and no outcome closes anything. The split changes where the A3 run is cut, not what A3 is: g†_t is still selected on the step's xsep, and a t = 50 state mismatch stops with INVESTIGATE.

## Row items
R-H9 PASS: no outcome row closes anything. R-H14 PASS: revised inside active/ with new content (the run plan); no directory move. R-H5 PASS: not a repeat; Lookups agree with closed/ and the facts. R-H1 PASS: stand-ins carry their own names in the body; the split A3 is the same object. R-H3 PASS: order 1 labelled; trajectories not extrapolated. R-H4 PASS: no published optimizer run or ranked. R-H11 PASS: seed 5, preliminary, seed-6 trigger per loss.
The owner's yes on the new total (contract §"Cost") and the minutes themselves are not closed items.

## Wording (never blocks)
W6 (carried): the title keeps "per-step best gain" for stand-ins; the file is named rev2 and holds rev 6.
W7 (carried): "rev 2 answers a first-round block" in Lookups is stale.
W8 (carried): the modal-row score still counts rows 1–5 as "per-step", and row 1 is a replay or check failure; say rows 2–5.

QUOTE: bs_optimizer/active/inbox/2026-12-01_1320_active-admin-am4_BGKSTEP-rev2.md | Arms, sets, readings, conditions, outcome table and PREDICT ranges are unchanged.
QUOTE: bs_optimizer/active/inbox/2026-12-01_1320_active-admin-am4_BGKSTEP-rev2.md | Nothing in closed/ or on hold takes several steps under a greedy or free-sign gain.
ROW: PASS
VERDICT: PASS

## Rev 7, closed row (closed dispatcher fork, job 20261214-121918_BGKSTEP_audit_5a57, 2026-12-14)
RULES_AT: 50895f22 (job HEAD). No gate signature lines: the verdict goes to code in the job's record block.
CONTRACT: bs_optimizer/active/inbox/2026-12-01_1320_active-admin-am4_BGKSTEP-rev2.md md5 ff025e24dbe168dbc6b760527c52aafa (md5sum checked; diffed against the rev 6 text at 5e32b643, md5 39000479)
DECISION: as rev 4.

RULINGS: (BEST_STEP.md §0–§1 and §8 lines the contract touches)
- L9 "The only cap is the edge of R": obeyed; cap-set at 0.999·ρ̂₃₂ is labelled, never "inside R".
- L21 "no partial sum is a result": obeyed; the order-1 fits are design stand-ins, labelled order 1.
- L23 "No distributional form (no Gaussian) is assumed. No per-mode trust levels": obeyed; one scalar gain or two coefficients per step.
- L191 "Anything about more than one step or about the final loss" is not proved: obeyed; trajectories are labelled fact-based measurements.

## R-H0c (has it been done before?)
Rev 7 changes two labels only (bgkstep_ce_run2, bgkstep_smoke2). bgkstep_ce_run ended REPRO_FAIL before its command (node/bgkstep_ce_run.done; done.txt) and bso_BGKSTEP holds no ce_run folder, so ce_run2 repeats nothing. bgkstep_mse_a12 ran (DF88) and is not rerun. The smoke reruns for the new md5 pin and is a check, not a measurement. BGKSTEP.u1 (OH1 v4 logs past k = 100) is another window of logged runs. No trajectory under a greedy or free-sign gain in knowledge/ or closed/. No directory move (R-H14 PASS); no outcome row closes anything (R-H9 PASS).
R-H0c: NOT_DONE_BEFORE

## Needed? R-H0b answer and R-H5 (Lookups accurate): FAIL
M3. L190–L195 say no free-sign or same-sign fitted step and no α on F has been measured, and that BGPRIOR's shared readings are not measured yet. That was true at rev 6 (03:31) and is false for rev 7 (12:17): DF82 (05:57), DF97 (11:03) and DF79 hold them.
- DF82: α on F, the free-sign / same-sign / family fits, J̄(0.1) − J̄(0.5) and J̄(0.1) − J̄(1) at CE arm-1 states (= A2's) k = 60, 100 and arm-2 states (= A1's) k = 60, 100, batches 41000–41007, F seed 31021, signfit.py. DF97: the same at MSE arm-1 state k = 100. DF79: the gain grid at A1's CE states.
- This bears on the reading, not only on the citation. DF82's α at A2's CE states is below zero by more than 2 SE at both k = 60 and k = 100. Condition (iv) (L75) allows at most 1 such readout per arm, so CE cannot read "path" on these states, whatever the CE runs print at the other eight readouts; nor can CE be indeterminate unless a replay or check fails (row 5 holds if rows 2–4 do not). What the CE labels still decide is which per-step row holds.
Minimal fix (text only; no arm, run, reading or rule changes): cite DF79, DF82, DF97 (and DF105's replayed states) as known readouts at those points, remove "none is measured yet", and state that CE's path row is already excluded by DF82 so the CE labels choose among the per-step rows. The CE modal row "per-step" (L134) is then known before the run and is not a prediction (theory's line to mark). run_bgk.sh does not yet carry the rev 7 labels and bgkstep_smoke2 has not run, so the fix costs no rerun.

## Other row items
R-H1 PASS: stand-ins carry their own names in the body. R-H3 PASS: order 1 labelled; trajectories not extrapolated. R-H4 PASS: no published optimizer run or ranked. R-H11 PASS: seed 5, preliminary, seed-6 trigger per loss. R-H0p PASS: the rerun paragraph attributes the stop to the node and reads nothing about the theory from it.

## Wording (never blocks)
W6, W7, W8 (carried): the title keeps "per-step best gain"; "rev 2 answers a first-round block" in Lookups is stale; the modal-row score counts rows 1–5 as "per-step" (say 2–5).

QUOTE: bs_optimizer/active/inbox/2026-12-01_1320_active-admin-am4_BGKSTEP-rev2.md | MSE arm 1 k = 100); none is measured yet.
QUOTE: bs_optimizer/knowledge/facts/DF82.md | the carried prior's direction is uphill at all three of OH1 v4 arm 1's states
ROW: FAIL
VERDICT: BLOCK

## Rev 8, closed row (closed dispatcher fork, job 20261214-123927_BGKSTEP_audit_3ca4, 2026-12-14)
RULES_AT: c89d9a23 (job HEAD). No gate signature lines: the verdict goes to code in the job's record block.
CONTRACT: bs_optimizer/active/inbox/2026-12-01_1320_active-admin-am4_BGKSTEP-rev2.md md5 7b4e9b6344804ae17bf3e20849637414 (md5sum checked; diffed against the rev 7 text at 8d51f1d3, md5 ff025e24)
DECISION: as rev 4. On CE it is now narrower: per-step is already decided (DF82), and the CE labels choose the row among rows 2–5.

RULINGS: (BEST_STEP.md §0–§1 and §8 lines the contract touches)
- L9 "The only cap is the edge of R": obeyed; cap-set at 0.999·ρ̂₃₂ is labelled, never "inside R".
- L21 "no partial sum is a result": obeyed; the order-1 fits are design stand-ins, labelled order 1.
- L23 "No distributional form (no Gaussian) is assumed. No per-mode trust levels": obeyed; one scalar gain or two coefficients per step.
- L191 "Anything about more than one step or about the final loss" is not proved: obeyed; trajectories are labelled fact-based measurements.

## R-H0c (has it been done before?)
Rev 8 changes text only: no arm, run, key or rule. bso_BGKSTEP holds bgkstep_mse_a12 only (DF88); bgkstep_ce_run ended REPRO_FAIL before its command. No trajectory under a greedy or free-sign gain in knowledge/ or closed/. The facts merged since the rev 7 audit (DF109–DF111) are other questions. OH1 is closed by the owner (that task only). OH5 stays on hold until BGPRIOR is DONE; the contract does not claim to settle it. MSEgap:q2 is kept closed on this task's MSE k = 60 state and reading: both are kept. CR56 stays on hold on BGPRIOR.
R-H0c: NOT_DONE_BEFORE

## M3 of the rev 7 section, checked on this text
M3 fixed. DF79, DF82, DF97, DF105 and DF108 are cited, their readouts are marked known, and "none is measured yet" is gone. The numbers quoted from DF82 (α at A2's and A1's CE states, the free/same and same/family contrasts) and DF97 (α 51.325, SE 1.53) match the fact files. The CE exclusion follows from the contract's own rules: α_F + 2·SE < 0 at k = 60 and 100 of A2's states, and condition (iv) allows one. So path and indeterminate are out on CE, the CE labels choose among rows 2–5, and the CE modal row is not scored. No CE row among 2–4 is already decided by the known readouts: each count of 10 can still reach its threshold. W8 (rows 2–5) is applied.

## R-H0p (whole contract)
The known CE outcome rests on measured readings and the contract's rules, not on a theory claim. The path reading stays last and per loss. No reading takes a run leaving R as evidence about the theory, no published optimizer is a bar, the cap is not a design option, and no outcome closes anything.

## Row items
R-H9 PASS: no outcome row closes anything. R-H14 PASS: revised inside active/ with new content (cited facts, CE outcome); no directory move. R-H5 PASS: not a repeat; Lookups and the Needed? block agree with the facts and closed/. R-H1 PASS: stand-ins carry their own names in the body. R-H3 PASS: order 1 labelled; trajectories not extrapolated. R-H4 PASS: no published optimizer run or ranked. R-H11 PASS: seed 5, preliminary, seed-6 trigger per loss.

## Wording (never blocks)
W6, W7 (carried): the title keeps "per-step best gain" for stand-ins; "rev 2 answers a first-round block" in Lookups is stale.
W9. The title says "rev 7" and the status line says rev 8; the file is named rev2.

QUOTE: bs_optimizer/active/inbox/2026-12-01_1320_active-admin-am4_BGKSTEP-rev2.md | CE has no path reading and no indeterminate outcome
QUOTE: bs_optimizer/active/inbox/2026-12-01_1320_active-admin-am4_BGKSTEP-rev2.md | Nothing in closed/ or on hold takes several steps under a greedy or free-sign gain.
ROW: PASS
VERDICT: PASS
