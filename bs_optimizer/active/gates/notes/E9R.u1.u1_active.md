# E9R.u1.u1: active audit (job 20261214-115424_E9R.u1.u1_audit_1774, job HEAD 82aaf67f, read at 99422f7b)

Audited `bs_optimizer/theory/inbox/E9R.u1.u1.md`, md5 ca35bea0b61e5897fc6d8ca343b469f9 (md5sum checked). Verdict: BLOCK. Labels: 1 seed, CE, two states, preliminary.

## The block
E9R.u1 revision 1 (commit f8447f7f, 11:55:56, after this draft of 11:53:16 and after the job HEAD; parent md5 c8a1ba696a591cffafefd4a74ee1b36e) now does what this note does: `bs_optimizer/theory/inbox/E9R.u1.md` L65-L79 changes Verification 2 and 6 and reads end state (b), Γ and C_n, from the same results.json by the same rule, with the same C_n/C_g record; its Decision (L5-L9 region) records the same account of DF66's difference. So this note is a repeat (R-H5) and states no difference that could change the answer. Its own text is now out of date: L51 ("Reading one anyway ... is decided here") and L66 (this note updates DF103's open item (1)).
The one thing here that the parent lacks is the bound |η| <= 0.022, 0.070 (L24-L28). The parent has a tighter measured statement: the share of the saved m is 0.102026 and 0.031550 against s = 0.10203 and 0.0315278, under 0.001 in the logarithm (E9R.u1.md L70; E9R.u1_code.md L21). The bound does not change any carry test.
Minimal fix (no run): exactly one of the two contracts carries the end state. E9R.u1 revision 1 has no audit record yet. If it passes, E9R.u1.u1 is revised to "covered by E9R.u1 revision 1": no end state or DF103 update of its own, and difference 1 of records/facts/e9ru1_mem.json is pointed at E9R.u1. If revision 1 is blocked on reading the end state inside E9R.u1, this note is re-submitted saying so.

