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
