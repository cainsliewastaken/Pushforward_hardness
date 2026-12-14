# Tb.u3: closed audit (dispatcher fork of the closed expert, job 20261214-033420_Tb.u3_audit_ecf3, HEAD fadde5f; repo at 60346bb when written)
CONTRACT: bs_optimizer/theory/inbox/Tb.u3.md
contract_md5 c7af0a49b1e04907af1a46176613fc25 (md5sum checked). Not the author. No signature line: the verdict goes in the job's record.

## RULINGS (best_step/BEST_STEP.md, verbatim as quoted in the contract)
- "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." (§1): obeyed; only line optima read at one state are used.
- "Anything about more than one step or about the final loss." (§8, not proved): obeyed; why the tuned rate sits where it does is left unexplained.

DECISION: whether to open a design or why task on SOAP's late short steps against Muon, or to close difference 4

## First item, R-H0c: the same question is already answered, by Tb.u5 (FAIL)
- Tb.u5 (`theory/inbox/Tb.u5.md`) asks the same question from the same A5 json and DF70 by the same identity. Its active, closed and knowledge audits passed; it is merged as Proposition 5.12b (`theory/THEORY.md` L662-L671, commit a25e26e) with its readings submitted in `knowledge/inbox/2026-12-14_0348_theory_Tb.u5.md`. `records/facts/tb_ce.json` opens the question as Tb.u5.
- That submission already carries what only Tb.u3 held: median s_A by window (per seed) and the matched-position SOAP/Muon ratios (1.9-2.2 and 2.4-4.5). Nothing is left for Tb.u3 to add.
- The identity and the SOAP reading are older still: A5 contract v2 (`active/inbox/2026-11-29_1800_worker_A5-contract-v2.md` L30-L47; rate 0.02, seed 5). "closed: not_tried" (L24) holds for the Muon comparison only.
- closed/INDEX.md: no row closes this question or holds it; A3 (Adam) is a different optimizer. A5:q1 closes no direction about tail steps or the schedule.

## Numbers (recomputed, CPU, seconds; no run)
The five input md5s match (85436eb1, 0ab8f6ba, 32c2adc6, 03f44fd9, afd2ca76). The six SOAP windows (30 checkpoints each), the Muon s_line values and call rates, the matched ratios and s_A x edge_lin on the rows from step 495 (0.049-0.215) reproduce. The block is for duplication, not for the numbers.

## Row
- R-H9 N/A: no direction moves to closed/ and no optimizer or schedule line is closed; the unit is closed as a duplicate.
- R-H14 PASS: no move of an existing item.
- R-H5 FAIL: finding 1.
- R-H1 PASS: line optima are named stand-ins, never called best; linearised edge labelled not R.
- R-H3 PASS: one step at one state.
- R-H4 PASS: published SOAP and Muon as reference points, no ranking.
- R-H11 PASS with finding 3: preliminary and seed counts are in Limits.

## Findings
1. MUST. Duplicate of Tb.u5, which is signed and merged. Close Tb.u3 as a duplicate, with no revision or further audit of its content.
2. L24: name A5 contract v2 as prior work on the identity and the SOAP reading.
3. L57: answer 2 rests on Muon seed 5 at two states; "preliminary, 1 seed" belongs with it wherever it is quoted.

Closed role's upkeep, not done by this job (outside its write set): closed/INDEX.md lines for Tb.u3 (duplicate of Tb.u5) and for Tb.u5's answer (triggers T1, T2; level difference unexplained).

QUOTE: bs_optimizer/theory/inbox/Tb.u3.md | R-H0c closed: not_tried. No entry of closed/ asks it.
QUOTE: bs_optimizer/theory/THEORY.md | Task Tb.u5 (signed derivation `theory/inbox/Tb.u5.md`, md5 3351ba2c; audits active, closed, knowledge PASS)
QUOTE: bs_optimizer/active/inbox/2026-11-29_1800_worker_A5-contract-v2.md | the linear decay crosses below it near step 500

## Verdict
R-H0c: DONE_BEFORE (Tb.u5)
VERDICT: BLOCK

## Delta audit of the closure revision, contract_md5 557486f9633d3567586fd11c91f513a6 (job 20261214-035352_Tb.u3_audit_ded8, HEAD 7a9fdc3)
CONTRACT: bs_optimizer/theory/inbox/Tb.u3.md (md5sum checked). Not the author. No signature line: the verdict goes in the job's record.

RULINGS (best_step/BEST_STEP.md, verbatim as quoted in the unit drafts): "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." (§1): obeyed, the unit states no result. "Anything about more than one step or about the final loss." (§8, not proved): obeyed.

First item, R-H0c PASS: DONE_BEFORE (Tb.u5), and the unit now says so. It closes as a duplicate with no run, no code and no number of its own, which is what the must finding above asked for.

Checked: records/facts/tb_ce.json L75 opens Tb.u5; theory/THEORY.md L665, L666, L669 (Proposition 5.12b, identity, decision and triggers); the three records of the earlier draft (audit_{active,closed,knowledge}_c7af0a49.json) are "block" for duplication; the three records of Tb.u5 are "pass"; knowledge/inbox/2026-12-14_0348_theory_Tb.u5.md L14 (median s_A by window) and L31 (matched-position ratios); the replaced draft at commit 8a08834 has md5 c7af0a49b1e04907af1a46176613fc25.

Row
- R-H9 PASS: retirement of a duplicate unit, not a research closure; no direction, optimizer or schedule line is closed, and Tb.u5 keeps its own revive triggers.
- R-H14 PASS: no existing item moves.
- R-H5 PASS: the duplicate is named and nothing from it is remade.
- R-H1, R-H3, R-H4 N/A: no estimator, truncation or baseline.
- R-H11 PASS: no claim of its own; the carried readings keep their labels in the Tb.u5 submission.

Closed role's upkeep, outside this job's write set (not defects of the unit)
- closed/INDEX.md has no line for Tb.u3 (retired, duplicate of Tb.u5) or for Tb.u5's answer (triggers T1, T2).
- Tb.u5's open level difference (eta-dagger/eta0, SOAP against Muon, and its fall over the run) is recorded in THEORY.md L875 and the Tb.u5 submission but has no carrier task; check it when the knowledge role marks the SUMMARY bullet.

QUOTE: bs_optimizer/theory/inbox/Tb.u3.md | Result: taken by Tb.u5: no measurement and no design change
QUOTE: bs_optimizer/theory/THEORY.md | Task Tb.u5 (signed derivation `theory/inbox/Tb.u5.md`, md5 3351ba2c; audits active, closed, knowledge PASS)

## Verdict
R-H0c: DONE_BEFORE (Tb.u5)
VERDICT: PASS

DECISION: whether SOAP's late short CE steps against Muon call for a measurement or a design change (taken by Tb.u5: neither)
