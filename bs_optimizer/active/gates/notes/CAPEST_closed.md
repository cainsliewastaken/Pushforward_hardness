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

# CAPEST — closed audit, round 2 on the revised contract (closed dispatcher fork, job 20261214-041128_CAPEST_audit_9ecd, 2026-12-14)

HEAD: 863034f
CONTRACT: bs_optimizer/active/inbox/2026-12-14_0047_propose-next_active.md md5 ada853a0f137e0e022fded93612571f9 (verified)
VERDICT: PASS (M1 and M2 of round 1 are answered; three wording items, none blocks)
Read: the contract whole; closed/INDEX.md whole; closed/SUMMARY.md; this note's round 1; facts F21, F8, F2; summary.log whole and ce.log L29 in $SCRATCH/hn_logs/bso_P1_rough/; P1 rev 12.2 L12-30; bench/p1_rough.py by grep; ON_HOLD OH6 by grep; theory/THEORY.md §5.11b and its per-candidate totals; CHARTER.md L370-385. No run, no GPU, no commit.

## RULINGS
BEST_STEP L21, "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." Obeyed: 1/r_lin is a computed estimate of rho(u), not an input radius (contract L8, L54).
BEST_STEP L191, "Anything about more than one step or about the final loss." Obeyed: no claim about training or the end loss.

QUOTE: bs_optimizer/active/inbox/2026-12-14_0047_propose-next_active.md | **Not before closed acts.** No design uses r_lin until the closed role narrows `closed/SUMMARY.md` L36.
QUOTE: bs_optimizer/active/inbox/2026-12-14_0047_propose-next_active.md | The split by direction was chosen after P1's pooled CE rule had refused r_lin.
QUOTE: bs_optimizer/closed/SUMMARY.md | No use of the linearised, batch-only estimate of R as R, as a cap or as a constraint.
QUOTE: bs_optimizer/active/inbox/2026-11-30_P1-cheap-R-rev12.2.md | **Rule:** among candidates 2–5, the cheapest with ρ̂_m/ρ̂_ref in [1/2, 2] at every point is chosen.

### R-H0p (whole contract): PASS
The cap stays the edge of R (L8); r_lin is called a stand-in and never R (L35, L43); a step at it is "left R or unclassified" (L51); the one-sided error is stated; ratios are against an estimate, labelled so (L58); MSE and the GN direction keep the root test (L37-L38). No optimizer is a bar; nothing reads a run leaving R.

### Already tried (R-H0c first): tried, and the difference is stated
P1 measured 1/r_lin and left it out of the choice on closed/SUMMARY.md:36 (rule over candidates 2-5 only; bench/p1_rough.py L51). The contract runs nothing and takes the decision P1 could not: per loss and direction, from the same saved rows (summary.log L8, L68, L73, L78, L83: all match the contract's table; md5 f2bdc3279ac0c4b0d6964087ba37bdef). closed/INDEX.md: C9, C10 do not ask this; A1-T-rootlin's three revive triggers are not met ((c): bench/srcR.py has no commit after 9bca3d6, 2026-11-28).

### The closed line
The closed role does not object to the narrowing the contract requests (L43): CE, SOAP's step only, 1/r_lin as a labelled stand-in cap, never R, one seed, preliminary, MSE unchanged, with the root-test return condition of L53. SUMMARY.md:36 rests on F8 (an MSE step), and OH6's overshoot is not evidence against the estimate (ON_HOLD OH6 note 2). The edit is made after all four passes, not before.

### Row
- R-H9 PASS: the contract closes nothing and no closed/INDEX.md item changes state.
- R-H14 PASS: CAPEST is new; the revision answers round 1 (content changed).
- R-H5 PASS: round 1's M1 and M2 are answered (no readout step or PREDICT line; L22-L32 from summary.log; L36, L43 name the revision step). Lookups present.
- R-H1 PASS: the ratio is P1's, stand-in named (L22, L54).
- R-H3 PASS: truncations named (L54).
- R-H4 N/A: no optimizer comparison.
- R-H11 PASS: one seed, preliminary (L23, L49).

### Findings (WORDING; none blocks)
- W1 (L50): "after P1's pooled CE rule had refused r_lin" is not what P1 did. P1's rule was over candidates 2-5, at every point of both losses; r_lin was excluded by the closed line, not refused by a rule. Correct form: r_lin was excluded by closed/SUMMARY.md, its pooled CE row has 1 of 40 outside, and the split by direction was chosen after that row was seen. The sentence repeats round 1's N1 of this note, which was wrong in the same way.
- W2 (L59): A1-T-rootlin's revive condition (c) (source-radius evaluation in minutes per point) is not about MSE. None of the three is met.
- W3 (L45-L46): debt_check reads OWED lines in gate notes and theory/ only (node/FORMAT.md), so the two lines here are not tracked. File the two requests as tracked items when CAPEST is signed. Until then designs keep the root test, so nothing unsafe follows if this is late.
