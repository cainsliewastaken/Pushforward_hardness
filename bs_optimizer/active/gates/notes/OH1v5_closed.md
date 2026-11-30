# OH1v5 — closed admin (closed_admin:cm, fork of the calibrated closed master), first full round, 2026-11-30 13:33
CONTRACT: bs_optimizer/active/inbox/2026-11-30_OH1-v5-contract-rev1.md, md5 936d44f28a5d6c180abad61d2491c88a (checked)
Brief: COORD term 2 (socket 1946880, checked against ROSTER.json at HEAD 4c80307). Row: R-H0p, R-H0c first, then R-H9, R-H14, R-H5, R-H1, R-H3, R-H4, R-H11.

RULES_AT: 1919c28 HEAD: 4c80307 FRAME_DIFF: read
(Frame diff 1919c28..4c80307: CHARTER +3 lines, node approvals and 'signed work moves at once'; SWARM_SETUP §0c, the admins' standing jobs. Nothing touches this row's items.)

RULINGS: (BEST_STEP.md md5 3840590332a7191c9955fa8656912262, verbatim)
- L9: - **Definition.** The best step is the lowest-loss step inside the region of convergence $R$ of the expansion of the network in its weights about the current weights (§3). The only cap is the edge of $R$. There is no ball, damping, radius, fraction or trust level, and no frozen kernel; nothing is truncated.
- L13: - **Batch (§7).** The batch best step is the same formula with the expected objective given what the step sees: the batch, the full kernel, and the uncertainty on each true kernel mode (what a method with perfect memory could track). It has the lowest expected full-data loss given the batch and on average over batches. The expected residual given the batch is an infinite series in the moments of the uncertainty (Theorem 13).
- L21: - No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result.
- L23: - Batch: the step is computed from the batch; the full dataset is used only by the theory, to judge a step once it is fixed. The full kernel and the uncertainty on each true kernel mode are taken as known ("left as an infinite series on the moments"). No distributional form (no Gaussian) is assumed. No per-mode trust levels. The metric is the expected loss on all the data.
- L189: - The per-mode form of the expected residual for cross-entropy.
- L191: - Anything about more than one step or about the final loss.
Obeyed?
- L9: obeyed. The cap is OH1 v4's 0.999·ρ̂₃₂ guard, allowed by the owner as a labelled guard on the estimate (CHARTER L391, L395; contract L13).
- L13 and L23: obeyed. The gain is MEMORY_GAIN §7's ppool, one per tensor and distribution-free; Theorem 7's shrinkage is not used (L13).
- L21: obeyed. ktr = 1 is a parameter and a labelled truncation (L13, L44).
- L189: obeyed. Every q̂, D̂, N̂_T is called a plug-in, "never M4's q" (L13, L74). M4 is DESIGN's weight-basis gain model, not Theorem 12's per-kernel-mode χ_k on CE. The theory admin should check that the "[exact under constant q ≥ 0 and ς²]" label on M4's fixed point (L26) is DESIGN's own mark.
- L191: obeyed. End losses are "fact-based only" (L10, L13, L61).

## R-H0p (premise, whole contract) — PASS
Each option and reading rule, restated in BEST_STEP terms:
1. Why question (L4): OH1 v4's late gain levels at about 0.1 (SCORED oh1v4_ce_a1_s5_gain: "median 0.0955 … over k 301–600", OH1v4_theory L219). By DESIGN M4 the late error is then set by q; the question is which truncation of the memory supplies q. This is a question about the design's truncations (M2 order 1 and diagonal; M3 basis held fixed), not about the theory's objects. Allowed.
2. Options (T)/(B)/(H) picked by the largest late share of q̂, with a "not resolved" tie rule at 2 SE (L16–18). These are measured shares of a plug-in. No theory object is made a design choice. Allowed, subject to the object-identity finding under R-H1 below (the (B) share as defined also contains a transport truncation).
3. Interim carry of full-GN transport if D̂ − N̂_T > 0 by more than 2 SE (L19). A design choice on measured quantities, labelled interim. Allowed.
4. The cap: the owner's guard, not tested. Divergences classified per E10 item 5, "inside the estimates is never inside R" (L54). Allowed.
5. No reference optimizer is used as a bar; arm 1 (OH1 v4) is the control. Lagged-kernel reuse is not used (L13). The late-phase ruling (CHARTER L394) is consistent with the why question.
6. Estimator (b) is flagged as an owner question, not decided (L88). Correct handling.

## R-H0c — NOT_DONE_BEFORE (answer right, citation wrong; see R-H5)
- OH2 and OH3 (ON_HOLD at HEAD L66ff and L84: "the bug fixed, on published SOAP, and a stability prediction from the coupled picture, tested at 3 seeds"). OH2's object is transport added to SOAP's averaged gradient with SOAP's fixed β₁. OH1 v5's object is M2's transported prior inside a filter with MEMORY_GAIN's derived gain. These are different objects, and the contract does not claim to settle OH2/OH3 (L35). Correct.
  - OH2's bug (transport added to the uncorrected exp_avg) was fixed in oh1.py with a unit check against M2 on a linear model (OH1 v1 contract L15–17: relative error 1.1e-6). It does not recur here.
  - Non-blocking: OH2 note items 2 and 6 (transport stability; "the DESIGN O1 remark that for ηλ_k p̃_k > 1 the correct carried mean changes sign"; F9 shows such directions exist) bear on a stronger, full-GN transport. The contract makes no stability statement for gnf. Suggest logging the count of directions with ηλ̂p > 1 under gnf and citing OH2 items 2 and 6. Not on my hard row; for the theory admin.
