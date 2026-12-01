# MEASERR rev 1 — closed row, round 1 (CLOSED ADMIN fork of the calibrated closed master closed_admin:cm), 2026-11-30
Brief: ACTIVE master am3 (socket 1205759 = ROSTER.json active role at HEAD 9b6d531). Gate ID MEASERR. Findings marked STRUCTURAL (blocks) or WORDING (never blocks; owner rule, CHARTER appendix "Structural vs wording vs code").
RULES_AT: 1919c28 HEAD: 9b6d531 FRAME_DIFF: read
CONTRACT: bs_optimizer/active/inbox/2026-11-30_1729_active-admin_MEASERR-one-step-error-rev1.md, md5 cd731796e4b6f33b582592e357951130

Frame diff read (1919c28..HEAD, CHARTER +27, SWARM_SETUP +31): the appendix adds "R is not the focus", "Structural vs wording vs code", "One pass per directory per task", "Structural changes after a pass" (CARRIED lines by the active admin), "The active admin runs the audit pipeline", "The theory is the novel part", "Reading the theory, and workers as forks"; SWARM_SETUP §0c adds the standing jobs and the failure-series calibration. None changes the closed row's items; "Structural changes after a pass" bears on MEASERR's adoption step (W3).

RULINGS: (BEST_STEP.md md5 3840590332a7191c9955fa8656912262, verbatim from held/masters/closed/RULINGS.md)
- L19: - Definition: "its the best step within the radius of convergence." The region can be open: "we can just take the limit or the supremum. gradient descent is also only valid on the same open set". The only cap is the edge of the region of convergence: "there should be no ball or anything similar". The output weights are free.
- L23: - Batch: the step is computed from the batch; the full dataset is used only by the theory, to judge a step once it is fixed. The full kernel and the uncertainty on each true kernel mode are taken as known ("left as an infinite series on the moments"). No distributional form (no Gaussian) is assumed. No per-mode trust levels. The metric is the expected loss on all the data.
- L191: - Anything about more than one step or about the final loss.
Obeyed? L19: (c) clips a band point beyond the cap to the capped step and labels it "cap-set, may have left R" (contract L13); the cap is not a design option and no fraction enters. Obeyed. L23: (e) says "A normal-quantile reading of 2 SE is a labelled convention, never a theory result (BEST_STEP L23)" (L15); no law is assumed for the contrasts in (a)–(b), whose means and variances are moment statements. Obeyed. L191: "No §8 claim (L191): every statement is about one step at a fixed state" (L16). Obeyed.

