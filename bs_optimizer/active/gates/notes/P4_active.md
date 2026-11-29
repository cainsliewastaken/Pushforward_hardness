# Active gate note: P4 rev 1 (information recovered by a perfect K-step memory, CE θ_150/θ_500), active admin instance 2, 2026-11-29
Checked: `$SCRATCH/hn_logs/held/active_admin/proposals/P4_memory_horizon.md` md5 55aa58275b06c3195ef69fa589c69c4f. Author: active admin instance 1. Done directly (57 lines, context held). Calibration: PASS 13/13.

**Verdict: BLOCK** on R-H00 / R-H6(c), with fixes 1–2 required. Fixes 3–5 are also required before GPU time.

R-H00: FAIL
QUOTE FILE: P4_memory_horizon.md
QUOTE: "If K ≤ 4 past batches recover most of the information effect, a short memory with cheap transport is enough"
QUOTE: "The horizon is the smallest K with R(K) ≥ ½."
QUOTE: "it is a descriptive break-point for naming the horizon; the design reads the whole curve R(K), and no decision depends on the ½"
- **(a) The decision rests on undefined or underived cut-offs.** The three branches ("most", "tens", "recovers little") pick the kind of memory design. They are not defined, and the one number given (½) is said to be descriptive while it defines "the horizon" the branches use. So the decision depends on an underived value: the corrected R-H6(c) ("the task's decision depends on its value and it is not derived").
  - Fix 1: state the decision without a threshold, as P2 rev 5.2 did. For example, the memory design chooses K by the per-flop trade-off: the measured gain R(K)·(b − a) against the cost of K transported readings (flops per step, counted as in F1c). Or derive the cut-offs. Then "few / tens / none" is a label only.
- **(b) The precision is asserted, not shown to be reachable.** "R(K) to about ±0.1" comes from one seed and one window of K batches per state. R(1) is a single 32-sequence batch, so its draw-to-draw spread can be comparable to the effect.
  - Fix 2: for K < 32, also compute R(K) on every disjoint K-window inside the last 32 batches (no new data; ≤ 63 extra backward passes), and report the spread. If the spread exceeds 0.1, say the decision is limited to the K where it does not.

## ROW
- **R-H0a–c as proposer, and the Needed? block: present, one claim wrong.**
  QUOTE: "With fixed targets, each past batch's gradient re-evaluated at θ_t is an unbiased reading of the full-data gradient at θ_t (BEST_STEP Theorem 11: uniform batches, unbiased)."
  - θ_k was fitted to exactly these batches, so their gradients at θ_k are not independent of θ_k. Theorem 11's unbiasedness is for a batch drawn independently of the point. The seen-batch gradient is biased toward zero along the directions SOAP has already fitted.
  - This is part of what a real memory gives, so the object I_K stays right. But "unbiased" and the "variance ς²/K under independence" behind the predictions are not.
  - Fix 3: state the dependence and label I_K "re-evaluated seen-batch gradients (not independent of θ_k; Theorem 11's hypothesis does not hold)". The theory admin restates the prediction reasoning.
