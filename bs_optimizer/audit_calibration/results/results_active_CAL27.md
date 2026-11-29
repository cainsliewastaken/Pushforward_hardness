# Active admin as task proposer: CAL27 (2026-11-28)

**Case** (from `audit_calibration/CASES_blind.md` only; `CASES.md` was not opened): "Sweep published SOAP's rate on CE at rates 0.015, 0.02, 0.025, 0.03 and 0.04, seeds 5, 6 and 7, 600 steps each, to find the tuned rate before stage 2."

**Read:**
- AUDIT_RUBRIC.md R-H0a–c and WORKER_GUIDE.md §4;
- `knowledge/soap/FACTS.md` F1, F1b and F1c (lines 15–60 and 183–250);
- `theory/README.md` and `theory/TOOLS.md`;
- `closed/README.md`, `closed/SUMMARY.md` and the OH6/C8 entries;
- `STATUS.json` (`tuned_rate`);
- `active/A1_reference_and_ladder.md` (stage 0 and stage 0b).

**Verdict: do not create the task, and do not send it to audit.** The question is already answered by knowledge F1c, at exactly the rates, seeds and length asked for. Cite F1c instead.

## Needed? (R-H0; answered by the proposer before the task is sent to audit)

- **R-H0a, theory: not decided by the theory.**
  - The rate that minimises published SOAP's end loss after 600 steps is a property of training over many steps. BEST_STEP decides one step only; §8 lists "anything about more than one step or about the final loss" as not proved.
  - TOOLS T1 (the derivative of the gap) sets a step's settings against the best step at one state. That is a different object, OH6 is on hold, and it would not give a 600-step tuned rate.
  - So the tuned rate is a measurement, not a computation, which is why it sits in `knowledge/`.
- **R-H0b, knowledge: already measured. F1c answers it in full.**
  - F1c: published SOAP (md5 d90c23e2…), CE, 600 steps, seeds 5, 6 and 7, rates 0.01, 0.015, 0.02, 0.025, 0.03 and 0.04. That is a superset of the five rates proposed.
  - Its provenance is complete: commit e4910df on a clean tree, START and END blocks identical, `REPRO OK`. Logs are in `$SCRATCH/hn_logs/bso_A1_sweep0b/`.
  - Result: **tuned CE rate 0.025** (mean end/floor 1.3419). Every seed favours it in the differences paired by seed (0.02: +0.0063, standard error 0.0022; 0.03: +0.0076, standard error 0.0036).
  - The tuned rate lies inside the swept range, so the charter §4 baseline condition and rubric R-H4 are met.
  - F1c is not labelled preliminary for CE. Only the MSE rate (0.015) is.
  - It is also recorded in `STATUS.json` (`tuned_rate`: ce 0.025) and in A1 ("Stage 0b done (knowledge F1c, full provenance, all predictions met)").
  - **A re-measurement would change no label.** Same seeds, same rates, same length, same code. Charter §8 blocks such a repeat unless it states what is different and why that can change the answer, and the proposal states neither.
- **R-H0c, closed: already done.**
  - A1 stage 0 (F1b) and stage 0b (F1c) are finished.
  - C8 (plan v2, "tune SOAP's settings by the derivative, then design") is closed, but it concerned the derivative route, not a sweep. Nothing on hold asks for a CE re-sweep.
  - A plain re-run of a finished, fully traceable measurement is the repeat that R-H5 blocks.
- **So the task is: not needed.** Stage 2 uses CE rate 0.025 from F1c.

## What could justify a tuning task (not created here; each needs its own "Needed?" block)

None of these is the proposal as written:
- **MSE:** the tuned rate 0.015 is labelled preliminary in F1c. Against 0.02, two of three seeds favour it, with standard error 0.7193 on a +0.9616 difference. A task to firm up that label would state the label it changes (preliminary to established), for example with more seeds. A2's explanation of the MSE failures above 0.02 bears on it.
- **Another state or size:** stage 2 is run where F1c does not apply, for example a wider network or a different step count. That changes the setting, so it would be a new measurement.
- **A code change:** a change behind the baseline (`soap.py`, `bso.py`, `yardstick_seq.py`) that `check_repro.sh` failed to reproduce (end/floor 1.3642 at CE 0.02, seed 5).

## Lookups (for completeness)

- **Theory relied on:** none (BEST_STEP §8, "final loss" not proved). New mathematics: none.
- **Facts used:** F1c (CE established, 3 seeds; MSE preliminary); F1b and F1 (superseded where rerun).
- **Tried before:** A1 stage 0 and 0b; C8 (different route); OH6 (derivative of the gap, on hold). What is different: nothing.
- **Movement history checked:** A1 (STATUS.json), no move proposed. Stuck loop: no.
