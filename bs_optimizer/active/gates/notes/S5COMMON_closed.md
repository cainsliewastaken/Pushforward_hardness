# S5COMMON rev 1 — closed row, round 1 (CLOSED ADMIN fork of the calibrated closed master closed_admin:cm), 2026-11-30
Brief: ACTIVE master am3 (socket 1205759 = ROSTER.json active role at HEAD 35c0b7d). Gate ID S5COMMON. Findings marked STRUCTURAL (blocks) or WORDING (never blocks; owner rule, CHARTER appendix "Structural vs wording vs code").
RULES_AT: 1919c28 HEAD: aa1f80e FRAME_DIFF: read
CONTRACT: bs_optimizer/active/inbox/2026-11-30_1757_active-admin_S5COMMON-readout-rev1.md, md5 3665935ce05a4387127ddda082fd1861

Frame diff read (1919c28..HEAD, CHARTER +28, SWARM_SETUP +31), incl. "Rankings of published optimizers are not results", "R is not the focus", "The theory is the novel part: derive, don't recombine", "Structural vs wording vs code", "One pass per directory per task".

RULINGS: (BEST_STEP.md md5 3840590332a7191c9955fa8656912262, verbatim from held/masters/closed/RULINGS.md)
- L9: - **Definition.** The best step is the lowest-loss step inside the region of convergence $R$ of the expansion of the network in its weights about the current weights (§3). The only cap is the edge of $R$. There is no ball, damping, radius, fraction or trust level, and no frozen kernel; nothing is truncated.
- L21: - No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result.
- L24: - Status: the best step is "a theoretical object that can't ever be computed. its just the guide for design decisions". The infinite series fits the whole space; practical optimizers are compared with the expansion truncated where appropriate, since no momentum or preconditioner models all the higher-order terms. That is a limit of computation, not of the theory.
- L191: - Anything about more than one step or about the final loss.
Obeyed? L9: the cap is "min(η̂, ρ̂(u))" with ρ̂ a labelled rough estimate and cap-set steps never called inside R (L27): obeyed (but see W2 on the r_lin wording). L21: Δ₁ is the order-1 (Φ₁) objective, not a result in itself; the contract uses it as the measured quantity (S1 below): NOT obeyed in spirit at the readout. L24: candidates are compared with the expansion truncated, allowed. L191: nothing about training is claimed, but the one-step scope is not stated in the contract (W1).

## R-H0p (whole contract, in BEST_STEP terms): PASS on the premise, with S1 recorded under R-H1/R-H3
- Why-question (L2): which candidate step has the largest one-step decrease per flop at common CE states. A design ranking of OUR candidates (D3, D4-A1/A3, D6-a/b) for DERIV S4: allowed (owner, "derive, don't recombine": DERIV is the main line).
- SOAP (S, L28) enters as "the reference": SOAP's own step at its own state, the base every candidate modifies (same state, prior or direction). Pairs against S are yardsticks for our designs. No ranking of published optimizers is reported as a result, and no bar (DERIV L88 "side by side with SOAP, Adam and Muon (no bar)"). Allowed; label it so (W3).
- Pair rule (L35–36): U_ij with E12 (b)'s two-term SE, settled at |U| > 2 SE, stated as a convention with its false-settle rate (union-bound 1.3 over 15 pairs). Not a self-consistency spread read as an error bound (C9). Allowed; see W4 on which pairs decide.
- Cap and divergence: cap-set steps "never inside R" (L27); non-finite classified per E10 (L64). Allowed.
- No distributional model in the decision (the t₇ normal-units rate is labelled a convention, E12 (e)). No §8 claim.

## R-H0c (first): NOT_DONE_BEFORE
- F18–F20 / A1 stage 3 (P2): F20 scored stand-in corners (b, c, d) at θ_150/θ_500 on F seed 31002 with one draw, an information/operator split, no per-flop pairs (contract L12–13). S5COMMON scores the design candidates themselves, per flop, crossed B = 8 × F. Different object; difference stated.
- D3 (rev 3.1 f6142a70: k = 500/545/585, 1 batch, F 31002), D4 (rev 2: k = 300/500/550, 64 batches, set A), D6 (rev 4.3 1f3b9b07: k = 150/500, 64 batches, seeds 61000–61063): none has run (L12). S5COMMON builds their candidates read-only on its own common states, batches and F, so cross-candidate pairs exist; their own protocols are unchanged (L34). Not a repeat of measured cells.
  - Overlap to state (W5): D4's own 64 batches include 41000–41007 at k = 300/500/550 (L23), so D4-A1/A3 at those batches and states will be built twice (scored on set A in D4, on F here).
