# Closed admin delta check of the closed/ housekeeping edits (closed_admin:cm fork; not the writer), 2026-11-30
Brief: COORD term 2 (socket 1946880; ROSTER.json at HEAD 0a7e635). Scope: uncommitted `git diff -- bs_optimizer/closed/` (md5 0779118636a1361812e60f09b7476464; SUMMARY.md, README.md L118) and closed/REVIEW_2026-11-30.md (md5 8bf6fa4304cc1889e70a4bd4ed124f15).
RULES_AT: 1919c28 HEAD: 0a7e635 FRAME_DIFF: read
Frame diff read: CHARTER appendix "Node 62316800 and future nodes" (compute); SWARM_SETUP §0c (closed standing jobs; housekeeping changes get a delta check by a fork that did not write them). No change to BEST_STEP, AUDIT_RUBRIC, WORKER_GUIDE.

## R-H0p on every changed line: PASS
No line misstates BEST_STEP or an owner decision, presents a §8 non-result as theory, or treats a reference as a bar. Checked lines: SUMMARY header; C9/F21 line ("Using a cheap root-test estimate of R as a guide, checked against the order-32 reference, is outside C9's closed scope" — consistent with the owner's P1 decisions, CHARTER L396–L397); C11 line; P5 "must not be repeated" line; OH1 "partly met" line; P5/P4 line; README L118. The OH1 v4 numbers are kept out of SUMMARY (not yet a fact), correctly. One estimate-labelling gap is under R-H11/R-H2 below.

## Claims against cited sources
- SUMMARY C9/F21 "on CE, order 24 or 32 on the batch stayed within a factor 2 of that reference at all 40 points" | knowledge/soap/FACTS.md L496ff (F21 table: CE k24 "out 0", k32 "out 0"; interpretation L537 "on CE order 24 or 32 on the batch stays within a factor 2 of the reference at all 40 points") | yes. BUT the CE clause carries no "1 seed / preliminary / estimate-relative" label; F21's labels: "1 seed (5)", "Preliminary", "Estimate-relative ... It is never R" → R-H11 FAIL (unlabelled preliminary claim) and an R-H2 risk ("reference" left unqualified).
- SUMMARY C9/F21 "on MSE along the Gauss–Newton direction the batch-only estimate overstated it early (one seed)" | F21 "Along the GN direction early in MSE training, the batch-only estimate overstates the pool-and-batch reference by up to 75.84×" | yes.
- SUMMARY C11 "No reopen condition of C11 is met by the facts merged since; F20 leaves the operator part at θ_150 undetermined in sign" | closed/README.md C11 (b) "O there is undetermined in sign, because corner c is a CG(250) stand-in. Re-check after the corner-c redo"; FACTS L483, L486 (redo required); no corner-c redo in RUNS.md (grep) | yes.
- SUMMARY C11 / README L118 "knowledge/SUMMARY.md (regenerated at 803b04e, L53) now lists 'why the re-implementation differs from published SOAP' among the unexplained differences (R-S2)" | git show 803b04e:knowledge/SUMMARY.md L53 under heading L45 "## Unexplained differences, and whether an open task covers each (R-S2)" | yes, verbatim and in that section.
- README L118 "i.e. inside that scope. By the sentence above, A4 belongs in `active/` as on hold" | README C11 L117 asks for "the knowledge admin's confirmation that the variant is outside knowledge/'s optimizer scope ... If it is inside that scope, A4 stays in active/ on hold instead." L53 itself says "A4 was not created; the owner's confirmation is pending [C6, C11]"; no explicit scope confirmation by the knowledge admin is on record | inference stated as fact → FIX (wording). The line does not move A4 and says the owner's question is still open: no owner decision is made, PASS on that point.
- README L118 "STATUS.json still shows A4 as `proposed`, next `contract`" | STATUS.json A4 at HEAD 0a7e635: status proposed, next contract | yes.
- README L118 "(F20, F21, MF1 and the OH1 v4 CE runs do not bear on them)" | C11 (a)–(d); none of those runs uses bso.py's SOAP variant or redoes corner c | yes.
- SUMMARY OH1 "the owner's hold waited for P3's derived gain estimator, which is now merged theory" | STATUS owner_decisions 2026-11-29 "OH1 hold condition met: P3 derivation audited (t6) and checked (t7) as theory/MEMORY_GAIN.md" | yes.
- SUMMARY OH1 "OH1 v4 ran its CE leg at 3 seeds ... MSE leg is signed but not run (STATUS.json)" | RUNS.md L370–L381 (arms 1–2 × seeds 5–7, arm 3 s5); STATUS OH1v4 "done", OH1v4_MSE "approved_to_run ... signed ALL_FOUR_PASS" | yes.
- SUMMARY OH1 "settle conditions partly met" | ON_HOLD L31 settle conditions (corrected version on published SOAP; stage 3 against the best step; per flop at 3 seeds, both losses). The P3 hold is a hold condition, not a settle condition; the line lists it first under "settle conditions partly met" → FIX (wording). The list of what is still missing is right.
- SUMMARY P5 lines | ON_HOLD (wt) P5 section: "would re-measure on MSE the split F20 gives on CE"; "What would revive it: a 'why' question ... tied to a named design decision"; "P4 is retired, merged into P7 ... not a hold or a closure"; CHARTER L396 | yes.
- REVIEW OH1 row "paired a1−a2 −0.0229 / +0.0333 / +0.0026, mean +0.0043, sd 0.028" | active/gates/notes/OH1v4_theory.md SCORED oh1v4_ce_paired_s7: "−0.0229 / +0.0333 / +0.0026: mean +0.0043, sd 0.028" | yes.
- REVIEW §2 "charter §8 standard: CHARTER.md L182–L189" | CHARTER L182 "Closing is rare", L187 condition 5, L189 exceptions | yes.
- REVIEW C9 row "owner's factor-2 tolerance, CHARTER L398" | at HEAD the "P1 tolerance" line is L397 (L398 is the node line added in the frame diff) | text-only citation slip.
- REVIEW F21 anchor "knowledge/soap/FACTS.md L496, L537" | L496 "## F21", L537 interpretation | yes.
- Spot-check of REVIEW verdicts against charter §8: C6 (charter-rule consequence, L189), C8, C9, C10 (owner-rejected, quoted) properly recorded; OH2–OH6 and P5 unchanged; none improperly closed. Agreed.

## check_summaries.py
SUMMARIES OK (5 files, 62 ids known)

CLOSED_DELTA: FIX
1. closed/SUMMARY.md, C9/F21 line: label the whole claim, for example append "(F21: 1 seed, preliminary; ratios relative to the order-32 root test, itself an estimate, never R)", so the CE clause is not unlabelled (R-H11, R-H2).
2. closed/README.md L118 (and the matching SUMMARY C11 line): state what the record shows without asserting the scope confirmation. For example: "knowledge/SUMMARY.md 803b04e L53 lists the difference in its R-S2 'Unexplained differences' section; no explicit scope confirmation by the knowledge admin is on record. If that listing is the confirmation, the sentence above puts A4 in active/ on hold (for the knowledge admin to confirm and the active admin to record); the owner's question stays open."
3. closed/SUMMARY.md, OH1 line: separate the hold from the settle conditions. For example: "the owner's hold (P3's derived gain) is met; of the settle conditions, the CE leg has run at 3 seeds; still missing: ...".
4. closed/REVIEW_2026-11-30.md C9 row: "CHARTER L398" → "CHARTER L397" (text-only).
SIGN role=closed by=closed_admin:cm scope=closed_housekeeping_2026-11-30 diff_md5=0779118636a1361812e60f09b7476464

## Confirmation of the four text fixes (closed admin cm, confirming fork; did not write them), 2026-11-30
RULES_AT: 1919c28 HEAD: f312723 FRAME_DIFF: read
(Frame diff read: CHARTER +1 line, node 62316800 approval and the future-node rule; SWARM_SETUP §0c. Neither bears on these fixes.)
- Fix 1 applied: yes. closed/SUMMARY.md, C9/F21 line: "(F21: 1 seed, preliminary; ratios relative to the order-32 root test, itself an estimate, never R) [C9, F21]".
- Fix 2 applied: yes, in both places.
  - closed/README.md L118: "no explicit scope confirmation by the knowledge admin is on record. If that listing is the confirmation, the sentence above puts A4 in `active/` on hold ... the owner's question above is unchanged and still open".
  - closed/SUMMARY.md, C11 line: "no explicit scope confirmation by the knowledge admin is on record. If that listing is the confirmation, ... the owner's question stays open".
  - Both are conditional; the owner question is left open; A4 is not moved (only proposed).
- Fix 3 applied: yes. closed/SUMMARY.md, OH1 line: "the owner's hold (P3's derived gain estimator, now merged theory) is met; that is not a settle condition. Of the settle conditions, OH1 v4 ran its CE leg at 3 seeds ...; Still missing: the MSE leg, the stage-3 placement against the best step, and the per-flop reading".
- Fix 4 applied: yes. closed/REVIEW_2026-11-30.md L17: "CHARTER L397". CHARTER.md L397 is "**P1 tolerance** (2026-11-30): owner chose "Factor 2 is fine"", which is correct.
  - REVIEW L10's range "CHARTER appendix L396–L398" now also spans the new L398 (node rule). It is a range citation, harmless, and not a fix.
- R-H0p on the changed lines: PASS. No theory claim, no bar, no §8 non-result; the estimate is labelled as never R; the owner decisions are restated with their sources.
- check_summaries.py: SUMMARIES OK (5 files, 62 ids known).
- REVIEW_2026-11-30.md md5 6f3bac7c07edb97b9a8c54c91bdff26a.
CLOSED_DELTA: CONFIRMED
SIGN role=closed by=closed_admin:cm scope=closed_housekeeping_2026-11-30 diff_md5=2dc6a6e0085eb099b37f56075bca5f6f
