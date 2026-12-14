# Tb.u2.u1.u1: active audit (dispatcher fork of the active expert, job 20261214-120833_Tb.u2.u1.u1_audit_0e2c, HEAD b131b43b)
Contract: bs_optimizer/theory/inbox/Tb.u2.u1.u1.md, contract_md5 79df05e47012db32dc4e72789434a711 (md5sum checked). Not the author. The verdict goes in the job's record. This note is the active row only, not the consolidated verdict of the four roles.

## RULINGS (best_step/BEST_STEP.md, verbatim as quoted in the contract)
- "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." (§1)
- "Anything about more than one step or about the final loss." (§8, not proved)
- Obeyed: everything is labelled an order-1 stand-in at one state, a Ritz value at degree k a truncation; no statement about d*, R or training.

CONTRACT: bs_optimizer/theory/inbox/Tb.u2.u1.u1.md
DECISION: whether Tb.u2.u1 item 4 is carried as a property of the two blocks or as a reading at its own (N, k), and whether the theta50-ratio difference gets a test; answer "a reading per (N, k), no test"

## Checked
- node/tb_u2_ce64.log and tb_u2_ce1024.log RITZ lines, recomputed (CPU, read-only): all ten rows of item 1 (T50_a/T50_mu, h_a/h_mu) agree; Tmax ratios 4.60 and 4.33 at every k; Tmax is the larger factor in nine rows, and at (1024, 250) they are 4.33 against 4.58; h_a > h_mu in all ten.
- Item 2: theta50 at k = 128 to 250 (H mu 7.59e-4 to 4.74e-4, Hc mu 0.264 to 0.159, H a 1.91e-4 to 5.00e-5, Hc a 0.0842 to 0.0768), T50_mu 347 to 335, T50_a 441 to 1536; H a change in Delta from 64 to 250 is 0.350, residual 0.039. All agree.
- results.json md5s d4ba40c4... and 31b413cf... agree with Lookups. Cites: theory/THEORY.md L229, knowledge/facts/DF104.md L19, closed/INDEX.md row Tb.

## Row
- R-H00 PASS: decision, precision (which factor is larger at each saved count), effort small with reason; arithmetic on two saved logs, in proportion.
- R-H0a-c PASS (partly, partly, not_tried). R-H0p PASS: the premise is checked against the other counts and found true at k = 250 only.
- R-H5 PASS (new: the N = 1024 output; Tb.u2.u1 split h at N = 64). R-H6 PASS (no constant). R-H8 N/A, R-H10 N/A (no run). R-H13 N/A. R-H14 PASS (third task on the cause, with new output). R-S3 PASS.
ROW: PASS

## Not blocking
- N1: the Result line says "item 4 is a reading at (N = 64, k)"; the Reading rule, which is the precise form, says per (N, k) and that it also holds at N = 1024, k = 32, 64, 128. The knowledge record should carry the Reading rule's wording, not "limited to N = 64".
- N2: theta50 equals theta_min in several low-count rows (H both groups and Hc mu at k = 32, 64; also k = 128 at N = 64), so T50 there is a ratio of smallest Ritz values at that degree (same point as N2 of the Tb.u2.u1 active audit). This belongs beside the table when recorded.
- N3: the knowledge record should name the run commits carried by DF86 and DF104 beside the table (R-H12).

QUOTE: bs_optimizer/theory/inbox/Tb.u2.u1.u1.md | It is not carried forward as a property of the blocks.

DECISION: Tb.u2.u1.u1 closes from saved output with no test of its own; audit row PASS
