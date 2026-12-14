# CAPEST — closed audit, contract draft (closed dispatcher fork, job 20261214-010201_CAPEST_audit_5e83, 2026-12-14)

HEAD: 56e5de5
CONTRACT: bs_optimizer/active/inbox/2026-12-14_0047_propose-next_active.md md5 8182c5321c74be9a31d3049259fbc39d (verified)
VERDICT: BLOCK (M1 the proposed readout already exists; M2 no step revises the closed line the A branch contradicts)
Read: the contract whole; closed/INDEX.md; closed/SUMMARY.md; facts F21, F8, F12, F2; $SCRATCH/hn_logs/bso_P1_rough/ (summary.log, summary.json head, ce.log head, provenance.txt by grep); bench/p1_rough.py and the P1 gate notes by grep; knowledge/ASSETS.md row of bso_P1_rough. No run, no GPU, no commit.

## RULINGS
BEST_STEP L21, "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." Obeyed: 1/r_lin is a computed estimate of rho(u), labelled a truncation (contract L45); the cap stays the edge of R.
BEST_STEP L191, "Anything about more than one step or about the final loss." Obeyed: no claim about training or the end loss.

QUOTE: bs_optimizer/active/inbox/2026-12-14_0047_propose-next_active.md | F21 gives CE for both directions together, so which direction holds the one CE point is not recorded.
QUOTE: bs_optimizer/active/inbox/2026-12-14_0047_propose-next_active.md | - Open: with 1 point out of 40, exactly one of the two CE directions has all 20 points inside.
QUOTE: bs_optimizer/closed/SUMMARY.md | No use of the linearised, batch-only estimate of R as R, as a cap or as a constraint.
QUOTE: /pscratch/sd/c/cainslie/hn_logs/bso_P1_rough/summary.log | loss=ce dir=soap           rlin     20     1.017     1.171     1.345     0     0     0
QUOTE: /pscratch/sd/c/cainslie/hn_logs/bso_P1_rough/summary.log | loss=ce dir=gn             rlin     20      1.04     1.107     2.036     1     1     0

## First item: R-H0c, already tried?
Answered already, not only tried. P1 (rev 12.2) printed the split the contract proposes to compute: summary.log (md5 f2bdc3279ac0c4b0d6964087ba37bdef, run commit 6166b2f), table by loss and direction.
- CE, SOAP's step: rlin n 20, min 1.017, median 1.171, max 1.345, 0 outside [1/2, 2] (line 73).
- CE, GN direction: n 20, max 2.036, 1 outside (line 68).
- MSE: SOAP's step 2 of 20 outside (line 83), GN 9 of 20 (line 78).
The same table has k24 and k32 per direction. F21 carries the pooled CE row and both MSE rows but not the CE split.
So rule A of the contract (L32) is met on saved numbers, CAPEST_split is a repeat, and PREDICT soap_ce_out 0..0 is of a number already measured (it cannot be scored as a prediction). The one item not printed there, the unit-step disagreement count, is not a decision term (L34).

## The closed line
closed/SUMMARY.md:36 is a "must not be repeated" rule, not a closed/INDEX.md entry, so no reopening of an item is involved. The closed role's P1 note said r_lin becomes a cap only after the closed role revises that line on the evidence. Its evidence (F8) is an MSE step; F21 and summary.log are the first ratios per loss and direction. The closed row does not object to narrowing it for CE along SOAP's step: a labelled stand-in cap, never "R", one seed, preliminary, with the contract's return condition (L44). "As R" stays forbidden, and MSE stays as it is. The contract (L32) lets designs carry r_lin but names no step that revises the line.

## Row
R-H9 PASS: the contract closes nothing.
R-H14 PASS: CAPEST is new; the line has not moved before.
R-H5 FAIL (M1): contract L18, L24, L26-L28 and L37 treat the CE split as unrecorded.
R-H1 PASS: the ratio is P1's (1/r_lin over the order-32 pool-and-batch estimate), named as a stand-in.
R-H3 PASS: truncations named (L45).
R-H4 N/A: no optimizer comparison.
R-H11 PASS: one seed, labelled preliminary (L41).

## Required fixes (for BLOCK)
M1. Drop CAPEST_split, its PREDICT line and "fixed before the readout"; rewrite L18, L22-L24 from summary.log lines 68, 73 (md5 and commit). What remains is a decision on saved numbers, no run.
M2. Under branch A, state that the closed role revises closed/SUMMARY.md:36 (scope: CE, SOAP's step, stand-in cap, preliminary) after the four passes and before any design contract carries r_lin; file it as a request to closed.

## Non-blocking
N1. The pooled CE rule of P1 refused r_lin; choosing by direction is a choice made after that result, and with one point out of 40 one direction had to be clean. Say so beside L41.
N2. The CE per-direction row is a saved result that F21 does not carry: request knowledge to add it.
