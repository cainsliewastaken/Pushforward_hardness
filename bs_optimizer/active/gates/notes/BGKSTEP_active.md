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