## R-H0p (whole contract and the proposed statement, in BEST_STEP terms): PASS
- Why-question (L3): one error-and-decision rule for one-step measurements, proved once, instead of per-contract rules. A theory tool (charter §8 "new application of the theory"); the measured object is ΔL_F on a scoring set F, named a stand-in for the full-data loss (L4). Allowed.
- (a) Paired contrasts (L11): the threshold test N/Dn vs c is decided on Z = N − c·Dn over F's sequences, with the SE over the independently sampled unit; the ratio's delta-method SE is "a readout only". This removes a ratio-delta SE as a decision rule; it is not a self-consistency spread read as an error (the C9 lesson, charter §2): the SE is over independent sampling units. Mark [exact for the contrast's mean and variance] given F independent of what is selected on it. Allowed.
- (b) Crossed designs (L12): a variance decomposition marked [exact], with the condition under which the two-term bound holds to be stated. Moment statement, no law. Allowed (the derivation is the theory master's).
- (c) Estimated step sizes (L13): first-order propagation only inside a stated range (r ≤ 0.32 from a ±10% η precision, i.e. a threshold taken from a decision's precision, R-H00, not a tuned constant), else a three-point band rule, [exact under the stated monotone/concave hypothesis; open otherwise]. Cap clipping labelled "cap-set, may have left R" (CHARTER L390: a step R knows only by estimate is "left R or unclassified"). Allowed.
- (d) Order of tests (L14): resolvability first, then the side test; "indeterminate" a stated outcome of every branch. [definition]. It closes nothing: an undecided comparison is recorded, not read as a negative (R-H9; R-S2 "not significant is not no effect"). Allowed.
- (e) "2 SE" (L15): a per-state, per-comparison convention, no family-wise claim; SE uncertainty with fewer than ~10 units stated; a normal-quantile reading only as a labelled convention, OWNER QUESTION only if a decision depends on calling it a probability. Matches the rubric's R-H0p scope rule. Allowed.
- Labels (L42–43): every number read with E12 keeps its own seed/state/stand-in labels, so E12 does not lower R-H11's seed rule. Allowed.
- No bar, no §8 claim, no estimator taken for a theory quantity.

## R-H0c (first): NOT_DONE_BEFORE
- theory/ at HEAD: ESTIMATORS E1 (one-batch noise of a reading, Theorem 11), E4 (ratios of sums over T, delta method), E6 (decrease against the number of independent readings), E8 (corners in a binding region), E10 (the cap; divergence classes), E11 (inexact-reference bias) give the noise of a single reading or estimator, not a rule for deciding a one-step contrast on a scoring set, crossed batch×sequence designs, the η-propagation limit or an "indeterminate" outcome. MEMORY_GAIN Theorem 3 gives the bias and sd of the gain estimator, a different object. ACCOUNTS (7) is the root-test 24→32 spread relabelled as "not an error bound". PERFLOP.md (stages 1–2 merged) has a reading rule for R-dropped quantities (L30), not a measurement-error rule. theory/inbox: tm4's stage 3–5 files and the design-scout predictions; none states such a rule. So the statement is not already in theory/ (contract L23 agrees).
- closed/: no entry covers measurement or decision rules. C9 (A1-T-asym; "a self-consistency spread, not an error bound") is the lesson (e) and (a) must respect, and they do (see R-H0p). C10 (certifying the exact edge) not touched: MEASERR computes nothing about R. closed/SUMMARY "what must not be repeated": no item repeated.
- On hold (active/ON_HOLD_2026-11-28.md at HEAD): OH1–OH6, P5: none is a measurement-rule task. Not touched.
- A1-T-rootlin history (STATUS.json; A1Trootlin_*.md, my rev 2 BLOCK on "beyond R" without G′): about estimators of R; MEASERR (c) only clips to the cap with the "may have left R" label, consistent with that BLOCK's fix. No overlap.
- P1 history (CHARTER appendix "P1 tolerance": "Factor 2 is fine"; "R is not the focus"): about R's precision; MEASERR sets no R precision. No overlap.
- Existing one-step error rules in signed contracts, not cited: P7 rev 5/5.1's "90% paired-bootstrap" F-sampling bound on r(L) (P7_theory.md L392), and OH1v5 rev 2.3/2.4's per-seed block SE with the conservative sum bound below 3 blocks (OH1v5_closed.md L129–130). MEASERR does not replace them (it names only D1, D3, D6), so no signed decision of P7 or OH1v5 changes; the omission is a Lookups gap (W1).

## Effect on D1, D3, D6
- Contract L20: D1 (rev 2.3), D3 (rev 3.4) and D6 (rev 4.6) "cite E12 in a WORDING revision where their rule is already equivalent; a non-equivalent rule is listed as STRUCTURAL for that contract's next round". That is the correct classification under the frame rule "Structural changes after a pass": a changed decision rule is STRUCTURAL and goes to every admin whose area it touches; only an equivalent rule may be carried. No decision those contracts were signed on is changed by MEASERR itself; any change is routed to a round. PASS (see W3 on who judges equivalence).

## Row
- R-H9: PASS. No closure; "indeterminate" is a recorded outcome, not a negative.
- R-H14: PASS. "Movement history: new item. Stuck loop: no." (L37); no STATUS entry yet (the coordinator's to add).
- R-H5: PASS with W1–W2. Lookups present; the seven cited failure lines were spot-checked and exist (D3_theory.md L115, L233, L255; D1_theory.md L183, L186; D6_theory.md L388, L438).
- R-H1: PASS. Objects named: ΔL_F on F as a stand-in for the full-data loss; the contrasts are measurement quantities, "not about the theory's objects" (L43).
- R-H3: PASS. Truncations and conditions stated per stage (first-order propagation range, monotone/concave hypothesis, SE with few units).
- R-H4: N/A (no optimizer comparison).
- R-H11: PASS. Labels kept per number (L43); a "decided" comparison per state does not lift a preliminary label.

## Findings
STRUCTURAL: none.
- W1 WORDING (R-H5): cite the one-step error rules already in signed contracts, P7 rev 5/5.1's 90% paired-bootstrap F-sampling bound (P7_theory.md L392) and OH1v5 rev 2.3/2.4's per-seed block SE (OH1v5_closed.md L129–130), and say whether E12 subsumes them or why they stay as they are. P7's "90%" reads a percentile as a probability; under (e) that is a labelled convention.
- W2 WORDING (R-H5): R-H0c says "No closed or on-hold item" (correct); name C9 / ACCOUNTS (7) ("a self-consistency spread, not an error bound") as the closed lesson (a) and (e) respect, and E6/E8 as neighbouring statements.
- W3 WORDING (adoption, L20): say who judges "already equivalent" for each of D1, D3, D6: the theory master that merges E12 (the rule's owner), recorded in the CARRIED line with the roles whose signatures carry; a proposer's own equivalence call would let a changed decision rule skip its round.

QUOTE: bs_optimizer/active/inbox/2026-11-30_1729_active-admin_MEASERR-one-step-error-rev1.md | A normal-quantile reading of 2 SE is a labelled convention, never a theory result (BEST_STEP L23)
QUOTE: bs_optimizer/active/inbox/2026-11-30_1729_active-admin_MEASERR-one-step-error-rev1.md | a non-equivalent rule is listed as STRUCTURAL for that contract's next round
QUOTE: bs_optimizer/active/inbox/2026-11-30_1729_active-admin_MEASERR-one-step-error-rev1.md | No §8 claim (L191): every statement is about one step at a fixed state.
QUOTE: bs_optimizer/closed/README.md | the 2–9% is the root test's 24→32 self-consistency spread at the seven stage-1a points only
DECISION: the error and decision rule that D1, D3 and D6 (and every later one-step measurement contract) cite instead of their own, which ends the per-contract rule rounds.
R-H0c: NOT_DONE_BEFORE
SIGN gate=MEASERR role=closed rule=R-H0c verdict=NOT_DONE_BEFORE by=closed_admin:cm contract_md5=cd731796e4b6f33b582592e357951130 items=R-H0c
ROW: PASS
SIGN gate=MEASERR role=closed rule=ROW verdict=PASS by=closed_admin:cm contract_md5=cd731796e4b6f33b582592e357951130 items=R-H0p,R-H9,R-H14,R-H5,R-H1,R-H3,R-H4,R-H11
