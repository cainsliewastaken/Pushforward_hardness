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
