# BGPRIOR — knowledge note

## Rev 5, knowledge row (knowledge dispatcher fork, job 20261213-204308_BGPRIOR_audit_dccb)
HEAD: a7868f7 (job issued at 3db1f43)
CONTRACT: bs_optimizer/active/inbox/2026-12-01_1415_active-admin-am4_BGPRIOR-rev5.md md5 c351f144384c761228240e249d9ce425 (the md5 the job names, the text at 796df37)
The file at HEAD is 1cd01fda2e5217accea5b70197d8bf1a (82fb5df, the revision that added run specs, committed after this job was issued). Line numbers below are of the HEAD copy; both findings' text is the same in both versions.
DECISION: is the memory design's next item (for D4, D6, DERIV S2) (a) the gain (BESTGAIN's (a)/(b)/(c)), or (b) the sign handling of prior and reading, i.e. how m⁻ and ν are combined in the step (one signed scale on −G̃⁺(m⁻ + gν), against two coefficients of free sign)?

RULINGS: (the two the knowledge items touch)
- BEST_STEP.md L191: "Anything about more than one step or about the final loss." Obeyed: every reading is one step at a saved state; the path question carries no theory claim.
- BEST_STEP.md L9: "The only cap is the edge of R." Obeyed: cap-set steps are labelled "cap-set (at 0.999 ρ̂₃₂)", never "inside R".

