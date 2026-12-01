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

# Delta on rev 1.3 (active_admin:am3, signing fork), 2026-11-30
RULES_AT: 1708912 HEAD: 09a433d FRAME_DIFF: read (CHARTER appendix "Per-step causes first; path effects last" L426, owner 2026-11-30: "A miss is diagnosed through per-step causes first — the target …, its estimator, the readout, the code")
CONTRACT: bs_optimizer/active/inbox/2026-11-30_1808_active-admin_T6BIAS-corrected-readout-rev1.3.md
- R-H0p (whole rev 1.3): a one-step estimator property against Thm 3(i)'s same-window target (L14); lag reported separately (L18); conventions labelled (L26); the old "±" correctly called a spread, not an error bound (L30); leads with a per-step cause (the estimator), as CHARTER L426 requires; no §8 claim. The jackknife's O(T⁻²) validity and the "drift does not bias at first order" claim (L15) are theory-row items, not judged here. PASS.

## R-H00: PASS (my rev 1.2 block resolved)
- Reader named and live: OHCE's early per-step result, fixed gain ahead at k = 100 (+0.0352, SE 0.0097; 3 seeds, preliminary; also cited in BESTGAIN rev 1 and km3's OHCE-readout-fact inbox file). CHARTER L426 requires its per-step causes (target, estimator, readout, code) to be ruled in or out before any path account, so this task tests the estimator's share.
- Both outcomes change a next step (L9–L10): A (|bias| ≤ 0.01) rules the estimator out, and OHCE's early account goes to the target (D4 / BESTGAIN rev 1); B (≥ 0.1) rules it in, and the estimator's early phase becomes a design item before any D4/BESTGAIN reading. Not fixed in advance: k < 52 is now read under (a), the same-window target (L17), not excluded, and the logged bias_lw is no longer the answer (L17).
- Precision "≤ 0.01 versus ≥ 0.1" against a 0.23–0.35 gap is proportionate; effort CPU minutes; stop condition L11. tm5's feasibility run ($SCRATCH/hn_logs/held/masters/theory5/T6BIAS12_check/jack_out.txt: raw-ratio jackknife medians −0.0014/−0.0030 CE k ≤ 52) makes A likely but does not compute the b and clip effects or the S-weighted per-seed statistic, so the task is not already answered (R-H0b, PARTLY_MEASURED as stated).

## Row (delta)
- R-H0a–c and Needed?: present (L28–31). PASS.
- R-H5: complementary to BESTGAIN (target) and OHCE (reader); not a duplicate. PASS.
- R-H6: Thm 3(i)–(iv) cited; tm5's check scripts cited with md5s. PASS.
- R-H8: predictions numeric (L37–38); CPU minutes. PASS.
- R-H10: CPU, login05, worker fork, thread-capped; no GPU. PASS. R-H13: N/A. R-H14: new item, routed from a SCORED miss. PASS.
- R-S3: now proportionate (one CPU computation for a live reader). PASS.

## Findings
- W1 (WORDING, apply before the run, carry): rule 4's "between" (0.01 < bias < 0.1 at some seed) names no next step. State it, e.g. "between → both the estimator (with its measured share of the 0.23–0.35 gap) and the target stay open for OHCE; neither is ruled out".
- W2 (WORDING): L8's "+0.0352, SE 0.0097" should cite its source line (km3's OHCE readout fact, once merged, or the RUNS row).

## CARRIED
CARRIED: 72a2d7e273afeb0d46aa83457a89b48b roles=none | knowledge (km3 ROW PASS on 94ff29b6 only) does NOT carry: rev 1.3 rests on new numbers in knowledge's area that km3 has not checked in this contract: OHCE's k = 100 result (+0.0352, SE 0.0097), the "derived 0.23–0.35 above the fixed 0.1" early gain gap (L8), and tm5's jack.py feasibility medians (L37, labelled preliminary). closed (cm) and theory (tm5) were blocking and re-check in any case.

