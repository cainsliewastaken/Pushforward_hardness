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
