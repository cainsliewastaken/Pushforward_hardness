# Closed-admin check: C9 against the rewritten R-H2a (stage 2 contract v3)

Checked: `$SCRATCH/hn_logs/held/s1b/2026-11-29_1900_main_A1-stage2-ladder-contract-v3.md`, line 18: "C9 (root test as the edge) is superseded for this task by R-H2a (owner, 2026-11-29)".
Read: AUDIT_RUBRIC.md R-H2 and R-H2a (commit 4df44ae, "R-H2a rewritten, charter 2; root test default for R"), CHARTER.md §2 lines 21 and 24, and its appendix line 354 (the owner's quote). Read-only; nothing was written to the repo.

## Verdict: CONFIRMED, with one correction of wording
- **The supersession is real.** The owner's decision of 2026-11-29 (charter §2, line 24) is: "A theory quantity is computed only as precisely as the decision it serves needs ... For R that is the root test on the series' own terms, all real arithmetic, with its error stated (stage 1a: 2–9% at orders 24–32, against about 10% needed)". R-H2a now fails a contract that uses the exact method where the simpler one meets the precision. C9's ground, the owner's "Yes, use source zeros" of 2026-11-28, is replaced by this later owner decision. So C9's closed scope ("the use of the root test on K terms as the edge of R, in A1 and the tasks that follow it") no longer holds as written.
- **Correction:** the change is general, not "for this task" only. Wherever the root test's stated error is within what the decision needs, it is the default (R-H2, R-H2a).
- **What stays closed in C9:** the A1-T-asym study itself (deriving K_rt and δ to make the root test stable to 1%, and the order-128 runs). The new rule accepts the root test with its stated 2–9% error. It does not ask for that error to be tightened. Reopening that study would also fail R-H00 unless a decision needs more than about 10%.
- **What stays in force everywhere:** an estimate of R is labelled with its error and is never used to question the definition (charter §2, R-H2).
- **The v3 labels comply:** "[estimate of R, error 2–9%]", and "on the edge of {ρ̂₃₂>1} (root-test estimate of R, error 2–9%)".

## Draft amendment for `closed/README.md`, C9 (one line, to go after its **Scope:** line)

**Scope amended 2026-11-29 (owner; charter §2, R-H2a rewritten):** the root test on K terms is again the default way to compute R, labelled an estimate with its stated error (2–9% at orders 24–32), wherever that error is within what the decision needs. Only the A1-T-asym study (making the root test stable to 1%: K_rt, δ and the order-128 runs) stays closed, and no estimate of R is ever used to question its definition.

(The closed admin merges this line, and the matching C9 line in `closed/SUMMARY.md`, once the runs release the repo. It is not merged yet.)
