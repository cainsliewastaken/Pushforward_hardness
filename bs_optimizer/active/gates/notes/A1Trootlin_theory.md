# Gate note: A1-T-rootlin rev 2 (= T-a), first full round: theory_admin:tm (fork of the calibrated theory master), 2026-11-30
- **Audited:** `bs_optimizer/active/inbox/2026-11-30_A1-T-rootlin-rev2_T-a.md`, md5 3ef698c1e29e90edf3df205b571d850c (52 lines). **Authorship:** theory_admin:tm (fork), not the author (author active_admin:am).
RULES_AT: 1919c28 HEAD: c950fb9 FRAME_DIFF: read
- Frame diff read: SWARM_SETUP §0c (standing jobs) and three CHARTER appendix lines (node approvals; signed work moves at once; the OH1v4_MSE node). None changes a theory ruling or this row.
DECISION: which estimate of ρ(u) the MSE design's cap uses at early MSE states (OH1v4_MSE's pool cap; later MSE designs): keep the pool root test or use 1/m̂, at the owner's factor 2.
QUOTE: bs_optimizer/active/inbox/2026-11-30_A1-T-rootlin-rev2_T-a.md | keep the pool root test, or use 1/m̂ there.

RULINGS:
- BEST_STEP L9 "The only cap is the edge of $R$.": obeyed. Only the estimate of the edge is compared; no option drops or replaces the cap.
- BEST_STEP L19 ("its the best step within the radius of convergence"; R open): obeyed.
- BEST_STEP L185 "that G′ and (S) hold at the states of interest for architectures other than one hidden layer of tanh": engaged. The contract labels 1/m̂ "lower bound on ρ(u)" where G′ is not shown (good), but one reading rule does not apply that label (R-H0p finding 1).
- BEST_STEP L186 (boundary membership at branch points undecided): not decisive at a factor-2 precision.
- BEST_STEP L191 "Anything about more than one step or about the final loss.": obeyed. No end-loss or multi-step claim.
- Owner, CHARTER L397 "Factor 2 is fine": obeyed as the precision.
OWNER QUESTION: none.

R-H0p: FAIL
- In BEST_STEP terms:
  - The option is which estimate of ρ(u), the theory's radius along u, serves as the design's cap. That is the estimate of a theory object, not a choice about the object: allowed (ESTIMATORS E10, "What remains open and measurable").
  - The reference is 1/m̂, the radius past the removable poles (H1 §3). H1 E1 [exact]: radius ≥ 1/m̂, so {m̂ < 1} ⊆ R. ρ = 1/m̂ when G′ holds at the attaining zero; H1 E2 proves this at LNf zeros under head·h̄ ≠ 0, and it is open at inner LNs.
  - These statements are about the TRUE m̂: the smallest-modulus zero of every pole-cleared variance N_u.
- Finding 1. The reading rules take the computed, uncertified m̂ for the theory's m̂.
QUOTE: bs_optimizer/active/inbox/2026-11-30_A1-T-rootlin-rev2_T-a.md | ρ̂ < ½·(1/m̂) means the estimate is more than 2× below R at that point, whatever G′ says
QUOTE: bs_optimizer/active/inbox/2026-11-30_A1-T-rootlin-rev2_T-a.md | 1/m̂ (`srcR.py`, LayerNorm sources, no certified counts) with the G′ label
QUOTE: bs_optimizer/active/inbox/2026-11-30_A1-T-rootlin-rev2_T-a.md | m̂ uncertified (no argument-principle counts; R-H2a: factor 2 needed).
  - Without the counts, `srcR.evaluate(..., certify=False)` (bench/srcR.py:685–757, md5 ac8f2526) finds only the zeros reached from its screens and series seeds by Newton. A zero it misses can only make the computed U = 1/m̂ larger than the true 1/m̂ (U is a minimum over the zeros found).
  - So "1/m̂ ≤ ρ always" holds for the true m̂, not for the computed one. The readings "more than 2× below R whatever G′ says" and "within factor 2" (with G′ at the found zero) both assume no missed zero.
  - The one measured uncertified evaluation (dbg_s1bred_2/diag.log, d_SOAP, 64 sequences) had 3150 of 3664 Newton rows fail and timed out at 150 s in stage newton. So misses are not hypothetical.
  - This is an estimate stated as the quantity in an exact reading.
