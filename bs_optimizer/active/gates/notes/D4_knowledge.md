# D4 rev 1: knowledge admin audit, round 1 (knowledge_admin:km2, 2026-11-30)
Contract: bs_optimizer/active/inbox/2026-11-30_1622_active-admin_D4-5W-gain-on-SOAP-rev1.md, md5 abf9c96228fba2e4319affd473ebde99 (verified). Brief: COORD term 2 (socket 1946880, sender checked). Fork of the calibrated knowledge master.

RULES_AT: 1a605cf HEAD: d17b696 FRAME_DIFF: read
Frame diff since 1a605cf: CHARTER +9 lines (appendix owner answers incl. L409: 5W weighting allowed "labelled as a design choice and not as the theory's step"; summaries via Edit), SWARM_SETUP +12 lines (process); nothing else changes this row.

RULINGS (BEST_STEP, verbatim, line numbers; obeyed or not):
- L9: "There is no ball, damping, radius, fraction or trust level, and no frozen kernel; nothing is truncated." Obeyed as to the theory: Φ₁ is labelled a truncation (order 1, R dropped, kernel at θ) and the step is not called the best step (contract L11).
- L21: "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." Obeyed in labelling (Φ₁ "[exact for Φ₁; truncation: order 1 ...]", L11).
- L23: "No distributional form (no Gaussian) is assumed. No per-mode trust levels." Obeyed: second moments only (5W), P̂ = x̃x̃ᵀ an oracle draw; the per-direction weighting is the owner-allowed design choice, labelled (L2, CHARTER L409).
- L189 (§8): "The per-mode form of the expected residual for cross-entropy." Obeyed: no per-kernel-mode CE claim; 5W is per tensor (MEMORY_GAIN §10 "not a per-mode statement for cross-entropy"). Wording item: "χ" in L2 is 5W §10.4(a)'s definitional χ_q, not Theorem 12's χ_k; say so.
- L191 (§8): "Anything about more than one step or about the final loss." Obeyed: one-step measurement; end loss marked as not decided (L11).

## R-H0p: FAIL (one STRUCTURAL item)
- Restated: arm I uses Theorem 5's pooled target g*_I = tr P/tr S (memory-error target, independent of step scale); arm 5W uses 5W §10.3(b)'s order-1 loss target g*_{G̃} = tr(ΠG̃⁺P)/tr(G̃⁺GG̃⁺S); both arms step d = −c·G̃⁺m_b "at SOAP's scheduled rate c (predictable, so §10.3(b) is exact for Φ₁)" (L19). The theory allows a predictable scale, but then the target is §10.3(c)'s: "With c, g* = tr(ΠG̃⁺P)/(c·tr(G̃⁺GG̃⁺S))" (MEMORY_GAIN L454). The contract's formula (L2) omits 1/c, and SOAP's step is lr × (bias-corrected) × preconditioned moment, with lr applied separately (soap.py L178–182: step_size = group["lr"] ...), so G̃⁺ as "SOAP's preconditioner" does not contain c. **This misstates the theory's target for the arm as run.** With the 1/c included, g*_{G̃} at SOAP's c (rate 0.025 under linear decay, smaller late) is larger than g*_I by roughly 1/c times the trace ratio, i.e. the 5W arm's gain then also carries the step-scale correction, so the comparison no longer "isolates the weighting" (L18) and the [0.5, 1.5] ratio prediction (L24) does not apply. STRUCTURAL. Fix: either (i) normalise the scale (compare targets at the order-1 scale, e.g. d = −η*G̃⁺m with η* by O4 on a predictable quantity, or report g*_{G̃}·c), and state which, or (ii) define G̃⁺ to include c explicitly and say what the arms then compare. For the theory admin as well (R-H1/R-H1b).
- Other options and readings: 5W labelled a design choice (L2) — allowed; R rough estimate labelled, "left R or unclassified" rule (L21) — allowed; reference optimizers not used; no end-loss theory claim. PASS on these.

