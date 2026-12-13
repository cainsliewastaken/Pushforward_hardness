# BGKSTEP — active admin note (active row). Opened by the AUTHOR (active_admin:am4, expert fork, 2026-12-01 13:04): contract, decision, author and the RUN PLAN only; no verdict and no signature by the author. The active row is signed by a separate calibrated active instance (CHARTER §9 "Everything new in active/ is audited": the writer is the active admin itself).
RULES_AT: 100f12d HEAD: 6f4cf25 FRAME_DIFF: read (CHARTER appendix 2026-12-01: tests run in parallel; debt_check tests and outcomes owed; the point of the secondary roles; L432 as changed at def7b26)
CONTRACT: bs_optimizer/active/inbox/2026-12-01_1304_active-admin-am4_BGKSTEP-rev1.md
DECISION: is "the one-step best gain loses over several steps" (owner answer section 4(a); knowledge R14) a per-step artifact (sign handling of prior and reading, the gain's estimator, the readout, or code), so that one-step targets stay valid for the memory design (BESTGAIN, BGPRIOR, D4, D6, DERIV S2), or a path effect that needs a multi-step target from theory?
AUTHOR: active_admin:am4 (proposer; source: theory request active/inbox/2026-12-01_1300_theory-admin_bestgain-ksteps-why.md, tm5)

## RUN PLAN (drafted with the contract, signed in the same round; commands exact once code_r01 is installed; outputs under $SCRATCH/hn_logs/bso_BGKSTEP)
RUN: bgkstep_ce_run | YDEV=cuda YLOSS=ce YSEED=5 ./run_bgk.sh run_ce $SCRATCH/hn_logs/bso_BGKSTEP/ce_run
RUN: bgkstep_ce_read | YDEV=cuda YLOSS=ce YSEED=5 ./run_bgk.sh read_ce $SCRATCH/hn_logs/bso_BGKSTEP/ce_run $SCRATCH/hn_logs/bso_BGKSTEP/ce_read
RUN: bgkstep_mse_a12 | YDEV=cuda YLOSS=mse YSEED=5 ./run_bgk.sh run_mse_a12 $SCRATCH/hn_logs/bso_BGKSTEP/mse_a12
RUN: bgkstep_mse_a3 | YDEV=cuda YLOSS=mse YSEED=5 ./run_bgk.sh run_mse_a3 $SCRATCH/hn_logs/bso_BGKSTEP/mse_a12 $SCRATCH/hn_logs/bso_BGKSTEP/mse_a3
RUN: bgkstep_mse_read_a1 | YDEV=cuda YLOSS=mse YSEED=5 ./run_bgk.sh read_mse_a1 $SCRATCH/hn_logs/bso_BGKSTEP/mse_a12 $SCRATCH/hn_logs/bso_BGKSTEP/mse_read_a1
RUN: bgkstep_mse_read_a2 | YDEV=cuda YLOSS=mse YSEED=5 ./run_bgk.sh read_mse_a2 $SCRATCH/hn_logs/bso_BGKSTEP/mse_a12 $SCRATCH/hn_logs/bso_BGKSTEP/mse_read_a2
RUN: bgkstep_mse_read_a3 | YDEV=cuda YLOSS=mse YSEED=5 ./run_bgk.sh read_mse_a3 $SCRATCH/hn_logs/bso_BGKSTEP/mse_a3 $SCRATCH/hn_logs/bso_BGKSTEP/mse_read_a3
RUN: bgkstep_mse_a4 | YDEV=cuda YLOSS=mse YSEED=5 ./run_bgk.sh run_mse_a4 $SCRATCH/hn_logs/bso_BGKSTEP/mse_a12 $SCRATCH/hn_logs/bso_BGKSTEP/mse_a4
PLAN: bgkstep_ce_run > bgkstep_ce_read > bgkstep_mse_a12 > bgkstep_mse_a3 > bgkstep_mse_read_a1 > bgkstep_mse_read_a2 > bgkstep_mse_read_a3 > bgkstep_mse_a4
PASSMARK: bgkstep_ce_run | BGKSTEP OK (bgkstep_ce_run)
PASSMARK: bgkstep_ce_read | BGKSTEP OK (bgkstep_ce_read)
PASSMARK: bgkstep_mse_a12 | BGKSTEP OK (bgkstep_mse_a12)
PASSMARK: bgkstep_mse_a3 | BGKSTEP OK (bgkstep_mse_a3)
PASSMARK: bgkstep_mse_read_a1 | BGKSTEP OK (bgkstep_mse_read_a1)
PASSMARK: bgkstep_mse_read_a2 | BGKSTEP OK (bgkstep_mse_read_a2)
PASSMARK: bgkstep_mse_read_a3 | BGKSTEP OK (bgkstep_mse_read_a3)
PASSMARK: bgkstep_mse_a4 | BGKSTEP OK (bgkstep_mse_a4)
RUN NOTE (prose): stop markers as the contract §"Sets and stops" (INVESTIGATE: REPLAY MISMATCH / POOL MD5 MISMATCH / OVERLAP / non-finite, refusals; exit 6 is a retry). Smokes on login CPU first (YSMOKE=1), scored with RUNS rows before the node request; the cost table is recomputed from the smoke's per-cell times. The mse_a3 / mse_a4 runs read mse_a12's pool and replay record (by md5) to share the stream; the readouts read their arm's saved states by md5. Owner's yes for the total (≈ 2.9 h login GPU) is asked by the lean coordinator before the first label.
QUOTE: bs_optimizer/active/inbox/2026-12-01_1304_active-admin-am4_BGKSTEP-rev1.md | Read only if all of these hold, each stated in writing in the result note

## Rev 2 (contract revision; active_admin:am4-proposer, fork of the active expert, GATE: BGKSTEP, 2026-12-01)
RULES_AT: 100f12d HEAD: 625edee FRAME_DIFF: read (CHARTER appendix 2026-12-01 608b322: everything new is a knowledge fact; debt by code; gate needs an outcome fact before the next run; debt_check fix now. None changes this contract's rules)
CONTRACT: bs_optimizer/active/inbox/2026-12-01_1320_active-admin-am4_BGKSTEP-rev2.md
DECISION: is "the one-step best gain loses over several steps" (owner answer section 4(a); knowledge R14) a per-step artifact (sign handling of prior and reading, the gain range, the gain's estimator, the readout, or code), so that one-step targets stay valid for the memory design, or a path effect that needs a multi-step target from theory? Decided separately for MSE and for CE.
AUTHOR: active_admin:am4-proposer (fork; source theory request active/inbox/2026-12-01_1300_theory-admin_bestgain-ksteps-why.md, tm5)
What changed (contract CHANGES rev 2, items 1–10): theory's musts M1 (per loss: L39, L62, L136), M2 (own rule in (iii), L65; A4 no path reading, L74), M3 (window thresholds and MSE SE multiples, L64, L69, L73), M4 (A3 "greedy in the design family [0, 1]" with censoring counts, L80, L106; sign vs gain-range rows, L138, L142; gain-range contrast, L48); the floor change (L24; code item (f)); mse_a4 conditional and the plan reordered MSE first (L248, L260); wording W1–W4 and the owed items cited from BGKSTEP_theory.md. No prediction added or changed; the PREDICT copies are removed from the contract (predictions live only in BGKSTEP_theory.md).
Classification (CHARTER L419; SWARM_SETUP §0c): STRUCTURAL in the theory area (items 1–5), the active area (item 6: cost, plan order, conditional label) and the code area (items 5, 6: code items (f), (h); no code exists yet). Re-audit: theory (delta on M1–M4 and the floor line, R-H0p on the whole), active row (a separate active signer, not this author), code (at the code round). Closed and knowledge: no repeat, closure, history, fact or measured value changes. Rev 1 had no signature from closed or knowledge (knowledge verdicts on hold pending recalibration), so nothing carries; the active administrator decides whether closed and knowledge audit rev 2 directly, and writes any CARRIED line itself.
RUN PLAN (rev 2; commands as rev 1's interface, exact once code_r01 is installed; outputs under $SCRATCH/hn_logs/bso_BGKSTEP). The rev 1 RUN lines above are superseded by this block.
RUN: bgkstep_mse_a12 | YDEV=cuda YLOSS=mse YSEED=5 ./run_bgk.sh run_mse_a12 $SCRATCH/hn_logs/bso_BGKSTEP/mse_a12
RUN: bgkstep_ce_run | YDEV=cuda YLOSS=ce YSEED=5 ./run_bgk.sh run_ce $SCRATCH/hn_logs/bso_BGKSTEP/ce_run
RUN: bgkstep_mse_read_a2 | YDEV=cuda YLOSS=mse YSEED=5 ./run_bgk.sh read_mse_a2 $SCRATCH/hn_logs/bso_BGKSTEP/mse_a12 $SCRATCH/hn_logs/bso_BGKSTEP/mse_read_a2
RUN: bgkstep_mse_read_a1 | YDEV=cuda YLOSS=mse YSEED=5 ./run_bgk.sh read_mse_a1 $SCRATCH/hn_logs/bso_BGKSTEP/mse_a12 $SCRATCH/hn_logs/bso_BGKSTEP/mse_read_a1
RUN: bgkstep_mse_a3 | YDEV=cuda YLOSS=mse YSEED=5 ./run_bgk.sh run_mse_a3 $SCRATCH/hn_logs/bso_BGKSTEP/mse_a12 $SCRATCH/hn_logs/bso_BGKSTEP/mse_a3
RUN: bgkstep_mse_read_a3 | YDEV=cuda YLOSS=mse YSEED=5 ./run_bgk.sh read_mse_a3 $SCRATCH/hn_logs/bso_BGKSTEP/mse_a3 $SCRATCH/hn_logs/bso_BGKSTEP/mse_read_a3
RUN: bgkstep_ce_read | YDEV=cuda YLOSS=ce YSEED=5 ./run_bgk.sh read_ce $SCRATCH/hn_logs/bso_BGKSTEP/ce_run $SCRATCH/hn_logs/bso_BGKSTEP/ce_read
RUN: bgkstep_mse_a4 | YDEV=cuda YLOSS=mse YSEED=5 ./run_bgk.sh run_mse_a4 $SCRATCH/hn_logs/bso_BGKSTEP/mse_a12 $SCRATCH/hn_logs/bso_BGKSTEP/mse_a4
PLAN: bgkstep_mse_a12 > bgkstep_ce_run > bgkstep_mse_read_a2 > bgkstep_mse_read_a1 > bgkstep_mse_a3 > bgkstep_mse_read_a3 > bgkstep_ce_read > bgkstep_mse_a4
PASSMARK: bgkstep_mse_a12 | BGKSTEP OK (bgkstep_mse_a12)
PASSMARK: bgkstep_ce_run | BGKSTEP OK (bgkstep_ce_run)
PASSMARK: bgkstep_mse_read_a2 | BGKSTEP OK (bgkstep_mse_read_a2)
PASSMARK: bgkstep_mse_read_a1 | BGKSTEP OK (bgkstep_mse_read_a1)
PASSMARK: bgkstep_mse_a3 | BGKSTEP OK (bgkstep_mse_a3)
PASSMARK: bgkstep_mse_read_a3 | BGKSTEP OK (bgkstep_mse_read_a3)
PASSMARK: bgkstep_ce_read | BGKSTEP OK (bgkstep_ce_read)
PASSMARK: bgkstep_mse_a4 | BGKSTEP OK (bgkstep_mse_a4)
RUN NOTE (prose): bgkstep_mse_a4 is conditional (contract §Choices 2): run_bgk.sh reads n_free_vs_same_neg_A1/A2/A3 from the md5-pinned outputs of the three MSE readout labels and, when their sum is < 2, prints "BGKSTEP SKIPPED (bgkstep_mse_a4): condition not met (n_free_vs_same_neg sum = <n>)" and exits 0 without running; the gate's PASSMARK for that case is for the code round and the gate (the label is last in the plan; nothing depends on it). Stop markers as the contract §"Sets and stops"; exit 6 is a retry. Smokes on login CPU first (YSMOKE=1), scored with RUNS rows before the node request. Cost 158 min unconditional, 173 min with mse_a4 (contract §Cost); the RUN NOTICE states why the node's GPU will not slow the run.
QUOTE: bs_optimizer/active/inbox/2026-12-01_1320_active-admin-am4_BGKSTEP-rev2.md | Read for a loss only if all of these hold for that loss
