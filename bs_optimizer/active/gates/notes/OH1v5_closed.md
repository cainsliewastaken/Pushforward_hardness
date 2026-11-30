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

# OH1v5 rev 2 — closed admin (closed_admin:cm, fork of the calibrated closed master), delta round (SWARM_SETUP §2a), 2026-11-30 13:44
CONTRACT: bs_optimizer/active/inbox/2026-11-30_OH1-v5-contract-rev2.md, md5 65b2c0ea4ad952744b2b15e8a41f7607 (checked); supersedes rev 1 936d44f2… (diffed)
Brief: COORD term 2 (socket 1946880, ROSTER.json checked at HEAD 683a814). R-H0p on the whole revision, then the rev 1 findings against the diff, then R-H0c and the row on the changed parts.

RULES_AT: 1919c28 HEAD: 0a17ea7 FRAME_DIFF: read
(Frame diff 1919c28..0a17ea7: CHARTER +3 lines (node approvals, signed work moves at once), SWARM_SETUP §0c; no frame commit since 4c80307. Nothing touches this row.)

RULINGS: (BEST_STEP.md md5 3840590332a7191c9955fa8656912262, verbatim)
- L9: - **Definition.** The best step is the lowest-loss step inside the region of convergence $R$ of the expansion of the network in its weights about the current weights (§3). The only cap is the edge of $R$. There is no ball, damping, radius, fraction or trust level, and no frozen kernel; nothing is truncated.
- L13: - **Batch (§7).** The batch best step is the same formula with the expected objective given what the step sees: the batch, the full kernel, and the uncertainty on each true kernel mode (what a method with perfect memory could track). It has the lowest expected full-data loss given the batch and on average over batches. The expected residual given the batch is an infinite series in the moments of the uncertainty (Theorem 13).
- L21: - No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result.
- L23: - Batch: the step is computed from the batch; the full dataset is used only by the theory, to judge a step once it is fixed. The full kernel and the uncertainty on each true kernel mode are taken as known ("left as an infinite series on the moments"). No distributional form (no Gaussian) is assumed. No per-mode trust levels. The metric is the expected loss on all the data.
- L189: - The per-mode form of the expected residual for cross-entropy.
- L191: - Anything about more than one step or about the final loss.
Obeyed?
- L9: obeyed. Cap is the owner's labelled guard 0.999·ρ̂₃₂ (rev 2 L35, "the labelled guard on the estimate (CH L391, L395)"); no fraction or trust level as a step input.
- L13/L23: obeyed. Gain is MEMORY_GAIN §7's per-tensor pool (OH1 v4 arm 1's constants, L34); no distributional form; no per-mode trust; the 2-SE thresholds are "disclosed interim rules" (L53), not trust levels.
- L21: obeyed. Transport order "ktr a parameter" (L31); every truncation labelled (L31, L33).
- L189: obeyed. "q̂, D̂, N̂_T and Ŝ_T are plug-ins, never M4's q" (L53); M4 is DESIGN's weight-basis model.
- L191: obeyed. "No end-loss number (fact-based only, BEST_STEP §8 L191)" (L41).

## R-H0p (premise, whole revision) — PASS
1. Why question (L4): which part of the memory's propagation error q (transport vs the rest) sets the late level of the pooled gain, and does gnf lower it. A question about the design's truncations (M2 order 1, diagonal), not a theory object made a choice. Allowed.
2. Item 0 (L8): "it is not a test of q's size … checks only (a) q > 0 … and (b) the pooled block SE". Correctly reads q̂ ≡ g·P̂⁻ by construction; no estimate stated as the quantity. Allowed.
3. Decision tree (L9–12): no-run branches are recorded readings ("not resolvable at this cost"), not closures; (T)/(H)/"not resolved" on plug-in shares at 2 block SEs, ≥ 2 of 3 seeds; "not resolved: both go forward". Allowed.
4. Refresh excess (L30): "Diagnostic only … No decision rests on it"; permuted λ̂ assigned to (T). Theorem 5's basis invariance used to drop option (B) (L18; MEMORY_GAIN L253 "drops no basis rotation, needs no transport at a refresh" — quote verified). Whether invariance of the pooled gain rules out every refresh contribution to q is the theory admin's call; no decision rests on the diagnostic either way.
5. Ŝ_T's denominator from arm 1's trajectory, "a different trajectory, labelled" (L33). Allowed.
6. Divergence: "Divergence classes per E10 item 5; 'inside the estimates' is never 'inside R'" (L35). No bar; arm 1 is the control. Estimator (b) left in the owner's plan, untested (L63). Allowed.