## R-H0b (first): PARTLY_MEASURED
Searched knowledge/INDEX.md and ASSETS.md whole; opened DF1, DF2, DF3, DF4, DF24, DF33, DF34; read $SCRATCH/hn_logs/node/msegap_B_s5.log, bso_MSEgap_B/mse_s5_gapB_onestep/onestep.json, BGKSTEP rev 2.
- Measured and correctly reused: DF1, DF2 (grids), DF3, DF4 (states). The cited grid md5s and saved-state md5s match the files.
- Not measured anywhere: α on F, a free-sign or same-sign fitted step, the 0.1 contrasts at arm 2, the line optimum along u(0.1) at the shared prior over 8 batches.
- Partly measured: DF24 logged the real-loss line optimum at MSE k = 100 and 300 along u1 (arm 1's ppool direction) and uc (fixed-gain shadow), one batch per state, 1024 pool. The contract (L187) says no line optimum along a design direction is logged at these states on either loss. That is wrong for MSE; the planned readout still differs (direction u(0.1), shared prior, 8 batches).
- Planned elsewhere and not cited: BGKSTEP rev 2 arm A1 is OH1 v4 arm 2's ARM line from θ_0, and bgkstep_mse_a12 runs it 100 steps with states saved (θ, m⁻, SOAP basis, λ̂). Part 3's bgprior_replay_mse_a2 (L95) replays the same MSE arm-2 run to k = 100. The contract does not mention that planned state. Two contracts needing one product share one run; the contract must name BGKSTEP's state and either reuse it or say what it lacks (step convention, the capset pool).

## Row
- R-H0b+ PASS: no quantity the design estimates has a measured value in knowledge/ that it contradicts; the SCALE CHECK and U CHECK compare against the grid jsons.
- R-H2 PASS: ρ̂ is a labelled estimate; no step is read as inside R.
- R-H11 PASS: seed 5, one bench, 8 batches, labelled preliminary.
- R-H12 PASS, wording: the reused grid numbers give file md5s but not DF1, DF2 or the run commits (041337e, 2b86be8); Lookups should cite the fact ids.
- R-H14 PASS: no directory move.
- R-H15 PASS: SUMMARY R14 already records the per-state part as COVERED: BGPRIOR.
- R-S1 PASS. R-S2 FAIL, wording: the L187 absence claim above.
- Wording: the run logs every J, so it can give the SE of J̄(0.1) at CE that DF1 lacks (SUMMARY, followup-requests (4)); report it as a readout.
- Knowledge-side upkeep, not a contract finding: the ASSETS planned rows for BGPRIOR still name rev 4 and lack bgprior_align_mse_a2 and the line-optimum readout.

QUOTE: bs_optimizer/active/inbox/2026-12-01_1415_active-admin-am4_BGPRIOR-rev5.md | No real-loss line optimum along a design direction is logged at any of these states, on either loss
QUOTE: bs_optimizer/active/inbox/2026-12-01_1320_active-admin-am4_BGKSTEP-rev2.md | OH1 v4 arm 2's ARM line, unchanged (gain=const).
R-H0b: PARTLY_MEASURED
ROW: FAIL

## Rev 5 at the HEAD md5, knowledge row (knowledge dispatcher fork, job 20261213-232437_BGPRIOR_audit_51f2)
HEAD: a7868f7 (job's HEAD)
CONTRACT: bs_optimizer/active/inbox/2026-12-01_1415_active-admin-am4_BGPRIOR-rev5.md md5 1cd01fda2e5217accea5b70197d8bf1a
DECISION: is the memory design's next item (for D4, D6, DERIV S2) (a) the gain (BESTGAIN's (a)/(b)/(c)), or (b) the sign handling of prior and reading, i.e. how m⁻ and ν are combined in the step (one signed scale on −G̃⁺(m⁻ + gν), against two coefficients of free sign)?

RULINGS: (those the knowledge items touch)
- BEST_STEP.md L191: "Anything about more than one step or about the final loss." Obeyed: every reading is one step at a saved state; the path question carries no theory claim.
- BEST_STEP.md L9: "The only cap is the edge of R." Obeyed: cap-set steps are labelled "cap-set (at 0.999 ρ̂₃₂)", never "inside R".

## R-H0b (first): PARTLY_MEASURED
Searched knowledge/INDEX.md and knowledge/ASSETS.md whole; opened DF1, DF2, DF24, DF34; checked $SCRATCH/hn_logs/node/msegap_B_s5.log (L79–L92), bso_MSEgap_B/mse_s5_gapB_onestep/onestep.json and the BGKSTEP contract (file ...BGKSTEP-rev2.md, md5 8976d3887f86b2215f1ed28365424f72, its current text).
- Reused correctly: the grids (DF1, DF2) and states (DF3, DF4). The five grid json md5s and the arm-2 CE and arm-1 MSE state md5s the contract cites match the files on disk.
- Not measured: α on F, any fitted free-sign or same-sign span step, M4's contrasts at arm 2, a line optimum along u(0.1) at the shared prior over 8 batches.
- M1 (must). Planned product not named. BGKSTEP arm A1 is "OH1 v4 arm 2's ARM line, unchanged (gain=const)" from θ_0, and bgkstep_mse_a12 runs it 100 steps and saves states at t = 10…100 (θ, m⁻, SOAP basis, λ̂; ASSETS planned row mse_a12). Part 3's bgprior_replay_mse_a2 (L95) replays the same MSE seed-5 arm-2 run to k = 100. The contract mentions the several-step task (L5) but not this product. Two contracts needing one product share one run: name it and reuse it, or state what it lacks (the BESTGAIN state keys bestgain_grid.py reads, the step convention, the capset pool, the order in which the two would run).
- W1 (wording). L187 says no real-loss line optimum along a design direction is logged at these states "on either loss". For MSE, DF24 logs it at k = 100 and 300 (also 60, 500) along u1 (arm 1's ppool direction) and uc (fixed-gain shadow, own memory), one batch per state, 1024 pool. The planned readout still differs (u(0.1) at the shared prior, 8 batches), so the measurement stands; the sentence should cite DF24 and say what differs.
- W2 (wording, R-H12). The reused grid numbers carry file md5s but not the fact ids or run commits (DF1 041337e, DF2 2b86be8).

## Row
- R-H0b+ PASS: no measured value in knowledge/ contradicts a quantity the design estimates; SCALE CHECK and U CHECK compare against the grid jsons.
- R-H2 PASS: ρ̂ is a labelled estimate; no step is read as inside R.
- R-H11 PASS: seed 5, one bench, 8 batches, labelled preliminary.
- R-H12 PASS (W2).
- R-H14 PASS: no directory move.
- R-H15 PASS: SUMMARY's R14 bullet records the per-state part as COVERED: BGPRIOR.
- R-S1 PASS. R-S2 FAIL, soft (W1).
- Not a finding: the run logs every J, so it can also report the SE of J̄(0.1) at CE that DF1 lacks (active/inbox/2026-12-01_1301_theory-admin_followup-requests.md (4)).
- Upkeep on the knowledge side: the ASSETS planned rows for BGPRIOR still name rev 4 and lack bgprior_align_mse_a2 and the line-optimum readout.

QUOTE: bs_optimizer/active/inbox/2026-12-01_1415_active-admin-am4_BGPRIOR-rev5.md | No real-loss line optimum along a design direction is logged at any of these states, on either loss
QUOTE: bs_optimizer/active/inbox/2026-12-01_1320_active-admin-am4_BGKSTEP-rev2.md | OH1 v4 arm 2's ARM line, unchanged (gain=const).
R-H0b: PARTLY_MEASURED
ROW: FAIL

## Rev 6 text (file name rev5), knowledge row (knowledge dispatcher fork, job 20261214-020516_BGPRIOR_audit_3b96)
HEAD: 7035dd9
CONTRACT: bs_optimizer/active/inbox/2026-12-01_1415_active-admin-am4_BGPRIOR-rev5.md md5 2383dcc7f8f3b8cb96c7ebb56c8527ca (md5sum checked)
DECISION: is the memory design's next item (for D4, D6, DERIV S2) (a) the gain (BESTGAIN's (a)/(b)/(c)), or (b) the sign handling of prior and reading, i.e. how m⁻ and ν are combined in the step (one signed scale on −G̃⁺(m⁻ + gν), against two coefficients of free sign)?

RULINGS: (those the knowledge items touch)
- BEST_STEP.md L191: "Anything about more than one step or about the final loss." Obeyed: every reading is one step at a saved state; the path question carries no theory claim.
- BEST_STEP.md L9: "The only cap is the edge of R." Obeyed: cap-set steps are labelled "cap-set (at 0.999 ρ̂₃₂)", never "inside R".

### R-H0b (first): PARTLY_MEASURED
Searched: the knowledge/INDEX.md and knowledge/ASSETS.md reading held by the expert; facts added since (DF56–DF63) by their INDEX lines and a grep of knowledge/facts for alignment, free-sign and same-sign (hits DF33, DF34, DF36: predictions and rulings, no result); $SCRATCH/hn_logs (bso_BESTGAIN only; no bso_BGPRIOR or bso_BGKSTEP folder); the BGKSTEP contract (md5 55ef2ec739538258f8c085840047cfff, the md5 the contract cites).
- None of α on F, a free-sign or same-sign fitted step, the 0.1 contrasts at arm 2, or a line optimum along u(0.1) at the shared prior is measured. DF62 (memory-filter propagation error from logs) and DF63 (D4 gains at published-SOAP states) measure other quantities.
- M1 of the last row: MET. "Shared work with BGKSTEP" (L28–L37) names the shared readings and the arm-2 MSE state, gives the run of record, why each is made twice, and the reuse rule with what BGKSTEP's save list lacks. Checked against BGKSTEP: arms (L78–L79), batches and F (L94, L228), L189, L258, L298, L305. They agree.
- W1 of the last row: MET. R-H0b (L201) now cites DF24 and says how the planned line-optimum readout differs.

### Row
- R-H0b+ PASS: no measured value in knowledge/ contradicts a quantity the design estimates; SCALE CHECK and U CHECK compare against the grid jsons.
- R-H2 PASS: ρ̂ is a labelled estimate; no step is read as inside R.
- R-H11 PASS: seed 5, one bench, 8 batches, labelled preliminary.
- R-H12 PASS, wording (W2 of the last row, still open): the reused grid numbers (L59–L63) carry file md5s but not the fact ids DF1, DF2 or the run commits 041337e, 2b86be8.
- R-H14 PASS: no directory move.
- R-H15 PASS: SUMMARY's R14 bullet records the per-state part as COVERED: BGPRIOR.
- R-S1, R-S2 PASS.
- Wording: Lookups (L213–L217) lists no facts or assets the run will produce (WORKER_GUIDE §4).
- Knowledge-side upkeep, not a contract finding: the ASSETS planned rows for BGPRIOR still name rev 4 and lack bgprior_align_mse_a2 and the line-optimum readout.

QUOTE: bs_optimizer/active/inbox/2026-12-01_1415_active-admin-am4_BGPRIOR-rev5.md | It is made once where possible: whichever replay runs first.
QUOTE: bs_optimizer/active/inbox/2026-12-01_1320_active-admin-am4_BGKSTEP-rev2.md | State saves at t = 10…100: θ, m⁻, SOAP basis, λ̂, the ppool window, the ĝ vector.
R-H0b: PARTLY_MEASURED
ROW: PASS

## Rev 7 text (file name rev5), knowledge row (knowledge dispatcher fork, job 20261214-021229_BGPRIOR_audit_1bca)
HEAD: 81603f4
CONTRACT: bs_optimizer/active/inbox/2026-12-01_1415_active-admin-am4_BGPRIOR-rev5.md md5 bbc3b64b42d115c7479290bc46b3a74a (md5sum checked)
DECISION: is the memory design's next item (for D4, D6, DERIV S2) (a) the gain (BESTGAIN's (a)/(b)/(c)), or (b) the sign handling of prior and reading, i.e. how m⁻ and ν are combined in the step (one signed scale on −G̃⁺(m⁻ + gν), against two coefficients of free sign)?

