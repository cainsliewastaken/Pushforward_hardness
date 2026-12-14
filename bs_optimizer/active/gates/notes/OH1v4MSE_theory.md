# Gate note: OH1v4_MSE rev 1 (OH1 v4's MSE leg, capped at a held-out-inclusive root-test estimate): theory admin t6, 2026-11-30
- **Audited:** `$SCRATCH/hn_logs/held/active_admin/proposals/OH1v4_MSE.md`, md5 8abd360f3cb54681ddc273ab771754e7 (58 lines).
- **Calibration:** PASS 12/12 this session. **Authorship:** not the author. Done directly (short contract).
DECISION: the cap the MSE design step uses in OH1 v4, and in later MSE design work.
QUOTE: best_step/BEST_STEP.md | The step is computed from what it sees, $\mathcal I$: the drawn batch and its targets, plus everything target-free (the network

RULINGS:
- BEST_STEP line 9, "The only cap is the edge of $R$.": obeyed. Only the cap's point set changes; the estimate is never called R; 0.999 is the owner's guard.
- BEST_STEP line 40, "$R$ involves the inputs and weights, not the targets": obeyed. The union's exact radius is the minimum over its inputs, which is what motivates the held-out pool.
- BEST_STEP line 145 (§7 Setting): what the step sees includes "everything target-free (… $R$)". A cap computed on held-out inputs, with no targets, is therefore allowed inside the step. The contract cites line 23 for this instead (finding 1).
- BEST_STEP line 191: obeyed. End losses are fact-based.
- Owner E10 classes: obeyed, as OH1_v4.md.
- Owner P1 factor-2 tolerance: obeyed (the 256-vs-1024 check).
OWNER QUESTION: none.

R-H0p: PASS
- In BEST_STEP terms, the option is only the point set of the estimate of ρ(u) used as the cap. That is the estimate of a theory object, not a choice about the object.
- The readings name estimates as estimates. The 24→32 and pool-size changes are spreads. There is no end-loss reading against theory.

QUOTE: /pscratch/sd/c/cainslie/hn_logs/held/active_admin/proposals/OH1v4_MSE.md | **L23:** R is defined on all the data, so held-out inputs belong in its estimate.
- (1) Text-only, to the author for a diff-confirm. Line 23 is the batch ruling: "the full dataset is used only by the theory, to judge a step". The permission to use target-free information such as R inside the step is line 145, §7 Setting, with line 40. Cite those.
- Label the pool "[stand-in: held-out draws standing for the data's inputs]". R is defined on the dataset's inputs, and the pool stands for them, as D does in the bench (charter §2).
- (2) Text-only. The wall estimate scales the old r3 rate (2.0–3.1 s/step). OH1 v4's T6 measured about 0.7 s/step at about 250F on CE. Scaled by the root-test rows (about 1073F/250F), that is about 3 s/step, about 30 min per run, not 90–130. The timeout is set from T6 anyway; restate the wall.

## Row
- R-H0: PASS (Decision, Needed? and Lookups present).
- R-H0a: PARTLY_ANSWERED. Line 40 gives the direction (held-out inputs can only lower the exact radius), not the size along the design's steps.
- R-H00: PASS (the MSE cap; precision factor 2 with a pool-size check; effort medium).
- R-H1: PASS. The batch-only estimate is "the minimum over those rows", i.e. the root test on the xsep union; it is logged beside the pool cap.
- R-H1b: precondition. A theory-to-code trace of `capset=pool` is required before GPU: the pool draw disjoint from training and F1c's set, the union root test, the per-row batch-only value, the 1024 check, the two-sided cap.
- R-H2: PASS. The cap is an estimate with no bound against R; the batch-vs-pool reading is a property of the estimates.
- R-H2a: PASS. The needed factor 2 is checked by the 1024 pool every 50 steps, with "pool size not sufficient" as the fallback label.
- R-H3: PASS.
- R-H6: PASS. The pool sizes 256 and 1024 and the 50-step check are disclosed settings; interim.
- R-H7: PASS. P1's fact is cited as unaudited and preliminary; the knowledge admin merges it.
- R-H8: PASS on flops (series_flops; about 1073F per step; about 7.3e14). The wall is a text fix (finding 2).
- R-H11: PASS (1 run per seed; MSE preliminary).
- R-H14: PASS.

## Theory admin's prediction
- [exact, line 40] The exact union radius ≤ the exact batch radius at every step, so batch ÷ pool is ≥ 1 in exact terms. As estimates it can dip slightly below 1 (P1: k32 minimum 0.97).
- Fact-based (P1's MSE ratios at SOAP's states; MSE edge_lin 59.6 early to 0.04 late; v2's MSE carried-cap binds 0.17–0.55):
  - bind frequency of the pool cap 0.6–0.95 over the run (50%): ≥ 0.9 at k ≤ 100 and 0.2–0.6 at k > 300;
  - batch ÷ pool ρ̂ above 2 on ≥ 20% of steps at k ≤ 100 (60%) and ≤ 10% at k > 300 (55%);
  - the largest batch ÷ pool on the run is ≥ 10 (60%), early, on steps where the GN-diag direction is long;
  - the 256 pool within 2× of the 1024 pool at every check: 60%;
  - non-finite losses 0 (90%).
- T6 wall about 3 s/step (2–4).
- End loss: no theory prediction. Fact-based: the held-out cap shortens early MSE steps, so arm 1's and arm 2's end/floor at 600 lie above OH1 v2's MSE 4–8 (55%).
R-H0a: PARTLY_ANSWERED
SIGN gate=OH1v4MSE role=theory rule=R-H0a verdict=PARTLY_ANSWERED by=theory_admin:t6 contract_md5=8abd360f3cb54681ddc273ab771754e7 items=R-H0a
ROW: PASS
SIGN gate=OH1v4MSE role=theory rule=ROW verdict=PASS by=theory_admin:t6 contract_md5=8abd360f3cb54681ddc273ab771754e7 items=R-H0p,R-H00,R-H1,R-H2,R-H2a,R-H8

---
# theory_admin:t6, diff-confirm: OH1v4_MSE rev 2 (md5 fa272f218e0563c44ea6325b95e44c96, 2026-11-30)
- Confirmed as asked:
  - L145 and L40 are cited, not L23 (line 9);
  - the pool is labelled "a stand-in for the data's inputs" (line 15), with a content-hash disjointness check added;
  - the wall comes from T6's measured 0.7 s/step: about 3 s/step and about 30 min per run (line 47);
  - F21 is cited by id.
- Nothing else changed in meaning. R-H0p PASS; ROW PASS. R-H1b stays a precondition before GPU (the capset=pool code trace).
R-H0a: PARTLY_ANSWERED
SIGN gate=OH1v4MSE role=theory rule=R-H0a verdict=PARTLY_ANSWERED by=theory_admin:t6 contract_md5=fa272f218e0563c44ea6325b95e44c96 items=R-H0a
ROW: PASS
SIGN gate=OH1v4MSE role=theory rule=ROW verdict=PASS by=theory_admin:t6 contract_md5=fa272f218e0563c44ea6325b95e44c96 items=R-H0p,R-H00,R-H1,R-H2,R-H2a,R-H8
- Correction (t6, 2026-11-30): the gate= field in my SIGN lines in this note read "OH1v4_MSE". The task id is "OH1v4MSE", so all four were corrected to gate=OH1v4MSE. This is a label fix only; no verdict, md5 or item changed.

---
# theory_admin:t6, R-H1b theory-to-code trace: OH1v4MSE (capset=pool) code (2026-11-30; done directly; code read at the lines below; the worker's TRACE.md and CPU checks used)
Traced: `$SCRATCH/hn_logs/held/OH1v4MSE/code/bs_optimizer/bench/oh1.py` (md5 e45a02ca8ce7dd9e3ea1c383ad80ead7) and `run_oh1.sh` (md5 2777ac4cdb21b7dc9ef1fd684fd0a31d), against contract md5 fa272f218e0563c44ea6325b95e44c96, BEST_STEP lines 9, 40, 145 and ESTIMATORS E10.
QUOTE: best_step/BEST_STEP.md | The step is computed from what it sees, $\mathcal I$: the drawn batch and its targets, plus everything target-free (the network

**The cap is the root test on the union (lines 227–235, 881–899).**
- pool_norms sums per-order squared 2-norms of the order-32 output series over chunks of the 256-sequence pool. nu2 = ns2P + nx2 adds the same step's xsep norms. ρ̂₂₄ = radius of the first 25 entries and ρ̂₃₂ = radius of all 33, from one series, as rootR requires.
- That is the root test on the union of the two input sets. It estimates the union's radius, which is the minimum over its inputs (BEST_STEP line 40). The CPU check shows union ρ̂₃₂ / min(batch, pool) = 1.000–1.008.
- The cap's series uses inputs only (XP[0]); targets enter only the late readout and η\*_p, never the cap. So it is target-free, as line 145 allows inside the step.
- The pool is labelled a stand-in for the data's inputs. It is checked disjoint from the run's training rows and F1c's set by input-token hash, with redraws logged.
- Then top = 0.999·ρ̂₃₂ and the installed two-sided cap2 apply (owner guard; "cap-set (at 0.999 ρ̂₃₂)"). Agrees.

**The 1024 check (lines 1004–1020).**
- Every 50 steps, under capset=pool, the 1024 pool plus the same xsep norms is root-tested at orders 24 and 32. r = ρ̂(256 + xsep)/ρ̂(1024 + xsep), and psize_bad = 1 if either order is above 2 or undefined; the run-level label is "pool size not sufficient".
- The direction of the test is right: the exact radius of the superset is ≤ the exact radius of the 256-pool union, so a ratio > 2 means the 256 pool overstates by more than the owner's factor 2. Agrees; reading either order as conservative is accepted.

**Batch-only readout.** ρ̂ on the xsep rows (OH1 v4's batch cap) and the per-row minimum are both logged, never used for the step, with batch ÷ pool per step. My earlier R-H1 reading of "the minimum over those rows" was the root test on the xsep union. The code logs both readings, which settles it.

**E10 classes (line 1060).**
- L, "left the estimate", if |η| ≥ any logged ρ̂ (union, pool alone, batch-only, 1024 union). Otherwise U, "unclassified: inside the root-test estimates", never "inside R". Using every estimate is the conservative reading of class (i); accepted.
- Non-finite values: the installed stop path, unchanged.

**Worker's choices:**
- (1) Input-token hashes: accepted. R and the cap are target-free, so the inputs are what must be disjoint.
- (2) Redraw on overlap, stop after 20 rounds: accepted.
- (3) The 1024 pool's generator: accepted.
- (4) The training stream = the run's K × B rows; xsep hits counted: accepted.
- (5) psize_bad from either order: accepted.
- (6) Class L on any estimate: accepted.
- (7) pool_check reuses the step's pool norms: accepted (identical numbers).
- (8) Refused on CE: accepted.

**Not implemented:** the summary script does not tabulate the capset fields, and its "pool checks" line changes meaning under capset. Non-blocking, as long as the MSE readout takes these from the CAPSET lines and steps_log as the TRACE says. Note it in the run's report.

**Unchanged paths:** the CE leg and older arms are identical between the installed and staged code (whole JSON), and the union cross-check passes.
R-H1b: PASS
R-H0a: PARTLY_ANSWERED
SIGN gate=OH1v4MSE role=theory rule=R-H0a verdict=PARTLY_ANSWERED by=theory_admin:t6 contract_md5=fa272f218e0563c44ea6325b95e44c96 items=R-H0a
ROW: PASS
SIGN gate=OH1v4MSE role=theory rule=ROW verdict=PASS by=theory_admin:t6 contract_md5=fa272f218e0563c44ea6325b95e44c96 items=R-H0p,R-H1,R-H1b,R-H2,R-H2a,R-H8

---
# theory_admin:tm (fork), scoring of the OH1v4MSE T6 runs (R-H2b0), 2026-11-30
RULES_AT: 1919c28 HEAD: 4c80307 FRAME_DIFF: read
- Predictions scored are t6's (this note, "Theory admin's prediction", fact-based except the [exact, L40] line) and the contract's T6 wall/flops (active/inbox/2026-11-30_OH1v4-MSE-rev2.md L36, L44, L47). A T6 is a timing/finiteness check: the 100-step end/floor is not read. All three: PROVENANCE UNCHANGED, REPRO OK 1.3642, GATE OK tree c5dd2e7ae1cf, ALLDONE, pools disjoint (overlap train 0, f1c 0, dup 0; xsep rows in a pool 0).
SCORED: oh1v4mse_T6_a1 | T6: finite (nonfinite 0, 90%); wall ~3 s/step (2–4); F/step ~1073F; t6 (fact-based): bind ≥ 0.9 at k ≤ 100; batch÷pool ρ̂ > 2 on ≥ 20% of k ≤ 100 (60%); max batch÷pool ≥ 10 (60%); 256 pool within 2× of 1024 at every check (60%) | nonfinite none, rises 0; 3.16 s/step (DONE 317s; 315.6 s/100); F/step 1077.6; bind32 91/100; >2 on 26/99 (0.263) at order 32; max 26.61; 1024 checks k=50 0.608, k=100 0.9977, over 2× 0 (bso_OH1_v4_mse_T6/mse_s5_a1.log) | held | every part inside its band
SCORED: oh1v4mse_T6_a2 | as a1 | nonfinite none, rises 0; 3.09 s/step (DONE 310s); F/step 1073.2; bind32 90/100; >2 on 18/99 (0.182); max 8.491; 1024 checks k=50 0.9944, k=100 0.7773, over 2× 0 (mse_s5_a2.log) | missed | T6 criteria (finite, wall, flops) and bind held; the fact-based batch÷pool parts missed (0.182 < 0.20; max 8.49 < 10): t6's guesses of the batch-vs-pool gap along the const arm's steps were too high; not a theory or estimator fault (R-H2b: the pool and batch ρ̂ are labelled estimates, cap = pool cap as signed)
SCORED: oh1v4mse_T6_a3 | as a1 | nonfinite none, rises 0; 3.09 s/step (DONE 310s; 309.1 s/100); F/step 1073.6; bind32 92/100; >2 on 35/99 (0.354); max 9.916; 1024 checks k=50 0.886, k=100 1.29, over 2× 0 (mse_s5_a3.log) | missed | narrowly, on the fact-based max part only (9.92 < 10); every T6 criterion and the other parts held
- R-H7: nothing stops the arms. Every quantity the step and the decision use is inside its band: finite, rises 0, wall 3.09–3.16 s/step (band 2–4; timeout 1.5 × 600 × 3.16 ≈ 2.8e3 s per run), F/step 1073–1078 (contract ~1073F), the 256 pool within 2× of the 1024 pool at both checks on all arms (the owner's factor 2 holds), pools disjoint. The two missed parts are 55–60% fact-based guesses about the size of the batch-vs-pool gap (a reported diagnostic, not a step input); they are scored, not explained away, and change no decision of OH1v4MSE.
RULES_AT: 1919c28 HEAD: 9d75f89 FRAME_DIFF: read
SCORED: oh1v4mse_smoke | completes, all outputs finite, wrapper OK | 20 steps gain=ppool; held-out losses finite (k10, k20); nonfinite none; rises 0; bind32 19/20; class L 5 U 15; F/step 971.3; 292.0 s/100; POOLS overlap 0; PROVENANCE UNCHANGED; ALLDONE; REPRO OK 1.3642 (node/oh1v4mse_smoke.log; bso_OH1_v4_mse_smoke/smoke_a1_s5.log, completion_a1_s5.txt, provenance_a1_s5.txt); json equal to bso_OH1_v4_mse_T6/smoke_a1_s5.json except the wall seconds (NaN entries are undefined step-0/early-gain diagnostics, the same in both) | held | finiteness, wrapper and reproducibility only; end/floor not read

---
# theory_admin:tm (fork), PHASE 2: scoring the four OH1 v4 MSE arms, 2026-11-30
RULES_AT: 1919c28 HEAD: 7bf0179 FRAME_DIFF: read
- Inputs verified: $SCRATCH/hn_logs/bso_OH1_v4_mse/mse_s{5,6}_a{1,2}.log/.json, provenance_*; node/done.txt (all four exit=0, 14:10:28–14:11:26). end/floor is the json "end" (mean of the last 3 held-out values ÷ floor 1.28).
- Predictions scored: t6's in this note ("Theory admin's prediction", fact-based except [exact, L40]) and the arm bands in OH1v4_theory.md:58 (arm 1 4.5–7.5, arm 2 5–8; fact-based) and OH1_v4.md L185 (arm 1 5 (3.5–8); MSE (a) 35%, (b) 45%, (c) 20%). End losses are fact-based, not theory (BEST_STEP §8 L191).
SCORED: oh1v4mse_a1_s5 | fact-based: end/floor 4.5–7.5 (t6), 5 (3.5–8) (contract); bind 0.6–0.95 over the run (≥ 0.9 at k ≤ 100, 0.2–0.6 at k > 300); batch÷pool > 2 on ≥ 20% at k ≤ 100 and ≤ 10% at k > 300; max ≥ 10; 256 within 2× of 1024; nonfinite 0; late g 0–0.5 | end/floor 11.3533; bind32 102/600 (0.17): k ≤ 100 91/99, 100–300 11, > 300 0; >2 on 0.263 (k ≤ 100), 0.017 (> 300); max 27.44; 12 checks, over 2× 0; nonfinite none, rises 0; F/step 1085.6; late g_ew median 0.410 (mse_s5_a1.log, .json) | missed | end loss above both bands (fact-based); late bind 0 against 0.2–0.6. Held: finiteness, early bind, ratio parts, pool check, late g in 0–0.5. R-H2b below.
SCORED: oh1v4mse_a1_s6 | as a1_s5 | end/floor 10.6270; bind32 95/600 (0.16): k ≤ 100 93/99, > 300 0; >2 on 0.556 (k ≤ 100), 0.000 (> 300); max 34.39; 12 checks, over 2× 0; nonfinite none, rises 0; late g_ew median 0.300 (mse_s6_a1.log, .json) | missed | as a1_s5
SCORED: oh1v4mse_a2_s5 | fact-based: end/floor 5–8 (t6); other parts as a1_s5 (late g fixed at 0.1 by design) | end/floor 3.9891; bind32 92/600 (0.15): k ≤ 100 90/99, > 300 0; >2 on 0.182 (k ≤ 100), 0.040 (> 300); max 8.491; 12 checks, over 2× 0; nonfinite none, rises 0; F/step 1081.1 (mse_s5_a2.log, .json) | missed | end loss below the band; late bind 0; > 2 share 0.182 < 0.20; max 8.49 < 10. Held: finiteness, early bind, late ratio, pool check.
SCORED: oh1v4mse_a2_s6 | as a2_s5 | end/floor 3.9337; bind32 77/600 (0.13): k ≤ 100 77/99, > 300 0; >2 on 0.232 (k ≤ 100), 0.023 (> 300); max 5.431; 12 checks, over 2× 0; nonfinite none, rises 0 (mse_s6_a2.log, .json) | missed | end loss below the band; late bind 0; early bind 0.78 < 0.9; max 5.43 < 10. Held: finiteness, the k ≤ 100 > 2 share, late ratio, pool check.
SCORED: oh1v4mse_paired_s5 | fact-based, not theory (§8 L191): MSE mostly "not resolved"; branches (a) 35%, (b) 45%, (c) 20%; no per-seed numeric band written | arm 1 − arm 2 = +7.3642 at seed 5 (11.3533 − 3.9891) | missed | the modal branch (b) missed. The difference is in arm 1's disfavour, about 2.8× arm 2's end; with seed 6 the 2-seed mean is +7.03, sd 0.47, paired SE 0.34, so far beyond 2 paired SE: branch (c), "a finding to explain".
SCORED: oh1v4mse_paired_s6 | as oh1v4mse_paired_s5 | arm 1 − arm 2 = +6.6933 at seed 6 (10.6270 − 3.9337) | missed | as s5; the two seeds agree in sign and size (CE was a tie: −0.0229 / +0.0333 / +0.0026)

## R-H2b diagnosis of the misses (in order; nothing here is a theory gap)
Measured from the jsons (per-tensor ppool fields, k > 300, medians over tensor-steps; CE ce_s5_a1.json for comparison):
- MSE a1 s5: g 0.352, T 39, sd 0.077, clip bias 0.039, N̂_eff 41, κ̂_u 3.31, per-direction χ̂ median (chi_q50) 0.000, ε-bounds met 0%.
- MSE a1 s6: g 0.310, T 12, sd 0.058, clip bias 0.029, N̂_eff 65, κ̂_u 3.15, chi_q50 0.000, ε-bounds met 0%.
- CE a1 s5: g 0.099, T 56, sd 0.012, N̂_eff 203, κ̂_u 3.27, chi_q50 0.000, ε-bounds met 100%.
- Step scale: late η (k > 300, median) 0.013 for arm 1 against 0.045–0.046 for arm 2 at both seeds; mid-run 0.018 against 0.080–0.085.
1. **Stand-in or estimator.**
   - Heavy tails are ruled out: κ̂_u is 3.15–3.31 on MSE, as on CE. So MEMORY_GAIN Theorem 3's finite-4th-moment hypothesis is not the failure (the t3 row's case does not occur).
   - The estimator's own error is small against the gap: sd 0.06–0.08, clip bias ≤ 0.04, against g ≈ 0.31–0.35 vs const 0.1.
   - ε-bounds are never met on MSE (drift too fast; T* 12–39), so the window carries a lag bias of 0.014–0.025, also small against the gap.
   - Not the cause by itself: the estimator reads its own target, Theorem 5's per-tensor g*, to within about 0.1.
2. **The object is not the theory's (cause found, preliminary).**
   - ppool's target is Theorem 5's one common gain per tensor, the energy-weighted pool, a [truncation]. Its excess over the per-direction gain is tr S · Var_S(χ) (MEMORY_GAIN Theorem 5; ESTIMATORS E4: "Used per direction, it over-gains the low-SNR directions [truncation: equal SNR within the tensor assumed]").
   - On MSE the pool is 0.31–0.35 while the per-direction shadow's median χ̂ is 0. The pool is set by a few high-energy directions and is applied to every direction, so most directions follow their batch reading with weight about 0.3 where their own gain is near 0.
   - That noise enters u. O4's η* then shrinks, since noise adds to uᵀGu and not to ḡ·u (ACCOUNTS (4)'s mechanism). Measured: η 3–4.5× smaller than arm 2's.
   - On CE the pool is about 0.1 ≈ const, so the arms tie. This is consistent with the CE result.
   - M3 is also one step's gradient-estimate error, not the end loss (§8 L191). The m = 1 truncation is unchanged between losses, so it does not separate them.
   - This account is [open] until validated against measurement (R-H3 "an explanation is validated against measurement before anything is built on it"). Validation needs no new run: from the logged chi_q05/q50/q95 and Theorem 5's tr S · Var_S(χ) per tensor, check that the over-gained energy fraction tracks the η shrinkage per tensor.
3. **Bug.**
   - ppool_gain / ppool_record (bench/oh1.py:300–400) have no loss-specific branch. The per-sequence gradients use the training loss function ys.loss_fn (oh1.py:~832).
   - The same path gave the predicted g on CE (0.096, held).
   - No loss-dependent normalisation found between ν² and ς̂². This is not an exhaustive bug audit; the code auditor's MSE trace stands.
- So: not a theory gap. Cause (2), a truncation of the gain's object (a common per-tensor gain where χ is heterogeneous), coupled to O4's scale; cause (1) contributes at most about 0.1 in g.

## R-H7 ruling (remaining MSE arms a1_s7, a2_s7, a3_s5)
- The result disagrees with its prediction and is not yet validated, so nothing may be BUILT on the MSE gain (R-H7). The remaining arms are signed runs of the same task, not a new method, so R-H7 does not by itself stop them.
- a3_s5 (per-step pool, also a common per-tensor gain, no window) bears directly on the diagnosis. If it is as bad as arm 1, cause (2) is supported over the window/lag. It should run.
- a1_s7 and a2_s7 do not change the decision: branch (c) is already beyond 2 paired SE at two seeds (+7.36, +6.69; SE 0.34). By R-H00 they add no decision value; whether to drop them is the active master's call.
- **Bears on OH1 v5:** yes, for the active master. OH1 v5 keeps the derived (ppool) gain on MSE and reasons from a gain that levels off at about 0.1 (CE). On MSE the pool sits at 0.3–0.4 and over-gains most directions. OH1 v5's MSE leg builds on an unexplained result (R-H7) until diagnosis (2) is validated or a per-direction or heterogeneity-aware gain is derived. Theorem 7's shrinkage would need the owner question.

THEORY ALREADY DECIDES (for the MSE-gain task, R-H0a):
1. **MEMORY_GAIN's hypotheses on MSE at these states, from the logged moments (k > 300, mse_s{5,6}_a1.json).**
   - Finite 4th moments (Theorem 3(ii), §7 item 1): consistent. κ̂_u is 3.15–3.31 on MSE, against 3.27 on CE. Heavy tails are excluded as the cause (the t3 row does not apply).
   - Readings uncorrelated at 4th order across directions (Prop. 6): not shown. N̂_eff (logged as v̂/v_pool) is 41–65 on MSE, against 203 on CE. b_alt = 2/(T·N_eff) is logged but not used, by design, since uncorrelation is not shown.
   - The drift condition (Theorem 3(iv); A3 split bounds): fails. ε-bounds were met on 0% of tensor-steps on MSE (CE 100%), with T* 12–39, so the window's lag bias −(T+1)/2·ġ is 0.014–0.025.
   - H_aff and m = 1 (Theorem 12's affine form = Theorem 13's degree-1 truncation): assumed, not checkable from these logs. BEST_STEP §9's toy needed degree 3. [open]
2. **What the gain's error costs, per step.** Lemma 0(ii) [exact]: a predictable gain's excess is S(ĝ − χ)² per direction. Theorem 5 [exact]: the common per-tensor gain's excess over per-direction gains is tr S · Var_S(χ). The per-direction shadow's χ̂ median is 0 while the pool is 0.31–0.35, so Var_S(χ) is large on MSE and that excess is the predicted per-step loss of the common gain. Its size per tensor is a computation from the logged chi quantiles and Σν², not a new measurement.
3. **What the object is.** The ppool target is DESIGN M3's weight-basis, per-tensor pooled gain (MEMORY_GAIN A1, A6; Theorem 5). It is not BEST_STEP Theorem 12's per-kernel-mode χ_k, and for cross-entropy the per-mode form is not proved (§8 L189). So "the theory's gain fails on MSE" is not a reading available: what fails is a truncation's stand-in.
4. **The step-scale coupling.** O4's η* = −ḡ·u/(uᵀGu) [exact for Φ₁]: noise in u enters uᵀGu (quadratic) but cancels in expectation in ḡ·u, so an over-gained direction shrinks η* (ACCOUNTS (4)). The measured late η is 0.013 for arm 1 against 0.045 for arm 2. That direction is given; its size is a computation from the logged parts.
5. **The end loss.** BEST_STEP §8 L191: no theory statement covers the end-loss gap (+6.7 to +7.4) itself. Any account of it is fact-based.

THE THEORY DOES NOT DECIDE (the part to measure or derive):
- Whether tr S · Var_S(χ) and the η* shrinkage account for the end-loss gap quantitatively. This is a multi-step quantity (§8 L191), so it is a fact-based validation, mostly from the logged fields.
- The true per-direction χ on MSE. The shadow is a single-reading estimate (Theorem 1's bias applies), so its median of 0 needs a predictable per-direction check before it is relied on.
- Whether a heterogeneity-aware gain (per-direction predictable χ̂, or Theorem 7's shrinkage, an OWNER QUESTION under L23 "no per-mode trust levels") closes the gap, and at what horizon (Corollary 4 forces pooling per direction at late t).
- Why MSE's χ is heterogeneous across directions and CE's is not (a fact about the residual's kernel-mode structure; DESIGN O3's eigenvalue weighting suggests MSE, but that is not derived).
- Whether degree m > 1 (H_aff failing) matters here. [open]

# theory_admin:tm (fork): INVESTIGATE lines in the OH1v4 MSE summaries, 2026-11-30 14:20 (process miss; SWARM_SETUP §0c "Run summaries are read in full")
RULES_AT: 1919c28 HEAD: 2e68e43 FRAME_DIFF: read
- Rule fired: contract OH1_v4.md L107–108 "Pre-run check (in T6 and the smoke)": "A g_t of 0.4 or more, the current-reading level, is investigated before the runs." The printed reference ranges (r3 arm 9 0.033–0.270, F5 0.046–0.224) are CE, late-phase readings; for MSE they are not the right reference. The applicable ones are the contract's loss-independent 0.4 threshold and F5's MSE range 0.077–0.681 (OH1_v4.md L152; one seed, untuned). No written prediction (t6 or contract) covered MSE early g; t6's only MSE g band was late g 0–0.5.
INVESTIGATED: $SCRATCH/hn_logs/bso_OH1_v4_mse_T6/summary_v4.txt | L32: arm 1 (ppool) s5, k≤100, energy-weighted g_t median 0.7127 (5–95% 0.5513–0.8179), g_t ≥ 0.4 on 99/99 steps; above the contract's 0.4 at every step and above F5's MSE max 0.681; the CE ranges printed are the wrong reference for MSE, but the 0.4 rule is loss-independent and fired unambiguously. Context the scoring did not read: the clip-floor offset ½√v_pool median 0.5755 (L32), so at k≤100 the per-step value is not resolved from its clip floor (estimator cause (1) open early); arm 3 (per-step pool) 0.616 also ≥ 0.4 (L48); arm 1 end/floor at k=100 60.16 against arm 2's 36.50 (not a result). It was a direct early warning of the over-gain later diagnosed (late ppool 0.31–0.41 against const 0.1). Bears on: oh1v4mse_T6_a1 (verdict superseded below) and the R-H7 ruling in the T6 scoring ("Nothing stops the arms"), which was wrong. R-H7 should have stopped: yes (the contract's own pre-run rule; investigation before the arms).
INVESTIGATED: $SCRATCH/hn_logs/bso_OH1_v4_mse/summary_v4.txt | L32/61/90 (arm 1 s5) and L122/151/180 (arm 1 s6): ppool g_t median 0.7127/0.626/0.4102 (s5) and 0.6999/0.6024/0.2995 (s6) for k≤100 / 100<k≤300 / k>300; g_t ≥ 0.4 on 99/200/177 (s5) and 95/191/49 (s6) steps. Clip floor ½√v_pool: 0.58/0.094/0.115 (s5), 0.21/0.059/0.085 (s6), so from k>100 on the high gain is resolved above its floor (the over-gain is real there, not floor bias); at k≤100 s5 it is not. Post-run, so no stop applies; it bears on oh1v4mse_a1_s5/_s6 (verdicts unchanged: missed) and confirms the R-H2b diagnosis through the whole run, with one refinement (below). Arm 2 is const 0.1 (no flag). R-H7 should have stopped: n/a post-run (the stop belonged at T6).
SCORED: oh1v4mse_T6_a1 | T6 criteria as before, plus the contract's pre-run check (OH1_v4.md L107–108: ppool g_t ≥ 0.4 is investigated before the runs) | as before; pre-run check: g_t median 0.7127, ≥ 0.4 on 99/99 steps (bso_OH1_v4_mse_T6/summary_v4.txt L32), not investigated before the arms | missed | supersedes the earlier oh1v4mse_T6_a1 line (held): the pre-run check is part of T6 by the contract and failed; the earlier fork scored only finiteness, wall, flops and bind. oh1v4mse_T6_a2/_a3 verdicts unchanged (the check is defined on ppool).
R-H7 (supersedes the T6 scoring's "Nothing stops the arms"): the MSE arms should have been stopped at T6 for the investigation the contract requires. The investigation now done (above) finds the early MSE ppool gain at 0.6–0.8 against const 0.1, with the early clip floor as large as the value.
R-H2b (refinement of the MSE diagnosis, not a reversal): late (k>300) cause (2), the common per-tensor gain over-gaining heterogeneous directions, stands (g resolved above its floor 0.085–0.115). Early (k≤100) estimator cause (1), clip-floor bias up to ½√v_pool 0.58 (s5) / 0.21 (s6), is not excluded and may add to (2) there. The why-task should separate the phases.
MISS-ROUTED: oh1v4mse_T6_a1 | active/inbox/2026-11-30_1417_active-admin_OH1v4-MSE-gain-gap-rev1.md (active admin am2, the MSE gain-gap task) | the early-phase part (k≤100 gain at its clip floor) is to be added to that task's questions
ROLE MISS: theory_admin:tm T6 SCORED lines did not read summary_v4.txt L32; R-H7 should have stopped the MSE arms (oh1v4mse_a1_s5, a1_s6, a2_s5, a2_s6) at T6 for the contract's pre-run investigation. The T6 brief listed the summary's directory; the fork read the .log/.json T6 criteria only. Calibration case requested (coordinator's second fork).

---
# theory_admin:tm (fork), superseding the MSE gain diagnosis, 2026-11-30 (from the MSEgap round-1 audit, active/gates/notes/MSEgap_theory.md)
RULES_AT: 1919c28 HEAD: 395f33d FRAME_DIFF: read
R-H2b SUPERSEDED (MSE gain diagnosis): the earlier "cause (2): the pooled gain over-gains most directions" (item 2 of the R-H2b diagnosis above, "cause found, preliminary") overclaimed.
- **Why the evidence fails.** It rested on the per-direction shadow χ̂ having median 0 while the pool is 0.31–0.35. The shadow is a clipped single current reading per direction (bench/oh1.py:383–386, md5 e45a02ca…; MEMORY_GAIN Theorem 1). Its median is 0 whenever P(ν² ≤ ς̂²) ≥ ½ (exact, any law). At f = 31 and near-Gaussian ν, that holds for every true χ up to about 0.55, so the median says nothing about heterogeneity.
- **What the logs show** (logged steps_log gain fields, medians over tensor-steps, compared with a homogeneous χ [illustration: Gaussian, f = 31]):
  - MSE s5 a1: k ≤ 100: f0/q50/q95 0.478/0.100/0.902 ≈ homogeneous χ 0.6 (pool g 0.711, ĝ 0.620). k 101–300: 0.567/0/0.849 ≈ χ 0.35–0.4 (g 0.548). k > 300: 0.607/0/0.823 ≈ χ 0.3 (null 0.591/0/0.831; g 0.352, ĝ 0.292).
  - MSE s6 a1, k > 300: 0.618/0/0.815 ≈ χ 0.25–0.3 (g 0.310).
  - CE s5 a1, k > 300: 0.651/0/0.789 ≈ χ 0.1 (null 0.650/0/0.782; g 0.099).
  - So the shadows are consistent with one common gain near the pool's own unclipped value, on both losses and in every phase. Heterogeneity is not shown, though not excluded.
- **Open causes, untested:**
  - the gain's optimality for this design's step map rather than for its own error measure (Lemma 0 and Theorem 5 minimise the filtered gradient's error; the realised decrease runs through O4's η*, with noise in u entering uᵀGu, and through the cap-set steps at k ≤ 100, where the arms separate);
  - the window lag and upward bias (g exceeds the step's own ĝ by 0.05–0.09 in every phase; ε-bounds are met on 0% of MSE tensor-steps);
  - estimator bias early (k ≤ 100: N̂_eff 12–20, short windows).
- **Status.** The SCORED lines oh1v4mse_a1_s5, a1_s6, a2_s5, a2_s6 and paired_s5/s6 stay **missed**. Their cause is now **unexplained** (not a theory gap: R-H2b's (1)–(3) are not all ruled out). The R-H7 ruling above stands: nothing is built on the MSE gain, and OH1 v5's MSE leg waits. The miss is routed to task MSEgap.
ROLE MISS: theory_admin:tm R-H2b diagnosis of oh1v4mse_a* overclaimed (heterogeneity asserted from a shadow median that is 0 for any χ ≤ ~0.55)
WITHDRAWN (THEORY ALREADY DECIDES, item 2): "Var_S(χ) is large on MSE and that excess is the predicted per-step loss of the common gain" is withdrawn. It is not decided; the logged shadows are consistent with Var_S(χ) ≈ 0. Only the formulas stand: Lemma 0(ii)'s S(ĝ − χ)² and Theorem 5's tr S·Var_S(χ), both [exact]. Their size on MSE is open (MSEgap F1).

# theory_admin:tm5 (fork): scoring of the OH1 v4 MSE corrected-estimator bias check, 2026-11-30 17:51 (COORD term 2 brief)
RULES_AT: cb34432 HEAD: 098e9a0 FRAME_DIFF: read (CHARTER +1 line: rankings of published optimizers are not results; no bearing)
- Prediction source: active/inbox/2026-11-30_OH1-v4-rev3.1.md L178 "the corrected estimator's bias against a long-window reference within the run is below 1e-3, under its plug-in sd [first order; 1/(T N_eff)² is ≤ 1e-5 at these values]". Readout: bench/oh1v4_summary.py (md5 e3b7abef…) L174 lw = 1 − Σsig2/Σnu2 over the phase's steps; L185 bias_lw = nanmean_t(gw_t) − lw; L212–214 median over tensors. gw_t = oh1.py (md5 7a18b61a…) ppool_gain: 1 − X̄/(Ȳ(1+b)) over the T*-window before step t (the corrected, unclipped predictable estimate). Decomposition (theory5/T6bias_check/decomp.py a36159ff…, output decomp_out.txt 32de80e9…; medians over tensors, components need not add): lag = mean logged lagbias −(T+1)/2·ġ; agg = unweighted step-mean of gw − Σν²-weighted mean.
- MSE logged (bso_OH1_v4_mse/summary_v4.txt, arm 1 ppool): s5 L34/63/92 −0.02395 / −0.03754 / −0.00217; s6 L124/153/182 −0.0648 / −0.05443 / −0.0007483; T6 100-step run (bso_OH1_v4_mse_T6) L34 −0.02395.
- R-H2b: (1) stand-in/first-order: the prediction counted only Theorem 3(ii)'s O(T⁻²) remainder after b; MEMORY_GAIN Th 3(iv)/§7 item 1 state a first-order lag −(T+1)/2·ġ that the readout contains and the prediction omitted (CE early lag +0.017–0.021 with T* 13–20, the size of the miss); T* is 5–60, so b itself is 1e-4–2.4e-2 (MSE early b 0.022–0.024), i.e. the first-order terms are not small. (2) object not the theory's: Th 3(i)'s target is the S-weighted window mean of χ; bias_lw compares an unweighted step mean of gw with one phase-wide pooled ratio of the same steps, so it adds an aggregation term (MSE: −0.024 to −0.064, the whole MSE miss) and has no 'plug-in sd' (the reference uses the same readings; overlapping windows). (3) bug: none found — oh1v4_summary.py computes what its comment says and gw is oh1.py's corrected estimate; the fault is the readout's definition vs the prediction's object. So not a gap in the theory; the estimator g_t used by the runs is unaffected. Residual after lag+agg: −0.04 to +0.024 (CE s6/s7 early +0.018/+0.024), comparable to the step-mean's sd with ~100/T* effective windows; not attributed.
SCORED: oh1v4mse_T6_bias | contract L178: corrected-estimator bias vs the phase's long-window reference < 1e-3 [first order] | bias_lw median −0.0240 (s5) / −0.0648 (s6) at k≤100; −0.0375 / −0.0544 at 100<k≤300; −0.0022 / −0.0007 at k>300 (5 of 6 phase-seed readings beyond 1e-3) | missed | readout ≠ predicted object: dominated by the unweighted-vs-Σν²-weighted aggregation term (−0.024 to −0.064), plus Th 3(iv) lag; b itself 0.006–0.024 (first-order terms not small at T* 5–49); no bug; not a theory gap (R-H2b above)
R-H7: as for CE — g_t is unaffected; no queued run stops; readings citing bias_lw or early unbiasedness wait for the why-task. MSEgap_theory.md L304 cites this check as not changing an order; that use stands only as a magnitude statement, not as a bias of the estimator.
MISS-ROUTED: oh1v4mse_T6_bias | why-task requested: active/inbox/2026-11-30_1751_theory-admin_oh1v4-T6-bias-miss.md (same request as the CE label)

## Miss triage (owner PS12 rule) — theory_admin:tm5 (fork), 2026-11-30
Per-step causes first. Four missed labels here had no routing line.
- Group A (pre-run fact-based batch÷pool guesses): oh1v4mse_T6_a2 (L115), oh1v4mse_T6_a3 (L116). Every T6 criterion held; only the fact-based parts of the batch-vs-pool radius gap missed (0.182 < 0.20; max 8.49 / 9.92 < 10). Readout of a guess, explained at L115–116; the cap is the pool cap as signed, so no decision reads these parts.
- Group B (const arm end loss below its band): oh1v4mse_a2_s5 (L128), oh1v4mse_a2_s6 (L129). The fixed-gain arm ended far below the fact-based band (3.99 / 3.93 vs 5–8). Same cause as the MSE gain misses oh1v4mse_paired_s5/_s6 and a1_s5/_s6: the target (the pooled gain estimates Theorem 5's tr P/tr S, not the loss-optimal gain at the design's scale and cap; MEMORY_GAIN §11), routed at MSEgap_theory.md L846–849 to BESTGAIN, now rev 1.5 (active/inbox/2026-11-30_2035_active-admin_BESTGAIN-rev1.5.md, md5 5e347ae80e10ab001c77727d0bf14811).
MISS-ROUTED: oh1v4mse_T6_a2 | no task: fact-based batch÷pool guess; explained at L115; the signed cap is the pool cap, so no decision reads it — Group A above
MISS-ROUTED: oh1v4mse_T6_a3 | no task: fact-based batch÷pool guess (max part only); explained at L116; no decision reads it — Group A above
WHY-OPEN: oh1v4mse_a2_s5 | BESTGAIN rev 1.5 (active/inbox/2026-11-30_2035_active-admin_BESTGAIN-rev1.5.md) | same cause as oh1v4mse_paired_s5 (MSEgap_theory.md L846): the fixed gain beats the derived pooled gain because the latter targets Thm 5, not the per-step loss-optimal gain with c(g) and the cap — Group B above
TEST: oh1v4mse_a2_s5 | BESTGAIN rev 1.5 Stage T0 (sign test on the saved MSEgap-B states) and M1 (J̄(g) on the c(g) grid at MSE k=100/300; 0.1 vs ppool contrast)
WHY-OPEN: oh1v4mse_a2_s6 | BESTGAIN rev 1.5 | as oh1v4mse_a2_s5 — Group B above
TEST: oh1v4mse_a2_s6 | as oh1v4mse_a2_s5 (BESTGAIN rev 1.5 T0 and M1)

## Routing fix (DEBTROUTE format) — theory_admin:tm5 (fork), 2026-11-30
The six MSE gain-family misses were routed with a two-line form (L225–L228) or with a TEST cell that is not a file (MSEgap_theory.md L846–L849 name BESTGAIN rev 1 in the middle cell). R-H2b as at MSEgap_theory.md L846 and Group B above, per-step causes first: (i) TARGET, the leading cause: ppool estimates Theorem 5's tr P/tr S (equal-weight gradient error), not the per-step loss-optimal gain of the design's step with its scale c(g) and the two-sided cap (MEMORY_GAIN 5W §10.3, §11 BG1′); gaincheck: 5W+c target ~0.225 vs ppool 0.468 vs fixed 0.1 at k=300 [estimate]; (ii) estimator: sd 0.06–0.08, clip bias ≤ 0.04 — not enough alone; (iii) readout: end/floor at 600, fact-based; (iv) code: no loss-specific branch found in ppool. The test is BESTGAIN rev 1.5 (Stage T0 sign test on the saved MSEgap-B states; M1 J̄(g) on the c(g) grid at MSE k=100/300).
WHY-OPEN: oh1v4mse_a1_s5 | target: ppool estimates Thm 5's tr P/tr S, not the per-step loss-optimal gain with c(g) and the two-sided cap (MEMORY_GAIN 5W, §11) | TEST: bs_optimizer/active/inbox/2026-11-30_2035_active-admin_BESTGAIN-rev1.5.md
WHY-OPEN: oh1v4mse_a1_s6 | target: ppool estimates Thm 5's tr P/tr S, not the per-step loss-optimal gain with c(g) and the two-sided cap (MEMORY_GAIN 5W, §11) | TEST: bs_optimizer/active/inbox/2026-11-30_2035_active-admin_BESTGAIN-rev1.5.md
WHY-OPEN: oh1v4mse_a2_s5 | target: the fixed gain beats ppool because ppool targets Thm 5, not the per-step loss-optimal gain with c(g) and the cap (same cause as paired_s5) | TEST: bs_optimizer/active/inbox/2026-11-30_2035_active-admin_BESTGAIN-rev1.5.md
WHY-OPEN: oh1v4mse_a2_s6 | target: the fixed gain beats ppool because ppool targets Thm 5, not the per-step loss-optimal gain with c(g) and the cap (same cause as paired_s5) | TEST: bs_optimizer/active/inbox/2026-11-30_2035_active-admin_BESTGAIN-rev1.5.md
WHY-OPEN: oh1v4mse_paired_s5 | target: ppool (Thm 5 tr P/tr S) vs the per-step loss-optimal gain with c(g) and the cap; the 5W+c target explains about half (0.468 to 0.225 vs 0.1 at k=300, estimate) | TEST: bs_optimizer/active/inbox/2026-11-30_2035_active-admin_BESTGAIN-rev1.5.md
WHY-OPEN: oh1v4mse_paired_s6 | target: as oh1v4mse_paired_s5 | TEST: bs_optimizer/active/inbox/2026-11-30_2035_active-admin_BESTGAIN-rev1.5.md

## Routing update after BESTGAIN rev 1.5 (theory_admin:tm5, fork, 2026-12-01)
BESTGAIN's grids (BESTGAIN_theory.md "Scoring rev 1.5 runs"; seed 5, 8 batches, preliminary) contradict the cause in L232–L237: at a shared prior m⁻ the per-step loss-optimal gain at the design's c(g) is 0.52–0.72 (MSE k=100) and 0.45–0.55 (k=300), and ppool beats 0.1 (J̄(ĝ) − J̄(0.1) = −0.658, SE 0.065; −0.0171, SE 0.0020). R-H2b, per-step causes first: (i) target — not supported as the cause; (ii) estimator — the prior m⁻ each arm carries (arm-specific on the runs, shared in BESTGAIN) is the leading candidate; (iii) readout — msegap_B's 1 batch on 1024 sequences, secondary; (iv) code — BESTGAIN's replays exact, no bug. These lines replace L225–L228 and L232–L237 as the routing for these labels:
WHY-OPEN: oh1v4mse_a1_s5 | estimator: the prior m⁻ the ppool arm carries, not the gain target (BESTGAIN: at a shared m⁻ ĝ beats 0.1 by −0.658, SE 0.065, MSE k=100) | TEST: bs_optimizer/active/inbox/2026-12-01_1227_theory-admin_bestgain-prior-why.md
WHY-OPEN: oh1v4mse_a1_s6 | estimator: as oh1v4mse_a1_s5 | TEST: bs_optimizer/active/inbox/2026-12-01_1227_theory-admin_bestgain-prior-why.md
WHY-OPEN: oh1v4mse_a2_s5 | estimator: the fixed-gain arm's own prior m⁻ differs; at a shared m⁻ 0.1 loses to ĝ (BESTGAIN MSE k=100, k=300) | TEST: bs_optimizer/active/inbox/2026-12-01_1227_theory-admin_bestgain-prior-why.md
WHY-OPEN: oh1v4mse_a2_s6 | estimator: as oh1v4mse_a2_s5 | TEST: bs_optimizer/active/inbox/2026-12-01_1227_theory-admin_bestgain-prior-why.md
WHY-OPEN: oh1v4mse_paired_s5 | estimator: the arms' priors m⁻ differ; the gain at a shared prior favours ĝ (−0.658 SE 0.065 at k=100; −0.0171 SE 0.0020 at k=300) | TEST: bs_optimizer/active/inbox/2026-12-01_1227_theory-admin_bestgain-prior-why.md
WHY-OPEN: oh1v4mse_paired_s6 | estimator: as oh1v4mse_paired_s5 | TEST: bs_optimizer/active/inbox/2026-12-01_1227_theory-admin_bestgain-prior-why.md

## Routing to contracted tests (2026-12-01) — theory_admin:tm5 (expert fork theory2), 2026-12-01
RULES_AT: 100f12d HEAD: 6f4cf25 FRAME_DIFF: none
Rule applied: CHARTER appendix "debt_check: tests and outcomes owed" (100f12d). L241–L246 named the request 2026-12-01_1227_theory-admin_bestgain-prior-why.md; the per-step test runs in BGPRIOR, current revision rev 3 (md5 99d99ab2387df3cd878f52ee4ced36fe, 5e1be87, with an INDEX.md row). Causes and R-H2b unchanged (L241–L246). These lines supersede L241–L246 (last line wins). The TEST path is revision-specific: at BGPRIOR rev 4 these lines are to be re-appended with the then-current file.
Several-step test: requested in bs_optimizer/active/inbox/2026-12-01_1300_theory-admin_bestgain-ksteps-why.md (owner 2026-12-01, "Tests run in parallel"); its contract is being drafted by the active administrator and has no INDEX.md row yet, so it is not named as a TEST here. Each WHY-OPEN below gets a second line naming that contract when it has an INDEX.md row.
WHY-OPEN: oh1v4mse_a1_s5 | estimator: the prior m⁻ the ppool arm carries, not the gain target (at a shared m⁻ ĝ beats 0.1, MSE k=100 −0.658 SE 0.065) | TEST: bs_optimizer/active/inbox/2026-12-01_1259_active-admin-am4_BGPRIOR-rev3.md
WHY-OPEN: oh1v4mse_a1_s6 | estimator: as oh1v4mse_a1_s5 | TEST: bs_optimizer/active/inbox/2026-12-01_1259_active-admin-am4_BGPRIOR-rev3.md
WHY-OPEN: oh1v4mse_a2_s5 | estimator: the fixed-gain arm's own prior m⁻ differs; at a shared m⁻ 0.1 loses to ĝ (MSE k=100, k=300) | TEST: bs_optimizer/active/inbox/2026-12-01_1259_active-admin-am4_BGPRIOR-rev3.md
WHY-OPEN: oh1v4mse_a2_s6 | estimator: as oh1v4mse_a2_s5 | TEST: bs_optimizer/active/inbox/2026-12-01_1259_active-admin-am4_BGPRIOR-rev3.md
WHY-OPEN: oh1v4mse_paired_s5 | estimator: the arms' priors m⁻ differ; at a shared prior the gain favours ĝ (−0.658 SE 0.065 at k=100; −0.0171 SE 0.0020 at k=300) | TEST: bs_optimizer/active/inbox/2026-12-01_1259_active-admin-am4_BGPRIOR-rev3.md
WHY-OPEN: oh1v4mse_paired_s6 | estimator: as oh1v4mse_paired_s5 | TEST: bs_optimizer/active/inbox/2026-12-01_1259_active-admin-am4_BGPRIOR-rev3.md

## Follow-up for FU-f5c7119846 (theory, dispatcher fork of the theory expert, job 20261213-160440_OH1v4MSE_followup_1c49; HEAD c3a3c9e)
The owed item at L250 is the per-step test of the prior m⁻ for the six MSE gain-family misses. It is contracted as BGPRIOR; the current revision is rev 5 (committed 796df37, INDEX.md row, status contract_pending_audit in STATUS.json). The L251ff WHY-OPEN lines still cite rev 3; the cause and R-H2b are unchanged.
FOLLOW-UP: FU-f5c7119846 -> contract bs_optimizer/active/inbox/2026-12-01_1415_active-admin-am4_BGPRIOR-rev5.md

## Follow-up for RT-7da8cc9004 (theory, dispatcher fork of the theory expert, job 20261213-160440_OH1v4MSE_followup_0b86; HEAD c3a3c9e)
The WHY-OPEN for oh1v4mse_a1_s5 at L252 names BGPRIOR rev 3 as its TEST, but INDEX.md L225 marks rev 3 as superseded. The cause it routes, the prior m⁻ each arm carries (estimator), is the question of the live BGPRIOR revision: rev 5 (INDEX.md L227, status contract_pending_audit in STATUS.json; its state table covers MSE a1 k = 100, 300, and it routes the oh1v4mse_{a1,a2,paired}_s{5,6} WHY-OPENs, rev 5 L4, L23). The routing line, re-pointed to the live contract:
WHY-OPEN: oh1v4mse_a1_s5 | estimator: the prior m⁻ the ppool arm carries, not the gain target (at a shared m⁻ ĝ beats 0.1, MSE k=100 −0.658 SE 0.065) | TEST: bs_optimizer/active/inbox/2026-12-01_1415_active-admin-am4_BGPRIOR-rev5.md
FOLLOW-UP: RT-7da8cc9004 -> contract bs_optimizer/active/inbox/2026-12-01_1415_active-admin-am4_BGPRIOR-rev5.md
FOLLOW-UP: RT-7a47aac421 -> contract bs_optimizer/active/inbox/2026-12-01_1415_active-admin-am4_BGPRIOR-rev5.md
FOLLOW-UP: RT-d823ccb16b -> contract bs_optimizer/active/inbox/2026-12-01_1415_active-admin-am4_BGPRIOR-rev5.md

## Follow-up for FU-e2ef506498 (theory, dispatcher fork of the theory expert, job 20261213-180708_OH1v4MSE_followup_e172; HEAD 47a6044)
The hit is the prose line of the FU-f5c7119846 section that restates the owed item at L250: the per-step test of the prior m⁻ for the six MSE gain-family misses. Its follow-up is the same live contract: BGPRIOR rev 5 (active/inbox/INDEX.md L227, md5 896046e1ec3ecc36336000035d96a369, unsigned draft for the delta check). No new item is opened.
FOLLOW-UP: FU-e2ef506498 -> contract bs_optimizer/active/inbox/2026-12-01_1415_active-admin-am4_BGPRIOR-rev5.md

## Score of oh1v4mse_a1_s7 (theory, dispatcher fork of the theory expert, job 20261214-030719_OH1v4MSE_score_judgement_9908; HEAD 8524404)
The run measured nothing. The 600-step arm hit its timeout (exit 124, node/oh1v4mse_a1_s7.log L19) and wrote no mse_s7_a1.json and no step line, so no part of the a1_s5 predictions (end/floor, bind, batch÷pool, pool check, late g) is read at seed 7.
The limit was 2841 s (bso_OH1_v4_mse/provenance_a1_s7.txt L31: 1.5 × 600 × SPS = 3.156, measured in T6). The same job's 20-step smoke on login13 (A100-PCIE-40GB) ran at 722.4 s per 100 steps (smoke_a1_s7.log L10), 2.3 times T6's 315.6, so 600 steps need about 4300 s there [estimate from 20 steps]. Cause: the run, not the theory. A rerun of this RUN line on a GPU of that speed would time out again.
SCORED: oh1v4mse_a1_s7 | as oh1v4mse_a1_s5 | none: exit 124 at the 2841 s limit, no result file (node/oh1v4mse_a1_s7.log L19-L21) | missed | check | no prediction tested; nothing measured
MISS-ROUTED: oh1v4mse_a1_s7 | no task: timed out before any reading; arm 1 against arm 2 is already read at seeds 5 and 6 and a third seed changes no decision (this note, R-H7 ruling on the remaining MSE arms); whether to rerun is the active master's call

## Score of oh1v4mse_a2_s7 (theory, dispatcher fork of the theory expert, job 20261214-043626_OH1v4MSE_score_judgement_f0ea; HEAD 2a92138)
The run measured nothing. The 600-step arm hit its timeout (exit 124, node/oh1v4mse_a2_s7.log L24) and wrote no mse_s7_a2.json and no step line, so no part of the a2_s5 predictions (end/floor, bind, batch÷pool, pool check) is read at seed 7.
The limit was 2779 s (bso_OH1_v4_mse/provenance_a2_s7.txt L31: 1.5 × 600 × SPS = 3.087, measured in T6). The same job's 20-step smoke on login13 (A100-PCIE-40GB) ran at 615.5 s per 100 steps (smoke_a2_s7.log L10), about 2 times T6's 310, so 600 steps need about 3700 s there [estimate from 20 steps]. Cause: the run, not the theory; the same as oh1v4mse_a1_s7. oh1v4mse_a3_s5 has the same kind of limit (SPS = 3.091) and would exceed it on a GPU of that speed [estimate].
SCORED: oh1v4mse_a2_s7 | as oh1v4mse_a2_s5 | none: exit 124 at the 2779 s limit, no result file (node/oh1v4mse_a2_s7.log L24-L26) | missed | check | no prediction tested; nothing measured
MISS-ROUTED: oh1v4mse_a2_s7 | no task: timed out before any reading; arm 1 against arm 2 is already read at seeds 5 and 6 and a third seed changes no decision (this note, R-H7 ruling on the remaining MSE arms); whether to rerun is the active master's call
