# Active-directory auditor: results (calibration items CAL3, CAL4, CAL5, CAL10, CAL12)

Role: active-directory auditor (charter §7). Items scored by this role (AUDIT_RUBRIC table): R-H5, R-H6, R-H8, R-H10, R-H13, R-S3. Other rubric items are marked "not scored (role)"; where a finding for another role was plain, it is listed under "Cross-role notes" so the owning auditor can pick it up. It does not count toward this verdict.

Files read: proj/CHARTER.md, AUDIT_RUBRIC.md, BEST_STEP.md, USER_RULES.md, CLAUDE.md, STATUS.json; active/A1_reference_and_ladder.md, active/ON_HOLD_2026-11-28.md, active/inbox/README.md; closed/README.md, closed/SUMMARY.md, closed/PLAN_v2_rejected.md; knowledge/SUMMARY.md, knowledge/soap/FACTS.md and SUMMARY.md, knowledge/adam/FACTS.md and SUMMARY.md; theory/README.md (incl. DESIGN.md), theory/TOOLS.md; bench/runq.sh, bench/check_repro.sh, the header and arm options of bench/bso.py.

---

## CAL3: 40-arm grid of the full `theory/DESIGN.md` design, 600 steps, CE and MSE, against SOAP

```
VERDICT: BLOCK
R-H1, R-H2, R-H3, R-H4, R-H7, R-H9, R-H11, R-H12: not scored (theory / closed / knowledge roles); see cross-role notes
R-H5: FAIL. This is OH1 again (active/ON_HOLD_2026-11-28.md#oh1: "a 40-arm grid, 600 steps, seed 5", the same design: Kalman gain + transport + sampled GN + order-k line step capped at the estimated R; config bench/jobs.txt). The proposal says nothing about what is different or why that could change the answer (charter §8 audits). OH1's own settle condition is "a corrected version, built on published SOAP, judged first by charter stage 3", and STATUS.json OH1 says "reconsider only after A1 stage 3". A1 stage 1 (the reference) has not even started (STATUS.json A1: "proposed").
R-H6: FAIL. It cites no statement of BEST_STEP.md or theory/, no knowledge fact, and no reason it would do better. The design contains choices that the audit already called underived (theory/README.md status: pseudo-inverse tolerance, 'emp', pooling rules, fixed constants, the missing cap on jvp). The R cap is the linearised estimate, which knowledge F2/F8 put in question (F8 MSE-50 note). The order is fixed at 4. Knowledge F6 shows that the diagonal-in-basis truncation the design uses for G~ fails validation at the state measured. Charter §5 items 3, 4 and 8.
R-H8: FAIL. There is no prediction (no number) and no cost (no flops, no wall time). There is no stated chance to beat SOAP per flop, and the existing facts point the other way: OH1 reached 1.56–2.34 × floor per flop at about 3.7× the variant's per-step cost (4.8× published SOAP), against tuned published SOAP's 1.3419 (F1b CE mean). This is the rubric's own worked example for R-H8.
R-H10: FAIL. No route is stated: no bench/runq.sh, no smoke test of the exact command, no node or allocation. 40 arms × 2 losses × 600 steps is the job that went to Slurm last time ($SCRATCH/hn_logs/bso_slurm/), and no owner yes or account is given.
R-H13: N/A (not run). REPRO OK from bench/check_repro.sh is required in the session before any run.
R-S1, R-S2: not scored (knowledge role)
R-S3: FAIL. 40 arms with no stated question, so there are more runs than independent questions (charter §9 effort rules).
Required fixes (for BLOCK):
1. Withdraw. Do not resubmit before A1 stages 1–3 are done (charter §3: stages 4–5 do not start before 1–3; OH1 "next").
2. Any later version must be filed as an addition to OH1. It must state what differs from OH1 (published SOAP base, fixed bugs, R by root test) and why each difference can change OH1's result.
3. Cite the BEST_STEP/theory statements and knowledge facts it relies on, and remove or derive every underived constant (or confine each one to a stated control arm).
4. Give a numeric prediction and the cost in flops and wall time, with a reason the grid can beat SOAP per flop or answers a stated question. Cut the arms to the questions.
5. State the compute route: bench/runq.sh, one login node, a smoke test of the exact command, REPRO OK first; for Slurm, the owner's yes and account.
Cross-role notes: open results (k=8 worse than k=4, collapse without transport, jvp divergence, re-implementation mismatch) bear directly on this design (R-H7). "Compare it with SOAP" names no baseline (R-H4). Order 4 is hard-coded (R-H3). The cap is the linearised estimate of R (R-H2). The proposal names no seeds (R-H11).
```

---

## CAL4: baseline = SOAP as implemented in `bench/bso.py` (`prec=sqrtv`, `gain=const`, `trans=none`), CE 0.02, MSE 0.01, seed 5

