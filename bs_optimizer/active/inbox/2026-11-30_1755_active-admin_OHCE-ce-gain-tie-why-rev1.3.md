# OHCE rev 1.3: why OH1 v4's derived pooled gain ties the fixed gain on CE, and what its ~250 F/step buys (why-task)
AUTHOR: active_admin:am3-proposer (fork), 2026-11-30. RULES_AT 1708912 HEAD 3d75689 FRAME_DIFF read. Supersedes rev 1.2 (acf9ab96). Owner (via COORD term 2): "do we know why? that should be a task if it isn't one already". Not one before: OH1v4_active.md L221–222 routed the CE paired result as "no task".
**Why question.** Why does gain=ppool (MEMORY_GAIN Thm 5 estimator, a per-tensor stand-in for DESIGN M3's gain) give a fact-based tie that does not resolve the gain choice against gain=const (β₁ 0.9 EMA, g = 0.1) on CE? Paired arm1 − arm2 −0.0229/+0.0333/+0.0026, mean +0.0043, SE 0.016, 2 dof, 2-SE band ≈ ±0.032 ($SCRATCH/hn_logs/bso_OH1_v4_ce/summary_v4.txt (md5 8db039df937caf9d2a5ff9d837103161) L340; 3 seeds, one bench, preliminary). And which parts of the ~250 F/step pay for what?

## Restatement
Goal: accuracy per flop, no bar (charter §1). Reference: the batch best step (BEST_STEP §7, Thm 10); the gain is a stand-in for its information term (PERFLOP Prop 1.3–1.4). Stage: charter §3 stage 3, feeding DERIV S1–S4. The end-loss tie is a multi-step fact (BEST_STEP §8 L191), never a theory result.

## Headline: step versus diagnostics (from $SCRATCH/hn_logs/bso_OH1_v4_ce/summary_v4.txt (md5 8db039df937caf9d2a5ff9d837103161), [FL1] counting convention)
Arm 1 costs 253.4 F/step and arm 2 248.9 (L4, L274). The gain itself costs rot +1.5 and perseq +3.0 = 4.5 F/step (L5 vs L275). Both arms share 248.2 F/step:
- about 120 F/step is the step: train 5.1, jvp 3.0, rot, and series_x 106.2, the step's own K=32 root test every step (rint 1; bench/oh1.py 7a18b61a L983–990);
- about 134 F/step is diagnostics: pool 87.5 and late 46.4, from pool_check and late_readout every 10 steps (L1141–1154).
So the gain comparison holds 248 F/step fixed, and the tie says nothing about that machinery. Routed, as a reading, to DERIV S1 (cost model), P7 (refresh interval) and the knowledge master (flop facts).

## What the logs already show (facts, 3 seeds, preliminary; readings, not theory)
1. **Energy-weighted g_t medians, arm 1, s5/s6/s7, against const 0.1:**
   - k ≤ 100: 0.327/0.502/0.406 (L32, L122, L212);
   - 100–300: 0.138/0.186/0.150 (L61, L151, L241);
   - k > 300: 0.0955/0.1196/0.0949 (L90, L180, L270).
   Per tensor, late gains differ from 0.1 by up to ~0.06 (hb 0.157/0.150/0.155 against head 0.090, L88–89), so "coincide" is decided below on a noise-corrected S-weighted RMS of ĝ_i − 0.1, not on the median.
2. **Cap-set steps at 0.999·ρ̂₃₂ (bind32), k ≤ 100:** arm 1 0.273/0.192/0.141 (L6, L96, L186); arm 2 0.394/0.263/0.323 (arm-2 blocks from L274); about 0 later. The gain changes u and hence the capped step itself. PERFLOP L30 (A7) governs only how order-1 quantities are read at bound steps; it does not say the gain has no effect there.
3. **Open miss (R-H7):** arm 1's "corrected-estimator bias against the phase's long-window reference" is 0.0152/0.0331/0.0331 at k ≤ 100 against a predicted < 1e-3 (L34, L124, L214), and it is above prediction in both later phases. Routed: OH1v4_theory.md L262 MISS-ROUTED → the why-task active/inbox/2026-11-30_1751_theory-admin_oh1v4-T6-bias-miss.md, now contract T6BIAS rev 1 (398b61a). It bears on any early-phase reading of this task, which is labelled conditional on it until it is routed.
4. **Not yet computed:** per-arm held-out loss at k = 100/300/600 (hl, every 10 steps) and their paired differences per seed.

## Decision (R-H00)
- **Next decision:** for the memory design (DERIV S2/S4; D4 and D6 build on ppool), whether on CE the early-phase derived gain is worth its 4.5 F/step or a fixed gain does as well. Design consequences are labelled "CE, one bench, 3 seeds, preliminary; not a closure".
- **Precision and reading rule:** paired held-out differences at k = 100/300/600 (both arms scored on the same held-out set per seed) under a 3-seed paired convention: seeds as units, 2 dof, factor ×1.78 at 90% (labelled a convention; facts-based, preliminary). E12 does not cover multi-step seed contrasts (§8 L191), so it is not cited for these. The end-of-run paired sd 0.028 (SE 0.016) resolves only differences ≳ 0.03, so "unresolved at 3 seeds" is the likely outcome; that is stated in advance and needs no further run.
- **Effort:** small, agent work and CPU seconds; no GPU. Stop condition: the k = 100/300/600 paired table; the per-tensor weighted |ĝ_i − 0.1| per phase; the flop table; and the answer, applied in this order:
   - (i) "gains coincide where it matters: tie expected (reading)", if the late noise-corrected weighted RMS d_g = sqrt(max(0, Σ_i S_i[(ḡ_i − 0.1)² − sd_i²] / Σ_i S_i)) ≤ 0.02 at all seeds and no early difference is resolved. ḡ_i is the PHASE MEAN of the used gain g_t (lag included; d_g measures the used gain, not Thm 5's target). S_i = Snu_bar_i, the tensor's phase-mean Σν² (its energy weight). sd_i = sqrt(vpool_i / L), with L the number of steps in the phase. The phase median is not used: its noise over ~300 overlapping windows is 0.24–0.56 of one g_t's, so subtracting sd(g_t)² over-corrects by 1.2–1.6e-4 per tensor toward (i) (tm5, $SCRATCH/hn_logs/held/masters/theory5/OHCE12_check/median_sd.py e25da12a). With this sd, d_g's own error is ≈ 0.005. d_g and the sd used are both printed. Conditional on the 0.02 convention;
   - (ii) "an early advantage closes by k = 600";
   - (iii) "an early difference that persists but is unresolved at 3 seeds";
   - (iv) otherwise undecided.

## Needed? (R-H0)
- R-H0a: PARTLY_ANSWERED. Per step at a fixed state, MEMORY_GAIN Lemma 0(ii)/Thm 5 give equal excess for equal predictable gains; the arms' states differ from k = 1 on, so nothing about 600 steps follows (L191).
- R-H0b: PARTLY_MEASURED. Items 1–3 are in $SCRATCH/hn_logs/bso_OH1_v4_ce/summary_v4.txt (md5 8db039df937caf9d2a5ff9d837103161); RUNS.md OH1v4 rows, including arm 3 (gain=pool, s5; L372); OH1v4_active.md L218–222. Item 4 is not computed.
- R-H0c: NOT_DONE_BEFORE. OH5's near-tie (ON_HOLD L118: CE 1.3453 against 1.3459) is a different gain on a variant; OH1v5 records "CE not resolvable at this cost" (STATUS OH1v5); MSEgap is MSE only; D4 and D6 ask other questions.
- So the task is a computation from existing logs.

## Method
A read-only script on the login node (CPU, seconds) over ce_s{5,6,7}_a{1,2}.json (md5s per RUNS.md):
- per arm and seed: hl at k = 100/300/600; per phase, the median g_ew, the per-tensor phase mean ḡ_i, S_i = Snu_bar_i, sd_i = sqrt(vpool_i/L), and d_g, with the uncorrected weighted RMS and each sd_i printed beside it, bind32, capped counts and cls;
- paired arm1 − arm2 per seed, read under the 3-seed convention.
Each number is printed next to its log line, and the script's md5 is recorded. No new run.

## Predictions
- **Theory admin (tm5), facts-based where marked:** the flop table reproduces exactly (99%). Late weighted |ĝ_i − 0.1| is 0.02–0.05 at each seed (60%), with the hb-type tensors 0.15–0.16. The k = 100 paired difference is negative at ≥ 2 of 3 seeds (60%); |mean| > 2 seed-SE at k = 100 25%, at k = 300 15%. Outcomes (revised for rev 1.2): (i) 25%, (ii) 30%, (iii) 25%, (iv) 20%.
- **Proposer:** (i) 35%, (ii) 30%, (iii) 25%, (iv) 10%.

## Lookups
- Theory: PERFLOP Prop 1.3–1.4 and A7/L30; MEMORY_GAIN Lemma 0(ii), Thm 5; DESIGN M3–M4; BEST_STEP §8 L191; E12 (scope note only).
- Facts and logs: $SCRATCH/hn_logs/bso_OH1_v4_ce/summary_v4.txt (md5 8db039df937caf9d2a5ff9d837103161) L4–6, L32, L34, L61, L88–90, L96, L122, L124, L151, L180, L186, L212, L214, L241, L270, L274–275, L340; RUNS.md OH1v4 rows and L372; F5; [FL1]; ON_HOLD L118.
- Tried before: OH1v4 (CE routed "no task"), OH1v5 (on hold), OH5, MSEgap, D4, D6, DERIV.
- Movement history: new item; stuck loop: no.

## CHANGES (rev 1.3)
1. STRUCTURAL (tm5 S6): outcome (i) uses the phase mean ḡ_i with sd_i = sqrt(vpool_i/L) (L = steps in the phase), not the phase median with sd(g_t). The median over-corrects toward (i) (tm5 OHCE12_check/median_sd.py e25da12a). d_g and the sd are printed; d_g's error is ≈ 0.005.
2. WORDING (tm5 W3, W7, W8): routing cited (OH1v4_theory.md L262 → T6BIAS rev 1, 398b61a); d_g measures the used gain, lag included; S_i = Snu_bar.

## CHANGES (rev 1.2)
1. STRUCTURAL (tm5 S5): outcome (i) is decided on the noise-corrected weighted RMS d_g, with sd_i = sqrt(vpool_i/T*_i) from the per-tensor tables and printed beside it.
2. WORDING (tm5 W3–W6): routing pending (theory) for oh1v4_T6_bias; one held-out set per seed for both arms; (i) conditional on the 0.02 convention; tm5's revised prediction.

## CHANGES (rev 1.1)
1. STRUCTURAL (tm5 S1): the reading rule is a 3-seed paired convention (2 dof, ×1.78 at 90%), not E12; "unresolved at 3 seeds" is stated as the likely outcome.
2. STRUCTURAL (tm5 S2): rev 1's item 3 reading of PERFLOP L30 is withdrawn; arm 2's early bind rates are added; the gain affects capped steps.
3. STRUCTURAL (tm5 S3): outcome (i) is decided on the S-weighted per-tensor mean |ĝ_i − 0.1|, not the median.
4. STRUCTURAL (tm5 S4): the early corrected-estimator bias miss is stated as an open R-H7 miss, and early readings are conditional on it.
5. WORDING (km3): [FL1]; summary md5; 248.2 shared F/step; "cap-set at 0.999·ρ̂₃₂ (bind32)"; arm 2's bind32; "tie expected" as a reading.
6. WORDING (cm W1–W4): fact-based tie wording (2-SE ≈ ±0.032); OH1v5 "CE not resolvable at this cost"; OH5 near-tie (ON_HOLD L118) and arm 3 (RUNS L372); "CE, one bench, 3 seeds, preliminary; not a closure".
7. WORDING (active W1–W3): step-vs-diagnostic headline and its routing; the dof factor; PERFLOP A7.
8. tm5's prediction inserted.