- P7 item 2 (RUNS L447, reference solves at k = 400/500/550): θ_500 shared, different quantity (lagged solves). Not cited (W5).
- D1 (Muon states): cited by DERIV as a reference only (DERIV L102); not touched here.
- closed/ (C6 no re-implemented SOAP: published soap.py used; C8 no SOAP-settings tuning; C9, C10, C11 untouched); ON_HOLD OH4/OH6 not settled or touched (no diagonal model, no settings solve).
- But the closed record's "must not be repeated" bears on the readout: S1.

## Row
- R-H1: FAIL (S1). R-H3: FAIL (S1).
  - S1 STRUCTURAL (R-H1, R-H3; contract L8, L35, L38): the readout's Δ₁(d) = −(x_sᵀd + ½dᵀG_sd) on F is the order-1 (Gauss–Newton quadratic) model decrease, which DERIV labels "[truncation: order 1 outside O5's line scale; kernel at θ], never the target" (DERIV rev 1.9 L85). The contract uses it as the measured quantity: the stop line reports "the predicted-versus-measured S5 differences" (L8), while the per-sequence real-loss decrease on F is computed only at cap-set states (L38). DERIV's S5 is the validation step (R-H3): "S2's and S4's predicted one-step decreases are checked against S5-common's measured ones ... before S4 is used" (DERIV L104), and E12's measured object is ΔL_F, the one-step decrease on F (ESTIMATORS L173). Checking an order-1 prediction against the order-1 model validates the algebra, not the truncation. The closed record: "No explanation built on before it predicts measured decreases" (closed/SUMMARY L27), and the full GN quadratic "off by a factor of 2 for the large step" (closed/SUMMARY L42; F6). The candidates D3 and D6 take O4's scale, which maximises this same quadratic along u, at steps well past SOAP's (A5 s_A 2.4–13.3 at late states), the regime where F6 saw the factor 2.
  - Fix S1: compute the per-sequence real-loss decrease ΔL_F(d) on F for every candidate, batch and state (one forward per 32-sequence block, about |F|/32 F per candidate-batch, a third of the jvp scoring), apply U_ij and E12 (b) to it as well, use it as S5's measured side, and say which quantity S4's ranking uses; label Δ₁ "[truncation: order 1, kernel at θ, R dropped]".
- R-H9: PASS. Ties and settles are reported; no candidate is closed or shelved by the ranking (L36, L52).
- R-H14: PASS. New item (L69); no movement history.
- R-H5: PASS (Lookups present, L66–69; the R-H0c answer is right). Text gaps: W5.
- R-H4: PASS. Published SOAP (soap.py d90c23e2…, unmodified, L17); one cost convention (FL1, counts tagged count or [model], L39–46).
- R-H11: PASS. "1 seed, CE only ... single problem: preliminary" (L3).

## WORDING (never block)
- W1: say in the why-question and decision that the ranking is of one-step decrease per flop at these states, not training per flop (BEST_STEP §8 L191; DERIV L88 "Not claimed: optimality over a run").
- W2: L22 "rough R, r_lin/k32 (F21)": state that the cap is ρ̂₃₂ (the cost line, L56) and that r_lin is never a cap (closed/SUMMARY L26).
- W3: label S "the base step (published SOAP at its own state), a reference point; pairs against S are yardsticks, not a result about SOAP" (owner, "Rankings of published optimizers are not results").
- W4: say which pairs DERIV S4 decides on (DERIV L83: 3 pairs among D3/D4/D6) so that the 15-pair union bound (1.3 per state) is not read as the decision's error.
- W5: Tried before (L69): cite F20/A1 stage 3, P7 item 2's θ_500 reference solves (RUNS L447), and D4's own cells at batches 41000–41007, k = 300/500/550 (built twice; say whether the steps are shared).

VERDICT: BLOCK (S1)
QUOTE: bs_optimizer/active/inbox/2026-11-30_1757_active-admin_S5COMMON-readout-rev1.md | Δ₁(d) = −(x_sᵀd + ½dᵀG_sd) on F
QUOTE: bs_optimizer/active/inbox/2026-11-30_1757_active-admin_S5COMMON-readout-rev1.md | the predicted-versus-measured S5 differences
QUOTE: bs_optimizer/active/inbox/2026-11-30_1757_active-admin_S5COMMON-readout-rev1.md | U is computed on the per-sequence real-loss decreases as well, and printed beside Δ₁
QUOTE: bs_optimizer/closed/SUMMARY.md | No explanation built on before it predicts measured decreases.
DECISION: DERIV S4's per-flop ranking of the candidates below, at 15% precision
R-H0c: NOT_DONE_BEFORE
SIGN gate=S5COMMON role=closed rule=R-H0c verdict=NOT_DONE_BEFORE by=closed_admin:cm contract_md5=3665935ce05a4387127ddda082fd1861 items=R-H0c
ROW: FAIL
SIGN gate=S5COMMON role=closed rule=ROW verdict=FAIL by=closed_admin:cm contract_md5=3665935ce05a4387127ddda082fd1861 items=R-H0p,R-H9,R-H14,R-H5,R-H1,R-H3,R-H4,R-H11
Required fix (STRUCTURAL): 1. S1 as above: real-loss ΔL_F on F at every state for every candidate, U and E12 (b) applied to it, used as S5's measured side; Δ₁ labelled a truncation.

