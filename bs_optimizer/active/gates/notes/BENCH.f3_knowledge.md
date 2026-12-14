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
