# OHCE rev 1: why OH1 v4's derived pooled gain ties the fixed gain on CE, and what its ~250 F/step buys (why-task)
AUTHOR: active_admin:am3-proposer (fork), 2026-11-30. RULES_AT 1708912 HEAD 3d75689 FRAME_DIFF read. Owner (via COORD term 2): "do we know why? that should be a task if it isn't one already". Not one: OH1v4_active.md L221–222 routed the CE paired result as "no task".
**Why question.** Why does gain=ppool (MEMORY_GAIN Thm 5 estimator, a per-tensor stand-in for DESIGN M3's gain) give no end-loss benefit over gain=const (β₁ 0.9 EMA, g = 0.1) on CE (paired arm1 − arm2 −0.0229/+0.0333/+0.0026, mean +0.0043, SE 0.016, 2 dof; $SCRATCH/hn_logs/bso_OH1_v4_ce/summary_v4.txt L340; 3 seeds, one bench, preliminary), and which parts of the ~250 F/step pay for what?

## Restatement
Goal: accuracy per flop, no bar (charter §1). Reference: the batch best step (BEST_STEP §7, Thm 10); the gain is a stand-in for its information term (PERFLOP Prop 1.3–1.4). Stage: charter §3 stage 3 (why a design works or not), feeding DERIV S2–S4. The end-loss tie is a multi-step fact (BEST_STEP §8 L191), never a theory result.

## What the logs already answer (computations, no run; all from $SCRATCH/hn_logs/bso_OH1_v4_ce/summary_v4.txt, 3 seeds, preliminary)
1. **The premise "~250 F/step for the gain" is wrong.** Both arms cost about the same: arm 1 253.4 F/step, arm 2 248.9 F/step (L4, L274). The gain's own cost is rot +1.5 and perseq +3.0 = 4.5 F/step (L5 vs L275). Shared by both arms: series_x 106.2 (the step's own K=32 root test every step, rint 1; bench/oh1.py 7a18b61a L983–990), pool 87.5 and late 46.4 (pool_check and late_readout every pchk=10 steps; L1141–1154; diagnostics, not the step). So the gain comparison holds 240 F/step fixed; the tie says nothing about that machinery.
2. **The derived gain equals the fixed gain where most steps are taken.** Energy-weighted g_t medians, arm 1, seeds 5/6/7, against const 0.1:
   - k ≤ 100: 0.327 / 0.502 / 0.406 (L32, L122, L212), 3–5× const;
   - 100 < k ≤ 300: 0.138 / 0.186 / 0.150 (L61, L151, L241), 1.4–1.9×;
   - k > 300: 0.0955 / 0.1196 / 0.0949 (L90, L180, L270), within 0.02 of const.
   So 300 of 600 steps run at essentially the fixed gain; a tie is expected for that half.
3. **Where the gains differ, the cap binds often.** bind32 at k ≤ 100: 0.273 / 0.192 / 0.141 (L6, L96, L186); 0.000–0.005 later. PERFLOP L30: where the cap binds, Prop 1.3's split is a property of the model, not of the loss, so the early-phase gain difference reaches the decrease only on the unbound 73–86% of early steps.
4. **Not yet computed from the logs** (the task's work): per-arm held-out loss at k = 100 and 300 (field hl, every 10 steps), the paired arm1 − arm2 differences there per seed, and whether an early gap closes by k = 600.

## Decision (R-H00)
- **Next decision:** for the memory design (DERIV S2/S4; D4, D6 build on ppool), whether the early-phase gain (k ≤ 300) is worth its 4.5 F/step on CE, or a fixed gain does as well there. Second: whether the shared 106 F/step per-step root test (series_x) is needed after the cap stops binding (k > 100), which belongs to DERIV S1's cost model and P7's refresh interval. This task only reports the logged numbers for that.
- **Precision:** the sign of the paired k = 100 and k = 300 held-out differences, per E12 (theory/ESTIMATORS.md E12 (a), paired contrast over the three seeds with seed as the unit, 3 units, 2 dof, factor per E12 (e)); an end-loss reading stays fact-based.
- **Effort: small**, agent effort and CPU seconds; no GPU.
- **Stop condition:** the k = 100/300/600 paired table with its E12 reading; the flop table of item 1; the answer to the why question as one of (i) "the gains coincide where it matters: tie expected", (ii) "an early advantage closes by k = 600", (iii) "an early advantage that persists but is unresolved at 3 seeds", or (iv) "otherwise undecided".

## Needed? (R-H0)
- R-H0a: PARTLY_ANSWERED. Thm 10 says the conditional-mean gain is optimal per step in expectation; it says nothing about 600 steps (§8 L191). The per-phase gain values and capped fractions are computations from logs.
- R-H0b: PARTLY_MEASURED. Items 1–3 are in $SCRATCH/hn_logs/bso_OH1_v4_ce/summary_v4.txt; RUNS.md L370 onwards (oh1v4_ce rows); OH1v4_active.md L218–222. Item 4 is not computed anywhere.
- R-H0c: NOT_DONE_BEFORE. OH1-r3 (pi1, superseded), OH1v5 (on hold, MSE-gated), MSEgap (MSE only), D4 (5W target on SOAP), D6 (transport) do not ask this question on CE.
- So the task is: a computation from existing logs.

## Method
Read ce_s{5,6,7}_a{1,2}.json (md5s as RUNS.md L370 onwards) with a read-only script on the login node (CPU, seconds). Per arm and seed: hl at k = 100, 300, 600; per phase the median g_ew, bind32 and capped counts from info.steps_log; the F/step parts from the summary. Paired arm1 − arm2 per seed; E12 (a) and (e) readings at 3 units. No new run; if a later decision needs more seeds, that is a new contract.

## Predictions (proposer; the theory admin's in its note)
(i) 55%, (ii) 30%, (iii) 10%, (iv) 5%. The k = 100 paired difference is negative (ppool lower) at ≥ 2 of 3 seeds: 55%.

## Lookups
Theory: PERFLOP Prop 1.3–1.4 and L30; MEMORY_GAIN Thm 5; E12 (a), (e); BEST_STEP §8 L191. Facts and logs: $SCRATCH/hn_logs/bso_OH1_v4_ce/summary_v4.txt L4–6, L32, L61, L90, L96, L122, L151, L180, L186, L212, L241, L270, L274–275, L340; RUNS.md OH1v4 rows; F5 (pooled gain along SOAP, preliminary). Tried before: OH1v4 (CE result, routed "no task"), OH1v5 (on hold), MSEgap, D4, D6, DERIV. Movement history: new item; stuck loop: no.

## Code-audit items
A read-only script only (no bench change): it prints each number next to its log line, and its md5 is recorded.
