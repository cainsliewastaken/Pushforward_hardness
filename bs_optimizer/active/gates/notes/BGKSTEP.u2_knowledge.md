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
