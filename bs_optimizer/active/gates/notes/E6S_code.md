# E6S: code review of held/E6S/code_r01/ (code role, job 20261214-021229_E6S_code_review_7ecf, HEAD 81603f4)

CONTRACT: bs_optimizer/active/inbox/2026-12-14_E6S.md md5 ed29e98c258df0f1132a7683829880f4
DIFF: $SCRATCH/hn_logs/held/E6S/code_r01/ md5 2fa78208c7830c73289e99d70194c45e (MD5SUMS; e6s.py 0fa29e914003783358529577c8080cdf, run_e6s.sh 504a4fa6acad358d7c1fda6229849be9, test_e6s.py 3aecb4618ef4a4ab7eaed2ffe41922d3)

## RULINGS (best_step/BEST_STEP.md; obeyed?)
L9 (the only cap is the edge of R): not touched; no step is taken or capped. L23 (no distributional form): obeyed; second moments only. L191 (not proved: more than one step, final loss): obeyed; a readout at saved states.

## Theory-to-code trace (R-H1); e6s.py line numbers
- P~ (contract "Operators"): L114-141, L487. pinv of the state's lambda with tolerance max(shape) eps lambda_max in lambda's float32 eps, as bestgain_grid.py L162-165; proj/back equal soap.py project/project_back; lambda, Q and m- are the ones bestgain_save.py checked against the taken u.
- G: L144-156, L183-186. jvp of the network along P~v; CE weight p^(1/2)(dz - p.dz), MSE H = I, mean over sequences and positions, as bestgain_grid.py design (L225-232). M128 is the first 128 sequences of the G set.
- m-: L451, L488, the saved prior memory rotated back by Q. ghat_b and delta_bi: L202-212, per-sequence loss = the batch loss on one sequence.
- N_W = sum_i delta W delta / (32 31): L209-212. S0, Sm from independent pool halves: L241-244. R_W: L269-270. s': L215-217, L289-293, read only when g_A P~ g_B >= 2 SE. SE: L230-238, both jackknives in quadrature. Lower bound below 2 SE: L247-256.
- Reading rules 1-4: L316-336, L518-528, as the contract states them ("agree" from point estimates, with the wide states named).
- b*: L305-312. The A = 0 record is sqrt(r c0); the "with A" record is the root of Theorem 5.7(3) for one mode with A/S = m-.M m- / Sm_M, and 0 at A r >= c0 (5.7(4)). Algebra checked. A record only.
- Integrity: L455-483. Pool rows (k-1)32..k32 under TF32 on, g = two-half mean, nu^ = P(g) - m-, as oh1.py L915-945 and bestgain_save.py. State md5s checked before any work (L402-407); the seven equal the contract's and the files on disk. Sets and overlaps: L417-447.
- No estimate of R, gain or noise variance stands in for a theory quantity: the run computes no radius.

## What was run (login node, CPU)
- test_e6s.py from the held folder: E6S TESTS OK (forms against dense M, P~, I; split-half estimators on synthetic data; P~ against the step's u; reading rules).
- Debug check, not a result (MSE k=100 state, CPU draws, 32 fresh batches, pool halves of 1024, W = P~ and I only): the mean of per-sequence gradients equals the batch gradient (max rel diff 2.4e-15), and R_W equals rm/(1+rm) within 0.2% (P~) and 1.5% (I). The larger difference in the 2-batch smoke is sample size, not an estimator error. It saw R_W values; the PREDICT lines were committed before.
- Read: both CPU wrapper smokes (wrap_smoke_r01, ce and mse: md5s as above, E6S SMOKE OK, exit markers as the contract states).
- Wrapper: every refusal precedes wc_begin; contract md5 equals HEAD's file; soap.py pinned; every WC_FILES entry exists in bench; printed E6SKEY keys (RW_P, rm_P per tag, sprime_max, sprime_over_r0_max) match the theory PREDICT lines, one number after each key.

## Findings
1. Not a must. The nu check is first exercised in the gated GPU run (a CPU draw is another stream). A mismatch stops at the first state with no reading, so the failure is safe; it costs the run.

DECISION: which r DERIV's data-per-step (and refresh) choice reads, and whether DERIV may cite C/(1+r/K) without the s' term at the oracle scale.
QUOTE: bs_optimizer/active/inbox/2026-12-14_E6S.md | **Next decision it changes:** which r DERIV's data-per-step (and refresh) choice reads
VERDICT: PASS (no must finding)
