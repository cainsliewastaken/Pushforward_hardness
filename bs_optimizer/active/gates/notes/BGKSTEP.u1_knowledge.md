# BGKSTEP.u1: knowledge audit (knowledge role, dispatcher fork, job 20261214-060241_BGKSTEP.u1_audit_90af)
CONTRACT: bs_optimizer/theory/inbox/BGKSTEP.u1.md md5 8154b71fa0e6ea6e0fe1cadd5ad325da
HEAD: 55806237 (job); checked in the working tree at 50df9766
DECISION: CE: no test past k = 100. MSE: no run now, held under T1-T4.

## RULINGS (best_step/BEST_STEP.md, verbatim; obeyed?)
§1: "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." Obeyed: no run, no design constant.
§8 (not proved): "Anything about more than one step or about the final loss." Obeyed: the several-step difference is stated as a gap in what has been read, not as a theory result (L22-L23 of the note).

## First item, R-H0b: PARTLY_MEASURED
Searched: knowledge/INDEX.md, ASSETS.md and SUMMARY.md (BGKSTEP, BGPRIOR, past-k=100 lines); DF2, DF24, DF26, DF35, DF39, DF42, DF82; records/facts/bgprior_align.json; node/done.txt; BGPRIOR rev 3+ RUN PLAN; bso_BESTGAIN/states_mse; bso_OH1_v4_{mse,ce} json and the mse_s7 logs.
- Logged cross-arm differences to k = 600: DF35, DF39, DF42. The table (L28-L34) reproduces from the json for all five (loss, seed) rows. MSE seed 7 has no data (oh1v4mse_a1_s7 / a2_s7 ended COMPLETION FAILED), so "seeds 5, 6" is complete.
- CE: the note cites the SE at k = 600 only. My arithmetic on its table: paired mean at k = 200 is +0.013 (SE 0.008), at k = 300 +0.012 (SE 0.013), both under 2 SE. The CE answer "no resolved difference" holds.
- MSE past k = 100: not measured over several steps. One-step parts exist or are planned, and two are missed (M1, M2).

## M1 (must, R-H0b). A planned reading at the MSE k = 300 state is not cited
bgprior_align_mse (BGPRIOR RUN PLAN, unconditional, not yet run; only its smoke is in done.txt) reads at the saved OH1 v4 MSE arm-1 states k = 100 and 300 the free-sign against same-sign contrast, J(0.1) - J(0.5), J(0.1) - J(1.0) and the carried prior's alignment: the per-step items T1 would read at arm 1. L38 ("no measured per-step cause and no reading that excludes one"), "Why no run now" (L40-L41) and T1 (L43) do not name it.
Fix: name bgprior_align_mse as the planned arm-1 reading, say what it leaves open (arm 2's own states, k > 300, several steps), and let T1 ask only for what it does not give.

## M2 (must, R-H0b). The k = 300 state of arm 1 is saved already
ASSETS: bso_BESTGAIN/states_mse/state_k300.pt (MSE, seed 5, OH1 v4 arm 1, replayed bit-exact, DF4); also bso_MSEgap_B states at k = 300 and 500. L41 costs "two replays to k = 300" at about 51 min and T1 (L43) asks for both arms' states "replayed exactly". Only arm 2 has no saved state past k = 100.
Fix: reuse arm 1's saved state, ask one replay (arm 2, about half the cost; BGKSTEP's planned arm-1-of-BGKSTEP, g = 0.1, state at t = 100 would shorten it further), and add the asset to Lookups.

## W1 (wording). Cover of the R-H15 difference
L49 says the knowledge record's difference "should point here as its cover". A SUMMARY bullet ends COVERED: <open task id> or REQUESTED: <active/inbox file>; a closed BGKSTEP.u1 and a theory note are neither. The MSE part past k = 100 is already REQUESTED (R14; DF39 cover-check lines) and stays so.

## W2 (wording). Commit of the table's numbers
The numbers that go to knowledge name the run folders but no commit; add d079e83 (MSE) and the CE per-run commits of DF42 (R-H12).

## Row
R-H0b+: N/A (no design estimate).
R-H2: PASS. No estimate is stated as a theory quantity.
R-H11: PASS. One run per (seed, arm), labelled preliminary and post hoc.
R-H12: PASS with W2.
R-H14: PASS. New item.
R-H15: PASS with W1. The MSE part stays REQUESTED in knowledge/SUMMARY.md.
R-S1, R-S2: PASS.
VERDICT: BLOCK (M1, M2; both are drafting fixes, the CE answer and "no run now" for MSE stand).

