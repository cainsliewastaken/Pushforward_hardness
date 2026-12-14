# P7i2 rev 1 — closed row, round 1 (CLOSED ADMIN fork of the calibrated closed master closed_admin:cm), 2026-11-30
Brief: ACTIVE master am3 (socket 1205759 = ROSTER.json active role at HEAD e8962f3). Gate ID P7i2. Findings marked STRUCTURAL (blocks) or WORDING (never blocks; owner rule, CHARTER appendix "Structural vs wording vs code").
RULES_AT: 1919c28 HEAD: e8962f3 FRAME_DIFF: read
CONTRACT: bs_optimizer/active/inbox/2026-11-30_1745_active-admin_P7i2-lag-convergence-why-rev1.md, md5 0bdad002ffce6e6481fbfd931f923994

Frame diff read (1919c28..HEAD, CHARTER +28, SWARM_SETUP +31). Used here: "R is not the focus"; "Structural vs wording vs code"; "Lagged-kernel reuse allowed in designs" (older appendix); SWARM_SETUP L43–44 "Every missed prediction is routed" / "A miss is routed by the theory admin, in the scoring fork"; "What the two-blocks step-back is for" (loops vs real findings).

RULINGS: (BEST_STEP.md md5 3840590332a7191c9955fa8656912262, verbatim from held/masters/closed/RULINGS.md)
- L21: - No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result.
- L22: - Null space: nothing in the kernel's null space is fitted; the kernel is the one at the end of the step.
- L191: - Anything about more than one step or about the final loss.
Obeyed? L21: u_L = −G_{k−L}⁺(Pḡ) is an order-1 operator at a lagged kernel; the contract treats it as a stand-in (L47 "u_L as a stand-in, CHARTER L393"), not a theory statement. No fraction or damping enters; the 0.05 in the reading rule is the run's CG tolerance, a decision threshold, not a step input. Obeyed. L22: the task measures exactly the part of Pḡ outside range(G_{k−L}), i.e. what a lagged operator cannot fit; it reports it as a design error ("an additional information-type error that grows with L", L7), not as a statement about the end-of-step kernel. Obeyed. L191: one-step, fixed-state computations only; no end-loss claim. Obeyed.

## R-H0p (whole contract, BEST_STEP terms): PASS
- Why-question (L3): why 11 of 12 lagged solves hit the cap; causes (o) rho_of overflow, (a) symmetry-null residue after the E9 projection, (b) genuine null directions of G_{k−L} that ḡ(θ_k) reaches. Readings are about a stand-in solver and a stand-in operator, not about the theory. Allowed.
- (o) is ruled out from the code path (L15–16), not from a run: cg_r5 (bench/a1late.py md5 b4d53f1f…, L1251–1296) contains no rho_of call (checked: 0 occurrences in L1251–1296; rho_of is called at L569, L583 on finished iterates). The overflow is a software fault routed to RHOFIX (commit 283b188, CODE PASS cam), never read as evidence about the theory. Allowed (owner, "Divergence inside R is a software bug"; E10 item 5 class (ii) concerns non-finite losses; none is used here).
- Non-convergence is read as (H1) failing for the lagged right-hand side (L19), with R-H2b's three checks done in the scoring fork (P7_theory.md L704; request file "Not a gap in the theory: the object needs (H1) (E11)"). No theory gap is claimed. Allowed.
- Lagged-kernel reuse (owner, "Allow, labelled"): the task measures the lag's error component f_L directly; the decision (L7) feeds DERIV's valuation of a lagged Ĝ⁺, never calls it the theory's kernel. Allowed.
- Reading rule (L29–33): (a)/(b)/mixed from f_L across projection depths 6/20/50 and against 0.05; "deterministic computations at fixed states, so there is no sampling SE". No distributional form, no bar, no reference optimizer. Allowed. (Note, not my row: f_L is defined on the sample set D through Ψ_D(θ_{k−L}); the theory admin may want that stated, see W4.)