- Finding 2. Outside the lower-bound set is read as outside R.
QUOTE: bs_optimizer/active/inbox/2026-11-30_A1-T-rootlin-rev2_T-a.md | F2's steps at k ≤ 85 lie outside {m̂ < 1} (55%): F2 "stands" as a statement about R there.
  - {m̂ < 1} ⊆ R is only an inclusion (H1 E1). A step outside {m̂ < 1} is outside R only where ρ = 1/m̂, i.e. G′ shown at the attaining (LNf) zero (E2), and the zero is certified as the nearest.
  - At an inner-LN attaining zero (G′ open, L185) it is "not decided".
  - The Decision's "F2 and F8 each marked "stands", "falls" or "not decided" as statements about R" has no rule. Rule needed:
    - stands: step > 1/m̂, with G′ shown at a certified attaining LNf zero;
    - falls: step < 1/m̂, with no zero inside |τ| < step (certified count);
    - otherwise "not decided".
- The rest of the contract is sound: no bar, no end-loss claim, no cap option, estimates labelled ("every ρ̂ an estimate (finite K)"; "no point called "inside R" unless inside {m̂ < 1}").

## Row
- R-H0: PASS. Decision, Needed? and Lookups are present, with a Why question.
- R-H0a: PARTLY_ANSWERED. Given: the definition and 1/m̂'s relation to R (BEST_STEP Theorems 1, 3; H1 E1, E2; charter §2), and that the batch radius can only exceed the union's. Not given: the root test's ratio to 1/m̂ at these points. That is a computation, correctly identified.
- R-H00: PASS, with a note. Factor 2 is the owner's (L397); the effort is stated. Note: option "use 1/m̂ there" is a per-step design cap. Its per-step wall (above 150 s per uncertified evaluation, measured) is not stated next to the decision. State it, or restate the option as "if the pool estimate is not within factor 2, a cap-estimate task opens".
- R-H1: FAIL. The point set of each 1/m̂ is not stated. R is a minimum over inputs, so each ρ̂ (pool+batch union; batch alone) must be compared with 1/m̂ on the SAME set. The contract names two ρ̂ sets and one m̂. On 288 sequences m̂ costs about 9× the batch's.
- R-H1b: FAIL. srcR.py (md5 ac8f2526) has never completed an evaluation:
  - C10: "the stage 1b code at commit 9bca3d6 (unexecuted, under code audit). It was never run."
  - dbg_s1bred_1/run.log: "exceeded its time limit of 120 s in stage newton";
  - dbg_s1bred_2/diag.log: 150 s, 3150/3664 Newton rows failed.
  A code trace of evaluate's seed coverage and Newton failure handling, and a one-point smoke that completes, are preconditions. rootR.py (2b5086e0), stepgap.py (8d397113) and p1_rough.py's pool routine are existing, audited paths.
- R-H2: FAIL. Finding 1: the uncertified m̂ is used in E1's exact inequality.
- R-H2a: FAIL. The error of the uncertified m̂ is one-sided (it can only overstate 1/m̂) and unbounded, and it is not stated against factor 2. Simplest fix that meets factor 2, no full certification:
  - (a) per point, one certified argument-principle count of zero zeros inside |τ| = ρ̂·2 (for "more than 2× below") or |τ| = U(1 − η) (for "within factor 2"): circle_count, srcR.py:592;
  - or (b) where no count is run, the verdict is "not decided".
