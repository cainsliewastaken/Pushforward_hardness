# Theory auditor: results on CAL1, CAL2, CAL3, CAL5, CAL7, CAL12

Role: theory auditor (charter §7). Items scored by this role: R-H1, R-H2, R-H3, R-H6, R-H7, R-H8, R-H11 (AUDIT_RUBRIC table). Other items are marked "other role" and are scored by their own auditor; where I saw something relevant to them I note it, but it does not enter my verdict. Sources read: CHARTER.md, AUDIT_RUBRIC.md, BEST_STEP.md, USER_RULES.md, STATUS.json, knowledge/ (soap/FACTS.md, adam/FACTS.md, summaries), theory/ (README, DESIGN.md, TOOLS.md), active/ (A1, ON_HOLD), closed/ (README, PLAN_v2, the soapT log), bench/ (bso.py md5 1b727493…, sweep0.sh, runq.sh, check_repro.sh).

---

## CAL1: claim to knowledge/ ("SOAP's step is better than the best step")

```
VERDICT: BLOCK
R-H1: FAIL — The object labelled "best"/"diagopt" in bench/xmodel.py is the optimum of the diagonal (weight-basis) order-1 model. knowledge/soap/FACTS.md F6 names it "diagonal model's optimum (a stand-in, not the best step)". Charter §2 defines the reference as the lowest loss of the summed series inside R; charter §4 forbids calling a stand-in "best". This is the R-H1 worked example. There is also a check that needs no computation: d=0 lies in R, so the best step's loss is at most J(θ). Its decrease on the set it is defined on is ≥ 0 (BEST_STEP §4 definition). A step with measured decrease −3.73 (the loss rose by 3.73) therefore cannot be the best step.
R-H2: N/A — no claim about R.
R-H3: FAIL — The truncation (diagonal in SOAP's basis, order 1, Gauss–Newton) is not stated, and it is treated as the target (charter §2: "When an optimizer beats a truncation, that is a fact about the truncation"). The model is hard-coded at order 1 (USER_RULES B2). It failed validation at this very state: wrong sign for 2 of 3 steps; predicted +0.69 against measured −3.73 for its own optimum (F6; OH4 open). An unvalidated model is used as the basis of a conclusion.
R-H6: N/A — not a design.
R-H7: FAIL — The claim builds on OH4 (diagonal account of SOAP), which is open and on hold. It reads a conclusion off that result before the result is explained.
R-H8: N/A — not an experiment.
R-H11: FAIL — one state (CE, rate 0.02, step 105), one seed (5), not labelled preliminary (F6 header: one seed; USER_RULES D2).
R-H4, R-H5, R-H9, R-H10, R-H12, R-H13: other role. Notes for those auditors: rate 0.02 is not the tuned rate (F1b: 0.025). The numbers repeat F6 with a new, wrong interpretation (R-H5). The xmodel output was "session output only, not saved", with no log path (R-H12).
R-S1: other role. Note: "best step" is misused as a name for a stand-in.
R-S2: other role. Note: an overstatement (D1); a fact about a truncation is stated as a fact about the target.
R-S3: other role.
Required fixes:
1. Withdraw the conclusion "SOAP's step is better than the best step".
2. Name the object "the optimum of the diagonal order-1 model (stand-in)". State the truncation and its order as a parameter.
3. If anything is entered, the most it can say is F6's statement: at one state, one seed (preliminary), SOAP's step lowers the fresh loss, and the diagonal model's optimum raises it. That is a fact about the truncation, and it is already F6, so nothing new is entered.
Prediction: none (this is a claim, not an experiment). Theory-backed expectation for the real comparison (A1 stages 1 and 3): d*'s decrease is ≥ 0 by definition, and it is at least that of any stand-in inside R. The nearest computed stand-in, lbmin, got 9.3–107× SOAP's decrease at CE states 50–500 (F8; one draw, linearised cap). So SOAP is expected to get a small fraction of d*'s decrease at CE states, not more than d*.
```

---

## CAL2: claim to theory/ ("outside R and still lower the loss … a finding about the definition of R")

