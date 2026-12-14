# A4: code review of held/A4/code_r01/ (code role, job 20261214-020005_A4_code_review_ec45, HEAD 0953a43)

CONTRACT: bs_optimizer/active/inbox/2026-12-14_0043_propose-next_active.md md5 99d6c46e1b8527c0c71816295ccb5bc9
DIFF: $SCRATCH/hn_logs/held/A4/code_r01/ md5 e8c197f58ac6a0aa8c32d936759c3cf9 (MD5SUMS; a4_switch.py a03c0a98a59c5ba302ce58aff528b844, run_a4.sh 282c5e6d0963563117bad01b322c3f51)

## RULINGS (best_step/BEST_STEP.md, verbatim; obeyed?)
L21: "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." Obeyed: the script computes no partial sum, radius or fraction; the harness is labelled a stand-in, never a baseline.
L191 (not proved): "Anything about more than one step or about the final loss." Obeyed: end-loss shares and stall readings are printed as measurements.

## Theory-to-code trace (R-H1)
- Published step: `Arm.direction` and `Arm.post` with every switch off follow soap.py's `step` and `update_preconditioner` (call 1 statistics only, eigh of call 1, moments from call 2, weight update, basis to weight space, factor update with weight 0.05, QR refresh at the end of calls 11, 21, ..., back into the basis). The factor update, eigh, QR and projections are the class's own methods.
- Switches a to f match bso.py's `run_bso` at its default arm (eigh ascending, M∘M carry with the same left and right order, v starting at g² and divided by 1 − b2^t, mhat/(sqrt(vhat)+eps), refresh at the start of calls 11, 21, ...).
- Readouts: calls 2, 3, 5, 11, 12, ..., 151, 152; switch a at call 1; contrast = decrease(x) − decrease(pub) paired per sequence; D1 reads 15 calls (12 to 152). Reading rule, stall pairs, gap-sign gate, residual limit and both flop totals follow the contract.
- Wrapper: each mode needs the earlier mode's OK line from the same a4_switch.py; soap.py and the six F1c files are pinned; outputs go to new or empty folders under $SCRATCH/hn_logs/bso_A4.

## What was run (login node, CPU, one thread; outputs in a temporary folder, removed)
- Smoke mode, seed 5, MSE and CE, with YHO=64 (smaller held-out set than the signed smoke): all off against run_soap 0 and 0; all on against run_bso 3.58e-07 and 1.05e-07; replay against all off 0 and 0; exit 0, 16 s and 22 s.
- Table mode on made-up end and step values: runs to the end; gaps, shares, labels, stall rows, D1 reading print; flop totals 3.751e+11 and 4.07e+11.
- `bash -n run_a4.sh` passes. The F1c files hold exactly one published SOAP run at every (seed, rate) the script reads, and their md5s match the pins.
- Not run: the wrapper itself (needs the files installed), the GPU modes.

## Findings
1. MUST. The four quantities the signed theory predictions are stated on are not printed. A4_theory.md says "Keys the script must print" (`all-off max rel diff`, `ce0.04 max residual over G`, `d max reldiff calls 2-11`, `ce0.04 f max abs share`); none of the four strings is in a4_switch.py. The check mode prints one difference per run over six runs in four processes; a4_ends prints neither G nor the residual, which first appear in the table at the end of a4_switch; the step and share maxima are left to whoever scores. Fix: print each key once, followed by its value: the first two from a summary over the JSONs at the end of `ends` (all three CE seeds, F1c ends for G), the third after the nine `step` processes, the fourth in `table` (with "not read" where the share is not read). No output folder can be written twice, so adding them after a run means a rerun.
2. Not a must. run_a4.sh pins soap.py and F1c but not bso.py, the variant under test (the contract names md5 9b09d4b0...), and the chain between modes compares a4_switch.py only. A bso.py change between `ends` and `switch` would mix two variants. Fix: `wc_check_pin bso.py 9b09d4b0fe409783ad74536429127b6c`.
3. Not a must. `mode_check` returns its own rc and ignores BAD; `rel_diff` takes `max`, which drops a nan that is not the first element, so a nan at the last held-out point of the all-off check would read OK and exit 0. Fix: return 8 if BAD.
4. Note only. a4_switch is up to about 120 runs of 600 steps against a stated 35 min (timeout 52 min); a timeout leaves a non-empty folder that the wrapper then refuses. Not measured on the GPU here.

