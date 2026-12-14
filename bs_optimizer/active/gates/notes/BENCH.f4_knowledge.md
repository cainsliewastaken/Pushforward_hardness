# BENCH.f4: knowledge role audit (job 20261214-052244_BENCH.f4_audit_0d0d, 2026-12-14)

CONTRACT: bs_optimizer/active/inbox/2026-12-14_BENCH.f4.md, md5 5da6190b8030139d2260525db0307364 (checked on disk).
HEAD: b858fc3a. Read only; nothing run on a GPU. This fork wrote only this file.

QUOTE: bs_optimizer/active/inbox/2026-12-14_BENCH.f4.md | So the task is: not a measurement; a one-line code change.

RULINGS: no BEST_STEP §0–§1 ruling or §8 non-result is touched; no theory object enters.

## R-H0b (first): PASS
- Nothing is measured; no state, trajectory, reading or baseline is made or remade. INDEX and ASSETS hold no fact or asset about this pin. DF66 and ASSETS L172 (E9R's e9r_rounds) are E9R's limit check, not E9R.u1's e9ru1_mem, and stay as they are.
- The fault was already recorded as an owed install order (D1_code.md, "Install order" line and its OWED line) and as must finding 1 of records/bench/763ab69d9f45..23113852c443.json; both are cited. The change does not remake anything.

## Facts checked against disk (05:23)
- md5: bench/d1_scale.py 850e0f11, bench/e9r_rounds.py 36cef7cb, bench/e9ru1_mem.py b788ab5c; 1d382e4e:bench/d1_scale.py ac3bb8cf. All as stated.
- e9ru1_mem.py:33 holds the pin; L73 makes the output folder before the check at L130; halt() exits 9 (L106).
- AST of the 11 extracted names: 11 found in each version, none differs (checked by this fork).
- $SCRATCH/hn_logs/node/done.txt has no e9ru1_mem line; no $SCRATCH/hn_logs/bso_E9Ru1 folder. The run has not started.
- records/pipeline/E9R.u1/revise_7b152119.json holds the e9ru1_mem command.

## Row
- R-H0p: PASS (no theory object, reading rule or reference enters).
- R-H0b+: N/A (no estimator). R-H2: N/A. R-H11: PASS (no measurement claimed).
- R-H12: PASS (files, md5s and commit named; the run records the extracted file's md5 in its inputs, e9ru1_mem.py:132, so its later fact names the d1_scale.py that ran).
- R-H14: PASS (new task). R-H15: N/A (no optimizer difference).
- R-S1: PASS. R-S2: PASS.

## Outside this task (not a finding on the contract)
- knowledge/ASSETS.md has no planned row for E9R.u1's product ($SCRATCH/hn_logs/bso_E9Ru1/mem); it is owed by knowledge, not by BENCH.f4.

## VERDICT (knowledge): pass
