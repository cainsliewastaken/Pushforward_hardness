# Closed-admin recheck: the active admin's fixes to the backlog audit

Diff: `git diff d308640 HEAD -- bs_optimizer/active` at HEAD 987526f. It answers `audits/backlog_2026-11-28_closed.md` (fixes B1, B2, R1 and R2, with the non-blocking notes).
Role: closed admin. I wrote none of these changes. Read-only: shell reads and grep only, no programs.
Also read: `bench/diag.py` and `bench/stepgap.py` (their import and optimizer lines), and the `knowledge/soap/FACTS.md` header and provenance lines.

```
VERDICT: PASS (all four blocking items fixed; 2 non-blocking notes)
```

## B1. A1-T-asym.md: FIXED
- The status now reads "closed on the owner's decision (closed/README.md#c9) ... Nothing in this file is to start: no derivation, no check and no §5 run. It is kept for the record only; a reopening needs a new file in `active/` stating what is different (charter §8)." The old status is struck.
- "The derivation may start ..." is struck. The v2 PASS is marked "Superseded ... an audit error (R-H0a; CAL20–CAL23)".
- This now agrees with STATUS.json (A1-T-asym: closed, `closed/README.md#c9`). C9 is no longer reopened by the back door.

## B2. A1_reference_and_ladder.md, old lines 137/143/149: FIXED
- Line 137 (item 2) is struck. Line 138 states that the drift is a property of the estimator, that no K_rt or δ is needed, and that A1-T-asym is closed (C9).
- Line 144 (old 143): "Blocks the 1b contract" is struck, and the line now reads "Closed, C9 ... it blocks nothing".
- Line 150 (old 149): "Next: ~~A1-T-asym, then~~ the 1b contract (v3 ...)". A1-T-asym is closed, C9.
- Line 145 (old 144, the rootlin title) is updated to the narrowed question.
- Nothing left in the file directs work to A1-T-asym or to the root test as the edge.

## R1/R2. The A1-T-rootlin rescope: FIXED
- **"Needed?" block: present and correct on R-H0c.** It checks C6, C9, closed/SUMMARY line 21, OH1 and OH6.
  - "Not tried": no estimator study, and the root test is a non-blocking cross-check.
  - The linearised cap is not barred again; the block cites the existing bar.
  - OH1 and OH6 get evidence only, not settlement. Both answers are accurate against the closed/ and ON_HOLD texts.
- **The scope is narrowed:** "were F2's steps and F8's capped steps inside {m_hat < 1}?" at (a) and (b) only.
  - The θ_150 points are out of scope and are cited from A1 1b Phase A. The duplication (old R-H5) is gone.
  - The reports (i)-(iii) keep the exact objects and the estimates apart, and the G'-inconclusive label is "in {m_hat < 1} (a subset of R)".
- **Lookups** are present: theory, facts, tried before (C9, C6, SUMMARY 21, OH1, OH6, A1 1b, A6), what is different, and the movement history (no moves, rescoped in place; no stuck loop). R-H14 PASS.
- The A6 overlap is stated in full and is not a duplicate. A6 works at the tuned rates with 3 seeds and re-measures decreases; this task works at the untuned own states with seed 5 and computes R only.

## C6. Which SOAP produced F2 and F8: FIXED and verified
- The rescope says that both are published SOAP (`third_party/soap/soap.py`, betas (0.9, 0.95), weight decay 0, precondition frequency 10), driven by `diag.py` (F2) and `stepgap.py` (F8), and not by the `bso.py` re-implementation.
- Verified in the code:
  - `bench/diag.py` lines 53-56 import `SOAP` from `third_party/soap` and construct it with exactly those settings;
  - `bench/stepgap.py` lines 178-182 do the same;
  - `bso` is imported only for `make_pool` and helpers;
  - the FACTS header (line 3) agrees.
- So C6 does not apply to F2 and F8 as states. It applies only through their untuned rates, which the rescope labels (F1c).

## Non-blocking notes
- **N1 (provenance of F2's states).** FACTS line 11 says that `diag.py` "ran before its audit fixes. The pre-fix file was not kept". So the md5 of the `diag.py` that produced F2's states cannot be confirmed, and under the rescope's own rule F2's states will be labelled "rebuilt". The contract should state this from the start rather than leave it to run time. It cannot change the answer only if the audit fixes did not touch the optimizer path, and the contract should say whether they did.
- **N2 (outside my items, for the theory admin).** A1 line 201 now says that per-iterate certification is "unaffordable (about 9 h per start)". Iterates are certified at 8 points per start and at the end point, and are otherwise "feasible for the tracked zeros". Under charter §2 (exact before estimate) that is allowed only when the cost is stated and the owner is told. The cost is stated. Whether the owner was told is the theory and active admins' check.
- The ON_HOLD changes (lines 104, 129, 171, 173) follow from the owner's decision and charter §2. Each makes the settle condition stricter (the exact $\hat m$), and line 129 applies my N-OH. None contradicts closed/ or reopens C9.