R-H00: PASS
SIGN gate=T6BIAS role=active rule=R-H00 verdict=PASS by=active_admin:am3 contract_md5=72a2d7e273afeb0d46aa83457a89b48b runs=d41d8cd98f00b204e9800998ecf8427e items=R-H00,R-H0p
ROW: PASS
SIGN gate=T6BIAS role=active rule=ROW verdict=PASS by=active_admin:am3 contract_md5=72a2d7e273afeb0d46aa83457a89b48b items=R-H0a,R-H0b,R-H0c,R-H5,R-H6,R-H8,R-H10,R-H13,R-H14,R-S3
CONSOLIDATED: PENDING (theory tm5, closed cm, knowledge km3 deltas on 72a2d7e2)

## Rev 1.4 (proposer fork of active_admin:am4, 2026-11-30)
RULES_AT: 7d8eaea HEAD: 17770ce FRAME_DIFF: none
CONTRACT: bs_optimizer/active/inbox/2026-11-30_1814_active-admin_T6BIAS-corrected-readout-rev1.4.md md5 1d91e18aa9db472e640ec5395884c68d
AUTHOR: active_admin:am4 (proposer fork)

## Rev 1.4 active row (active_admin:am4, separate non-writer fork; not the proposer), 2026-11-30
RULES_AT: 7d8eaea HEAD: 9e1b8b0 FRAME_DIFF: none
CONTRACT: bs_optimizer/active/inbox/2026-11-30_1814_active-admin_T6BIAS-corrected-readout-rev1.4.md md5 1d91e18aa9db472e640ec5395884c68d
CHANGES classification (checked against the 1.3→1.4 diff): items 1–3 and 5 STRUCTURAL, agreed (estimator, decision rule, SE, predictions). Item 4 (gap_low 0.221) moves the cut-offs, so STRUCTURAL is correct (conservative). Item 6 WORDING, agreed; K-W3's k < 52 change ("T is the logged per-step field T (steps available), as oh1.py L355 computes it") only restates what the code logs, WORDING. Rule 4's change from per-seed thresholds to a seed-mean t-rule is part of item 2. No unlisted change found.
R-H0p (whole contract): PASS.
- Per-step causes first: the task rules a per-step cause (the estimator's own bias) in or out for OHCE, "Under the per-step-causes-first rule (CHARTER L426), this task rules the estimator's early bias in or out" (L9); no path effect is invoked.
- Estimator vs theory object: the target is the estimator's own target, "Thm 3(i)'s target for the gain the run used: the ratio of expectations over the SAME trailing window" (L17), not Theorem 12's χ_k; the bootstrap is labelled "[truncation: readings iid within the window (Thm 3(ii)); O(T⁻²) remainder]" (L18). The logged bias_lw's "±" is "the old comparator's spread, not an error bound" (L32).
- One SE: "SE (one definition, used everywhere): per tensor and phase, the across-seed SE of the per-seed phase mean (the seed is the unit ...)" (L20); rules 2–4 use it. cm S4 met.
- Cut-offs: "m + 2.92·SE < 0.1·gap_low = 0.022 → A; m − 2.92·SE > 0.5·gap_low = 0.11 → B; otherwise between" (L28), signed (only a positive bias can account, L9), gap_low sourced to OHCE_RESULT.md L8. They define the question's own terms (share of the gap the bias can account for), with "between" covering the middle: see W-A1.
- "Between" has its next step: "it carries the measured bias as a stated share of gap_low, and the target account (BESTGAIN) proceeds unchanged" (L13).
- No ranking, no bar, no §8 claim, no R reading.
R-H00: PASS. Reader named: OHCE k = 100 (L9). Outcome B changes the reader's order ("the gain estimator's early phase is a design item before any D4/BESTGAIN reading", L12); A and between let BESTGAIN proceed with the bias stated. Precision: cut-offs at 0.022 / 0.11 against tm5's preliminary bootstrap medians of order 1e-4 (L39), so the CE 3-seed SE suffices for the A/B call. Effort "small, CPU minutes" (L14) fits.
R-H0a–c / Needed? block: PASS. Present (L30–33): "R-H0a: PARTLY_ANSWERED. Thm 3(i) target [exact]; the bias proper is a computation from logged readings."; R-H0b cites the summaries by md5 and lines and states "No fact or RUNS row holds the bias proper"; R-H0c "NOT_DONE_BEFORE (OHCE measures held-out contrasts, a different object)". All three are correct as checked.
R-H5: PASS. Lookups present: "Tried before: tm5's decomp.py (a36159ff), ... T6BIAS12_check/ (jack.py 51096dd7, ...), T6BIAS13_check" (L46).
R-H6: PASS. "Theory: MEMORY_GAIN Thm 3 (i)–(iv), Thm 5" (L44); the bootstrap replaces the jackknife-minus-b difference "which cancels by construction" (L18). No design constant is involved; the cut-offs are outcome definitions (W-A1).
R-H8: PASS. Numeric predictions before the run: "CE k ≤ 100 seed-mean S-weighted |bias proper| ≤ 0.003 (80%) → outcome A (85%)" (L39), from tm5's bootstrap probe and labelled preliminary. Cost: "CPU minutes (84 windows × 2000 resamples per tensor-seed); no GPU, no node" (L43).
R-H10: PASS. "CPU only, login05, a worker fork, no rerun ... Thread-capped" (L36).
R-H13: N/A (no GPU run; reads saved logs).
R-H14: PASS. "Movement history: new item; stuck loop: no" (L47); revisions change in content.
R-S3: PASS. One worker fork, CPU.
WORDING (non-blocking, for the RUN-line note or the next revision):
- W-A1: state at L28 that 0.1 and 0.5 of gap_low define "rules out" and "rules in" (the share of the gap the bias can account for); they are the question's convention, not derived constants, and the outcome is conditional on them.
- W-A2: rule 3 uses 2 SE and rule 4 uses t₂,0.95 = 2.92 on the same SE; say why (rule 3 is the original prediction test, labelled a convention; rule 4 is one-sided at dof 2).
- W-A3: MSE is read at dof 1 (L20); label every MSE "meets/exceeds" "dof 1, preliminary".
QUOTE: bs_optimizer/active/inbox/2026-11-30_1814_active-admin_T6BIAS-corrected-readout-rev1.4.md | Only a POSITIVE bias (gain too high) can account for the fixed gain being ahead, so the bias is read signed.
QUOTE: bs_optimizer/active/inbox/2026-11-30_1814_active-admin_T6BIAS-corrected-readout-rev1.4.md | Not the jackknife-minus-b difference, which cancels by construction.
R-H00: PASS
SIGN gate=T6BIAS role=active rule=R-H00 verdict=PASS by=active_admin:am4 contract_md5=1d91e18aa9db472e640ec5395884c68d runs=d41d8cd98f00b204e9800998ecf8427e items=R-H00,R-H0p
ROW: PASS
SIGN gate=T6BIAS role=active rule=ROW verdict=PASS by=active_admin:am4 contract_md5=1d91e18aa9db472e640ec5395884c68d items=R-H0a,R-H0b,R-H0c,R-H5,R-H6,R-H8,R-H10,R-H13,R-H14,R-S3
CONSOLIDATED: PENDING (theory tm5 on S5, closed cm on S4, knowledge km3 on gap_low; no earlier signature carries: every change touches theory, closed or knowledge)
AUTHOR: active_admin:am4-proposer (fork) — restates L101 in the proposer-id form of L5 (am3-proposer), so the proposer fork and the non-writer row fork above stay distinct ids; same proposer fork, no content change

## Rev 1.5 (proposer fork, am4-proposer, 2026-11-30 18:24)
RULES_AT: 7d8eaea HEAD: fbd5bfb FRAME_DIFF: none
CONTRACT: bs_optimizer/active/inbox/2026-11-30_1824_active-admin_T6BIAS-corrected-readout-rev1.5.md md5 21c51025a6e99698e7f486db1f213bb8
AUTHOR: active_admin:am4-proposer (fork)
Proposer checks: R-H0p on rules 1–4 (signed reading; estimator bias against its own Thm 3(i) target, not the theory gain; MSE not the reader; cut-offs labelled conventions with the carried share independent of them); Needed? block re-checked against theory/ (MEMORY_GAIN Thm 3), knowledge (RUNS, OHCE fact 9f4f9109), closed (none).

## Rev 1.5 active row (am4 non-writer fork, 2026-11-30)
RULES_AT: 7d8eaea HEAD: b3d866d FRAME_DIFF: none
CHANGES check (1.4→1.5 diff read in full): items 1–3 STRUCTURAL as listed; the remaining diff hunks (Gap line K-W7, Reader "positive = fixed better", rule-4 one-/two-sided sentence W-A2, drift W12, Lookups/R-H0b citations K-W8) are WORDING and are covered by item 4. No unlisted change. One unlisted new input: the floor 0.003 and the clip S-weight ≤ 0.7% are NEW numbers from tm5's check folder (boot14_out.txt 66c73763, clipfrac_out.txt e5063d45; md5s verified on disk), not restated citations.
QUOTE: bs_optimizer/active/inbox/2026-11-30_1824_active-admin_T6BIAS-corrected-readout-rev1.5.md | What OHCE carries does not depend on them: in every outcome the readout prints the signed share m/gap_low with its t₂·SE interval, and OHCE carries that share; the cut-offs only label it.
QUOTE: bs_optimizer/active/inbox/2026-11-30_1824_active-admin_T6BIAS-corrected-readout-rev1.5.md | **Outcome B** (estimator ruled in): OHCE's early account carries the measured bias, and the gain estimator's early phase is a design item before any D4/BESTGAIN reading.
R-H0p: PASS. Rules 1–4 read the estimator's bias against its own target (L18 "Thm 3(i)'s target for the gain the run used"), not against the theory's χ; the bias is read signed (L9); per-step cause (estimator) is tested before the target (CHARTER L426); MSE is labelled "dof 1, weak and preliminary" (L28) and is not the reader; no theory object is a design option, no ranking, no §8 claim.
R-H00: PASS. Reader OHCE k=100 (L9); outcome A vs B changes whether the estimator's early phase precedes D4/BESTGAIN readings (L11–L12); precision 0.003 = bootstrap accuracy (L15, L28); effort small (CPU minutes).
R-H0a–c / Needed?: PASS. L32–L34 present and consistent (Thm 3(i) exact; bias proper not in any fact or RUNS row; OHCE a different object).
R-H5: PASS. L47 "Tried before: tm5's decomp.py (a36159ff), T6BIAS12_check/ … T6BIAS13_check, T6BIAS14_check."
R-H6: FAIL (STRUCTURAL, cm's R-H6(c) flag confirmed). L14 says "the cut-offs only label it", but L12 attaches an action to outcome B: "the gain estimator's early phase is a design item before any D4/BESTGAIN reading", and B is entered only when m − 2.92·SE > 0.11 = 0.5·gap_low (L29), a proposer convention (L14 "the fractions are the proposer's convention"). So the task's decision (whether estimator work precedes D4/BESTGAIN) depends on an underived constant's value: R-H6(c). The A/between boundary (0.022) carries no differing action (L11 vs L13: BESTGAIN proceeds in both), so it is a label only and passes. Minimal fix (either): (a) tie B's action to a cut-off-free rule, e.g. the estimator design item is opened whenever the one-sided interval of the signed share excludes 0 from above (positive bias resolved), with the share carried in all outcomes, and keep 0.022/0.11 as print labels only; or (b) derive the B threshold (e.g. via MEMORY_GAIN Lemma 0(ii), the bias whose per-step excess equals the share of OHCE's +0.0352 contrast it would explain) and cite the derivation.
R-H8: PASS. L40–L41 numeric predictions (tm5 round 5, proposer 80%); cost CPU minutes (L44).
R-H10: PASS. L37 "CPU only, login05, a worker fork, no rerun", thread-capped.
R-H13: N/A (no GPU run; log analysis on CPU).
R-H14: PASS. L48 "new item; stuck loop: no".
R-S3: PASS. One worker fork, one CPU computation.
WORDING (non-blocking): W-A4 L15 "Precision: the cut-offs above" should say the cut-offs are labels and name the B rule actually used after the fix.
CARRIED: 21c51025a6e99698e7f486db1f213bb8 roles=none | knowledge does NOT carry: rev 1.5 adds new numbers in knowledge's traceability area (floor 0.003 from boot14_out.txt 66c73763; clip S-weight ≤ 0.7% from clipfrac_out.txt e5063d45) that km3 has not checked (R-H12), as at the rev 1.3 precedent; closed does NOT carry: item 2 answers cm's own R-H6(c) flag and needs cm's check
R-H00: PASS
SIGN gate=T6BIAS role=active rule=R-H00 verdict=PASS by=active_admin:am4 contract_md5=21c51025a6e99698e7f486db1f213bb8 runs=d41d8cd98f00b204e9800998ecf8427e items=R-H00,R-H0p
ROW: BLOCK
SIGN gate=T6BIAS role=active rule=ROW verdict=BLOCK by=active_admin:am4 contract_md5=21c51025a6e99698e7f486db1f213bb8 items=R-H0a,R-H0b,R-H0c,R-H5,R-H6,R-H8,R-H10,R-H13,R-H14,R-S3
CONSOLIDATED: PENDING (theory tm5 delta on S6; closed cm on item 2; knowledge km3 on the boot14/clipfrac numbers; active BLOCK on R-H6(c): outcome B's action rests on the underived 0.5·gap_low)
CARRIED-NOTE (am4 row fork, after the coordinator's update): closed signed rev 1.5 directly (cm, R-H0c NOT_DONE_BEFORE, ROW PASS on 21c51025, commit 3109e62), so closed needs no carry; the CARRIED roles=none line above stands for knowledge (new boot14/clipfrac numbers, R-H12, km3 delta needed). Theory: tm5 has a rev-1.5 row in the working tree (T6BIAS_theory.md L245–262, uncommitted): ROW FAIL on S7 (rule 3's WHY-OPEN test predictably "not decidable"; add the bias_lw − m attribution test); tm5 rates R-H6 PASS where this row FAILs it on outcome B's action. A block from any admin stands (charter §7, overlap intended); both findings go to the proposer in one batch.
CONSOLIDATED: PENDING (theory tm5 FAIL S7, to commit; knowledge km3 delta on the boot14/clipfrac numbers; active BLOCK R-H6(c) on outcome B; closed PASS on 21c51025)
RULES_AT: 7d8eaea HEAD: 1fc3ef6 FRAME_DIFF: none
CONTRACT: bs_optimizer/active/inbox/2026-11-30_1829_active-admin_T6BIAS-result-from-logs.md md5 66a1b58127b1dfb4bc33942c18e08c2b
AUTHOR: active_admin:am4-proposer (fork)
CONTRACT: bs_optimizer/active/inbox/2026-11-30_1829_active-admin_T6BIAS-result-from-logs.md md5 999391c0199041be68efb84df755018e

## Active row on the result-from-logs note (am4 row fork, not the proposer; 2026-11-30)
RULES_AT: 7d8eaea HEAD: 1dfa779 FRAME_DIFF: none
Checked against sources (all match): boot14_out.txt (66c73763) L21–36: CE per seed −0.00118/−0.00264/−0.00133, mean −0.00172, SE 0.00047, m+2.92·SE −0.00036; MSE k≤52 −0.01637 SE 0.00021, k52–100 −0.00724 SE 0.00396; part A L2–19 max |true−boot| away from χ=0.05 is 0.0022. clipfrac_out.txt (e5063d45) L1–5: CE r<0.1 0.003/0.000/0.007, MSE s6 r>0.9 0.124. summary_v4.txt (8db039df) L34/L124/L214 are the [k<=100] blocks of seeds 5/6/7 (phase matched to m): bias_lw 0.01521/0.0331/0.03311; oh1v4_summary.py (e3b7abef) L174 lw = phase-long ratio, L185 bias_lw = step-mean gw − lw, L214 median over tensors. Recomputed: bias_lw − m = 0.0164/0.0357/0.0344, mean 0.0288, SE 0.0062; one-sided +0.0107, two-sided +0.0020 (0.0022 with unrounded SE; same reading). Rule 3: |m|+4.30·SE 0.00374, |m|−4.30·SE < 0 → not decidable. MSE k≤52 |m|−12.71·SE 0.0137 → exceeds. Share −0.78% (−1.4% to −0.2%). OHCE_RESULT.md (338296cc) L4 +0.0352 SE 0.0097, L8 d_g 0.221. Cited SCORED lines exist: OH1v4_theory.md L260 (oh1v4_T6_bias), OH1v4MSE_theory.md L215 (oh1v4mse_T6_bias).
R-H0p: PASS. (a) No estimator taken for a theory quantity: the bootstrap bias is labelled the estimator's own bias against the same-window reference (L10, L14 with its limits at small χ); bias_lw labelled a statistic against a phase-long target (L19). (b) The S7 comparator is labelled a stand-in: L19 "the comparison is between those two statistics, not matched per tensor". (c) One- vs two-sided: L18 states both readings and defers the call ("auditors to rule"); the CE result that matters for the decision (OHCE outcome A, L11) does not depend on it. No R, cap, ranking, multi-step or final-loss claim; per-step cause (target) routed first (L23, CHARTER L426).
R-H00: PASS. Decision (L3) is OHCE's early account. Outcome A is decided with margin (m+2.92·SE = −0.00036 against any positive threshold; the sign is negative at 3/3 seeds), so no full run can move OHCE's reading; rule 3's CE SE is across seeds and does not shrink with resamples (L7). Ending the task from saved data is right (CHARTER L396). Routing (L22–L23): MSE has a MISS-ROUTED no-task line with a reason; OHCE's early result is routed to the target (BESTGAIN, D4), consistent with OHCE_theory.md L210–211 WHY-OPEN lines.
W-A5 (WORDING, condition on consolidation): L22 closes the CE why on the one-sided reading only. If the theory row rules two-sided, the CE why (bias_lw's miss) is left open with no WHY-OPEN/TEST or MISS-ROUTED line (CHARTER L427). Add the fallback line before consolidation, e.g. "if two-sided: MISS-ROUTED: t6bias_ce_comparator | no task: only a fourth CE seed changes it; no design reads bias_lw (the T6 check's statistic, not the gain)". Consolidation waits for that line or tm5's one-sided ruling.
R-H6: PASS. L11: "The cut-offs 0.022/0.11 are print labels only; no action depends on them"; the only action (estimator work) opens on "m − 2.92·SE > 0", a sign test at the 3-seed convention, not an underived constant. The 0.003 floor (L14) is sourced (boot14 part A, 0.0022 rounded up) and gates no action (rule 3's outcomes only route). Active R-H6(c) on rev 1.5 is resolved.
R-H0a–c / Needed?: N/A as a block (a result note, not a contract: CHARTER §9 "any other change (a result section…)" gets a delta audit); rev 1.5's Needed? block stands; no new measurement is made (R-H0b: uses boot14, clipfrac, summary_v4, OHCE_RESULT only).
R-H5: PASS. L6 "tm5's boot14 part B already computes rev 1.5's readout on every saved log": nothing re-run.
R-H8: PASS. Predictions were written before this note (tm5 round 6 on 21c51025: CE rule 3 not decidable 80%, comparator 85%, A 95%, MSE k≤52 exceeds 70%, k52–100 not decidable 85%); the note is a computation from saved data, no run. SCORED lines for these readings are the theory row's job.
R-H10: PASS (no GPU; arithmetic on saved outputs). R-H13: N/A (no run). R-H14: PASS (task ends in active; nothing moved to closed or on hold; MISS-ROUTED is a routing line, not a move). R-S3: PASS (one fork, no run).
QUOTE: bs_optimizer/active/inbox/2026-11-30_1829_active-admin_T6BIAS-result-from-logs.md | Neither changes OHCE's or any design's choice. So the task ends here (stop condition met from saved data).
R-H00: PASS
SIGN gate=T6BIAS role=active rule=R-H00 verdict=PASS by=active_admin:am4 contract_md5=999391c0199041be68efb84df755018e runs=d41d8cd98f00b204e9800998ecf8427e items=R-H00,R-H0p
ROW: PASS
SIGN gate=T6BIAS role=active rule=ROW verdict=PASS by=active_admin:am4 contract_md5=999391c0199041be68efb84df755018e items=R-H0a,R-H0b,R-H0c,R-H5,R-H6,R-H8,R-H10,R-H13,R-H14,R-S3
CONSOLIDATED: PENDING (theory tm5 delta on 999391c0: S7 one- vs two-sided call, R-H6(c) action rule, floor provenance; knowledge km3 on the numbers, K-W9, K-W10; closed cm on ending the task and the MISS-ROUTED line; W-A5 fallback routing line or tm5's one-sided ruling)

## T6BIAS result-from-logs rev 1.1 (am4-proposer fork, 2026-11-30 18:36)
RULES_AT: 7d8eaea HEAD: 188ba98 FRAME_DIFF: none
CONTRACT: bs_optimizer/active/inbox/2026-11-30_1836_active-admin_T6BIAS-result-from-logs-rev1.1.md md5 25392a3dba73138fbf25c353edae4827
AUTHOR: active_admin:am4-proposer (fork)
DECISION: whether the estimator's own early bias can account for OHCE's early result (fixed gain ahead at k = 100, +0.0352, SE 0.0097, positive = fixed better; OHCE_RESULT.md 338296cc L4).
Proposer note: answers cm S1 by fix (b) (tm5 round-7 Ruling 1 cited, S7 sidedness fixed at 060d416 before the readout); DECISION line restated so the gate's last DECISION is the note's own text (cm FORMAT, gate_check L766–768). Re-check: closed (S1), theory (confirm the citation of its Ruling 1/2 and the WHY-OPEN line); knowledge and active carry unless their areas are judged touched (numbers unchanged except the derived ≈0.0003 and 2.3–5.6×, both km3's own).
RULES_AT: 7d8eaea HEAD: 08b8c0a FRAME_DIFF: none
CONTRACT: bs_optimizer/active/inbox/2026-11-30_1838_active-admin_T6BIAS-result-from-logs-rev1.2.md md5 c5e83e08563a4faac8b562f826b4a185
AUTHOR: active_admin:am4-proposer (fork)
PROPOSER-NOTE: rev 1.2 deletes rev 1.1 L18/L19 sentences that misstated the sidedness record (cm S1); CE provisionally the comparator, MISS-ROUTED no task; W18 boot14 on-disk md5. DECISION line in the note is verbatim L193 (unchanged).

## am4 active row and consolidation on the result note rev 1.2 (c5e83e08), 2026-11-30 (fork)
RULES_AT: 7d8eaea HEAD: eb19b34 FRAME_DIFF: none
Active delta on rev 1.2 (am4; I did not write it; the proposer fork did).
R-H0p PASS: L19 "So CE reads **provisionally the comparator**: positive at 3/3 seeds and above the floor one-sided, not decided two-sided." No estimator is taken for a theory quantity (L20 labels the comparator a stand-in, median over tensors vs S-weighted mean). The one-sided level is recorded as chosen after the two-sided readout (L18), and nothing beyond "provisionally" is claimed from it. The cut-offs are print labels; the only action rule is the sign test on a resolved positive bias (L11). No §8 claim; per-step cause (estimator vs comparator) only.
R-H00 PASS: L7 "Neither changes OHCE's or any design's choice." OHCE's reading is A with margin (m + 2.92·SE = −0.00036). The open CE why goes to MISS-ROUTED with a reason and a revive trigger (L23). The MSE why goes to WHY-OPEN + TEST (L24, CHARTER L427). Ending the task is right.
Rest of row PASS: R-H0a–c (theory and closed rows on c5e83e08, knowledge on rev 1); R-H5 (no repeat: boot14 part B is cited, not rerun); R-H6 (no action on an underived constant); R-H8 (no new prediction; numbers from cited lines); R-H10 and R-H13 N/A (no run); R-H14 (no move); R-S3 (no agents or runs added).
Number check on the 999391c0→c5e83e08 diff:
- km3's own corrections: 2.3–5.6, 0.18–0.44, 0.0003 = 0.007 × 0.047, −0.0001.
- cm's margins: +0.0108/+0.0022 = 0.0289 − {2.92, 4.30}·0.0062. The others are arithmetic on the matched values.
- tm5's matched-averaging values L20: +0.0292 SE 0.0068 and +0.0310 SE 0.0066, from match_out.txt 7bd98f9d (match.py 65dcd5df). I read them on disk: matched S-wtd mean +0.02922 SE 0.00683; matched median +0.03101 SE 0.00662; margins +0.00928/−0.00017 and +0.01168/+0.00252. They match to rounding (L19's "+0.0026" is 0.0310 − 4.30·0.0066 from the rounded inputs; on unrounded inputs it is +0.0025. Wording only).
- These matched values first entered at rev 1.1 and were never checked by knowledge (km3 PASS is on rev 1, 999391c0). They are knowledge-area numbers (R-H12). So knowledge's signature does NOT carry; no CARRIED line is written. km3 needs a delta on L20's match_out.txt values (7bd98f9d), and on whether L23/L24 routing changes any fact.
W-A6 (wording): L19 "+0.0026" → "+0.0025 (unrounded)", or say the margins use rounded inputs.
W-A7 (wording, cm W19): mark L34's rev 1 → 1.1 entry "fixed in advance" as superseded by rev 1.2 item 1.
QUOTE: bs_optimizer/active/inbox/2026-11-30_1838_active-admin_T6BIAS-result-from-logs-rev1.2.md | So CE reads **provisionally the comparator**: positive at 3/3 seeds and above the floor one-sided, not decided two-sided.
R-H00: PASS
SIGN gate=T6BIAS role=active rule=R-H00 verdict=PASS by=active_admin:am4 contract_md5=c5e83e08563a4faac8b562f826b4a185 runs=d41d8cd98f00b204e9800998ecf8427e items=R-H00,R-H0p
ROW: PASS
SIGN gate=T6BIAS role=active rule=ROW verdict=PASS by=active_admin:am4 contract_md5=c5e83e08563a4faac8b562f826b4a185 items=R-H0a,R-H0b,R-H0c,R-H5,R-H6,R-H8,R-H10,R-H13,R-H14,R-S3
cm W20, routing at column 0 under the SCORED label it routes (OH1v4_theory.md L260, SCORED: oh1v4_T6_bias):
MISS-ROUTED: oh1v4_T6_bias | no task: CE why (why bias_lw missed) is provisionally the comparator (one-sided margin +0.0108, two-sided +0.0022 vs 0.003; result note rev 1.2 c5e83e08 L19–23); no saved data decides it two-sided (SE across 3 seeds, dof 2); deciding needs new CE seeds (GPU); no next decision reads bias_lw (OHCE's early result routed to BESTGAIN, D4) | revive: a design or readout that relies on bias_lw, or new CE seeds of OH1 v4
CONSOLIDATED: PENDING (knowledge km3 delta on c5e83e08: L20 matched-averaging values from match_out.txt 7bd98f9d, R-H12; theory tm5 PASS 629f9bc and closed cm PASS da0d052 are on c5e83e08; active PASS above)
CARRY-TO-RUN-NOTE (open wording; no runs; task ends at consolidation): cm W19 (= W-A7), W-A6.

## Consolidation, result note rev 1.2 (active_admin:am4 fork, 2026-11-30)
RULES_AT: 7d8eaea HEAD: 2383f80 FRAME_DIFF: read
Rows on c5e83e08563a4faac8b562f826b4a185 (CONTRACT L196), all signed directly on it, no carry: theory tm5 ROW PASS (T6BIAS_theory.md L306, 629f9bc); closed cm ROW PASS (T6BIAS_closed.md L446, da0d052); knowledge km3 ROW PASS (T6BIAS_knowledge.md L256, 37ecd2e); active am4 R-H00 and ROW PASS (L215, L217, 69f4c73).
CONSOLIDATED: ALL_FOUR_PASS
SIGN gate=T6BIAS role=active rule=CONSOLIDATED verdict=ALL_FOUR_PASS by=active_admin:am4 contract_md5=c5e83e08563a4faac8b562f826b4a185 items=R-H00
TASK END: T6BIAS | result from saved logs; no runs; routing lines in place (OH1v4 oh1v4_T6_bias MISS-ROUTED; MSE → T6BIASMSE)
CARRY-TO-RUN-NOTE: W-A6 (two-sided margin +0.0025 from unrounded inputs, not +0.0026); W-A7 = cm W19 (mark the rev 1→1.1 "fixed in advance" CHANGES entry superseded); km3 K-W15 (give match_out.txt's path at L20), K-W16 ("moves d by < 0.002" is +0.0021 for the matched median).