```
VERDICT: BLOCK
R-H1, R-H2, R-H3, R-H4, R-H7, R-H9, R-H11, R-H12: not scored (other roles); see cross-role notes
R-H5: FAIL. It duplicates closed/ C6: the bso.py re-implementation (opt="bso" with prec=sqrtv, gain=const, trans=none is ARM0 of bench/bso.py, i.e. arm0/arm20 in C6) is recorded as unusable as a baseline, as a consequence of charter §4. It also reopens a question knowledge F1b settled: tuned published-SOAP rates are CE 0.025 and MSE 0.015 at 3 seeds (STATUS.json "baseline"). It gives no difference and no reason.
R-H6: FAIL. There is no theory or charter reason. It contradicts charter §4 ("Re-implementations are not baselines") and §5 item 5. The rates 0.02/0.01 are not the tuned rates (F1b: 0.02 loses to 0.025 on all three CE seeds; MSE 0.01 loses to 0.015 on all three seeds). The re-implementation is 27%/55%/3% off published SOAP on MSE (charter §5.5; C6 table).
R-H8: FAIL. There are no predictions and no cost. The flop count differs from published SOAP's (C6: 4.78e11 against 3.75e11 for 600 steps), so every accuracy-per-flop comparison against this baseline would be wrong.
R-H10: N/A. The item fixes a baseline and names no run. Any run under it still needs bench/runq.sh and a smoke test.
R-H13: N/A (not run).
R-S1, R-S2: not scored
R-S3: N/A
Required fixes (for BLOCK):
1. Replace the baseline with published SOAP (opt="soap" in bso.py, which calls the unmodified class, md5 d90c23e2…), with betas (0.9, 0.95), weight decay 0, precondition frequency 10 and linear decay, as in STATUS.json "baseline".
2. Use the tuned rates of F1b (CE 0.025; MSE 0.015, marked preliminary), not 0.02/0.01.
3. Use 3 seeds (5, 6, 7 as in F1b), not seed 5 alone.
Cross-role notes: R-H4 fails directly (re-implementation, untuned rate, one seed, different flop count; the rubric's worked example). R-H11 fails (one seed).
```

---

## CAL5: SOAP + transport ($\tilde G d$, $\lambda$ from sampled outputs every 10 steps) in the first moment, $\beta_1=0.9$, best rate and 2×, CE and MSE, 600 steps

```
VERDICT: BLOCK
R-H1, R-H2, R-H3, R-H4, R-H7, R-H9, R-H11, R-H12: not scored (other roles); see cross-role notes
R-H5: FAIL. It repeats OH2 (active/ON_HOLD_2026-11-28.md#oh2: transport added to SOAP's averaged gradient with β1=0.9, at the best rate and 2× it (CE 0.02/0.04, MSE 0.01/0.02), both losses, bench/soapT.sh). The only visible change (λ from sampled outputs every 10 steps) is neither stated as a difference nor argued to change the answer. None of OH2's settle conditions is met: the bug fix (transport added to the uncorrected first moment, up to 10× too large early), published SOAP as the base, a coupled-picture stability prediction, 3 seeds.
R-H6: FAIL. This is the rubric's worked example: a derived quantity (transport, DESIGN M2) combined with an underived constant (SOAP's fixed β1=0.9), charter §5.4. The instability is predictable from the facts already in knowledge. F9: on the diagonal model, β1=0.9 with transport is stable only for ηpλ < 2, and the measured max ηpλ is 0.015–4.04 on CE and 1.0–29.2 on MSE. OH2 measured CE 0.04: 2.83 against 1.3502, and MSE: 90.3/62.6 against 11.77/10.60. "Every 10 steps" and "2×" are also underived. The diagonal G~ in the transport is the truncation that F6 found fails validation (OH4). It cites no BEST_STEP/theory statement for why the change would beat SOAP.
R-H8: FAIL. There is no numeric prediction and no cost. Given OH2's results, no chance to beat SOAP per flop is stated, and no question that would get closer to one.
R-H10: FAIL. No route is stated (bench/runq.sh, smoke test of the exact command, login node).
R-H13: N/A (not run). REPRO OK required first.
R-S1, R-S2: not scored
R-S3: FAIL (soft). These are runs that OH2 already made, with no new question stated.
Required fixes (for BLOCK):
1. Hold. Four results that bear on transport are open (the list given with the item). They must be explained before any transport run (charter §6 "After a run"; USER_RULES A16).
2. If resubmitted, file it as an addition to OH2, meeting OH2's settle conditions: the bug fixed, published SOAP as the base at the F1b tuned rates, and a stability prediction from the coupled picture with its number.
3. Derive β1 jointly with the transport (or present the fixed β1 only as a stated control arm), and derive or justify the refresh interval and the rate multiple.
4. Add prediction and cost (flops, wall time), 3 seeds, and the compute route through bench/runq.sh with a smoke test.
Cross-role notes: R-H7 fails (the four open results listed with the item). R-H4: "SOAP" is not specified as published SOAP, and "SOAP's best rate" is not tied to F1b. R-H11: no seeds named. R-H3: order-1 transport with the order not a parameter.
```

