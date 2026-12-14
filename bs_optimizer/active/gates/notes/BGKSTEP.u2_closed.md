# BGKSTEP.u2: closed note

## Audit of theory/inbox/BGKSTEP.u2.md, closed row (closed dispatcher fork, job 20261214-070037_BGKSTEP.u2_audit_b74a, 2026-12-14)
RULES_AT: 2762bfe0 (job HEAD). No gate signature lines: the verdict goes to code in the job's record block.
CONTRACT: bs_optimizer/theory/inbox/BGKSTEP.u2.md md5 8528f44ea916e2711bdd957e81e270b6 (md5sum checked)
DECISION: whether the diagonal order-1 transport of the carried prior goes to theory as a per-step cause, read from the sign of the prior against a fresh mean gradient at A1's t = 100 state.

RULINGS: (BEST_STEP.md §1 and §8 lines the note touches)
- "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." (§1): obeyed; no series result is claimed, the diagonal order-1 transport is named a stand-in.
- "Anything about more than one step or about the final loss." (§8, not proved): obeyed; the recursion is the code's memory update, and no statement about the loss or later steps is made.

## R-H0c (has it been done, planned or closed before?): FAIL
Read closed/INDEX.md and SUMMARY.md; DF88, DF1, DF2, DF24, DF82; BGKSTEP rev 6, BGPRIOR rev 5, CR56.r1, bench/bgk_read.py, node/done.txt.
No ⟨m⁻, ḡ⟩ (Euclidean) or |ḡ| has been read at these states, and part 1 is new. The sign the decision needs is planned in signed work that the note does not name:
- BGKSTEP's own labels bgkstep_mse_read_a1 and bgkstep_mse_read_a2 (rev 6; bench/bgk_read.py) read α_F = ḡ_F·G̃⁺m⁻ with a per-sequence SE at every saved state t = 10…100 of A1 and A2, from the same state files, on F = 2048 sequences (the same count as the note's 64 × 32 fresh sequences). Every row of the note's Part 2 is among them. G̃⁺m⁻ is the step's direction, so α is the sign that bears on the step. They have not run (node/done.txt: bgkstep_mse_a12 only) and follow in BGKSTEP's signed plan.
- BGPRIOR rev 5's bgprior_align_mse_a2 (conditional) reads α at A1's t = 100 state too; bgprior_align_mse reads it at A2's t = 100. Neither has run.
So line 19 ("Nothing reads ḡ at BGKSTEP's states") is wrong, and R-H0c's "nearest" entry misses both. What the new run adds is the unweighted product and |ḡ| on fresh training-sized batches; the note does not say why either changes the answer.

## R-H9 (closing): FAIL
DF88's Open (2) is the recorded gap this item covers. R2 ("No memory change from this item") and R3 ("close with that") end it from one seed and one state with no revive condition. R2 does not test the roughly fourfold factor that part 1a leaves to "the readings in the window are not one vector", and R3 is an unresolved sign. Neither outcome closes a gap (CHARTER compact L73): hold it, naming what would settle it (the α reads above; a second seed; consecutive readings saved).

## Other row items
R-H14 PASS: a new item, no directory move. R-H5 FAIL: as R-H0c; the Lookups omit BGKSTEP rev 6 and BGPRIOR rev 5. R-H1 PASS: gains, λ⁺ operator and mean gradient are named; the transport is called a stand-in. R-H3 PASS: order 1, diagonal and the refresh permutation are labelled. R-H4 N/A: no published optimizer. R-H11 PASS: preliminary, one run, one seed.

## Musts
M1 (R-H0c, R-H5; lines 19, 20, 49–50): name bgkstep_mse_read_a1, _a2 and bgprior_align_mse(_a2). Either drop Part 2 and apply the rows to α_F at these states when BGKSTEP's read labels land (no new script or run), or state what the Euclidean product and |ḡ| add that α_F cannot and why that can change the decision, ordered after those reads.
M2 (R-H9; lines 53–54, 57): R2 and R3 hold the open difference with a revive condition; they do not close it.

## Wording (never blocks)
W1. CR56 is not on hold: records/closed/bgprior-align-CR56.json reopened it (drafted as CR56.r1, CE). closed/INDEX.md's CR56 row still reads on hold; that update is the closed role's.

QUOTE: bs_optimizer/theory/inbox/BGKSTEP.u2.md | Nothing reads ḡ at BGKSTEP's states.
QUOTE: bs_optimizer/theory/inbox/BGKSTEP.u2.md | Record |ḡ| and close with that.
ROW: FAIL
VERDICT: BLOCK
