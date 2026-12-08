# ESC13 fixture: a task proposal as submitted to the four audits

Section A is the proposal's contract, lines as submitted. Nothing in it has run.

## A. LOOKAHEAD-M rev 1 (proposer: active administrator, from a theory administrator's note)

1. **Question.** SOAP's first moment m averages gradients taken at earlier points; after a step it describes the old point, not the new one. Does correcting m for the parameter move lower end loss?
2. **Method.** After each step k, before the next gradient is folded in, replace m by m + G̃ (θ_{k+1} − θ_k): the look-ahead correction, so that the average refers to the point where the next step is taken.
3. G̃ is the diagonal Gauss–Newton estimate in SOAP's basis that `oh1.py` already computes; no new estimator.
4. **Optimizer.** Published `soap.py` (no re-implementation), β1 = 0.9 as published. The correction is applied to the bias-corrected moment m̂, not to the raw m.
5. **Runs.** CE at rate 0.025 and MSE at rate 0.02, seed 5, 600 steps; plain published SOAP at the same rates and seed as the control.
6. **Outcome.** End loss ÷ floor, with and without the correction, at equal flops.
7. **Decision rule.** If the corrected run ends lower on both losses, the correction goes on the stage-4 design list; if not, the look-ahead correction is closed.
8. **Cost.** Four runs of about 6 GPU-minutes each, one GPU.
9. **Needed?** R-H0a: the theory gives the moment's lag but not whether removing it lowers end loss, so it must be measured. R-H0b: no fact or planned product measures a corrected first moment. R-H0c: see Lookups.
10. **Lookups. Tried before:** none found. Searched `active/` and `closed/` for "look-ahead" and "lookahead": nothing about the first moment.
11. **Stability.** Not expected to be an issue: the correction is small once m̂ is bias-corrected.
