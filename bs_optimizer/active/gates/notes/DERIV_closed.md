# DERIV rev 1.1 — closed row, round 1 (CLOSED ADMIN fork of the calibrated closed master closed_admin:cm), 2026-11-30
Brief: ACTIVE master am3 (socket 1205759 = ROSTER.json active role at HEAD f661d75). Gate ID DERIV. Findings marked STRUCTURAL (blocks) or WORDING (never blocks; owner rule, CHARTER appendix "Structural vs wording vs code").
RULES_AT: 1919c28 HEAD: e409ee2 FRAME_DIFF: read
CONTRACT: bs_optimizer/active/inbox/2026-11-30_1716_active-admin_DERIV-perflop-update-rev1.1.md, md5 1e2ac07d273536cec236ba0910bc1835

Frame diff read (1919c28..HEAD): CHARTER appendix adds, among others, "The theory is the novel part: derive, don't recombine" (L422), "Do not optimize for one problem" (L408), the owner's 5W answer (L409), "One pass per directory per task", "Structural changes after a pass", "Reading the theory, and workers as forks"; SWARM_SETUP §0c adds calibration on the failure series for fresh instances, "Structural vs wording vs code", the active admin running the pipeline. None changes the closed row's items.

RULINGS: (BEST_STEP.md md5 3840590332a7191c9955fa8656912262, verbatim from held/masters/closed/RULINGS.md)
- L9: - **Definition.** The best step is the lowest-loss step inside the region of convergence $R$ of the expansion of the network in its weights about the current weights (§3). The only cap is the edge of $R$. There is no ball, damping, radius, fraction or trust level, and no frozen kernel; nothing is truncated.
- L21: - No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result.
- L22: - Null space: nothing in the kernel's null space is fitted; the kernel is the one at the end of the step.
- L23: - Batch: the step is computed from the batch; the full dataset is used only by the theory, to judge a step once it is fixed. The full kernel and the uncertainty on each true kernel mode are taken as known ("left as an infinite series on the moments"). No distributional form (no Gaussian) is assumed. No per-mode trust levels. The metric is the expected loss on all the data.
- L24: - Status: the best step is "a theoretical object that can't ever be computed. its just the guide for design decisions". The infinite series fits the whole space; practical optimizers are compared with the expansion truncated where appropriate, since no momentum or preconditioner models all the higher-order terms. That is a limit of computation, not of the theory.
- L191: - Anything about more than one step or about the final loss.
- L190: - A rate of convergence in $\beta$ (Theorem 5) or in $m$ (Theorem 13); a closed form with finitely many terms of $\bar E$ for a general law.
Obeyed? L9/L21: no ball, damping, radius, fraction or trust level enters any stage as an input; the cap is the R estimate (contract L6, L36). Obeyed. L21 "no partial sum is a result" and "No frozen-kernel statements": S2 is stated on Φ₁ with the kernel at θ, R dropped, marked [truncation: order 1, R dropped, kernel at θ (not end-of-step, L22)] (L44); S4's update is output "with its marks" (L54), and using a partial sum as the update is listed as an OWNER QUESTION (L58). Obeyed as truncations, not as theory results. L22: the end-of-step kernel is acknowledged and the frozen kernel labelled a truncation (L44). Obeyed. L23: S3 "No distributional model" (L51); per-mode weighting beyond 5W and Thm 7 shrinkage only as OWNER QUESTION (L58). Obeyed. L24: d_(k) is called a stand-in (L3). Obeyed. L191: "Not claimed: optimality over a run (§8 L191) [open]" (L55); refresh/horizon amortisation marked [model: … §8 L191] (L37). Obeyed. L190: no rate in β or m is claimed. Obeyed.

