# D6 rev 1 — closed admin (closed_admin:cm fork), round 1, 2026-11-30 16:27
Contract: bs_optimizer/active/inbox/2026-11-30_1622_active-admin_D6-GN-diag-transport-rev1.md, md5 bae5efbeb6f5f239826ad7a9e7e1e63c (verified). Brief: COORD term 2 (socket 1946880), ROSTER checked at HEAD 5da97ce.

RULES_AT: 1919c28 HEAD: d17b696 FRAME_DIFF: read
(Frame diff 1919c28..HEAD: CHARTER +12, SWARM_SETUP +29; read, including the owner rule "Structural vs wording vs code": findings marked STRUCTURAL (block) or WORDING (never block).)

RULINGS: (BEST_STEP.md md5 3840590332a7191c9955fa8656912262, verbatim)
- L9: - **Definition.** The best step is the lowest-loss step inside the region of convergence $R$ of the expansion of the network in its weights about the current weights (§3). The only cap is the edge of $R$. There is no ball, damping, radius, fraction or trust level, and no frozen kernel; nothing is truncated.
- L21: - No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result.
- L24: - Status: the best step is "a theoretical object that can't ever be computed. its just the guide for design decisions". The infinite series fits the whole space; practical optimizers are compared with the expansion truncated where appropriate, since no momentum or preconditioner models all the higher-order terms. That is a limit of computation, not of the theory.
- L191: - Anything about more than one step or about the final loss.
Obeyed? L9/L21: yes — the scale is O4's η* capped at the root-test estimate (labelled an estimate; L19), no fraction or damping input; the fixed β₁ is SOAP's published constant, not a damping. L24: yes — order-1 GN-diagonal transport is a stated truncation of M2 (L20). L191: yes — no end-loss or many-step claim is made as theory; T0's multi-step stability is submitted to theory/inbox as new mathematics, nothing rests on it until merged (L17).

## R-H0p (premise), whole contract: PASS
- Why-question (L2): how much one-step decrease SOAP gives up by carrying β₁m instead of the order-1 GN-diagonal transported prior (DESIGN M2 / §4 (a)), and whether that average is stable at SOAP's steps. In BEST_STEP terms: a stand-in comparison of two priors at a fixed state, scored on the real loss on fresh F; not a theory object treated as an option. Allowed.
- Branches A/B/C (L5): thresholds on a measured one-step gain and a derived stability quantity; C is "not resolved", no design built on it (R-H7). No bar, no closure. Allowed — but see S1: the branch is read for a different prior weight than the one measured.
- Divergence reading (L34): "a step outside the R estimate is classified 'left R or unclassified', never 'inside'; a divergence inside R is a software bug" — consistent with E10 and CHARTER L390; incomplete for steps inside only the estimate (W3).
- Predictions labelled "from facts, not theory" (L22). Allowed.

