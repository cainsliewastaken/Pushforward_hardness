# E9R.u1.m1: active audit (job 20261214-103823_E9R.u1.m1_audit_392a, HEAD 1b71fd15)

Audited `theory/inbox/E9R.u1.m1.md`, md5 d3eccf7fd3c3e169379005b8ad96538a (md5sum checked). Verdict: PASS. Labels: 1 seed, CE, two states, preliminary.

## Checks
- Inputs: `results.json`, `replay_soap.pt`, `replay_muon.pt` in `$SCRATCH/hn_logs/bso_E9Ru1/mem/` have the md5 sums the note names.
- Recomputed on the login-node CPU (float64) from the two replay files: d_a equals the saved d_t; all eight D̄ values, the totals, the window and movement parts in both orderings, the mean ages (10.1, 10.0, 20.3, 20.3), the g_a shift (at most 0.018), the d_a part (0.259 to 0.345; 0.438 to 0.485), the d ratios over ages 1 to 60 (1.11 to 1.53; 1.45 to 1.69) and the eight straightness rows agree with the note. The check script was a temporary file and was removed.
- The split is exact algebra (telescoping), and the weights c_t match `bench/e9ru1_mem.py` `weights()`; the factor beta^a cancels.
- Cites read: E9R.u1.md L24 (D̄), E9R.u1_theory.md L19 and L20 (scored misses), THEORY.md L207, knowledge/SUMMARY.md L80. C_n and 1/C_g log-gaps are larger than D̄'s at both states (log.txt ROW lines), as the note says.

## Rows
- R-H00 PASS: decision (spend more on D̄ or not), precision 0.1 in the logarithm, effort small; a movement part of the other sign or larger than the window would have changed it.
- R-H0a to c PASS: the theory gives no size for D̄; D̄ is measured but its split is recorded nowhere read; closed: not tried.
- R-H5 PASS (reuses the parent run's saved rows; no run). R-H11 PASS (labelled preliminary, V2 failure stated). R-H14 PASS (new task). R-S3 PASS.
- R-H6, R-H8, R-H10, R-H13 N/A: no design, no run, no code.

## Non-blocking notes
1. L16 "D̄'s gap is the window" is shorter than the result. The window part (-0.50, -0.59) sets the sign; the movement part (+0.29, +0.46) is of the same order and offsets 58 % and 78 % of it. A record should state both parts.
2. The single-step difference left open (SOAP 1.36 to 1.51 times Muon's, L62 region) has no revive trigger of its own: T1 and T2 concern the decay and Verification 2. Knowledge decides whether it needs a REQUESTED line (R-H15).
3. The script that made the table is not saved. The values are recomputable from the named files and formula, and were recomputed here.

QUOTE: bs_optimizer/theory/inbox/E9R.u1.m1.md | Result: **D̄'s gap is the window.** No further run or derivation is owed on D̄.

Correction to note 2: the open line it refers to is L72 of the derivation ("why SOAP's single step on these weights is 1.36–1.51× Muon's"), not "L62 region". Note 1's line is L16.

Line numbers, checked: the "D̄'s gap is the window" sentence is L15 of the derivation and the open line is L72.
