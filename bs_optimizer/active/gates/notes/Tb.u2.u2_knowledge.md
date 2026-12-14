# Tb.u2.u2: knowledge audit (dispatcher fork of the knowledge expert, job 20261214-102658_Tb.u2.u2_audit_b112, HEAD d960c0cc), 2026-12-14
CONTRACT: bs_optimizer/theory/inbox/Tb.u2.u2.md, contract_md5 768d3f99e177e63a32902ed3539266e9 (md5sum checked). Not the author. No signature line: the verdict goes in the job's record.

## RULINGS (BEST_STEP, verbatim as quoted in the contract)
- "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." (§1)
- "Anything about more than one step or about the final loss." (§8, not proved)
- Obeyed: everything is labelled order-1, one state per loss, a stand-in; a Ritz value at degree k is labelled a truncation; nothing is said about training or the end loss.

## First item, R-H0b: the split is not already a fact; no run is asked for (PASS)
DF86, DF90, records/facts/tb_u2_mse64.json, the SUMMARY bullet (L107) and the ASSETS rows of bso_Tbu2 (L318, L319) opened; facts grepped for theta50 / theta_max (DF90 only).
- DF90 holds the MSE theta_max and q and says q isolates no property; DF86 holds h. No fact holds theta50 of either solve, theta_max of the CE solves, or the split q = F1 x F2 x F3. New arithmetic on two existing products; nothing is remade.
- Recomputed from the two results.json files (md5 d4ba40c4... and b6e14ade..., both match the contract): every table entry, F1, F2, q, the F2 ranges over k = 32-1000, theta_max constant over k = 32-1000 in all solves, Hc mu theta50 = theta_min at k <= 128, F1 = 1/8.6 and 1/20 for the aux group. All reproduce; F1 x F2 x F3 = q to 4e-16.

## Row
- R-H0p PASS: q and its factors are readings of Ritz values of stand-in operators; Hc is named a diagnostic operator and the factors "not a decomposition of cause"; Muon is a reference, no ranking.
- R-H0b+ N/A: no estimator.
- R-H2 PASS: theta_max is read as lambda_max only as a converged reading, not a bound from above.
- R-H11 PASS: table, F3 and item 4 labelled 1 seed, one state per loss, N = 64, preliminary, post hoc.
- R-H12 PASS with W1: run folders, result files and md5s are named.
- R-H14 PASS: opened from the record's difference 1; no directory move.
- R-H15 PASS with W2: the open part (why the CE pair's lambda_max is larger) is recorded as open with revive triggers T1, T2.
- R-S1 PASS. R-S2 PASS with W3, W4.

## Non-blocking (wording)
- W1 (L38): name the producing commits (ce64 2e92ddc, DF86; mse64 904f3e38, DF90) and the reused ASSETS rows L318, L319.
- W2 (L66): Done means should also have the SUMMARY bullet at knowledge/SUMMARY.md L107 carry the open part with T1 and T2, so it is not reopened without a new fact.
- W3 (L39): 1/F3 is 106.8 from the files (the contract prints 106.7).
- W4 (L32, L53): the CE solve's metric is the centring matrix, not the identity that MSE uses (L32 defines M as the MSE solve; "unit output metric" holds for Hc only up to the constant direction).

QUOTE: bs_optimizer/theory/inbox/Tb.u2.u2.md | The split of q into the three factors below is in no fact.

Active note's decision text, copied for note_lint: Tb.u2.u2 closes from saved output with no run; audit row PASS
