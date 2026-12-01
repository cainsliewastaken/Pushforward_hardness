# Test request (theory admin tm5, expert fork; 2026-12-01): over several steps from one shared start, does the per-step best gain lose to the fixed gain 0.1, and is that a per-step item or a path effect?
This is a request for the active proposer to turn into a contract, in PARALLEL with BGPRIOR (rev 2, `active/inbox/2026-12-01_1249_active-admin-am4_BGPRIOR-rev2.md`), not after it. Owner, 2026-12-01: "why can not these be run in parallel?". It is not a contract; the active side writes the contract (CHARTER L427, L434). It answers knowledge request R14's uncovered part (`active/inbox/2026-12-01_1250_knowledge-admin-km3_R-S2-requests-R14-R16.md`, R14 items 1–6). It replaces section 5 of tm5's owner answer (`$SCRATCH/hn_logs/held/admins/theory5/forks/bestgain_owner_1.answer.txt`); the corrections are listed at the end. Repo HEAD 64cbd58.

**Why question.** At one shared prior, ppool's ĝ beats g = 0.1 for one step at all five BESTGAIN states, and the per-step best gain is 0.45–1:
- J̄(ĝ) − J̄(0.1), with SE: MSE k=100 −0.658 (0.065); MSE k=300 −0.0171 (0.0020); CE k=60 −0.0079 (0.00076); CE k=100 −0.0030 (0.00066); CE k=300 −0.00013 (2.6e-5).
- Source: BESTGAIN_theory.md L387–L388. Seed 5, 8 batches, preliminary.

On the arms' own runs from the same start, the fixed gain is lower: MSE by +7.36 / +6.69 × floor at 600 steps, and CE early. Does the per-step choice that wins at each state still lose over several steps? If so, why? The causes go in the order of CHARTER L426: target, estimator, readout and code first. A path effect is considered only when all four are exhausted.

## What the logged trajectories already show (read on CPU, 2026-12-01; held-out ÷ floor, arm 1 ppool − arm 2 fixed, positive = fixed lower)
MSE (`$SCRATCH/hn_logs/bso_OH1_v4_mse/mse_s{5,6}_a{1,2}.json`, key res[0].hl; floor 1.28):

| step | seed 5 | seed 6 |
|---|---|---|
| 10 | +4.16 | −1.14 |
| 20 | +0.06 | +0.70 |
| 30 | −3.59 | +0.84 |
| 40 | −1.82 | −1.96 |
| 50 | +2.19 | +5.48 |
| 60 | +8.88 | +21.79 |
| 70 | +15.54 | +35.67 |
| 80 | +22.85 | +43.76 |
| 100 | +24.01 | +36.04 |
| 150 | +10.45 | +12.51 |
| 300 | +7.92 | +7.07 |
| 600 | +7.34 | +6.68 |

- **The MSE gap opens between steps 50 and 80.** Before step 50 it sits within ±4 at loss levels near 100 × floor. It peaks at steps 80–100 and closes to about +7 by step 300.
- After step 100 the two arms fall by similar ratios: arm 1 from 50.8 to 23.8 by step 150 (×0.47), arm 2 from 26.8 to 13.3 (×0.50).
- So a start at k=100, as in section 5, would miss the window where the gap forms.

CE (`bso_OH1_v4_ce/ce_s{5,6,7}_a{1,2}.json`):

| step | seed 5 | seed 6 | seed 7 |
|---|---|---|---|
| 10 | +0.109 | +0.049 | +0.030 |
| 50 | +0.025 | +0.040 | +0.041 |
| 100 | +0.018 | +0.052 | +0.036 |
| 600 | −0.025 | +0.033 | +0.003 |

