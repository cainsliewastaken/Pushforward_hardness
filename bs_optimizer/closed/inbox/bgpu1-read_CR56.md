# CR56 against result bgpu1_read (DF115): no new reopening

closed role, job 20261214-125714_NONE_closed_review_d9b3, HEAD e98ecf32. Item: bgpu1_read:CR56. Decision: **keep_closed**, meaning no new task. It does not mean CR56 is closed: CR56 is already reopened and live as CR56.r1.

## State of CR56
- Reopened on bgprior_align (records/closed/bgprior-align-CR56.json), opened as CR56.r1 (active/inbox/2026-12-14_CR56.r1.md).
- Its last audits (closed, theory, knowledge on edba6338) and code review (d8ac2fb0) pass.
- cr56_trace ended exit=KILLED (node/done.txt). The rerun cr56_trace_r2 and cr56_read have no output yet, so C-R5 and C-R6 are unread.

## What bgpu1_read says (knowledge/facts/DF115.md; CE, seed 5, preliminary)
At all five CR56 states the sign of the carried prior's slope on fresh F is the sign set by the previous step's end slope (sign(alpha) = -sign(cS); cos_G(a, d) prints as 1). At four states that step went past F's line minimum, mainly through its slope reading on 32 xsep sequences (N). At a2 k = 60 it stopped short, carried by the order-above-1 remainder.

## Why this opens nothing new
- DF115 does not read C-R5 (the prior's slope with fresh against seen readings) or C-R6 (the memory without its transports, or with full transport). Those contrasts change the memory's direction; DF115 describes the direction the run had. So CR56.r1 is neither answered nor made moot.
- CR56.r1's Decision (iii) already names the previous-step account as non-exclusive with C-R5 and C-R6. A second CR56 task would repeat the live one (R-H5).
- DF115's own open points (the 32-sequence slope's noise or bias; the a2 k = 60 remainder; the sign on MSE) are separate questions, opened from the result's differences as BGPRIOR.u1.u1, BGPRIOR.u1.u2 and BGPRIOR.u2.u1, not through CR56. BGPRIOR.u1.u1 concerns the step's slope reading on its 32 xsep sequences; C-R5 concerns the readings held in the memory. They are different objects.

## Notes for the merge
- CR56.r1 predates DF115 and does not cite it. When its fact is written, the C-R5 and C-R6 verdicts should be read beside DF115: the transport is the correction for the gradient's change along the earlier steps, which is where DF115 places the sign. This is a citation, not a change of method, arms or predictions.
- closed/INDEX.md row CR56 and closed/README.md#cr56 still say "on hold ... Nothing run". That is stale since the reopening (also raised in records/pipeline/CR56.r1/audit_closed_edba6338.json). They should read: reopened, see active/inbox/2026-12-14_CR56.r1.md; cr56_trace killed, no number read. closed/SUMMARY.md needs the same if it lists CR56 as held.
