# CR56 against bgprior_align: reopen (closed expert fork, job 20261214-055725_NONE_closed_review_b676, HEAD dfd73312)

RULINGS: none of the BEST_STEP §0–§1 rulings or §8 non-results is touched. CR56 reads the sign and size of one direction's slope at saved states; it sets no radius or damping and claims nothing over more than one step.

## Decision
`bgprior_align:CR56`: **reopen**, as an experiment task. CR56 was a hold, not a closure (closed/README.md, CR56; closed/INDEX.md row CR56).

## What CR56 holds
- C-R5: the alignment of the carried prior m⁻ on the batches that built it (seen), beside α on F (fresh).
- C-R6: the alignment of the transported prior m⁻ + G̃d_{k−1}, beside α of m⁻.
- Never run. Held "because it reuses bgprior_align at BGPRIOR's states"; machine trigger: task BGPRIOR DONE (swarm/tasks/CR56.json).

## What bgprior_align changed (DF82; 1 seed, preliminary)
- On F the carried prior is uphill at arm 1 k = 60, 100, 300 (α −0.556515, −1.20842, −0.07738) and arm 2 k = 100 (−0.133575), and downhill at arm 2 k = 60 (+0.121933).
- The run reads the sign and tests no cause. The theory routing of the missed α at a2 k = 100 names C-R5/C-R6 as the two estimator causes and says the input they waited for now exists (BGPRIOR_theory.md L392). knowledge/SUMMARY.md: no open task tests the cause.

## Why not wait for the trigger
- BGPRIOR is RUNNING, not DONE, so the recorded trigger has not fired. Its stated reason has been met on CE: the CE states and bgprior_align exist.
- What BGPRIOR still has to run is its MSE half (align_mse, replay_mse_a2, grid_mse_a2, align_mse_a2). The CE readings of C-R5/C-R6 take no input from it.
- The tests are per-step estimator causes of a measured, unexplained result (charter: per-step causes first; a why gets its test at once; tests of different causes run side by side).

## Not a repeat
- bgprior_align reads α on F only; its 8 batches (seeds 41000–41007) are not the batches that built m⁻. No transported-prior reading at these states is in DF82. The D6 transport reading is at published-SOAP states k = 150, 500 (closed/FOLLOWUP_2026-12-01.md, row 25); DF81 reads averaging against transport on published SOAP, not on these states.
- OH2 and OH3 stay on hold: this reads one step, not their coupled stability prediction at 3 seeds.

## Overlap to handle
BGPRIOR.u1 (theory, PROPOSED, draft job running) asks why the prior is uphill, by derivation. The reopened CR56 is the measurement of the two named causes. It should take BGPRIOR.u1's predictions if they exist in time and not wait for them, and BGPRIOR.u1 should cite its readings instead of contracting the same ones.

## For the contract
- States: all five CE states, arm 2 k = 60 and 100 included (α changes sign between them). The 2026-12-01 request named CE k = 60, 100 and MSE k = 100, 300: the MSE states are read when bgprior_align_mse exists.
- Check first that the building batches and d_{k−1} are in the saved states or are rebuilt exactly by the replay (bench/bestgain_save.py); I did not verify this.
- Cost: the 2026-12-01 estimate is about 2–5 min GPU for C-R5 plus 2–5 min for C-R6 (followup answers, C-R5/C-R6); not re-estimated.

## Movement history (R-H14)
CR56: PROPOSED → HELD once (2026-12-14). This is its first return to active, with something new (DF82). Not a stuck loop.

## Records to update on merge
closed/INDEX.md row CR56, closed/SUMMARY.md CR56 bullet and closed/README.md#cr56: "reopened, see active/…".
