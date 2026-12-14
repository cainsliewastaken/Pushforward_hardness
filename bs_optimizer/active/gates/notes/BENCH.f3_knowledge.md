# BENCH.f3: knowledge role audit (job 20261214-033201_BENCH.f3_audit_2466, 2026-12-14)

CONTRACT: bs_optimizer/active/inbox/2026-12-14_BENCH.f3.md, md5 dca794d6d5eb91c6b6320ab1a0d2da84 (checked on disk).
HEAD: e0004d2. Read only; nothing run on a GPU. This fork wrote only this file.

QUOTE: bs_optimizer/active/inbox/2026-12-14_BENCH.f3.md | So the task is: not a measurement; a change to the gate and the swarm code.

RULINGS: no BEST_STEP §0–§1 ruling or §8 non-result is touched; no theory object enters.

## R-H0b (first): PASS
- Nothing is measured; no state, trajectory, reading or baseline is made or remade. INDEX and ASSETS (the expert's copy plus the lines added up to e0004d2, DF55–DF70) hold no fact or asset about runq.sh's environment, VAR= words in run specs or this refusal.
- The one run that shows the fault is reused: the E6S code audit's clone run (active/gates/notes/E6S_code.md:49: gate open, then "ABORT: YDEV must be set", exit 3). "partly" is the right answer: the fault is on record, the refusal is not.

## Facts checked against disk
- bench/runq.sh: the child runs under env -i with KEEP, or with the words after "env" (L123). bench/gate_check.py pipeline_check compares only the words after runq.sh.
- records/pipeline/E6S/revise_ed29e98c.json:37 and :45 hold the revised e6s_ce and e6s_mse commands. active/inbox/2026-12-14_E6S.md has md5 ed29e98c.
- Scan of every task record's run_specs: the runq specs are E6S e6s_ce, e6s_mse and S5COMMON s5c_readout15_ce_s5, each with only GATE= before runq.sh. Matches State item 3.
- "python3 -I -B bench/gate_check.py E6S e6s_ce -- env ... ./run_e6s.sh ce ..." rerun: GATE OK E6S pipeline task E6S md5 ed29e98c run e6s_ce. done.txt line 221 (exit=77) is the only e6s_ce row at 03:33.
- node/swarm/pipeline.py:411 lists gate_check.py in PROTECTED.

## Row
- R-H0b+: N/A (no estimator).
- R-H2: N/A (no R or definition).
- R-H11: PASS (no measurement claimed).
- R-H12: PASS (audit note, record line, HEAD c674ed5 and md5 named; a refused run owes no knowledge fact).
- R-H14: PASS (new task, no earlier move).
- R-H15: N/A (no optimizer difference).
- R-S1: PASS. R-S2: PASS, with wording note 1.

## Non-blocking (wording; no round)
1. The Why line says "other than the ones runq.sh itself reads". runq.sh also reads and forwards CUDA_VISIBLE_DEVICES, NODE_LANE and REPRO_LOG from its environment (the KEEP lines), so change (a), which allows only GATE and RUNQ_LOCK, also refuses those three in a signed spec. No current spec sets them. For the code audit: say so, or allow them.

## VERDICT (knowledge): pass

# BENCH.f3: knowledge role audit of the revised text (job 20261214-034330_BENCH.f3_audit_95a1, 2026-12-14)

CONTRACT: bs_optimizer/active/inbox/2026-12-14_BENCH.f3.md, md5 c4553e8d5e8f9676cdde72b3b4752b55 (checked on disk).
HEAD: d764b30. Read only; nothing run on a GPU. This fork appended only this section.

QUOTE: bs_optimizer/active/inbox/2026-12-14_BENCH.f3.md | So the task is: not a measurement; a change to the gate and the swarm code.

RULINGS: no BEST_STEP §0–§1 ruling or §8 non-result is touched; no theory object enters.

## R-H0b (first): PASS
- Nothing is measured; no state, trajectory, reading or baseline is made or remade. INDEX and ASSETS hold no fact or asset about runq.sh's environment, VAR= words in run specs or this refusal.
- The clone run of the E6S code audit (active/gates/notes/E6S_code.md:49) is cited and reused.
- Already made since the text's HEAD: change (b) with its tests is committed at 949b84d (03:41:28; node/swarm/pipeline.py check_runs, tests/test_pipeline.py), before this text's revision record (03:43). The coordinator reuses it and does not remake it. See note 1.

## Facts checked against disk
- Lines: E6S_code.md:49, revise_ed29e98c.json:37, f53331e85233..fadde5fbd595.json:7, pipeline.py:411 and 192-193, sources.py:106-111: as stated.
- $SCRATCH/hn_logs/node/done.txt L221 is the only e6s_ce / e6s_mse row (exit=77). E6S_active.md is not tracked at HEAD. pipeline_check is not in bench/gate_check.py at HEAD (460a53f).
- Task records: the runq specs are E6S e6s_ce, e6s_mse and S5COMMON s5c_readout15_ce_s5, each with only GATE= before runq.sh (State item 4). All three pass the committed (b). E6S md5 ed29e98c, held "until gate rev9".

## Row
- R-H0b+: N/A (no estimator). R-H2: N/A (no R or definition). R-H11: PASS (no measurement claimed).
- R-H12: PASS (commits, files and lines named; a refused run owes no knowledge fact).
- R-H14: PASS (a new content version of a new task). R-H15: N/A (no optimizer difference).
- R-S1: PASS. R-S2: PASS, with wording notes 1 and 2.

## Non-blocking (wording; no round)
1. L28 "The refusal itself does not exist", State item 5, "made: none" and "(does not wait for rev9)" read as if (b) were still to do; it is committed at 949b84d. What remains is (a) in rev9. For the code audit: the contract asks for a code audit before install, and this fork found none recorded for 949b84d (not searched beyond the records named above).
2. (a) and the committed (b) allow only GATE and RUNQ_LOCK, but runq.sh also reads and forwards CUDA_VISIBLE_DEVICES, NODE_LANE and REPRO_LOG (the KEEP lines), so a signed spec setting one of those is refused too. No current spec does. The Why line's "other than the ones runq.sh itself reads" is wider than the rule.

## VERDICT (knowledge): pass
