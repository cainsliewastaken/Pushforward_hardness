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