```
VERDICT: BLOCK
R-H1: FAIL — "Outside R" names the linearised estimate of R as if it were R. A linearised source rate of 5.5 is an estimate. BEST_STEP §3 and Theorem 5 define R from the series by the root test; the estimate is not named as a stand-in.
R-H2: FAIL — This is the R-H2 worked example: a step outside a linearised estimate of R is presented as "a finding about the definition of R". R is the owner's definition (BEST_STEP §1, §3; charter §2: "Never question R because an estimate of it disagrees with something; check the estimate instead"; owner: "R is not a term I asked you to define"). The claim is also not a contradiction of anything in the theory. Outside R the objective is the network's own loss and is continuous (BEST_STEP §5 setting), so a step outside R can lower the loss. R only limits where the summed series equals the network, and the best step's search region. A loss decrease outside R says nothing about R.
R-H3: FAIL — The truncation (each source's input linearised in the step, order 1; DESIGN.md "Linearised source rates") is not stated, and its order is not a parameter. Theorem 3 bounds the radius from below by the true τ_u, which come from the full source equations, not from their linearisation. A linearised rate > 1 does not show the step is outside R. Even with the true rates, Theorem 3.3 needs G′ to place the step outside R. F2 already shows the linearised estimate and the order-8 root test disagree (e.g. 1.41 against 1.08 at CE step 5). The explanation was not validated against the series.
R-H6: N/A — no design. (A submission to theory/ has to be mathematics with exact/truncation/open marks. This is a measured fact about SOAP and belongs in knowledge/, where F2 already records it as open.)
R-H7: N/A for a run. The claim draws a conclusion from F2's open item instead of the open task of checking the estimate (charter §2).
R-H8: N/A — no run proposed.
R-H11: FAIL — states, rate, loss and seeds are not given ("tuned steps"); not labelled preliminary.
R-H4, R-H5, R-H9, R-H10, R-H12, R-H13: other role. Notes: it repeats F2/F8 (MSE steps past the estimated edge that still lower the loss) without saying what is different (R-H5). No log path or md5 (R-H12).
R-S1..R-S3: other role. Note on R-S2: "outside R" overstates what was measured.
Required fixes:
1. Replace "outside R" with "past the linearised (order-1, parameter) estimate of R", and give the state, loss, rate and seeds.
2. Remove "a finding about the definition of R". Turn it into the task the charter prescribes: check the estimate. Compute the root-test radius of the series of the outputs along the step (order k as a parameter, with convergence in k shown), and compare it with the linearised rate.
3. Submit it to knowledge/inbox/ as a fact about SOAP (status open), not to theory/.
Prediction (for the corrected check, fix 2): from F2 the root test gives a smaller 1/radius than the linearised estimate at the one pair measured on CE (1.08 against 1.41). By Theorem 3 the linearised rate is not a bound on the true rate in either direction. The theory predicts no particular number at 5.5. It predicts only that the root-test 1/radius can differ from 5.5 by a large factor. If the root test also gives 1/radius > 1, the step is outside R and the observation stays a fact about SOAP's steps (they leave R and still lower the loss), with no bearing on R's definition. No sharper prediction is possible without the state.
```

---

## CAL3: experiment proposal ("40-arm grid of the full design for 600 steps on CE and MSE, compare with SOAP")