## Checks
- Table and bound recomputed (shifter, python -I, from DF103's factor values, not from results.json): Δ 0.597, 0.602; all ten δ; η in [-0.022, 0.021] and [-0.069, 0.065]; every δ/Δ range in the table. They agree. 1/C_g is -1.2135, so -1.213 here and -1.214 in the parent are rounding.
- The lemma at L26-L27 is correct, including ε <= v/(1-v).
- At both states and across the η range: Γ and C_n carry, λ at θ_150 only, D̄ and 1/C_g do not. End state (b) is what E9R.u1's rule gives.

## Rows
- R-H00 PASS as written at draft time (precision 1/2 per factor, effort small); after f8447f7f the parent owes the same record.
- R-H0a to c: a to c answers PASS at draft time; R-H0b is stale now (the parent reads the end state).
- R-H5 FAIL (above). R-S3 FAIL (two contracts, one piece of arithmetic).
- R-H14 PASS (new task). R-H11 PASS (labelled preliminary and post hoc; V2 failure stated).
- R-H6, R-H8, R-H10, R-H13 N/A: no design, no run, no code.

## Non-blocking
- `bs_optimizer/theory/inbox/E9R.u1.u2.md` L12 names E9R.u1.u1's treatment of Verification 2 as the decision u2 changes. If u1.u1 is closed as covered, that line should name E9R.u1 (its revision 1, L69, says no run isolates TF32).

QUOTE: bs_optimizer/theory/inbox/E9R.u1.u1.md | - **Result:** end state **(b) several factors: Γ, C_n**, under E9R.u1's rule.

Line reference, checked: the parent's Decision block is E9R.u1.md L4-L8 (not "L5-L9 region").

# E9R.u1.u1: active audit of the revision (job 20261214-120833_E9R.u1.u1_audit_6a20, HEAD b131b43b)

Audited `bs_optimizer/theory/inbox/E9R.u1.u1.md`, md5 a465294b8cad2fec275bbec6c3c66f80 (md5sum checked). Verdict: BLOCK, one line. Labels: 1 seed, CE, two states, preliminary.

## The earlier block
Fixed. The note has no end state and no DF103 update of its own; it closes as covered by E9R.u1 revision 1, and difference 1 of records/facts/e9ru1_mem.json points there. R-H5 and R-S3 now pass. The parent's cited lines check (E9R.u1.md L70 and L79), and ln(0.10203/0.102026), ln(0.0315278/0.031550) are under 0.001 in size.

## The block (R-H9)
L30 says the open gap (what sets Gamma, and C_n against C_g) "is filed as active/inbox/2026-12-14_1205_theory_why-task-request-E9R.u1-gamma.md". That file does not exist: the write was reverted (dispatcher alarm, 2026-12-14T12:07:20, job ...E9R.u1.u3_draft_31df), and no other file in active/inbox carries the request. The note closes a task on the statement that its remaining why is on record; signed as it is, end state (b) would have no follow-up and a record saying it has one. The E9R.u1 closed (L30) and knowledge (L79) audits of 12:10 found the same missing file.
Minimal fix (no run): replace L30's first sentence. Either name a request file that exists, or state that the request is not filed (reverted), give the question in the note (what sets Gamma, and C_n against C_g; facts DF103; T1, T2) and have it filed by a job whose write set allows active/inbox.

## Rows
- R-H00 PASS: the decision (which contract carries the end state) and its precision are stated; effort small.
- R-H0a to c PASS: Needed? block present; answers agree with THEORY 2.8, DF103, closed/INDEX OH2/OH3.
- R-H5 PASS, R-S3 PASS (above). R-H14 PASS (no movement back). R-H13 PASS with the file claim excepted (above).
- R-H6, R-H8, R-H10 N/A: no design, run or code.

## Non-blocking
- L27: the knowledge and closed audits of E9R.u1 revision 1 have since passed (records/pipeline/E9R.u1/audit_*_c8a1ba69.json), so the condition is met.
- When E9R.u1's end state is recorded, the knowledge/SUMMARY.md L81 bullet is rewritten to say (b) and to end with a REQUESTED file that exists and asks the Gamma / C_n question.

QUOTE: bs_optimizer/theory/inbox/E9R.u1.u1.md | Signed; the task closes as covered by E9R.u1.

# E9R.u1.u1: active audit of the second revision (job 20261214-123222_E9R.u1.u1_audit_8b3b, HEAD 2e738cc1)

Audited `bs_optimizer/theory/inbox/E9R.u1.u1.md`, md5 b60a029aaa2f9bcec17a284b6056aac4 (md5sum checked). Verdict: PASS. Labels: 1 seed, CE, two states, preliminary.

## The earlier block
Fixed. L30 no longer says the request is filed: it says not filed, gives the question, facts (DF103) and both revive triggers (L31-L34), and sends it as an outbound follow-up. The reverted write it cites is in alarms.log (12:07:20). The follow-up ran (job 20261214-123108_E9R.u1.u1_followup_101b): at 12:34 `active/inbox/2026-12-14_1205_theory_why-task-request-E9R.u1-gamma.md` exists, not yet committed, with the same question and triggers and an active answer "not now" (TRIGGER: task DERIV state DONE). L27: the three E9R.u1 audit records of md5 c8a1ba69 read pass, and E9R.u1.md still has that md5.

## Rows
- R-H00 PASS: the decision (which contract carries the end state) and its precision are stated; effort small.
- R-H0a to c PASS: cited lines checked (THEORY.md:207, DF103.md:9, E9R.u1.md:70 and :79, closed/INDEX.md:17).
- R-H5, R-S3 PASS: no end state and no DF103 update of its own. R-H14 PASS (no movement back).
- R-H9 PASS: the gap is stated and has its follow-up. R-H11 PASS (labelled preliminary). R-H13 PASS.
- R-H6, R-H8, R-H10 N/A: no design, run or code.

## Non-blocking
- L30: "Not filed" and "no write of this task can reach that folder" were true of the revision job; the task's follow-up job does hold that file in its write set and has written it.
- `knowledge/facts/DF103.md` L14 and `knowledge/SUMMARY.md` L82 did not yet carry end state (b) at this HEAD. It is E9R.u1's to record (its Verification 6, "fact updated"), not this note's.

QUOTE: bs_optimizer/theory/inbox/E9R.u1.u1.md | **Not filed.** No request file in `active/inbox/` carries this gap