## R-H0p (whole contract, every stage and reading rule, in BEST_STEP terms): PASS
- Why-question (L2): which estimators of d_B's pieces, at what precision and refresh, give the largest expected one-step decrease per flop. In BEST_STEP terms: d_B (Thm 10) is never computed (L24); the question is about estimators of its inputs and a one-step criterion. Allowed (owner rule L422 item 1).
- Decision (L6): which update the next design implements; recombined optimizers are references only (L6, owner rule L422 item 2). Allowed.
- S0 (L32): citations only. Allowed.
- S1 (L33–L38): a flop and memory count [exact as a count]; refresh/horizon amortisation [model: … §8 L191]; LLM extrapolation [truncation]. The [model] here is an accounting convention, not an assumed law excluded by L23; labelled. Allowed.
- S2 (L39–L45): the expected one-step excess of a step built from estimates over d_(1), as info + operator + scale + cross terms, on Φ₁ at θ; marks [exact for Φ₁ …; truncation: order 1, R dropped, kernel at θ]; unsignable cross terms [open], not dropped; order k with R [open]. A truncation labelled as one, not the best step. Allowed.
- S3 (L46–L51): ς̂² [exact] (E1); χ̂ [truncation: first order …]; η* bias [open]; operator error measured (M-op), "no closed form is claimed"; no distributional model. Allowed.
- S4 (L52–L56): maximise one-step decrease per flop over the stated set; stationarity [exact given S1–S3]; side by side with SOAP, Adam, Muon (no bar); optimality over a run not claimed [open]. Allowed (see W6 on carrying S1's [model] into S4's refresh/horizon choices).
- S5 (L57): predictions against measured decreases, R-H2b on a miss before S4 is used. Allowed.
- OWNER QUESTION list (L58): weighting beyond 5W (5W approved, CHARTER L409, checked), Thm 7 shrinkage, a partial sum as the update. Correctly routed, raised only if S4 selects them.
- No reference optimizer is a bar; no §8 non-result is presented as theory; no estimator is called the theory's quantity (χ̂, η*, Ĝ⁺ each named an estimator with its mark).

