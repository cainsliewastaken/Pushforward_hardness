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