RULINGS: (those the knowledge items touch)
- BEST_STEP.md L191: "Anything about more than one step or about the final loss." Obeyed: every reading is one step at a saved state.
- BEST_STEP.md L9: "The only cap is the edge of R." Obeyed: cap-set steps are labelled "cap-set (at 0.999 ρ̂₃₂)", never "inside R".

### R-H0b (first): PARTLY_MEASURED
Searched: the change from rev 6 (git diff 70eb02b HEAD); INDEX.md and ASSETS.md changes since 7035dd9; no bso_BGPRIOR or bso_BGKSTEP folder in $SCRATCH/hn_logs; BGKSTEP md5 still 55ef2ec739538258f8c085840047cfff. Rev 7 changes only which g the U CHECK uses and where the two checks gate; it adds no measurement, state or product. The last row's R-H0b stands.

### Rev 6 → rev 7 changes, knowledge items
- U CHECK with the saved g: agrees with the producing code (bestgain_save.py L205–L209; bestgain_grid.py L166, L172–L178). The grid's "ghat" point at a const arm is w, as rev 7 now says.
- "u max |diff| 0" on the GPU: confirmed, $SCRATCH/hn_logs/bso_BESTGAIN/states_ce_wrap/save_a2.log L8, L10.
- W3 (wording, R-H12): the CPU mismatch "2.9e-4 to 4.7e-4 relative" (L97, CHANGES rev 6 → rev 7 item 2) names no script, log or commit ("seconds-long CPU read"). It gates nothing: GPU checks keep 1e-6 and CPU smokes print readouts. Add the script or log path, or "script not saved; commit not recorded".

