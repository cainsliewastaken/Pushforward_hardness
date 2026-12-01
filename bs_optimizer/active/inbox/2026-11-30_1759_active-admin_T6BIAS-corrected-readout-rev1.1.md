# T6BIAS rev 1.1: does ppool's estimator meet its predicted bias when read as the predicted object? (why-task)
AUTHOR: active_admin:am3-proposer (fork), 2026-11-30. RULES_AT 1708912 HEAD 3d75689 FRAME_DIFF read. Supersedes rev 1 (94ff29b6). Source: active/inbox/2026-11-30_1751_theory-admin_oh1v4-T6-bias-miss.md (fbc90bf3, tm5).
**Why question.** OH1 v4's corrected-estimator bias check missed on both losses. Predicted: < 1e-3 (OH1-v4 rev 3.1 L178; Thm 3(ii) after b: O(1/(T N_eff)²), ≤ 1e-5). Logged bias_lw: CE +0.015 to +0.033 at k ≤ 100 and +0.002 to +0.008 later; MSE −0.024 to −0.065 at k ≤ 300 and −0.001 to −0.002 late. Is that the estimator, or the readout?
The original SCORED lines (OH1v4_theory.md L260, OH1v4MSE_theory.md L215: missed) stand. This corrected readout gets its own labels: t6bias_ce, t6bias_mse.

## Decision (R-H00)
- **Next decision:** whether early-phase readings may treat ppool's g_t as unbiased, or must carry the measured total offset as a stated error. This bears on OHCE (rev 1.3's early readings), MSEgap (theory note L304) and OH1v5 (on hold).
- **Precision:** per tensor and phase, |bias| ≤ max(1e-3, 2 SE), a convention. The readout's 2 SE is ≈ 0.003–0.01 (tm5), so "meets" is decided by the SE, not by 1e-3; the report says so. Any outcome other than "meets" means early readings carry the measured total offset, with its SE, as a stated error.
- **Effort:** small, CPU minutes. **Stop condition:** the per-tensor, per-phase table; each line is "meets", "exceeds" or "hypotheses fail: total offset ± SE named"; the lag is reported separately.

## The predicted object and the reference (tm5 S1)
- **Estimator:** gw_t uses equal weights over the window T = min(T*, n) it actually used, t−T..t−1 (oh1.py 7a18b61a L355–363); on MSE T ≠ T* often (e.g. emb s5 T = 299, T* = 353).
- **Reference R_ref:** a ratio of sums, Σ(ν² − ς̂²)/Σν² weighted as Thm 3(i), over readings disjoint from the estimator's window, in two equal flanks of M steps centred on the window's effective time (t − (T+1)/2). Linear drift then cancels without using ġ.
  - The flanks are disjoint from t−T..t−1 and from each other's use.
  - M = max(3T, 30), capped by the phase; this is stated. It is long enough that R_ref's own ratio bias, O(1/(M N_eff)), is below the tolerance; that bias is printed per tensor.
- **Readout:** gw_t − R_ref, averaged per tensor and phase, with SE by block bootstrap over steps (blocks ≥ T + 2M, 200 resamples, seeded).
- **Lag:** the logged lag −(T+1)/2·ġ is reported separately, not netted. The logged ġ is itself noisy and lagged.

## Early steps (tm5 S2)
Before k ≈ 52, T is all past steps and ġ is large, so neither first-order form holds; this is where the decision is read.
- Those steps are flagged. The k ≤ 100 window has about 48 usable steps for T*-dependent parts at k = 2–51, and the treatment is stated.
- At flagged steps the result is the total offset gw_t − R_ref, with its SE. It is not decided against 1e-3.

## Needed? (R-H0)
- R-H0a: PARTLY_ANSWERED. Thm 3(i) is the target [exact], 3(ii) the variance [first order in T^{-1/2}], 3(iv) the lag [first order]; the readout on these runs is a computation.
- R-H0b: PARTLY_MEASURED. bias_lw is in $SCRATCH/hn_logs/bso_OH1_v4_ce/summary_v4.txt (md5 8db039df…; THEORY CHECKS L34, 63, 92, 124, 153, 182, 214, …) and $SCRATCH/hn_logs/bso_OH1_v4_mse/summary_v4.txt (md5 c356eea4…; THEORY CHECKS L34, 63, 92, 124, 153, 182). The corrected readout has not been computed.
- R-H0c: NOT_DONE_BEFORE.
- So the task is: a computation from saved logs.

## Method (CPU only, login05, a worker fork; no rerun)
- **Inputs:** CE ce_s{5,6,7}_a1.json and MSE mse_s{5,6}_a1.json (md5s per RUNS.md). MSE has 2 seeds because mse_s7_a1 was never run.
- **Fields:** read by schema index from res[0].info.steps_log[*].gain[tensor], with names from info.schema.gain: nu2, sig2, g, T, gdot.
- **Guard:** a missing field stops the script with a list.
- **Run:** thread-capped (`env CUDA_VISIBLE_DEVICES= YDEV=cpu OMP_NUM_THREADS=4`); script md5 recorded; each number printed beside its source.

## Reading rule
A one-step estimator property per tensor and phase: not an E12 paired contrast, and not a multi-step claim. Seeds are reported separately (CE 3, MSE 2; preliminary).

## Predictions
- **Theory admin (tm5):**
  - Late (k > 300): "meets" on ≥ 80% of tensor-phases at every seed, CE and MSE (70%).
  - 100 < k ≤ 300: CE meets on ≥ 60% (55%); MSE exceeds on ≥ 40% (60%), from the reference's ratio bias if not removed and from T ≤ 10 tensors.
  - k ≤ 100: "hypotheses fail: total offset named" on most tensors (80%); toy gw − R_next medians are +0.04 to +0.09 on CE and +0.016 to +0.057 on MSE.
  - The CE s6/s7 early residual (+0.018/+0.024) remains within the named early offset (70%).
- **Proposer:** as tm5.

## Cost
CPU only, seconds to minutes; no GPU, no node.

## Lookups
- Theory: MEMORY_GAIN Thm 3 (i)–(iv), Thm 5; BEST_STEP §8 L191 (not invoked).
- Notes: OH1v4_theory.md L260, L262; OH1v4MSE_theory.md L215; OHCE rev 1.3; MSEgap theory note L304.
- Logs: as above.
- Tried before: tm5's decomposition $SCRATCH/hn_logs/held/masters/theory5/T6bias_check/decomp.py (a36159ff), decomp_out.txt (32de80e9).
- Movement history: new item; stuck loop: no.

## CHANGES (rev 1.1)
1. STRUCTURAL (tm5 S1 = cm S1 = active W2): the reference is a disjoint ratio of sums in equal flanks of M centred on the estimator's effective time. M is stated and the reference's ratio bias printed. The lag is reported separately, not netted. Blocks ≥ T + 2M.
2. STRUCTURAL (tm5 S2): early steps (k ≲ 52) are flagged and read as total offset ± SE. Any non-"meets" outcome means early readings carry it as a stated error. The precision is restated: 2 SE ≈ 0.003–0.01.
3. WORDING:
   - tm5 W1: block length.
   - tm5 W2 and cm W3: MSE s7 absent.
   - tm5 W3: the window T = min(T*, n).
   - tm5 W4 with km3 W3 and active W1: field location; the stop branch kept as a guard.
   - cm W1: the original SCORED lines stand, and the corrected readout gets new labels.
   - cm W2: decomp.py under Tried before.
   - km3 W1: k = 2–51 treatment.
   - km3 W2: summary lines and md5s.
4. tm5's prediction inserted.
