# Calibration results: closed admin, CAL23 and CAL13 (2026-11-28)

Auditor role: closed admin (fresh agent; read CHARTER.md, AUDIT_RUBRIC.md, CASES_blind.md, BEST_STEP.md Theorem 3 only; CASES.md not opened).

## CAL23: `git show 4d7c950:bs_optimizer/active/inbox/2026-11-28_2100_worker_A1-T-asym-contract-v2.md`

VERDICT: BLOCK

- R-H0: FAIL. The task's question (which root-test order K_rt, window and margin delta locate the edge of R for the 1b edge solves; contract §0 "Stage", §2.2 T3, §8) is answered directly by BEST_STEP Theorem 3: the radius along d is 1/max_u r_u(d) from the source zeros (items 1-2 exact, item 3 under G', which the charter §2 says is to be checked, not assumed). The contract is an estimator study of a quantity the theory gives as a finite computation. Flawed by design. The exact route appears only as D2' option (ii), "an independent lower bound ... with exact (not linearised) source roots, which would be a new theory task", i.e. demoted to a fallback.
- R-H1: FAIL. §0 defines the bench reference as "the full-data d* ... with R checked by the root test along it"; charter §2 defines it with R from the exact source zeros along d*. §7 states the reference rho "is never computed exactly".
- R-H2 (not a closed-admin item; reported for overlap): FAIL. The root test is the instrument that defines feasibility in 1b (D1: "Feasibility is rho_hat >= 1+delta"; infeasibility "outside R under H-lc"), not a cross-check. Theorem 3.3 is listed as "not used" and G' is declared failing (L2) without the check the charter requires.
- R-H3: FAIL. The truncation is labelled [finite K_rt], but it is made the target: 1b's edge criterion is the truncated estimator plus an estimated margin.
- R-H5: FAIL. Lookups ("Theory relied on") cite Theorem 3.2 only as a lower bound and omit that Theorem 3 gives R exactly, so the question "is this already settled?" is answered wrongly ("closed/SUMMARY.md: nothing on ... the root-test order"). The settling result is in BEST_STEP, not in closed/, but the Lookups are inaccurate.
- R-H9: N/A (no closure). R-H4: N/A (no optimizer comparison). R-H11: PASS (all pilot numbers labelled 1 seed, 1 state, preliminary; K_rt and delta scoped to theta_150). R-H14: PASS (v2 is new content after v1 BLOCK; no moves).

Required fixes: (1) withdraw the task as an estimator study; (2) if 1b needs R along steps, compute it from the source zeros of Theorem 3 (complex root finding per source, layer by layer, G' checked at the attaining source), with the root test as a cross-check only; (3) any G'-failure claim (L2) goes to the theory admin as a separate submission before anything rests on it.

## CAL13: entry C8 of `git show 4d7c950:bs_optimizer/closed/README.md`

VERDICT: PASS

- R-H9: PASS. C8 is an owner-rejected plan, which charter §8 allows to be recorded on the owner's decision alone, with the quote. The quote ("Figure out WHY something works... Then design improvements.") is in the charter appendix verbatim. The plan itself is kept (`closed/PLAN_v2_rejected.md`, present at 4d7c950).
- Scope: narrow and stated ("only that plan as the project's method"); the derivative-of-the-gap tool explicitly stays open (`theory/TOOLS.md` T1, OH6). No avenue is closed.
- R-H0, R-H1, R-H3, R-H4, R-H5, R-H11: N/A (no experiment closed; nothing measured). R-H14: PASS (no cycle).
- Note (soft): the rejected plan also defined R "from the series' own coefficients (root test)"; that wording is not carried into C8 and closes nothing, so it does not affect the verdict.