## Rev 1.1 delta (round 2), closed row, 2026-11-30 — contract md5 10825c24d56f8ec7e7ec0dfb7bcbbaff
RULES_AT: 1919c28 HEAD: 29a65b6 FRAME_DIFF: read
CONTRACT: bs_optimizer/active/inbox/2026-11-30_1830_active-admin_S5COMMON-readout-rev1.1.md
Brief: ACTIVE master am3 (socket 1205759 = ROSTER.json active role at HEAD 29a65b6). Diff read against rev 1 (md5 3665935c…). Frame diff read, including "Rankings of published optimizers are not results", "R is not the focus", "One pass per directory per task" (the closed row did not pass round 1, so this round is due).
RULINGS: (BEST_STEP.md md5 3840590332a7191c9955fa8656912262, verbatim)
- L9: - **Definition.** The best step is the lowest-loss step inside the region of convergence $R$ of the expansion of the network in its weights about the current weights (§3). The only cap is the edge of $R$. There is no ball, damping, radius, fraction or trust level, and no frozen kernel; nothing is truncated.
- L21: - No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result.
- L189: - The per-mode form of the expected residual for cross-entropy.
- L191: - Anything about more than one step or about the final loss.
Obeys? L9: yes (each capped candidate's cap is ρ̂₃₂ on its batch, L38; r_lin "is never a cap"; cap-set steps "may have left R, and are classified", L39). L21: yes (Δ₁ is "DERIV's order-1 prediction [truncation: order 1, kernel at θ]", L3, printed beside, not the measured side, L42–43). L189: the CE gains of D4/D6 are DESIGN stand-ins (D6-a/b "a stand-in for D6's design", L37; D4 "Oracle; not ranked", L36), not Theorem 12's χ_k: obeyed. L191: yes ("This ranks one step at these states, not training per flop", L2).

## R-H0p (whole revision): PASS
- Measured side: "ΔL_F(d) = L_s(θ) − L_s(θ + d), the real loss, which the decision reads" (L42), per state, batch and sequence for every candidate (L33–42); Δ₁ printed beside (L43). Allowed.
- Cross-state rule (L11–13): a deciding pair is settled at the same sign at ≥ 3 of 4 states, each |U| > 2 SE (E12 (b)); the ≈2e-3 false-settle figure is labelled "an E12 (e) convention, not a probability claim" (L13). Not a spread read as an error bound (C9). Allowed; a decision rule, labelled preliminary with the whole result (L3: "1 seed, CE only ... single problem: preliminary").
- D4's oracle arms: "D3–D4 and D4–D6 are [open] for S4 here" (L7), "Oracle; not ranked" (L36). Not used in the decision. Allowed.
- Cost: C_i in "F units, FL1 convention, step plus cap" (L45), the cap's 106.3 F from F21's row (L38; FACTS L539 "k32 106.3"); one counting rule for all arms. Allowed.
- SOAP: "S (published SOAP at its own state) is a reference point. Pairs against S are yardsticks, not a result about SOAP" (L9); deciding pairs P1–P3 contain no S (L8). No bar, no published-optimizer ranking as a result. Allowed.

## Round-1 findings against the diff
- S1 (STRUCTURAL): FIXED. Rev 1 scored Δ₁ as the measured side; rev 1.1: "Measured quantity: the real-loss decrease ΔL_F. Δ₁ is DERIV's order-1 prediction [truncation: order 1, kernel at θ], checked against ΔL_F (closed/SUMMARY L27; F6's ×2 at large steps)" (L3); U_ij on ΔL_F with E12 (b)'s two-term SE (L11, L44).
- W1: fixed (L2). W2: fixed (L38). W3: fixed (L9). W4: fixed (L6–8, P1–P3 named). W5: fixed (L19–20: F20, RUNS L447, D4's batches 41000–41007).

## CHANGES classification check
- Items 1–4 STRUCTURAL: correct (measured side; pre-registered pairs and the ≥ 3/4 rule; cap cost in C_i; D4 arms [open]).
- Item 5 lists as WORDING "km3 W1–W5 (cost restated about 2.2e5 F)" and "tm5's prediction inserted". Rev 1's cost was "Total ≈ 4.9e4 F ≈ 7.4e12 flops"; rev 1.1's is "Total ≈ 2.2e5 F ≈ 3.3e13 flops" (L68), ×4.5, from item 3's cap and the 850.4 F classification pool (L40, L63). The owner's rule lists the cost class and a prediction as STRUCTURAL (CHARTER appendix "Structural vs wording vs code"). Misclassified (W6). Not blocking here: the revision gets a full round for items 1–4, so these lines are audited in it.

## R-H0c: NOT_DONE_BEFORE
- F20 / A1 stage 3: stand-in corners, no per-flop pairs (L21); D3 rev 3.6 (93809a46), D4 rev 2.2 (2c432af8), D6 rev 4.6 (0f3c2395) md5s match on disk; none has a RUNS.md row (no run). Not a repeat.
- D4's cells at batches 41000–41007, F 31021, k = 300/500/550: here Σ̂ is "on batches 41008–41063 (55 dof)" and c* "from the batch-mean A2 step over those 56 unscored batches" (L30); D4 rev 2.2 uses all 64 batches with leave-one-out Σ̂ and c* from the batch-mean A2 over 64 (D4 L21–22). So the D4 arms here are not D4's cells; the difference is real but stated only as "the steps are rebuilt here, not shared" (L20) (W7).
- closed/: C6 (published SOAP, L24), C8 (no tuning of SOAP's settings), C9 (no spread as an error bound, L13), C10 (no edge certification; ρ̂₃₂ a rough estimate, L38–39), C11 untouched. ON_HOLD: OH4 (no diagonal model), OH6 (no settings solve) untouched; OH2/OH3 touched only through D6's stand-in, whose settle-condition handling is D6's contract.

## Row
- R-H9: PASS. Unsettled pairs are "a tie" (L11); D4's pairs "[open]" (L7); no candidate dropped or closed.
- R-H14: PASS. "Movement history: new item; stuck loop: no" (L83); no STATUS move.
- R-H5: PASS. Lookups present (L78–83); R-H0c right when checked. Gaps W7, W8.
- R-H1: PASS. Stand-ins named: D6-a/b "a stand-in for D6's design" (L37); D4 "Oracle" (L36); cap-set "(rough ρ̂), may have left R" (L39); nothing called the best step.
- R-H3: PASS. Truncations labelled: Δ₁ "[truncation: order 1, kernel at θ]" (L3); "[model] tags may not enter a settled pair" (L45).
- R-H4: PASS. Published SOAP (soap.py d90c23e2…, L24); one counting rule (FL1, series_flops; F21's 106.3 F) for every C_i (L45–50).
- R-H11: PASS. "1 seed, CE only (MSE held, R-H7), single problem: preliminary" (L3).

## WORDING (never block)
- W6: CHANGES item 5 classifies the cost restatement (4.9e4 → 2.2e5 F) and the inserted prediction as WORDING; per the owner's rule both are STRUCTURAL (cost class, prediction). Move them under item 3 and a separate structural item (a classification record for the active master).
- W7: L20: say that the D4 arms here differ from D4's own cells at 41000–41007 by Σ̂ (55 dof on 41008–41063, not leave-one-out over 64) and c* (56 unscored batches, not 64), and why (the scored batches stay independent of the estimated quantities, E12's setting), so neither task cites the other's D4 cells.
- W8: L37: cite S5COMMON_theory.md L31 as the source of "late bias 0.002–0.008"; whether the k = 150 state is outside the open miss's range (T6BIAS is blocked on its early window) is the theory row's R-H7 call (also flagged at S5COMMON_active.md L68).
- Note for the active/theory rows (not this row): the readout-side classification ρ̂ on 256 sequences (850.4 F per candidate and batch, L40, L63) is about 77% of the readout cost; owner, CHARTER appendix "R is not the focus": a rough R estimate is enough where R is not the decision (R-H00/R-H2a).

VERDICT: PASS
QUOTE: bs_optimizer/active/inbox/2026-11-30_1830_active-admin_S5COMMON-readout-rev1.1.md | the real-loss decrease ΔL_F. Δ₁ is DERIV's order-1 prediction [truncation: order 1, kernel at θ]
QUOTE: bs_optimizer/active/inbox/2026-11-30_1830_active-admin_S5COMMON-readout-rev1.1.md | S (published SOAP at its own state) is a reference point. Pairs against S are yardsticks, not a result about SOAP.
QUOTE: bs_optimizer/active/inbox/2026-11-30_1830_active-admin_S5COMMON-readout-rev1.1.md | D3–D4 and D4–D6 are [open] for S4 here
QUOTE: bs_optimizer/active/inbox/2026-11-30_1830_active-admin_S5COMMON-readout-rev1.1.md | c* is taken from the batch-mean A2 step over those 56 unscored batches
DECISION: DERIV S4's one-step per-flop ranking among D3 and D6's arms at 15% precision
R-H0c: NOT_DONE_BEFORE
SIGN gate=S5COMMON role=closed rule=R-H0c verdict=NOT_DONE_BEFORE by=closed_admin:cm contract_md5=10825c24d56f8ec7e7ec0dfb7bcbbaff items=R-H0c
ROW: PASS
SIGN gate=S5COMMON role=closed rule=ROW verdict=PASS by=closed_admin:cm contract_md5=10825c24d56f8ec7e7ec0dfb7bcbbaff items=R-H0p,R-H9,R-H14,R-H5,R-H1,R-H3,R-H4,R-H11

## Rev 1.3 delta (closed row), 2026-11-30, contract md5 d247152572e4988bb68a4a529859bc6a (closed_admin:cm fork; brief from ACTIVE am4, socket 913615 = ROSTER active role at a519f0d)
RULES_AT: 1919c28 HEAD: e995adf FRAME_DIFF: read
CONTRACT: bs_optimizer/active/inbox/2026-11-30_1945_active-admin_S5COMMON-readout-rev1.3.md md5 d247152572e4988bb68a4a529859bc6a

Frame diff read in full (CHARTER appendix and SWARM_SETUP since 1919c28): relevant here are "Rankings of published optimizers are not results", "R is not the focus", "One pass per directory per task" / "Structural changes after a pass" (this round is the closed row's area: CHANGES item 3 names closed), "Every open why gets a test at once", and the GPU node rule.
Chain: my last sign is on rev 1.1 (10825c24, L59–115). Rev 1.2 (5dc5493c) is covered for closed by S5COMMON_active.md L87 (CARRIED roles=closed). The 1.1 to 1.2 diff was re-read and confirms that line: the test rule, caps and costs changed, the D4 note (my W7) and the late-bias cite (my W8) were added; nothing touches a repeat, closure, hold or movement.

RULINGS: (BEST_STEP.md md5 3840590332a7191c9955fa8656912262, verbatim)
- L9: - **Definition.** The best step is the lowest-loss step inside the region of convergence $R$ of the expansion of the network in its weights about the current weights (§3). The only cap is the edge of $R$. There is no ball, damping, radius, fraction or trust level, and no frozen kernel; nothing is truncated.
- L21: - No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result.
- L191: - Anything about more than one step or about the final loss.
Obeyed: L9/L21, no radius fraction, damping or trust level as an input; the caps are each candidate's own labelled root-test estimate (k32 D3, k24 D6) and cap-set steps "may have left R" (L31). L191: "This ranks one step at these states, not training per flop" (L2).

## R-H0p (whole rev 1.3): PASS
- The independent numerator is a labelled stand-in, not the theory's step: "c_num ... is a stand-in for a design's fresh-sequence numerator" (L34); η_D3 is "D3's η*_D numerator with the step's batch denominator" (L27); O4 is exact for Φ₁ only with an independent ḡ·u (L16, citing D3_theory L426, L478).
- The measured side stays the real loss: "The decision reads the real-loss decrease ΔL_F; Δ₁ is DERIV's order-1 prediction [truncation: order 1, kernel at θ], printed beside it" (L3, L33). My rev 1 S1 stays fixed.
- Published SOAP is a reference, not a ranking result: "S ... is a reference point; pairs against S are yardsticks, not a result about SOAP" (L9). This is consistent with the owner's "Rankings of published optimizers are not results".
- The agreement rule (L12) can only withhold a settlement and adds no constant. It is not read as replication: "1 seed, CE only ... preliminary" (L3).
- No section 8 claim. No distributional model: E12 (b)/(e) conventions are stated as conventions (L11). A non-finite value stops the run, "none is rewritten" (L33).

## Item 3 (closed area): reuse of the replay states, R-H0c / R-H5
- The states exist and match by md5 on disk (md5sum, this fork): k=150 5cdec3c8e22cdb2cd93a933d38d86dd5, k=300 ce8098602bb46a914919a7dd4d81d90f, k=500 e5fc3049803e01c81a104c6176cd5674, k=550 2458422d398713503f5bdca2caeb74a1. These are the four md5s the contract cites (L22).
- They were written by the scored run s5c_replay_ce_s5 (exit 0, done.txt L199 runq / L200 login_run, login01, 03:33–03:41Z). That run is SCORED held at S5COMMON_theory.md L190 ("S5C REPLAY OK; ... k=150 and k=500 = F20 exactly"). provenance_replay.txt L74 "S5C REPLAY OK"; L40, L44 "STATE MATCHES F20 k=150/500 max rel 0.00e+00".
- Trajectory: the states are published SOAP, CE, seed 5, rate 0.025 (provenance header: YLOSS=ce YLR=0.025 YSEED=5), equal to F20's states. That is the trajectory S5COMMON compares on, because every candidate is built on SOAP's memory at these states (L25–29). No trajectory difference arises.
- Not a repeat: the readout is new (per-flop pairs on common batches, never measured: L17; rev 1.2's readout never ran). The replay is reused, not rerun ("No replay", L13; CHANGES 3).
- The held readout is replaced, not run. L4 records that the coordinator held rev 1.2's readout before running, because D3's η*_B and D6's self-projection η* sit at the cap. done.txt and RUNS.md have no s5c_readout label, so no result was read from it. It is replaced through STRUCTURAL CHANGES 1–3, a contract change, and nothing is closed (R-H9).
- R-H14: "Movement history: active since 11-30; stuck loop: no" (L54). There is no STATUS move, and the revision brings a new numerator (new content), so it is not a loop.
- Citation detail (WORDING W9 below): L22 cites "done.txt L194", but L194 is the killed attempt (exit=143). The run that wrote these md5s is done.txt L199/L200, and replay.log has the matches at L17 and L23, not "L18–26".
- FLAG, debt for the knowledge row and the coordinator, not this contract: knowledge/RUNS.md has a row only for the killed attempt (L501, "exit=143; output (no result marker)"). It has none for the exit-0 replay that wrote the states. Under SWARM_SETUP §2b (gate v5/v6), the task's next run (s5c_readout13_ce_s5) is refused while an earlier run of the task has no RUNS row. The row should exist before the readout is queued.

## Diff scan 1.2 to 1.3 (closed area)
- CHANGES 1, 2, 4 (theory/active) and 5 (labels) touch no repeat, closure, hold or movement. Item 5 drops T6BIAS from the conditional label because "T6BIAS has ended". T6BIAS result rev 1.2 reads CE as "provisionally the comparator"; see W10.
- W6 (rev 1.1): applied in rev 1.2 and rev 1.3. CHANGES 1–5 are STRUCTURAL, including the cost restatement (item 3) and the predictions (item 4). W7: applied in rev 1.2 ("They differ from D4's own cells"), and rev 1.3 keeps D4 "as rev 1.2" (L28). W8: applied in rev 1.2; it is moot in rev 1.3 because the late-bias line left with T6BIAS.

## Classification: PASS
The numerator (item 1), the agreement rule (item 2), the reuse with cost (item 3), the predictions (item 4) and the label change (item 5) are all STRUCTURAL. Item 6 (wording) is wording.

## Row
- R-H9: PASS. Unsettled pairs are "unresolved" (L11–12); D4's pairs are "[open]" (L8); no candidate is dropped.
- R-H5: PASS. Lookups present (L51–54); R-H0c is right when checked; citation details are W9.
- R-H1: PASS. The numerator is a named stand-in (L34). D6-a/b keep "D6's step rule on SOAP's memory" (L29). Cap-set steps are labelled "estimate; may have left R" (L31). Nothing is called the best step.
- R-H3: PASS. Δ₁ is labelled "[truncation: order 1, kernel at θ]" (L3). The cap-order effect is stated: "k32 vs k24; 24→32 spread up to 12.5% at edge points" (L31).
- R-H4: PASS. One counting rule (FL1) for every C_i. c_num is "the same for D3, D6-a and D6-b", counted at code audit (L34). S is published SOAP at its own scale.
- R-H11: PASS. "1 seed, CE only (MSE held, R-H7), single problem: preliminary" (L3).

## WORDING (never block)
- W9: L22 should cite the exit-0 replay as done.txt L199 (runq) / L200, not L194 (the killed attempt, exit=143), and replay.log L17, L23 for the F20 matches.
- W10: L32 "T6BIAS has ended: CE estimator bias negative and small" should carry T6BIAS result rev 1.2's own reading, "provisionally the comparator" (the one-sided ruling came after the two-sided readout). Whether that still conditions the D6 rows is the theory row's call.
- No STRUCTURAL finding.

VERDICT: PASS
QUOTE: bs_optimizer/active/inbox/2026-11-30_1945_active-admin_S5COMMON-readout-rev1.3.md | States: reused, not replayed.
QUOTE: bs_optimizer/active/inbox/2026-11-30_1945_active-admin_S5COMMON-readout-rev1.3.md | S (published SOAP at its own scale) is a reference point; pairs against S are yardsticks, not a result about SOAP.
QUOTE: bs_optimizer/active/inbox/2026-11-30_1945_active-admin_S5COMMON-readout-rev1.3.md | c_num is the cost of the 512-sequence numerator gradient per step
QUOTE: bs_optimizer/closed/SUMMARY.md | No use of the linearised, batch-only estimate of R as R, as a cap or as a constraint.
DECISION: DERIV S4's one-step per-flop ranking among D3 and D6's arms at 15% precision
R-H0c: NOT_DONE_BEFORE
SIGN gate=S5COMMON role=closed rule=R-H0c verdict=NOT_DONE_BEFORE by=closed_admin:cm contract_md5=d247152572e4988bb68a4a529859bc6a items=R-H0c
ROW: PASS
SIGN gate=S5COMMON role=closed rule=ROW verdict=PASS by=closed_admin:cm contract_md5=d247152572e4988bb68a4a529859bc6a items=R-H0p,R-H9,R-H14,R-H5,R-H1,R-H3,R-H4,R-H11

## Rev 1.5 audit (closed row), 2026-12-14, contract md5 d5fd9c9c6979a74acd9e94b4f712de57 (closed expert fork, job 20261214-025937_S5COMMON_audit_091d, HEAD ac982db)
CONTRACT: bs_optimizer/active/inbox/2026-12-14_0219_propose-next_active.md md5 d5fd9c9c6979a74acd9e94b4f712de57
DECISION: DERIV S4's one-step per-flop ranking among D3 and D6's arms at 15% precision

RULINGS: (BEST_STEP.md md5 3840590332a7191c9955fa8656912262, verbatim)
- L9: - **Definition.** The best step is the lowest-loss step inside the region of convergence $R$ of the expansion of the network in its weights about the current weights (§3). The only cap is the edge of $R$. There is no ball, damping, radius, fraction or trust level, and no frozen kernel; nothing is truncated.
- L21: - No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result.
- L191: - Anything about more than one step or about the final loss.
Obeyed: caps are labelled root-test estimates (contract L23), no fraction or damping as an input beyond the labelled 0.999 guard; every row is one step, not training per flop (L56).

First item, R-H0c: NOT_DONE_BEFORE. closed/INDEX.md read whole: no closed, held or retired line ran a per-flop pair test on common states. DSCOUT (L29, cited at contract L18) ranked from facts without runs; C9 (L13) closed only the root-test stability task, not the root test as a cap estimate, so the K = 32 to K = 24 change for D3 is outside it. done.txt: s5c_readout13_ce_s5 exit=6 twice, no readout result, so the readout is not a repeat; the replay states are reused, not rerun.

R-H0p (whole contract): PASS for this row. No theory object is made an option (one cap rule, all ranked candidates capped); S is a reference point (L9, L13); a non-settled pair is recorded unsettled and drops no candidate (L56).
R-H9: PASS. Nothing is closed; D4 is unranked, not dropped.
R-H14: PASS. No state move; new content (cap rule, run labels, re-read after BESTGAIN).
R-H5: FAIL. The contract has no Lookups section (WORKER_GUIDE section 4). L3 reads only what is "named unchanged" in rev 1.4, and Lookups is not named; CHANGES L59 says "lookups point to theory/THEORY.md" but none is written. So theory relied on, facts used, assets reused and produced, tried-before and movement history are not stated for rev 1.5. Rev 1.4's section predates DF63, DF64 and DF67, which were measured on these four states. Required: add the section (short), with those facts, the reused states (knowledge/ASSETS.md L60), the products of s5c_readout15_ce_s5 and their paths, closed/INDEX.md lines consulted, stuck loop no.
R-H1: PASS. D3 at rho_24 is stated as a change from its signed cap (L23), and rho_32 is logged as a record.
R-H3: PASS. K is named (24; 32 as record).
R-H4: PASS. S is published SOAP at its tuned rate 0.025; one count rule for C_i (table L27-L32).
R-H11: PASS. L56 carries 1 seed, CE only, single problem, 4 states, one step, preliminary.

Finding 2 (non-blocking; knowledge's area also). L12 releases P1 and P2 on BESTGAIN's OH1 v4 readings and says of D6's gain that "a better gain is not excluded". On these four states more is already measured: DF67 puts the best uniform order-1 gain at 0.329 / 0.348 / 0.426 / 0.501 (oracle, SOAP's scale) against one-block pooled 0.207 / 0.131 / 0.087 / 0.067, and DF63's real-loss A1 - A0 has the pooled gain behind fixed 0.1 at k = 500 and 550. D6's shadow ppool gain is a different estimator (DF8 medians 0.161, 0.156, 0.102, 0.095), also far below those best uniform values. The release itself stands (BESTGAIN has reported, rev 1.4's condition), but the D6 label should cite DF67/DF63, so that a pair settled against a D6 arm is read as a statement at that gain, not about D6's step rule.

ROW: BLOCK
VERDICT: BLOCK
QUOTE: bs_optimizer/active/inbox/2026-12-14_0219_propose-next_active.md | This file is the contract. What is named "unchanged" below is read in rev 1.4; everything changed is written here.
QUOTE: bs_optimizer/active/inbox/2026-12-14_0219_propose-next_active.md | BESTGAIN read it on OH1 v4 states, not on these; its CE per-step best g is censored at 1, so a better gain is not excluded

## Rev 1.5 revised (closed row, delta round with whole-contract premise check), 2026-12-14, contract md5 ac4fb739435108c3d5916181102ae291 (closed expert fork, job 20261214-030734_S5COMMON_audit_c3aa, HEAD 8524404)
CONTRACT: bs_optimizer/active/inbox/2026-12-14_0219_propose-next_active.md md5 ac4fb739435108c3d5916181102ae291
DECISION: DERIV S4's one-step per-flop ranking among D3 and D6's arms at 15% precision

RULINGS: (BEST_STEP.md md5 3840590332a7191c9955fa8656912262, verbatim)
- L9: - **Definition.** The best step is the lowest-loss step inside the region of convergence $R$ of the expansion of the network in its weights about the current weights (§3). The only cap is the edge of $R$. There is no ball, damping, radius, fraction or trust level, and no frozen kernel; nothing is truncated.
- L21: - No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result.
- L191: - Anything about more than one step or about the final loss.
Obeyed: caps are labelled root-test estimates with the labelled 0.999 guard (contract L23); Δ₁ stays beside the real-loss ΔL_F; every row is one step, not training per flop (L56).

Diff from the version audited above (d5fd9c9c, commit 97834e6 to 8ef4184): L17 (the readout13 statement), the new Lookups section (L58-L65), and the CHANGES line. No method, arm, cap, cost, prediction or reading rule changed.

First item, R-H0c: NOT_DONE_BEFORE. closed/INDEX.md and closed/SUMMARY.md read whole at HEAD: no closed, held or retired line ran a per-flop pair test on common states. s5c_readout13_ce_s5 measured nothing (done.txt L203/L204 exit=6; S5COMMON_theory.md L233, L284), so the readout is not a repeat; the replay states are reused, not rerun (the four state files are on disk).

R-H0p (whole contract): PASS for this row, as in the section above. No theory object is made an option; S is a reference point; an unsettled pair is recorded unsettled and drops no candidate.
R-H9: PASS. Nothing is closed; D4 is unranked, not dropped.
R-H14: PASS. No state move; loop no (L65).
R-H5: PASS. My block on d5fd9c9c is met: the Lookups section is present (L58-L65) with theory relied on, facts used (DF63, DF64, DF67 added), assets reused and produced, closed lines consulted with what differs, and movement history. ASSETS.md L60 and L205-L208 and closed/INDEX.md L16, L19, L20, L22, L29 hold what is cited.
R-H1: PASS. Candidates and caps unchanged since d5fd9c9c.
R-H3: PASS. K named (24; 32 as record).
R-H4: PASS. S is published SOAP; states trained at rate 0.025.
R-H11: PASS. L56 carries 1 seed, CE only, single problem, 4 states, one step, preliminary.

WORDING (never block)
- W11: finding 2 of the section above still stands. L12's D6 label says "a better gain is not excluded", while on these four states DF67 reads the best uniform order-1 gain above the one-block pooled gain at every state (oracle; a different pooled estimator from D6's ppool). DF67 and DF63 are now in Lookups; cite them in the label, so a pair settled against a D6 arm is read as a statement at that gain.
- W12: "Tried before" (L64) names closed lines only. A1 stage 3 / F20 (stand-in corners) and the D3 run and D6 TEST, which rev 1.4 listed, are not named as tried-before (DF6, DF10 and F20 appear as facts only).

ROW: PASS
VERDICT: PASS
QUOTE: bs_optimizer/active/inbox/2026-12-14_0219_propose-next_active.md | None ran this pair test. What differs: independent numerator and one cap rule for the ranked three.
QUOTE: bs_optimizer/active/inbox/2026-12-14_0219_propose-next_active.md | one run attempted (s5c_readout13_ce_s5, nothing measured). Stuck loop: no.
