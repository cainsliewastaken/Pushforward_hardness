# Tb.u2.u1.u1: knowledge audit (dispatcher fork of the knowledge expert, job 20261214-120833_Tb.u2.u1.u1_audit_9827, HEAD b131b43b), 2026-12-14
CONTRACT: bs_optimizer/theory/inbox/Tb.u2.u1.u1.md, contract_md5 79df05e47012db32dc4e72789434a711 (md5sum checked). Not the author. No signature line: the verdict goes in the job's record.

## RULINGS (BEST_STEP, verbatim as quoted in the contract)
- "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." (§1)
- "Anything about more than one step or about the final loss." (§8, not proved)
- Obeyed: everything is labelled order 1 at one state, a stand-in; a Ritz value at degree k a truncation; nothing is said about d*, R or training.

## First item, R-H0b: not already a fact; no run is asked for (PASS)
INDEX.md and ASSETS.md held by the expert, their Tb.u2 rows re-read (INDEX DF86, DF90, DF104; ASSETS L325-L327); DF86, DF104, records/facts/tb_u2_ce1024.json (difference 1, which opened this task) and knowledge/inbox/2026-12-14_1140_theory_Tb.u2.u1.md opened.
- DF104 L19 holds the split at (N = 1024, k = 250) only; the pending Tb.u2.u1 submission holds N = 64, k = 64-1000. The split at N = 1024, k = 32, 64, 128 and at k = 32 of N = 64 is in no fact or submission. It is arithmetic on the two existing products (ASSETS L325, L327); nothing is remade.
- All ten rows recomputed from the RITZ lines of node/tb_u2_ce64.log and tb_u2_ce1024.log (theta50 = rho50 x theta_max): T50_a/T50_mu, h_a/h_mu and the Tmax factors 4.60 and 4.33 (constant in k) reproduce. Item 2's theta50 values at k = 128 and 250, T50_mu 347 to 335 and T50_a 441 to 1536 reproduce; 0.350 and residual 0.039 match DF104. results.json md5s d4ba40c4... and 31b413cf... match the files.

## Row
- R-H0p PASS: Hc is a diagnostic operator, theta50 a reading at (operator, g, k); no stand-in taken for a theory object; "not carried forward as a property of the blocks" claims no more than the saved counts show; Muon is a reference, no ranking.
- R-H0b+ N/A: no estimator.
- R-H2 PASS: no value is read as converged or as a bound.
- R-H11 PASS: 1 seed, one state, preliminary, post hoc.
- R-H12 PASS with W3: logs, results md5s and fact ids are named; the producing commits are in DF86 and DF104.
- R-H14 PASS: opened from the tb_u2_ce1024 record's difference 1, with the N = 1024 output new; no directory move.
- R-H15 PASS with W4: difference 1 is taken up here; the part left open (why T50 differs between the groups) is recorded as open with triggers T1, T2.
- R-S1 PASS. R-S2 PASS with W1, W2.

## Non-blocking (wording; for the knowledge record)
- W1 (L18): "a reading at (N = 64, k)" is narrower than the Reading rule (L53), which is per (N, k) and holds also at (1024, 32-128). Record the L53 wording.
- W2 (L48): a converged T50 needs more than the H a solve. DF104's change from k = 64 to 250 is 0.381 (H mu), 0.350 (H a), 0.348 (Hc mu); only Hc a (0.023) has nearly stopped. Also record that theta50 equals theta_min for H (both groups) and Hc mu at k = 32, 64 of both sizes and at (64, 128): five of the ten rows are ratios of smallest Ritz values at that degree.
- W3 (L31, L64): name the producing commits beside the table (2e92ddc, DF86; b0ae430e, DF104) and the reused ASSETS rows (ASSETS.md L325, L327).
- W4 (L58): on merging, the table and items 1-2 go beside DF104, together with the pending Tb.u2.u1 submission (its "larger factor at every saved k" is then labelled N = 64), and the SUMMARY bullet for Tb.u2 (L109) points the open cause to this closure with T1 and T2.

QUOTE: bs_optimizer/theory/inbox/Tb.u2.u1.u1.md | The Tmax factor exceeds the T50 factor in nine of the ten readings.

Active note's decision text, copied for note_lint: Tb.u2.u1.u1 closes from saved output with no test of its own; audit row PASS