### Row
- R-H0b+ PASS: no measured value in knowledge/ contradicts a quantity the design estimates.
- R-H2 PASS. R-H11 PASS: seed 5, one bench, 8 batches, preliminary.
- R-H12 PASS, wording: W3 above; W2 of the earlier rows still open (the reused grid numbers carry file md5s, not DF1, DF2 or commits 041337e, 2b86be8).
- R-H14 PASS. R-H15 PASS: SUMMARY's R14 bullet records the per-state part as COVERED: BGPRIOR.
- R-S1, R-S2 PASS.
- Wording, still open: Lookups lists no facts or assets the run will produce (WORKER_GUIDE §4).
- Upkeep on the knowledge side, not a contract finding: the ASSETS planned rows for BGPRIOR still name rev 4 and lack bgprior_align_mse_a2 and the line-optimum readout.

QUOTE: bs_optimizer/active/inbox/2026-12-01_1415_active-admin-am4_BGPRIOR-rev5.md | U CHECK and SCALE CHECK stop a run only on the GPU
R-H0b: PARTLY_MEASURED
ROW: PASS

## Rev 8 text (file name rev5), knowledge row (knowledge dispatcher fork, job 20261214-021932_BGPRIOR_audit_81b0)
HEAD: 3bcf024
CONTRACT: bs_optimizer/active/inbox/2026-12-01_1415_active-admin-am4_BGPRIOR-rev5.md md5 ca5fff76bafde090c5dcfc04c1f99a88 (md5sum checked)
DECISION: is the memory design's next item (for D4, D6, DERIV S2) (a) the gain (BESTGAIN's (a)/(b)/(c)), or (b) the sign handling of prior and reading, i.e. how m⁻ and ν are combined in the step (one signed scale on −G̃⁺(m⁻ + gν), against two coefficients of free sign)?

RULINGS: (those the knowledge items touch)
- BEST_STEP.md L191: "Anything about more than one step or about the final loss." Obeyed: every reading is one step at a saved state.
- BEST_STEP.md L9: "The only cap is the edge of R." Obeyed: cap-set steps are labelled "cap-set (at 0.999 ρ̂₃₂)", never "inside R".

