# BGKSTEP.u3: knowledge audit (knowledge role, dispatcher fork, job 20261214-110849_BGKSTEP.u3_audit_49d0)
CONTRACT: bs_optimizer/theory/inbox/BGKSTEP.u3.md md5 c108412a718c7ea569eedacc756ec4fa
HEAD: eafafa2a (job); checked in the working tree at b8c6c41e
DECISION: MSE past k = 100: no run now; held under BGKSTEP.u1's T1-T4, no new trigger.

## RULINGS (best_step/BEST_STEP.md, verbatim; obeyed?)
§1: "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." Obeyed: no run, no design constant.
§8 (not proved): "Anything about more than one step or about the final loss." Obeyed: the end-loss difference is stated as a gap in what has been read, not as a theory result (L25).

## First item, R-H0b: PARTLY_MEASURED
Searched: knowledge/INDEX.md, ASSETS.md and SUMMARY.md; DF2, DF24, DF39, DF88, DF97; records/facts/bgprior_align_mse.json; node/done.txt; the BGKSTEP and BGPRIOR run folders under hn_logs.
- The note remakes nothing: no run. It reuses BGKSTEP.u1's decision and adds what was read since (DF97, DF88).
- DF97 values checked against the fact: alpha 1.33 (SE 0.097), J(0.1) - J(0.5) = 0.0184 (SE 0.0020), J(0.1) - J(1) = 0.0139 (SE 0.0022), outcome (a), at k = 300; 1 seed, preliminary. DF88: both arms replayed to t = 100, states saved.
- DF2.md L11, DF97.md L30 and DF39.md L29 say what L21 cites them for.
- Triggers: no bgkstep_mse_read label is in done.txt and bgkstep_ce_run ended REPRO_FAIL, so no MSE outcome row exists (T1, T2) and the MSE labels are still to run (T3). D4MSE.m1 is a one-step measurement at k = 150-550 that informs a later design's gain target; it sets no gain over a run (T4).

## Wording (never blocks)
- W1 (L29). "If T1 fires, only arm 2's state is missing" is stronger than T1, which also reads arm 1's saved state_k300.pt for a contrast the label lacks. DF97 prints the sign handling, the gains 0.1, 0.5, 1 and the prior's alignment; it has no gain-target, estimator or prior-swap contrast. T1 stands as written, so the decision does not change.
- W2 (L30). bgprior_replay_mse_a2 has run (done.txt, 11:05-11:11, exit 0); part 3's grid and alignment readout have not. Part 3 reads k = 100 only.
- W3 (L44). The knowledge page's difference ends "COVERED: <open task id>" or "REQUESTED: <file>". A closed derivation is neither, so the MSE part past k = 100 stays REQUESTED (R14; DF39's cover-check lines); BGKSTEP.u1 and this note are cited there, not used as the cover.

## Row
R-H0b+: N/A (no design estimate).
R-H2: PASS. No estimate is stated as a theory quantity; both gains are labelled stand-ins.
R-H11: PASS. One seed, labelled preliminary.
R-H12: PASS. Reused numbers are tied to DF facts, which name run folders and commits.
R-H14: PASS. New content since BGKSTEP.u1 (DF97, DF88); no move back.
R-H15: PASS with W3 (the difference stays covered by the R14 request).
R-S1: PASS. R-S2: PASS.
VERDICT: PASS

QUOTE: bs_optimizer/theory/inbox/BGKSTEP.u3.md | The difference past k = 100 stays open, held under T1–T4 as in BGKSTEP.u1.
QUOTE: bs_optimizer/knowledge/facts/DF97.md | "0.1 beaten" is resolved (beyond 2 SE) at both states.
R-H0b: PARTLY_MEASURED
ROW: PASS
