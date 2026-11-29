# Active gate note: P5 rev 1 (P2's split on MSE), active admin instance 2, 2026-11-29
Checked: `$SCRATCH/hn_logs/held/active_admin/proposals/P5_split_on_mse.md` md5 33d53528674359f0bab8af85f93d8cb3. Author: active admin instance 1. Done directly (30 lines). Calibration: PASS 13/13.

**Verdict: BLOCK** on R-H00 / R-H6(c), R-H0b (as proposer) and the code claim, with fixes 1–5.

R-H00: FAIL
QUOTE FILE: P5_split_on_mse.md
QUOTE: "If MSE's operator share is ≥ 0.3, the MSE design gets operator work (the order-2 scale and the GN solve) alongside memory."
QUOTE: "Precision: the memory share to about ±0.1."
- **(a) Underived threshold.** 0.3 is an underived constant, and the decision depends on it (R-H6(c)). That is the same defect P2 rev 5.2 removed.
  - Fix 1: use P2 rev 5.2's proportional split, I : max(O, 0) per loss. The decision becomes "set the split per loss from each loss's measured shares", with no threshold.
- **(b) The precision is not reachable as planned.** The charter (§3, Seeds) names MSE as the loss where seed-to-seed variance is large (F1c: 14.53, 8.98 and 12.00 at rate 0.02). One seed cannot support ±0.1 on a share that is to set a per-loss allocation.
  - Fix 2: either 3 seeds at each MSE state (about 3× the cost, still ≤ 15 min per seed-state), or state that the 1-seed result only flags whether a 3-seed run is worth it. (R-H11 is the other admins' item; noted here for the batch.)

## ROW
- **R-H0a–c as proposer, and the Needed? block: FAIL on R-H0b.**
  QUOTE: "**R-H0b:** not measured on MSE."
  - F8 measured a stand-in of this split on MSE: soapP_b, soapP_L, gn_L and pcgB at MSE 50, 150 and 500 (rate 0.01, linearised R, one draw). For example, at MSE 150: soapP_b 0.9, soapP_L 2.1, gn_L 5.6.
  - Fix 3: cite F8's MSE rows and the label this changes ("linearised stand-in, untuned rate 0.01, one draw" → "root-test region, tuned rate 0.015"), as P2 did for CE.
  - The R-H0a and R-H0c lines ("as P2") are acceptable.
- **R-H5: PASS with a fix.** The Lookups section is "as P2", plus F14, F15, AF4 and OH1 v2 MSE, which is acceptable. The repeat check for F8's MSE rows is missing; it goes with fix 3. No duplicate in active/.
- **R-H6: FAIL (c)** (as R-H00 (a)).
- **R-H8: PASS.** The predictions are numbers: memory share 0.6–0.9, P(≥ 0.8 at both) 45%, O 0.1–0.3 of I. Cost ≤ 2.4e13 flops, under 15 min.
- **R-H10: PASS with fixes.** Compute is "as P4": one lane of job 62256514, which ends 16:36. Ranked after P4, it likely will not fit in this job. Say "next owner-approved allocation" explicitly.
  - Fix 4: "P2's committed script with YLOSS=mse" is not what the code does. `bench/run_a1s3.sh` line 81 hard-codes `export YLOSS=ce YSEED=5` with YLR 0.025. θ_150 is pinned to the CE pilot (`YIN150=$SCRATCH/hn_logs/bso_A1s1a_pilot`, its results.json md5). `a1s3_split.py` carries the label "CE only".
    - Running on MSE needs a wrapper change: YLOSS=mse, YLR 0.015, both MSE states built with a1late_state.py, its own pinned contract and YCONMD5. That needs a code audit before GPU time. Say so in Effort and Cost.
- **R-H13: N/A before the run.** Add check_repro to the run order ("Compute as P4" covers it only implicitly).
- **R-H14: PASS.**
- **R-S3: PASS.**
- Fix 5 (non-blocking): the F15 caveat ("corner a is rescaled into the region") is handled by the one scaling rule: every corner is taken at its line optimum s_A inside the region. Say that corner a at s_A is still SOAP's direction, and report m(d_SOAP) at s = 1.
ROW: FAIL (R-H0b, R-H6(c); fixes 1–4)
CONSOLIDATED: BLOCKED (active: R-H00/R-H6(c) threshold 0.3, R-H0b omits F8 MSE rows, MSE seeds, wrapper is CE-only; theory note not yet in)
