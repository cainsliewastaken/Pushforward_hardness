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