## R-H0b: PARTLY_MEASURED (PASS as answered)
- 5W at SOAP's operator: not measured (searched knowledge/ FACTS, RUNS.md, active/inbox, MSEgap notes). Related, as the contract says: F5, OH1 v4 CE tie, F20, MSEgap. Checked: OH1 v4 CE paired arm1−arm2 −0.0229 / +0.0333 / +0.0026 (RUNS L370–379; R10 request) gives mean +0.0043, SE 0.0162: matches the contract's "+0.0043, SE 0.016, 3 seeds".
- WORDING (labels): F5 is at rate 0.02 (not D4's 0.025), the pooled weight-basis estimator, a stand-in, with no CE theory counterpart (F5 label), and its prior's bias correction is one step off (F5 code check; immaterial at k ≥ 105) — state these. F20: 1 seed, 2 states, preliminary, O at θ_150 undetermined in sign — state. Cite R5 (why the measured gain differs from 1−β₁) and R10 (the OH1 v4 CE paired gap changes sign across seeds), which D4 bears on. MSEgap's findings (MSE derived gain ≈ 0.71 early; paired gap +7.364/+6.693) bear only on the MSE leg, correctly deferred.
- R-H7: D4 is a one-step diagnostic with oracle quantities, not a new method run; the open MSE gap does not bear on the CE leg. Not triggered.

## R-H0b+: FAIL
- The proposer's ratio prediction g*_{G̃}/g*_I ∈ [0.5, 1.5] (L24) ignores the 1/c factor above; not comparable with any measured value as written.
- No planned comparison of the computed g*_I with the measured pooled gains on CE (F5 0.046–0.224 at rate 0.02, stand-in; OH1 v4 CE ppool readings in RUNS L370–379 logs). Fix: the CPU smoke and the run print g*_I per tensor beside those ranges, and flag a mismatch beyond the stated half-split error (WORDING-level change to the run plan, required).
- Cost against FL1 (F = 150994944 flops; forward+backward 3 F; SOAP 4.14 F/step): replay 550 × 4.14 = 2277 F ✓; x on F 64 × 3 = 192 F ✓; two scorings on A 2 × 32 = 64 F ✓. The projection "≈ 500 F" (L28) is low: a1s3_split.py's projection is CG on 1024 rows, 250 G products (a1s3_split.py L9, L207); one G product on 1024 rows is ≥ 32 batches × 3 F ≈ 96 F, so ≈ 2.4e4 F per state, not 500 (F20's logs show the wall time: 26 s per 250-iteration CG, bso_A1s3_r1/s150.log md5 06b5ed58…). Corrected total ≈ 2.3e3 + 3 × (192 + 2.4e4 + 6.0e3) ≈ 9.3e4 F ≈ 1.4e13 flops; wall still minutes (F20: ≈ 26 s per CG solve). WORDING (effort stays small; restate the flop count and say wall time is not a flop count, FL1).

## R-H2: PASS
- R by a rough estimate r_lin, labelled; no estimate called R. Wording: Σ "from the 64 readings (Thm 11)" (L18) is the within-batch estimate of 5W's Σ = Cov ξ on CE, per E1 / MEMORY_GAIN §1(b); Theorem 11 itself is a squared-error kernel-mode statement — call it the within-batch estimate (E1), a stand-in on CE.

## R-H11: PASS
- "1 seed, 3 states, CE, single-problem, preliminary" (L38); the stage-2 decision is an interim one.

## R-H12: PASS with required items
- New script md5 at commit; state md5s and the k = 500 held-out value cited (F20 provenance) ✓; k = 550 has no repro value (only replay identity) — state it. Sets F (seed 31002) and A (seed 31021): KG2 — a seed does not name a set unless the TF32 flag at the draw is fixed; state it (TF32 off, as F18–F20's path) and print the set md5. Batches 41000–41063: print an overlap check against F, A and the 256-sequence G set (A5's seed-6 overlap failure, F17).

## R-H14: PASS
- New item, child of DSCOUT; OH5 (on hold) and OH1 v5 (held) are not moved; what is different is stated (L13).

## R-S1: PASS (wording)
- "χ" in L2 → χ_q (5W §10.4(a), a definition), not Theorem 12's χ_k. No "curvature" for G.

## R-S2: FAIL (soft)
- "an upper limit on what any estimator of either target can buy" (L38): P̂ = x̃x̃ᵀ uses the realised error (more than an oracle P); it is not a proven bound on every estimator. Reword to "oracle-quantity comparison".

## Required fixes
1. STRUCTURAL (R-H0p, R-H0b+): put the step scale c into the 5W target per MEMORY_GAIN §10.3(c) or normalise the scale, and restate what the two arms compare and the ratio prediction.
2. WORDING (R-H0b+): print g*_I beside F5's and OH1 v4's measured pooled gains in the smoke and the run.
3. WORDING (cost, FL1): projection ≈ 2.4e4 F per state (250 G products on 1024 rows); total ≈ 9.3e4 F ≈ 1.4e13 flops.
4. WORDING (R-H0b labels): F5 rate 0.02, stand-in, no CE counterpart; F20 1 seed preliminary; cite R5, R10.
5. WORDING (R-H12): TF32 flag and md5 of sets F and A; overlap check of the 64 batches; k = 550 repro basis.
6. WORDING (R-H2, R-S1, R-S2): Σ as the within-batch estimate (E1); χ_q not χ_k; "upper limit" reworded.

