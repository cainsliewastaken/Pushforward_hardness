## Active audit of Tb.u1, md5 7a66ed13181818599b51f2cba8f4d6b9 (active fork, job 20261214-022915_Tb.u1_audit_5369, retry, 2026-12-14), HEAD 1143e8b
CONTRACT: bs_optimizer/theory/inbox/Tb.u1.md
contract_md5 7a66ed13181818599b51f2cba8f4d6b9 (md5sum checked). Active row only, not the consolidated verdict. The other roles' notes were not read.
DECISION: whether a design's per-step scale for the non-matrix tensors is set separately from the matrices' or one scale along the whole step is kept
QUOTE: bs_optimizer/theory/inbox/Tb.u1.md | Muon is a reference point measured to understand a scale effect; no ranking. Every reading here is one step at one state.

Checked: THEORY.md Theorem 2.4; bench/tb_split.py line_dir; bench/stepgap.py line, Gv, grad_on; bso.py muon_build (no weight decay, both rates linear); both smoke replay results.json md5s and saved theta tensors; DF65, DF28; closed/ (no per-group scale direction). No GPU, no run.

This job's first attempt was rejected by note_lint for form; its quarantined note (verdict BLOCK, two must findings) was read after the assessment below was reached. Its two points are findings 1 and 2 here, checked against the code and text, and held not to be must, for the reasons given.

R-H00: PASS
Decision, precision and effort are named. Outcome A changes the next step (a two-scale candidate goes to Proposition 5.11's marginal test, on a design).
R-H0a: PASS
R-H0p: PASS
R-H5: PASS
R-H6: PASS
R-H8: PASS
R-H10: PASS
R-H14: PASS

Findings, none must.
1. L13, L44. The measured step is Muon's (polar matrices, auxiliary Adam, two tuned rates), not a design's. A is protected by the later marginal test. B keeps what would be kept anyway, so no wrong action follows, but "No per-group scale" says more than was measured. Record B as: this reading on Muon's step opens no candidate. W is also the gain at the order-1 ratio only, so a small W does not bound the two-scale gain where a line is not order 1. B has no SE and no cap-set condition.
2. L14, L35. stepgap.line is a 25-point log grid, neighbour ratio 1.468, unrefined. On a parabola s_line is then within a factor 1.23 of the optimum and loses at most about 4 % of the decrease: inside the stated 1.25 and 0.05, with little margin at the classification threshold 1.25 and at B's 0.05. Cheap fix for the code: refine around the best grid point, or print the grid resolution beside each class and W.
3. L27. The non-parabola reading of DF65 is not supported: a parabola with optimum 0.65 still puts the grid's s_line at 0.547 and gives dec(1) = 0.37 (measured 0.352). The text calls it no result; P4 should not lean on it.
4. L26. "A positive c_mu_a shortens the whole step's optimum below what each part alone would give" is false in general: it lowers the whole below (a_mu+a_a)/(c_mumu+c_aa), not below both parts (smoke d 0.582 > d_a 0.547).
5. L22, L41. The classes answer the why question; only W enters the decision.
6. L70. line_dir runs two root tests per direction, so about 8 per state, not 4; 1.65e12 was three root tests, so the stated total stays on the high side.

ROW: PASS
