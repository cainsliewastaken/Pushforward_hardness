# Closed-admin audit: A5 contract v1

Contract: `active/inbox/2026-11-29_worker_A5-contract-v1.md`, md5 34bf42416837288d9f2d16ef4fa53073 (checked on Perlmutter, matches).
Role: closed admin. I did not write it. Read-only. Proportionate audit: my items only. Also read: closed/README C8, ON_HOLD OH6, closed/SUMMARY.

```
VERDICT: BLOCK (one item: a practice that closed/SUMMARY rules out is repeated; the fix is one line)
```

## R-H0c first
- **C8: respected.** A5 tunes nothing and designs nothing. It explains one SOAP behaviour at charter §3 stage 3, which is the use C8's scope leaves open ("the derivative of the gap remains a tool"). Stage 2 sets each tail step's rate from 1024 fresh sequences. That is an oracle ceiling, labelled "not a design", so it is not Plan v2's tune-first method.
- **OH6: not repeated, but overlapping.** A5 is T1 item 2 with h = the overall rate only: one-dimensional, along SOAP's own step, with no constrained solve. OH6 is the per-tensor, multi-setting solve. A5 does not settle OH6, and the contract does not claim that it does.
- **Repeats a ruled-out practice: FAIL.** The stage 1 grid top is `min(64, 0.999/edge_lin)`. That caps the line search at the linearised estimate of R. closed/SUMMARY ("What must not be repeated") says: "No use of the linearised, batch-only estimate of R as R, as a cap or as a constraint" [F8, OH1, OH6]. It is the defect F3 and AF1 had (the A3 contract lists it as one of the three labels its re-measurement changes).
  - With F2's late `edge_lin` ≤ 0.05, the cap is about 20, below the stated top of 64, so it can bind or pin $s_A$ at exactly the tail steps the decision rests on (P3 expects 7-12).
  - **Fix 1:** top = 64 (or the measured need). Report `edge_lin` only as a cross-check column, never in the grid. The interior label comes from the exact $m(d)$ addendum when it is available, and the stage-1 number until then reads "line optimum along d (membership in R not checked)".
- **Flawed by design otherwise: no.**
  - The homogeneity identity separates the mechanical part (the decay) from the behaviour of $\eta^{\rm line}$.
  - The A/B independent sets remove F3's same-set bias.
  - The end-loss question that the theory does not decide (BEST_STEP §8) is measured with a pre-set threshold (0.0063 × floor, from F1c's paired SE), and both stop rules are fixed in advance.
- C6, C9, C10: do not apply (published SOAP, no root test, no certification).

## Other items
- **R-H1: PASS.** The line optimum is a stand-in, and stage 2 is named an oracle ceiling.
- **R-H3: PASS.** The one-step additive sum carries [truncation], and stage 2 measures what it misses.
- **R-H4: N/A** (SOAP is compared with itself at the same rate and seeds).
- **R-H5: PASS.** F3 is re-measured with stated differences (tuned rate, 3 seeds, independent scoring, unpinned grid) and why they can change the answer. A6 is coordinated.
- **R-H9: N/A.**
- **R-H11: PASS** (3 seeds, CE only, stated).
- **R-H14: PASS** (A5: no moves).
- Not mine, for the theory admin: R-H2a, i.e. whether $m$'s present timeout (EvalTimeout 120 s at N = 64) counts as "shown unaffordable", with the cost stated and the owner told.

## Does OH6 need the owner's view before A5 runs?
- **Not before stage 1 or stage 2.** Both are stage-3 explanation of SOAP's existing behaviour, and OH6's "owner's view" is a settle condition of OH6, not a gate on other tasks. A5 also does not claim to settle OH6.
- **Yes, before A5's decision rule acts.** If stage 2 passes, the rule puts "a per-state rate on SOAP's direction in the tail" on the stage-4 design list. That is a T1 setting-determination design, which is OH6's territory and close to C8. It should not be listed until the owner has said where this use fits.
- **The exact question for the owner** (main agent to send):
  > "A5 uses the derivative-of-the-gap tool (TOOLS T1) for one setting only: SOAP's overall rate along its own step, measured by a line search on fresh data, at charter stage 3, to explain why SOAP's late CE steps are short and whether that costs end loss. (1) Is this use fine as stage-3 explanation now? (2) If the tail turns out to be worth at least 0.0063 × floor in end loss on all 3 seeds, may 'a per-step rate on SOAP's direction' go on the stage-4 design list, or must it wait until OH6 (the full per-tensor settings solve) is settled?"
