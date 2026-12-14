# A4 — closed audit, rev 2 (closed dispatcher fork, job 20261214-004739_A4_audit_930a, 2026-12-14)

HEAD: 4ce72f0
CONTRACT: bs_optimizer/active/inbox/2026-12-14_0043_propose-next_active.md md5 1741eae23919e9d0f2b29857b08f5316 (verified)
VERDICT: PASS (no blocking finding; W1 to W3 are non-blocking)
Read: the contract and rev 1 (`2026-12-13_A4.md`) whole; closed/README.md C6 to C11; closed/FOLLOWUP_2026-12-01.md C-R1; closed/TRIGGERS_2026-12-01.md R6 lines; closed/INDEX.md (as held, C11 line at HEAD); `active/A4_variant_vs_published.md`; `active/inbox/2026-12-13_q1.r1.md`; STATUS.json A2 and A4; facts F1c, F14, F15; `bench/bso.py` (md5 9b09d4b0, matches) and `soap.py` (md5 d90c23e2, matches) at the cited lines and the step and refresh paths. No run, no GPU, no commit.

## RULINGS
BEST_STEP §8 L191, "Anything about more than one step or about the final loss." Obeyed as theory: the switch shares of the end gap are measurements of two codes, with counts stated as conventions (contract, Reading rule); nothing is called a theory result and the all-off check and shares are left to theory's prediction.
BEST_STEP L21, "No damping value, radius or fraction as an input." Obeyed: the switches are handling choices of an existing optimizer, not part of the theory's step; a non-finite run is "left R or unclassified".

QUOTE: bs_optimizer/active/inbox/2026-12-14_0043_propose-next_active.md | - **R-H0c closed:** C6 (the variant as a baseline: closed by charter §4; stays so). C11 (this diagnostic: reopened 2026-12-01). OH1 is closed; this does not reopen it.
QUOTE: bs_optimizer/active/inbox/2026-12-14_0043_propose-next_active.md | A cell whose gap (below) does not have one sign at all 3 seeds gets no switch runs.
QUOTE: bs_optimizer/active/inbox/2026-12-14_0043_propose-next_active.md | - **Tried before:** C6, C11; proposal A4 v1

## First item: R-H0c, already tried?
Never run. C11 is the entry for this question: not created on 2026-11-29 (decision value), reopened 2026-12-01 (C-R1), opened by the owner 2026-12-13 (closed/README.md C11, prompt 60). No fact holds a single-switch run.
C6 closes only the use of the re-implementation as a baseline. The contract runs `bso.run_bso` as the object being explained, not as a baseline, and its harness is labelled a stand-in. The variant ends at seed 5 exist (C6 table); they are re-measured here with 3 seeds, one pool and flags, and the contract states the C6 commit is not recorded.
OH1 (closed by the owner) and OH2 to OH5 are not reopened. q1.r1 (A2:q1, drafted, never run) splits one step of published SOAP and measures v handling against an exactly recomputed v; A4's switch d is permuted against M∘M-rotated v, and its states are its own. Not a duplicate.

## Row
R-H9 PASS: nothing is closed. The four C6 candidate causes and the leads D1, D2 are all switches (a to f), so the residual trigger left open in TRIGGERS_2026-12-01 §2 is covered; the residual check reports an incomplete list.
R-H14 PASS: one move in STATUS history (closed to active), then the owner's opening; a new reason each time.
R-H5 PASS: not a repeat; Needed? and Lookups present; differences from C6, C11 and proposal v1 stated; movement history stated.
R-H1 PASS: the six rows of the difference table match the code at the cited lines (bso.py L261 to L267, L344 to L348, L474; soap.py L153, L170, L180 to L182, L300 to L303, L412 to L417). The half-batch gradient and float types are named as non-switches and fall in the residual.
R-H3 PASS: the M∘M carry is named a truncation (THEORY §10.7).
R-H4 PASS: published SOAP is unmodified; F1c ends are reused; the harness is "never a baseline".
R-H11 PASS: 3 seeds, 3 cells; F14, F15 and the C6 table carried as preliminary.

