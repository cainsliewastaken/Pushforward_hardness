# CAPEST: knowledge audit (job 20261214-010201_CAPEST_audit_912f; HEAD 56e5de5)

Contract: `bs_optimizer/active/inbox/2026-12-14_0047_propose-next_active.md`, contract_md5 8182c5321c74be9a31d3049259fbc39d.

## RULINGS (BEST_STEP, verbatim)
- L21: "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." Obeyed: 1/r_lin is a computed estimate of ρ, labelled.
- L191 (§8): "Anything about more than one step or about the final loss." Obeyed: no such claim.

## First item: R-H0b (already measured, made or planned?) — FAIL
The run's whole product is saved. `$SCRATCH/hn_logs/bso_P1_rough/summary.log` (md5 f2bdc327…, the run of F21, 6166b2f) and `summary.json` (md5 a85740af…, tables "loss=ce dir=soap" and others) hold, per loss and direction, n, min, median, max and the counts out of [1/2, 2] for r_lin and k24:

| summary.log row | n | min | median | max | out |
|---|---|---|---|---|---|
| CE, dir=soap, r_lin (L73) | 20 | 1.017 | 1.171 | 1.345 | 0 |
| CE, dir=gn, r_lin (L68) | 20 | 1.04 | 1.107 | 2.036 | 1 |
| CE, all, r_lin (L8) | 40 | 1.017 | 1.158 | 2.036 | 1 |

The one CE point out is `ce.log` L29: k = 10, j = 12, gn, ×2.04.

- The contract's L18 ("which direction holds the one CE point is not recorded") and L24 ("Open: ...") are wrong. F21 does not carry the CE split; the run folder does. The proposer read `points.jsonl` records, not the summary beside them.
- The check of L31 (pooled CE = 1.158, 2.036, 1 of 40) already holds on L8. Rule A of L32 applies to L73: 20 of 20 in [1/2, 2].
- CAPEST_split would remake it. The extra items (each out point's 1/r_lin and ρ̂32, the unit-step disagreement count) are not decision terms (L34), so they do not change the answer.
- PREDICT soap_ce_out 0..0 (L37) is of a value saved on 2026-11-30, so it is not a prediction. The rule was written after the value was on disk; a revision must not call it fixed before the data.
- Fix: no run. State the split from summary.log, apply the rule, label 1 seed, one rate, preliminary.

Knowledge's own gap: F21 gives CE pooled only and the ASSETS row of `bso_P1_rough/` says "ratio readings". The CE per-direction rows belong in F21 (not the contract's to fix).

## R-H0 (Needed? block)
Present; its R-H0b answer is wrong (above). FAIL.

## Row
- R-H0p (on this row): PASS. Cap stays the edge of R; only the estimate and its cost are chosen; r_lin is never called R.
- R-H0b+: PASS. F21, F10 (linearised 0.396 against ρ̂32 2.447 at SOAP's CE θ_150 step) and F12 (ratio 0.99 / 1.03 there) agree with the saved CE SOAP range.
- Facts: L19 "F21 is the first measurement of its ratio to the order-32 estimate" is wrong: F12 (CE θ_150, on D) and F2 (order 8) predate it. Wording.
- Numbers: 116.47, 13.14, 10.14, 161.47, 58.14 (L14) are not printed in THEORY.md §5.11b, which gives S + 3β_u + n + c_R and 161.4. 116.47 is in `theory/inbox/2026-12-14_0039_propose-next_theory.md` (unmerged). The others are arithmetic from the formula at S = 4.136; say so. Wording.
- R-H2: PASS (estimates labelled; ρ̂32 has no error bound, KG3, stated at L49).
- R-H11: PASS (L41: one seed, one rate, preliminary).
- R-H12: the run folder is named; its commit 6166b2f is not. Wording.
- R-H14: PASS (new item; no earlier move).
- R-H15: N/A (no optimizer difference).
- R-S1, R-S2: PASS (limits at L40–45).

Narrowing closed/SUMMARY L36 is the closed role's call.

QUOTE: bs_optimizer/active/inbox/2026-12-14_0047_propose-next_active.md | so which direction holds the one CE point is not recorded

VERDICT: BLOCK
contract_md5: 8182c5321c74be9a31d3049259fbc39d
