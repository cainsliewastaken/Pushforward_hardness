# Tb.u3 knowledge audit, contract_md5 c7af0a49b1e04907af1a46176613fc25 (job 20261214-033420_Tb.u3_audit_b271, HEAD fadde5f)

## RULINGS (best_step/BEST_STEP.md, verbatim as quoted in the unit)
- "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." (§1)
- "Anything about more than one step or about the final loss." (§8, not proved)
- Obeyed: one step at one state on a given direction; nothing is claimed about which rate or schedule ends lower.

## First item, R-H0b: the same question is already a second contract, which the unit does not name (FAIL)
INDEX.md and ASSETS.md read whole by the expert this fork holds. Opened: F3, F16, F17, DF59, DF70, records/facts/tb_ce.json (HEAD and the quarantined earlier copy), theory/inbox/Tb.u5.md, dbg_a5_f3log/out.txt, the three A5 json and the two Tb results.json.
- Tb.u5 (theory/inbox/Tb.u5.md, drafted by job 20261214-033139) asks the same question from the same saved outputs by the same identity and leaves the same record line. The committed record tb_ce.json opens it as difference 2 (`"opened": "Tb.u5"`); that record has three differences and no difference 4. Tb.u3 comes from "difference 4" of the earlier copy of the record, which was quarantined and not committed. Two contracts needing one product share one run: one of the two must be closed. Tb.u3 is the one the committed record does not open.
- Saved already, not named: `$SCRATCH/hn_logs/dbg_a5_f3log/out.txt` (input of DF59; md5 of its source log c65f843c) has the column eta_line/eta0 = decay x s_line at rate 0.02, seed 5, 30 checkpoints (0.3017 at 505, 0.3905 at 565). This is s-tilde; it agrees with the unit's answer 1. "No fact reports it" is right for facts, not for saved outputs.

## Checks of the numbers (all reproduce)
- md5 of the five inputs match (85436eb1, 0ab8f6ba, 32c2adc6, 03f44fd9, afd2ca76).
- SOAP table: all six windows (30 rows each) reproduce: s-tilde median and range, median s_A.
- Muon: s_line 0.3522 / 0.5287, lr_M_call 0.03 / 0.00666..., dec 0.75 / 0.1667; DF70 agrees. F16 k_x = 495 on all three seeds.
- Matched ratios 1.9-2.2 and 2.4-4.5 reproduce; s_A x edge_lin on the 33 rows from step 495 is 0.049-0.215. F3's 1.9 and 6.51 times 0.16 and 0.06 give 0.30 and 0.39.

## Row
- R-H0b+ N/A: no estimator is designed.
- R-H2 PASS: s-tilde, s_line, s_A and the linearised edge (labelled "not R") each named for what they are.
- R-H11 PASS with W2: "Preliminary" and the seed counts are in Limits.
- R-H12 PASS with W3: run folders and md5s named.
- R-H14 PASS: new item; no move.
- R-H15 FAIL with R-H0b: the difference would be covered twice. See W4 for the knowledge page.
- R-S1 PASS. R-S2: see W2.

## Required fix (must)
1. Close Tb.u3 as a duplicate of Tb.u5 (or drop Tb.u5 and re-point tb_ce.json's difference 2 to Tb.u3). Carry into the one that stays what only the other has (here: median s_A by window, the matched-schedule ratios).

## Not blocking
- W1: cite dbg_a5_f3log/out.txt (DF59's input) as the rate-0.02 reading of s-tilde.
- W2: answer 2 ("not a late-phase difference in kind", "about 2 times ... 2-4 times") rests on Muon seed 5 at two states; say preliminary, 1 seed, in the answer itself. Tb.u5 says 2.5 to 3.5 for a related factor; the record should carry one.
- W3: name the commits of the runs (A5 ac220ff, F16; tb_ce 8456779, DF70).
- W4 (knowledge's own page, not the unit's defect): knowledge/SUMMARY.md's bullet for this difference still ends REQUESTED on R16, which asks about Adam only; it should end COVERED with the surviving task id.

QUOTE: bs_optimizer/theory/inbox/Tb.u3.md | Signed, the task closes as decided from the saved outputs
QUOTE: bs_optimizer/theory/inbox/Tb.u5.md | Closed as decided: the difference is the decay schedule against each optimizer's line-optimal rate

## Delta audit of the closure revision, contract_md5 557486f9633d3567586fd11c91f513a6 (job 20261214-035352_Tb.u3_audit_eef1, HEAD 7a9fdc3)

RULINGS (best_step/BEST_STEP.md, verbatim as quoted in the unit drafts): "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." (§1); "Anything about more than one step or about the final loss." (§8). Obeyed: the revision states no new quantity.

R-H0b (first item) PASS: the earlier must finding is met. The unit is closed as a duplicate of Tb.u5, which the committed record opens (records/facts/tb_ce.json L75), and it runs nothing and makes no product.

Checked against the files: theory/THEORY.md L665 (Proposition 5.12b), L666 (identity), L669 (decision); theory/inbox/Tb.u5.md audits active, closed, knowledge "pass"; knowledge/inbox/2026-12-14_0348_theory_Tb.u5.md L14-L16 (median s_A column, per seed), L31 (matched-position ratios 1.9-2.2 and 2.4-4.5, "from Tb.u3"); draft 8a08834 L37 (the steps 5-95 window, not carried, as the unit says).

Row: R-H0p PASS (no option or reading claims anything of R or the best step). R-H0b+ N/A (no estimator). R-H2 PASS (each quantity keeps its name). R-H11 PASS (no claim of its own; labels travel with the Tb.u5 submission, "preliminary", "1 seed"). R-H12 PASS (no number entered beyond the ratios, traced to the Tb.u5 submission, which names run folders and commits). R-H14 PASS (closing an unrun duplicate after a failed audit; no return to an earlier directory). R-H15 PASS (the difference is now carried once, by Tb.u5). R-S1 PASS. R-S2 PASS with W1.

Not blocking
- W1: "What the draft held that Tb.u5 did not" is not the whole list: the draft also had the pooled s-tilde ranges [min, max], the rate-0.02 division of F3 (s-tilde 0.30, 0.39) and the linearised-edge reading s_A x edge_lin 0.05-0.22 from step 495. None is used by a decision; the last is recoverable from the three A5 json (field edge_lin). The unit's "nothing else of the draft is to be cited" keeps them out of the record.
- W2 (knowledge's own page): knowledge/SUMMARY.md L104, this difference's bullet, is updated to COVERED: Tb.u5 when the knowledge role merges the Tb.u5 submission; its two open items (the level of eta-dagger/eta0 and why it falls; where the tuned rate sits) stay named there.

QUOTE: bs_optimizer/theory/inbox/Tb.u3.md | Same question, same saved output and same identity as Tb.u5
VERDICT: PASS
DECISION: whether SOAP's late short CE steps against Muon call for a measurement or a design change (taken by Tb.u5: neither)
DECISION: whether SOAP's late short CE steps against Muon call for a measurement or a design change (taken by Tb.u5: neither)