## R-H0c: NOT_DONE_BEFORE
- P7 rev 5.1 item 2 (RUNS.md L447, p7r5_item2; P7_theory.md L704 SCORED missed): measured r(L) from CG iterates, 4/15 converged, "(H1) not shown" at 11 of 15 (k, L). It never measured the non-range part of Pḡ; tm3's CG-floor figures (0.09 at L = 5, 0.13–0.19 at L = 10, 0.24–0.57 at L = 30–100) are stated as upper bounds (request file; contract L20). P7i2's LSQR minimum-norm residual and the projection-depth series are new quantities. Not a repeat.
- P7 items 1, 3 and P4 (merged into P7 as item 3, STATUS "P4 … merged into P7 (item 3)", owner): memory horizon / kernel drift; not touched.
- A1-T-rootlin (STATUS: on_hold_inconclusive, "not scheduled: no affordable outcome changes a pending decision", 3 revive triggers): root test against the linearised edge. P7i2 computes no R and no edge; the only root-test mention is RHOFIX's normalisation of u (L56). Not touched.
- C9 (no study of the root test's stability so it can serve as the edge) and C10 (no certification of the exact edge): not touched.
- F20 / A1 stage 3 CG corners: L = 0 only (contract L21; FACTS F20). Not a repeat.
- DSCOUT rev 2 D5 (L26 of active/inbox/2026-11-30_1614_active-admin_design-scout-rev2.md): "precondition: the P7 item-2 why-task". P7i2 is that precondition; it does not run D5.
- Log claims checked against $SCRATCH/hn_logs/bso_P7r5_item2/item2.log (md5 c018254f…, as RUNS L447): L = 0 converged at k = 500/550/400 in 663/649/628 iterations, true residual 0.04998/0.04564/0.04969, φ 0.0913/0.0903/0.0862 (contract "628–663 … φ 0.086–0.091": matches); lagged φ 1.997–7.870 (matches "1.997–7.87"); the only converged lagged solve is k = 550 L = 5, φ 0.0853 (matches); NaN ρ̂₃₂ lines L139, L171, L316, L440, L472 all read "no r at cap 32" on solves stopped at the cap (matches).

## STATUS and loop check (R-H14)
- STATUS.json at HEAD, P7: "status": "on_hold_inconclusive", "next": "revive if a design reuses a lagged operator (D5) or needs L; code fix for rho_of (cam)", stage "rev 5.1 ran: missed (L rule unreadable; rho_of overflow bug); not needed now (am2), L=10 labelled interim fallback". P7 carries no "history" list; no P7i2 entry exists.
- Is opening P7i2 required anyway? SWARM_SETUP L43–44: a missed SCORED line gets a why-task (or a MISS-ROUTED no-task line). p7r5_item2 is missed (P7_theory.md L704); tm3 filed the request (active/inbox/2026-11-30_1606_theory-admin_p7r5_item2-miss.md); am2 answered "NOT NEEDED NOW (no contract)" with a revive trigger: "a design contract enters audit that reuses a lagged GN/kernel operator (D5, or any lagged-operator design under CHARTER L393), or the late-phase design needs L" (active/inbox/2026-11-30_1610_active-admin-am2_P7-miss-answer.md). P7_theory.md has MISS-ROUTED lines only for p7r5_item2_cost, not for p7r5_item2.
- Is the trigger met, and is anything new? Yes: DERIV (the owner's main line, 68c9b8f) entered audit after 16:10 and values refresh L and a lagged Ĝ⁺ (DERIV rev 1.6 L40 "Kronecker/SOAP basis and refresh", L42 "[model: cost amortised over L steps; §8 L191] for refresh L", L107 "project x onto range(G) for a lagged Ĝ"; the same line is L102 of rev 1.7). Also new: RHOFIX (283b188) and DSCOUT rev 2's D5 precondition. The contract is a new item with a new method and quantity (LSQR non-range fraction; projection depth), not P7 rev 5.1 re-run.
- Verdict: NOT a stuck loop (R-H14 PASS). P7 itself stays on hold; P7i2 is a new why-task. The contract's movement line (L50) gives "new method, new quantity" but not the revive trigger now met (W1).

## Row
- R-H9 (closing): PASS. No closure language. L7's "sets whether D5 … can be revived" reads a 1-seed, 1-state result as a gate on D5's revival; it gates a precondition, it closes nothing, but label it (W2).
- R-H14: PASS (above).
- R-H5 (Lookups present and accurate): PASS. Lookups (L46–51) cite theory (E9, E11, E12, O3/O4), the run (RUNS L447), P7 rev 3 item 2, F20, the calibration miss (am2's GO call, P7_active.md L414), movement and related tasks. Wording gaps W1, W3.
- R-H1 (object identity): PASS. u_L named a stand-in; f_L defined (L28) with its truncation; "|u| 5.6–9.7, against 0.39–0.58 when converged" (L18) are the log's "(H1) ratios … |u|" values (5.631–9.674 lagged; 0.394–0.581 converged), not norms of u (the absolute |u| reaches 1.5e6 at k = 500 L = 100); name them ratios (W5).
- R-H3 (truncations): PASS. Finite LSQR iterations with a printed stop rule; projection rounds 6/20/50 as a parameter; order-1 operator stated through "u_L as a stand-in".
- R-H4 (baseline): N/A for a comparison; the states are published SOAP 0.025, seed 5 (P7 rev 5.1). PASS.
- R-H11 (seeds and states): PASS. "1 seed, 1 state per k, CE, preliminary" on everything (L34, also L4).

## Findings
- STRUCTURAL: none.
- W1 WORDING (R-H14, R-H5): the movement line (L50) should cite am2's revive trigger (P7-miss-answer, "a design contract enters audit that reuses a lagged GN/kernel operator … or the late-phase design needs L") and name DERIV rev 1.6/1.7 (L40, L42, L107 / L102) as the design that meets it, beside "new method, new quantity".
- W2 WORDING (R-H9, R-H11): L7 "The same answer sets whether D5 … can be revived": add "1 seed, 1 state per k, preliminary; not a closure of D5".
- W3 WORDING (R-H5): DERIV is cited as rev 1.6 (L7, L51); the current revision is rev 1.7 (2026-11-30_1800_…), where L107's line is L102. Cite the revision the decision serves.
- W4 WORDING (note for the theory row, R-H0p context): f_L is defined on the sample set D through Ψ_D(θ_{k−L}); at L = 0 the right-hand side ḡ(θ_k) = Ψ_D(θ_k)ᵀg/n lies in the row space by construction, so (b) at L > 0 is the row-space rotation between θ_{k−L} and θ_k. Stating this frames "(b) genuine null directions" correctly; the size is the measurement.
- W5 WORDING (R-H1): L18 "|u| 5.6–9.7, against 0.39–0.58 when converged": these are the log's (H1) ratios for |u|, not |u| (absolute values reach 1.504e6 at k = 500 L = 100, item2.log L163). Name them "(H1) |u| ratio".

QUOTE: bs_optimizer/active/inbox/2026-11-30_1745_active-admin_P7i2-lag-convergence-why-rev1.md | cg_r5 (bench/a1late.py L1251–1296, md5 b4d53f1f…) does not call rho_of.
QUOTE: bs_optimizer/active/inbox/2026-11-30_1745_active-admin_P7i2-lag-convergence-why-rev1.md | Movement: P7 on_hold_inconclusive; this is a new why-task from the routed miss.
QUOTE: bs_optimizer/active/inbox/2026-11-30_1610_active-admin-am2_P7-miss-answer.md | a design contract enters audit that reuses a lagged GN/kernel operator
QUOTE: bs_optimizer/active/inbox/2026-11-30_1752_active-admin_DERIV-perflop-update-rev1.6.md | project x onto range(G) for a lagged Ĝ
DECISION: how DERIV S1/S3 (rev 1.6, L40, L107) values a lagged operator estimator
R-H0c: NOT_DONE_BEFORE
SIGN gate=P7i2 role=closed rule=R-H0c verdict=NOT_DONE_BEFORE by=closed_admin:cm contract_md5=0bdad002ffce6e6481fbfd931f923994 items=R-H0c
ROW: PASS
SIGN gate=P7i2 role=closed rule=ROW verdict=PASS by=closed_admin:cm contract_md5=0bdad002ffce6e6481fbfd931f923994 items=R-H0p,R-H9,R-H14,R-H5,R-H1,R-H3,R-H4,R-H11
# format: counted QUOTE from closed/ (no verdict change), 2026-11-30
QUOTE: bs_optimizer/closed/README.md | What stays closed: the A1-T-asym task itself, i.e. studying or stabilising the estimator so that it can serve as the edge.
# format: DECISION from committed P7i2_active.md (rev 1.4 L7 verbatim; no verdict change; CARRIED 76185804 <- 0bdad002 roles=knowledge,closed, P7i2_active.md L78), 2026-11-30
DECISION: what DERIV rev 1.8 S1/S3 (refresh L, L43; operator lag via M-op, L64) uses as the cost and the size of a lagged operator estimator.

## Rev 1.5 delta (closed row), 2026-11-30, contract md5 1b276ac94b72b0848569c2635efb4a59
RULES_AT: 1919c28 HEAD: 6912715 FRAME_DIFF: read
CONTRACT: bs_optimizer/active/inbox/2026-11-30_2018_active-admin_P7i2-lag-convergence-why-rev1.5.md md5 1b276ac94b72b0848569c2635efb4a59
RULINGS: (BEST_STEP.md md5 3840590332a7191c9955fa8656912262, verbatim)
- L21: - No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result.
- L22: - Null space: nothing in the kernel's null space is fitted; the kernel is the one at the end of the step.
- L191: - Anything about more than one step or about the final loss.
Obeyed? L21: δ = τ·λ_max is a truncation parameter of the computation of the stand-in u_L = −G_{k−L}⁺ḡ (labelled "[truncation: δ and tol, parameters]", rev 1.4 L33, kept in rev 1.5 Method 1), read only at small τ with a baseline admission rule; it is not a damping of the theory's step (compare Theorem 5.6's ι, "only the limit ι→0⁺ is used"). Obeyed. L22: u_L is a lagged-operator stand-in, labelled (BEST_STEP §4, CHARTER L393 cited in Lookups); ê(L) is E11's G_k-norm loss against the current operator. Obeyed. L191: no multi-step or final-loss claim; the outcomes are an interim DERIV input "1 seed, 1 state, preliminary". Obeyed.

### R-H0p (whole revision): PASS
- Pre-registration timeline (git and file times): k = 500 outputs written 2026-11-30 20:13:01 (bso_P7i2/solve_k500/out/results.json, solve.log mtime); tm5's scoring committed 5112279 at 20:17:25 (P7i2_theory.md L342–356, incl. "SCORED: p7i2_solve_k500_side … | missed" L351 and the WHY-OPEN L356); rev 1.5 committed 454bd3e at 20:19:31. So the new side rule (τ = 1e-6 primary, admission ê(0, τ) ≤ 0.05) was chosen AFTER the k = 500 result was known. Rev 1.5 says so and draws the right consequence: "k = 500 is NOT re-read under this rule. Choosing the rule after seeing k = 500's result and then applying it there would be post hoc." (rev 1.5 L19). The rule is applied only to k = 400, where no data exist ($SCRATCH/hn_logs/bso_P7i2/ holds solve_k500 and smoke_cpu only; no damped solve at k = 400 anywhere). Rule fixed before its data: not post hoc. This differs from T6BIAS's one-sided ruling, which was applied to the very readout it was chosen after.
- The k = 500 result is kept and labelled under the old rule: "The k = 500 τ = 1e-6 numbers (ê(5) 0.125, ê(10) 0.555, ê(30) 0.930; baseline 0.00084) stay a preliminary, descriptive reading (tm5), cited only as such." (L19); the original SCORED lines stand (P7i2_theory.md L345–351). The DERIV outcome uses k = 500 only as "a descriptive companion only" (L10). Pass.
- Outcomes (L9–L12) cannot close anything: an unresolved side keeps "DERIV keeps refresh L [open]". Labels "1 seed, 1 state, preliminary" (L10). No bar, no §8 claim, no distributional model. The 0.2 threshold is "disclosed, not derived; the decision is conditional on it" (L13). Pass.

### CHANGE 2 (new state k = 400): R-H0c NOT_DONE_BEFORE, R-H5 PASS
- Item 2 (P7 rev 5.1) has k = 400 (RUNS L447: "states k 500/550 (rule) and 400 (reported)"; results.json 31fc66ff… keys '500','550','400'; item2.log L318–324: replay check and undamped CG at k = 400). Rev 1.5 cites it accurately: "item 2 has k ∈ {400, 500, 550}; at k = 400 only undamped CG iterates, lagged solves capped, NaN ρ̂ at L = 30/100" (L23). Rev 1.5 computes something item 2 never did at k = 400: a damped u_L(τ) by CG on G_{k−L} + δI and E11's ê(L, τ), under a new side rule. Not a repeat; the difference and why it can change the answer (item 2's lagged solves were capped and unreadable) are stated.
- The state is the same trajectory (published SOAP CE rate 0.025, seed 5; "the F20/P7 replay", L29), reconstructed by replay and checked against item 2's L_D at k = 400 (item2.log L318: "L_D 2.6399560149 … rel 0"). It is not a saved state file, so there is no state md5 to cite; the replay check is the identity check. Rev 1.4's k = 500 run is "cited, not repeated, not re-read" (L24, L56). Pass.

### R-H14: PASS (not a loop)
- STATUS.json P7: status "on_hold_inconclusive", next "P7i2 (why-task for item 2, signed rev 1.4, 27e74d6) runs after the RHOFIX install and its solver code audit"; the entry has no history list, and P7i2 has no STATUS entry (coordinator's record). P7 stays on hold; P7i2 continues as the why-task for the k = 500 miss under tm5's WHY-OPEN p7i2_solve_k500_side (P7i2_theory.md L356). Rev 1.5 brings a new state, a new pre-registered rule and a new τ pair: new each time, not a loop.

### Diff scan (rev 1.4 → 1.5), closed area
- No closure language. The "unresolved at both" branch ends the task with "`MISS-ROUTED: p7i2_solve_k400_side | no task: …` (reason and revive trigger written then)" (L11), while "DERIV keeps refresh L [open]": the question stays open, so this is an end of the why-task, not a closure of the lag avenue (R-H9 PASS). Its reason is given in part ("a second unresolved state means the cut solve at these τ cannot place ê(L) on this bench at this cost"); the revive trigger is deferred (W-a).
- R-H1: u_L(τ), d and ê(L, τ) named as stand-ins/E11 quantities. R-H3: τ, tol and caps are parameters. R-H4: no optimizer comparison. R-H11: 1 seed, 1 state labels present. R-H5: Lookups list item 2 and rev 1.4's run.
- CHANGES classification: items 1–5 STRUCTURAL (incl. CHANGE 2, "STRUCTURAL (theory, knowledge, closed)"), 6–7 WORDING. Correct.

### Findings
- W-a WORDING: write the MISS-ROUTED branch's reason and revive trigger now, not "then" (e.g. a cheaper solver for the near-null tail, or a further state), so the end is pre-registered like the side rule.
- W-b WORDING (for the knowledge row): RUNS.md L512 shows p7i2_solve_k500's SCORED column as "pending", though tm5 scored it at 5112279.
- W-c WORDING: name the replay target for k = 400 as item 2's L_D 2.6399560149 (item2.log L318), since there is no saved state file to cite by md5.
- No STRUCTURAL finding.

QUOTE: bs_optimizer/closed/SUMMARY.md | No closure from one seed, an untuned or re-implemented baseline, or a setup with an open bug.
QUOTE: bs_optimizer/active/inbox/2026-11-30_2018_active-admin_P7i2-lag-convergence-why-rev1.5.md | k = 500 is NOT re-read under this rule.
DECISION: what DERIV's refresh L (DERIV rev 1.10 S1/S3, held [open]) uses as the size of a lagged operator estimator's loss ê(L), read at one new state under a rule fixed before its data.
R-H0c: NOT_DONE_BEFORE
SIGN gate=P7i2 role=closed rule=R-H0c verdict=NOT_DONE_BEFORE by=closed_admin:cm contract_md5=1b276ac94b72b0848569c2635efb4a59 items=R-H0c
ROW: PASS
SIGN gate=P7i2 role=closed rule=ROW verdict=PASS by=closed_admin:cm contract_md5=1b276ac94b72b0848569c2635efb4a59 items=R-H0p,R-H9,R-H14,R-H5,R-H1,R-H3,R-H4,R-H11
# format: DECISION from committed P7i2_active.md (contract md5 76289b27; no verdict change; closed carries 1b276ac9 -> 1d406bff -> 76289b27 (P7i2_active L162, L185)), 2026-11-30
DECISION: what DERIV's refresh L (DERIV rev 1.10 S1/S3, held [open]) uses as the size of a lagged operator estimator's loss ê(L), with its τ-spread (not an error bound) and d's bias stated separately, read at one new state under a rule fixed before its data.

## Contract active/inbox/2026-12-14_P7i2.md (closed row), 2026-12-14, md5 c05bfb437d1fe98536ce62d2a5d1f0bf
Job 20261214-022703_P7i2_audit_25b8 (fork of the closed expert), HEAD f0458da. Whole contract read.
CONTRACT: bs_optimizer/active/inbox/2026-12-14_P7i2.md md5 c05bfb437d1fe98536ce62d2a5d1f0bf

RULINGS: (the BEST_STEP §0–§1 rulings and §8 non-result this contract touches)
- L21: - No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result.
- L22: - Null space: nothing in the kernel's null space is fitted; the kernel is the one at the end of the step.
- L191: - Anything about more than one step or about the final loss.
Obeyed. L21: δ = τ·λ_max is a truncation parameter of the computation of the stand-in u_L ("[truncation: δ = τ·λ_max, tol 1e-4]"), ê is "an order-1 readout (R dropped, kernel at θ)", no theory step uses it. L22: u_L is a lagged stand-in; the projection ladder removes the part of ḡ outside range(G_{k−L}) (THEORY §2.8). L191: one state, one step; no multi-step claim.

### R-H0p (whole contract): PASS
No option or reading rule makes a claim about R, the cap or the best step. ê(L) is named a stand-in readout and "not the lag of SOAP's Kronecker statistics". 0.2 is "a printed label only"; no optimizer is a bar; the τ-spread is called "not an error bound".

### Already tried (R-H0c first): NOT_DONE_BEFORE
- $SCRATCH/hn_logs/bso_P7i2/ holds solve_k500 and two CPU smoke folders only; no solve_k400_t6 or _t3. done.txt has p7i2_solve_k500 and no k = 400 label.
- DF5 (k = 500, 6 rounds, old reading rule, side not delivered): another state; cited, not re-read.
- DF40 (e(L) at θ_400 from 250 CG iterations, residuals 0.13–0.21) and DF27 (p7r5_item2 at k = 400: undamped, lagged solves at the cap): same state, unconverged, undamped, no projection ladder. A damped, tolerance-stopped solve with the projection carried to 200 rounds is a different quantity and can change the answer.
- closed/INDEX.md: P7 on hold, revives when P7i2 is DONE; this contract is that task. C9, C10 untouched (no R or edge computed).
- E9R's request to P7i2 (active/inbox/2026-12-14_E9R.md, "print ê(L, τ) at 50 rounds beside the 6-round value") is answered by the ladder r ∈ {6, 20, 50, 200}.

### Row
- R-H9: PASS. "The lag avenue is not closed by this outcome", with a revive trigger; see W1.
- R-H14: PASS. STATUS.json P7i2 history has its first record only; since rev 1.7 the content changed (projection ladder, guard, reading rule, launcher). Not a loop.
- R-H5: PASS. Needed? and Lookups present; k = 500 cited, not repeated. DF5's values 0.125 / 0.555 / 0.930 match knowledge/facts/DF5.md. DF27 is missing from the facts (W3).
- R-H1: PASS. G, ḡ, u_L, d carry stand-in or truncation labels; ê is not called the excess of the best step.
- R-H3: PASS. δ, tol, caps and projection rounds are stated parameters.
- R-H4: N/A (no optimizer comparison; the state is on published SOAP, md5 d90c23e2…).
- R-H11: PASS. "1 seed, 1 state, preliminary".

### Findings (all WORDING; none blocks)
- W1 (R-H9): the unresolved-at-both line says the second state "shows the cut solve cannot place ê(L) on this bench at this cost". An unresolved leg can also come from the 60-min lane limit, a failed guard b_r or a failed |ê_200 − ê_50|; none of these is evidence about placing ê(L). The MISS-ROUTED line should name which rule failed and claim no more than that; a lane cut or a failed guard is a rerun or a longer ladder, not an end.
- W2 (R-H9, follow-up): in that branch P7i2 ends DONE, which fires closed/INDEX.md's revive condition for P7 ("Task P7i2 reaches DONE") with ê(L) unresolved. State what P7 then does (L = 10 stays the interim fallback, its derivation still open), so closed/INDEX.md can be edited in the same commit with the new revive trigger.
- W3 (R-H5): cite DF27 (lagged solves at k = 400 hit the cap; L = 10 fallback) beside DF40 under R-H0b and Lookups.
- W4 (R-H5): THEORY.md line numbers: at HEAD L173 is Theorem 2.5's "not the best step's excess" paragraph holding the lagged stand-in and L708 is the lag row; the working tree has moved them. Cite by section.

QUOTE: bs_optimizer/active/inbox/2026-12-14_P7i2.md | The lag avenue is not closed by this outcome.
QUOTE: bs_optimizer/active/inbox/2026-12-14_P7i2.md | The k = 400 reading has not been run
DECISION: what theory/THEORY.md §5.14(e) carries for the row "value of an operator lag L" (now open), and so whether the next operator-class candidate may reuse an operator of age L = 5 or 10; and whether P7 comes off hold.
R-H0c: NOT_DONE_BEFORE
ROW: PASS

## Contract active/inbox/2026-12-14_P7i2.md (closed row), revision "closed from saved output", 2026-12-14, md5 3dfcbaa937eabfc0fa1ad187d702808d
Job 20261214-050422_P7i2_audit_b06f (fork of the closed expert), HEAD 2100031. Whole contract read; diff against md5 c05bfb43 (2182995 to 7d812d4) read.
CONTRACT: bs_optimizer/active/inbox/2026-12-14_P7i2.md md5 3dfcbaa937eabfc0fa1ad187d702808d

RULINGS: (the BEST_STEP §0–§1 rulings and §8 non-result this contract touches)
- L21: - No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result.
- L22: - Null space: nothing in the kernel's null space is fitted; the kernel is the one at the end of the step.
- L191: - Anything about more than one step or about the final loss.
Obeyed. L21: δ = τ·λ_max and the projection rounds are labelled truncations of a stand-in solve. L22: u_L is a lagged stand-in. L191: one state, one step.

### R-H0p (whole contract): PASS
No theory object is a design choice, no optimizer is a bar, ê(L) is a named stand-in readout, 0.2 decides nothing. The Result claims no limit and no bound from the 200-round values.

### Already tried (R-H0c first): NOT_DONE_BEFORE
- The revision runs nothing and builds nothing. The one run of this question is its own p7i2_solve_k400_t6 (done.txt, exit=5; DF72), with no ê(L) read at any lag; no closed/ entry holds the reading.
- The open reading goes to P7i2.m1 (direct projection from this run's saved vectors; notes P7i2.m1_closed/theory/knowledge/code). One product, one run. A rerun of the same ladder would repeat DF72.

### Row
- R-H9: PASS. Not a closure: "the §5.14(e) lag row stays [open] from this task", with a named live follow-up (P7i2.m1) and theory's MISS-ROUTED. The pre-written branch whose wording claimed more than the run shows (W1 of the previous section) is stated not to apply.
- R-H14: PASS. STATUS.json P7i2 history holds its first record only; no move back to a directory.
- R-H5: PASS. Needed? and Lookups present; DF72 and DF5 cited for what they hold (see W2).
- R-H1: PASS. G, ḡ, u_L, d keep their stand-in and truncation labels.
- R-H3: PASS. δ, tol, caps, rounds stated.
- R-H4: N/A. No optimizer comparison.
- R-H11: PASS. "1 seed, 1 state, preliminary" (reading rule; DF72).

### Findings (all WORDING; none blocks)
- W1 (R-H9, follow-up; the closed role's own upkeep): when P7i2 goes DONE, P7's revive condition in closed/INDEX.md fires with no ê(L). The P7 row is then edited in the same commit as the state change: DF72 read no ê(L), the reading is P7i2.m1's, L = 10 stays the interim fallback (not derived), and what remains to settle P7's item 2 is that reading.
- W2 (R-H5): Lookups still reads as before the run: "Facts and assets" omits DF72 and DF27; "Produces" lists `…_t3`, which is withdrawn; "Tried before" omits p7i2_solve_k400_t6 itself.
- W3: "Code change" and the first two Verification bullets still read as owed work; mark them superseded, as the third bullet is.
- W4 (follow-up of a gap): "Lag of SOAP's own Kronecker statistics ... if ê(L) here is small" now hangs on P7i2.m1's ê(L); P7i2.m1's scoring carries that condition (its Left open lists the gap without it).

QUOTE: bs_optimizer/active/inbox/2026-12-14_P7i2.md | the §5.14(e) lag row stays [open] from this task
QUOTE: bs_optimizer/active/inbox/2026-12-14_P7i2.md | P7 keeps L = 10 as its interim fallback, labelled not derived, until P7i2.m1 reads
DECISION: what theory/THEORY.md §5.14(e) carries for the row "value of an operator lag L" (now open), and so whether the next operator-class candidate may reuse an operator of age L = 5 or 10; and whether P7 comes off hold.
R-H0c: NOT_DONE_BEFORE
ROW: PASS
