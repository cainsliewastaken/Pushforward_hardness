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
