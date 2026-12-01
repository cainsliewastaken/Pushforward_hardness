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

# Delta on rev 1.2 (active_admin:am3, signing fork), 2026-11-30
RULES_AT: 1708912 HEAD: dc8670d FRAME_DIFF: read (no frame change since my rev 1 entry)
CONTRACT: bs_optimizer/active/inbox/2026-11-30_1802_active-admin_T6BIAS-corrected-readout-rev1.2.md
- R-H0p (whole rev 1.2): one-step estimator property, Thm 3 marks quoted, conventions labelled, lag reported not netted; no ruling contradicted. PASS on the premise.

## R-H00: FAIL (STRUCTURAL) — no plausible outcome changes the stated decision
- Decision (L7): "whether early-phase readings may treat ppool's g_t as unbiased, or must carry the measured total offset as a stated error".
- Rule 5 (L26): "k < 52: no left flank, so the steps are excluded. The k ≤ 100 phase is read through rules 2–4 on its included steps only, typically 'hypotheses fail' (coverage). Then early readings (OHCE, MSEgap) carry the logged total offset with its readout as a stated error." Rule 2 (L23) defines that offset as "(logged bias_lw ± its readout)", the existing readout. Rule 6 (L27) excludes outright the MSE tensors with T* 456–1245 (emb, b0.q, b0.k, b1.q, b1.k).
- So in every case the early decision reads, the answer is fixed before the run: early CE and early MSE map to "hypotheses fail", and early readings carry the already-logged bias_lw as their error. tm5's own prediction (L48) gives that 80%. The other 20% ("meets"/"exceeds" on a few included early steps) cannot license "unbiased" for the excluded k < 52 steps, so it changes nothing either. The discriminating outputs are the 100 < k ≤ 300 and late phases.
- No pending decision reads those phases: OHCE rev 1.3 routes only the EARLY miss here (OHCE rev1.3 L21; extract L4), and its late readings already treat the late bias (0.002–0.005) as below its 0.02 convention. MSEgap's theory note L304 says the logged −0.024 to −0.065 "does not change the order" and only cites it. OH1v5 is on hold for other settle conditions.
- On the coordinator's question: mapping k < 52 to "hypotheses fail" with the measured total offset as the stated error is exactly what rules 2/5 already do. It is right as a reading rule, but it is available NOW from the logged bias_lw, with no task.
- Minimal fixes (proposer's choice):
  (a) Withdraw T6BIAS. Record on OH1v4_theory.md / OH1v4MSE_theory.md (theory master) `MISS-ROUTED: oh1v4_T6_bias | no task: early readings carry the logged bias_lw ± readout as a stated error (rule as T6BIAS rev 1.2 L23/L26); late phases already below the readers' conventions; no pending decision reads a corrected readout`, and have OHCE cite that rule instead of T6BIAS.
  (b) Keep a task only if a named decision reads an outcome the logs don't already give. For example, an early-phase readout that needs no left flank (a forward-only reference with its own lag computed, tm5 rev 1 S2) AND a reader whose choice changes between "logged offset" and "corrected offset". State that reader and how it changes.

## Row (delta)
- R-H0a–c and Needed?: present (L29–33). PASS.
- R-H5: overlaps OHCE's early account; resolved by (a) or (b). Not a duplicate as written. PASS.
- R-H6: Thm 3 cited; the D(M) term labelled [truncation: second order]. PASS.
- R-H8: predictions numeric; cost CPU minutes. PASS. (Value of the run fails under R-H00 above.)
- R-H10: CPU, login05, worker fork, thread-capped. PASS. R-H13: N/A. R-H14: new item, routed from a SCORED miss. PASS.
- R-S3: FAIL (soft): the effort (three revisions, a worker, four audits) is out of proportion to a decision fixed in advance (charter §9; R-H00).

## CARRIED
CARRIED: 03fe7aeb0333398009c36dbf7d0bb215 roles=none | knowledge (km3, ROW PASS on 94ff29b6) does NOT carry: rev 1.2 rests on new log numbers in knowledge's area (R-H12 traceability) that km3 has not checked: rule 6's "T* 456–1245" for the excluded MSE tensors (no log line cited), the equal-flank coverage "0.34–0.38 of late CE steps" (L13), and tm5's toy medians (L48, labelled toy). closed (cm FAIL on 94ff29b6 and 6574a4d8) and theory (tm5 FAIL on both) were blocking and re-check in any case.

R-H00: FAIL
SIGN gate=T6BIAS role=active rule=R-H00 verdict=FAIL by=active_admin:am3 contract_md5=03fe7aeb0333398009c36dbf7d0bb215 runs=d41d8cd98f00b204e9800998ecf8427e items=R-H00
ROW: BLOCK
SIGN gate=T6BIAS role=active rule=ROW verdict=BLOCK by=active_admin:am3 contract_md5=03fe7aeb0333398009c36dbf7d0bb215 items=R-H00,R-S3
CONSOLIDATED: PENDING (active BLOCK on R-H00: no outcome changes the early decision; fix (a) withdraw with a MISS-ROUTED no-task line, or (b) name a reader whose choice the corrected readout changes. theory tm5, closed cm and knowledge km3 deltas on 03fe7aeb not yet in)
