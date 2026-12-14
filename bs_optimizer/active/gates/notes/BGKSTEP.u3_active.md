## Audit of theory/inbox/BGKSTEP.u3.md (md5 c108412a718c7ea569eedacc756ec4fa), active, 2026-12-14, HEAD eafafa2a (8422e1ed in the tree at reading), job 20261214-110850_BGKSTEP.u3_audit_894a

VERDICT: PASS (no must).

Read: the contract; theory/inbox/BGKSTEP.u1.md and its active audit notes; records/facts/bgprior_align_mse.json; knowledge/facts/DF2, DF39, DF88, DF97; BEST_STEP.md L21, L191; theory/THEORY.md L9, L439, L443 (current text); BGPRIOR rev 5 run plan; node/done.txt; BGKSTEP's pipeline and score records; node log bgpu1_replay.

Checked.
- Decision value: the decision (run now or keep the hold) is named, with a yes/no precision; no run is asked.
- The line cites and the two ruling quotes match. The DF97 numbers (alpha 1.33 SE 0.097; 0.0184 SE 0.0020; 0.0139 SE 0.0022) match the fact.
- T1-T3: BGKSTEP has no MSE outcome row (bgkstep_mse_a12 is DF88 only; bgkstep_ce_run ended REPRO_FAIL, not scorable) and no hold or drop record. Not met. T4: D4MSE.m1 sets no gain over a run. Not met.
- "No state past t = 100" for BGKSTEP holds. The 300-step replay in the log (bgpu1_replay, BGPRIOR.u1) is CE, so it does not change the MSE reading.

Non-blocking.
- N1 (contract, DF97 bullet). "If T1 fires, only arm 2's state is missing" is stronger than T1's own text, which also reads arm 1's saved state_k300.pt for a contrast the label lacks. DF97 prints g = 0.1, 0.5, 1 and the fitted direction; it has no prior-swap contrast and no free gain-target contrast. Which is missing depends on the MSE row. T1 stands as written, so the decision does not change.
- N2 (contract, "Not yet read"). bgprior_replay_mse_a2 has since run (done.txt, 11:05-11:11, exit 0); part 3's grid and align readout have not. It reads k = 100, not past it.
- N3 (contract, "Done means"). A closed task is not a cover: DF39's line for MSE past k = 100 stays REQUESTED (R14), and T1-T4 should sit in a hold line (closed/INDEX.md), which BGKSTEP.u1 does not yet have there.

Items: R-H00 PASS. R-H0a-c PASS. R-H5 PASS. R-H6 PASS. R-H8 N/A (no run). R-H10 PASS (stand-ins and 1-seed labels). R-H13 N/A. R-H14 PASS. R-S3 PASS.

QUOTE: bs_optimizer/theory/inbox/BGKSTEP.u3.md | The difference past k = 100 stays open, held under T1–T4 as in BGKSTEP.u1.
