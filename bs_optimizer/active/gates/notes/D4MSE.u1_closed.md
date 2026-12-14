# D4MSE.u1: closed role audit

## First audit (dispatcher fork of the closed expert, job 20261214-055230_D4MSE.u1_audit_95a5)
Contract: bs_optimizer/theory/inbox/D4MSE.u1.md, contract_md5 a15de0343dd772c9561d8e52e1419944 (md5sum checked), HEAD dbbe9abb. No signature line: the verdict goes in the job's record.

### RULINGS (best_step/BEST_STEP.md, the ones the contract touches)
- §1: "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result."
- §8: "Anything about more than one step or about the final loss."
- Obeyed: Φ₁ is labelled order 1, R dropped, kernel at θ; one step (L3); L43 claims no R and classifies the steps "left R or unclassified".

### First item, R-H0c: not tried (PASS)
- The question (why the pooled gain at SOAP's c raises the squared-error loss at k = 150, 300) is difference 2 of records/facts/d4mse_onestep_s5.json and DF80 open item (2). No fact, closed line or held line answers it. DF64 and DF67 are cross-entropy; D4MSE.m1 steps A2 and A3; OH5 (closed/INDEX.md L20) is a hold on several-step comparisons.
- Sibling: theory/inbox/D4MSE.m1.u2.md (committed 2 min earlier, drafted at the same HEAD) reads s_b/c, c/s_b and V of the pooled gain from the same results.json and notes c > 2 s_b at k = 150, 300, leaving the cause to this line. It asks about c* against c. D4MSE.u1 adds the split (c/c_u)(1 + V), arm A0, the own-scale decreases and the cross-entropy comparison: not a repeat; the shared numbers are one reading (C1).
- Not flawed by design: the criterion is the corollary of Proposition 5.10, and evaluating it on saved arm records is what R-H0a asks; no run.

### Row
- Recomputed on CPU from `$SCRATCH/hn_logs/bso_D4/onestep_mse_r1/results.json`: s_b/c (A0, A1), c_u/c, V, Φ₁ at c, the real decreases, the Q and L ratios of item 3 and the own-scale values of item 5 (squared error) agree with L32–L41 (V at k = 500 is 0.905, printed 0.91). Item 5's cross-entropy A1 values equal DF64's pooled own-scale column.
- R-H0p PASS: one step, a labelled truncation; SOAP's rate is a reference point; no reading of R, the best step or training; "does not count against the pooled target" is a statement about the step length, and the choice of target stays with D4MSE.m1.
- R-H1 PASS (s_b = L/Q from the arm records; c_u = η* uncapped; gains labelled stand-ins). R-H3 PASS. R-H4 PASS (published SOAP's saved states; nothing tuned or compared as a bar). R-H5 PASS (Lookups present). R-H11 PASS (1 seed, preliminary, labelled). R-H14 PASS (new task, no directory move). R-H9 N/A (nothing moves to closed/; the open items are not closed as research).
- Follow-up of the recorded gaps (L47): the level of the line optimum in units of the rate is held under the triggers of Tb.u5 (T1, T2) and Tb.u1.u1.u1 (T1, T2) and by closed/INDEX.md's RUN.u3 line; DF24's early states stay with R14. "Why V takes these values" has no condition of its own (C2).

### Findings (wording; none blocks)
- C1, L14 and L56: D4MSE.m1.u2 is not cited and L14 says no spread reading exists for squared error beyond DF80 L38. The knowledge fact of the two tasks should hold the V and s_b/c numbers once and cite both.
- C2, L47: "why V takes these values" is recorded with no revive condition. The design reads s_b at the state (L49) and needs no predicted V, so no task is owed; the fact should keep it open, revived by a design that needs V predicted without reading it (the same as D4MSE.m1.u2's C2).
- C3, L47: "revive conditions as under Tb.u5 and Tb.u1.u1.u1" should be spelled out in the fact (a design multiplies its per-step scale by a schedule factor or per-optimizer constant, or carries its scale across steps), so the entry can be checked without opening two notes.

DECISION: whether DF80's rise at SOAP's scale c counts against the pooled gain target in the next derived memory-gain design on squared error
QUOTE: bs_optimizer/theory/inbox/D4MSE.u1.md | A design reads its scale per step and takes no SOAP rate.
VERDICT: PASS (no must finding; C1–C3 wording)
R-H0c: not_tried
ROW: PASS
