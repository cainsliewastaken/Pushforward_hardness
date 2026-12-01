# T6BIAS rev 1 — closed row, round 1 (CLOSED ADMIN fork of the calibrated closed master closed_admin:cm), 2026-11-30
Brief: ACTIVE master am3 (socket 1205759 = ROSTER.json active role at HEAD 398b61a). Gate ID T6BIAS. Findings marked STRUCTURAL (blocks) or WORDING (never blocks; owner rule, CHARTER appendix "Structural vs wording vs code").
RULES_AT: 1919c28 HEAD: ac1b636 FRAME_DIFF: read
CONTRACT: bs_optimizer/active/inbox/2026-11-30_1753_active-admin_T6BIAS-corrected-readout-rev1.md, md5 94ff29b6221df03381326d84a4318241

Frame diff read (1919c28..HEAD, CHARTER +28, SWARM_SETUP +31), incl. §0c "Every missed prediction is routed" / "A miss is routed by the theory admin", "Mechanical lines by script", "Structural vs wording vs code", "One pass per directory per task". The miss-routing rules bear on R-H14 (below); none changes the closed row's items.

RULINGS: (BEST_STEP.md md5 3840590332a7191c9955fa8656912262, verbatim from held/masters/closed/RULINGS.md)
- L23: - Batch: the step is computed from the batch; the full dataset is used only by the theory, to judge a step once it is fixed. The full kernel and the uncertainty on each true kernel mode are taken as known ("left as an infinite series on the moments"). No distributional form (no Gaussian) is assumed. No per-mode trust levels. The metric is the expected loss on all the data.
- L189: - The per-mode form of the expected residual for cross-entropy.
- L191: - Anything about more than one step or about the final loss.
Obeyed? L23: the SE is a block bootstrap over steps (L21) and the threshold max(1e-3, 2 SE) is "a stated convention" (L26); no distributional form is assumed. Obeyed. L189: the object is ppool's g_t against MEMORY_GAIN Thm 3's window target, a per-tensor weight-basis estimator property, not Theorem 12's χ_k on CE. Obeyed. L191: "not an E12 paired contrast and not a multi-step claim" (L26); Lookups "BEST_STEP §8 L191 (not invoked)". Obeyed.

## R-H0p (whole contract, BEST_STEP terms)
- Object: a one-step estimator property of ppool's corrected gain g_t (DESIGN M3's per-tensor weight-basis stand-in, MEMORY_GAIN Thm 3/5) per tensor and phase. Not a theory result about the step, not χ_k, not the end loss. Allowed.
- Decision options: "treat ppool's g_t as unbiased" early, or "carry the lag and early-window term as a stated error". Both are labels on later readings (OHCE, MSEgap, OH1v5); neither treats a theory object as a design option, uses a bar, or closes anything. Allowed.
- The miss is not called a theory gap: tm5's R-H2b (OH1v4_theory.md L259; OH1v4MSE_theory.md L214) ruled out stand-in/object/bug before routing; the contract inherits that (L4–L5). Allowed.
- Re-scoring: the contract writes a new prediction for a new readout (L28–L32) and does not touch the SCORED missed lines (OH1v4_theory.md L260, OH1v4MSE_theory.md L215). Allowed; see W1 (say so).
- T6 timing-run numbers: the inputs are the 600-step a1 runs (CE s5/s6/s7, MSE s5/s6; RUNS L387–L388 for MSE), not the T6 100-step timing runs (RUNS L362, L383, "timing run, not a result"); the T6 run's 0.01521 equals s5's first-phase value (OH1v4_theory note) and is not used as a result. Labels: "CE 3 seeds, MSE 2 seeds; preliminary" (L26). Allowed.
- But see S1: the comparator of readout (a) is not the target it is said to be, by more than the decision's threshold. Under R-H0p this is "misstates what the theory says" about the predicted object; it is scored here under R-H1 (object identity) as STRUCTURAL.
R-H0p: PASS on the premise (no ruling contradicted, no theory claim misstated beyond S1, which is counted once, under R-H1).

## R-H0c (first among the row items): NOT_DONE_BEFORE
- closed/README C6, C8–C11, closed/SUMMARY, closed/REVIEW_2026-11-30: no entry reads ppool's bias. Not done before.
- ON_HOLD: OH1 (on hold, OH1v5 its successor), OH5 (measured per-tensor gain): neither computes a corrected bias readout. Not touched.
- OH1v4 notes: SCORED missed + R-H2b + MISS-ROUTED to this request (OH1v4_theory.md L257–L262; OH1v4MSE_theory.md L212–L217). tm5's decomposition (theory5/T6bias_check/decomp.py a36159ff, decomp_out.txt) splits bias_lw into the logged lag, an aggregation term and a residual on the same jsons; T6BIAS adds an independent-reading reference and a block-bootstrap SE, which can change the answer (the decomposition has no reference independent of the window and no SE). Difference stated implicitly (L4–L5, L20–L21); see W2.
- OHCE (rev 1.2 L21, L63): carries the early bias as an open R-H7 miss, "routing pending"; computes nothing on it. No overlap; T6BIAS is that routing.
- MSEgap (rev 5.2 signed; theory note L304 and L572): uses the logged lagbias as a first-order magnitude ("Cite it; do not measure it"); computes no corrected bias. No overlap; the contract names the bearing (L8).
- OH1v5 (rev 2.5): no bias_lw / lagbias readout in the contract or its notes (grep). No overlap.
- MEMORY_GAIN Thm 3 (i)–(iv) / §7: the formulas the readout uses; nothing computed. MEASERR E12: scope noted (L26: not an E12 contrast). ESTIMATORS E3/E4: Gaussian illustration / ratio of sums; nothing computed on these runs.
R-H0c: NOT_DONE_BEFORE.