## Corrections to the line cites and one phrase above (appended; earlier lines unchanged)
- Where M1 cites L38, read L37; where M1 and M2 cite L40-L41 or L41, read L40.
- M2's last parenthesis is garbled. It means: BGKSTEP, once run, leaves states at t = 100 for both its arms (A1, g = 0.1; A2, derived gain); a replay to k = 300 could start from the matching one.
- The premise cited in RULINGS (L22-L23) and the first-item cite of the table (L28-L34) stand.

QUOTE: bs_optimizer/theory/inbox/BGKSTEP.u1.md | two replays to k = 300 alone are about 51 min of GPU

# Delta audit of the revision (knowledge role, dispatcher fork, job 20261214-062126_BGKSTEP.u1_audit_f3ca)
CONTRACT: bs_optimizer/theory/inbox/BGKSTEP.u1.md md5 7ea44bf55e87b01b07436ca34b33f181
HEAD: 04358232 (job); checked in the working tree at df36769d
DECISION: CE and MSE: no run now, held under C1-C3 and T1-T4.

## RULINGS (best_step/BEST_STEP.md, verbatim; obeyed?)
§1: "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." Obeyed: no run, no design constant.
§8 (not proved): "Anything about more than one step or about the final loss." Obeyed: the several-step difference is stated as a gap in what has been read, not as a theory result (L23 of the note).

## Earlier findings (audit of md5 8154b71f, above)
- M1: met. L19 and L38 name bgprior_align_mse as the planned arm-1 reading with what it prints; L38 says what it leaves open; T1 (L50) takes arm 1's reading from it and asks only for what is missing. It has not run (node done.txt: smoke only).
- M2: met. L41 reuses bso_BESTGAIN/states_mse/state_k300.pt (DF4) and asks one replay, arm 2; the asset is in Lookups. The 26 min agrees with bestgain_replay_mse's wall time to k = 300.
- W1, W2: not applied; non-blocking (below).

## Premise (R-H0p) and first item (R-H0b: PARTLY_MEASURED)
The options (run now, or hold under triggers) claim nothing the theory excludes; no stand-in is called a theory quantity. Holding with no run remakes nothing.
Numbers: recounted from the OH1 v4 json over the 50 logged points past k = 100: CE seed 5 has 40 negative, seed 6 has 50 positive, seed 7 has 44 positive; L1 - L2 is positive at k = 100 at all three seeds. As L36 says. R10's trigger and answer (L19, L37) match closed/FOLLOWUP_2026-12-01.md L93 and the followup answers.

## Wording (never blocks)
- W1 (still open). L56 asks the record's difference and R10 to "point here as their cover". A closed note is neither an open task nor a REQUESTED file, so R10 stays REQUESTED in knowledge/SUMMARY.md.
- W2 (still open). The table's numbers name run folders but no commit; DF39 (d079e83) and DF42 (per run) carry them.
- W3. L3 says CE past k = 100 has the one-step reading at arm 1 k = 300, but L19 and the CE bullet (L36) do not give it: DF82 (run bgprior_align) has J(0.1) - J(0.5) = 0.00462872 (SE 0.000548) at CE k = 300, one step in favour of the larger gain, 1 seed. It does not change "no run now": it is one step at one state (§8), and C1 and C3 already say when it would be extended.
- W4. C2 adds "or with more seeds" to R10's earlier trigger; the recorded trigger names a design that depends on the CE gain, or a resolved difference on another problem (active-admin-am2 R10-R11 answer L10).
- W5. T1's arm-2 replay could be checked against, or resume from, the planned t = 100 state of BGKSTEP's A1 (ASSETS bso_BGKSTEP/mse_a12).

## Row
R-H0b+: N/A (no design estimate).
R-H2: PASS. No estimate is stated as a theory quantity.
R-H11: PASS. Seeds and post hoc status labelled, dependence of points within a run stated.
R-H12: PASS with W2.
R-H14: PASS. No move back.
R-H15: PASS with W1.
R-S1, R-S2: PASS.
VERDICT: PASS

QUOTE: bs_optimizer/theory/inbox/BGKSTEP.u1.md | a reading at both arms would need only arm 2's replay