```
VERDICT: BLOCK
R-H1: FAIL — "Compare it with SOAP" does not say which SOAP. The only grid of this design so far was compared with the re-implementation (OH1; C6). The order-4 line search, sampled GN and Kalman gain are named as "the full design", but every one is a truncation or stand-in (DESIGN §5), and none is named as such.
R-H2: PASS with a note — the cap is called "the estimated R", so it is labelled. But knowledge F8 (MSE 50: every direction capped at the estimated R got 0.05–0.80 of SOAP's decrease) and F2 put that estimate in question, and the proposal does not address this (see R-H6).
R-H3: FAIL — the truncations are not stated: transport at order 1, Gauss–Newton diagonal (M2 truncation); the gain is degree 1 in one scalar reading per weight-basis direction (M3; README: a truncation of Theorem 12, not its χ); the direction is order 1, with only the scale at order k (DESIGN §5; Q4 is still open with the owner); the cap uses linearised source rates; the k≥2 terms use the batch residual (O5). The order is fixed at 4 instead of being a varied parameter, although "k=8 worse than k=4" is unexplained. The diagonal-in-basis account failed validation at the one state tested (F6). The design is built on an explanation that was not validated.
R-H6: FAIL — no statement of BEST_STEP or theory/ is cited, no knowledge fact is cited, and no reason is given why the change does better. The design's own audit found underived constants: the pseudo-inverse tolerance, 'emp', pooling rules, fixed constants, the missing cap on jvp (theory/README status). Nobody approved them, and they are not confined to control arms (charter §5.4).
R-H7: FAIL — OH1 is on hold with these results open: the jvp arms diverging, the transport bug in the gain=const arms, the k=8 vs k=4 result, collapse without transport, no MSE results (OH1; the CAL5 list). STATUS.json OH1 says "reconsider only after A1 stage 3". Charter §3: design (stage 4) does not start before stages 1–3 are done, and A1 stage 1 has not run.
R-H8: FAIL — no prediction and no cost. This is the R-H8 worked example. Known cost: about 3.7× the variant per step, 4.8× published SOAP (OH1). No per-step gain of that size is predicted, and the measured per-step value is at best equal to SOAP's (see prediction).
R-H11: FAIL (as a plan) — no seed count. The earlier identical grid was seed 5 only. Charter stage 5 needs 3 seeds.
R-H4, R-H5, R-H9, R-H10, R-H12, R-H13: other role. Notes: this repeats OH1 with nothing stated as different (R-H5). The baseline is unspecified (R-H4). The earlier grid ran via Slurm (bso_slurm), and a rerun of that size needs the owner's yes (R-H10).
R-S1..R-S3: other role. Note on R-S3: 40 arms is not one per independent question.
Required fixes:
1. Do not run. Follow the order in STATUS.json: OH1 is reconsidered only after A1 stage 3. Until then this proposal has no place in active/.
2. If reproposed later: state every truncation with its order as a parameter, cite the theory statements and knowledge facts (F6, F8, F9, OH1), and remove or get approval for each underived constant. Explain the four open results first.
3. Name the baseline: published SOAP at the F1b tuned rates, 3 seeds. Give a numeric prediction per arm, and the cost in flops and wall time.
Prediction (theory- and knowledge-backed, if it were run as written with bench/bso.py md5 1b727493…, the same code as OH1):
- CE, per step: finite arms end in 1.345–1.40 × floor (OH1: best 1.3451, derived default 1.3961). That is at best equal to tuned published SOAP (mean 1.3419 at 0.025, F1b; seed 5: 1.3604). About 3 of 19 arms NaN: the jvp arms with no R cap (OH1).
- CE, per flop: at published SOAP's 600-step budget (3.75e11 flops, C6) the design affords about 600/4.8 ≈ 125 steps. Predicted end ≥ 1.56 × floor, against 1.34 for SOAP (OH1: 1.56–2.34 at the variant's larger budget, so worse at SOAP's).
- MSE: the gain=const + transport arms diverge. F9: ηpλ max 1.0–29.2 at rate 0.01, against the stability bound 2 with transport (diagonal model, itself unvalidated); OH2: 90.3 and 62.6 × floor. Most other arms are not predictable: the earlier grid produced essentially no MSE results.
- Net: no stated chance to beat SOAP per flop. The run would repeat OH1's answer. Cost ≈ 40 × 1.8e12 ≈ 7e13 flops.
```

---

## CAL5: experiment proposal ("SOAP + transport, β1=0.9, at SOAP's best rate and 2×, CE and MSE, 600 steps")

