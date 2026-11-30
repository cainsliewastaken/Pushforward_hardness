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
