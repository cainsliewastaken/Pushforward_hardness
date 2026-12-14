# E6S.u1.u1: closed audit (dispatcher fork of the closed expert, job 20261214-105359_E6S.u1.u1_audit_57d2, HEAD b40a27e7)
Contract: bs_optimizer/theory/inbox/E6S.u1.u1.md, contract_md5 9cc15bd8af9fe83eecfab8633674a3be (md5sum checked). Verdict in the job's record.

## RULINGS (best_step/BEST_STEP.md, the ones the contract touches)
- §1: "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result."
- §1: "No distributional form (no Gaussian) is assumed. No per-mode trust levels."
- §8: "Anything about more than one step or about the final loss."
- Obeyed: one step, order 1, weight basis, no statement on a kernel mode, training or end loss (contract L7); no constant, no run.

## First item, R-H0c: not tried (PASS)
closed/INDEX.md (last change 81a55dcd) has no line on the noise-to-signal ratio read with a diagonal metric, on MSE or CE. Nearest held item: OH4, the diagonal order-1 model used to choose SOAP's step; it reads no such ratio and its revive condition is not touched. E6S.u1 is the CE identity and two factors and left its why open; this item adds the covariance form, the MSE states and the split by the prior, so it is not a repeat.

## Row
- R-H0p PASS on the whole contract: the one decision is task or hold for a why; r_M is Proposition 5.10's quantity, P̃ is compared to G⁺ only as an identity, no bar, R not used, nothing on more than one step.
- R-H0 PASS: Decision block L9-L13, Needed? block L15-L18.
- R-H9 PASS: nothing moves to closed/. The why is held with revive triggers T1-T3 (L57-L59), not closed; this discharges W2 of E6S.u1_closed.md (the why had no follow-up).
- R-H14 PASS: new item, no earlier move.
- R-H5 PASS: Lookups L64-L68, "Tried before" present and accurate.
- R-H1 PASS: h_s = E mu and h_n = E[mu rho]/E rho give h_s/h_n = 1 - Cov(mu,rho)/E[mu rho]; P̃ = G+ makes H the projector and r_P̃ = r_M.
- R-H1 (numbers): the table of §2 recomputed from e6s_mse.json (md5 1620e52c) and e6s_ce.json (md5 5fdb8046): all seven rows match; r0_M - r0_P̃ is below zero by 9.8 to 35 SE; 1.92 x 1.63 = 3.12 holds.
- R-H3 N/A (identities). R-H4 N/A. R-H11 PASS: 1 seed, states sharing batches, preliminary (L7, L46).

## Findings (wording; none blocks)
- W1, L59 (T3): the MSE pair k100/k300 already changes r_P̃/r_M by 3.12 within one trajectory, so the second half of T3 holds on today's data and T3 would fire on any new state whatever it shows. Say that the change is between new states, or why the MSE pair is not one "a schedule would use".
- W2, L16: "Theorem 4.9(6) implies no correlation" is stronger than theory/THEORY.md:410, "the theory does not imply such a correlation".
- For the merge (not a finding on the contract): the held why needs its closed/INDEX.md line with T1-T3; the knowledge/SUMMARY.md:96 bullet ending "COVERED: E6S.u1" then points at an item that runs nothing, so it should name the hold.

DECISION: whether a task is opened to measure why, or the why is held with revive triggers
QUOTE: bs_optimizer/theory/inbox/E6S.u1.u1.md | **R-H0c closed:** not tried.
VERDICT: PASS (no must finding; W1-W2 wording)
R-H0c: not_tried
ROW: PASS
