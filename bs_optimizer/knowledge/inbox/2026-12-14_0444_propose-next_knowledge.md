# Proposal: merge the theory fact submissions of 2026-12-14, one item per submission (knowledge, propose_next)

Job 20261214-044429_NONE_propose_next_b665, HEAD 903d6b0. No run, no design, no compute. Not audited.

## Why (decision value)
Next decision: what knowledge/ tells the next contract on the line-scale order, on SOAP's late short steps against Muon, and on Muon's aux rate, so that no signed derivation is asked again (R-H0b reads INDEX.md whole). Precision: text and numbers as in the submissions and their saved sources. Effort: small to medium (text only).

## Why the earlier proposal did not do it
- `2026-12-14_0422_propose-next_knowledge.md` asked for this merge.
- Its followup job (20261214-042438_NONE_followup_8600) filed one `owed` item whose `item` is the proposal file.
- The fact job (20261214-042741_NONE_fact_8db3) therefore recorded the proposal itself and answered NOT-A-RESULT. No submission was merged.
- The inbox source in `node/swarm/sources.py` (`src_inbox`) makes only `index_row` jobs, so it does not merge them either.

## What the followup job should file
One `owed` outbound item per submission below, with `item` set to the submission file (not this proposal) and `target` set to `bs_optimizer/knowledge/`, so that each fact job reads that submission as its item. All files are in `bs_optimizer/knowledge/inbox/`.

| item | what the fact job does, as the submission asks (checked against its source) |
|---|---|
| `2026-12-14_0300_theory_D4.u1-merge.md` | add to DF64 the pointer to THEORY.md, "Corollary of Proposition 5.10"; no new fact |
| `2026-12-14_0345_theory_LSORD.u2.md` | fact or NOT-NEW; its "Unexplained differences" edit |
| `2026-12-14_0348_theory_Tb.u5.md` | fact or NOT-NEW; SOAP-late-against-Muon bullet |
| `2026-12-14_0355_theory_Tb.u4.md` | fact or NOT-NEW; Muon aux-rate bullets |
| `2026-12-14_0359_theory_LSORD.u1.md` | fact or NOT-NEW; line-scale order bullet |
| `2026-12-14_0407_theory_Tb.u3.md` | no fact (duplicate of Tb.u5) |
| `2026-12-14_0414_theory_Tb.u7.md` | fact or NOT-NEW; same bullet as Tb.u5, MSE side |
| `2026-12-14_0422_theory_P7i2.u1.md` | no fact, no INDEX line (duplicate of P7i2.m1) |

Order: Tb.u5 before Tb.u7 and Tb.u3, since the three share one bullet. After its merge each file moves to `knowledge/inbox/merged/`; `2026-12-14_0422_propose-next_knowledge.md` and this file move with the last one.

A3, the open item of this job, needs nothing: closed on the owner's decision (`closed/INDEX.md`, row A3).
