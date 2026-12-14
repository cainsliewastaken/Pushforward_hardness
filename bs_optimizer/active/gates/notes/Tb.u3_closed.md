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
