# Tb.m1.m1 audit, active role (job 20261214-110655_Tb.m1.m1_audit_2730)

CONTRACT: bs_optimizer/theory/inbox/Tb.m1.m1.md, contract_md5 466050e6e8844ac5caae567ca18f823f (md5sum checked). Not the author. No SIGN line: the verdict goes in the job's record. CPU reading only; nothing run. VERDICT: PASS.

DECISION: the contract's own, "Decision (R-H00)": "whether a per-group design contract may cite a matrix-group row of Tb.m1 at state 500, and which row."

QUOTE: bs_optimizer/theory/inbox/Tb.m1.m1.md | No verdict depends on it.
QUOTE: bs_optimizer/theory/inbox/Tb.m1.m1.md | **Disclosed:** this rule is changed after the numbers were seen. Items 1–2 do not use the numbers.

## Checked
- Item 1: every symmetric PSD P with Pm = y0 is y0y0^T/(m.y0) + N0 with N0 m = 0, and each y with y.m = 0, y.x > 0 is reached by N0 = yy^T/(x.y). Q_U M = M Q_R holds; both are nu U diag(s h) V^T. So K10 reads one linear operator among many.
- Item 3: expansion of the quadratic; closes by hand. Item 4: h_range of the 12 tensors in s500/results.json is 1.58-2.83 at the low end and 484.87 at the high end.
- Row numbers against tbm1_gpu2.log: K00 0.0939, K10 0.1846, K01 0.2822 (residual 0.0746), K10r 0.5252 [0.5198, 0.5306]; no line cap-set.
- md5 of s500 results.json and both g_D.pt match the Run section. Cites THEORY.md L219, L490 and closed/INDEX.md L39 are the named statements.
- PREDICT lines precede the run; their label is the RUN PLAN's; $SCRATCH/hn_logs/bso_Tbm1/m1_r1 does not exist.

## Items
- R-H00 PASS: the decision is which matrix row may be cited; items 1-2 answer it from measured numbers. The CPU run decides nothing; it reads the part of the routed question (which singular directions carry the gap) that item 4 does not fix, at 5 CPU minutes on saved tensors.
- R-H0a-c PASS (Needed? block present, products listed with md5 under Run). R-H5 PASS (Lookups present; not tried). R-H14 PASS (first contract for this miss). R-S3 PASS.
- R-H10 PASS: CPU, lane 0, no allocation; the run is itself minutes long and its gate exits before any output. R-H13 N/A here (run_task.py runs check_repro at launch). R-H6, R-H8 design part N/A: no design.

## Non-blocking (for the merge and the code role)
1. The merge line under "Theory lines" drops the conditions of item 1. State it as: for m.y0 > 0, y0 = -T(m), {Px : P symmetric PSD, Pm = y0} = y0(y0.x)/(m.y0) + ({0} or {y orthogonal to m, y.x > 0}); with x not parallel to m this is an open half of an affine hyperplane, not a half-space.
2. Item 4's last sentence ("the gap ... is set by how x's content is spread over s_i") is stronger than the identity: T(x) also depends on x's own singular vectors, and K depends on G. Read it as the part the Run measures.
3. The row "information" for the matrix group does not license Theorem 4.9(5) or 4.13(2) for the Newton-Schulz map: both assume a linear operator. A design contract that cites the row says which gain statement it uses. In knowledge the row carries "post hoc".
4. Cite the Run's q values as description only; no decision reads them.
5. q_e: give its pooled formula with each tensor's scale c_t (the pooled q_z formula has no h or c weight).
