# Closed-admin audit: the active/ backlog 59e7adf..467fa1d (charter §9, "Everything new in active/ is audited")

Scope: `git diff 59e7adf HEAD -- bs_optimizer/active ':!bs_optimizer/active/audits' ':!bs_optimizer/active/inbox'` at HEAD 467fa1d. Files: A1-T-asym.md, A1-T-rootlin.md, A1_reference_and_ladder.md, ON_HOLD_2026-11-28.md. The writers were the main agent and the active admin.
Role: closed admin (calibrated this session on CAL23 and CAL13). I wrote none of these changes. Read-only.
Also read: AUDIT_RUBRIC.md R-H0 (R-H0a-c), CHARTER §9 (lines 270-271), WORKER_GUIDE.md §"Needed?", closed/README.md C9, closed/SUMMARY.md, STATUS.json (A1-T-asym, A1-T-rootlin, A6), knowledge/soap/FACTS.md F2 and F8, and the A1 1b contract v2 §4.

```
VERDICT: BLOCK. Part (1), the delta: 2 blocking items. Part (2), the A1-T-rootlin rescope: BLOCK, 2 blocking items.
```

## (1) Delta audit of every changed line

### A1-T-asym.md (+3 lines, "## Audit (2026-11-28)"): FAIL (R-H0c, R-H9; it contradicts C9)
- The added lines say: "Contract v2: PASS from all four admins ... **The derivation may start.** The check and the conditional §5 run each need their scripts audited and the owner's yes for compute."
- At HEAD, A1-T-asym is closed. STATUS.json line 11 records active -> closed on the owner's decision, with file `closed/README.md#c9`. The scope C9 closes is "the use of the root test on K terms as the edge of R".
- Yet `active/A1-T-asym.md` is still in active/. Its header reads "Status: proposed", and its new text authorises the derivation, the check and the §5 run. That is a live active file for a closed scope. It reopens C9 by the back door, without a new file stating what is different (charter §8). R-H0c also fails: the task measures what the theory already gives, which is the C9 and CAL23 case.
- **Fix B1:** replace the status and the Audit section with a pointer: "Closed 2026-11-28, see closed/README.md#c9. The v2 PASS was superseded by the owner's decision. No derivation, check or §5 run is to start." Alternatively, the main agent removes the file from active/ in line with STATUS.json.

### A1_reference_and_ladder.md: mostly PASS; one blocking item (contradicts C9)
- Lines 27 and 37 (R from exact source zeros, root test as cross-check): PASS. This matches charter §2 and C9.
- Lines 135-139 (items 1 and 3 struck and superseded; feasibility m_hat < 1 certified; rescaling exact by Theorem 3.1): PASS. Item 3 now matches 1b v2 N3.
- Lines 151-160 (the new "Stage 1b" section): PASS. It quotes the owner correctly and voids item 2. It correctly attributes the G' rule to s1b_v1_closed.md (fix 2).
- **Stale lines left in force (FAIL, R-H0c):**
  - line 137, item 2 ("cannot be fixed until A1-T-asym says which K_rt"), is not struck;
  - line 143 ("`active/A1-T-asym.md` ... the K_rt for 1b. Blocks the 1b contract");
  - line 149 ("Status: stage 1a done. **Next: A1-T-asym**, then the 1b contract").

  Line 156 voids item 2, but lines 143 and 149 still tell a reader to run the closed task next.
- **Fix B2:** strike line 137 as lines 135 and 138 are struck. Mark line 143 "closed, C9". Change line 149 to "Next: H1 v2 merge, then the 1b contract v2 audit and the owner's decision on 1b".
- Non-blocking: line 144 still gives A1-T-rootlin's old title ("root-test R against the linearised R"). Update it to the rescoped title.