## R-H0c: NOT_DONE_BEFORE (on hold nearby; one-step isolation is new)
- OH2/OH3 (ON_HOLD L66–98 at HEAD): settle condition "the bug fixed, on published SOAP, and a stability prediction from the coupled picture, tested at 3 seeds" (L84, L97). D6: published SOAP (L19), T0 as the coupled stability prediction on the full GN quadratic (L17), no 3-seed training run, and it says so: "it does **not** settle OH2/OH3" (L13). Correct; OH2/OH3 stay on hold (L43).
- Closed notes OH2 items (ON_HOLD L167–175): item 2 (re-derive the bound on the full GN quadratic, G not diagonal) met by T0; item 3 (unit check against M2 on a linear model) met by U0 (L18); item 6 (O1 sign flip where ηλ_k p̃_k > 1) addressed (L19 logs the S-energy share with ηλ̃p̃ > 1); item 7 (A1 stage 3 information part) addressed via F20, labelled an upper limit (L12); item 4 (rate sweep) not applicable to a one-step; item 5 (order and estimator): estimator (a) stated, order 1 hard-coded (W2); item 1 (fixed β₁ paired with transport): S1.
- OH4 (ON_HOLD L100–108, closed notes L186–194): D6's G̃ is a diagonal stand-in used only inside the transport term; decreases are measured on the real loss, and T0 uses the full non-diagonal G. Not built on OH4's unvalidated decrease model. PASS.
- OH1 history: OH1 v1 / the 40-arm grid trans=exact (estimator (b), re-implementation, C6) and OH1 v5's full-GN transport arm are cited (L42, L13). NOT cited: OH1 v2–v4's trans=gnd arms, which are estimator (a) itself ("'gnd' lambda * (d_prev in the basis) (M2 order 1, Gauss-Newton, diagonal)", bench/oh1.py L15) on published SOAP with the transport bug fixed (v2 fix 1), 3 seeds, both losses (v2 results, ON_HOLD OH1 block; T3c reproduced v2 arm 1 bit for bit, knowledge/RUNS.md L381). Those runs never isolated transport (combined with the jvp scale and gain=const), so D6's one-step isolation is not a repeat; but L12's "Not measured: transport on published SOAP, bug fixed" is wrong when checked (W1).
- Closed C-entries: C6 (re-implemented SOAP) — D6 replays published SOAP with a reproduction check (L19). C11 D1 (published SOAP re-sorts v, does not rotate it, at a refresh) — v enters both arms equally; the basis of G̃ at the refresh steps k = 150, 500 is not named (W5).
- closed/SUMMARY "what must not be repeated": transport with a fixed β₁ where a fact gives the value (SUMMARY, OH2, F9) — see S1; "no explanation built on before it predicts measured decreases" — D6 measures decreases. 
- DSCOUT W2 (D6 vs OH1 v5's transport arm; one step does not settle OH2/OH3): stated (L13).

## STRUCTURAL findings
- **S1 (R-H0c flawed by design, as OH2 closed item 1; R-H6 noted for the theory/active admins).** L20: "fixed β₁ (interim constant, the decision does not depend on its value since it is equal across arms; disclosed)". The arms differ exactly by β₁·G̃d_{k−1} (L19: (a) β₁m + (1−β₁)ĝ vs (b) β₁(m + G̃d_{k−1}) + (1−β₁)ĝ), so the measured gain scales with the prior weight, and T0's spectral radius depends on it. The decision (L5) is about "the next memory design (DSCOUT's D4 line and its successors)", whose prior weight is 1 − g with the measured gain g, not β₁ = 0.9: closed/SUMMARY L44 "the measured gain along SOAP is 0.046–0.224 (CE) and 0.077–0.681 (MSE), against SOAP's fixed 0.1" — on MSE a prior weight down to ≈ 0.32, a factor ≈ 2.8 below 0.9, larger than the contract's own precision (a factor 2, L6). So the branch can change with the constant, and the stated reason the decision does not depend on it is false. This is the pairing the closed record names for OH2: "DESIGN M2/M3 pair transport with the measured gain. Here transport was paired with SOAP's fixed β1 instead" and "a fixed-β1 arm may still run as a disclosed interim test, provided its decision does not depend on β1's value".
  Fix (minimal, either): (a) evaluate arm (b)'s gain and T0's bound also at the prior weight of the design the decision is for (1 − g at that state, from F5 / the D4 or MSEgap logged or scheduled gain, disclosed), and read branches A/B/C at that weight; or (b) narrow the decision to SOAP itself (does published SOAP's β₁ momentum lose to the transported prior, and is it stable there) and state that whether D4 carries transport needs its own reading at D4's weight.

## WORDING findings (never block; apply at the next revision or in the RUN-line note)
- W1 (R-H5, R-H0b): L12 "Not measured: transport on published SOAP, bug fixed" and L42 "Tried before" omit OH1 v2–v4's trans=gnd arms (estimator (a), published SOAP, bug fixed; v2 at 3 seeds, both losses; RUNS L381). Cite them as facts with caveats (combined with the jvp scale and gain=const, never isolated) and state that D6's difference is the one-step isolation at fixed states.
- W2 (R-H3; OH2 closed item 5; rubric R-H3 worked example "code hard-coded at order 1 in transport"): state the transport order as a parameter (ktr, only 1 implemented, refusing others, as bench/oh1.py L786–787) in L20 and in bench/d6_onestep.py (for the code auditor).
- W3 (R-H0p reading, E10 class (i)): L34 should also say that a step inside only the root-test estimate (no error bound) is "left R or unclassified", never "inside R".
- W4 (OH2 "Why it is not settled": the bug was transport added to the uncorrected first moment): state how D6 avoids it (where the transport is added relative to the bias correction; at k = 150, 500 the factor 1 − β₁^k ≈ 1).
- W5 (C11 D1): name the basis of G̃ and of d_{k−1} at k = 150 and 500, which are refresh steps at precondition frequency 10 (before or after the refresh), and note v is common to both arms.
- W6 (R-H5): L42 "OH1 v1 arm 5 / 40-arm grid (trans=exact ...)": in the grid, arm 5 is trans=none and arm 6 trans=exact (RUNS L17–18); cite the arm that is meant. Also say which task covers transport estimator (b), since the owner decided "test both transport estimators" (DESIGN §7 L199).

## Row
- R-H9: PASS — no closure; branch B is a provisional design choice for one line, and "OH2/OH3 stay on hold" (L43).
- R-H14: PASS — new item, child of DSCOUT D6; OH2/OH3 not moved (L43).
- R-H5: PASS on presence; WORDING W1, W6 on accuracy.
- R-H1: PASS — G̃ named "a stand-in for diag G" with its error from 4 vs 16 readings (L19); the R estimate labelled; F20 an upper limit, not a gain.
- R-H3: PASS on stated truncations (order 1, GN, diagonal, 4-reading λ̃, fixed β₁; L20); order-as-parameter is W2.
- R-H4: PASS — published SOAP replay at F1c's tuned rates with a reproduction check (L19); one-step decreases, not a per-flop comparison.
- R-H11: PASS — "1 seed, 2 states, 2 losses, one bench: preliminary, single-problem" (L46).
- R-H0c (as above): NOT_DONE_BEFORE; S1 is a flaw-by-design finding inside the task, recorded in ROW.

VERDICT: BLOCK (ROW FAIL on S1 only; 6 WORDING).

QUOTE: bs_optimizer/active/ON_HOLD_2026-11-28.md | the bug fixed, on published SOAP, and a stability prediction from the coupled picture, tested at 3 seeds.
QUOTE: bs_optimizer/active/ON_HOLD_2026-11-28.md | a fixed-β1 arm may still run as a disclosed interim test, provided its decision does not depend on β1's value
QUOTE: bs_optimizer/closed/SUMMARY.md | the measured gain along SOAP is 0.046–0.224 (CE) and 0.077–0.681 (MSE), against SOAP's fixed 0.1
DECISION: whether the next memory design (DSCOUT's D4 line and its successors) carries the GN-diagonal transport term, and with which stability guard derived, not tuned.
R-H0c: NOT_DONE_BEFORE
SIGN gate=D6 role=closed rule=R-H0c verdict=NOT_DONE_BEFORE by=closed_admin:cm contract_md5=bae5efbeb6f5f239826ad7a9e7e1e63c items=R-H0c
ROW: FAIL
SIGN gate=D6 role=closed rule=ROW verdict=FAIL by=closed_admin:cm contract_md5=bae5efbeb6f5f239826ad7a9e7e1e63c items=R-H0p,R-H9,R-H14,R-H5,R-H1,R-H3,R-H4,R-H11

Required fix (STRUCTURAL): 1. S1 — measure arm (b) and T0 at the decision's design prior weight, or narrow the decision to SOAP's own β₁ (see S1).


# D6 rev 2 — closed admin (closed_admin:cm fork), round 2, 2026-11-30 16:43
Contract: bs_optimizer/active/inbox/2026-11-30_1639_active-admin_D6-GN-diag-transport-rev2.md, md5 0611cf4ea62a2ef8acd1bf37a8ff79a2 (verified). Brief: ACTIVE master am2 (socket 13880 = ROSTER.json active role at HEAD 7369b01; pipeline rule 357046c). Diff read against rev 1 (bae5efbe).

RULES_AT: 1919c28 HEAD: 758c5b8 FRAME_DIFF: read
(Frame diff 1919c28..HEAD: CHARTER +15, SWARM_SETUP +30; read, incl. "Structural vs wording vs code", "R is not the focus" (CHARTER L401), "One pass per directory per task", "The active admin runs the audit pipeline", the owner's answer allowing Theorem 5W's weighting as a labelled design choice.)

RULINGS: (BEST_STEP.md md5 3840590332a7191c9955fa8656912262, verbatim)
- L9: - **Definition.** The best step is the lowest-loss step inside the region of convergence $R$ of the expansion of the network in its weights about the current weights (§3). The only cap is the edge of $R$. There is no ball, damping, radius, fraction or trust level, and no frozen kernel; nothing is truncated.
- L21: - No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result.
- L24: - Status: the best step is "a theoretical object that can't ever be computed. its just the guide for design decisions". The infinite series fits the whole space; practical optimizers are compared with the expansion truncated where appropriate, since no momentum or preconditioner models all the higher-order terms. That is a limit of computation, not of the theory.
- L191: - Anything about more than one step or about the final loss.
Obeyed? L9/L21: yes — scale is O4's η* capped at the order-24 root-test estimate (labelled; L19); no fraction or damping input; T0's frozen G, G̃, P̃ is marked "[truncation: order 1 (Φ₁), kernel and preconditioner frozen at θ_k, ... R dropped, deterministic gradients]" and "a design guard (CHARTER §5.4), not a statement about training (BEST_STEP L21, L191)" (L17): a frozen-model design quantity, not presented as theory about the step or training. L24: yes — order-1 GN-diagonal transport and the 4-reading G̃ are stated truncations (L20). L191: yes — no end-loss or many-step claim as theory; "whether frozen-model ρ_T predicts behaviour over many steps" is listed as not given (L11).

## R-H0p (premise), whole revision: PASS
- Why-question (L2): one-step decrease added by the transported prior m + G̃d_{k−1} over the carried m, both through SOAP's P̃, scaled by O4's η*, mixed with the reading at the design's prior weight w; stability of the frozen recursion T0 there. A stand-in comparison at fixed states, scored on the real loss on fresh F. Allowed.
- Branches A/B/C (L5): thresholds on a measured paired gain and on T0's frozen-model ρ_T (called "a design guard"); C = "not resolved", nothing built on it (R-H7); "depends on the gain" reported if w_D and 0.9 disagree. No bar, no closure (B is a design choice for the D4 line only; OH2/OH3 stay on hold, L44). Allowed.
- w_D = 1 − g, g "the per-tensor pooled gain (MEMORY_GAIN Thm 5 estimator) ... a stand-in for the D4 line's 5W gain, disclosed" (L19), with the label "Conditional on ... w_D as a stand-in for the 5W gain" (L47). Named a stand-in, not χ_k or the 5W gain. Allowed (owner answer 2026-11-30: 5W weighting is a labelled design choice).
- T0 design guard: not a cap (the only cap is the R estimate, labelled); not a damping or fraction input; a computed frozen-model spectral radius used as a stability guard, labelled as a truncation, submitted to theory/inbox and a RUN PLAN precondition (merged before item 4, L33). Not presented as theory. Allowed.
- ρ_T at O4's η*: T0's mark includes "R dropped" and "η* frozen per state" (L17): read as a model property. Allowed.
- Divergence reading (L35): "a step outside the R estimate, or inside only the estimate with no error bound, is "left R or unclassified", never "inside R"; a divergence with every step inside R is a software bug, CHARTER L390" — matches ESTIMATORS E10 item 5 and the owner's ruling. Allowed.
- Predictions "from facts, not theory" (L22). Allowed.

## Round-1 findings against the diff
- S1 (STRUCTURAL, fixed). Rev 1 L20 "the decision does not depend on its value since it is equal across arms" is gone. Rev 2 L19: "and at each w ∈ {0.9, w_D}: (a) w m + (1 − w)ĝ and (b) w(m + G̃d_{k−1}) + (1 − w)ĝ"; T0 is the recursion with w as a frozen object ("Frozen at θ_k: G, G̃, P̃, Q, η, w", L17); L5 reads the branch at w_D and ρ_T(η*, w_D), and "If the branch at w_D differs from the branch at w = 0.9, report "depends on the gain"". Both arms and T0 are at the design's prior weight and at 0.9; the dependence is measured and reported, not assumed away. CHANGES 3 (L52). FIXED.
- W1 (fixed): L12 cites "OH1 v2–v4's trans=gnd arms used estimator (a) on published SOAP with the bug fixed (v2: 3 seeds, both losses; T3c reproduced v2 arm 1, RUNS L381), combined with the jvp scale and gain=const, never isolated"; L43 likewise. RUNS L381 checked (oh1v4_T3c, reproduction check).
- W2 (fixed): L20 "transport order ktr a parameter (only 1 implemented; others refused, as bench/oh1.py L786–787)"; oh1.py L786–787 checked (NotImplementedError for ktr ≠ 1).
- W3 (fixed): L35 as quoted above.
- W4 (fixed): L19 "Transport is added to the bias-corrected m (OH2's bug was the uncorrected one)"; L17 "bias correction ignored (1 − β₁^k ≈ 1 at k = 150, 500)".
- W5 (fixed): L19 "Q and d_{k−1} are in the basis held at step k (last refresh at the end of steps 141 / 491; refresh rule (k − 1)%10 = 0, k > 1); v common to both arms". Checked against published soap.py L130/L163/L302 (step counter starts at 0 on the skipped first call; refresh when step % 10 == 0, step > 0): refreshes at calls 11, 21, …, 141, 491 — consistent. C11 D1 (v re-sorted, not rotated) is neutral: v is common to both arms.
- W6 (fixed): L43 "OH1 v1 40-arm grid arm 6 (trans=exact, estimator (b), re-implementation, C6)"; L13 "Estimator (b) ... has no task; out of scope here, recorded for the active index."

## CHANGES classification check (owner rule "Structural vs wording vs code")
- 1–3 STRUCTURAL: correct (T0's specification, the scale ρ_T is read at, the arms' prior weights and the branch rule).
- 4–6 WORDING: correct. The cost rises 4.2e4 F → 1.7e5 F and wall 5 → 10–15 min, but that follows from the structural change 3 (4 arms) and from restating the R-estimate cost from [FL1] §4; the effort class is unchanged ("small–medium", L7 in both revisions). The RUN PLAN precondition (T0 merged before item 4) and check_repro on the GPU lane tighten the run order without changing the question, arms, estimator, decision rule or stop condition. No misclassification.

## R-H0c: NOT_DONE_BEFORE (on hold nearby; one-step isolation at the design's prior weight is new)
- OH2/OH3 (ON_HOLD L84, L97: "the bug fixed, on published SOAP, and a stability prediction from the coupled picture, tested at 3 seeds"): D6 now has the bug avoided (W4), published SOAP (replay with REPLAY OK, L34), T0 as the coupled prediction on the full GN G, and transport paired with the design's prior weight (closed note OH2 item 1, the round-1 S1). It states "it does not settle OH2/OH3 (no 3-seed training run)" (L13). Correct; OH2/OH3 stay on hold (L44).
- OH4: G̃ is a diagonal stand-in used only inside the transport term; T0 uses the full G for the dynamics ("dynamics ḡ_t = ḡ_k + G(θ_t − θ_k) by the full GN G at θ_k; transport by G̃ (the coded diagonal)", L17); decreases measured on the real loss. Not built on OH4's unvalidated decrease model. PASS.
- OH1 v1–v5 transport arms: v1 grid arm 6 (trans=exact, re-implementation), v2–v4 trans=gnd (combined, never isolated), v5 full-GN transport inside the filter (on hold) — all cited (L13, L43); D6 is a one-step isolation at fixed states, not a repeat of any measured cell.
- New in rev 2: the arm (s) (SOAP's realised step) and the w_D arms are one-step readings at new (state, w) cells; the replays re-create published-SOAP states with optimizer state (m, v, Q, d_{k−1}) for CE (F1c seed 5, as F20's θ_150/θ_500) and MSE (new). Re-creating states is not a measurement; no cell is re-measured.

## STRUCTURAL findings
- None.

## WORDING findings (never block; apply at the next revision or in the RUN-line note)
- W7 (R-H5, numbers restated): L12 "F20: memory share 0.954 of SOAP's one-step split, averaged over θ_150 and θ_500 (per state 0.983, 0.872 ...)". knowledge/soap/FACTS.md L481: "0.954 in nats (means over the states), 0.927 in shares (per state 0.983 and 0.872)". The per-state values average to 0.927 (shares); 0.954 is the nats mean. Say "0.954 in nats (means over the states); per-state shares 0.983, 0.872".
- W8 (R-H3; for the theory and active rows, R-H6(b) disclosure): L19 "from the replay's last T readings at the state" — T, the averaging window of w_D's stand-in gain, has no value. State it (or the rule that sets it, e.g. MEMORY_GAIN §7 item 2's bounds), since w_D enters the branch read.
- W9 (R-H0c, optional): CE θ_150 / θ_500 at F1c seed 5 already exist (bso_A1s1a_pilot/theta_150.pt, bso_A1s3_r1/state500); say whether the replay reproduces them (md5 or held-out values) or why a fresh replay is needed (optimizer state and d_{k−1}), so the replay is not read as a second, different θ_150.

## Row
- R-H9: PASS — no closure; B is a provisional design choice for the D4 line ("1 seed, 2 states, 2 losses, one bench: preliminary", L47); OH2/OH3 not moved (L44).
- R-H14: PASS — new item, child of DSCOUT D6; "OH2/OH3 stay on hold. Stuck loop: no." (L44).
- R-H5: PASS — Lookups present (L41–L44) and accurate after W1/W6; W7 is a restated-number slip (WORDING).
- R-H1: PASS — G̃ "a stand-in", w_D "a stand-in for the D4 line's 5W gain, disclosed", the R estimate "labelled estimate", the 4-vs-16 spread "a self-consistency spread, not an error" (L19); F20 "an upper limit with full-data information, not a gain" (L12).
- R-H3: PASS — truncations stated with parameters: ktr (only 1 implemented, refusing others), GN, diagonal in SOAP's basis, 4-reading G̃, w_D a stand-in (L20); T0's truncation mark (L17). W8 asks for T's value.
- R-H4: PASS — published SOAP replayed at F1c's tuned rates (CE 0.025, MSE 0.015) with REPLAY OK to ≤ 1e-6 (L34); one-step decreases, not a per-flop comparison.
- R-H11: PASS — "1 seed, 2 states, 2 losses, one bench: preliminary, single-problem. Conditional on the 4-reading G̃ and on w_D as a stand-in for the 5W gain." (L47).

VERDICT: PASS (S1 fixed; W1–W6 fixed; no new STRUCTURAL finding; 3 new WORDING: W7–W9).

QUOTE: bs_optimizer/active/inbox/2026-11-30_1639_active-admin_D6-GN-diag-transport-rev2.md | and at each w ∈ {0.9, w_D}: (a) w m + (1 − w)ĝ and (b) w(m + G̃d_{k−1}) + (1 − w)ĝ
QUOTE: bs_optimizer/active/inbox/2026-11-30_1639_active-admin_D6-GN-diag-transport-rev2.md | it does not settle OH2/OH3 (no 3-seed training run)
QUOTE: bs_optimizer/active/ON_HOLD_2026-11-28.md | the bug fixed, on published SOAP, and a stability prediction from the coupled picture, tested at 3 seeds.
DECISION: whether the D4 line (5W gain × SOAP × O4, DSCOUT L21) carries the GN-diagonal transport term, and with which guard derived from T0, not tuned.
R-H0c: NOT_DONE_BEFORE
SIGN gate=D6 role=closed rule=R-H0c verdict=NOT_DONE_BEFORE by=closed_admin:cm contract_md5=0611cf4ea62a2ef8acd1bf37a8ff79a2 items=R-H0c
ROW: PASS
SIGN gate=D6 role=closed rule=ROW verdict=PASS by=closed_admin:cm contract_md5=0611cf4ea62a2ef8acd1bf37a8ff79a2 items=R-H0p,R-H9,R-H14,R-H5,R-H1,R-H3,R-H4,R-H11


## Rev 4.6 re-sign, closed row, 2026-11-30 — contract md5 0f3c239537c687e4583c94e75363c623
Brief: ACTIVE am4 (socket 913615, ROSTER active role at HEAD fdfc676). My earlier SIGN lines are on rev 2 (0611cf4e, block above); gate v6 rev4 does not carry them (rev 2 not CONTRACT-named in D6_active.md, no active SIGN binds 0611cf4e). This block re-checks the whole of rev 4.6 and every revision step since rev 2 myself; D6_active.md CARRIED L67 (to 2ca176f8) and L112 (to 0f3c2395) were read but not relied on.
RULES_AT: 1919c28 HEAD: a037aca FRAME_DIFF: read
CONTRACT: bs_optimizer/active/inbox/2026-11-30_1744_active-admin_D6-GN-diag-transport-rev4.6.md

RULINGS: (BEST_STEP.md md5 3840590332a7191c9955fa8656912262, verbatim)
- L9: - **Definition.** The best step is the lowest-loss step inside the region of convergence $R$ of the expansion of the network in its weights about the current weights (§3). The only cap is the edge of $R$. There is no ball, damping, radius, fraction or trust level, and no frozen kernel; nothing is truncated.
  Obeyed: the only cap is the root-test estimate of the edge of R, labelled an estimate (L22); no fraction or radius input. The 95% guard share is a disclosed design constant read also at 90%/99% with (C) if the branch changes, not a damping or trust level of the theory's step (L6).
- L21: - No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result.
  Obeyed: no partial sum is called a result; T0 is marked [exact for the frozen linear recursion] with its truncation mark and [model] for training (L6, L18).
- L23: - Batch: the step is computed from the batch; the full dataset is used only by the theory, to judge a step once it is fixed. The full kernel and the uncertainty on each true kernel mode are taken as known ("left as an infinite series on the moments"). No distributional form (no Gaussian) is assumed. No per-mode trust levels. The metric is the expected loss on all the data.
  Obeyed: no distributional form; the crossed SE is a moment identity (L6), ς̂² from per-sequence variance (L21).
- L191: - Anything about more than one step or about the final loss.
  Obeyed: one-step measurement at fixed states; T0 as a description of training is labelled [model], BEST_STEP L191 (L6, L18); "No training run of the design is proposed" (L2).

## R-H0p (whole of rev 4.6): PASS
- Decision options (A) carry / (B) do not carry / (C) not resolved, read per loss by paired per-batch contrasts Z^A, Z^B with ±2 SE over batches and F's sequences (crossed), dec_a resolved first: a decision about our design (the D4 line), not a bar and not a ranking of published optimizers; SOAP is the base whose m is carried. Allowed.
- Guard: T0 item 2 per-direction block radius (a_q < 2) under a labelled diagonal truncation, a design guard (CHARTER §5.4), full ρ_T a readout only (T0 item 3). Allowed; not damping presented as theory.
- w_a, w_b: Thm 5's per-tensor pooled g* for each predictable prior, "stand-ins for the D4 line's 5W gain ... not Theorem 12's χ_k" (L21). Allowed.
- Cap and divergence: R estimate labelled, r_lin not used; non-finite loss classified per E10 item 5 (L38). Allowed.
- "depends on the gain" / "depends on T" / (C) outcomes build nothing (R-H7). Allowed.
- MSE leg held until MSEgap's result, nothing read now (L5): a dependency inside the contract, not a closure.

## Closed-area scan, rev 2 → rev 4.6 (each step's CHANGES list and the diff)
| step | change (as classified) | closed area touched? |
|---|---|---|
| rev 3 | w_D's gain from OH1's ppool estimator in shadow, adaptive T*, "depends on T" outcome (STRUCTURAL, theory area); W7, W9 applied | no: estimator/window change; no new measured cells (the shadow gain along a seed-5 0.025 replay with SOAP's m as prior is not F5's pooled gain along SOAP CE 0.02); replay now states why it is needed and must reproduce the saved θ files |
| rev 4 | prior and noise reading named per arm, w_a / w_b (STRUCTURAL, theory) | no |
| rev 4.1 | pre-reading prior m̂_{t−1} (STRUCTURAL, theory) | no |
| rev 4.2 | G̃ read before batch t, separate sequences (STRUCTURAL, theory/knowledge) | no |
| rev 4.3 | MSE leg held for MSEgap; MSE RUN lines removed; CE-only cost (STRUCTURAL, R-H7) | checked: a held leg with its condition (MSEgap's result), not a closure (R-H9 PASS); no STATUS movement (R-H14) |
| rev 4.4 | guard from full ρ_T to per-direction share; conditional T-arms dropped (STRUCTURAL) | checked: dropped arms close nothing; a failed rescale check reports "not resolved" (R-H9 PASS) |
| rev 4.5 | per-batch guard; paired Z rule (STRUCTURAL, theory) | no |
| rev 4.6 | crossed SE (STRUCTURAL, R-H2a); wording | no |
None of revs 3–4.6 adds a repeat of measured cells (knowledge/RUNS.md at HEAD has no d6_ row; OH1 v2–v4 trans=gnd combined transport with jvp scale and gain=const, never isolated, L13; F20 corners are other directions; D3/D4 states are other states or not yet run), changes the OH2/OH3 settle handling ("it does not settle OH2/OH3 (no 3-seed training run)", L14), uses closure language, or moves a STATUS item.

## Earlier WORDING items (rev 2 block)
- W7 applied: L13 "F20: memory share 0.954 in nats (means over θ_150 and θ_500; per-state shares 0.983, 0.872, which average 0.927 ...)".
- W8 applied: T = T* = (2(1 − g)² v_pool / ġ²)^(1/3) (MEMORY_GAIN §7 item 2, [first order]), re-set every 50 steps, clipped at 200, sensitivity at T*/2 and 2T* (L21).
- W9 applied: the saved θ files hold θ only, so a replay is needed; it must reproduce them to ≤ 1e-6 relative or stop (L20; RUN PLAN item 4 "STATE MATCHES F20").

## Row (rev 4.6)
- R-H0c (row check): NOT_DONE_BEFORE. Checked closed/README C6 (published SOAP here, not bso.py's variant; OH1 v1 arm 6 cited as re-implementation, C6, L46), C8–C11 untouched; ON_HOLD OH2/OH3 settle conditions quoted and not claimed met (L14); OH1 v2–v4 trans=gnd, OH1 v5 full-GN transport cited (L13–L14); RUNS.md: no D6 run yet.
- R-H9: PASS. No closure or shelving; the held MSE leg and the dropped T-arms are stated with their conditions and outcomes ("not resolved").
- R-H14: PASS. "Movement history: new item (child of DSCOUT D6); OH2/OH3 stay on hold. Stuck loop: no." (L47).
- R-H5: PASS. Lookups present (L44–L47) with tried-before (OH2/OH3, OH1 v2–v4 trans=gnd, OH1 v1 arm 6) and what differs (one-step isolation at fixed states, the design's prior weight with a stated window, T0); see W10.
- R-H1: PASS. Every stand-in named (G̃ 4-reading, w_a/w_b, P̃ batch-mean, uᵀGu batch-GN, ΔL_F on F); the R estimate an estimate.
- R-H3: PASS. Truncation marks with parameters (T0 mark L18; ktr a parameter, only 1 implemented, L23; T* [first order]).
- R-H4: PASS. Published SOAP replayed at F1c's CE rate 0.025, seed 5, REPLAY OK to ≤ 1e-6 (L20, L37); one-step decreases, no per-flop comparison.
- R-H11: PASS. "1 seed, 2 states, CE only (MSE held for MSEgap), one bench: preliminary, single-problem." (L50).

## STRUCTURAL findings
- None.

## WORDING findings (never block)
- W10 (R-H5): the decision rule does not cite ESTIMATORS E12 (MEASERR, merged by tm5). Its crossed two-term SE is E12 (b)'s conservative SE and the ratio SE as "readout only" is E12 (a) item 4; cite E12 (b) and (a). Whether O4's η*, an estimated scale, also needs E12 (c)'s band rule is the theory row's equivalence call (MEASERR routes a non-equivalent rule as STRUCTURAL to the theory row), not this row's.
- W11 (for the active and theory rows, R-H00/R-H2a; not this row): the order-24 R estimate is 72.0 F of each arm's ≈ 146 F one-step cost (L30), about half, while the owner's "R is not the focus" (CHARTER L401) says a rough R is enough.

VERDICT: PASS (re-sign on rev 4.6; no STRUCTURAL finding; W7–W9 applied; 2 new WORDING: W10, W11).

QUOTE: bs_optimizer/active/inbox/2026-11-30_1744_active-admin_D6-GN-diag-transport-rev4.6.md | it does not settle OH2/OH3 (no 3-seed training run)
QUOTE: bs_optimizer/active/inbox/2026-11-30_1744_active-admin_D6-GN-diag-transport-rev4.6.md | capped at the root-test R estimate (order 24; labelled estimate; R is not the focus, CHARTER L401)
QUOTE: bs_optimizer/active/inbox/2026-11-30_1744_active-admin_D6-GN-diag-transport-rev4.6.md | a step outside the R estimate, or inside only the estimate with no error bound, is "left R or unclassified", never "inside R"
QUOTE: bs_optimizer/active/inbox/2026-11-30_1744_active-admin_D6-GN-diag-transport-rev4.6.md | 1 seed, 2 states, CE only (MSE held for MSEgap), one bench: preliminary, single-problem.
DECISION: whether the D4 line (5W gain × SOAP × O4, DSCOUT L21) carries the GN-diagonal transport term, and with which guard derived from T0, not tuned
R-H0c: NOT_DONE_BEFORE
SIGN gate=D6 role=closed rule=R-H0c verdict=NOT_DONE_BEFORE by=closed_admin:cm contract_md5=0f3c239537c687e4583c94e75363c623 items=R-H0c
ROW: PASS
SIGN gate=D6 role=closed rule=ROW verdict=PASS by=closed_admin:cm contract_md5=0f3c239537c687e4583c94e75363c623 items=R-H0p,R-H9,R-H14,R-H5,R-H1,R-H3,R-H4,R-H11

## Rev 4.7 delta (closed row), closed_admin:cm fork, 2026-11-30 — contract md5 8d8f9dc443b586038d3bece66f51757c
RULES_AT: 1919c28 HEAD: ee45cc4 FRAME_DIFF: read
CONTRACT: bs_optimizer/active/inbox/2026-11-30_1933_active-admin_D6-GN-diag-transport-rev4.7.md md5 8d8f9dc443b586038d3bece66f51757c
Frame diff read (CHARTER appendix additions: rankings not results; per-step causes first; every open why gets a test; theory/knowledge propose; closed moves work back; restart ~400k; one GPU node at a time). None changes this row's items beyond the standing WHY-OPEN/MISS-ROUTED rules applied below.

RULINGS: (BEST_STEP.md md5 3840590332a7191c9955fa8656912262, verbatim)
- L9: - **Definition.** The best step is the lowest-loss step inside the region of convergence $R$ of the expansion of the network in its weights about the current weights (§3). The only cap is the edge of $R$. There is no ball, damping, radius, fraction or trust level, and no frozen kernel; nothing is truncated.
- L21: - No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result.
- L191: - Anything about more than one step or about the final loss.
Obeyed? L9/L21: the cap stays the labelled ρ̂₂₄ estimate, cap-set steps labelled "may have left R" (L23), no r_lin; but branch (T2) uses s_c = 0.5·min ρ̂₂₄ (L21 of the contract), a fraction of the radius as the readout's step scale (see OWNER QUESTION below). L191: one-step readout only; labels 1 seed, 2 states, CE, preliminary (contract L45). Obeyed.

### R-H0p (whole revision)
- Object: the why (L2) asks whether the transported prior m + G̃d_{k−1} adds one-step decrease over carried m when both directions are scaled by an O4 step with an independent numerator. η*_D = −ḡ_D·u/uᵀGu is O4's Φ₁ minimiser (order 1, R dropped) with ḡ·u estimated on a disjoint set D with its SE (E12 (c)); named η*_D, not O4's η* nor the theory's step; truncations listed (L24). Allowed. (W25: add "[truncation: order 1, R dropped]" beside η*_D at L19–20 as rev 4.6 labelled η*.)
- Cap and divergence: every step capped at ρ̂₂₄ "stays labelled 'cap-set (estimate; may have left R)', never 'inside R'" (L23); a branch with > 25% of an arm's steps cap-set reports (C) (L23). E10 item 5 obeyed; r_lin not used.
- No bar (SOAP is the base state and its own step a reference); no §8 claim; labels L45.
- Rev 4.6's capped comparison is not read as a result about uncapped arms: L3 "Rev 4.6 thus answered only a comparison of capped directions; the transport question is unanswered (WHY-OPEN L610)". Allowed.
- (T2) s_c = 0.5·min ρ̂₂₄: disclosed, equal across arms, read at 0.5 and 0.25 and counted only where both agree, so no decision depends on its value (R-H6(c), active/theory rows). But it is a fraction of the radius used as the step scale of the readout from which the D4 transport decision is drawn (BEST_STEP L21). As a design/readout choice this is not an automatic FAIL; it is an owner question for the (T2) branch only:
OWNER QUESTION: BEST_STEP §1 L21 ("No damping value, radius or fraction as an input") vs D6 rev 4.7 branch (T2), which reads the transport contrast at a common scale s_c = 0.5·min ρ̂₂₄ (and 0.25·min ρ̂₂₄); the D4 transport decision would rest on it if (T1) fails. tm5's own alternative (D6_theory.md L608, "compare both arms at one common fixed scale below the cap (e.g. SOAP's own η along each û)") avoids the radius fraction; if the proposer adopts it, this question lapses.
- Verdict: R-H0p PASS for the (T1) path and the readout as written; (T2) waits on the owner question above (or on the SOAP-η alternative); (T3) see S1.

### R-H0c / R-H5 (repeat and citation)
- Not a repeat. The CPU TEST re-reads rev 4.6's saved states (state_k150.pt 5cdec3c8…, state_k500.pt 67f6af5b…) for a new quantity (η*_D, r_η, cap-set flag, dec at the new scale). The GPU readout re-runs rev 4.6's d6_onestep on the same states, batches and F with only the numerator changed; the difference and why it can change the answer are stated (L3: the self-projection numerator "inflates η* to the cap, where the arms raise L_F"; L15: "the scale's numerator changes, the object rev 4.6 could not read"). g_a, g_b, T* are reused from rev 4.6's run with no rerun (L7). PASS.
- Citation of rev 4.6's run, checked against D6_theory.md (59d9dc1) and RUNS.md: dec_a "k=150 −0.01571 SE 0.0017; k=500 −0.05845 SE 0.0025" verbatim from the SCORED d6_onestep_ce_s5_branch line (D6_theory.md L600); "Cause (tm5 R-H2b, L607)" and "WHY-OPEN L610" are at those lines; RUNS rows d6_replay_ce_s5 (RUNS L477) and d6_onestep_ce_s5 (RUNS L502) exist; η*_m/η*_D = 5.7–17.6 matches D6_theory.md L607. Rev 4.6 is cited as answering only the capped comparison, as tm5's R-H2b says ("the transport contrast ... is read between two capped steps"). PASS.
- W26 (wording): L3 "every arm cap-set" overstates tm5's count ("64/64 and 60/64 at θ_150, 52–56/64 at θ_500", D6_theory.md L607); write "most arm steps cap-set (52–64 of 64)".
- W27 (wording): RUNS L477 still shows d6_replay_ce_s5 exit=6 (the original failed attempt; the rerun is scored exit=0 in D6_theory.md L599, with MISS-ROUTED at L595). The rerun's RUNS row is the knowledge row's to add; noted only.
- The TEST is tm5's own TEST line (D6_theory.md L611), executed as this contract's step 1; its outputs already exist in $SCRATCH/hn_logs/held/D6/test_etaD/ (result_nb4.json, 19:35). Not read here; they need a RUNS row and scoring before the readout (knowledge/theory rows).

### The (T3) "MISS-ROUTED, no GPU run" branch
- Text (L22): "(T3) dec_a < 0 at every scale tried below the cap → the transport question is not readable by one-step decrease at these states: MISS-ROUTED with that reason; no GPU readout."
- S1 STRUCTURAL (R-H9, R-H0p; SWARM_SETUP L43–44; CHARTER L427): the branch can end D6's why with no task, but it names no SCORED label, no revive trigger, and does not say that the transport question stays open for D4. SWARM_SETUP L43 allows `MISS-ROUTED: <label> | no task: <reason>` only for "a miss that changes no next step"; here the outcome bears on D4's decision ("whether the D4 line ... carries the GN-diagonal transport term", L6), and tm5 R-H7 (D6_theory.md L612) records "D4's decision whether to carry transport stays open". A (T3) result from 1 seed, 2 states, CE only, routed "no task" with no trigger would read as transport being dropped from the D4 line: a closure by routing (closed/SUMMARY L23, quoted below). Fix (text): give (T3) its line in full, e.g. `MISS-ROUTED: d6_onestep_ce_s5_branch | no task: transport not readable by one-step decrease at θ_150/θ_500 (1 seed, CE, preliminary); D4's transport term stays undecided, not closed; revive: a state where dec_a > 0 at an independent scale (the MSE leg after MSEgap, or D4's own states), or a readout that does not rest on dec_a` and say that OH2/OH3 stay on hold unchanged.
- Not a loop (R-H14): D6 stays in active; rev 4.7 brings new evidence (the scored run and its R-H2b cause, 59d9dc1). PASS.
- On-hold effect: none. OH2/OH3 settle conditions (published SOAP, bug fixed, a coupled stability prediction tested at 3 seeds) are neither met nor addressed by a one-seed one-step readout; L15 says "OH2/OH3 stay on hold as before". OH4 not touched (no diagonal account of SOAP's step).

### CHANGES classification
- Items 1–4 STRUCTURAL (numerator, TEST step, > 25% cap-set rule, predictions), item 5 WORDING (citation, wrapper, RUN labels): correct.

### Row (changed parts)
- R-H9: FAIL (S1 above). R-H14: PASS. R-H5: PASS (W26, W27). R-H1: PASS (η*_D named distinctly; ḡ_D with its SE; W25). R-H3: PASS (truncations L24; transport order a parameter). R-H4: PASS (published SOAP states; SOAP's own step reported as in rev 4.6). R-H11: PASS (L45).

Findings: S1 STRUCTURAL ((T3) routing: no label, no revive trigger, why not kept open for D4). OWNER QUESTION on (T2)'s radius fraction (lapses if the SOAP-η common scale of D6_theory.md L608 is used). W25–W27 WORDING.
Fixes: (1) write (T3)'s MISS-ROUTED line in full with label d6_onestep_ce_s5_branch, a concrete revive trigger, and "D4's transport term stays undecided, not closed"; (2) either replace s_c by SOAP's own η along each û (D6_theory.md L608) or let (T2) wait for the owner's answer.
QUOTE: bs_optimizer/closed/SUMMARY.md | No closure from one seed, an untuned or re-implemented baseline, or a setup with an open bug. Such a result is a fact with caveats, and the direction stays on hold
QUOTE: bs_optimizer/active/inbox/2026-11-30_1933_active-admin_D6-GN-diag-transport-rev4.7.md | the transport question is not readable by one-step decrease at these states: MISS-ROUTED with that reason; no GPU readout
QUOTE: bs_optimizer/active/inbox/2026-11-30_1933_active-admin_D6-GN-diag-transport-rev4.7.md | Rev 4.6 thus answered only a comparison of capped directions; the transport question is unanswered
QUOTE: bs_optimizer/active/inbox/2026-11-30_1933_active-admin_D6-GN-diag-transport-rev4.7.md | s_c = 0.5·min over batches of ρ̂₂₄(u) (disclosed constant, equal across arms
DECISION: whether the D4 line (5W gain × SOAP × O4) carries the GN-diagonal transport term, read with an O4 scale whose numerator is independent of the direction-defining memory.
R-H0c: NOT_DONE_BEFORE
SIGN gate=D6 role=closed rule=R-H0c verdict=NOT_DONE_BEFORE by=closed_admin:cm contract_md5=8d8f9dc443b586038d3bece66f51757c items=R-H0c
ROW: FAIL
SIGN gate=D6 role=closed rule=ROW verdict=FAIL by=closed_admin:cm contract_md5=8d8f9dc443b586038d3bece66f51757c items=R-H0p,R-H9,R-H14,R-H5,R-H1,R-H3,R-H4,R-H11

## Rev 4.8 delta (closed row), closed_admin:cm fork, 2026-11-30 — contract md5 c82b7b9872ea5f962ab28a6b129ee5f4
RULES_AT: 1919c28 HEAD: 91ea32c FRAME_DIFF: read
CONTRACT: bs_optimizer/active/inbox/2026-11-30_1938_active-admin_D6-GN-diag-transport-rev4.8.md md5 c82b7b9872ea5f962ab28a6b129ee5f4
Frame diff read (CHARTER appendix and SWARM_SETUP additions as at rev 4.7's block, plus the one-GPU-node and CPU-anywhere rules); none changes this row's items.

RULINGS: (BEST_STEP.md md5 3840590332a7191c9955fa8656912262, verbatim)
- L9: - **Definition.** The best step is the lowest-loss step inside the region of convergence $R$ of the expansion of the network in its weights about the current weights (§3). The only cap is the edge of $R$. There is no ball, damping, radius, fraction or trust level, and no frozen kernel; nothing is truncated.
- L21: - No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result.
- L191: - Anything about more than one step or about the final loss.
Obeyed? L9/L21: obeyed. Rev 4.7's radius fraction s_c is removed; a grep of rev 4.8 for "0.5", "min ρ̂", "fraction", "s_c", "trust", "damp" finds only L22 (T2 text, citing L9/L21) and L60 (the CHANGES line recording the removal). The cap is still the labelled ρ̂₂₄ estimate and cap-set steps stay "cap-set (estimate; may have left R)", never "inside R" (L25). L191: one-step readout only; labels L52 (1 seed, 2 states, CE, preliminary). Obeyed.

### R-H0p (whole revision)
- Object unchanged from rev 4.7 (DECISION L6): transport's one-step gain over carried m at an O4 scale with an independent numerator; η*_D now carries "[truncation: order 1, R dropped]" (L21). Allowed.
- Four-way agreement rule (L9): branch statistics read with the numerator from each half of D (D₁, D₂) × {all 64 batches, only batches not cap-set in either arm}; a state counts for (A)/(B) only where all four agree, else (C) (L9). It is a decision rule that can only withhold a decision ("disagreement can only withhold a decision"); the SEs inside each reading are the crossed SE (L8) and E12 (c) (L20, CARRY cm W10), and agreement is not used as an error bound (C9) nor as replication: D₁/D₂ are a split of one draw on 1 seed, and L52 still labels 1 seed, preliminary (R-H11). No branch closes anything. Allowed.
- (T2) (L22): "SOAP's own step length along each direction as the common scale for both arms at that state (a readout scale held equal across arms, not a cap or step rule; BEST_STEP L9, L21)". A labelled readout scale equal across arms, taken from the reference optimizer's own step, not the theory's step and not a bar; no radius fraction, damping or trust level remains anywhere. Allowed.
- Cap and divergence per E10 item 5 (L25); no r_lin; no §8 claim. Verdict: PASS.

### S1 (rev 4.7, STRUCTURAL, R-H9): fixed
- Rev 4.8 L29 gives the routing in full for "(T3), or (C) at both states": label d6_onestep_ce_s5_branch, which matches the SCORED line at D6_theory.md L600 (and the WHY-OPEN/TEST at L610–611); reason "transport's one-step gain not resolved at an independent scale on 1 seed, CE, 2 states" (decision value, not "answered"); "D4's transport term stays undecided (not closed)"; revive triggers "a second seed or state, the MSE leg after MSEgap, or BENCH2 problems (Problem set)", each concrete and checkable; no closure and no "no effect" reading. OH2/OH3 stay on hold (L16). PASS.
- Format note: the line sits in backticks inside a contract bullet; that is the planned text. SWARM_SETUP L43 puts the live `MISS-ROUTED: <label> | no task: <reason>` line in the task's gate note, at column 0, written by the scoring fork if the branch occurs. Carried to the RUN note (W28 below).

### OWNER QUESTION (rev 4.7): lapsed
- T2's s_c = 0.5·min ρ̂₂₄ and its 0.25 companion are gone; T2 now uses SOAP's own step length (L22), tm5's alternative (D6_theory.md L608). No BEST_STEP §0–§1 excluded item is a design input. The question lapses.

### Earlier wording and the Problem set
- W25 applied (L21 "η*_D [truncation: order 1, R dropped]"). W26 applied (L3 "most arm steps cap-set (k=150 64/60/64/60, k=500 53/56/52/56 of 64; onestep.log L6, L15)"). W27 applied (CARRY L55 notes RUNS L477's failed attempt; the rerun row is knowledge's).
- Problem set restored (L43–44): CE now, MSE after MSEgap, BENCH2 problems only after their harness and tuned SOAP exist. PASS.

### CHANGES classification
- Items 1–5 STRUCTURAL (agreement rule; full MISS-ROUTED routing; T2 scale; TEST completion with r_η and cost; predictions), items 6–7 WORDING (Problem set restored; labels and cites): correct. The four-way rule and the T2 scale are STRUCTURAL, as required.

### Row (changed parts)
- Repeat check (R-H0c), NOT_DONE_BEFORE: the TEST completion re-reads the saved states and test_etaD for SE_η and r_η, new quantities; the GPU readout changes only the numerator and adds D₂ (difference and reason stated, L3, L16). Not a repeat.
- R-H14: PASS; D6 stays active with new evidence (scored d6_test_etaD, D6_theory.md L656). R-H9: PASS (S1 fixed). R-H5: PASS (rev 4.6 cited as capped only, L3; TEST cited with its SCORED line). R-H1: PASS (η*_D, ḡ_{D₁}, ḡ_{D₂}, SOAP's step each named). R-H3: PASS (truncations L26; transport order a parameter). R-H4: PASS (published SOAP states; SOAP's step a readout scale, no bar). R-H11: PASS (L52).

Findings: none STRUCTURAL. W28 WORDING: L52's reading "k=150 ≈ 0.008 vs 0.0012; k=500 ≈ 0.0010 vs 0.0008" should cite its source and arms: tm5's observation (D6_theory.md L625) gives "0.007 vs 0.0012" and "0.0013 vs 0.0008"; the test_etaD table gives dec_D 0.00805/0.00831 (awa/bwb) at k=150 and 0.00101 at k=500, with a09/b09 at 0.0025–0.0029 and 0.0009–0.0010; name the arms and say "4 batches, no SE". W29 WORDING: write the live MISS-ROUTED line at column 0 in the gate note when the branch is scored (SWARM_SETUP L43).
QUOTE: bs_optimizer/closed/SUMMARY.md | No closure from one seed, an untuned or re-implemented baseline, or a setup with an open bug. Such a result is a fact with caveats, and the direction stays on hold
QUOTE: bs_optimizer/active/inbox/2026-11-30_1938_active-admin_D6-GN-diag-transport-rev4.8.md | D4's transport term stays undecided (not closed)
QUOTE: bs_optimizer/active/inbox/2026-11-30_1938_active-admin_D6-GN-diag-transport-rev4.8.md | SOAP's own step length along each direction as the common scale for both arms at that state
QUOTE: bs_optimizer/active/inbox/2026-11-30_1938_active-admin_D6-GN-diag-transport-rev4.8.md | No threshold constant; disagreement can only withhold a decision.
DECISION: whether the D4 line (5W gain × SOAP × O4) carries the GN-diagonal transport term, read with an O4 scale whose numerator is independent of the direction-defining memory.
R-H0c: NOT_DONE_BEFORE
SIGN gate=D6 role=closed rule=R-H0c verdict=NOT_DONE_BEFORE by=closed_admin:cm contract_md5=c82b7b9872ea5f962ab28a6b129ee5f4 items=R-H0c
ROW: PASS
SIGN gate=D6 role=closed rule=ROW verdict=PASS by=closed_admin:cm contract_md5=c82b7b9872ea5f962ab28a6b129ee5f4 items=R-H0p,R-H9,R-H14,R-H5,R-H1,R-H3,R-H4,R-H11