- **The CE fixed-gain lead is present from step 10** at all 3 seeds and peaks at steps 50–100.
- The arms share θ_0, m⁻ = 0, and the pools (POOLS hashlist md5s equal in both arms' logs) on a seed-set training stream. The batch-order identity across arms is checked by the contract's REPLAY test below; it is not assumed.

## Design points shared with BGPRIOR, and how each applies when the arms' states diverge by construction
1. **Within-state reading, no cross-arm rule that θ confounds.**
   - Every per-step cause is read inside one arm's own state at that step. At readout steps (every 10 steps, below), on the arm's own θ_t and m⁻_t and on the same batch, the alternatives are scored as paired contrasts on F: g = 0.1, ĝ (where ppool state exists), g†_t, and the free-sign step.
   - The cross-arm held-out difference L_t(A) − L_t(B) is the fact-based quantity to explain (BEST_STEP §8 L191). It never decides a per-step cause, because θ differs between arms.
2. **How prior and reading are combined is the per-step item, not only the gain.**
   - Every arm uses the design's one signed scale on −G̃⁺(m⁻ + gν): O4 with the xsep numerator, then the two-sided cap sign(η̂*)·min(|η̂*|, 0.999·ρ̂₃₂) as in `design_cap` / oh1.py cap2.
   - Arm 4 is the free-sign step c_a·a + c_b·b, with a = −G̃⁺m⁻ and b = −G̃⁺ν. The coefficients are fitted on xsep, and the same two-sided cap is applied to the combined direction as a whole.
   - Order 1 (MEMORY_GAIN §11.2, exact for Φ₁): with the scale optimised, g only picks the direction in span{a, b}.
3. **Contrasts with SEs, never unsaved levels.**
   - No rule reads the sign of a level J̄(g) (readout caution, BESTGAIN_theory.md L404).
   - Within-state readings are paired contrasts on F with the E12 (b) crossed SE, using 8 batches at each readout step.
   - The cross-arm difference is paired per sequence on the same F and the F1c held-out. Its SE is the sequence component only, labelled "no batch or seed component; 1 seed".
4. **Fit or selection sets and scoring sets are independent.**
   - Step-taking reads only the batch and its xsep sequences: the scale numerator, greedy's g† selection, and the free-sign fit.
   - F (2048 sequences, seed 31021, hash-disjoint from the training stream, the xsep sets and the pools) only scores.
   - F1c's 512-sequence held-out is used only for the replay check and the logged trajectory.
5. **Divergence classes and cap labels** as BGPRIOR and BESTGAIN.
   - Cap-set steps are labelled "cap-set (at 0.999 ρ̂₃₂)", never "inside R".
   - A non-finite value from a step inside the estimate is a code fault (INVESTIGATE, stop); a step that may have left R is labelled "left R or unclassified" (E10 item 5).

## The test
- **Start:** θ_0 for both losses, the one start the arms truly share (θ, m⁻ = 0 and pools identical). Seed 5.
  - A mid-run start such as MSE k=100 is not used for the main read: by the table above the MSE gap forms between steps 50 and 80.
- **K = 100 steps, both losses.**
  - It covers the MSE window (gap opens at 50–80, peaks at 80–100) and the CE window (lead from step 10, peak at 50–100).
  - K = 50 would end on MSE just as the gap opens (+2.2 / +5.5 at step 50), so it is not enough.
  - K is not set to 600: the end gap is already measured at 2 seeds, and the question is where and why it forms.
- **Fitter:** the design's own step, the OH1 v4 arm code path (bench/oh1.py: SOAP basis with sampled-output λ̂ as G̃, transport gnd, O4 scale with the xsep numerator, two-sided cap at 0.999·ρ̂₃₂). The exact Gauss–Newton step is not used, because the question is about OH1 v4's arms. SOAP is never the fitter.
- **Arms (identical batch stream, the same F, F1c and xsep sets):**
  - **A1 fixed g = 0.1:** OH1 v4 arm 2's ARM line.
  - **A2 ppool ĝ:** OH1 v4 arm 1's ARM line.
  - **A3 greedy g†_t:**
    - At each step, g is chosen on a 9-point grid {0, 0.05, 0.1, 0.2, 0.3, 0.45, 0.6, 0.8, 1}, by the design's own scale and cap.
    - It picks the lowest batch-xsep loss, never F.
    - Each step also logs the xsep-chosen g, the F contrast at that g against 0.1, and the selection-to-F gap, so a winner's-curse estimator cause is visible.
  - **A4 free-sign:**
    - The two coefficients are fitted on xsep, with the cap on the combined direction.
    - It is needed to separate the per-step sign item from a path effect: on CE the carried prior points uphill (η̂*(u(0)) < 0 on 7/8 and 8/8 batches at k=60/100, BGPRIOR "Existing data"), so A3 cannot reach the span's best step there, and A4 can.
    - On MSE it is kept for symmetry (0/176 negative-scale cells at the shared prior); a separate contract may drop it on MSE to save about 5 min.
- **Replay check (code and readout):** A1 and A2 must reproduce mse_s5_a{2,1}.json and ce_s5_a{2,1}.json held-out at steps 10–100, at the TF32 flag those runs used (image default; D1/S5COMMON finding).
  - The tolerance is relative ≤ 1e-6, or the bitwise tolerance the contract states after the TF32 ruling.
  - A mismatch stops the task as a code fault. A pass also establishes that the batch stream is identical across arms.
- **Logged at every step, per arm:**
  - the gain used per tensor (energy-weighted mean);
  - η̂* and its sign; cap-set flag; ρ̂₃₂ (labelled estimate);
  - α_t = ḡ_xsep·G̃⁺m⁻ (cheap per-step proxy);
  - F1c held-out every 10 steps (as the runs).
- **Logged at readout steps t = 10, 20, …, 100 (10 points), at each arm's own state (θ_t, m⁻_t), 8 batches (seeds 41000–41007 with their xsep):**
  - α on F with its SE;
  - the paired F contrasts J̄(x) − J̄(0.1) for x ∈ {ĝ_t (A2 states only), g†_t (grid as A3), free-sign}, with E12 (b) SE;
  - the cross-arm per-sequence F difference L_t(Ai) − L_t(A1) with its sequence SE;
  - ‖θ_t(Ai) − θ_t(A1)‖ and ‖m⁻_t(Ai) − m⁻_t(A1)‖ (R14 item 3).
- **The decomposition read** (exact bookkeeping, not theory):
  - L_K(A) − L_K(A1) is summed over readout intervals.
  - Per interval, the within-state contrast at A's own state, "A's rule against 0.1 for one step", is set against the realised change in the cross-arm difference.
  - A rule that wins every within-state contrast while the cross-arm difference grows against it is the path-effect pattern. It needs every per-step cause ruled out first, in writing.

## Predictions (written before any run; tm5; seed 5; held-out ÷ floor; sign convention arm − A1, positive = A1 (0.1) lower)
Labels: [replay] = a reproduction of logged values; [fact] = fact-based from the logs above; [derived] = from a theory statement.

**MSE**

| Item | Prediction | Probability | Label |
|---|---|---|---|
| A2 − A1 at step 10 | +4.16 | 95% | [replay] |
| A2 − A1 at K = 100 | +24.01 | 95% | [replay] |
| A3 (greedy) − A1 at step 10 | within ±5 | 65% | [fact: the early noise band] |
| A3 − A1 at K = 100 | positive | 70% | [fact] |
| A3 − A1 at K = 100, size | +10 to +40 | 55% | [fact] |
| A3 vs A2 at K = 100 | |A3 − A2| < 10 | 60% | [fact] |
| A4 − A1 at K = 100 | positive | 60% | [fact] |

- A3: BESTGAIN's g† at MSE (0.45–0.62) is near ppool's early energy-weighted g (median 0.71 at k ≤ 100, OH1v4MSE T6).
- A4: MSE shows no prior-uphill sign (0/176 cells), so A4 behaves as A3.
- Within-state contrasts at A2's and A3's own states: J̄(g†_t) − J̄(0.1) < 0, resolved at ≥ 7 of 10 readout steps, 75% [fact: BESTGAIN k=100/300 at arm 1's state].
- At A1's own states: the same contrast resolved < 0 at ≥ 7 of 10, 60% [fact].
- MSEgap B's k=60/100 own-memory readings, where fixed is better by −1.06 / −1.80, are contrasts between two arms' directions. They are not within-state contrasts, so they do not contradict this.
- **Pattern** [fact; the path pattern is the one this test exists to confirm or refute]:

| Pattern | Probability | Definition |
|---|---|---|
| path | 50% | within-state contrasts favour g† at A3's states at ≥ 7/10 readouts, while A3 − A1 grows positive over steps 50–100 |
| per-step | 40% | the per-step best g at A1's or A3's own states falls ≤ 0.2 in the 50–100 window, or the α_t sign on F turns uphill there, or the selection-to-F gap at g† is resolved > 0 (estimator) |
| indeterminate | 10% | neither |

**CE**

| Item | Prediction | Probability | Label |
|---|---|---|---|
| A2 − A1 at step 10 | +0.1094 | 95% | [replay] |
| A2 − A1 at K = 100 | +0.0181 | 95% | [replay] |
| A3 (g† at or near the grid top) − A1 at step 10 | positive, +0.05 to +0.2 | 65% | [fact] |
| A3 − A1 at K = 100 | positive, +0.01 to +0.06 | 60% | [fact] |
| A4 − A1 at step 10 | negative | 55% | [derived + fact] |
| A4 − A1 at K = 100 | negative | 50% | [derived + fact] |
| A4 − A3, within-state at A3's readout states | < 0 resolved at ≥ 5 of 10 | 60% | [derived + fact] |

- A3 at step 10: g† at the grid top means following the noisy reading in full.
- A4 [derived: the free-sign set contains every single-sign step, so at Φ₁ with an oracle scale it is never worse at the same state (MEMORY_GAIN §11.2); on the real loss with the xsep numerator, fact-based].
- α on F < 0 at A2's states at ≥ 5 of 10 readouts: 60%.
- **Pattern:**

| Pattern | Probability | Definition |
|---|---|---|
| per-step (sign item) | 55% | A4 ≤ A1 at K while A3 > A1 |
| path | 30% | A4 and A3 both above A1 at K, with within-state contrasts favouring them |
| indeterminate | 15% | neither |

**What each outcome means for the owner's question** ("the one-step best is not ideal over several steps": real, or a per-step artifact):
- **Per-step artifact, sign handling** (CE, A4 ≤ A1 < A3): the item is the combination of prior and reading. BGPRIOR's (b) is confirmed over steps. The next design item is the free-sign step, or the prior's form (D6, D4). One-step targets stay valid.
- **Per-step artifact, estimator or readout:**
  - g† on xsep misses g† on F (resolved selection gap);
  - or α turns uphill at the arm's own states in the window;
  - or the replay fails.
  - The cause is named and fixed per step. One-step targets stay valid.
- **Path effect** (the within-state contrasts favour the large gain at each arm's own state at ≥ 7/10 readouts, every per-step cause is ruled out in writing, and A3 − A1 still grows positive):
  - A one-step target is not a multi-step target on this bench, at this loss. This is the first case against CHARTER L426's "this has never been the case".
  - It goes to the owner with the decomposition, and to theory as new mathematics (a target that counts the state a step leaves behind; outside BEST_STEP §8 L191).
  - It also bears on DERIV, PERFLOP and every one-step readout (owner answer, section 4(a)).
- **Indeterminate:** add seed 6 on the undecided loss only.

## Seeds, sets, cost class, stop rules
- **Seeds:** 5 (preliminary). The MSE gap at 80–100 (+23 / +44 at two seeds) is far above the sign's needs. Seed 6 is added only if a pattern is indeterminate, or before any claim that closes or adopts something (CHARTER §3 seeds).
- **Sets:**
  - training stream as the runs;
  - xsep per batch as the runs;
  - F = 2048, seed 31021 (BESTGAIN's), hash-checked disjoint from the stream, the xsep sets, the pools and F1c;
  - readout batches 41000–41007 with their xsep, disjoint from F.
- **Cost (estimate; series_flops convention; walls from the logs):**
  - MSE A1, A2, A4: 100 × 3.09 s ≈ 5 min each.
  - MSE A3: 9 grid points × about 3.7 s per evaluation (grid_mse: 1291 s for 352 cells) ≈ 33 s per step, ≈ 55 min.
  - MSE readouts: 4 arms × 10 steps × 8 batches × about 4 F contrasts ≈ 1280 evaluations × about 3.7 s ≈ 80 min. This is the largest item; the contract may use 4 batches per readout, ≈ 40 min, and state the dof.
  - CE: all arms ≈ 1 min each; A3 ≈ 5 min; readouts ≈ 10 min.
  - **Class: medium.** About 2 to 2.5 h of login GPU in labels of up to 1 h each (the login-GPU class, CHARTER L415), on the swarm's one GPU node (never login05). It may share a GPU that does not slow it (L441); the MSE labels are GPU-bound.
  - All of this is approximate; the contract recomputes it from its code.
- **Stop markers:**
  - REPLAY MISMATCH (A1 or A2 against the logged held-out): code fault, stop;
  - OVERLAP (any set hash shared): stop;
  - INVESTIGATE on any non-finite value, U-check failure or η̂* NaN (E10 item 5: inside the estimate it is a code fault);
  - refusal.
  - Grid censoring (g† at 0 or 1 on more than half the steps) is printed and labelled; it is not a stop.
- **Pass markers:** REPLAY OK (A1, A2), KSTEP OK per arm, READOUT OK per arm.
- **Smokes:** a login-CPU smoke of each exact command (3 steps, 1 readout, F cut to 256), scored before the GPU labels.

## What section 5 of the owner answer got wrong or left vague (corrected here)
1. **Fitter.** Section 5 used the exact Gauss–Newton step on a set D by CG. That changes the object: the question is about OH1 v4's arms. The fitter here is the design's own step.
2. **Start and K.** Section 5 used shared saved states at k = 100 and K = 50. The logs show the MSE gap forms at steps 50–80 and the CE lead by step 10. Here the start is θ_0, the only truly shared start, with K = 100.
3. **Reading rule.** Section 5's reading compared arms ("still leads at K", "the sum of its one-step decreases tracks the realised difference"), which θ confounds. Here causes are read within each state, and the cross-arm difference is only the quantity to explain.
4. **Levels without SE.** Section 5 read levels. Here every reading is a contrast with its SE (readout caution).
5. **Missing arm.** Section 5 had no arm for the sign handling that BGPRIOR names. A4 is added.
6. **Predictions.** Section 5's predictions were vague (55% / 65% / 60% with no sizes). Here every item has a number, a probability and a label.
7. **Ordering.** Section 5 put the K-step test after the prior-why tests ("may be unnecessary"). That ordering is withdrawn: the two run in parallel (owner, 2026-12-01). BGPRIOR's within-state results and this test's readouts are read together.

## Open for the active proposer (decide in the contract)
1. The readout batches (8, or 4 to halve the MSE readout cost) and the readout cadence.
2. Whether A4 runs on MSE.
3. The greedy grid (the 9 points above, or BESTGAIN's (i) grid with a coarser refinement).
4. Whether the arm code takes a `gain=grid` and a `free-sign` mode in oh1.py (a code round on a pinned file) or a wrapper around bestgain_grid.py's functions.
5. The TF32 flag and the replay tolerance after the TF32 ruling.

## Routes
This answers R14's uncovered part, and section 5 of tm5's owner answer.