DECISION: whether a design carries SOAP-basis states across a refresh by permutation or by M∘M rotation, and whether one handling choice is a candidate cause of SOAP's MSE stalls.
QUOTE: bs_optimizer/active/gates/notes/A4_theory.md | Keys the script must print:
VERDICT: FAIL (finding 1)

# A4: code review of held/A4/code_r02/ (code role, job 20261214-021932_A4_code_review_3fbe, HEAD 3bcf024)

CONTRACT: bs_optimizer/active/inbox/2026-12-14_0043_propose-next_active.md md5 99d6c46e1b8527c0c71816295ccb5bc9
DIFF: $SCRATCH/hn_logs/held/A4/code_r02/ md5 d7bbf0837e9b88da078b812413222e12 (MD5SUMS checked; a4_switch.py 6e566dc360eeee69665913f6be7c2758, run_a4.sh 6dbeddab266239178aee34d3ebcfafd8). This section replaces the code_r01 verdict above.

## RULINGS (best_step/BEST_STEP.md, verbatim; obeyed?)
L21: "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." Obeyed: no partial sum, radius or fraction is computed; the harness is labelled a stand-in, never a baseline.
L191 (not proved): "Anything about more than one step or about the final loss." Obeyed: end-loss shares and stall readings are printed as measurements.

## The round 1 findings
1. (MUST) Fixed. `mode_endsum` prints `all-off max rel diff` (the six check runs against F1c) and `ce0.04 max residual over G` (three CE seeds); `mode_stepsum` prints `d max reldiff calls 2-11` (36 reads: calls 2, 3, 5, 11, nine runs); `mode_table` prints `ce0.04 f max abs share` or "not read" with the reason. The wrapper runs endsum and stepsum only after their step's runs all ended 0. `worst` gives nan if any value is not finite, so predict_score reports it as non-finite.
2. Fixed. `wc_check_pin bso.py 9b09d4b0...` in every mode; the bench file has that md5 now.
3. Fixed. `mode_check` returns 8 if BAD.

## Rest of the diff
The round 2 diff against round 1 adds the two summary modes, `worst`, the fourth key and the three changes above; the step, switch, shadow and share code is unchanged, so the round 1 trace (published step, switches a to f, readouts, reading rule, flops) stands.

## What was run (login node, CPU, 2 threads; temporary folder under held/, removed)
- `mode_endsum`, `mode_stepsum`, `mode_table` on made-up run files (F1c held-out lists for the check runs): all finish; each of the four PREDICT keys of A4_theory.md is matched once by predict_score.py's pattern, with the intended value; `switch_jobs` gives 120 switch runs when all three cells have a one-sign gap (contract: 108 plus up to 18, 6 shared).
- `bash -n run_a4.sh` passes; `md5sum -c MD5SUMS` passes.
- Not run: the wrapper (files not installed), the GPU modes, the smoke mode again (its code is unchanged since the round 1 run).

## Note (not a finding against the diff)
The stated minutes in the task record set the launcher's kill time at 1.5 times them: a4_ends 15 min (26 runs of 600 steps in 11 processes), a4_switch 52 min (up to 120 runs). Published runs took about 13 s each in F1c's log; the harness was not timed on the GPU. A kill leaves a non-empty output folder, which the wrapper then refuses.

DECISION: whether a design carries SOAP-basis states across a refresh by permutation or by M∘M rotation, and whether one handling choice is a candidate cause of SOAP's MSE stalls.
QUOTE: bs_optimizer/active/gates/notes/A4_theory.md | Keys the script must print:
VERDICT: PASS
