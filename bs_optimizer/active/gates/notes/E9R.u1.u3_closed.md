# E9R.u1.u3: closed audit (dispatcher fork of the closed expert, job 20261214-120833_E9R.u1.u3_audit_2c3c, job HEAD b131b43b)

Contract: bs_optimizer/theory/inbox/E9R.u1.u3.md, contract_md5 1533150c7000faec1335cea30dbbb8b3 (md5sum checked). Verdict: BLOCK on one sentence of the answer (L44). No run is needed to fix it, and the result "neither" is not at issue. Labels: 1 seed (5), CE, states θ_150 and θ_500, preliminary.

## RULINGS (best_step/BEST_STEP.md)
- §8, "Anything about more than one step or about the final loss": obeyed. The split is accounting on two saved trajectories; L42 and L50 say so, and nothing is claimed about training.

## First item, R-H0c: not tried
closed/INDEX.md and closed/SUMMARY.md: no entry splits one optimizer's applied step length against another's.
GREP: E9R|direction size|step length -- bs_optimizer/closed/INDEX.md bs_optimizer/closed/SUMMARY.md
Nearest work, none the same question: E9R.u1.m1 (measures the 1.36 and 1.51 and splits D̄, leaves this why open at its L72); Tb.u5 and Tb.u1.u1 (line optimum against the schedule; Tb.u1.u1 gives SOAP's whole-step length per unit rate, 1.66–1.71, not the q,k,v,o block and no Muon factor); D4.m1.u1.u3 (length of the batch innovation). No record holds the rate × direction size × block norm split.

## Finding
- M1 (must), L44: "no property of the preconditioner's eigenbasis enters the ratio" is false, and it is the note's answer to the preconditioner option of its Decision (L11). ρ_S is the RMS of an entry-by-entry quotient formed in the eigenbasis (soap.py step: exp_avg / (sqrt(exp_avg_sq) + eps), then project_back); the rotation back keeps the quotient's norm, but the quotient depends on the basis. Checked by hand: g = (2, ±1) alternating, long averages, gives ρ² = 0.5 in the identity basis and 0.8 in the basis turned 45 degrees. Same finding as the active audit, checked here independently. Minimal fix: say that the basis enters ρ_S and that only the norm is preserved on rotating back; keep "neither".

## Wording (non-blocking)
- L66: "Tried before: none found" should name the nearest work above (at least Tb.u1.u1's step length), and Lookups lacks the movement-history line (new task, no moves).

## Row
- R-H9 PASS: nothing moves to closed/. "Closes as decided from saved output" (L58) is a finished task, not a research closure; the open item of L47 (why ρ_S sits near 0.22–0.25) is stated as open with revive trigger T2 (L60). When the task is done, closed/INDEX.md owes it one line saying so.
- R-H14 PASS: a new task; no move back.
- R-H5 PASS: not a repeat (above); it splits a ratio E9R.u1.m1 left open, on the two saved replay files, with no run.
- R-H1 FAIL (M1). The other compared objects agree with the text: E9R.u1.m1's single-step ratios, published soap.py's update (bias correction inside the direction, as L41's hats say) and the two arms' rates. The table's numbers are the knowledge role's check, not redone here.
- R-H3 N/A: no truncation used as a result.
- R-H4 PASS: published SOAP and Muon are where the states come from, no bar and no ranking (L8).
- R-H11 PASS: 1 seed, CE, two states, preliminary (L8).

DECISION: whether the SOAP/Muon single-step gap is owed a run or a theory statement tying step length to the preconditioner, changes a design's scale rule, or neither
QUOTE: bs_optimizer/theory/inbox/E9R.u1.u3.md | So no property of the preconditioner's eigenbasis enters the ratio
VERDICT: BLOCK (M1; one wording item)
R-H0c: not_tried
ROW: FAIL (R-H1: M1)

## Re-audit of the revision (dispatcher fork of the closed expert, job 20261214-122926_E9R.u1.u3_audit_4228, job HEAD fe5f507a)

Contract: bs_optimizer/theory/inbox/E9R.u1.u3.md, contract_md5 8a88ace0431f4140a1c04ed054061d83 (md5sum checked). Verdict: PASS. No run is needed. Labels: 1 seed (5), CE, states θ_150 and θ_500, preliminary.

RULINGS (best_step/BEST_STEP.md): §8, "Anything about more than one step or about the final loss": obeyed, as before; the revision adds no claim about training.

First item, R-H0c: not tried. closed/INDEX.md and closed/SUMMARY.md hold no split of one optimizer's applied step length against another's; the revision does not change the question.

Delta (git diff 82bc048c 43cc7704, three places): the THEORY cite (L724, which holds the [open] line on the level of the line-optimal rate), the SOAP bullet and the closing sentence of the answer.
- M1 is answered. The false clause is gone. The bullet now says the rotation back keeps only the quotient's norm and that the elementwise quotient depends on the basis; the closing sentence says the basis enters the ratio through ρ_S and that its share is not split. The result "neither" is unchanged.
- R-H0p on the whole contract: the two published optimizers are reference points, no theory object is a choice, nothing is ranked.

Row: R-H9 PASS (nothing moves to closed/; closed/INDEX.md is owed one line when the task is done). R-H14 PASS (same task, new contract version). R-H5 PASS (splits a ratio E9R.u1.m1 left open, on saved files). R-H1 PASS (the SOAP bullet and the closing sentence now describe soap.py's update). R-H3 N/A. R-H4 PASS. R-H11 PASS (labels, L8).

Wording (non-blocking, left as it was): L66 "Tried before: none found" should name the nearest work (E9R.u1.m1; Tb.u1.u1's step length per unit rate) and lacks the movement-history line.

DECISION: whether the SOAP/Muon single-step gap is owed a run or a theory statement tying step length to the preconditioner, changes a design's scale rule, or neither
QUOTE: bs_optimizer/theory/inbox/E9R.u1.u3.md | SOAP's eigenbasis enters it through ρ_S, as part of SOAP's normalization
VERDICT: PASS
R-H0c: not_tried
ROW: PASS
