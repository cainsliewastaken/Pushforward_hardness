# Tb.u7: knowledge audit (dispatcher fork of the knowledge expert, job 20261214-035545_Tb.u7_audit_2ee7)
CONTRACT: bs_optimizer/theory/inbox/Tb.u7.md, contract_md5 42454745a4f2122e33b35fb6cc7a7a0d (md5sum checked). HEAD c3f91c2. Not the author. No signature line: the verdict goes in the job's record.

## RULINGS (best_step/BEST_STEP.md, verbatim as quoted in the contract)
- "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." (§1)
- "Anything about more than one step or about the final loss." (§8, not proved)
- Obeyed: one-step line readings only; the tuned rate's end-loss origin is stated as not reached.

## First item, R-H0b: the main reading is not on record; the side finding is, and the note does not say so (BLOCK: K1, K2)
INDEX.md and ASSETS.md read whole by the expert this fork holds; later lines DF55-DF71 read at HEAD. Opened: F2, F3, F1c, DF71, DF68, records/facts/tb_mse.json, SUMMARY L32 and L104-L105, soap/SUMMARY L33, the q1.r1.m1 contract and its knowledge note, the A1-T-rootlin rev 2 head, mse-soap-0.01.json (md5 e73ed5be, matches).
- Schedule reading (items 1-5): no fact holds it for SOAP against Muon on MSE. New, from saved output.
- "F3's early MSE line is the grid cap": `active/inbox/2026-12-14_q1.r1.m1.md` already states it from the same file (audits theory, knowledge, closed pass) and plans run q1m1_line_s5 to read the uncapped optimum at k = 25-105 (not run: no done.txt line, no bso_q1m1 folder). Its knowledge note holds an OWED relabel of F3, AF1, their INDEX lines and the summaries.

## Numbers checked
- Item 2: all six rows recomputed from the json (s_line, phi, s_line x phi, capped): match. Caps at k = 5-125 confirmed; frac 1.98-51.96 at k = 25-105 confirmed.
- Item 3: 0.4808 x 0.75 = 0.361; 0.5014 / 6 = 0.084 (DF71). Items 4, 5: ratios match.

## Row
- R-H0p PASS: line optima are stand-ins read one step at a time; reference points, no ranking; nothing about R or the best step.
- R-H0b+ N/A: no estimator in a design.
- R-H2 PASS: the capped grid is named a truncation and capped rows are excluded from the reading.
- R-H11 PASS: one seed, preliminary. R-H12 PASS: json md5, DF71, commit stated not recorded.
- R-H14 PASS: first contract for this difference.
- R-H15 PASS with N2: the difference gets an account (level of eta+/eta0 against a near-equal schedule factor); the knowledge record closes the MSE half of SUMMARY L104.
- R-S1 PASS. R-S2 FAIL with K1.

## Findings
- K1 (must). Done means: "`active/inbox/2026-11-30_A1-T-rootlin-rev2_T-a.md` L3 quotes the same 2-60; knowledge to flag it there." It does not. That line says the steps lie 2-60x beyond the linearised EDGE (F2: edge_lin 59.6 at step 25), which the grid cap does not touch and F2 supports. Drop the sentence.
- K2 (must). The section "A reading found on the way" and Lookups do not cite q1.r1.m1, which already states the finding, has the run that measures what this note calls not measured, and carries the relabel as OWED. Cite it, point the correction to it (it also covers AF1's MSE s_line at steps 5-105, missing here), and do not have knowledge do it twice.
- N1 (wording). "THEORY.md:874" / "L874" is L875.
- N2 (wording, item 4). State 500 against step 505 is a near-matched schedule pair already in items 2-3 (phi 1/6 against 0.16; eta+/eta0 0.084 against 0.15); SUMMARY L104 asks about state 500, so say it there.

QUOTE: bs_optimizer/theory/inbox/Tb.u7.md | `active/inbox/2026-11-30_A1-T-rootlin-rev2_T-a.md` L3 quotes the same 2–60; knowledge to flag it there.
QUOTE: bs_optimizer/active/inbox/2026-11-30_A1-T-rootlin-rev2_T-a.md | 2–60× beyond the linearised one (F2)
QUOTE: bs_optimizer/active/inbox/2026-12-14_q1.r1.m1.md | - So F3's "0.017-0.47" and "2-60x too long" are cap values, not line optima. This corrects F3 whatever the run below gives.

## Delta audit of the revision (dispatcher fork of the knowledge expert, job 20261214-040734_Tb.u7_audit_7f15)
CONTRACT: bs_optimizer/theory/inbox/Tb.u7.md, contract_md5 c24b9e8be489991665cf0e201790b1c6 (md5sum checked). HEAD 56bc440. Not the author. No signature line: the verdict goes in the job's record.

## RULINGS (best_step/BEST_STEP.md, verbatim as quoted in the contract)
- "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." (§1): obeyed, one-state line readings only.
- "Anything about more than one step or about the final loss." (§8, not proved): obeyed, item 5 and Limits claim no sign for the tuned rate and nothing after one step.

## First item, R-H0b: as above, and now stated in the contract (PASS)
- K1 closed: "Done means" now says the A1-T-rootlin T-a L3 figure is F2's edge multiple and stands.
- K2 closed: the F3 section and Lookups cite q1.r1.m1, its unrun q1m1_line_s5 (no done.txt line, no bso_q1m1 folder at this HEAD) and its OWED relabel; this task adds nothing to that.
- N1 closed: THEORY.md L879 at HEAD is the level line.
- Checked again: items 1-5 and the capped-row statements against mse-soap-0.01.json (md5 e73ed5be) and DF71; the cited lines F3 L6, DF71 L34, closed/INDEX.md L24, q1.r1.m1 L12, q1.r1.m1_knowledge.md L35, diag.py L113.

## Row
R-H0p PASS (whole contract), R-H0b+ N/A, R-H2 PASS, R-H11 PASS, R-H12 PASS, R-H14 PASS, R-H15 PASS, R-S1 PASS, R-S2 PASS.

## Wording (never blocks)
- W1. Item 5: 1.6257 / 1.5 = 1.08; 1.09 comes from the rounded 1.63.
- W2 (for the knowledge merge, not the contract). knowledge/SUMMARY.md L105 says "no task reads the MSE side"; the merge of this note replaces that sentence, keeps the difference of the two levels named as not derived, and pairs state 500 with step 505 (eta+/eta0 0.084 against 0.15, schedule factor 1/6 against 0.16).

QUOTE: bs_optimizer/theory/inbox/Tb.u7.md | cites F2's multiple of the linearised edge, not a line optimum; it stands.
QUOTE: bs_optimizer/theory/inbox/Tb.u7.md | The relabel of F3, AF1, their INDEX lines and the summaries is q1.r1.m1's OWED line

## Verdict
VERDICT: PASS
