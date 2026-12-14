# BENCH2.u1, knowledge audit (job 20261214-104749_BENCH2.u1_audit_e798, HEAD 8dcc01bb, contract md5 a641a4caa6480a4e8b9a172b403758c5)

RULINGS:
- BEST_STEP §8: "Anything about more than one step or about the final loss." — obeyed: the note claims nothing about training or end loss; it is about wall seconds.

VERDICT: PASS

R-H0p (whole contract): PASS. No statement about R, the best step, Phi_k or a gain; SOAP, Adam, Muon are reference points; wall time is kept apart from flops [FL1].

DECISION: whether a GPU profile is run to attribute SOAP's wall-time gap, or not (result: not run).
QUOTE: bs_optimizer/theory/inbox/BENCH2.u1.md | No fact times a part of a step.

## Items
- R-H0b PASS: INDEX.md and ASSETS.md searched; no fact, asset or planned row holds a profile or a timed part of a step. F26 measures the seconds; F24 and F25 hold 30-step SOAP lines on the same GPU (K1). Per-run wall seconds for SOAP and Adam on the yardstick are also in saved logs (bso_A1_sweep0b, bso_A3_eqflop_r2, cumulative [s] per arm, not in any fact): no breakdown either.
- R-H0b+ PASS: no quantity is estimated. R-H2 N/A. R-H14 PASS: new task.
- R-H11 PASS: F26 labelled preliminary; the premise states one run per cell, seed 5, shared GPU.
- R-H12 PASS: log md5 3f1fb765, bench2.py md5 9a052031 match; the nine s/step and F/step agree with the log and F26; the ratios, gaps and GFLOP/s of items 1-2 recomputed and agree.
- R-H15 N/A for the note; knowledge's own SUMMARY.md has no bullet for this gap (K2).
- R-S1 PASS. R-S2: PASS with K1.

## Findings (none must: the decision and its reason are unchanged)
- K1: saved output partly bears on the cause. bench2.py's s/step is the training time over all K steps, step 1 included (L417-L431, L458). SOAP lines at K = 30 (F24 pin run and F25 repro) and K = 50 (F26) give, if total = E + c*K and the GPU load was alike (not recorded for the 30-step runs): cls c = 0.002-0.004 s/step, E = 1.5-1.6 s; lm c = 0.11-0.12, E = 1.3-1.5 s; dyn c = 0.037, E = 0.5 s. So a one-off cost may be most of the 33.6 ms cls average and a part of lm's and dyn's. Adam and Muon have one length only, so their ratios after the one-off cannot be formed. L41 "No output on disk separates them" is too strong, and the ratios of the title are 50-step averages with step 1 in them. A one-off would only lower F26's K = 1000 line estimates; lm stays over 60 min, so the sweep-time rule's reading is unchanged.
- K2 (knowledge's own follow-up, not the note's): knowledge/SUMMARY.md "Unexplained differences" has no bullet for F26's wall-time gap; add one, naming this task's outcome and revive T1-T2, and add to F26 that its s/step includes step 1.

R-H0b: ALREADY_HELD_IN_PART (F24, F25, F26; no breakdown anywhere)
ROW: PASS

## DECISION line (copied from the active note)
DECISION: whether a GPU profile is run to attribute SOAP's wall-time gap, or not (contract result: not run).