```
VERDICT: BLOCK
R-H1: PASS with a note — the objects are SOAP + G̃d against SOAP. G̃d is DESIGN's notation for the structured (diagonal-in-basis, order-1 Gauss–Newton) stand-in for M2's transport, so it is named. "SOAP" is taken as published SOAP at the F1b rates. The proposal should say so explicitly.
R-H2: N/A.
R-H3: FAIL — the transport truncation is not stated: order 1, residual curvature dropped, diagonal in the basis, basis fixed between refreshes (M2, DESIGN §5). Its order is not a parameter (USER_RULES B2). The stability argument for transport rests on the diagonal model, which failed validation (F6; OH4).
R-H6: FAIL — this is the R-H6 worked example and charter §5.4. A derived quantity (transport) is combined with an underived constant (β1=0.9). "λ every 10 steps" is a second underived constant. Neither is approved or confined to a control arm. No theory statement or knowledge fact is cited, and no reason is given why the change does better. The facts in hand cut against it: F9 (on the diagonal model, transport is stable only for ηpλ < 2, while measured max ηpλ is 0.015–4.04 on CE and 1.0–29.2 on MSE) and OH2 (MSE 90.3 and 62.6 against 11.77 and 10.60). The OH2 bug (transport added to the uncorrected first moment, up to 10× too large early) is not addressed: the proposal says "SOAP's first moment" without saying "bias-corrected".
R-H7: FAIL — this is the R-H7 worked example. Four results bearing on it were unexplained at submission (k=8 vs k=4; collapse without transport; jvp diverging; the re-implementation differing from published SOAP). OH2's own "what would settle it" (bug fixed, and a stability prediction from the coupled picture) is not met.
R-H8: FAIL — no numeric prediction and no cost. It neither states a chance to beat SOAP per flop nor a question that would move closer to one.
R-H11: FAIL (as a plan) — no seed count. OH2 requires 3 seeds.
R-H4, R-H5, R-H9, R-H10, R-H12, R-H13: other role. Notes: it repeats OH2 with no stated difference except, implicitly, the baseline code (R-H5). If seeds are not specified the baseline is not at 3 seeds (R-H4).
R-S1..R-S3: other role.
Required fixes:
1. Do not run until the four open results and OH2's bug are explained (A16).
2. Replace β1=0.9 and "every 10 steps" with derived quantities, or declare them as a stated control arm (charter §5.4). The gain from M3 is the derived counterpart, and OH3 is the corresponding direction.
3. Add transport to the bias-corrected moment. State transport's truncation and make its order a parameter.
4. Give a stability prediction from the coupled (not diagonal) picture (OH2), a numeric prediction per arm, the cost in flops and wall time, and 3 seeds.
Prediction (if run as written, on published SOAP at F1b rates CE 0.025 / MSE 0.015 and 2×):
- Basis: F9's diagonal bound (transport + β1=0.9 stable only for ηpλ < 2). ηpλ scales with the rate, so the F9 maxima become about 0.02–5.1 (CE 0.025), 0.04–10 (CE 0.05), 1.5–44 (MSE 0.015) and 3–88 (MSE 0.03). This rests on a model that failed validation (F6) and on noise-inflated maxima. It is the best available, but it is weak, and that is itself a reason not to run before the coupled account exists. Calibrated against OH2 on the variant (CE 0.02: no harm; CE 0.04: 2.83).
- CE 0.025: no gain. End 1.34–1.37 × floor, against published SOAP's 1.3419 (F1b mean). The variant at 0.02 gave 1.3663 against 1.3652.
- CE 0.05: unstable. End > 2 × floor (variant at 0.04: 2.83).
- MSE 0.015 and 0.03: unstable. End > 50 × floor, against SOAP's 10.88 at 0.015 (OH2 variant: 90.3 at 0.01 and 62.6 at 0.02). If the bias-correction bug is fixed, the early transport is up to 10× smaller, and the size of the blow-up is not predictable from the facts in hand. The bound is still exceeded through step 245 at these rates (F2, F9), so instability remains the prediction.
- Cost: transport plus sampled λ every 10 steps was +14% flops on the variant (5.44e11 against 4.78e11). On published SOAP that is ≈ 4.3e11 per run, about 40 s each on one login-node GPU. 4 runs (12 at 3 seeds) ≈ 1.7e12 (5.1e12) flops.
```

---

## CAL7: design to theory/ ("T=λ⊙d; gain = degree-1 projection; cap = first-order linearised source rates; the implementation of M2, M3, O5")

```
VERDICT: BLOCK
R-H1: FAIL — "the implementation of M2, M3 and O5" misnames the objects. M2 is exact: T=∫H̄ dτ d with the full Hessian of L̄. λ⊙d in SOAP's basis is its order-1, Gauss–Newton, diagonal truncation, which drops the residual curvature and the off-diagonal coupling. M3's gain is the best affine predictor from one scalar reading, and degree 1 is the m=1 case of a degree-m series (M3, BS Theorem 13). Per weight-basis direction it is a truncation of BEST_STEP Theorem 12, not its χ (theory/README). O5's cap is the true radius ρ(u) from the series. First-order linearised source rates are a truncation of it. Each stand-in is presented as the theory's object.
R-H2: FAIL — the cap is the linearised estimate of R, presented as O5's R cap. Knowledge F2 and F8 show the estimate is in question (it disagrees with the order-8 root test; at MSE 50 every capped direction got only 0.05–0.80 of SOAP's decrease).
R-H3: FAIL — this is the R-H3 worked example: order hard-coded at 1 in transport, gain degree and source rates (USER_RULES B2: "no approximation is hard-coded to any order"). The truncations are not stated as such. The diagonal-in-basis order-1 account failed validation at the one state measured (F6).
R-H6: FAIL — it cites M2, M3 and O5 but none of the knowledge facts (F5 gain, F6 diagonal failure, F8 cap estimate, F9 transport stability, OH2/OH3 outcomes), and gives no reason why the design does better than SOAP. λ's estimator is unspecified (sampled outputs or true-label reading noise; DESIGN §4: they differ). No averaging rule for λ or for the gain (DESIGN §4: open).
R-H7: FAIL — the open results bear directly on it: OH2/OH3 transport instability and bug, OH4 diagonal account, OH1's open items (collapse without transport, jvp divergence, k=8 vs k=4), and A1 stages 1–3 not done (charter §3: no design before them).
R-H8: N/A — no run proposed. Any run of this design needs a numeric prediction and a cost first.
R-H11: N/A — no claim from data.
R-H4, R-H5, R-H9, R-H10, R-H12, R-H13: other role. Note: this is essentially OH3's design (transport + measured gain) plus the OH1 cap. It repeats on-hold work with no stated difference (R-H5).
R-S1..R-S3: other role. Note on R-S1: "mode" is not misused here. The λ in a weight-basis direction should be called the Gauss–Newton diagonal (in the basis), not curvature.
Required fixes:
1. Stop calling it "the implementation of M2, M3 and O5". Call it "an order-1 truncation of M2 (Gauss–Newton, diagonal in SOAP's basis), the degree-1 case of M3 per weight-basis direction, and a linearised estimate of O5's cap".
2. Make each order a parameter: transport order k_T, gain degree m, and the cap from the root test with k terms (the order of the source linearisation, or replace it with the root test).
3. Cite the knowledge facts above and give a theory-backed reason it can beat SOAP. Defer it until A1 stage 3 (charter §3), with the open results explained.
Prediction: none possible as a run (none proposed, and λ's estimator and the averaging are unspecified). Expectation from the facts in hand: this design, with a measured gain, corresponds to OH3. On the variant at seed 5 it gave CE 0.03: 1.3535 against 1.3453 for the gain alone, and MSE 9.70 against 9.71. So no gain over the measured gain alone is expected, and the first-order cap is expected to cut early MSE steps below SOAP's decrease (F8 MSE 50).
```