## Non-blocking
W1. The gap-sign rule (contract, Runs 4) can drop both MSE cells: published SOAP at MSE 0.02 and 0.025 spreads 8.70 to 27.11 over seeds (F1c), and the variant is known at seed 5 only. A dropped cell then has no label, the stop condition names no such branch, and C-R1 (ii) (stalls) goes unread. Add to the reading rule: a cell with mixed gap sign is reported as "no consistent difference at this cell" (that answers C-R1 (i) there), and C-R1 (ii) is recorded as not read, staying open.
W2. `run_bso` seed 5 is not compared with the C6 table (10.60, 10.67, 1.3502). `bso.py` has changed since (md5 now 9b09d4b0), so print the difference; if the variant does not reproduce, G describes today's code and not C6's difference.
W3. The contract says q1.r1 saves states "on the statement that A4 reads those calls" and that A4 does not use them. q1.r1's saving of A4 states is then unused; drop it at q1.r1's next revision.

## Closed's own records (for the next closed merge, not the contract)
closed/README.md C11 and the closed/INDEX.md C11 line still name contract rev 1 (`2026-12-13_A4.md`); rev 2 replaces it.

## Audit of rev 3 (closed dispatcher fork, job 20261214-005406_A4_audit_2864)

HEAD: 9dcdfb5
CONTRACT: bs_optimizer/active/inbox/2026-12-14_0043_propose-next_active.md md5 99d6c46e1b8527c0c71816295ccb5bc9 (verified)
VERDICT: PASS (no blocking finding; W3 to W5 are non-blocking)
Read: the whole contract; its diff against rev 2 (36ada00 to f212b9b); F14 whole, F1c's header and MSE rows; the closed/INDEX.md C11 and OH1 to OH3 lines; knowledge/INDEX.md and ASSETS.md searched for refresh, rotation, permutation, DF51, DF52. No `bso_A4` log folder exists. No run, no GPU.

RULINGS (unchanged from the rev 2 section above): BEST_STEP §8 L191, "Anything about more than one step or about the final loss." Obeyed as theory: the end-gap and stall shares are measurements with counts stated as conventions. BEST_STEP L21, "No damping value, radius or fraction as an input." Obeyed: the switches belong to an existing optimizer.

QUOTE: bs_optimizer/active/inbox/2026-12-14_0043_propose-next_active.md | - **R-H0c closed:** C6 (the variant as a baseline: closed by charter §4; stays so). C11 (this diagnostic: reopened 2026-12-01). OH1 is closed; this does not reopen it.
QUOTE: bs_optimizer/active/inbox/2026-12-14_0043_propose-next_active.md | A cell whose gap (below) does not have one sign at all 3 seeds gets no switch runs and is reported as "no consistent difference at this cell".
QUOTE: bs_optimizer/active/inbox/2026-12-14_0043_propose-next_active.md | - **Stalls (read per run, not per cell):** F14's three stalling runs, each with its excess S over the pair's fine run (F1c ends)

First item, R-H0c, PASS: never run, and no fact holds a single-switch run or a stall run with a switch. C6 closes only the variant as a baseline; C11 is reopened as this task; OH1 to OH5 are not reopened. The added stall runs remove or add one handling choice each; F14 and F15 observe the stalls and test no cause, so they are not repeated.

Row. R-H9 PASS (nothing closed). R-H14 PASS (no move since rev 2). R-H5 PASS (Needed? and Lookups present, DF51 and DF52 now cited). R-H1 PASS (difference table unchanged in substance; the call-number schedule and the calls 12, 22, ... follow the end-of-call refresh cited for rev 2). R-H3 PASS. R-H4 PASS (published SOAP unmodified, F1c ends reused). R-H11 PASS (stall runs are one per (seed, rate) and labelled preliminary). The three S values agree with F14's end pairs: 16.8656, 15.1078, 54.1617.

