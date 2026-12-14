# E9R.u1.m1: closed audit (dispatcher fork of the closed expert, job 20261214-103823_E9R.u1.m1_audit_8c88, HEAD 1b71fd15)
Contract: bs_optimizer/theory/inbox/E9R.u1.m1.md, contract_md5 d3eccf7fd3c3e169379005b8ad96538a (md5sum checked). Verdict in the job's record.

## RULINGS (best_step/BEST_STEP.md, the one the contract touches)
- §8: "Anything about more than one step or about the final loss."
- Obeyed: the split is an identity on measured series; L65 refuses a reading at another decay; no statement about training, the best step or R.

## First item, R-H0c: not tried (PASS)
closed/INDEX.md and closed/SUMMARY.md read whole: no entry splits a memory's displacement into window and movement. Nearest items, none settling it:
- OH5 (on hold): a measured gain in place of SOAP's beta1; OH2 / OH3: transport on SOAP's memory. Neither measures the age weighting of a displacement. T1 sets no decay, so nothing here meets or revives them.
- P7 (on hold): memory horizon and lag of the operator, not the weights of a gradient memory.
- q1.r1.u3 (DLND_22/52/97 missed): the same factor D-bar, but SOAP at two rates on MSE. Another question.
- No saved record holds D-bar at a second decay; the parent run holds d_a and D-bar at each arm's own decay only. Not flawed by design: theory/THEORY.md gives no size for d_a.

## Checked against files
- bench/e9ru1_mem.py: D-bar sums over t = 1..k only (cp = c[:k]), age a = k - i, SOAP c[0] = 0, so the formula at L24 is the code's and beta^a cancels as L25 says (the age-0 weight of weights() is not in the sum).
- ROW lines of $SCRATCH/hn_logs/bso_E9Ru1/mem/log.txt (L27, L45, L63, L81): D-bar 0.213821 / 0.263547 and 0.0458928 / 0.0522556 match the table; the window and movement entries follow from the four table values in both orderings.
- records/scores/e9ru1_mem.json: the miss this task answers (split into weights and movement, no run) is the question the note answers.

## Row
- R-H9 PASS: nothing moves to closed/; "no further run or derivation is owed on D-bar" is an effort decision with revive triggers T1, T2, not a closure of a direction.
- R-H14 PASS: new task from one miss; no directory move.
- R-H5 PASS (W2). R-H1 PASS. R-H3 PASS: no truncation in the split. R-H4 N/A: published SOAP and Muon only as the source of states; nothing ranked. R-H11 PASS: 1 seed, CE, two states, preliminary, V2 failure stated.

## Findings (wording, non-blocking)
- W1, L72: the single-step gap (1.36-1.51x) is recorded [open] with no disposition; T1 and T2 do not concern it. Add a line: no task, because no current decision depends on it, with the trigger that would open one. The knowledge record of this split should carry it (R-H15).
- W2, L83: Lookups lacks tried-before, movement history and facts produced (WORKER_GUIDE §4). Add: OH5, OH2/OH3, P7, q1.r1.u3 consulted, none the same question; new task, no movement; produces one fact of the split, no asset.
- W3, L15: state both parts in the result sentence; movement offsets 58% and 78% of the window part (preliminary).
- W4, outside this contract: e9ru1_mem ended at its Verification 2 (exit=9), so E9R.u1's why stays open, and no active/inbox file repairs the check or follows it up yet. T2 (L74) and "why s differs (E9R.u1)" (L72) rest on that follow-up; E9R.u1 needs one (its fact job is pending).

DECISION: whether D-bar's gap between the two memories gets a further run or derivation
QUOTE: bs_optimizer/theory/inbox/E9R.u1.m1.md | R-H0c closed: not tried.
VERDICT: PASS (W1-W4 wording)
R-H0c: not_tried
ROW: PASS