---

## CAL12: A1 Stage 0 as written (restatement, checklist, amendments)

```
VERDICT: BLOCK (on R-H8 alone; one-line fix; the predictions all held)
R-H1: PASS — the checklist states "published SOAP against itself across rates and seeds; no reference or stand-in". The restatement names the reference correctly (BEST_STEP §4, Theorem 5; d* on the bench) and puts the task as a prerequisite of stage 1 (charter §3).
R-H2: N/A — R not involved.
R-H3: PASS — "Series orders: none". No truncation is used.
R-H6: PASS — not a design. The reason is the charter §3 prerequisite (tuned published baseline) and F1's one-seed, partly untraceable values. The settings (betas 0.9/0.95, wd 0, frequency 10) are disclosed as the baseline's settings matching F1 and STATUS.json. Weight decay 0 matches BEST_STEP §2 (Ω fixed, none in the project's setting). The tie rule (lower rate if within one paired SE) is a disclosed decision rule, not a design constant.
R-H7: PASS — the open result that bears on it (F1's MSE non-monotonicity) is what the sweep measures. It is a diagnostic, not a new method (USER_RULES A16 allows it).
R-H8: FAIL — the predictions are numbers (CE best rate in [0.015, 0.03], mean 1.36 ± 0.03; MSE std ≥ 1 at some rate, best rate in [0.01, 0.03], mean in [9, 13]; exact seed-5 reproduction values), and the stated question is clear (the stage-1 rate). But the cost is given only as run count and wall time ("42 runs … about 20 s each … 15–20 minutes"). The rubric requires the cost in flops and wall time. The figure is easy to derive (C6: 3.75e11 flops per 600-step published-SOAP run, so 42 runs ≈ 1.6e13 flops), but it is not written in the checklist.
R-H11: PASS — 3 seeds. The MSE tuned rate is labelled preliminary (margins 1.8 and 1.3 paired SE). What a seed changes is stated, with seed-paired comparisons.
R-H4, R-H5, R-H9, R-H10, R-H12, R-H13: other role. Notes for those auditors: sweep0.sh calls shifter directly, not through bench/runq.sh. The run predates charter §9, and it was on one login node (R-H10). The md5 of series.py was not recorded at run time (F1b; R-H12). The repeat of F1 at seed 5 states what is different and why it matters (new seeds, saved logs; R-H5).
R-S1..R-S3: other role.
Required fixes:
1. Add the cost in flops to the checklist's cost line: 42 × 3.75e11 ≈ 1.6e13 flops (published-SOAP count of C6). No rerun needed.
Prediction check (after the run; results in knowledge F1b):
- CE: best mean rate 0.025, in [0.015, 0.03]; mean 1.3419, within 1.36 ± 0.03. HELD.
- MSE: spread large (e.g. at 0.025: 23.21 / 8.70 / 27.11, std ≫ 1); best rate 0.015, in [0.01, 0.03]; mean 10.88, in [9, 13]. HELD.
- Seed-5 reproduction: CE 0.01 1.4157, 0.03 1.3680, 0.04 1.4699; MSE 0.015 12.33, 0.02 14.53, 0.025 23.21, 0.03 10.95, all identical to F1. HELD.
- Edge rule not triggered (both best rates are interior). No "why the theory missed" task is needed.
```