## Rev 1 findings against the diff
1. R-H0c / Tried before omitted OH1 v1's trans=exact arm — FIXED. L25: "A non-diagonal transport was tried: OH1 v1 arm 5 and the 40-arm grid used trans=exact, estimator (b) (grid end/floor 1.3872; v1 debug 1.9047, ON_HOLD L42). gnf differs: it is target-free … so M3's setting holds, where (b) breaks it (DESIGN §4). That can change the answer." L61 likewise. Checked: v1 contract L46 "| 5 | pi1, trans=exact, line | old 1.3872; the other transport estimator |"; ON_HOLD L42 at HEAD carries "exact 1.9047".
2. Movement line contradicted STATUS.json — FIXED. L62: "OH1 on hold since 11-29, superseded by the OH1v4 entry; OH1v4 done (MSE leg OH1v4_MSE). OH1 v5 is a new entry on OH1v4's results". STATUS.json at HEAD: OH1 on_hold_inconclusive "superseded by the OH1v4 entry"; OH1v4 done "MSE leg = OH1v4_MSE"; OH1v5 contract_pending_audit. Matches.
3. Refresh share also carries gnd's permuted λ (R-H1) — FIXED. Option (B) dropped; L30: "In arm 1 it contains gnd's λ̂ permuted (not rotated) at a refresh (oh1.py L279–290; closed C11 D1), which is part of (T)"; L32 D̂ = "diagonal truncation + λ̂ error + λ̂ permutation"; L56 "T_d: gnd (oh1.py L429–434: λ̂ · P(d_prev))"; C11 D1 in Lookups (L60). Checked: oh1.py L279–290 docstring "[truncation: per-direction states permuted, not rotated, at a refresh …]" and index_select on "lam"; L429–434 `Tr = st["lam"] * P(st["dprev"])`; L821 `if k == 1 or k % a["pf"] == 0:`.
4. Non-blocking (OH2 items 2, 6): sign-flip count — ADDRESSED. L32: "The count of directions where T_f and T_d differ in sign (DESIGN O1 remark; OH2 items 2, 6)".

