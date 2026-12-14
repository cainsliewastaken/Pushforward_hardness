# Tb.u2.u1: knowledge audit (dispatcher fork of the knowledge expert, job 20261214-064353_Tb.u2.u1_audit_c365, HEAD 7c4dde39), 2026-12-14
CONTRACT: bs_optimizer/theory/inbox/Tb.u2.u1.md, contract_md5 aeffbe9f72424a26294d90c4ed124941 (md5sum checked). Not the author. No signature line: the verdict goes in the job's record.

## RULINGS (BEST_STEP, verbatim as quoted in the contract)
- "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." (§1)
- "Anything about more than one step or about the final loss." (§8, not proved)
- Obeyed: everything is labelled order-1, one state, a stand-in; a Ritz value at degree k is labelled a truncation; nothing is said about training or the end loss.

## First item, R-H0b: the reading is not already a fact; no run is asked for (PASS)
INDEX.md read whole at HEAD (DF1-DF88); ASSETS.md held by the expert, its Tbu2 row (L316) re-read; DF86, DF28 and records/facts/tb_u2_ce64.json opened.
- DF86 holds rho50, h at k = 250 and 1000 and Delta to 1000. No fact holds theta50 or theta_max, the split h = (theta50 ratio) / (theta_max ratio), or h at k = 64, 128, 500. The split is new arithmetic on the existing product (ASSETS L316, bso_Tbu2/ce64/results.json); nothing is remade.
- Every table entry recomputed from results.json (md5 d4ba40c4c0122e867d03bc5526c9bd8b, matches the contract): Delta, theta50, theta_max (constant over k = 32-1000 in all four solves), theta50 ratios, h; items 4 and 5 (8.25 = 4.60 x 1.80; 12.2 = 4.60 x 2.65; 5.4 times); item 6's rho50. All reproduce. The larger factor is the theta_max ratio at every k from 64 to 1000.
- tb_u2_mse64, which item 6 calls planned, has since run (done.txt exit=0 ending 06:45:59, after the draft job began; bso_Tbu2/mse64/results.json md5 b6e14ade1fc30ee680b12abcf02032a0, complete, checks_failed empty). No fact or RUNS row yet. The contract rests nothing on it and its decision does not read it (W1).

## Row
- R-H0p PASS: rho50 is read as a ratio of two Ritz readings, Hc as a diagnostic operator and another problem; no theory object is taken for a design choice or a stand-in for the theory's quantity; Muon is a reference, no ranking.
- R-H0b+ N/A: no estimator.
- R-H2 PASS: theta50, theta_max and h are named; no value is read as converged or as a bound on the converged value (items 2 and 5).
- R-H11 PASS: table and items 4-5 labelled 1 seed, one state, N = 64, preliminary, post hoc.
- R-H12 PASS with W2: run folder, results file and md5 are named.
- R-H14 PASS: opened from the quarantined record's difference 2; no directory move.
- R-H15 PASS with W3: the open part (cause of the small Ritz values, why the two blocks' top values differ) is recorded as open with revive triggers T1, T2.
- R-S1 PASS. R-S2 PASS with W4.

## Non-blocking (wording)
- W1 (L52): tb_u2_mse64 has run; say "has run, not yet a fact" instead of "planned". The ratio is arithmetic on two saved files, as written.
- W2 (L33, L67): name the producing commit of the table's run (2e92ddc, DF86) and the reused ASSETS row (ASSETS.md L316).
- W3 (L60-L61): Done means should also have the knowledge SUMMARY bullet (L107, COVERED: Tb.u2) point the open part to this closure with T1 and T2, so it is not reopened without a new fact.
- W4 (L31): "neither is a converged value" is stronger than the file shows for the Hc aux solve (Delta 0.024851 at 500 and 0.024871 at 1000, residual 0.0028). No reading uses it.

QUOTE: bs_optimizer/theory/inbox/Tb.u2.u1.md | The absolute θ50 and θ_max of the two arms are in the saved output and in no fact.

Active note's decision text, copied for note_lint: Tb.u2.u1 closes from saved output with no test of its own; audit row PASS
