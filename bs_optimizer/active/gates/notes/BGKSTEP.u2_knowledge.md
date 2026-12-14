# BGKSTEP.u2: knowledge audit (knowledge role, dispatcher fork, job 20261214-070037_BGKSTEP.u2_audit_5d8c)
CONTRACT: bs_optimizer/theory/inbox/BGKSTEP.u2.md md5 8528f44ea916e2711bdd957e81e270b6
HEAD: 2762bfe0 (job); checked in the working tree at 4954f768
DECISION: does the diagonal order-1 transport of the carried prior go to theory now as a per-step cause, or does the shrink need no memory change.

## RULINGS (best_step/BEST_STEP.md, verbatim; obeyed?)
§1: "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." Obeyed: no design constant; the run is read only.
§8 (not proved): "Anything about more than one step or about the final loss." Obeyed: Done means makes no statement about the loss or later steps (L57).

## First item, R-H0b: PARTLY_MEASURED
Searched: knowledge/INDEX.md (DF55-DF90 read at HEAD), ASSETS.md (BGKSTEP, planned rows), SUMMARY.md (carried-prior bullets); DF88, DF82; DF81 and DF2 index lines; closed/INDEX.md CR56; BGKSTEP rev 6; bench/bgk_read.py; records/pipeline/BGKSTEP; node done.txt.
- The norms and their ratio's fall: DF88 (A1 31.3 to 1.84; A2 11.5-24.6). Cause recorded open (DF88 Open 2).
- Fresh-batch gbar at these states with <m-, gbar> in the Euclidean norm: not measured.
- A planned reading of the same fresh-gradient object at the same states: yes (M1). DF81 (published SOAP's memory against gbar, CE) is another memory and loss.

## Part 1b recomputed (CPU read of states_A{1,2} and out/steps_A{1,2}.json, login node)
All six rows reproduce: |m-|, |x|, |m-|/|x|, cos, eta, s; A2's g is the mean of the per-tensor gains. Cap-set 90 of 99 (A1) and A2's largest eta from t = 30 (0.0236) agree. The "at most 0.004 outside range(lambda)" figure was not reproduced: with the mask lambda <= 0 the part is 0; the note gives no threshold.

## M1 (must, R-H0b, R-H5). The planned readout on these states is not cited
L19 says "Nothing reads gbar at BGKSTEP's states." BGKSTEP rev 6 (RUN PLAN labels bgkstep_mse_read_a1 and _a2; bench/bgk_read.py L88-L97; ASSETS planned row mse_read_a{1,2,3}; neither in done.txt) reads at A1's and A2's saved states t = 10, 20, ..., 100 the carried prior's alignment alpha = g_F . G~+ m- on F (2048 fresh sequences, seed 31021) with its per-sequence SE. That covers all six states of this note's run, with a fresh gradient over as many sequences as its 64 batches of 32. BGPRIOR's bgprior_align_mse (not yet run; smoke only) reads the same alpha at OH1 v4 MSE arm 1's k = 100, which is A2's t = 100 state (replay exact, DF88).
What the planned reading lacks: the Euclidean <m-, gbar> and |gbar|. alpha weights by G~+, so its sign can differ from c's; alpha < 0 is the sign that says the prior's own step is uphill.
Fix: name both planned readings and what they give; say why the Euclidean c is needed beside alpha and what R1-R3 do if the two signs differ; then either wait for alpha or share one run with bgkstep_mse_read_a1/a2 (c is one more derivative along m- in the F loss, or one gradient on F).

## Wording (non-blocking)
W1 (R-H12): Part 1b's numbers need "script not saved; run bgkstep_mse_a12, commit 2515e662" and the run folder beside the table (the folder is only in Lookups).
W2: label the A2 g column a mean over tensors (the gains span 0.09-0.84 at t = 30, 0.02-0.88 at t = 100), so A2's s is a figure at the mean gain.
W3 (R-S1): "in a mode where eta times the true curvature over lambda exceeds 1" (L45) is a weight-basis mode (SOAP's basis); write it so.
W4: the cover: knowledge/SUMMARY.md's bullet for this difference ends "COVERED: BGKSTEP" while saying the labels do not read it; it should end with this item once signed (knowledge's page, not the draft's).

## Row
R-H0b+: N/A (no design estimate).
R-H2: PASS. eta is labelled a root-test estimate, never R.
R-H11: PASS. One seed, one batch per state, labelled preliminary and post hoc.
R-H12: PASS with W1.
R-H14: PASS. New item.
R-H15: PASS with W4 (the item is the difference's cover).
R-S1: PASS with W3. R-S2: PASS.
VERDICT: BLOCK (M1, a drafting and run-sharing fix; the question itself is not yet answered by any measurement).

QUOTE: bs_optimizer/theory/inbox/BGKSTEP.u2.md | Nothing reads ḡ at BGKSTEP's states.

# BGKSTEP.u2 revision: knowledge audit (knowledge role, dispatcher fork, job 20261214-102657_BGKSTEP.u2_audit_71f6)
CONTRACT: bs_optimizer/theory/inbox/BGKSTEP.u2.md md5 c3d80a0c44105031e811991abb217888
HEAD: d960c0cc (job); checked in the working tree
DECISION: does the diagonal order-1 transport of the carried prior go to theory now as a per-step cause of A1's shrink (draft: not from this item).

## RULINGS (best_step/BEST_STEP.md, verbatim; obeyed?)
§1: "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." Obeyed: no design constant; eta is labelled a root-test estimate.
§8 (not proved): "Anything about more than one step or about the final loss." Obeyed: Done means makes no statement about the loss or later steps.

## First item, R-H0b: PARTLY_MEASURED
- M1 of the md5 8528f44e round: met. The planned alpha_F reads (bgkstep_mse_read_a1/_a2, BGPRIOR align_mse and align_mse_a2) are cited, the own 64-batch run is dropped, the rows are on alpha_F, the unweighted product is said not to change the decision.
- W1-W3 of that round: met (script not saved, commit 2515e662, run folder; g labelled a mean over tensors; weight-basis direction).
- Citations checked: DF88 L27 (norms) and L33 (Open), SUMMARY.md L86 (CE sign, cause open), THEORY.md L138/L259/L268/L9, bench/bgk_read.py L90 and L95 (alpha and its SE over sequences).
- Per-step alpha_t in out/steps_A1.json: 354.7, 208.7, 24.1, 6.0, 2.2 at t = 30, 60, 80, 90, 100 and -0.033 at t = 97, as written. Part 1b's six rows are unchanged from the last round, where they reproduced.

## W5 (wording, not blocking): one of the planned reads has run
bgprior_align_mse ended exit=0 at 2026-12-14T07:31 (done.txt L292; RUNS.md L595; commit ea6cf5f5; no fact yet). Its a1_k100 state is OH1 v4 MSE arm 1 at k = 100, this note's A2 at t = 100 (replay exact, DF88): alpha = 51.325 (SE 1.53 over 2048 sequences of F; 1 seed, preliminary), node log $SCRATCH/hn_logs/node/bgprior_align_mse.log. So L19 and the heading at L22 ("not run") are out of date. The prior there is downhill in the step's metric, while part 1b's one-batch cos(m-, x) is -0.29. The decision and the rows read A1 at t = 80, 90, 100 only, so nothing changes. The run's outcome, (a) at every resolved MSE state, also meets the run condition of bgprior_align_mse_a2 (BGPRIOR M7), which reads A1's k = 100 state.
Fix at the next structural revision: move bgprior_align_mse to "run", cite the value or its fact.

## Row
R-H0b+: N/A (no design estimate). R-H2: PASS. R-H11: PASS (one seed, one batch per state, preliminary, post hoc). R-H12: PASS. R-H14: PASS. R-H15: PASS (the item covers DF88 Open 2; the SUMMARY page's wording is knowledge's). R-S1: PASS. R-S2: PASS (factor of about 4 left as a residual; no row claims a cause).
VERDICT: PASS.

QUOTE: bs_optimizer/theory/inbox/BGKSTEP.u2.md | The same reading on these MSE states is planned and not run (below).