### R-H0b (first): PARTLY_MEASURED
Searched: the change from rev 7 (git diff 1d4338f HEAD); knowledge/ changes since 81603f4 (RUNS, SUMMARY pages and fact files edited; no INDEX or ASSETS change, no new fact); no bso_BGPRIOR folder in $SCRATCH/hn_logs; BGKSTEP md5 still 55ef2ec739538258f8c085840047cfff. Rev 8 changes only the U CHECK pass level and the wrapper's acceptance of the unchanged grid script's exit 3; it adds no measurement, state or product. No GPU reading of δ_u at a const-arm state exists, and the contract says so. The earlier R-H0b stands.

### Rev 7 → rev 8 changes, numbers checked
- Memory differences 1.18e-7 (k=60), 1.63e-7 (k=100) and "u max |diff| 0": agree with $SCRATCH/hn_logs/bso_BESTGAIN/states_ce_wrap/save_a2.log L8, L10.
- Arm-1 grid logs "max |diff| 0": the five STATE U CHECK lines of grid_ce_wrap/grid.log and grid_mse_wrap/grid.log read max |diff| 0.
- TF32 estimate 1.3e-5 to 3.5e-5, labelled estimate, not a GPU reading: agrees with BGPRIOR_theory.md, rev 7 row. The δ_u values 1.2e-3 (k=60) and 3.0e-5 (k=100) for g = 0.1 in place of w agree with the same note's earlier row.
- The level 1e-4 is a disclosed convention; no knowledge fact gives a value for it.
- W4 (wording, R-H12): these numbers cite "save_a2.log", "the grid logs" and "theory's audit" without run folder path or commit (DF3, commit 2a10fdf; BGPRIOR_theory.md). W2 (grid numbers without DF1, DF2 or commits 041337e, 2b86be8) and W3 (CPU mismatch 2.9e-4 to 4.7e-4 with no script or log) stay open.

### Row
- R-H0b+ PASS: no measured value in knowledge/ contradicts a quantity the design estimates.
- R-H2 PASS. R-H11 PASS: seed 5, one bench, 8 batches, preliminary.
- R-H12 PASS, wording: W2, W3, W4.
- R-H14 PASS. R-H15 PASS: SUMMARY's R14 bullet records the per-state part as COVERED: BGPRIOR.
- R-S1, R-S2 PASS.
- Wording, still open: Lookups lists no facts or assets the run will produce (WORKER_GUIDE §4).
- Upkeep on the knowledge side, not a contract finding: the ASSETS planned rows for BGPRIOR still name rev 4 and lack bgprior_align_mse_a2 and the line-optimum readout.

QUOTE: bs_optimizer/active/inbox/2026-12-01_1415_active-admin-am4_BGPRIOR-rev5.md | [estimate, theory's audit: TF32 input rounding emulated on CPU at states_ce/a2 with 1-ulp memory moves, 5 draws; not a GPU reading]
R-H0b: PARTLY_MEASURED
ROW: PASS

## Rev 9 text (file name rev5), knowledge row (knowledge dispatcher fork, job 20261214-022540_BGPRIOR_audit_6163)
HEAD: d106372
CONTRACT: bs_optimizer/active/inbox/2026-12-01_1415_active-admin-am4_BGPRIOR-rev5.md md5 f9721c2a9d7cd86389e5f17272744337 (md5sum checked)
DECISION: is the memory design's next item (for D4, D6, DERIV S2) (a) the gain (BESTGAIN's (a)/(b)/(c)), or (b) the sign handling of prior and reading, i.e. how m⁻ and ν are combined in the step (one signed scale on −G̃⁺(m⁻ + gν), against two coefficients of free sign)?

RULINGS: (those the knowledge items touch)
- BEST_STEP.md L191: "Anything about more than one step or about the final loss." Obeyed: every reading is one step at a saved state.
- BEST_STEP.md L9: "The only cap is the edge of R." Obeyed: cap-set steps are labelled "cap-set (at 0.999 ρ̂₃₂)", never "inside R".

