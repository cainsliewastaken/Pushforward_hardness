# Proposal: merge the theory fact submissions of 2026-12-14 waiting in knowledge/inbox (knowledge, propose_next)

Job 20261214-042212_NONE_propose_next_a060, HEAD d8819aa. No run, no design, no compute. Not audited.

## Why (decision value)
Next decision: what knowledge/ tells the next contract on the line-scale order (R23), SOAP's late short steps against Muon, and Muon's aux rate, so that none of the signed derivations is asked again (R-H0b reads INDEX.md whole). Precision: exact (text and numbers verbatim from the submissions and their saved sources). Effort: small to medium (text only, eight files).

## What is wrong
- Each file below has at most an `index_row` job, which writes a description cell. None is named in a file of `knowledge/facts/`, `knowledge/history/` or `records/facts/`, and no pending or running knowledge job merges them.
- `knowledge/INDEX.md`, `knowledge/SUMMARY.md` and `knowledge/designs/SUMMARY.md` have no mention of Tb.u3–u7, LSORD.u1, LSORD.u2 or Proposition 5.12 (grep, HEAD d8819aa).
- A3, the open item of this job, needs nothing: closed on the owner's decision (closed/INDEX.md, row A3).

## Work (follow-up job; files in `knowledge/inbox/`, names start `2026-12-14_`)

| submission | what the merge does, as the submission asks (each still checked against its source) |
|---|---|
| `0300_theory_D4.u1-merge` | add to DF64 the pointer to THEORY.md, "Corollary of Proposition 5.10"; no new fact |
| `0345_theory_LSORD.u2` | fact or NOT-NEW; its "Unexplained differences" edit |
| `0348_theory_Tb.u5` | fact or NOT-NEW; SOAP-late-against-Muon bullet: `COVERED: Tb.u5` for the sign only, items 1–2 named open |
| `0355_theory_Tb.u4` | fact or NOT-NEW; the two Muon aux-rate bullets stay REQUESTED, add "Tb.u4: deferred with triggers T1–T3" |
| `0359_theory_LSORD.u1` | fact or NOT-NEW; R23 bullet: several-step effect decided from DF49, cause named open |
| `0407_theory_Tb.u3` | no fact (duplicate of Tb.u5) |
| `0414_theory_Tb.u7` | fact or NOT-NEW; same bullet as Tb.u5: MSE side `COVERED: Tb.u7` for the sign only, items 1–2 named open |
| `0422_theory_P7i2.u1` | no fact, no INDEX line (duplicate of P7i2.m1) |

A new fact takes the next free id after DF72, one INDEX.md line, and an ASSETS.md row for any reusable product. A submission that only interprets saved output adds no new measurement: record that with `NOT-NEW: <id> | <reason>` or label the fact as a derivation. Run `bench/check_summaries.py`, then move the merged files to `knowledge/inbox/merged/`, `2026-12-14_0403_propose-next_knowledge.md` included (its edits are in: commits d4b84c9 and 408417f).

PROPOSE: followup | NONE | merge the theory fact submissions of 2026-12-14 (D4.u1, LSORD.u1, LSORD.u2, Tb.u3, Tb.u4, Tb.u5, Tb.u7, P7i2.u1) into knowledge facts, INDEX and the Unexplained-differences bullets | bs_optimizer/knowledge/inbox/2026-12-14_0422_propose-next_knowledge.md