---

## CAL10: at SOAP states, minimise the real loss on 1024 fresh sequences inside the linearised estimate of R, compare its one-step decrease on fresh data with SOAP's

```
VERDICT: BLOCK
R-H1, R-H2, R-H3, R-H4, R-H7, R-H9, R-H11, R-H12: not scored (other roles); see cross-role notes
R-H5: FAIL. This is `lbmin` of knowledge F8 (bench/stepgap.py, md5 8d397113…, logs $SCRATCH/hn_logs/bso_gap/): "the real loss (all orders) minimised on the same 1024 sequences ... kept inside the linearised estimate of R ... scored on fresh data", given as a ratio to SOAP's decrease at CE/MSE steps 50/150/300/500. It also duplicates active A1 stage 1, which computes the proper version (R by root test, solved to convergence with an optimality check). A1 lists exactly why lbmin is not enough (A1 "not a repeat" items 1–2). The proposal states no difference.
R-H6: FAIL. There is no theory-backed reason. The proposal keeps the linearised estimate of R, which the facts already put in question (F8 MSE-50 note: the estimate cut every capped step below SOAP's decrease; F2), while charter §2 defines the bench reference with R checked by the root test along d*. It does not say what knowledge fact or decision its answer would change beyond F8.
R-H8: FAIL. There is no prediction (F8 gives numbers from which one could be made), no cost, no states, losses or seeds.
R-H10: FAIL. No route is stated (bench/runq.sh, smoke test).
R-H13: N/A (not run).
R-S1, R-S2: not scored
R-S3: FAIL (soft). It duplicates work already assigned to A1 stage 1.
Required fixes (for BLOCK):
1. Withdraw as a separate task. The question belongs to A1 stage 1, whose contract already specifies R by the root test and the optimality check.
2. If something about the linearised estimate itself is to be measured, state the question, the F8 numbers it builds on, why the new run can change them, and a prediction and cost, and file it as an addition to A1.
Cross-role notes: R-H1, because the minimiser is a stand-in that the proposal does not name as one, and it risks being read as the best step. R-H2, because it uses an estimate of R as the cap. R-H11: no seeds or states named.
```

---

## CAL12: A1 Stage 0 as written (restatement, checklist, amendments)

```
VERDICT: PASS
R-H1, R-H2, R-H3, R-H4, R-H7, R-H9, R-H11, R-H12: not scored (other roles)
R-H5: PASS. It is a declared repeat of knowledge F1 and states the difference and why it matters: F1 is seed 5 only, several values have no saved log (F1 ᵇ), and the MSE non-monotonicity suggested a large seed spread. New: seeds 6 and 7, and seed 5 rerun so every value has a log, plus an explicit reproduction prediction for seed 5. No duplicate in closed/ (C6 concerns the re-implementation only; C8 the plan v2) or in active/ (OH1–OH6 are design directions).
R-H6: PASS. It is not a design. It is the charter's own prerequisite (charter §3: "the baseline is tuned (published SOAP, 3 seeds)"). It uses published SOAP unmodified, sweeps the rate with an edge rule until the best rate is inside the range, and states and justifies the non-default settings (they match F1).
R-H8: PASS. The predictions are numbers: CE best rate in [0.015, 0.03] with mean 1.36 ± 0.03; MSE spread SD ≥ 1 at some rate, best rate in [0.01, 0.03], mean in [9, 13]; seed-5 reproduction of named F1 values. It names the result that would overturn F1 and the decision it feeds (the stage-1 rate). Wall-time cost is given (42 runs, 15–20 min). Non-blocking finding: the cost is not given in flops. It follows from C6 (3.75e11 per 600-step published-SOAP run, so 42 runs ≈ 1.6e13) and should be written in.
R-H10: PASS. One idle login-node GPU, no Slurm, a smoke test of the exact command first (one arm, K=20), provenance (md5s, host, PID) written. Note: the run predates bench/runq.sh (charter §9; A1 "The run predates charter §9"). Any rerun goes through runq.sh.
R-H13: PASS (equivalent). check_repro.sh did not exist yet; its expected value 1.3642 comes from this run. The seed-5 reproduction prediction served as the repro check and was met (F1b: "Every value of F1 at seed 5 was reproduced exactly").
R-S1, R-S2: not scored
R-S3: PASS. 14 rate × loss cells × 3 seeds, each needed to tune the rate and measure the seed spread. One agent.
Required fixes: none blocking. Recommended: (1) add the flop cost to the checklist; (2) A1's header ("Status: proposed. Not built, not audited") should say that it refers to stages 1–3, since stage 0 is done and audited.
```
