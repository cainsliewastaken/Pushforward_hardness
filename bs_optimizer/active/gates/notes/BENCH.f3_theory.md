# BENCH.f3: theory role audit (job 20261214-033201_BENCH.f3_audit_d9ba, 2026-12-14)

CONTRACT: bs_optimizer/active/inbox/2026-12-14_BENCH.f3.md, md5 dca794d6d5eb91c6b6320ab1a0d2da84 (checked on disk). HEAD e0004d2.
Read only; no GPU, nothing run on the bench. The contract's GATE OK command (L19) was not re-run.

QUOTE: bs_optimizer/active/inbox/2026-12-14_BENCH.f3.md | - **R-H0a theory: not_answered.** A tooling fault; no theory object enters.
QUOTE: bs_optimizer/active/inbox/2026-12-14_BENCH.f3.md | Signing this contract closes BENCH.f3 as a code task with no code round and no run. **That does not add the refusal.**
QUOTE: bs_optimizer/bench/gate_check.py | elif toks[i[0] + 1:] != [label] + list(argv):

## Checked against the code and the store
- pipeline_check compares only the words after runq.sh, and runq.sh's child runs under env -i with a fixed list plus the lane variables and GATE: as stated.
- gate_check.py is in pipeline.PROTECTED (pipeline.py:411; refused as an install target at :519): as stated, so (a) has no code-round route.
- An exit=77 row returns the run to unrun (node/swarm/sources.py:106-111): as stated.
- Task store: the runq.sh run specs are E6S (2) and S5COMMON (1), each with only GATE= before runq.sh; e6s_ce's only done.txt row is exit=77: as stated.

## R-H0p (whole contract): PASS
The decision is whether a signed command is opened or refused. No claim about R, the best step, Phi_k, chi_k, a reference or an estimate's error. No ruling of BEST_STEP §0-§1 or §8 is touched.

## R-H0a (answerable by the theory): PASS
Neither BEST_STEP nor theory/ says what the gate compares. Nothing is measured that the theory computes.

## R-H00 (decision value): PASS
The next decision (refuse a spec of the old form before its label is used) is named, the precision is exact, the effort is one condition in two places with tests.

## Theory rows
- R-H1, R-H1b: N/A (no estimator added or changed). R-H2, R-H2a, R-H3, R-H7: N/A (no estimate, truncation or method).
- R-H2b0, R-H2b: nothing to predict or score (no run).
- R-H6: PASS (the reason is the code lines and the E6S code audit's clone run).
- R-H8: PASS (no result is called a theory result).
- R-H11: PASS (no measurement). R-H14: PASS (new task).

## Non-blocking (no round; for whoever makes change (a))
1. L2 excuses "the ones runq.sh itself reads", but the rule at L27 allows only GATE and RUNQ_LOCK. runq.sh also reads RUNQ_NOWAIT and passes CUDA_VISIBLE_DEVICES, NODE_LANE and REPRO_LOG to the child. L27 says "slightly wider" only for env and bash. No current spec sets any of these, so nothing that passes today would be refused.
2. The task closes with the refusal not made (L36), as BENCH.f2 did. The request to the coordinator has to be recorded as open until (a) is committed; L36 states that condition.

## VERDICT (theory): pass

# BENCH.f3: theory role audit of rev c4553e8d (job 20261214-034330_BENCH.f3_audit_7fd6, 2026-12-14)

CONTRACT: bs_optimizer/active/inbox/2026-12-14_BENCH.f3.md, md5 c4553e8d5e8f9676cdde72b3b4752b55 (checked on disk). Role HEAD c4e8592.
No GPU, nothing run on the bench. Run on the login node: the read-only gate check for E6S e6s_ce, and pipeline.check_runs on the stored runq specs.

QUOTE: bs_optimizer/active/inbox/2026-12-14_BENCH.f3.md | - **R-H0a theory: not_answered.** A tooling fault; no theory object enters.
QUOTE: bs_optimizer/active/inbox/2026-12-14_BENCH.f3.md | Signing this contract closes BENCH.f3 as a code task with no code round and no run. **That adds no refusal.**
QUOTE: bs_optimizer/node/swarm/pipeline.py | if pre:     # BENCH.f3 (b), 2026-12-14: runq.sh starts its child under env -i (E6S, Tb.u2 lost YDEV/YLOSS/YSEED)

## Checked
- E6S e6s_ce read-only gate check prints "GATE REFUSED E6S" (E6S_active.md not committed at HEAD): State 2 as written.
- check_runs on the three stored runq specs (E6S 2, S5COMMON 1): no "before runq.sh" refusal, so the stop condition holds for (b).
- Change (b) is committed: 949b84d (03:41:28), after the contract's stamp 123e08d (03:39:15). It has the rule of L29 and two cases in node/swarm/tests/test_pipeline.py:315-319 (test suite not re-run here).
- The commit message says gate_check rev9 (7c3226e, on another branch, under review) applies the same rule; 7c3226e:bs_optimizer/bench/gate_check.py:1370-1373 has it. Its delta review is not part of this audit.

## R-H0p: PASS
The decision is whether a signed command is opened or refused. No claim about R, the best step, Phi_k, chi_k, a reference or an estimate's error; no BEST_STEP §0-§1 or §8 ruling is touched.

## R-H0a (answerable by the theory): PASS
Neither BEST_STEP nor theory/ says what the gate compares.

## R-H00: PASS
Decision, precision, effort and stop condition are stated.

## Theory rows
- R-H1, R-H1b, R-H2, R-H2a, R-H3, R-H7: N/A (no estimator, estimate or method). R-H2b0, R-H2b: nothing to predict or score (no run).
- R-H6: PASS. R-H8: PASS. R-H11: PASS (no measurement). R-H14: PASS.
- Earlier theory findings (rev dca794d6): item 1 (only GATE and RUNQ_LOCK allowed) is unchanged and no current spec is affected; item 2 (the request stays open until the refusals are committed) is now carried by L38.

## Non-blocking (no round)
1. L22 "Not done: the refusal, in either place" and L29 were true at the stamped HEAD and are not true of (b) now (949b84d). The request to the coordinator should not ask for (b) again; only (a), with rev9, is still owed. Signing on the current text opens or refuses nothing wrongly.
2. L30 lists a test "a spec without runq.sh is unaffected by (b)"; test_pipeline.py:315-319 has no such case. The code takes no action when no word is runq.sh (pipeline.py check_runs, iq empty), so this is coverage only.

## VERDICT (theory): pass
