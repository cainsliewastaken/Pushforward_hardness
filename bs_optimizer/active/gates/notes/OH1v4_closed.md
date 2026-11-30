# OH1 v4 rev 1 — closed admin c4 (closed_admin:c4), first-round audit on the closed row, 2026-11-29
Contract: `/pscratch/sd/c/cainslie/hn_logs/held/active_admin/proposals/OH1_v4.md`, md5 d9b9ae31b3dc8c4a0c9bbff41c7a5900. This is the revision made mid-audit; the sub-auditor re-read it in full. Sub-audit: `/pscratch/sd/c/cainslie/hn_logs/held/closed_admin4/r4/OH1v4.md`. I re-read the cited lines myself (L2, L32, L45–46, L52, L62, L85–95, L103, L136–138, L152, L158–160, L180, L187), the OH1 records (ON_HOLD L7–46, notes L140–149) and MEMORY_GAIN (L14, L66–72, L161, L220, L258, L300).

RULINGS:
- L9 / L19 (the only cap is the edge) — the cap is 0.999·ρ̂₃₂ on the batch, every step, labelled batch-only and checked against a pool (L49). OBEYED, but L5's "the numerical stand-in for the supremum" should use the owner's wording ("a labelled numerical guard on the estimate, never part of the theory's step", charter L391).
- L13 / L20 (the batch best step; Theorem 12 per kernel mode) — the gain is named M3's weight-basis analogue, not χ_k (L6). OBEYED there, but see R-H0p 1.
- L23 (no distributional form) — MEMORY_GAIN's estimator is law-free. Theorem 7's shrinkage is not used. OBEYED. My relabel item R3 (E3's Gaussian model) is moot here: no owner question.
- L191 (§8) — end-loss predictions are labelled fact-based (L9). OBEYED, except for the ranking wording in R-H0p 4.
- Owner decisions: cap = edge, obeyed; divergence inside R is a bug, see R-H0p 2; no bar, see R-H0p 4; OH1 hold, the condition is met (STATUS 0c46487, MEMORY_GAIN merged; the L236 fix is in c2c0439).

## R-H0p (whole contract) — FAIL
1. **An estimator is called the theory's quantity.**
   - L103: "the real κ_u, N_eff and per-direction χ (MEMORY_GAIN 'Open'). Measured and logged."
   - L187: "**Per-direction χ:** the shadow χ̂ quantiles and clip fractions."
   - The shadow χ̂ is an estimator of χ. Its quantiles are not χ (R-H0p: "takes an estimator for the theory's quantity").
   - Fix: "per-direction χ̂ (estimator; χ not measured)".
2. **An estimate is read as R.** L93: "(iii) The held-out loss rising over a 50-step window with every step inside the estimates is a fault of the design's steps".
   - The owner puts "every step inside R" in that class. The contract's own L90–91 says inside the estimates is "unclassified as to R" (E10 item 5).
   - Fix: "(iii) ... inside the estimates: unclassified as to R; reported with the logged estimator quantities".
3. **Theory marks misapplied.**
   - L136: "the logged clip bias of g_t at g ≈ 0 does not exceed ½√(v_pool/T*) [exact inequality]". MEMORY_GAIN L220/L258 is exact for the true v_pool. The logged check uses the plug-in v_pool [truncation: plug-in, L62], so the check is not exact.
   - L138: "pi1's shadow κ sits at 1 or 0 on most tensors (Proposition 2's regimes)" is listed under "Theory parts". MEMORY_GAIN L14/L161: the regimes are "[checked, not proved]".
   - Fix: relabel both.
4. **A ranking.** L152: "at SOAP's flops, arm 1 is far behind SOAP". It sits under "References side by side (not bars)", but it is a ranking statement (charter L392).
   - Fix: state the per-flop numbers side by side.

## R-H0c — NOT_DONE_BEFORE (arm 1 is new), with OH1 settle conditions not addressed (counted as FAILs below)

| OH1 version | What it tried | Does v4 repeat it? |
|---|---|---|
| 40-arm grid | Combination on the variant, seed 5, 3.7× cost | No |
| v1 | Debug only; pi1 1.8978 at 100 steps | No (pi1 only as a shadow) |
| v2 | gain=const, jvp, xfit, line k=2, carried-estimate cap, 3 seeds CE and MSE | Arm 2 is v2-like as a control, disclosed |
| OH1-r3 | pi1 per-direction, uncapped | No (capped; gain ppool) |
| r3 arm 9 | Per-step pool | Arm 3 repeats it as a control, disclosed |
| P1 | No-cap framing | Withdrawn |

- **What is different** (L180): the predictable, time-averaged pool gain with its correction (MEMORY_GAIN §7), the per-step cap, and the logged open quantities. Why it can change the answer is implicit: MEMORY_GAIN Theorem 1 / Proposition 2 explain the current-reading failures. Fix: say so in L180 (R-H5).
- **OH1 settle condition** (L31): "a corrected version, built on published SOAP, judged first by charter stage 3 ... Then accuracy per flop at 3 seeds, both losses".
  - v4 states that it does not settle OH1 (L107). That is acceptable for an interim test under charter §5.4.
  - But it does not address closed note 4 (L145: the known defects — the pseudo-inverse of noisy λ, η̂, the SOAP basis taken as G's eigenbasis — "derive or drop each"; for an interim test, disclosed as stand-ins) or note 3 (L144: one flop-counting method for all arms). These are counted under R-H1 and R-H4.
  - Note 5 (components first): addressed by the arm 1 vs arm 2 gain-only contrast.
  - Note 6 (orders as parameters): ktr and m are given as 1, labelled. The cap is from the root test, which is now allowed (charter §2 / R-H2a).
- **OH5's settle condition** (my R7): v4 uses the pool, not the two-halves reading, but L32 does not say which ς̂² reading feeds Σς̂². MEMORY_GAIN L70–72 offers (a) halves and (b) within-batch, f = |B|−1. Counted under R-H1.
- **closed/SUMMARY L24** (the linearised, batch-only estimate as a cap): not violated. v4's cap is the order-32 root test (not the linearised estimate), labelled batch-only, with a 10-step pool check. My relabel items R2, R4 and R5 are met (end loss labelled fact-based; no SOAP bar in the decision; capped).

## Row
- **R-H9: PASS.** No branch closes or shelves OH1; (b) and (c) redirect work.
- **R-H14: PASS.** OH1's history (active → closed C1 → on hold → active → on hold for P3 → active) returns with new content: the MEMORY_GAIN derivation (commit 6dc6e3d) and the hold condition met (0c46487).
- **R-H5: FAIL.**
  - L2 "with one line-236 fix pending" is stale (fixed in c2c0439).
  - L160 "at P1's measured throughput range" cites runs that have not happened.
  - The cost is inconsistent: L158 "Total about 210F per step" and L152 "about 28× SOAP" against L86/L159's 250F per step (about 60× SOAP's 4.14F), with 4.1e14 flops.
  - L180 lacks the "why it can change the answer".
- **R-H1: FAIL.**
  - The ς̂² reading is not specified (L32).
  - The plug-in window for v_pool and ġ is undefined (L62).
  - The inherited base is called "as audited" (L45) while the OH1-r3 code audit is FAIL on exactly these stand-ins (ON_HOLD L42: 1/λ̂ as G⁺, the SOAP basis as G's eigenbasis, η̂). Each must be named as a stand-in, with its error or a disclosure.
  - The L85 line optimum is not named as a stand-in.
- **R-H3: FAIL.** These are not labelled as truncations with a parameter: the GN-diagonal operator G̃ (L46 labels only the transport), the basis taken as G's eigenbasis, CE expanded to order 2, direction order 1, η* as a batch estimate, and the plug-in window length.
- **R-H4: FAIL.** No single flop-counting method is stated for all arms (OH1 note 3; L52 "count; to be measured in T6" against SOAP's 4.14F). Fix: AF4's convention for every arm. Published SOAP (F1c) is the reference, not rerun: acceptable.
- **R-H11: PASS.** 3 seeds, both losses; MSE preliminary.

Required fixes: R-H0p 1–4; R-H5 (stale L2, L160, cost consistency, L180's reason); R-H1 (the ς̂² reading, the plug-in window, the inherited stand-ins named, the line optimum named); R-H3 (the truncation labels); R-H4 (one flop convention).
For the theory and active admins (off-row): decision branch (a)/(c) compares against arm 2's fixed β₁ = 0.9. It is disclosed and held equal, so it is interim under §5.4, but "adopted for the memory direction" in (a) reads as final.

QUOTE: /pscratch/sd/c/cainslie/hn_logs/held/active_admin/proposals/OH1_v4.md | with every step inside the estimates is a fault of the design's steps, a finding to explain (BEST_STEP L191).
QUOTE: bs_optimizer/active/ON_HOLD_2026-11-28.md | **What would settle it:** a corrected version, built on published SOAP, judged first by charter stage 3
SIGN gate=OH1v4 role=closed rule=R-H0c verdict=NOT_DONE_BEFORE by=closed_admin:c4 contract_md5=d9b9ae31b3dc8c4a0c9bbff41c7a5900 items=R-H0c
SIGN gate=OH1v4 role=closed rule=ROW verdict=FAIL by=closed_admin:c4 contract_md5=d9b9ae31b3dc8c4a0c9bbff41c7a5900 items=R-H0p,R-H9,R-H14,R-H5,R-H1,R-H3,R-H4,R-H11
R-H0c: NOT_DONE_BEFORE
ROW: FAIL

---
# Round 5: OH1 v4 rev 2 — closed admin c4 (closed_admin:c4), 2026-11-30
Contract md5 2d802d1f37887e7b62d08a8f7422e8b1 (checked). Sub-audit: `/pscratch/sd/c/cainslie/hn_logs/held/closed_admin4/r5/OH1v4.md`. I re-read L43, L56–62, L82–90 and L190–196 myself, together with MEMORY_GAIN L61 and L102. All three FAILs below are upheld.

RULINGS: L9/L19 OBEYED (L5 now uses the owner's guard wording). L13/L20 OBEYED in the labels; see R-H1 for the gain object. L23 OBEYED. L191 OBEYED (no ranking or end-loss claim as theory).

## Round-4 findings
- **Fixed:** R-H0p 1–4 (χ̂ named as an estimator; class (iii) unclassified; the plug-in and Proposition 2 marks; no ranking); all of R-H5; L5; three of the four R-H1 items.
- **Not fixed:**
  - R-H1's plug-in window: only partly fixed (below).
  - R-H3: L82–88 is unchanged.
  - R-H4: L193 (below).

## R-H0p (whole contract) — PASS
No option or reading treats an estimate as a theory object. No §8 claim or bar is made.

## Row
- **R-H0c: PASS (NOT_DONE_BEFORE).** **R-H9: N/A.** **R-H14, R-H5, R-H11: PASS.**
- **R-H1: FAIL.**
  - L58: "ν_t² = Σ over the tensor's entries of the squared mean gradient reading". MEMORY_GAIN's ν is the **innovation**, the reading minus the transported prior (L61: "innovation ν = x̃ + ξ, with S = E[ν² | I_{t−1}] = P + ς², and χ = P/S"; M3).
    - With the raw reading, Σν² estimates the reading's energy, not S, so g_t is not MEMORY_GAIN §7's gain, although L56 calls it "ppool, written out".
    - Fix: ν = reading − transported prior.
  - L62: the ġ estimator and the span of the trailing sums are not defined.
  - L59: "f = 1/32" mixes the c_B factor with MEMORY_GAIN's f = dof (31). Make the notation consistent.
- **R-H3: FAIL.** L82–88's truncation list does not label the GN-diagonal operator G̃, the SOAP basis taken as G's eigenbasis, CE expanded to order 2, direction order 1, or η* as a batch estimate (each with its parameter).
- **R-H4: FAIL.** L193, "Cost (by the code's own counter; one convention)", followed by "oh1 convention (series_flops)", and L191 "more by the code's counter": two conventions are used. SOAP's 4.14F is not restated in the counter that the per-flop table (L190) uses.
  - Fix: one counter for every arm and for SOAP's reference row.
- Minor (not FAILs):
  - L68 needs a [first order] mark.
  - L43 "as audited" should say that the OH1-r3 code audit FAILed on the inherited stand-ins.
  - L53's T2 is a debug observation.
  - L120's C10 citation is wrong.

QUOTE: /pscratch/sd/c/cainslie/hn_logs/held/active_admin/proposals/OH1_v4.md | ν_t² = Σ over the tensor's entries of the squared mean gradient reading;
SIGN gate=OH1v4 role=closed rule=R-H0c verdict=NOT_DONE_BEFORE by=closed_admin:c4 contract_md5=2d802d1f37887e7b62d08a8f7422e8b1 items=R-H0c
SIGN gate=OH1v4 role=closed rule=ROW verdict=FAIL by=closed_admin:c4 contract_md5=2d802d1f37887e7b62d08a8f7422e8b1 items=R-H0p,R-H9,R-H14,R-H5,R-H1,R-H3,R-H4,R-H11
R-H0c: NOT_DONE_BEFORE
ROW: FAIL

---
# Round 6: OH1 v4 rev 3 — closed admin c4 (closed_admin:c4), 2026-11-30
Contract md5 e53c8b434b85f1b70e5c54784a9581ef (checked). R-H0p is redone on the whole contract, and the round-5 findings are confirmed against the text by the admin itself.

RULINGS: L9/L19, L13/L20, L23 and L191 OBEYED. "Interim, conditional readings; nothing is adopted" (L25). End losses are fact-based and are not read against MEMORY_GAIN (L26).

## Round-5 findings — all fixed
- **R-H1:**
  - ν_t is now the innovation: "(the step's mean gradient reading) − (the transported prior ...), as oh1.py line 179 computes it" (L61).
  - ς̂² uses c_B = 1/32 with **f = 31** (L62).
  - The plug-ins are defined: v̂_pool is the sample variance of the unclipped ĝ_s, and ġ the least-squares slope over the trailing 2T steps (L66).
- **R-H3:** the inherited truncations are labelled (L94: G̃ diagonal, gne = 2; the basis as G's eigenbasis; CE loss order 2; direction order 1; η* as a batch estimate).
- **R-H4:** one convention: "series_flops, matrix products only, for every arm and for SOAP's row" (L197). The code's counter is labelled an upper bound and is not used (L201). L248 is rev-2 history.
- **Minor:**
  - L45 now states that the base's code audit FAILed and discloses the stand-ins (L50).
  - L73 is marked [first order].
  - T2 is a "debug observation" (L55).
  - The srcR citation is corrected (L122).

## R-H0p (whole contract) — PASS
- χ̂ is "an estimator; χ not measured" (L104, L233).
- Class (iii) needs "every step known inside R ... This run cannot establish it" (L130).
- Proposition 2 is "[checked, not proved]" (L103, L179).
- No ranking. No §8 claim as theory.

## Row
- **R-H0c: PASS (NOT_DONE_BEFORE).** **R-H9: N/A.** **R-H14, R-H5, R-H1, R-H3, R-H4, R-H11: PASS.**
- Non-blocking (R-H5, for the main agent): branch (b), L30, says "The next memory work is P4's horizon and P5's operator, already contracted". P4 is merged into P7 (item 3), and P5 is on hold (owner, 265735c). Point (b) at P7 instead.

QUOTE: /pscratch/sd/c/cainslie/hn_logs/held/active_admin/proposals/OH1_v4.md | **Interim, conditional readings; nothing is adopted**
SIGN gate=OH1v4 role=closed rule=R-H0c verdict=NOT_DONE_BEFORE by=closed_admin:c4 contract_md5=e53c8b434b85f1b70e5c54784a9581ef items=R-H0c
SIGN gate=OH1v4 role=closed rule=ROW verdict=PASS by=closed_admin:c4 contract_md5=e53c8b434b85f1b70e5c54784a9581ef items=R-H0p,R-H9,R-H14,R-H5,R-H1,R-H3,R-H4,R-H11
R-H0c: NOT_DONE_BEFORE
ROW: PASS

Rev 3.1 diff-confirm (md5 8a2fa97a622da0dda1487d7a9c71fba9, checked; closed_admin:c4, 2026-11-30). Branch (b), L30, now points to "P7's horizon and lagged operator (P4 merged into P7; P5 on hold, owner 2026-11-30)". The non-blocking note is fixed; the row PASS stands.
QUOTE: /pscratch/sd/c/cainslie/hn_logs/held/active_admin/proposals/OH1_v4.md | The next memory work is P7's horizon and lagged operator
SIGN gate=OH1v4 role=closed rule=R-H0c verdict=NOT_DONE_BEFORE by=closed_admin:c4 contract_md5=8a2fa97a622da0dda1487d7a9c71fba9 items=R-H0c
SIGN gate=OH1v4 role=closed rule=ROW verdict=PASS by=closed_admin:c4 contract_md5=8a2fa97a622da0dda1487d7a9c71fba9 items=R-H0p,R-H9,R-H14,R-H5,R-H1,R-H3,R-H4,R-H11
R-H0c: NOT_DONE_BEFORE
ROW: PASS

Binding lines (gate v5, NOTE_FORMAT.md; G1 INSTALL.md §3), closed_admin:c4, 2026-11-30. The contract is the committed inbox copy, md5 8a2fa97a622da0dda1487d7a9c71fba9; the verdicts are unchanged from my last round above.
DECISION: which memory task opens next, and with what the derived gain is carried into it.
QUOTE: bs_optimizer/active/ON_HOLD_2026-11-28.md | **What would settle it:** a corrected version, built on published SOAP, judged first by charter stage 3
R-H0c: NOT_DONE_BEFORE
SIGN gate=OH1v4 role=closed rule=R-H0c verdict=NOT_DONE_BEFORE by=closed_admin:c4 contract_md5=8a2fa97a622da0dda1487d7a9c71fba9 items=R-H0c
ROW: PASS
SIGN gate=OH1v4 role=closed rule=ROW verdict=PASS by=closed_admin:c4 contract_md5=8a2fa97a622da0dda1487d7a9c71fba9 items=R-H0p,R-H9,R-H14,R-H5,R-H1,R-H3,R-H4,R-H11
