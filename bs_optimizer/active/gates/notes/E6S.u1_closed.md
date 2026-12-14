# E6S.u1: closed audit (dispatcher fork of the closed expert, job 20261214-070824_E6S.u1_audit_9bff, HEAD ee43e8e3)
Contract: bs_optimizer/theory/inbox/E6S.u1.md, contract_md5 ff77d45eda8c0fe86c990c9c2c543db3 (md5sum checked). Verdict in the job's record.

## RULINGS (best_step/BEST_STEP.md, the ones the contract touches)
- §1: "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result."
- §1: "No distributional form (no Gaussian) is assumed. No per-mode trust levels."
- §8: "Anything about more than one step or about the final loss."
- Obeyed: one step, order 1, weight basis, no statement on a kernel mode, training or end loss (contract L7); no damping or fitted constant (L39, the constant divisor is refused).

## First item, R-H0c: not tried (PASS)
closed/INDEX.md (40 table lines, last change 81a55dcd) listed at HEAD; CR56, OH4, OH5, OH1v5 and DSCOUT looked at against the question. No closed or held item asks why a weight-basis diagonal metric reads r apart from P̃GP̃, or how a design reads r_M. Neighbour: OH4 (on hold) is the diagonal order-1 model used to choose SOAP's step; it reads no noise-to-signal ratio, and its revive condition (several states, both losses, 3 seeds) is not touched by this arithmetic. E6S itself measured the size of the ratio; this item adds its two factors and a reading of r_M, so it is not a repeat.

## Row
- R-H0p PASS on the whole contract: the outcome is which form of r a design reads; r_M is Proposition 5.10's quantity, the unweighted ratio is named a stand-in (L50), no bar, R not used, nothing about more than one step.
- R-H0 PASS: Decision block L9-L13, Needed? block L15-L18.
- R-H9 N/A: nothing moves to closed/. "No correction is pursued" carries revive triggers (L55): it is a hold on a narrow question, not a closure.
- R-H14 PASS: new item, no earlier move.
- R-H5 PASS (W1): Lookups L60-L63 present; not a repeat.
- R-H1 PASS: h_s, h_n follow from r_W = tr(WΣ)/sᵀWs at W = P̃ and W = M; section 4's two-halves readings give tr(MΣ) and sᵀMs for the batch B.
- R-H3 PASS: |B|/n and batch-estimate truncations named (L46). R-H4 N/A. R-H11 PASS: 1 seed, CE, preliminary (L7, L27).

## Follow-up of the gap this item leaves
- e6s_mse has run since the draft ($SCRATCH/hn_logs/node/e6s_mse.log): rule 1 "r is read with G" and rule 2 "agree", as on CE, so trigger T2 (L55) is not met. By the contract's identity, from the printed N and rm: k100 h_n = 25.9, h_s = 90.9 (ratio 3.52); k300 h_n = 7.9, h_s = 8.9 (ratio 1.13). This is arithmetic for the knowledge fact, not a new run; the two states differ much more than the CE five, 1 seed, preliminary.
- The [open] why at L36 (why signal and noise weight H this way) has no trigger and no declined line: T1 and T2 do not cover it. No decision reads it, because section 4 reads r_M directly. It must be kept as a declined or held item with that reason, not dropped.

## Findings (wording; none blocks)
- W1, L60-L63: Lookups has no "Tried before" entry (WORKER_GUIDE §4); L18 says only "not tried". Add: closed/INDEX.md read, OH4 the nearest held item, different question.
- W2, L36 and L55: give the [open] why its follow-up in the file: "declined: no design reads the P̃ form, r_M is read by section 4", or a trigger (a design that uses the P̃ reading of r, or a P̃ curvature reading, in a decision). At the closed merge the item gets its closed/INDEX.md line with these revive conditions.
- W3, L53: "no number is claimed before e6s_mse" is out of date; restate with the e6s_mse outcome, and the knowledge/SUMMARY.md bullet ending "COVERED: E6S" (L96) no longer covers the why, since E6S's runs are done and do not read it.

DECISION: how DERIV's data-per-step choice gets r: by correcting the diagonal-form reading, or by reading the step's metric itself
QUOTE: bs_optimizer/theory/inbox/E6S.u1.md | **R-H0c closed:** not tried.
VERDICT: PASS (no must finding; W1-W3 wording)
R-H0c: not_tried
ROW: PASS
