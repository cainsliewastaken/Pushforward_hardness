# Closed-admin delta audit: A1 stage 1a contract v5 (`proj/A1_stage1a_contract_v5.md`)

Role: closed admin (charter §7). I passed v4 (`active/audits/v4_closed.md`) with one condition and notes N1-N3. I did not write v5. I ran no code and edited no file except this one.
Read: v4 audit; v5 and its diff against v4; refreshed `STATUS.json` and `active/A1_reference_and_ladder.md`; `AUDIT_RUBRIC.md` (closed-admin row). The changes do not touch `closed/README.md` or `ON_HOLD_2026-11-28.md`, so I did not reread them; the C6, C8 and OH6 entries checked in `STATUS.json` are unchanged.

```
VERDICT: PASS (no blocking items; the v4 condition is met)
```

## v4 condition

**Met.** My condition was raised on a stale copy. On the refreshed copies:
- `STATUS.json` `baseline.source` reads "knowledge/soap/FACTS.md F1c".
- `active/A1_reference_and_ladder.md` line 108 records the MALA cross-check as pending its own contract, with its criterion and cost.

v5's statement that these edits were made (commit 56334ee) is therefore true. I did not check the commit hash itself.

## Notes

- **N1 (`ceiling` settings): applied.**
  - $D$[:256] is now used only for the in-loop edge check.
  - The final rescale and the choice of rate use all of $D$, as in `stepgap.py` lines 144-170.
  - No stale "rate chosen on $D$[:256]" text is left.
- **N2 (`lbmin` name): applied.** K4 now says "capped at 0.999 of the linearised edge on $D$" and keeps "not the F8 quantity".
  - Minor: my suggested words "a stand-in, not an R-bounded optimum" were not added. The cap wording already blocks reading it as R-bounded, so this is not required.
- **N3 (exit rule against naming): applied, by a stronger fix (V4-1).**
  - The continuation clause is gone. The stop at $\hat\rho_D(24)\le1$ is now the bracket's outer point.
  - The inner point is found by stepping back until a point passes at both orders, which matches item 4's feasibility definition.

## New in v5: repeats, conflicts, loops

- The new items are the norm-vector saving, the validation order, the md5 pin, the subset check of imported files, the manifest, the `max_eval` setting and the step-back.
- These are provenance and validation mechanics. None repeats closed or on-hold work.
- None uses a re-implementation as a baseline, so there is no conflict with C6 (the baseline is still published SOAP at 0.025, F1c).
- None tunes SOAP by the derivative, so there is no conflict with C8.
- None settles an OH6 condition.
- **No stuck loop.** A1 has no `history` entry. v5 makes new content changes in response to the v4 audits, and each run still ends within 300 iterations. The step-back can take at most 12 steps.

## Scores (my items)

- R-H9 Closing: PASS. Nothing is closed. The deferrals (1b, the other 7 states, the N=2048 rerun, MALA) are recorded.
- R-H14 Stuck loop: PASS.
- R-H5 Not a repeat: PASS.
- R-H1 Object identity: PASS. No $d^*$ label appears, the stand-in naming is kept, and the feasibility definition is now consistent with the exit rule.
- R-H3 Truncations: PASS. R is the root test at orders 24 and 32. The linearised edge is used only for building starts and for the labelled `lbmin` cap.
- R-H4 Baseline: PASS (F1c, rate 0.025, one rate for all objects).
- R-H11 Seeds and states: PASS. All results are labelled "1 seed, 1 state, preliminary".

## Non-blocking

- **NB1 (R-H1).** The step-back rule ends at "the start", but it does not say what is reported if the start fails at order 32. Add one line: then the run has no feasible point, and it is reported under branch (e).