## R-H0c — NOT_DONE_BEFORE
- OH2/OH3 (ON_HOLD, held): a different object (transport on SOAP's fixed-β₁ average); "not settled here" (L25). The sign-flip log bears on OH2's settle reading but the contract claims nothing for it. Correct.
- OH1 history: arm 1 reused (CE logs exist; 20-step exact reproduction smoke at the new tree, L50); arm 5 (gnf) is new; CE moved to 3 seeds on arm 5 only. No measured arm repeated. Non-diagonal transport (b) tried before, difference and why stated (above).
- C-entries: C6 respected (published SOAP subclass); C8 n/a; C9/C10 (root-test guard allowed by charter §2 / R-H2a; no certification); C11 D1 cited and handled.

## Row
- **R-H9: PASS (N/A in substance).** No closure. The no-run branches record readings; "(H)" redirects the next memory task, it does not close transport (OH2/OH3 untouched, estimator (b) kept in the owner's plan, L63).
- **R-H14: PASS.** OH1 → OH1v4 (11-30, P3's derived gain) → OH1v5 on OH1v4's SCORED results (new evidence; STATUS entry OH1v5 exists). Changed each time; not a loop.
- **R-H5: PASS.** Lookups present (L58–63): theory, facts (F6 preliminary; OH1v4 SCORED; RUNS L380, L383–385; C11 D1), tried before with the difference and why, movement per STATUS. Accurate where checked.
- **R-H1: PASS.** T_f "M2's order-1 GN transport, a batch estimate on xsep, target-free, at θ_{t−1}"; T_d named as the coded gnd; D̂ named as the coded defect incl. λ̂ permutation; q̂ etc. "plug-ins, never M4's q". Text-only, non-blocking: L30 says "on raw per-step nu2 − sig2" but the formula is written in q̂ — state which quantity the diagnostic averages.
- **R-H3: PASS.** "transport order 1, ktr a parameter; GN part only, residual curvature dropped; CE loss to order 2 in the output change, DESIGN §3; batch estimate of G" (L31); first-order bias correction labelled (L33).
- **R-H4: PASS.** No baseline or per-flop claim; arm 1 (OH1 v4 on published SOAP) is the control; cost in flops by one method (series_flops, L44).
- **R-H11: PASS.** CE 3 seeds, MSE 3 seeds, one bench, "interim" (L53); F6 and p7_item1 labelled preliminary / 1 seed (L21–22); the decision needs ≥ 2 of 3 seeds.

DECISION: whether the next memory task targets (T) the transport, carrying gnf into the interim design, or (H) the rest
QUOTE: bs_optimizer/closed/README.md | `oh1.py` follows published SOAP for its own diagonal states (λ, ς̂², ν̂²; `oh1.py` 114–124, md5 14479047…), so it inherits D1.
R-H0c: NOT_DONE_BEFORE
SIGN gate=OH1v5 role=closed rule=R-H0c verdict=NOT_DONE_BEFORE by=closed_admin:cm contract_md5=65b2c0ea4ad952744b2b15e8a41f7607 items=R-H0c
ROW: PASS
SIGN gate=OH1v5 role=closed rule=ROW verdict=PASS by=closed_admin:cm contract_md5=65b2c0ea4ad952744b2b15e8a41f7607 items=R-H0p,R-H9,R-H14,R-H5,R-H1,R-H3,R-H4,R-H11
VERDICT: PASS

# OH1v5 rev 2.2 — closed admin (closed_admin:cm, fork of the calibrated closed master), delta check (SWARM_SETUP §2a), 2026-11-30 13:52
Contract: active/inbox/2026-11-30_OH1-v5-contract-rev2.2.md, md5 f5a52fd2b91af7107f45d1cd1ce969fa (verified). Diff read: rev 2 (65b2c0ea…) → rev 2.2; rev 2.1 (f784767a…) intermediate. Brief: COORD term 2 (socket 1946880), checked against ROSTER.json at HEAD 8e7ae97.
RULES_AT: 1919c28 HEAD: 3a8bd09 FRAME_DIFF: read
Frame diff 1919c28..HEAD: CHARTER +3 (node 62316800 approval record; "signed work moves at once"; node for OH1v4_MSE) and SWARM_SETUP §0c (standing jobs, debt_check). Neither bears on this contract's closed row.

## Changed lines (rev 2 → rev 2.2), one verdict each
1. L1–3 header (rev 2.2, supersedes rev 2.1, RULES_AT) — bookkeeping. PASS.
2. L8 "pooled block SE" → "per-seed block SE" (theory N1(b)) — text, consistent with branch 3 reading per seed. PASS.
3. L11 branch 2: "per-seed block SE of q̂ exceeds 0.1 of its mean at 2 or more of the 3 seeds ... no run, recorded as 'not resolvable at this cost'" — a decision-rule change (pooled → per seed, 2 of 3). Substance on the closed row: it records "no run" on CPU item 0 over 3 existing seeds; it closes nothing (OH2/OH3 untouched, L26 "not settled here"). R-H9 PASS, R-H11 PASS (3 seeds).
4. L12 seed-5-first rule: "Seed 5 runs first; if its late block SE of Ŝ_T exceeds 0.1, seeds 6–7 do not run and the reading is 'not resolved'." — a decision-rule change. Substance: on one seed it can only stop for imprecision, and its outcome is the existing "not resolved" branch ("both go forward to the next memory task", L12). It never adopts (T) or (H) and never stops or shelves a direction on a one-seed negative. R-H9 PASS. R-H11 PASS with a text-only note: the recorded reading should carry "1 seed, preliminary" with the SE that stopped it.
5. L13 SE convention: 5 blocks of 60, 4 dof, "2 SE ≈ 88% two-sided (t₄; 94% one-sided)", disclosed interim rule (the 88% fix; P(|t₄|<2) = 0.884 checked). PASS.
6. L14 precision: item 0 bounds only the denominator's part of Ŝ_T's error; numerator SE only after arm 5, else "not resolved"; band 0.1–0.5 — text. PASS.
7. L26 R-H0c: 1.3872 labelled "a 600-step end on the re-implementation, C6" and 1.9047 "a 100-step end, ON_HOLD L42; the two are not comparable" — checked: RUNS.md L18 "bso_slurm/arm6 | OH1 | … | end 1.3872 | OH1 grid (trans=exact) CE"; ON_HOLD L42 holds 1.9047 (v1 debug, 100 steps). Accurate. PASS.
8. L30 block length B_j = max(60, late max T), "12% of late tensor-steps with T ≥ 150 (OH1v4_theory L221)" — checked: OH1v4_theory.md L221 "T ≥ 150 on 12% of tensor-steps". PASS.
9. L34 "gnd's own noise N_d dropped, gnd being a function of T-smoothed λ̂" — truncation labelled (R-H3). PASS.
10. L40 proposer's SE prediction restated per seed (45%) — text. PASS.
11. L54 "2-SE thresholds (about 4 dof per seed) are disclosed interim rules" — text. PASS.
12. L80–93 CHANGES lists — bookkeeping; they say "decision, method and cost unchanged". The two seed rules (items 2, 3 above) do change decision rules, but only toward "not resolved / no run". Judged above: no hard-item effect.
- Earlier non-blocking note (rev 2 block, L109: L30 "on raw per-step nu2 − sig2" vs a formula in q̂): NOT addressed (now rev 2.2 L31, unchanged). Still non-blocking, since "No decision rests on it" (L31).

## R-H0p (changed lines) — PASS
No changed line treats a theory object as an option, reads a divergence or a spread as an error bound, uses a reference as a bar, or presents a §8 item as theory. The 2-SE level is a disclosed interim rule (t₄ ≈ 88%), not a theory claim. q̂, D̂, N̂_T, Ŝ_T stay "plug-ins, never M4's q" (L54).

## Row on the changed parts
- R-H0c: NOT_DONE_BEFORE (unchanged; L26 now labels both earlier exact-transport numbers correctly).
- R-H9 PASS (no closure; both seed rules end in "not resolved" or "no run"). R-H14 PASS (L62 unchanged). R-H5 PASS (Lookups L58–62 unchanged and accurate). R-H1 PASS. R-H3 PASS (N_d drop labelled). R-H4 N/A (no per-flop comparison; arm 5 vs arm 1 with OH1 v4's constants held equal, L35). R-H11 PASS (3 seeds for any target; the one-seed stop reads "not resolved"; text note in item 4).
- Text-only, non-blocking: (a) item 4's label; (b) the L31 note carried from rev 2.

QUOTE: bs_optimizer/closed/README.md | `oh1.py` follows published SOAP for its own diagonal states (λ, ς̂², ν̂²; `oh1.py` 114–124, md5 14479047…), so it inherits D1.
R-H0c: NOT_DONE_BEFORE
SIGN gate=OH1v5 role=closed rule=R-H0c verdict=NOT_DONE_BEFORE by=closed_admin:cm contract_md5=f5a52fd2b91af7107f45d1cd1ce969fa items=R-H0c
ROW: PASS
SIGN gate=OH1v5 role=closed rule=ROW verdict=PASS by=closed_admin:cm contract_md5=f5a52fd2b91af7107f45d1cd1ce969fa items=R-H0p,R-H9,R-H14,R-H5,R-H1,R-H3,R-H4,R-H11

# OH1v5 rev 2.3 — closed admin (closed_admin:cm, fork of the calibrated closed master), delta check (SWARM_SETUP §2a), 2026-11-30
Contract: active/inbox/2026-11-30_1440_active-admin_OH1-v5-contract-rev2.3.md, md5 88d8162d9f341866471725a1c3847a97 (verified). Diff read: rev 2.2 (f5a52fd2…) → rev 2.3. Brief: COORD term 2 (socket 1946880), checked against ROSTER.json at HEAD b0c3dd7.
RULES_AT: 1919c28 HEAD: 3a460ff FRAME_DIFF: read
Frame diff 1919c28..HEAD: CHARTER +3 (node approvals; "signed work moves at once") and SWARM_SETUP §0c (standing jobs, debt_check, miss routing, failure series in calibration). None bears on this contract's closed row.
Note on ids: rev 2.3's "F1, F2, F3, F5, F6" are the code worker's contract points ($SCRATCH/hn_logs/held/OH1v5/code/TRACE.md L93–L97), not knowledge facts F3/F5; the citations were checked against TRACE.md, not knowledge/soap/FACTS.md.

## Changed items (rev 2.2 → rev 2.3), one verdict each
1. L1–3 header (rev 2.3, AUTHOR am2-proposer, supersedes rev 2.2) — bookkeeping. PASS.
2. L10 branch 1 (TRACE F6): "If late pooled q̂ is not > 0 by 2 per-seed SEs at 2 or more of the 3 seeds: no arm-5 run on that loss, and the reading is recorded. (... one seed cannot decide a loss.)" — a decision-rule change (per loss → per seed, 2 of 3), matching the script (TRACE L97). Substance: its only negative outcome is "no arm-5 run ... recorded", on CPU over 3 existing seeds; nothing is closed or shelved, and one seed cannot decide it. R-H9 PASS, R-H11 PASS.
3. L13 SE convention: "2–4 blocks where the block is longer, 1–3 dof, a lower level, stated per seed. A disclosed interim rule." — text consequence of item 4. PASS.
4. L30 item 0's SE (TRACE F1, F2): the decision quantity is the pooled q̂ (the trace over tensors, Theorem 5), its per-seed SE from blocks of B = max(60, ΣS̄-weighted late median T) on the pooled series, every tensor in; the understated-SE truncation labelled, the share of T > B reported, "above 0.25 the seed reads branch 2 'not resolvable'"; the SE's own error 1/√(2ν) stated; bound/indep printed and unused. **Disclosed:** fixed after the CE item-0 debug values under the pooling rules were seen (TRACE L85–L91: bound "no run", indep/common "may run"). Substance on the closed row: a method change in an estimator (the theory admin rules on it, as L30 says). Pooling is over tensors within a seed, never across seeds; the reading stays per seed, 2 of 3, so seed variance is not hidden and no closure is licensed (every outcome is "no run", "not resolvable" or "not resolved"). The post-hoc choice is disclosed with its reason, not hidden (R-H0p obeyed). R-H9 PASS, R-H11 PASS, R-H3 PASS (truncation labelled with its share).
5. L31 refresh diagnostic (TRACE F3): refresh steps re-defined as published SOAP's ((k − 1) % 10 = 0), the L821 set labelled "a flop-count convention, printed beside". Checked: bench/oh1.py L821 `if k == 1 or k % a["pf"] == 0:`; TRACE L95 F3. Diagnostic only, "No decision rests on it". PASS.
6. L54 labels: "The 2-SE thresholds (1–4 dof per seed, stated) and item 0's block rule are disclosed interim rules." — text. PASS.
7. L94–100 CHANGES (TRACE F5): measured cost 3.67e14 against the stated "at most 3.66e14" (+0.35%), "restated with the RUN lines". Checked: TRACE L96 "3 + 3 seeds total 3.67e14 ... (the MSE arm-1 base measured 1085.6F, not 1083F)". The Cost section (L45–46) still reads "1083F" and "Total at most 3.66e14" — a text inconsistency deferred to the RUN lines; cost is R-H8/R-H10 (active), not on this row. Non-blocking.

## Earlier notes (rev 2.2 block)
- (a) "label a seed-5 stop '1 seed, preliminary'": NOT addressed (L12 unchanged: "seeds 6–7 do not run and the reading is 'not resolved'"). Still non-blocking: the outcome adopts and closes nothing.
- (b) L31 "on raw per-step nu2 − sig2" vs a formula in q̂: NOT addressed (L31 still says "on raw per-step nu2 − sig2, (mean q̂ at refresh steps − elsewhere)/(pf · mean q̂)"). Non-blocking, diagnostic only.

## R-H0c on the changed parts — NOT_DONE_BEFORE (unchanged)
Item 0 still reads the existing OH1 v4 arm-1 logs (L21, RUNS L370–378, cited); no measured cell is re-run. The F-points touch no OH5, OH1-history or closed/ entry. Text-only note for the coordinator / knowledge master (not this row): the CPU item-0 debug runs behind TRACE L85–L91 (CE s5–s7; item0_mse_debug_s5s6.out) have no knowledge/RUNS.md row (grep "item0" / "item 0": none); SWARM_SETUP §2b asks a row for every run of any kind.

## R-H0p (whole revision) — PASS
Restated: item 0 is a computation on logs that decides only whether arm 5 runs; arm 5 measures the transport defect the theory leaves open (R-H0a PARTLY_ANSWERED, L19); outcomes (T), (H), "not resolved", "no run". No option treats a theory object as a design choice; no estimate is called M4's q ("plug-ins, never M4's q", L54); no divergence reading, no bar, no §8 claim ("No end-loss number", L42); the 2-SE levels and the block rule are disclosed interim rules; the post-hoc block rule is disclosed with its reason. BEST_STEP L191 obeyed; L21, L23 not touched by the changed lines.

## Row on the changed parts
R-H9 PASS (no closure anywhere). R-H14 PASS (movement line unchanged). R-H5 PASS (Lookups L58–62 unchanged and accurate). R-H1 PASS (pooled q̂ named a plug-in; the estimator's SE error stated). R-H3 PASS (block-correlation truncation labelled). R-H4 N/A (arm 5 vs arm 1 with OH1 v4's constants held equal; no per-flop comparison). R-H11 PASS (3 seeds per loss; per-seed 2-of-3 readings; one-seed stop reads "not resolved"; note (a) carried).
Text-only, non-blocking: (a), (b) above; Cost L45–46 vs CHANGES item 4 (3.66e14/1083F vs 3.67e14/1085.6F); the missing RUNS rows for the item-0 debug runs.

QUOTE: bs_optimizer/closed/README.md | `oh1.py` follows published SOAP for its own diagonal states (λ, ς̂², ν̂²; `oh1.py` 114–124, md5 14479047…), so it inherits D1.
R-H0c: NOT_DONE_BEFORE
SIGN gate=OH1v5 role=closed rule=R-H0c verdict=NOT_DONE_BEFORE by=closed_admin:cm contract_md5=88d8162d9f341866471725a1c3847a97 items=R-H0c
ROW: PASS
SIGN gate=OH1v5 role=closed rule=ROW verdict=PASS by=closed_admin:cm contract_md5=88d8162d9f341866471725a1c3847a97 items=R-H0p,R-H9,R-H14,R-H5,R-H1,R-H3,R-H4,R-H11

# OH1v5 rev 2.4 — closed admin (closed_admin:cm, fork of the calibrated closed master), delta check (SWARM_SETUP §2a), 2026-11-30
Contract: active/inbox/2026-11-30_1442_active-admin_OH1-v5-contract-rev2.4.md, md5 2afcd1dfb617b2f2068a1b1d54edc1fe (verified). Diff read: rev 2.3 (88d8162d…) → rev 2.4; rev 2.4 supersedes rev 2.2 and rev 2.3. Brief: COORD term 2 (socket 1946880), checked against ROSTER.json at HEAD 83a911f.
RULES_AT: 1919c28 HEAD: 83a911f FRAME_DIFF: read
Frame diff 1919c28..HEAD: CHARTER +3 (node approvals; signed work moves at once), SWARM_SETUP §0c (+22: standing jobs, debt_check, miss routing, failure series in calibration). None bears on this contract's closed row.
Note on ids: rev 2.4's "F1–F3" are the theory admin's R-H1b rulings (gates/notes/OH1v5_theory.md L288–315), not knowledge facts; "F3" is the refresh-step set of the diagnostic, not knowledge/soap/FACTS.md F3. Context read (read-only): OH1v5_theory.md rev 2.3 check (L324–359: R-H1, R-H2a, R-H6, R-H8 FAIL, R-H1b FAIL pending oh1v5_q.py) and OH1v5_code.md (item-0 pooling-default FAIL); both are other rows.

## Changed items (rev 2.3 → rev 2.4), one verdict each
1. L1–3 header (rev 2.4, AUTHOR am2-proposer, supersedes 2.2 and 2.3) — bookkeeping. PASS.
2. L13 SE convention: "block SE of the pooled series over the included set I ... fewer blocks where the block is longer, dof printed per seed; below 3 blocks the sum bound decides. A disclosed interim rule." — a decision-rule change (which SE decides). Substance below (item 4). PASS.
3. L30 item 0, included set (ruling F1): "A tensor with fewer than 2 late blocks (window = all steps) is excluded; item 0, Ŝ_T and branches 1–3 read the trace over the included set I, labelled with the excluded share of ΣS̄ (CE debug: 0.49 / 0.22 / 0.37 at s5/6/7, TRACE L93), and every result line says "over I (excluded share x)". ... No threshold is set on the share; a reading at 0.49 is labelled as resting on half the network." — alters the method. Closed-row substance: the excluded part stays visible on every result line, with its share and the reason (cumulative-mean lag, MEMORY_GAIN Theorem 3(iv)); no reading treats I as the whole network. The decisions it feeds are (T)/(H)/"not resolved"/"no run" for the NEXT memory task's target; none is a closure, and OH2/OH3 stay open (L19: "OH2/OH3 ... are not settled here"). PASS. Non-blocking: a later citation of an (H) reading must keep "over I (excluded share x)"; the excluded tensors' transport is not assessed by this task (say so once in the Labels section).
4. L30 per-seed SE (ruling F2): the decision SE is the block SE of the pooled series over I in blocks of max_{j∈I} B_j ("common", cross-tensor covariances kept); below 3 blocks the conservative sum bound decides; the anti-conservative quadrature "is printed only, never decides". Substance: pooling is over tensors within one seed, never across seeds; every branch reads per seed, 2 of 3; the fallback is the conservative bound. It cannot hide seed or block variance in a way that licenses adopting or closing: (T) carries gnf "as interim", (H) and "not resolved" close nothing, and the one-seed stop reads "not resolved" (L12). R-H9 PASS, R-H11 PASS. The post-hoc fix is disclosed ("fixed after the CE item-0 debug values ... were seen"); whether the estimator is right is the theory admin's (R-H1b, R-H8), not this row.
5. L31 refresh diagnostic (ruling F3): refresh = "the end of steps k with (k − 1) % pf = 0, k > 1 (k = 11, 21, …, 591)"; the flop-count set "is off by one and is not used". Diagnostic only ("No decision rests on it"). Touches no knowledge fact, no measured cell, no OH4/OH6 settle condition. PASS.
6. L102–105 CHANGES (rev 2.3 → 2.4) — record of items 3–5; states "arm 5, its decision and cost unchanged". PASS.

## Earlier notes (rev 2.2 / 2.3 blocks)
- (a) seed-5 stop labelled "1 seed, preliminary": NOT addressed (L12 unchanged: "seeds 6–7 do not run and the reading is 'not resolved'"). Non-blocking: that outcome adopts and closes nothing.
- (b) L31 "on raw per-step nu2 − sig2" vs a formula in q̂: NOT addressed (L31 still: "the refresh excess on raw per-step nu2 − sig2, (mean q̂ at refresh steps − elsewhere)/(pf · mean q̂)"). Non-blocking, diagnostic only.
- (c) Cost L46–47 ("1083F", "Total at most 3.66e14") vs CHANGES item 4 (3.67e14, 1085.6F): NOT addressed in the Cost section; deferred to the RUN lines (L100). Non-blocking; cost is R-H8/R-H10 (active).
- (d) RUNS.md rows for the CPU item-0 debug runs (TRACE L85–L91): still none at HEAD (grep "item0" / "item 0" / "oh1v5" in knowledge/RUNS.md: none). Not a contract text item; for the coordinator / knowledge master (SWARM_SETUP §2b, §0c debt).

## R-H0c on the changed parts — NOT_DONE_BEFORE (unchanged)
Item 0 still reads only the existing OH1 v4 arm-1 logs (L21, RUNS L370–378); no measured cell is re-run. The included-set rule and the common SE touch no OH5, OH1-history or closed/ entry. The R-H0c paragraph (L19) is unchanged from rev 2.3: OH1 v1 arm 5 / grid trans=exact cited and distinguished (gnf target-free; M3's setting holds), OH2/OH3 left open.

## R-H0p (changed lines) — PASS
Restated: item 0 is a computation on logs, now over the included set I with the excluded share on every line; its decision SE is a disclosed interim rule, conservative where dof are few; the refresh diagnostic is re-indexed and decides nothing. No theory object is made a design option, no estimate is called M4's q, no divergence reading, no bar, no §8 claim. "Divergence classes per E10 item 5; 'inside the estimates' is never 'inside R'" (L36) unchanged. BEST_STEP L191 obeyed; L21, L23 not touched by the changed lines.

## Row on the changed parts
R-H9 PASS (no closure; OH2/OH3 not settled here). R-H14 PASS (movement line unchanged). R-H5 PASS (Lookups L59–63 unchanged and accurate). R-H1 PASS on this row (included-set statistic labelled "over I"; estimator correctness is R-H1b, theory). R-H3 PASS (exclusion and SE rules stated with their reasons). R-H4 N/A (arm 5 vs arm 1, OH1 v4 constants held equal; no per-flop comparison). R-H11 PASS (3 seeds per loss; per-seed 2-of-3; one-seed stop "not resolved"; note (a) carried).
Text-only, non-blocking: items 3 (Labels line on the excluded tensors), (a), (b), (c); (d) to the coordinator.

QUOTE: bs_optimizer/active/inbox/2026-11-30_1442_active-admin_OH1-v5-contract-rev2.4.md | OH2/OH3 (transport on SOAP's fixed-β₁ average) are a different object and are not settled here.
R-H0c: NOT_DONE_BEFORE
SIGN gate=OH1v5 role=closed rule=R-H0c verdict=NOT_DONE_BEFORE by=closed_admin:cm contract_md5=2afcd1dfb617b2f2068a1b1d54edc1fe items=R-H0c
ROW: PASS
SIGN gate=OH1v5 role=closed rule=ROW verdict=PASS by=closed_admin:cm contract_md5=2afcd1dfb617b2f2068a1b1d54edc1fe items=R-H0p,R-H9,R-H14,R-H5,R-H1,R-H3,R-H4,R-H11

# OH1v5 rev 2.5 — closed admin (closed_admin:cm, fork of the calibrated closed master), text-only confirmation (SWARM_SETUP §2a), 2026-11-30
Contract: active/inbox/2026-11-30_1445_active-admin_OH1-v5-contract-rev2.5.md, md5 56b454932f1b1301ea320f9b5e8334f4 (verified). Diff read: rev 2.4 (2afcd1df…) → rev 2.5. Brief: COORD term 2 (socket 1946880), checked against ROSTER.json at HEAD d5beea5.
RULES_AT: 1919c28 HEAD: ed3daa3 FRAME_DIFF: read
Frame diff 1919c28..HEAD: CHARTER +3 (node approvals; signed work moves at once), SWARM_SETUP §0c +22 (standing jobs, debt_check, miss routing, failure-series calibration). None bears on this contract's closed row.

## Diff (rev 2.4 → 2.5): only the stated items — verified
1. L1–3 header (rev 2.5; "Text-only revision ... decision, method and rules unchanged"; RULES_AT/HEAD line) — bookkeeping. PASS.
2. L13 dof wording: "On every logged seed of both losses max_{j∈I} B_j = 134–147, so the pooled series has 2 blocks (1 dof) and the sum bound (a Cauchy–Schwarz upper bound, no t level) decides; the 4-dof / ≈ 88% two-sided level of 5 blocks of 60 steps applies to no logged seed." Rule unchanged (rev 2.4 already: "below 3 blocks the sum bound decides"); the text now states which branch applies. Checked: blocks of 134/147/144 (CE) and 134/138 (MSE s5/s6), "2 blocks", in item0_ce_debug.out L25/L53/L81 and item0_mse_debug_s5s6.out L25/L53. PASS.
3. L25 item-0 debug values, labelled "DEBUG, worker CPU check, unaudited": CE excluded share 0.490/0.224/0.366, bound SE/q̂ 0.107/0.130/0.079, branch 1 yes 3/3, branch 2 at 2 of 3; MSE s5/s6 share 0.493/0.133, SE/q̂ 0.089/0.236, s7 not logged. All match the outputs on disk verbatim (ce L25/28/53/56/81/84/87; mse L25/53) and RUNS.md L393–394. R-H11 PASS: labelled debug/unaudited, 1 seed per cell; MSE is 2 of 3 seeds and drives nothing.
4. L26 "Expected reading (from debug data already seen, not a result): under this contract's rule CE item 0 gives branch 2, "not resolvable at this cost", and no CE arm-5 run, unless the audited item 0 differs." R-H9 PASS: an expectation, not a decision; the decision is the audited item 0's, and "not resolvable at this cost" is the rule's existing outcome (signed at rev 2.2–2.4), which closes, shelves and settles nothing (OH2/OH3 still "not settled here", L19).
5. L107–112 CHANGES (rev 2.4 → 2.5) — record of items 2–4 and the md5 fix. PASS as a record; see FLAG.

## R-H0p (changed lines) — PASS
Restated: the dof sentence states that the conservative sum bound decides at every logged seed; the debug values are cited as observations with their labels and an expectation of the signed rule's outcome. No debug run is read as a result, no theory object becomes an option, no estimate is called M4's q or Theorem 12's χ_k (RUNS L393 labels them weight-basis plug-ins), no bar, no §8 claim, no divergence reading. BEST_STEP L191 obeyed; L21, L23 not touched.

## Debug provenance — FLAG (non-blocking on this row; R-H12 is the knowledge admin's)
The md5s rev 2.5 quotes were right when written (RUNS.md L393–394: item0_ce_debug.out b1708b8b… at 14:44:58, item0_mse_debug.out ad4ebe97… at 14:45:01), but the worker rewrote held/OH1v5/code at 14:50:18, after rev 2.5:
- smoke/item0_ce_debug.out is now c2bf5c17d2845540af103f3f40a1c5e5 (the FIRST-run output, header "pooled SE: bound ...", L88 "the contract does not fix the pooling"), not b1708b8b;
- smoke/item0_mse_debug.out (ad4ebe97) no longer exists; smoke/item0_mse_debug_s5s6.out (a2a097075960512bf49bdeb31e022e62), which rev 2.5 calls "since replaced", is back;
- TRACE.md is now 52d13e6c0e…, not 47635e41;
- bs_optimizer/bench/oh1v5_q.py is 3466737b6c5bffffbdb4cbe299303367, as quoted (matches).
The decision-bound values (bound SE/q̂, shares, block counts) are identical in both versions, so no reading changes. But the files the contract cites by md5 are not on disk; the knowledge master should re-pin the debug outputs (or the worker restore them) before rev 2.5's R-H0b citation is relied on, and the coordinator should stop further writes in held/OH1v5/code without a new md5 record.

## Earlier notes
- Labels line "the excluded tensors' transport is not assessed" (rev 2.4 note): NOT addressed. Non-blocking.
- (a) seed-5 stop labelled "1 seed, preliminary": NOT addressed (L12/L86 unchanged). Non-blocking; that outcome adopts and closes nothing.
- (b) L31 raw nu2 − sig2 vs a formula in q̂: NOT addressed (L33 unchanged). Non-blocking, diagnostic only.
- (c) Cost "at most 3.66e14" / 1083F (L48–49) vs the measured 3.67e14 (L102): NOT addressed. Non-blocking (R-H8/R-H10, active).
- (d) RUNS.md rows for the CPU item-0 debug runs: ADDRESSED (knowledge/RUNS.md L391–394, with FLAGs).

## Row on the changed parts
R-H0c NOT_DONE_BEFORE (unchanged; item 0 reads existing OH1 v4 arm-1 logs; no measured cell re-run). R-H9 PASS (expectation only; no closure). R-H14 PASS (movement line unchanged). R-H5 PASS (Lookups unchanged; the R-H0b citation's md5 drift is the FLAG above, caused after writing). R-H1 PASS (debug statistics labelled plug-ins). R-H3 PASS. R-H4 N/A (no per-flop comparison). R-H11 PASS (debug labelled; MSE 2 of 3 seeds drives nothing).

QUOTE: bs_optimizer/active/inbox/2026-11-30_1445_active-admin_OH1-v5-contract-rev2.5.md | OH2/OH3 (transport on SOAP's fixed-β₁ average) are a different object and are not settled here.
R-H0c: NOT_DONE_BEFORE
SIGN gate=OH1v5 role=closed rule=R-H0c verdict=NOT_DONE_BEFORE by=closed_admin:cm contract_md5=56b454932f1b1301ea320f9b5e8334f4 items=R-H0c
ROW: PASS
SIGN gate=OH1v5 role=closed rule=ROW verdict=PASS by=closed_admin:cm contract_md5=56b454932f1b1301ea320f9b5e8334f4 items=R-H0p,R-H9,R-H14,R-H5,R-H1,R-H3,R-H4,R-H11
