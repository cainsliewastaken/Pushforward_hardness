# A6. Re-measure SOAP facts F2–F9 with seeds and saved logs

**Status:** proposed (opened by the knowledge admin, 2026-11-28; updated by the active admin, 2026-11-28, after `audits/backlog_fix_knowledge.md` §3). Not audited, not approved to run.

## Why
- **The facts are preliminary.** F2–F9 are one seed, at untuned rates: 0.02 and 0.01, against the tuned 0.025 and 0.015 [F1c; F1b, superseded by F1c]. F4, F6 and F7 have no saved logs. They stay out of explanations (USER_RULES D2) until repeated.
- **Who rests on them:** stage 3 of A1, and tasks A2 and A5.

## Plan
To be written as a contract:
- **What:** the same scripts (`diag.py`, `stepgap.py`, `xmodel.py`, with the audit fixes), at the tuned rates of F1c (CE 0.025, MSE 0.015), with 3 seeds and saved logs and provenance.
- **Effort:** run only the facts that a pending task needs, starting with those A1 stage 3 and A2 cite.
- **F3 on CE is not re-measured here** (active admin, 2026-11-29; `audits/a5_v1_active.md`). A5 stage 1 (`active/inbox/2026-11-29_worker_A5-contract-v1.md`) produces it at the tuned rate 0.025, 3 seeds, scored on an independent set. A6 cites A5's fact. **F3 on MSE stays in A6.** It is re-measured with the same improvements as A5: scored on a set disjoint from the one that chooses `s_line`, a grid top of 64 with **no `edge_lin` cap** (`closed/SUMMARY.md` line 21), and `edge_lin` reported as a cross-check only. `diag.py`'s same-set scoring and cap are not reused for it.
- **The cap for F8's capped directions** (`lbmin`, `ceiling`, the capped pcg/CG steps):
  - it is the exact $\{\hat m<1\}$ from `theory/THEORY.md §1` (formerly H1_removable_sources), with G′ checked at the attaining source (charter §2);
  - it is **not** the linearised edge, which `stepgap.py` uses today. The linearised edge and the root test are reported only as cross-checks;
  - a G′-inconclusive point is labelled "in $\{\hat m<1\}$ (a subset of R)".
- **Dependence:** the F8 part waits on the A1 stage 1b code (`srcR.py`, `validate_srcR.py`), and starts only after that code has passed its exact-side checks in 1b Phase A (outcome O3 not triggered). The F2 readouts of R wait on the same code.
- **Overlap with A1-T-rootlin:**
  - A1-T-rootlin computes $\hat m$ at F2's and F8's **own** untuned states (seed 5), and none of their decreases;
  - A6 re-measures the decreases at the **tuned** rates, and it does not repeat those $\hat m$ evaluations;
  - A6's cap is $\{\hat m<1\}$ whatever A1-T-rootlin finds. A1-T-rootlin's answer settles only whether the **old** F8 numbers can be read as inside R (A5, A6).