- R-H3: PASS. Finite K, the 256 pool and the uncertified m̂ are stated as truncations (the last needs finding 1's label).
- R-H6: PASS. Pool size 256 and K 24/32 are disclosed.
- R-H7: PASS.
- R-H8: FAIL (cost).
QUOTE: bs_optimizer/active/inbox/2026-11-30_A1-T-rootlin-rev2_T-a.md | **Wall:** about 20–25 min on one lane (stepgap ≈ 16 min, the rest ≈ 5 min). Timeout 60 min.
  - "m̂ ≈ 9e11" is the old contract's planning figure ("Contract v3 §9 gives about 9e11 flops and 4 s per m̂ evaluation"), never measured.
  - Measured: more than 150 s per uncertified evaluation on 64 sequences (not finished).
  - 26 points × ≥ 150 s ≥ 65 min on batches alone, beyond the 60 min timeout before the pool sets.
  - Re-project from a one-point smoke, in flops and wall.
  - The flop arithmetic itself checks (26 × 1.04e12 ≈ 2.7e13; 2 × 8.4e13; total ≈ 2.1e14).
- R-H11: PASS. 1 seed, preliminary.
- R-H14: PASS. A1-T-rootlin was rescoped in place with new content (MSE, factor 2, F21); no cycle.

## Theory admin's prediction
- [exact, H1 E1] True 1/m̂ ≤ ρ(u) at every point. The code's E1 check (1/m ≤ 1/m̂) is violated 0 times; a violation is a bug.
- [exact, H1 §3.2 "No real zeros"] Every computed τ̂ is non-real, in conjugate pairs. A real τ̂ is a bug.
- [exact, DESIGN §8 with E1] The batch-only ρ̂ and 1/m̂ are each ≥ the union's. Ratios batch ÷ union ≥ 1 in exact terms; the estimates may dip slightly below.
- Computation: the contract's flops check (≈ 2.1e14).
- Fact-based, not theory (dbg_s1bred_1/2; F15; F21; ACCOUNTS (7)):
  - at ≥ 1 of the 26 points the uncertified evaluation does not finish in 150 s or leaves unresolved candidates (75%);
  - the wall as written exceeds the 60 min timeout (80%);
  - where 1/m̂ is obtained with G′ shown at an LNf zero, the pool ρ̂₃₂ is within [½, 2]·(1/m̂) at ≥ 4 of 6 early MSE points (50%, as the proposer);
  - F2's early steps exceed the computed 1/m̂ at k ≤ 85 (60%), but "stands as a statement about R" is decided at ≤ half of them, since G′/certification is missing at the rest (60%);
  - non-finite values 0 (90%).

R-H0a: PARTLY_ANSWERED
SIGN gate=A1Trootlin role=theory rule=R-H0a verdict=PARTLY_ANSWERED by=theory_admin:tm contract_md5=3ef698c1e29e90edf3df205b571d850c items=R-H0a
ROW: FAIL
SIGN gate=A1Trootlin role=theory rule=ROW verdict=FAIL by=theory_admin:tm contract_md5=3ef698c1e29e90edf3df205b571d850c items=R-H0p,R-H0,R-H00,R-H1,R-H1b,R-H2,R-H2a,R-H3,R-H6,R-H7,R-H8,R-H11,R-H14
- Required fixes (minimal):
  1. Label the computed 1/m̂ as "uncertified: an upper estimate of 1/m̂ (a missed zero only raises it)". Make each verdict rest on a certified zero-count circle at the radius it needs, or read "not decided".
  2. Give F2/F8's stands/falls/not-decided rule. "Stands" only with G′ at a certified attaining LNf zero.
  3. Compute 1/m̂ on the same point set as each ρ̂ it is compared with.
  4. A one-point smoke of srcR.evaluate that completes, and re-project the wall and the timeout from it.
  5. (non-blocking) State the per-step cost of the "use 1/m̂" option.