### R-H0b (first): PARTLY_MEASURED
Searched: the change from rev 8 (git diff 3bcf024 HEAD on the contract); the knowledge/ changes since 3bcf024: new facts DF64 (order-1 algebra on D4's one-step run, published-SOAP states) and DF65 (Tb smoke, MSE, Muon), with their ASSETS rows. Neither holds α on F, a free-sign or same-sign fitted step, a 0.1 contrast at OH1 v4 states, or a product this contract needs. No bso_BGPRIOR or bso_BGKSTEP folder in $SCRATCH/hn_logs; BGKSTEP md5 still 55ef2ec739538258f8c085840047cfff. Rev 9 changes only the arithmetic of the design steps' u(g); it adds no measurement, state or product. The earlier R-H0b stands.

### Rev 8 → rev 9 changes, knowledge items
- The figures 3e-4 to 6.4e-4 (in u) and 9e-6 to 1e-3 (in η̂*), labelled estimate, agree with BGPRIOR_theory.md L310 (CPU emulation, not a GPU reading).
- Code citations: u_of at bestgain_grid.py L170–L171 and the draw-only TF32-off class at L131–L137 agree with bench/bestgain_grid.py.
- W5 (wording, R-H12): CHANGES rev 8 → rev 9 cites those figures as "Theory's CPU emulation" with no path or commit (BGPRIOR_theory.md L310). W2 (grid numbers without DF1, DF2 or commits 041337e, 2b86be8), W3 (CPU mismatch with no script or log) and W4 (const-arm numbers without run folder or commit) stay open. None gates a decision.

### Row
- R-H0b+ PASS: no measured value in knowledge/ contradicts a quantity the design estimates.
- R-H2 PASS. R-H11 PASS: seed 5, one bench, 8 batches, preliminary.
- R-H12 PASS, wording: W2–W5.
- R-H14 PASS. R-H15 PASS: SUMMARY's R14 bullet records the per-state part as COVERED: BGPRIOR.
- R-S1, R-S2 PASS.
- Wording, still open: Lookups lists no facts or assets the run will produce (WORKER_GUIDE §4).
- Upkeep on the knowledge side, not a contract finding: the ASSETS planned rows for BGPRIOR still name rev 4 and lack bgprior_align_mse_a2 and the line-optimum readout.

QUOTE: bs_optimizer/active/inbox/2026-12-01_1415_active-admin-am4_BGPRIOR-rev5.md | It is never summed as a + g·b_dir: a and b_dir are formed separately only for the free-sign, same-sign and family fits
QUOTE: bs_optimizer/active/gates/notes/BGPRIOR_theory.md | TF32 input rounding emulated on CPU, the saved ν in place of a batch ν
R-H0b: PARTLY_MEASURED
ROW: PASS

### Run bgprior_grid_ce_a2_smoke (knowledge, 2026-12-14)
Read: $SCRATCH/hn_logs/node/bgprior_grid_ce_a2_smoke.log and records/scores/bgprior_grid_ce_a2_smoke.json. CPU code smoke of the contract md5 f9721c2a wrapper at cut sizes (2 batches, F 64), not a gated run; its J, bracket and gbest_lo numbers are not readings and no contract relies on them.
NOT-A-RESULT: bgprior_grid_ce_a2_smoke | CPU code smoke at cut sizes (2 batches, F 64, GATE unset, runq and repro stubbed); it checked that the wrapper runs and measured nothing

### Run bgprior_align_smoke (knowledge, 2026-12-14)
Read: $SCRATCH/hn_logs/node/bgprior_align_smoke.log. CPU code smoke of the contract md5 f9721c2a wrapper at cut sizes (2 batches, F 64, A 64; GATE unset, runq and repro stubbed), exit 0 with ALIGN OK. Its alpha, ca, dJ, RULE, OUTCOME, LINEOPT and SCALE CHECK values are not readings and no contract relies on them; its output folder bso_BGPRIOR_smoke/align is not a reusable asset.
NOT-A-RESULT: bgprior_align_smoke | CPU code smoke at cut sizes (2 batches, F 64, A 64, GATE unset, runq and repro stubbed); it checked that the wrapper runs and measured nothing

### Run bgprior_align_mse_smoke (knowledge, 2026-12-14)
Read: $SCRATCH/hn_logs/node/bgprior_align_mse_smoke.log and records/scores/bgprior_align_mse_smoke.json. CPU code smoke of the contract md5 f9721c2a wrapper in align_mse mode at cut sizes (2 batches, F 64, A 64, cap pool 32; GATE unset, runq and repro stubbed), exit 0 with ALIGN OK. Its alpha, ca, dJ, d01, RULE, OUTCOME, LINEOPT, a3b and SCALE CHECK values are not readings and no contract relies on them; its output folder bso_BGPRIOR_smoke/align_mse is not a reusable asset.
NOT-A-RESULT: bgprior_align_mse_smoke | CPU code smoke at cut sizes (2 batches, F 64, A 64, cap pool 32, GATE unset, runq and repro stubbed); it checked that the wrapper runs and measured nothing
