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
