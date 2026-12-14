# Tb.u3: active audit (dispatcher fork of the active expert, job 20261214-033420_Tb.u3_audit_94ce, 2026-12-14), HEAD fadde5f
CONTRACT: bs_optimizer/theory/inbox/Tb.u3.md
contract_md5 c7af0a49b1e04907af1a46176613fc25 (md5sum checked). Active row only, not the consolidated verdict.

RULINGS (best_step/BEST_STEP.md, verbatim as quoted in the contract)
- "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." (§1)
- "Anything about more than one step or about the final loss." (§8, not proved)

DECISION: whether to open a design or why task on SOAP's late short steps against Muon, or to close difference 4

Checked: md5 of the five inputs (85436eb1, 0ab8f6ba, 32c2adc6, 03f44fd9, afd2ca76, match). SOAP table recomputed from the three A5 json (180 rows): all six window medians, ranges and median s_A agree; s_A x edge_lin on the 33 rows from step 495 is 0.049 to 0.215, agrees. The matched-step ratios and the Muon rows were not recomputed here. CPU only, no GPU, no run.

## Rows
- Decision value (R-H00): the decision is real, but it is the same decision Tb.u5 takes from the same saved outputs; this unit adds no second decision.
- R-H0a PASS.
- R-H0b FAIL: finding 1.
- R-H0c: inaccurate, finding 2.
- R-H5 FAIL: finding 1.
- R-H6 PASS: the answer proposes no schedule multiple as a design's scale; s* is read at the state.
- R-H8 N/A: saved values read while drafting, and the contract says so.
- R-H10, R-H13 N/A: no run.
- R-H14 PASS: no move of an existing item.
- R-S3 FAIL while two units are open on one question; finding 1 clears it.

## Findings
1. MUST. Duplicate. records/facts/tb_ce.json (committed, 30f65c4) holds three differences and opens this question as difference 2, task Tb.u5. theory/inbox/Tb.u5.md answers it from the same A5 json and DF70 by the same identity. This unit cites a "difference 4" (L3, L59, L71) that the committed record does not have, and does not name Tb.u5. That this unit was committed first (8a08834, before 746e2e8) does not matter: the record names the task. Fix: close Tb.u3 as a duplicate of Tb.u5, with no further revision or audit of its content; Tb.u5 takes over what only this unit holds (median s_A by window, L35-L42; the matched-step SOAP/Muon ratios 1.9-2.2 near step 150 and 2.4-4.5 near step 500, L53).
2. L24 "closed: not_tried. No entry of closed/ asks it": A5 contract v2 L47 already reads, for SOAP, that the line-optimal rate falls slowly and the linear decay crosses below it near step 500. Answer 1 restates that on the tuned 3-seed run. No closed direction is reopened; the same correction is asked of Tb.u5 by its closed audit.
3. Answer 2 (L57) rests on Muon seed 5 at two states; "preliminary, 1 seed" belongs in the answer. Applies to whatever is carried into Tb.u5.

ROW: BLOCK
QUOTE: bs_optimizer/records/facts/tb_ce.json | "opened": "Tb.u5"
QUOTE: bs_optimizer/theory/inbox/Tb.u3.md | Signed, the task closes as decided from the saved outputs
QUOTE: bs_optimizer/active/inbox/2026-11-29_1800_worker_A5-contract-v2.md | the linear decay crosses below it near step 500

# Tb.u3: active audit of the closure revision (dispatcher fork of the active expert, job 20261214-035352_Tb.u3_audit_ed44, 2026-12-14), HEAD 7a9fdc3
CONTRACT: bs_optimizer/theory/inbox/Tb.u3.md
contract_md5 557486f9633d3567586fd11c91f513a6 (md5sum checked). Active row only, not the consolidated verdict.

RULINGS (best_step/BEST_STEP.md, as quoted above)
- "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." (§1)
- "Anything about more than one step or about the final loss." (§8, not proved)

DECISION: whether SOAP's late short CE steps against Muon call for a measurement or a design change (taken by Tb.u5: neither)

Checked: THEORY.md L665 (Proposition 5.12b), L666 (identity), L669 (decision); records/facts/tb_ce.json L75 (opened Tb.u5); the Tb.u5 knowledge submission L14 (median s_A by window, per seed), L27, L31 (matched-position ratios 1.9-2.2 and 2.4-4.5), L42; Tb.u5.md md5 3351ba2c; closed/INDEX.md has no Tb row. All citations hold. No run, no number recomputed (the stub adds none).

## Rows
- R-H00 PASS: the decision is named and is already taken; this unit takes no second one.
- R-H0a, R-H0b, R-H0c PASS: answered by Proposition 5.12b and its knowledge submission; no closed entry asks it.
- R-H5 PASS: the duplicate is closed, which was the must finding on md5 c7af0a49.
- R-H6, R-H8, R-H10, R-H13 N/A: no design, forecast or run.
- R-H14 PASS: what only the draft held is carried into the Tb.u5 submission; the one item not carried (steps 5-95) is named and no decision uses it.
- R-S3 PASS: one unit left on this question.

## Remarks (not blocking)
- L19 repeats the matched ratios without their label; they are preliminary (Muon 1 seed, two states) as the Tb.u5 submission L5 says, and are quoted from there, not from this stub.
- Upkeep outside this unit: closed/INDEX.md lines for Tb.u3 and Tb.u5 (closed role); the knowledge/SUMMARY.md bullet (Tb.u5 submission L40).

ROW: PASS
QUOTE: bs_optimizer/theory/inbox/Tb.u3.md | # Tb.u3: CLOSED as a duplicate of Tb.u5
QUOTE: bs_optimizer/records/facts/tb_ce.json | "opened": "Tb.u5"
QUOTE: bs_optimizer/knowledge/inbox/2026-12-14_0348_theory_Tb.u5.md | Tb.u3 asks the same question from the same files: duplicate of Tb.u5
