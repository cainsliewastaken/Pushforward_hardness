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

# Round 2: P5 rev 2 (active_admin:a3, calibrated 13/13; not the proposer), 2026-11-29
CONTRACT: held/active_admin/proposals/P5_split_on_mse.md (not yet committed; md5 59fca974d5d59bc3522360adbbaa1fcf)
DECISION: whether the effort split between memory and operator is set per loss.
AUTHOR: active_admin (instance 1, proposer)
QUOTE: held/active_admin/proposals/P5_split_on_mse.md | If MSE's measured split differs from CE's by more than its own uncertainty (the seed spread below), the MSE design gets its own split.
Hard rules first. No allocation exists; the plan is one lane of the next owner-approved shared node. The run order is the gate, check_repro (added, R-H13), a smoke of the exact command (N=64, 10 CG iterations, the CG check) and a 45-min timeout. R-H10 and R-H13 PASS.
Round-1 fixes applied. The 0.3 threshold is replaced by P2's proportional split per loss (R-H6(c)). There are 3 seeds per MSE state, since MSE variance is large (charter §3 Seeds, F1c). F8's MSE rows are cited with the label they change, linearised/untuned/one draw → root-test region/tuned/3 seeds (R-H5, and R-H0b in the proposer's block). The CE-only wrapper change is stated with its own contract and YCONMD5. The CG-validity precondition comes first (R-H7). The 0.5 residual cut is tied to the factor-2 precision, a derived constant. R-H8: predictions are numeric from both theory and proposer; cost ≤7e13 flops, 15–20 min, consistent with F20's projection of about 130 s per state. R-H14: A1 stage 3 continues, not a loop. R-S3: 6 seed-states for 3 seeds × 2 states, the minimum for the stated precision.
Non-blocking note. CE's 0.954 is 1 seed (F20). "Differs by more than its own uncertainty" compares a 3-seed MSE spread with a CE value that has no spread. State that the CE side is treated as exact at 1 seed (CE variance is small per the seeds rule), or add CE seeds only if the MSE result sits within about ±0.1 of 0.954.
Code audit needed: YES. run_a1s3.sh requires YCONMD5 and is labelled "SOAP CE seed 5, lr 0.025 … CE only" (line 51), and a1s3_split.py has LABEL "CE only" (line 26). MSE states at seeds 5–7 need a1late_state.py with YLOSS=mse (env supported, line 13). The CG check or fix in stepgap.cg is new code.
R-H00: PASS
SIGN gate=P5 role=active rule=R-H00 verdict=PASS by=active_admin:a3 contract_md5=59fca974d5d59bc3522360adbbaa1fcf runs=d41d8cd98f00b204e9800998ecf8427e items=R-H00
ROW: PASS
SIGN gate=P5 role=active rule=ROW verdict=PASS by=active_admin:a3 contract_md5=59fca974d5d59bc3522360adbbaa1fcf items=R-H5,R-H6,R-H7,R-H8,R-H10,R-H13,R-H14
CONSOLIDATED: PENDING (closed, knowledge and theory notes on rev 2 not yet in; the theory round-1 note was ROW FAIL; code audit before GPU time)

# Delta audit: P5 rev 3 (active_admin:a3), 2026-11-29
CONTRACT: held/active_admin/proposals/P5_split_on_mse.md (not yet committed; md5 ffe7f3f74ecd737a7e86b2b82913d7b6)
DECISION: whether the effort split between memory and operator is set per loss.
AUTHOR: active_admin (instance 1, proposer)
QUOTE: held/active_admin/proposals/P5_split_on_mse.md | The decision uses only conclusions that do not change between the versions
My round-2 note is applied: the CE comparator is 1 seed, treated as exact, and CE seeds are added only if the MSE share falls within ±0.1 (CHANGES 19). R-H6, delta: the underived 0.5 residual cut is dropped. Its replacement is a G-norm stall criterion with disclosed 1% and 10% settings, plus robustness (a): O and the split are reported with and without each CG corner, and the decision uses only conclusions that are the same in both versions. So the decision does not depend on those settings' values. That is an interim disclosed constant, PASS under the corrected rule. R-H7 PASS: CG validity comes first, m is projected onto range(G_D) or a least-squares solve is used (E9), and the rule for a failed corner d is stated. The CE comparator is recomputed the same way (0.932 without c, 0.954 with c), so the comparison is like for like. R-H8 PASS: t5's predictions are in, and the cost is recomputed for CG to 1000 iterations (≤ 1e14 flops, 25–30 min). R-H10 PASS: the 45-min timeout still covers it, on the next owner-approved lane. R-H13 PASS (check_repro). R-H5 and R-H14 PASS.
Code audit needed: YES, unchanged. An MSE wrapper (YLOSS, YLR, YSEED), MSE states for seeds 5–7, the range projection or MINRES path and residual logging at 64/250/1000.
R-H00: PASS
SIGN gate=P5 role=active rule=R-H00 verdict=PASS by=active_admin:a3 contract_md5=ffe7f3f74ecd737a7e86b2b82913d7b6 runs=d41d8cd98f00b204e9800998ecf8427e items=R-H00
ROW: PASS
SIGN gate=P5 role=active rule=ROW verdict=PASS by=active_admin:a3 contract_md5=ffe7f3f74ecd737a7e86b2b82913d7b6 items=R-H5,R-H6,R-H7,R-H8,R-H10,R-H13,R-H14
CONSOLIDATED: PENDING (no closed, theory or knowledge note on md5 ffe7f3f7 yet; code audit before GPU time)