### ON_HOLD_2026-11-28.md (lines 104, 171, 173): PASS, with a note
- These lines change OH6's settle conditions (its "What would settle it" and the closed-admin notes, items 1 and 3) from "R from the series (root test)" to "R from the exact source zeros of Theorem 3 (root test as a cross-check)". This is the change s1b_v1_closed.md N1 asked for.
- It alters a settle condition, but only as a consequence of the owner's decision and charter §2. It makes the condition stricter (the exact R), not looser, and it settles nothing. "With its order as a parameter" is kept for the cross-check, and each change is marked "wording changed by the active admin". It does not contradict closed/; closed/SUMMARY line 21 already bars the linearised R.
- Non-blocking N-OH: line 129 (CAL6 notes, OH1 item 6) still makes "order k ... of the root test (k > 1 at least once)" a settlement step for OH1's cap. Under charter §2 that step should be "R (the cap) from the exact source zeros; root test as a cross-check, its order a parameter". The change to closed-admin notes should also be recorded in AUDIT_LOG.md (charter §9), since the notes were the closed lead's merge.

### A1-T-rootlin.md
Audited in full below.

## (2) Full audit: the A1-T-rootlin rescope

```
VERDICT: BLOCK
```
- **R-H0c: FAIL** (two parts):
  - **No "Needed?" block.** WORKER_GUIDE §"Needed?" and CHARTER line 271 require the proposer (here the active admin) to answer R-H0a-c in that block before sending a task to audit. The rubric says: "A contract without the 'Needed?' block ... is a FAIL for every admin that finds it." The rescope has no such block.
  - **Partly already settled, and partly a duplicate of 1b.**
    - "The use of `ceiling`'s linearised cap as a stand-in for R anywhere" is already barred by charter §2 (exact before estimate) and closed/SUMMARY line 21 ("No use of the linearised, batch-only estimate of R as R, as a cap or as a constraint"). The task cannot be what "blocks" that use. The bar exists without it.
    - What remains open and needed is narrow: were F2's and F8's capped steps inside R? That is a computation of m_hat at those steps (R-H0a: the theory gives it exactly). It is not a study of the linearised estimator.
    - Scope (c), the 1a points at θ_150, is already produced by the A1 1b contract v2 §4 ("The linearised rates are reported next to the exact r_hat_u for A1-T-rootlin").
- **R-H5: FAIL.** Scope (c) duplicates 1b Phase A. The Lookups are missing: no "Tried before", no movement history, no C9 citation beyond one line.
- **R-H1: PASS, with a note.**
  - {m_hat < 1} ⊆ R is named, with "a subset of R" when G' is inconclusive. H1 v2 must be merged first.
  - Note for the contract: "at F2's own state (step 105, rate 0.02)" must say which optimizer produced F2's states. F2 and F8 are at untuned rates (A6), and possibly from the `bso.py` re-implementation (C6). The "Compute" line rebuilds states with "published SOAP runs of 150 steps". If F2 came from the re-implementation, a published-SOAP rebuild is not F2's state and must be named as a different state.
- **R-H3: PASS.** The linearised rates and the root test (orders 8/24/32) are labelled estimates and cross-checks. The data size is a parameter.
- **R-H4: N/A** (no optimizer comparison), apart from the R-H1 note on which SOAP.
- **R-H9: N/A.** **R-H11: PASS** ("1 seed, preliminary unless seeds 6 and 7").
- **R-H14: PASS.** The rescope rests on a new owner decision and keeps the same file. No cycle.
- **C9: not reopened.** The root test is a cross-check only, "a disagreement with m_hat ... blocks nothing", and "any study of the root-test estimator" is out of scope. The rescope is correct to drop the old two-estimator comparison.
- **On-hold:** none is altered. The F8 result would bear on OH1 and OH6 ("estimated R in question", F2, F8) as evidence, not as settlement.

**Fixes for the rescope (minimal):**
- R1. Add the "Needed?" block (R-H0a-c, citing theory/, knowledge/ F2/F8/F10/F12, closed/ C6, C9, SUMMARY line 21, OH1, OH6), and the Lookups.
- R2. Narrow the question to "were F2's and F8's capped steps inside {m_hat < 1}?", at (a) and (b). Report the linearised ratio only as a by-product. Take (c) from 1b Phase A's output, not a new run. Drop "blocks ... use of `ceiling` ... anywhere", which is already barred (charter §2, closed/SUMMARY line 21), or cite that bar instead.