QUOTE: bs_optimizer/knowledge/soap/FACTS.md | whose per-mode form is proved for squared error only (BEST_STEP §8, line 189), so on CE it has no theory counterpart
DECISION: whether D4 stage 2 is opened (a predictable estimator of
R-H0b: PARTLY_MEASURED
SIGN gate=D4 role=knowledge rule=R-H0b verdict=PARTLY_MEASURED by=knowledge_admin:km2 contract_md5=abf9c96228fba2e4319affd473ebde99 items=R-H0b
ROW: BLOCK
SIGN gate=D4 role=knowledge rule=ROW verdict=BLOCK by=knowledge_admin:km2 contract_md5=abf9c96228fba2e4319affd473ebde99 items=R-H0p,R-H0b+,R-H2,R-H11,R-H12,R-H14,R-S1,R-S2

## Round 2 (rev 2, 0057e81c…) — knowledge_admin:km2, 2026-11-30 (brief from active master am2, socket 13880, per owner rule 357046c)

Contract: bs_optimizer/active/inbox/2026-11-30_1639_active-admin_D4-5W-gain-on-SOAP-rev2.md, md5 0057e81cf2247db5c0a9e52ea8215b8a (verified), committed 56f1cbd. Diffed against rev 1 (abf9c962…).

RULINGS: (verbatim, BEST_STEP.md line numbers)
- L21: "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." — obeyed: Φ₁ and O4's c* are labelled truncations ("[exact for Φ₁; truncation: order 1, R dropped, kernel at θ, scalar per tensor]"; c* "[oracle; truncation: first order, §10.3(c)]"); no fraction or damping input.
- L23: "No distributional form (no Gaussian) is assumed. No per-mode trust levels." — obeyed: no distributional model; the 5W per-direction weighting is "a design choice, not the theory's step (CHARTER L409)", as the owner allowed.
- L189: "The per-mode form of the expected residual for cross-entropy." — obeyed: χ is not used; Σ̂ is "a stand-in on CE"; F5 labelled "a stand-in with no CE theory counterpart".
- L191: "Anything about more than one step or about the final loss." — obeyed: one-step only; "end loss §8 L191" cited as not decided.
RULES_AT: 1a605cf HEAD: 8893e2c FRAME_DIFF: read
(Frame diff: CHARTER +12, SWARM_SETUP +13 lines — L409 5W weighting allowed as a labelled design choice; L410–411 one pass per directory, active admin runs the pipeline; L412 login-node GPUs for small signed runs. None changes a verdict below; L412 is now cited by the contract.)

### R-H0p on the whole rev 2: PASS
- Targets: g*_{G̃,c} = tr(ΠG̃⁺P)/(c·tr(G̃⁺GG̃⁺S)) is MEMORY_GAIN §10.3(b)–(c) as merged ("With c, g* = tr(ΠG̃⁺P)/(c·tr(G̃⁺GG̃⁺S))"); "This is NOT tr(WP)/tr(WS)" is respected ("the target is §10.3(b)/(c)'s, not tr(WP)/tr(WS)"); §10.4(a) "holds for a diagonal W only and is not used here".
- Each arm: A0 SOAP's fixed 1 − β₁ (reference, not a bar); A1/A2 the pooled target g*_I (Thm 5) at c / c*; A3 the 5W target at c*. None is called the theory's step or Theorem 12's χ_k; the comparison is at oracle quantities and is labelled "expected but not proved to bound what an estimator … can buy".
- R: "a step not shown inside by it is 'left R or unclassified'; a non-finite loss stops the run and is classified (L387, L390)" — matches the owner's rulings; r_lin is a labelled estimate.

### Round-1 findings against the diff
1. STRUCTURAL (c in the target): FIXED. "the step scale c is in every target (§10.3(c)); c's values printed" (CHANGES 1). Re-derived: §10.3(b) with d̃ = −c·G̃⁺m gives E[Φ₁ excess] minimised at tr(ΠG̃⁺P)/(c·tr(G̃⁺GG̃⁺S)) — matches. The rule now reads A3 − A2 at the same oracle scale c* ("Weighting effect = A3 − A2 (the rule)"), so the step scale is common and the comparison isolates the weighting; scale (A2 − A1) and memory (A1 − A0) effects are reported separately. c values checked against soap.py L178–182 (step_size = lr·√(1−β₂ᵗ)/(1−β₁ᵗ); linear decay 0.025·(1 − k/600) = 0.01875, 0.0125, 0.00417, 0.00208, bias factors ≈ 1 at k ≥ 150): match "0.0188, 0.0125, 0.0042, 0.0021". The ratio prediction is restated against g*_{G̃,c*}.
2. WORDING (g*_I beside F5 / OH1 v4): FIXED — "g*_I beside F5's range and OH1 v4's CE ppool readings (flag a mismatch beyond the half-split error)".
3. WORDING (cost): FIXED and checked against FL1 (knowledge/soap/FACTS.md L546; 1 F = 150994944 flops). Per state: x on D 96 F + projection 2.4e4 F + 64 × (3 + 100 + 128 = 231 F) = 1.48e4 F ⇒ 3.89e4 F; four states 1.56e5 F; plus replay 550 × 4.14 = 2.28e3 F ⇒ 1.58e5 F ≈ 2.39e13 flops. Matches "total ≈ 1.6e5 F ≈ 2.4e13 flops". The fourth state adds ≈ 3.9e4 F (≈ 5.9e12 flops) and changes no prediction (k = 150 is outside the rule).
4. WORDING (labels F5, F20; R5, R10): FIXED — F5 "rate 0.02 not 0.025, a stand-in with no CE theory counterpart, 1 seed, preliminary"; F20 "1 seed, 2 states, preliminary"; OH1 v4 CE tie "+0.0043, SE 0.016, 3 seeds; sign changes across seeds, R10" (R10's per-seed −0.0229 / +0.0333 / +0.0026, mean +0.0043 ✓); R5 cited.
5. WORDING (TF32, set md5s, overlap, k = 550): FIXED in substance — "Set md5s printed"; "overlap with D, A and the batches checked and printed"; "k = 300, 550: replay identity only (no pinned value), stated". The md5 of each drawn set names it whatever the TF32 path (KG2), so this meets the R-H12 need.
6. WORDING (Σ, χ, "upper limit"): FIXED — "Σ̂ … the E1-type within-state estimate of Cov ξ, a stand-in on CE"; "χ not used"; "upper limit" replaced by "expected but not proved to bound".

### R-H0b: PARTLY_MEASURED (unchanged)
- The 5W target at SOAP's G̃ has not been measured anywhere (knowledge/, RUNS.md, active/inbox observations, OH1 v4 / MSEgap logs searched in round 1; nothing new since). Related facts are cited with their labels (above). The OH1 v4 CE ppool readings exist as RUNS rows (L370–379), not facts, and the contract uses them only as a printed side-by-side.

### R-H0b+: PASS
- The design's estimators are oracle quantities, printed beside the measured pooled gains (F5, OH1 v4 CE readings) with a mismatch flag; the projection now has range and normal-equation residuals with INVESTIGATE markers (normal-equation residual > 0.1, ‖(I − Π)x‖/‖x‖ > 0.05), which addresses P7 item 2's unconverged-CG failure (RUNS L447: 11 of 15 solves at the 2000 cap) on this side.

### R-H2: PASS — r_lin, c*, Φ₁, Σ̂, G on D, x on D are each labelled estimate / truncation / stand-in.
### R-H11: PASS — "1 seed, 4 states (3 in the rule), CE, single-problem, preliminary"; the decision is interim (stage 2 opened or not).
### R-H12: PASS — new bench/d4_onestep.py "md5 at commit"; output dir $SCRATCH/hn_logs/bso_D4/; set md5s printed; θ_150 / θ_500 md5s and the k = 500 held-out value pinned; REPRO OK on the login GPU per L412.
### R-H14: PASS — new item; OH5, OH1 v5 not moved; arm A0 named as OH5's settlement step 1 "and does not settle OH5".
### R-S1: PASS — "Gauss–Newton G" for CE (not "curvature"); weight-basis gains; χ not used.
### R-S2: PASS.

### New findings (WORDING only, none blocking)
- W7: "F20: ≈ 26 s per 250-product solve on 1024 rows" — not in fact F20 or a RUNS row; give the log path or label it an estimate (wall time only, no decision rests on it).
- W8: "TF32 as F20's path" — F20's θ_500 replay (a1late_state.py) and its set draws (a1s3_split.py) ran on different TF32 settings (KG2); state the flag per draw (replay; sets D, A, batches) in the printed provenance, beside the set md5s.

QUOTE: bs_optimizer/knowledge/soap/FACTS.md | whose per-mode form is proved for squared error only (BEST_STEP §8, line 189), so on CE it has no theory counterpart
DECISION: whether D4 stage 2 is opened (a predictable estimator of g*_{G̃,c} for SOAP-basis memory, then a training run)
R-H0b: PARTLY_MEASURED
SIGN gate=D4 role=knowledge rule=R-H0b verdict=PARTLY_MEASURED by=knowledge_admin:km2 contract_md5=0057e81cf2247db5c0a9e52ea8215b8a items=R-H0b
ROW: PASS
SIGN gate=D4 role=knowledge rule=ROW verdict=PASS by=knowledge_admin:km2 contract_md5=0057e81cf2247db5c0a9e52ea8215b8a items=R-H0p,R-H0b+,R-H2,R-H11,R-H12,R-H14,R-S1,R-S2
