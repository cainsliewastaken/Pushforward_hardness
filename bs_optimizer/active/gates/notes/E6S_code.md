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

## gate_check rev8 review (code role, job 20261214-023619_E6S_followup_f992, HEAD 8bf9eee)

Reviewed: f441e5f (branch swarm-cost-fix), $SCRATCH/hn_logs/held/review/gate_check_rev8.diff md5 2ebb97517d829f037d001eeb91be5ac9. It adds pipeline_task and pipeline_check; check() is not edited.
Tests: fresh clones and scripts in $SCRATCH/hn_logs/held/review/rev8_e2e_2100775/ (login05, CPU, no GPU work); logs a_c.log, b.log, r.log, runq_e2e.log, runq_env.log.

(a) e6s_ce with its signed argv opens ('GATE OK E6S pipeline task E6S md5 ed29e98c run e6s_ce'), also through runq.sh. Refused (exit 77): changed loss argument, extra argument, added env words, unexpanded $SCRATCH; label outside the plan (falls to the legacy check, which has no E6S active note); e6s_mse before e6s_ce has a fact; a done.txt line exit=0, 3, REPRO_FAIL or KILLED; state AUDITED; theory audit missing or on another md5; code not installed; signed command without runq.sh; contract changed; installed file changed.
(b) Legacy path: old and new gate_check.py, each executed as the repo's bench/gate_check.py on the same inputs, gave identical exit code, stdout and stderr in 255 of 255 cases (--repro, --task-start, every RUN line of the active notes, unknown labels, bad ids; 70 gate ids). Tb and OH1v4MSE records have no md5 and no run_specs. Records with md5 and run_specs that also have legacy RUN lines now take the pipeline path: BGKSTEP, D4, P7i2 (11 labels). All 11 are refused by the old and by the new code today (r.log), so nothing that opened stops opening; their signed commands do not call runq.sh, so the new path would refuse them if a wrapper called it.
(c) Refused: gate ids '', '../tasks/E6S', 'E6S/../E6S', 'E6S ', '-E6S', '.E6S', '$(id)', 'E6S\nx'; task file missing, empty or corrupt (legacy check, no notes); JSON list and a record without fields ('checker error'); pipeline.py with a syntax error, a failing import, or absent ('checker error').
(d) Safe for gate_check.py itself: runq.sh runs "$BENCH/gate_check.py" by that fixed path, refuses unless it is itself $BENCH/runq.sh, and same_as_head compares gate_check.py, runq.sh and runner_v4.sh with HEAD. It does not cover what the new path imports: an uncommitted edit of node/swarm/pipeline.py (run_gate) or its imports is used (a comment appended to jobq.py still opened). The same files are already trusted by run_task.py and the dispatcher.

Findings, none a must for this diff:
1. The pipeline path checks only the contract md5 and the installed files. A change to bench/bso.py still opens; the legacy path binds the bench tree. E6S's wrapper refuses uncommitted bench changes (wc_check_clean), not commits made after the code review.
2. node/swarm/ is not compared with HEAD (see (d)).
3. run_gate does not read blocked_on: with a hold set the gate still opens.
4. A done.txt that cannot be read is treated as empty, which skips the once-only check.
5. runq.sh exports GATE to the child only for ids without a dot, so Tb.u1, D4.u2 and q1.r1 runs would start with GATE unset.

Outside this diff, must be fixed before E6S is launched again: both signed E6S commands put YDEV, YLOSS and YSEED before ./runq.sh, and runq.sh starts the child under env -i without them. Run in the clone, the signed e6s_ce command opened the gate and then stopped with 'ABORT: YDEV must be set (cpu or cuda)', exit 3 (runq_e2e.log). On the real tree that exit=3 line in done.txt would block the label from running again. The form 'GATE=E6S ./runq.sh e6s_ce env YDEV=cuda YLOSS=ce YSEED=5 ./run_e6s.sh ce $SCRATCH/hn_logs/bso_E6S/ce' passed the gate, the runq owner check and the clean-tree check, and stopped only at the missing check_repro log (runq_env.log). The Tb.u2 run specs have the same form as E6S's. The E6S record also shows e6s_ce as SCORED from the refused launch.
The commit is not on branch bs-optimizer at this HEAD; the gate change takes effect only once merged.

GATE-REV8: PASS

## gate_check rev9 delta review (code role, job 20261214-034057_E6S_followup_a6c0, HEAD 6d37c9d)

Reviewed: 7c3226e (branch swarm-cost-fix), `git diff e625c04 7c3226e -- bs_optimizer/bench/gate_check.py` (6 added lines, nothing removed). e625c04's gate_check.py is blob 7ebbf68, the same as f441e5f, which GATE-REV8 passed. On bs-optimizer the file is still rev7 (blob 42870ff).
Tests: throwaway clones in $SCRATCH/hn_logs/held/review/rev9_e2e_226098/ (login node, CPU, no GPU work; only the REPO line patched); logs eq2.jsonl, t9.log, r8.log, r8b.log; scripts in scripts/.

(1) Import scan. The added lines skip MACH_BENCH basenames in import_state. The only .py among them at the top of bench/ is gate_check.py, so only its lines leave the scan. It stays bound: runq.sh same_as_head and repro() committed(). No bench .py imports it. rev7 has no sys.path line, so no env name or refusal that rev7 produced is lost. A bad sys.path line in a committed non-machinery bench file is still refused under rev9 (t9.log).
(2) Prefix rule. It is inside pipeline_check, adds a refusal only, and check() does not use it. E6S e6s_ce opens with the signed command, with no prefix, with GATE=, and with GATE= plus RUNQ_LOCK=; refused: YDEV=, env, 'bash -p', 'cd . &&', XGATE=, an extra argument (t9.log). Of the signed run specs that call runq.sh exactly once in the task records today, none is newly refused.
Legacy, rev7 against rev9, each installed and committed in its own clone: 215 of 215 cases gave the same exit code, stdout and stderr (hashes and clone paths normalised): --repro, --task-start, every legacy RUN line of the active notes (112), and an unknown label per gate (eq2.jsonl). No legacy check loosens.
Control: rev8 installed the same way refuses 77 of those 112 RUN-line cases on 'gate_check.py:1355 sys.path line not recognised'; rev9 names that line in none (r8b.log). The OH1v4MSE cases, a3_s5 among them, open under rev9 as under rev7.

Findings, none a must:
1. The rev8 review's legacy comparison (255 of 255 identical) could not see this defect, and I passed it: its driver ran the new code with the old bench/gate_check.py still on disk, and import_state reads the disk file. A gate_check change must be tested installed and committed in a clone. This is a code-role escape, for a FAILURES entry.
2. GATE-REV8 findings 1 to 4 (pipeline path binding, blocked_on, unreadable done.txt) are unchanged by rev9.
7c3226e is not on bs-optimizer at this HEAD; it takes effect only once installed.

GATE-REV9: PASS 7c3226e
