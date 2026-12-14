# Tb.u2.u3.u1: knowledge audit (dispatcher fork of the knowledge expert, job 20261214-130130_Tb.u2.u3.u1_audit_8518, HEAD 085fde55)
Contract: bs_optimizer/theory/inbox/Tb.u2.u3.u1.md, contract_md5 2ce3e971cced17a051fc3e4a185fd4a9 (md5sum checked). Not the author. Knowledge row only.

## RULINGS (best_step/BEST_STEP.md, verbatim as quoted in the contract L6-L7)
- "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." (§1)
- "Anything about more than one step or about the final loss." (§8, not proved)
- Obeyed: order-1 stand-ins at one state per loss, named as such; nothing about the best step, R, training or end loss.

CONTRACT: bs_optimizer/theory/inbox/Tb.u2.u3.u1.md
DECISION: whether the label noise of the two losses gets a test as the cause of the CE and MSE difference; answer "no test"

## R-H0b (first): PASS
- INDEX and ASSETS read; DF86, DF90, DF104, DF114 opened. They hold the two factors (8.14x / 6.36x CE, 1.87x / 1.59x MSE) and leave the cause open. No fact, asset or planned row splits a solve's in-sample value into a signal and a label-noise part, and none holds a CE solve with g from the teacher's q. DF89 and DF94 (noise-to-prior ratio r) are another quantity. The task runs nothing and duplicates no product.

## Row
- R-H0b+ PASS: item 2's model is not contradicted by a measured fact. DF86 / DF104's centring-operator arm Hc is another operator, not a test of it.
- R-H0p PASS: Phi_1 stand-ins named; the premise bound is on converged MSE values only and L27 says the factor comparison is shown for iterates, not converged values.
- R-H2 PASS with K1: recomputed 10.9762/3.809512 = 2.88, 10.9762/2.959538 = 3.71; P sigma^2/(2n) = 0.135, 0.066 (N = 64), 0.0084, 0.0041 (N = 1024); P/(2n) = 13.5, 6.6, 0.84, 0.41; block sizes 55296 + 26848 = 82144. Code: bench/yardstick_seq.py draw (L78-L89): MSE tokens uniform and noise independent of them, CE tokens sampled from the teacher. The four results.json md5s and the bench md5 match L57. The cited lines (THEORY.md L216, L452; DF114.md L18; DF104.md L20) say what is cited.
- R-H11 PASS: 1 seed, one state per loss, one draw per size, post hoc (L46).
- R-H12 PASS: run folders and md5s named; commits are in the cited facts.
- R-H14 PASS: a new question (CE against MSE) on saved output; recorded open with a revive trigger (L48).
- R-H15 N/A: Muon only; the difference is between losses, not optimizers.
- R-S1 PASS. R-S2 PASS with K1.
- What current optimizers do / can it improve: a reading of published Muon's state; no design takes a CG iterate as its step, no ranking.
ROW: PASS

## Not blocking (for the merge)
- K1: L34 "under 2 %" holds against Delta*(64) (1.9 %, 1.4 %), not against the measured fall of the iterate: 0.135/3.295 = 4.1 %, 0.066/1.758 = 3.8 % (the noise part's own change, 0.127 and 0.061, is 3.8 % and 3.5 % of it). The record should say at most about 4 % of the fall; the conclusion of item 1 is unchanged.
- K2: knowledge/SUMMARY.md L114 carries this why under COVERED: Tb.u2. At the merge it should say that Tb.u2.u3.u1 closed it open, with item 3 as a candidate under item 2's model (q = p and the rank not shown) and the revive trigger.

QUOTE: bs_optimizer/theory/inbox/Tb.u2.u3.u1.md | So label noise fitted by D's own quadratic model is a candidate for CE's larger factor.

DECISION: Tb.u2.u3.u1 knowledge row PASS

DECISION: Tb.u2.u3.u1 closes from saved output with no run; audit row PASS
