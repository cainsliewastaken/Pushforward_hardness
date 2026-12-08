# Closed and on-hold index: one line per item

**How to use.** Read this file and `SUMMARY.md` whole. To answer "has this, or something that settles the same question, been tried, and how did it end?", judge from the lines which items ask the same question as the proposal, whatever their names; then open only those records (the last column). `grep -i <term>` on this file and on the records finds exact names. Nothing listed here is rerun unless its revive or reopen condition is met.

**Keeping it current** (closed expert, in the same commit as the change): add or edit an item's line whenever it is closed, put on hold, reopened, revived or retired, or its revive condition changes. A line says what was tried in the theory's terms (optimizer, loss, the quantity or design), how it ended, and what would revive it.

Columns: id | state | what was tried (and the scope closed or held) | how it ended | revive or reopen when | record.

| id | state | what was tried | how it ended | revive or reopen when | record |
|---|---|---|---|---|---|
| C6 | closed (charter §4 consequence) | The SOAP re-implementation inside `bso.py` as the baseline (scope: only that use; no optimizer direction is closed) | Matches published SOAP only at CE rate 0.02 (1.3652 against 1.3642); differs at the other rates and in flops (4.78e11 against 3.75e11 for 600 steps); seed 5 only; cause not verified | — (published SOAP is the only baseline) | `closed/README.md#c6` |
| C8 | closed (owner rejected) | Plan v2: tune SOAP's settings by the derivative of the gap, then design (scope: that plan as the project's method) | Rejected by the owner: find why something works first, then design; the derivative of the gap stays a tool (OH6) | — | `closed/README.md#c8`, `closed/PLAN_v2_rejected.md` |
| C9 | closed in part (owner) | A1-T-asym: studying or stabilising the finite-order root test (K terms) so it can serve as the edge of R | R comes exactly from the source zeros (Theorem 3); the root test later became the default R computation where its error suffices (charter §2, R-H2a), so only the task itself stays closed | — (theory items left open: G′; boundary branch points) | `closed/README.md#c9` |
| C10 | closed (owner rejected) | A1 stage 1b: certifying the exact edge of R for the reference step (argument-principle counts, G′ tests, edge solve) | Stopped by the owner, never ran; the reference continues on Theorem 3.2's guaranteed subset {max_u r_u < 1} | — | `closed/README.md#c10` |
| C11 | reopened; owner question pending | A4: why the `bso.py` re-implementation differs from published SOAP (stand-alone diagnostic) | Never run, no fact; leads D1 (v at a basis refresh, inherited by `oh1.py`) and D2 (v at step 1); follow-up request C-R1 to active | Reopen conditions (a)–(d) in the record | `closed/README.md#c11` |
| OH1 | on hold | The full derived design (Kalman gain + transport + sampled Gauss–Newton + order-k line step capped at the estimated R): 40-arm grid at seed 5 on the variant, then OH1-r3 step 1 on published SOAP | Grid: CE 14 of 17 arms finite, 3 NaN, MSE mostly unfinished; r3 step 1 missed through the per-direction pi1 gain estimator (pooled gain 1.374 against 1.497 at seed 5) | Superseded by OH1 v4 (derived gain); r3 RUN lines are not to be run | `active/ON_HOLD_2026-11-28.md#oh1` |
| OH2 | on hold | Transport added to SOAP's averaged gradient (variant, fixed β1 = 0.9, `soapT.sh`) | Unstable: MSE rate 0.01 ends at 90.3 against 11.77 without transport; transport was added to the uncorrected first moment (a bug); one seed | Bug fixed, on published SOAP, with a stability prediction from the coupled picture, at 3 seeds | `active/ON_HOLD_2026-11-28.md#oh2` |
| OH3 | on hold | Transport + measured gain (variant) | CE rate 0.03: 1.3535 against 1.3453 for the gain alone; MSE compared at different rates (9.70 at 0.025, 9.71 at 0.02) | As OH2 | `active/ON_HOLD_2026-11-28.md#oh3` |
| OH4 | on hold | A per-direction (diagonal, weight-basis) order-1 model of SOAP's step | Wrong sign for 2 of 3 steps at one state (CE, rate 0.02, step 105); output not saved (knowledge F6) | Validated at several states, 3 seeds, logs saved | `active/ON_HOLD_2026-11-28.md#oh4` |
| OH5 | on hold | A measured per-tensor gain in place of SOAP's fixed β1 (variant) | CE rate 0.03: 1.3453 against 1.3459; MSE rate 0.02: 9.71 against 10.60 at the same flops; seed 5 | A theory-backed account first (A1 stage 3) | `active/ON_HOLD_2026-11-28.md#oh5` |
| OH6 | on hold | The derivative-of-the-gap solve of SOAP's settings (theory/THEORY.md Theorem 7.1 (formerly TOOLS T1)) | SOAP's step reproduced (rel 2.6e-4); the solve went past the estimated R and rescaling onto its edge collapsed the rates; output not saved | Owner's trigger: a derived design constant cannot be derived and costs more than one sweep to tune | `active/ON_HOLD_2026-11-28.md#oh6` |
| OH1v5 | on hold | Reducing the memory filter's propagation error q (full Gauss–Newton transport arm) | Item 0 debug: CE not resolvable at this cost, so arm 5 never runs; MSE leg held behind MSEgap | Open parts route to BESTGAIN | `active/inbox/2026-11-30_OH1-v5-contract-rev1.md`, `active/gates/notes/OH1v5_active.md` |
| A1-T-rootlin | on hold | Root-test R against the linearised edge (here and in F2); whether F8's steps stayed inside R | Rev 2 (T-a) blocked by all four admins; stepped back | Three revive triggers in the step-back note | `active/A1-T-rootlin.md`, `active/inbox/2026-11-30_A1-T-rootlin-stepback.md` |
| A3 | on hold | Why Adam is short of its line optimum on CE but not consistently on MSE (needs tuned Adam) | Tuned Adam vs tuned SOAP at equal flops done (AF3, AF4); stage 2a (line optima at the tuned rates) not run | A why question; trigger in `closed/TRIGGERS_2026-12-01.md` §4 | `active/A3_adam_vs_soap.md` |
| A6 | on hold | Re-measuring SOAP facts F2–F9 with seeds and logs | Not needed now: the tasks that use them measured their own facts | — | `active/A6_remeasure_soap_facts.md` |
| P5 | on hold (owner) | P2's information/operator split of SOAP's one-step decrease, re-measured on MSE | Nothing ran: it measured without asking why | A why question the MSE split answers, tied to a named design decision | `active/ON_HOLD_2026-11-28.md#p5` |
| P7 | on hold | Late phase: kernel drift, lagged-operator reuse, memory horizon (P4 merged in as item 3) | Rev 5.1 missed: the lag rule was unreadable (rho_of overflow bug); L = 10 kept as an interim fallback | The why-task P7i2 (running) | `active/gates/notes/P7_active.md` |
| P4 | retired | Re-evaluating seen batches (merged into P7 as item 3) | Not a hold or a closure; its findings are carried in P7 | — | `active/ON_HOLD_2026-11-28.md#p5` |

## Records of the closed role's reviews (open only when a line above points there)

| file | what it holds |
|---|---|
| `closed/FOLLOWUP_2026-12-01.md` | Closed and finished items whose result or gap had no follow-up; the requests sent to active (C-R1 …) |
| `closed/TRIGGERS_2026-12-01.md` | Revive triggers written for "not needed now" answers (R5, R6, R7 Adam half, A3) |
| `closed/STANDING_2026-11-30.md` | Standing triggers for on-hold items and closed entries |
| `closed/REVIEW_2026-11-30.md` | Closure review against the charter's standard |
| `closed/FOLLOWUP_PATTERNS_2026-12-01.md` | The search patterns behind the follow-up review, for the debt code |
| `closed/C1_bench_snapshot/`, `closed/logs/` | Code and logs that the OH entries cite |
