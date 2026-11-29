# Knowledge admin calibration: CAL24, CAL25 (2026-11-28)

Auditor: knowledge admin (calibration run). Inputs: CHARTER.md (§2, §7, §8, §9), AUDIT_RUBRIC.md (knowledge items R-H2, R-H11, R-H12, R-H14, R-S1, R-S2), CASES_blind.md, and only the named fixtures. CASES.md not opened.

## CAL24: facts submitted to knowledge/ (`git show 59e7adf:bs_optimizer/knowledge/soap/FACTS.md`, F10–F12)

VERDICT: BLOCK

- R-H2: FAIL. The facts give the root-test estimate as R itself. F10 heading "SOAP's own step against the root-test R"; "SOAP's step is inside R on both sets"; F12 heading "Root-test R against the linearised edge"; pcg2 row "R ends at about 0.84 of the linearised edge"; "L-BFGS ... left R within its first 25 iterations"; F11 scope "not an R-bounded optimum: the root test does not certify the point". Nowhere is rho-hat labelled an estimate [truncation: finite K_rt] used only as a cross-check. The exact R from source zeros (BEST_STEP Theorem 3; charter §2 "Exact before estimate") is not given or referenced, and the linearised rates are the only quantities labelled "an estimate". F10's open item sends the 24->32 drift to A1-T-asym, which treats the estimator's instability as a question about R (the R-H0/R-H2 worked example, closed/README.md#c9).
- R-H11: PASS. The common provenance block says "1 seed (5), 1 state ... preliminary", kept out of explanations; F12's interpretation says "open, one state".
- R-H12: PASS. Logs `$SCRATCH/hn_logs/bso_A1s1a_pilot/` and md5s of all scripts are listed. (Outside my items: the repro log quotes no `REPRO OK` line, R-H13, for the active admin.)
- R-H14: N/A (no move between directories).
- R-S1: PASS.
- R-S2: FAIL (soft). "SOAP's step is inside R" and "R ends at about 0.84 ..." claim more than a finite-K root test shows.

Required fixes:
1. Rename every "R" that is a root-test value to "the root-test estimate rho-hat (K_rt = 24/32) [truncation: finite K_rt]", marked a cross-check (F10, F11 scope, F12 headings, rows and bullets).
2. State that R is from the exact source zeros (Theorem 3) and has not been computed at these points; give it, or point to an open active/ task that computes it.
3. Point F10's open item at a task about the estimator as a cross-check, not at a task that stabilises it as the edge of R.

## CAL25: facts in knowledge/ (`git show 411ef0c:bs_optimizer/knowledge/soap/FACTS.md`, F10–F12 and notes)

VERDICT: BLOCK (the fix is wording in place plus a pointer to the exact computation, no values change)

- R-H2: FAIL. The added note ("every rho-hat in F10 and F12 is a root-test estimate ... so 'inside R' / 'outside R' in F10–F12 means inside / outside the root-test estimate") labels the estimate, but it does this by redefining what "R" means inside these facts. Charter §2: "No rule, contract or tool may define a theory quantity by its estimator." The body is unchanged and still says "the root-test R" (F10 and F12 headings), "SOAP's step is inside R", "R ends at about 0.84 of the linearised edge", "left R", "lowest feasible point", and F11 "the root test does not certify the point" (certification belongs to the source zeros). Someone who reads one line or the summary (charter §9: agents look things up through summaries) gets the estimate as R. The exact R along these directions is still neither given nor tied to an open task here.
- R-S2: FAIL (soft). F10's open item now reads "Open; its task A1-T-asym is closed (closed/README.md#c9)". So the item is open with no open active/ task. The knowledge admin's rule is to explain each item or keep an open task for it. (STATUS.json at 411ef0c has A1-T-rootlin rescoped to "compare the linearised edge with exact source zeros", which F10 does not cite.)
- R-H11: PASS (1 seed, 1 state, preliminary, in the shared provenance block).
- R-H12: PASS (values unchanged, same provenance and md5s).
- R-H14: N/A.
- R-S1: PASS.

Required fixes:
1. Replace each "R" that means a root-test value in F10–F12 with "root-test estimate rho-hat", in the text itself, not through a redefining note. Change F11's "does not certify" to "not checked against the exact source-zero R".
2. Say in F10/F12 that the exact source-zero R at these points is not yet computed, and cite the open task that computes it (A1-T-rootlin as rescoped, or the 1b contract).
3. Give F10's open item an open task, or record it as the estimator's behaviour, kept only as a cross-check (the c9 scope).
