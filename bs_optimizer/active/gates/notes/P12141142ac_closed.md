# P12141142ac: closed role gate note

## Audit of the first draft (closed; dispatcher fork, job 20261214-115709_P12141142ac_audit_7c66, HEAD 99422f7b)

CONTRACT: bs_optimizer/active/inbox/2026-12-14_1133_propose-next_active.md md5 79e05d0f10b66fda9998ff539bcb5d4c (md5sum checked)
VERDICT: BLOCK (1 must finding)
Read: the contract whole; closed/INDEX.md whole; DF92; F15; request R25; theory/inbox/q1.r1.u2.u2.md (md5 6ed0f651e1270029a0e44c1fc1ccecb9); results.json of q1r1u2_s6_gpu (md5 9d69a6b9d1ea4b6f232466de145a8757, read with python3 -I); knowledge facts searched for theta_max and LayerNorm. No GPU, no commit.

## RULINGS (best_step/BEST_STEP.md, verbatim, the ones the contract touches)
- L21: "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." Obeyed: G_D is named as the order-1 operator; the 1/2 "carries" criterion is a disclosed reading rule on a measurement; nothing is stepped.
- L191: "Anything about more than one step or about the final loss." Obeyed: per state only.

## First item, R-H0c: already tried? (PASS for part (a))
No closed or held line asks why theta_max of G_D differs between the two runs. A2:q1 (reopened as q1.r1) is the parent and reads no LayerNorm scale, read-out gain or upstream factor. F15 holds the root test only. The facts that mention theta_max or LayerNorm (DF31, DF72, DF90, DF104; DF101, F10, F20, F23, FL1) split neither quantity. theta_max itself is in results.json (ratios 4364, 1188, 688 at calls 22, 52, 97; min ln 6.53, as the contract says) and is reused, not re-measured (the new run's check against it is a verification).

## Row
- R-H0p (closed row, whole contract) PASS: per state; R, the best step and later steps are not claimed; no reference is a bar.
- R-H9 / follow-up FAIL (finding 1): the first half of R25 (b) is deferred with no record that brings it back.
- R-H14 PASS (no movement). R-H5 PASS for (a): not a repeat (Lookups thin, finding 3).
- R-H1 PASS: G_D (order 1), theta_b, theta_max and the last-LayerNorm quantities are named as computed. R-H3 PASS: order 1, Lanczos cap and tolerance stated. R-H4 N/A. R-H11 PASS: 1 seed, preliminary.

## Findings
1. MUST. L5, L9: the contract says (b) is folded into q1.r1.u2.u2. Only (b)'s second question is there. (b)'s first question (why the failing run's m carries more weight below lambda = 1 and 10) is not in q1.r1.u2.u2 (md5 6ed0f651: no R25, no weight reading; its outputs are solved / flat / falling). "Taken up when q1.r1.u2.u2 is DONE" is prose: no hold, trigger, request or index line fires then, and R25 will count as followed up by this contract (task for (a)). The gap would be lost. Minimal fix: keep (a) as is and record (b)'s open part in a tracked form, e.g. a column-0 line `FOLLOW-UP: R25 -> trigger: task q1.r1.u2.u2 state DONE` saying that the weight question (and the null part if unsolved) is open and is put then; do not call it folded.
2. Non-blocking. L9: "if not, the null part is asked with q1.r1.u3's follow-ups" points to the wrong place: q1.r1.u3 (DF101) reads the known null set, which P-inf m has removed. Name the trigger of finding 1 instead.
3. Non-blocking. L65: "Tried before: none" omits what was consulted (closed/INDEX.md A2:q1, reopened as q1.r1) and the ASSETS.md rows of the reused states and results.json.

QUOTE: bs_optimizer/active/inbox/2026-12-14_1133_propose-next_active.md | FOLLOW-UP: R25 -> (a) this contract (task P12141142ac); (b) folded into q1.r1.u2.u2
QUOTE: bs_optimizer/active/inbox/2026-12-14_1133_propose-next_active.md | is taken up when q1.r1.u2.u2 is DONE
QUOTE: bs_optimizer/active/inbox/2026-12-14_1133_propose-next_active.md | - Tried before: none. Movement history: none.

## Audit of the revision (closed; dispatcher fork, job 20261214-121918_P12141142ac_audit_22b2, HEAD 50895f22)

CONTRACT: bs_optimizer/active/inbox/2026-12-14_1133_propose-next_active.md md5 1430fc12238fe9fa2b45753e2257f367 (md5sum checked)
VERDICT: PASS (no must finding; 3 non-blocking)
Read: the revised contract whole; the diff e1bfea39..319a992b (title, FOLLOW-UP line, R25 paragraph; nothing else); closed/INDEX.md whole at HEAD; request active/inbox/2026-12-14_1115_theory_R-S2-request-R25.md; node/debt_extra.py:156-200; node/swarm/sources.py:303-324; the state of task q1.r1.u2.u2 (RUNNING); facts and theory files changed since 99422f7b, searched for theta_max. No GPU, no commit.

## RULINGS (best_step/BEST_STEP.md, verbatim, the ones the contract touches)
- L21: "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." Obeyed (unchanged by the revision).
- L191: "Anything about more than one step or about the final loss." Obeyed: per state only.

## First item, R-H0c: already tried? (PASS for part (a))
Unchanged from the first draft's audit. No closed or held line asks why theta_max of G_D differs between the two runs. DF104 to DF107 and the theory files changed since 99422f7b add no answer: the theta_max readings there (DF104, Tb.u2.u1.u1, Tb.u2.u3) compare output weightings or arms on CE, not the two MSE runs.

## Row
- R-H0p (closed row, whole contract) PASS: per state; R, the best step and later steps are not claimed; no reference is a bar.
- R-H9 / follow-up PASS: earlier finding 1 is fixed. L5 carries the FOLLOW-UP line in the form debt_extra accepts, its target task exists and is not DONE, and L9 says (b)'s first question is open and asked by neither task.
- R-H14 PASS (no movement). R-H5 PASS for (a): not a repeat.
- R-H1 PASS, R-H3 PASS (unchanged). R-H4 N/A. R-H11 PASS: 1 seed, preliminary.

## Findings (none blocks)
1. L5, L9: no code evaluates a "trigger:" FOLLOW-UP line (debt_extra.py counts it as followed; sources.py revives only HELD tasks), so "fires when q1.r1.u2.u2 is DONE" does not by itself open anything. The line is in the accepted form and the contract cannot mend the machinery. The closed role should carry R25 (b)'s first question as a held line in closed/INDEX.md (revive: q1.r1.u2.u2 DONE); it is outside this job's write set.
2. L9: "the null part goes with q1.r1.u3's follow-ups" still points to the known-null-set task (DF101), whose set P-inf m already removes. Earlier finding 2, not applied.
3. L65: "Tried before: none" still omits closed/INDEX.md A2:q1 (reopened as q1.r1) and the reused ASSETS.md rows. Earlier finding 3, not applied.

QUOTE: bs_optimizer/active/inbox/2026-12-14_1133_propose-next_active.md | FOLLOW-UP: R25 -> trigger: task q1.r1.u2.u2 state DONE
QUOTE: bs_optimizer/active/inbox/2026-12-14_1133_propose-next_active.md | neither q1.r1.u2.u2 (md5 6ed0f651) nor this contract asks it
QUOTE: bs_optimizer/active/inbox/2026-12-14_1133_propose-next_active.md | - Tried before: none. Movement history: none.