The rev 2 items W1 (dropped cells, stall question unread) and W2 (variant against the C6 table) are answered in rev 3.
W3 (still open). The q1.r1 paragraph keeps the statement that q1.r1 saves states A4 reads; drop it at q1.r1's next revision.
W4. In the reading rule the S values and F1c ends are end loss ÷ floor (F1c, F14 column heading); `a4_switch.py` has to form r_x and G in that unit, not from raw held-out values.
W5. Closed's own records (closed/README.md C11, closed/INDEX.md C11) still name contract rev 1; for the next closed merge.

## Audit of rev 4 (closed dispatcher fork, job 20261214-050144_A4_audit_4a3a)

HEAD: 763ab69
CONTRACT: bs_optimizer/active/inbox/2026-12-14_0043_propose-next_active.md md5 ba68fee689b12dc6b542ad934c1fe3ba (verified)
VERDICT: PASS (no blocking finding; W6 to W8 are non-blocking)
Read: the whole contract; its diff against rev 3 (f212b9b to 9efda07); `bench/run_a4.sh`; the stall and D1 readout of `bench/a4_switch.py`; $SCRATCH/hn_logs/node/a4_smoke.log, a4_ends.log, a4_step.log; the a4 lines of done.txt and runs_unstarted.jsonl; the `bso_A4/` listing; knowledge/INDEX.md and ASSETS.md searched for refresh, rotation, permutation, A4, q1.r1; DF68 whole; closed/README.md C11 and the closed/INDEX.md C11 line. No run, no GPU, no commit.

RULINGS (unchanged from the sections above): BEST_STEP §8 L191, "Anything about more than one step or about the final loss." Obeyed as theory: the end-gap and stall shares are measurements with counts stated as conventions. BEST_STEP L21, "No damping value, radius or fraction as an input." Obeyed: the switches belong to an existing optimizer.

QUOTE: bs_optimizer/active/inbox/2026-12-14_0043_propose-next_active.md | - **R-H0c closed:** C6 (the variant as a baseline: closed by charter §4; stays so). C11 (this diagnostic: reopened 2026-12-01). OH1 is closed; this does not reopen it.
QUOTE: bs_optimizer/active/inbox/2026-12-14_0043_propose-next_active.md | No code change: the installed `run_a4.sh` and `a4_switch.py` are used as reviewed. Nothing is measured.
QUOTE: bs_optimizer/active/inbox/2026-12-14_0043_propose-next_active.md | - **Tried before:** C6, C11; proposal A4 v1

First item, R-H0c, PASS: still not run. The three earlier launches ended exit=3 before any arm (the three logs), a4_switch's command never started, and `bso_A4/` holds only the killed smoke's folder, so the _r2 labels repeat no result. C6 closes only the variant as a baseline; C11 is reopened as this task; no closed or held item is reopened by rev 4.
DF68 (q1.r1 seed 6, committed after the rev 3 audit) is the one new nearby fact: per step, one seed, partial run, v recomputed in the current basis against SOAP's stored v (|O_v|/d at most 0.031 at five states). It has no permuted-against-rotated arm and no switched end loss, so it answers neither the switch shares, the D1 contrast nor the stall reading.

Row. R-H9 PASS (nothing closed). R-H14 PASS (a relaunch of the same task after a launcher failure, not a move). R-H5 PASS (not a repeat; Needed? and Lookups present). R-H1 PASS (difference table unchanged; no code change). R-H3 PASS (the M∘M carry is named a truncation, now cited as Lemma 4.5a). R-H4 PASS (published SOAP unmodified, F1c ends reused). R-H11 PASS (3 seeds, 3 cells; stall runs labelled preliminary).

W4 from the rev 2 and 3 audits is answered in the code: r_x, S and G are formed from F1c's `end` field, in end ÷ floor.
W6. DF68 is not cited: Lookups and the q1.r1 paragraph predate q1.r1's seed-6 run. Cite DF68 (1 seed, preliminary) with the stall question at the next revision or in A4's fact. W3 falls with the same paragraph.
W7. The status says `a4_switch` "never launched"; it was launched and its command never started (runs_unstarted.jsonl L31, signal 15). The label is still unused in done.txt.
W8. Closed's own records (closed/INDEX.md C11: rev 3, RUNNING; closed/README.md C11: SIGNED, rev 3) are behind rev 4; for the next closed merge.
