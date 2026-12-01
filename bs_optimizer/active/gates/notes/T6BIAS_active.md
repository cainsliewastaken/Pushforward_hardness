# T6BIAS — active admin note (active_admin:am3, signing fork; not the proposer), 2026-11-30
RULES_AT: 1708912 HEAD: 81c25b9 FRAME_DIFF: read (CHARTER/SWARM_SETUP appendix lines since 1708912: one login node; Login-GPU runs as a class; step-back only for loops; structural changes after a pass; workers as forks; derive, don't recombine; none bears on a CPU-only log computation beyond R-H10)
CONTRACT: bs_optimizer/active/inbox/2026-11-30_1753_active-admin_T6BIAS-corrected-readout-rev1.md
DECISION: whether early-phase readings may treat ppool's g_t as unbiased, or must carry the lag and early-window term as a stated error
AUTHOR: active_admin:am3-proposer (fork)

## R-H0p (whole contract)
- Object: Thm 3(i)–(iv) of MEMORY_GAIN, a one-step estimator property per tensor and phase. Quote L26: "This is a one-step estimator property per tensor and phase, not an E12 paired contrast and not a multi-step claim." No §8 claim, no theory object treated as a choice, no estimator taken for the theory quantity (the readout is checked against Thm 3(i)'s own target), no bar, no distributional form (the threshold max(1e-3, 2 SE) is labelled "a stated convention", L26). Marks quoted per Thm 3 item (L13). PASS.

## R-H00: PASS
- Decision live: OHCE rev 1.2 carries S4 as an open miss ("routing pending (theory) for oh1v4_T6_bias", OHCE rev1.2 L57); OH1v4_theory.md MISS-ROUTED line names this task; MSEgap and OH1v5 (on hold) read early-phase gain readings.
- Precision L9 and stop condition L10 ("meets" / "exceeds" / "hypotheses fail: residual named") are stated; effort small.
- Missing-field risk checked against the logs (not trusted from the contract): ce_s5_a1.json res[0].info.steps_log has 600 per-step records, each with a per-tensor "gain" row of 40 columns whose header (res[0].info.schema.gain) includes n, T, Tstar, gw, g, vpool, gdot, lag, lagbias, nu2, sig2, xm4, kap_u. The field names appear once in the file because they are column headers, not because the series is absent. mse_s{5,6}_a1.json are present. The readout can run from the logs; L23's stop-and-list rule covers any gap. No unplanned rerun.

## Row
- R-H0a–c and Needed?: block present (L12–16), PARTLY_ANSWERED / PARTLY_MEASURED / NOT_DONE_BEFORE consistent with OH1v4_theory.md SCORED oh1v4_T6_bias (missed) and the MISS-ROUTED line. PASS.
- R-H5: not a duplicate of OHCE (OHCE rev 1.2 defers S4 to this routing), MSEgap or OH1v5; Lookups present (L37–42). PASS.
- R-H6: cites MEMORY_GAIN Thm 3 (i)–(iv), Thm 5, tm5's decomposition decomp.py (present at held/masters/theory5/T6bias_check/). PASS.
- R-H8: numeric predictions (L29–32), cost CPU minutes, no GPU. PASS.
- R-H10: CPU only on login05, thread-capped, worker fork; no Slurm, no GPU. PASS.
- R-H13: N/A (no GPU run).
- R-H14: new item; routed from a SCORED miss. PASS.
- R-S3: one worker fork, one computation. PASS.

## Findings (WORDING, non-blocking)
- W1: name the field source: per-step rows are in res[0].info.steps_log[*].gain[tensor] with column order res[0].info.schema.gain (not "per-step gain fields" generically).
- W2 (for the theory row, not judged here): (a)'s reference is the ratio on "the next T* steps"; that window has its own first-order lag relative to step t (opposite sign to the backward window), so "net of the logged lag term" may leave about twice the lag, or none, depending on how the reference is aligned. tm5 to confirm the reference's centring.

R-H00: PASS
SIGN gate=T6BIAS role=active rule=R-H00 verdict=PASS by=active_admin:am3 contract_md5=94ff29b6221df03381326d84a4318241 runs=d41d8cd98f00b204e9800998ecf8427e items=R-H00,R-H0p
ROW: PASS
SIGN gate=T6BIAS role=active rule=ROW verdict=PASS by=active_admin:am3 contract_md5=94ff29b6221df03381326d84a4318241 items=R-H0a,R-H0b,R-H0c,R-H5,R-H6,R-H8,R-H10,R-H13,R-H14,R-S3
CONSOLIDATED: PENDING (theory, closed, knowledge)