- OH1 history: the 40-arm grid, v1, v2, r3, and v4 CE at 3 seeds plus the MSE leg (STATUS: OH1 on_hold_inconclusive "superseded by the OH1v4 entry"; OH1v4 "done", MSE leg = OH1v4_MSE). Arm 1 is not rerun: it is reused after an exact reproduction smoke (L47). Arm 5 (trans = gnf) is new. No measured arm is repeated.
- But the contract's statement "OH1 v1–v4 all used gnd, the diagonal GN transport" (L35, and "Tried before" L85) is wrong when checked. OH1 v1 (active/inbox/2026-11-29_worker_OH1-revive-v1.md L46) had arm 5 "pi1, trans=exact, line | old 1.3872; the other transport estimator". Its only output is a 100-step debug, "exact 1.9047" (ON_HOLD L42). The 40-arm grid had the exact-transport arm at 1.3872. So a non-diagonal transport was tried before: estimator (b), the batch gradient at the old weights (oh1.py L15). gnf differs (a target-free GN product on xsep, which keeps M3's setting, L44), and that difference can change the answer. But it has to be stated.
- C-entries:
  - C6 respected (arm 1 subclasses published SOAP).
  - C8 n/a.
  - C9 and C10: the root-test cap with its guard is allowed since charter §2 / R-H2a; no edge certification.
  - C11 D1 bears directly on option (B); see R-H1.

## Row
- **R-H9: N/A.** No closure proposed.
- **R-H14: PASS.** OH1's path: active → closed (C1) → on hold → active → on hold (11-29, r3 miss) → OH1v4 active (11-30, P3's derived estimator, new contract) → v5 with new evidence (the v4 SCORED lines, late g ≈ 0.1). Changed every time; not a loop.
- **R-H5: FAIL.** (a) The Lookups' "Tried before: OH1 v1–v4 (diagonal transport only)" (L85) and R-H0c (L35) omit OH1 v1's trans=exact arm and the grid's exact-transport result (above). (b) The Movement line "OH1 in active since the 11-29 revival" (L87) contradicts STATUS.json: OH1 went on hold on 11-29 after the r3 miss ("step 1 result and its diagnosis"), and the active item since 11-30 is OH1v4 ("P3's derived estimator (new theory), a new contract version (v4 rev 3.1)"). (c) C11 D1 is not cited although option (B) measures the refresh.
- **R-H1: FAIL.** The refresh share is "a stand-in for the basis-rotation part of q (M3 'basis held fixed' truncation)" (L80), measured on arm 1's logs (L42). But in arm 1 the gnd transport uses λ, and λ is permuted, not rotated, at a refresh: oh1.py L279–290, "[truncation: per-direction states permuted, not rotated, at a refresh (code auditor 3, INVENTORY C)", the keys "lam", "s2", "n2"; gnd at L429–431 uses `st["lam"] * P(st["dprev"])`. That is closed/README C11 D1, inherited from published SOAP. So arm 1's post-refresh excess also contains a transport (T) error from the permuted λ, and gnf (arm 5, no λ) removes it. As defined, (B) is not M3's truncation alone, and the T-vs-B choice can be mis-assigned.
- **R-H3: PASS.** ktr = 1 is a parameter. Truncations are labelled: order 1, GN part, residual curvature dropped, batch estimate of G (L44); plug-ins (L74).
- **R-H4: PASS.** No per-flop or baseline claim. Arm 1 (OH1 v4, on published SOAP) is the control; the cost is stated in flops with one counting method (series_flops, L65).
- **R-H11: PASS.** 1 CE seed, preliminary; 3 MSE seeds; F20 labelled preliminary (L7, L49, L73). The interim carry is not a final adoption.

## Required fixes (text-only; R-H5, R-H1)
1. R-H0c (L35) and Tried before (L85): cite OH1 v1 arm 5 (trans=exact; grid 1.3872; v1 debug 1.9047, ON_HOLD L42) as the earlier non-diagonal transport (estimator (b)), and state what differs (gnf is target-free and keeps M3's setting) and why that can change the answer.
2. Movement (L87): per STATUS.json, OH1 has been on hold since 11-29, OH1v4 has been active since 11-30 (now done, MSE leg OH1v4_MSE), and v5 is new evidence on that line. Stuck loop: no.
3. Refresh share (L42, L80): name the λ-permutation truncation (oh1.py L279–290; C11 D1). Either compute the refresh share on arm 5 too and attribute the arm-1 minus arm-5 refresh excess to (T), or state that arm 1's (B) share includes gnd's permuted-λ error. Cite C11 D1 in the Lookups.

DECISION: which memory component the next memory task targets
QUOTE: bs_optimizer/closed/README.md | `oh1.py` follows published SOAP for its own diagonal states (λ, ς̂², ν̂²; `oh1.py` 114–124, md5 14479047…), so it inherits D1.
R-H0c: NOT_DONE_BEFORE
SIGN gate=OH1v5 role=closed rule=R-H0c verdict=NOT_DONE_BEFORE by=closed_admin:cm contract_md5=936d44f28a5d6c180abad61d2491c88a items=R-H0c
ROW: FAIL
SIGN gate=OH1v5 role=closed rule=ROW verdict=FAIL by=closed_admin:cm contract_md5=936d44f28a5d6c180abad61d2491c88a items=R-H0p,R-H9,R-H14,R-H5,R-H1,R-H3,R-H4,R-H11
VERDICT: BLOCK
