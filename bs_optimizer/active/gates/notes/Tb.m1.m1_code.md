## Code review of held/Tb.m1.m1/code_r01 (diff md5 e7c428cef9f58720f89588fdeeb4c1bf), fork of the code expert, job 20261214-112754_Tb.m1.m1_code_review_dc76, HEAD 37b1eec8

VERDICT: PASS (no must finding)

RULINGS: MEASURE-ONLY direction record that decides nothing. No ball, damping, radius or trust level enters; no line search, G product or model evaluation; no §8 non-result is read. R is not computed or used. Muon is a reference point.

DECISION: the contract's own, "Decision (R-H00)": "whether a per-group design contract may cite a matrix-group row of Tb.m1 at state 500, and which row."

CONTRACT: theory/inbox/Tb.m1.m1.md md5 466050e6e8844ac5caae567ca18f823f (checked; committed, equal to HEAD).

Read: the contract, tb_m1m1.py, run_tbm1m1.sh, wrap_common.sh, repro_ok.sh, run_task.py (launch env), tb_m1.py (q_of, h_of, c, u, w_mu, xx), bso.muon_split, muon.py L5-L47 (md5 94073fa1), the smoke results.json.

QUOTE: theory/inbox/Tb.m1.m1.md | Gate (exit 8 if missed): −cQx rebuilt from these reproduces u_mu to 1e-8 relative per tensor

### Checked and in order
- The three code md5s match MD5SUMS and the diff md5; bash -n and a Python compile pass; neither target file exists in bench.
- Inputs: the md5s of the two MF3 states, both g_D.pt and both Tb.m1 results.json on disk equal the pins; g_B, u_mu, w_mu are checked against each pinned manifest; every file is hashed before it is loaded.
- M = 0.05 g_B + 0.95 (0.95 m + 0.05 g_B), nm = |M| + 1e-7, c = lrM max(1, rows/cols)^0.5 w / nm and h(s) are tb_m1.py L352-L358, h_of and q_of, on muon.py's formula. x is g_D's tensor (tb_m1.py L394 mask only selects); w_mu is read as saved.
- Gate: per tensor, before that tensor's readings; NaN or a zero u stops (exit 8, INVESTIGATE, no PRED). The smoke ran it on the real M and g_D: largest relative difference 3.99e-13 (500), 6.46e-13 (150), against 1e-8. So eigh in float64 on CPU reproduces the GPU operator.
- q_i = (i - 1/2)/n, s ascending, smaller side; the weights take rows or columns correctly on both shapes; pooled q_z is the contract's sum over sum. x.u = -sum c h |U^T x|^2, so qe_slope is the split of the slope; both pooled forms are printed and neither is predicted.
- commute_M, and commute_x's numerator: Q on rows against Q on columns, h(0) on the complement through the eigendecomposition.
- PRED keys and label equal the three PREDICT lines; PRED comes from state 500 only and none is printed in a smoke; the script refuses a smoke with GATE set.
- Wrapper: refusals precede every write; CPU only (YDEV=cpu, empty CUDA_VISIBLE_DEVICES); repro_ok sees GPU 0 as run_task's check_repro did; outputs stay under $SCRATCH/hn_logs/bso_Tbm1 and are never overwritten; no sbatch or allocation.

### Not blocking
- tb_m1m1.py:149: for the rows > cols tensors (b0.w1, b1.w1) commute_x divides by |Q_rows x|, the larger-side operator. If the contract's Q_U is the smaller-side one (the one K10 applies, x Q), the denominator should be |x Q_cols|. The contract's notation allows either reading; the numerator is the same and no reading or PREDICT line uses the ratio. Cite those two values with their denominator.
- The wrapper has no end-to-end smoke (the held directory has results.json and no provenance.txt, so the Python was run directly). Its path is checked here by reading only.
- The wrapper pins the contract at theory/inbox/. If a merge moves that file before the run, the run refuses (no result lost).