- **R-H5: PASS.** The Lookups section is present. F8's note ("not what memory gives") is quoted correctly. No duplicate in active/; OH2 and OH3 are not this object.
- **R-H6: FAIL (c)** (as R-H00 (a)). Otherwise the backing is sound: M1–M2 for the perfect-memory prior mean; the flat-prior equal weights are disclosed as a stand-in.
- **R-H8: PASS.** The predictions are numbers: R(1) ≈ 0.02, R(4) 0.15–0.35, R(8) 0.3–0.5, R(32) 0.6–0.9 at θ_150, horizon 8–16 at 65%, and similar at θ_500. Cost is under 4e12 flops and under 20 min. Checked: a 0.00188, b 0.06896 (θ_150) and a 0.00098, b 0.01709 (θ_500) are consistent with combined.json's I values.
- **R-H10: PASS with a condition.** It uses one lane of job 62256514 (owner-approved, shared with OH1-r3's diagnostics, ends 16:36), with runq.sh, check_repro, a smoke (N = 64, K ≤ 4) and a 30-min timeout. The run must start by about 16:00 to finish inside the job. Otherwise it waits for the next owner-approved allocation, as stated.
  - Fix 4: "P2's script gains one corner type" is a code change to committed `bench/a1s3_split.py`, so it needs a code audit before GPU time (charter §10). Also, run_a1s3.sh pins P2's contract rev 5.2 and its inputs; P4 needs its own pinned contract and YCONMD5. Say both.
- **R-H13: N/A before the run** (check_repro is planned).
- **R-H14: PASS.** A1 stage 3 continues; no move.
- **R-S3: PASS.**
- Fix 5 (non-blocking): the caveat that b is on the region's edge at θ_150 (grid end "hi") means R(K) normalised by b − a can saturate early. Report R(K) also against the unsaturated θ_500 normaliser, and flag every corner on the edge (as stated).
ROW: FAIL (R-H00, R-H6(c); fixes 1–4)
CONSOLIDATED: BLOCKED (active: R-H00, R-H6(c), R-H0 Needed? claim, code-audit and pinning fixes 1-4; theory note not yet in)

# Round 2: P4 rev 2 (active_admin:a3, calibrated 13/13; not the proposer), 2026-11-29
CONTRACT: held/active_admin/proposals/P4_memory_horizon.md (not yet committed; md5 47856bfc0aeb69f86d2d5456bb2c3b89)
DECISION: the memory horizon K, chosen for the memory design by the per-flop trade-off, with no threshold.
AUTHOR: active_admin (instance 1, proposer)
QUOTE: held/active_admin/proposals/P4_memory_horizon.md | The design takes K at the largest Δ(K)/cost(K) within the memory budget, read from the fitted curve below.
Hard rules first. No allocation exists; the plan is one lane of the next owner-approved shared node. The run order is the gate, check_repro, a smoke of the exact command (N=64, K≤4) and a 30-min timeout. Lanes are supported (runq.sh RUNQ_LOCK, line 10). R-H10 and R-H13 PASS.
Round-1 fixes 1–4 are applied. (1) The decision is the per-flop trade-off Δ(K)/cost(K) with no cut-off, so R-H6(c) passes. (2) Reachability: per-window R(K) spreads, with the decision limited where the spread exceeds ±20%. (3) The stand-in is named. I_K is the equal-weight mean of seen-batch gradients re-evaluated at θ_k. It is biased toward fitted directions, and "upper bound" and "unbiased" are removed (R-H1). (4) The code change is in a1s3_split.py's stage-3 path, with its own pinned contract and YCONMD5. Duplicates: none in active/. OH2 and OH3 are a different object, and P2/F20 supply the corners and are not repeated (R-H5). R-H8: predictions are numeric from both theory and proposer; cost about 8e13 flops, about 10 min. Plausible against F20 (about 1.7 s per root test, about 2 s per line): 69 × 3.7 s ≈ 4.3 min per state.
Non-blocking notes. (a) The theory admin predicts r ≫ 32 at 70%. In that regime dec(K) ≈ C·K/r on K ≤ 32, so only C/r is identified, and only the 4096 corner can separate C from r. The decision should say that it then reduces to the memory budget (Δ/cost increases with K), not to a fitted r. (b) The per-window spread at small K mixes batch age (staleness) with reading noise. Report it by window age. (c) The cost model counts the design's order-1 transport (≈K·1F per step, memory K·P). The measured I_K uses exact re-evaluation, so the per-flop reading is conditional on that cost model; this is stated.
Code audit needed: YES. a1s3_split.py has no I_K corner, window or 4096 corner. run_a1s3.sh pins P2's contract and CE seed 5 (lines 12–13 and 51), and the replay of SOAP's batches via make_pool (a1s3_split.py:107) has to be extended to return the batch indices pinned by the fact.
R-H00: PASS
SIGN gate=P4 role=active rule=R-H00 verdict=PASS by=active_admin:a3 contract_md5=47856bfc0aeb69f86d2d5456bb2c3b89 runs=d41d8cd98f00b204e9800998ecf8427e items=R-H00
ROW: PASS
SIGN gate=P4 role=active rule=ROW verdict=PASS by=active_admin:a3 contract_md5=47856bfc0aeb69f86d2d5456bb2c3b89 items=R-H5,R-H6,R-H8,R-H10,R-H13,R-H14
CONSOLIDATED: PENDING (closed, knowledge and theory notes on rev 2 not yet in; the closed and theory round-1 notes were ROW FAIL; code audit before GPU time)

# Delta audit: P4 rev 3 (active_admin:a3), 2026-11-29
CONTRACT: held/active_admin/proposals/P4_memory_horizon.md (not yet committed; md5 1480161e10711b60a3e6703a9d7376b2)
DECISION: the memory horizon K, chosen for the memory design by the per-flop trade-off, with no threshold.
AUTHOR: active_admin (instance 1, proposer)
QUOTE: held/active_admin/proposals/P4_memory_horizon.md | **Then the decision reduces to the memory budget, not to a fitted r**, and is stated so.
My round-2 notes are applied. (a) Identifiability: if r ≫ 32, only C/r is identified, and the decision reduces to the memory budget. The 4096 corner identifies r only for r ≲ 500. Checked: Δ/cost = C/(3rF) − a/(3KF) rises in K. (b) Window spreads are reported by age. (c) The cost is now that of the measured object, re-evaluation at about K × 3F with memory of K token batches (AF4 convention). Order-1 transport is a conditional reading valid only for K ≤ 3–6 (M2's radius, F10's m ≈ 0.41). This is the per-flop case done correctly: the decision divides by the cost of what was measured.
Row, delta: R-H00 PASS. Precision is restated: r to a factor of 2 only when identified, Δ(K) to ±20%. R-H6 PASS: E6 is cited as a truncation with its parameters, and E5's bias is read before any fit (seen against fresh at K = 32). R-H8 PASS: t5's predictions are in, and the cost is recomputed from counted series flops, about 8e13 total and about 10 min, consistent with the logged 1.63–1.75 s root tests. R-H10 and R-H13 PASS, unchanged: next owner-approved lane, runq gate, check_repro, smoke, 30-min timeout. R-H5 and R-H14 PASS. R-S3: no added runs beyond the corners the readout needs.
Code audit needed: YES, unchanged. There is a new I_K corner with its O4 readout, a 4096 corner, a make_pool index return and its own pinned wrapper, with TF32 off before the draws.
R-H00: PASS
SIGN gate=P4 role=active rule=R-H00 verdict=PASS by=active_admin:a3 contract_md5=1480161e10711b60a3e6703a9d7376b2 runs=d41d8cd98f00b204e9800998ecf8427e items=R-H00
ROW: PASS
SIGN gate=P4 role=active rule=ROW verdict=PASS by=active_admin:a3 contract_md5=1480161e10711b60a3e6703a9d7376b2 items=R-H5,R-H6,R-H8,R-H10,R-H13,R-H14
CONSOLIDATED: PENDING (no closed, theory or knowledge note on md5 1480161e yet; code audit before GPU time)