## Row
- R-H9: PASS. No closure language; neither decision branch closes or shelves the derived gain; OHCE/MSEgap/OH1v5 readings only get a label.
- R-H14: PASS. New item; required by SWARM_SETUP §0c ("Every missed prediction is routed"): both SCORED lines are `missed` and carry MISS-ROUTED to the request this contract answers (OH1v4_theory.md L262; OH1v4MSE_theory.md L217). Not a loop.
- R-H5: PASS with W2. Needed? and Lookups present; "Tried before: none" omits tm5's decomposition on the same logs (cited at L4 but not listed).
- R-H1: FAIL — S1 (STRUCTURAL).
- R-H3: PASS. Thm 3(ii) "[truncation: first order in T^-1/2]" and 3(iv) "[first order]" labelled (L13); hypothesis flags (T* ≤ 10, 4th moments) printed (L22); block ≥ T*, 200 resamples, seeded.
- R-H4: N/A (no optimizer comparison).
- R-H11: PASS. CE 3 seeds, MSE 2 seeds, "preliminary" (L26); seeds reported separately; no explanation built on them beyond the label.

## Findings
- S1 STRUCTURAL (R-H1; contract L20, L29–L31): readout (a) is "each step's T*-window Σν²-weighted ratio of the readings, compared with the same ratio on readings independent of that window (the next T* steps), net of the logged lag term −(T+1)/2·ġ", and is read as "the bias against Thm 3(i)'s own target".
  - gw_t uses the T readings before t (oh1.py ppool_gain; MEMORY_GAIN §4 "Using only the past T readings"), so E gw_t ≈ χ_t − (T+1)/2·ġ, which is exactly the logged lagbias (oh1.py L378 lagbias = −(T+1)/2·gd).
  - The "next T* steps" reference is centred about (T−1)/2 steps after t, so to first order its expectation is χ_t + (T−1)/2·ġ plus its own uncorrected ratio-of-means bias, −(1−χ)((k_ν−1)−c)/T (Thm 3(ii); at χ ≈ 0 this is −2/T, law-free).
  - Net of the logged lag only, readout (a) still carries about −(T−1)/2·ġ (the same size as the lag: CE early +0.017–0.021 per decomp_out.txt, MSE early +0.023–0.036) and the reference's ratio bias (b-sized: MSE early 0.022–0.024). Both are 10–30× the 1e-3 threshold and comparable to the 2-SE band, so early "exceeds" would follow from the comparator's construction, not from the estimator: the readout would again not be the predicted object, the fault this task exists to correct.
  - Fix (any one, stated in the contract): a reference centred on the estimate's own window (readings independent of the window but at the same steps, e.g. the χ̂ shadow readings that tm5's request names as the alternative), or net the full centre offset (−T·ġ at first order, with the plug-in ġ) and apply the same (1+b) correction to the reference (or subtract its Thm 3(ii) bias); in either case state the remaining first-order terms and which phases they exceed 1e-3 in. The theory admin confirms the algebra (R-H1b).
- W1 WORDING (R-H9 / scoring): state that the SCORED missed lines (OH1v4_theory.md L260, OH1v4MSE_theory.md L215) stand and the corrected readout gets its own label and SCORED line.
- W2 WORDING (R-H5): list tm5's decomposition (decomp.py a36159ff; decomp_out.txt) under "Tried before", with what T6BIAS adds (an independent reference, a bootstrap SE). Note that decomp_out.txt ends with a traceback from a sixth invocation (mse_s5 repeated); its five reported blocks are intact.
- W3 WORDING (R-H11): MSE has 2 seeds because mse_s7_a1 was not run; say so, so "MSE 2 seeds" is not read as a dropped seed.

Fix required (STRUCTURAL): 1. S1 as above.

QUOTE: bs_optimizer/active/inbox/2026-11-30_1753_active-admin_T6BIAS-corrected-readout-rev1.md | compared with the same ratio on readings independent of that window (the next T* steps), net of the logged lag term
QUOTE: bs_optimizer/active/inbox/2026-11-30_1753_active-admin_T6BIAS-corrected-readout-rev1.md | This is a one-step estimator property per tensor and phase, not an E12 paired contrast and not a multi-step claim.
QUOTE: bs_optimizer/theory/MEMORY_GAIN.md | Using only the past T readings
QUOTE: bs_optimizer/active/gates/notes/OH1v4_theory.md | MISS-ROUTED: oh1v4_T6_bias
DECISION: whether early-phase readings may treat ppool's g_t as unbiased, or must carry the lag and early-window term as a stated error
R-H0c: NOT_DONE_BEFORE
SIGN gate=T6BIAS role=closed rule=R-H0c verdict=NOT_DONE_BEFORE by=closed_admin:cm contract_md5=94ff29b6221df03381326d84a4318241 items=R-H0c
ROW: FAIL
SIGN gate=T6BIAS role=closed rule=ROW verdict=FAIL by=closed_admin:cm contract_md5=94ff29b6221df03381326d84a4318241 items=R-H0p,R-H9,R-H14,R-H5,R-H1,R-H3,R-H4,R-H11