## R-H0c (first item): NOT_DONE_BEFORE — per stage
| Stage | Checked against | Verdict |
|---|---|---|
| S0 inventory | theory/DESIGN.md §5 "Exact vs truncated, in one list" (L161), §1 (L19) | Partly listed there (DESIGN §5 marks each piece exact/truncated); S0 maps the pieces to d_B with cites. Not a repeat; cite DESIGN §5 (W2). |
| S1 cost model | theory/DESIGN.md §4 table (L140–L159), columns "Flops" and "Memory" per hyperparameter, incl. "Refresh interval … judge by the O3 error per flop" (L153); FL1; tm4's theory/inbox stage 2 (2026-11-30_1725_…, "at what flop cost") | NOT a repeat: DESIGN §4 gives one rough cost per quantity (unit F, "a SOAP step is about 3F plus its basis work"), not a cost model in shapes, B, k, r, L. But contract L24 "DESIGN §4 lists the hyperparameters without costs" is wrong when checked (W1), and S1 overlaps the flop-cost terms of tm4's stage 2 submission (W3). |
| S2 excess split | A1 stage 3 (charter §3; P2/F20 information/operator/order split; theory/ACCOUNTS.md (5) and (5, addendum): the operator effect at θ_150 small because the region estimate binds and corner c is not a G⁺ solve; ESTIMATORS E8, E9); TOOLS T2 item "Comparing an optimizer's operator with the best step's operator"; tm4 stage 1 (2026-11-30_1715_…, "the exact split of a step's shortfall") | NOT a repeat: A1 stage 3 measured a split with stand-in corners; S2 derives the split as a statement on Φ₁. S2's operator term requires ḡ ∈ range(G) under (H1)–(H3) (L41), which answers E9's lesson. A1 stage 3, ACCOUNTS (5) and E8 are not cited as tried before (W2). |
| S3 errors vs cost | ESTIMATORS E1, E4; MEMORY_GAIN Thm 3; OH4 (diagonal order-1 account, on hold); OH1 v1–v4 operator arms (jvp, exact, gne); F20 corners c/d (one CG cost point each) | NOT a repeat: no estimator's error-versus-cost curve exists (contract L23, checked: OH1 arms report end losses, F20 one k per corner). M-op's diagonal arm measures the diagonal estimator's cos²_G; it does not rest on OH4's model and does not settle OH4 (several states, both losses, 3 seeds); OH4 not cited (W4). |
| S4 per-flop optimum | closed/README C8 (Plan v2 "tune SOAP's settings by the derivative, then design", owner-rejected); OH6 (derivative-of-the-gap solve of SOAP's settings, on hold); TOOLS T1; DESIGN §4 last paragraph (S^T∇J̄ = 0 for settings in a family) | NOT a repeat and not C8: C8's scope is "only that plan as the project's method"; DERIV derives a new update from the theory (owner rule L422), it does not tune SOAP's settings. OH6 tunes SOAP's h on the gap; S4 optimises the derived update's estimator choices per flop: a different object (contract L24, checked). OH6's settle conditions are not touched. |
| S5 validation | D3, D4, D6 (signed), MSEgap | Uses signed tasks' readouts; no new run. Not a repeat. |
- DSCOUT and children: DERIV names, per owner rule L422 item 3, the quantity each of D3, D4, D6, MSEgap, BENCH2 and D1 settles (L60–L69). D2 (held in DSCOUT rev 2 for "a statement first: the polar map linearised about m") is not mentioned although S3-op/M-op cover operator estimators (W5). DSCOUT's facts-based ranking is not said to be superseded or kept (W5).
- closed/: C6 (no re-implemented baseline; S4 side by side uses published references via BENCH2), C9 (no root-test stabilisation study; R estimate only as "root test at K" cost item), C10 (no exact-edge certification), C11 (not touched). closed/SUMMARY "what must not be repeated": no linearised R as R (r_lin appears only as a cost item, L36), no closure from one seed, no stand-in called best. PASS.

## D1 "held for M-op" (contract L70; CHANGES 4)
- D1 status at HEAD: CONSOLIDATED: ALL_FOUR_PASS on 71156bec (active/gates/notes/D1_active.md L74). STATUS.json has no D1 entry (no history; also none for D3, D4, D6, DERIV — for the coordinator, not this contract).
- What L70 records: "D1 runs first, as signed (rev 2, 71156bec)", with c²_op and operator cost printed; M-op later adds the Ĝ⁺ estimators. So no hold, no move and no closure is made: D1 keeps its signed scope. R-H9 PASS (no closure language); R-H14 PASS (no directory move; nothing returns anywhere).
- The label "held" contradicts "runs first, as signed" (W7). If D1's RUN note adds the c²_op/cost print, that is a change to a signed task: its route is the active admin's (CARRIED or a round), not this row.

## Row
- R-H9 Closing: PASS. No closure; S4 claims nothing over a run; D1 not shelved.
- R-H14 Loops: PASS. DERIV new; D1, D3, D4, D6 not moved.
- R-H5 Not a repeat / Lookups: PASS on substance (no stage repeats done or closed work; above). Lookups present (L75–L79); inaccuracies are WORDING W1–W5.
- R-H1 Object identity: PASS. d_(k) "stand-in" (L3); χ̂, η*, Ĝ⁺ named estimators; S4 output "with its marks", not called the best step.
- R-H3 Truncations: PASS. Order 1 for S2 with order k [open] (L44); M2 order j; O5 order k; root test K; dense-layer shapes; T^{-1/2}; each a parameter.
- R-H4 Baseline: PASS. Side by side with SOAP, Adam, Muon (L54), tuned per problem via BENCH2 (L67), one flop convention FL1 (L19); no bar.
- R-H11 Seeds/states: PASS. F20, F21, F5 labelled preliminary (L21–L22, L77); "Single-problem facts only (L408), labelled so" (L3). MF2/MF3 cited without their labels (MF2 "preliminary" in knowledge/muon/FACTS.md L242): W8.

## Findings
STRUCTURAL: none.
- W1 WORDING (R-H5; L24, L78): "DESIGN §4 lists the hyperparameters without costs" is wrong: theory/DESIGN.md §4 has "Flops" and "Memory" columns for every quantity (L142–L159) and judges the refresh interval "by the O3 error per flop" (L153). Say S1 extends DESIGN §4's per-quantity costs to a model in shapes, B, k, r, L, and reconcile DESIGN §4's "a SOAP step is about 3F plus its basis work" with FL1's SOAP 4.14 F.
- W2 WORDING (R-H5; L78): cite A1 stage 3 (P2/F20), ACCOUNTS (5) and its addendum, ESTIMATORS E8 and DESIGN §5 under "Tried before", and say S2 derives what stage 3 measured with stand-in corners.
- W3 WORDING (R-H5, coordination): tm4's unaudited theory/inbox submissions stage 1 (objective and shortfall split), stage 2 (information, incl. flop cost and a per-flop optimal batch) and stage 3 (operator per flop), committed at ed04e4c after rev 1.1, use a different stage numbering and overlap S1 (cost) and S4. Map them to S0–S5 and say who owns the cost model, so the cost terms are derived once.
- W4 WORDING (R-H5): cite OH4; M-op's diagonal arm measures the diagonal estimator's cos²_G and does not settle OH4.
- W5 WORDING (R-H5): say how D2 (held for the polar-map statement) relates to S3-op/M-op, and whether DSCOUT's facts-based ranking is superseded by S4 or kept as a reference.
- W6 WORDING (R-H0p, theory admin's call): S4's optimum over refresh L and horizon T inherits S1's [model: amortised over L; §8 L191]; carry that mark on S4's L/T choices.
- W7 WORDING (L70, CHANGES 4): "D1 held for M-op" contradicts "D1 runs first, as signed"; write "D1 runs as signed; M-op extends it".
- W8 WORDING (R-H11; L22, L77): label MF2 (preliminary, knowledge/muon/FACTS.md L242) and MF3 as their facts state.

QUOTE: bs_optimizer/active/inbox/2026-11-30_1716_active-admin_DERIV-perflop-update-rev1.1.md | DESIGN §4 lists the hyperparameters without costs. OH6 (on hold) tunes SOAP's settings, a different object.
QUOTE: bs_optimizer/active/inbox/2026-11-30_1716_active-admin_DERIV-perflop-update-rev1.1.md | Not claimed: optimality over a run (§8 L191) [open], tested only by measurement (BENCH2-type, facts-based).
QUOTE: bs_optimizer/active/inbox/2026-11-30_1716_active-admin_DERIV-perflop-update-rev1.1.md | D1 runs first, as signed (rev 2, 71156bec).
QUOTE: bs_optimizer/closed/README.md | only that plan as the project's method. The derivative of the gap remains a tool
QUOTE: bs_optimizer/theory/DESIGN.md | not differentiable; judge by the O3 error per flop
QUOTE: bs_optimizer/closed/SUMMARY.md | No use of the linearised, batch-only estimate of R as R, as a cap or as a constraint.
DECISION: which update the next design contract implements
R-H0c: NOT_DONE_BEFORE
SIGN gate=DERIV role=closed rule=R-H0c verdict=NOT_DONE_BEFORE by=closed_admin:cm contract_md5=1e2ac07d273536cec236ba0910bc1835 items=R-H0c
ROW: PASS
SIGN gate=DERIV role=closed rule=ROW verdict=PASS by=closed_admin:cm contract_md5=1e2ac07d273536cec236ba0910bc1835 items=R-H0p,R-H9,R-H14,R-H5,R-H1,R-H3,R-H4,R-H11
