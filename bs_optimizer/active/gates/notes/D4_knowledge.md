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

## Rev 2.3 (dea75860…) — knowledge_admin:km3, 2026-11-30 (delta brief from active master am4, socket 913615, the active signer in ROSTER.json at aaa1c03)
Contract: bs_optimizer/active/inbox/2026-11-30_1832_active-admin_D4-5W-gain-on-SOAP-rev2.3.md, md5 dea75860b6362c883ac61a2b6e413ea2 (verified, commit 5c67f62). Diffed against rev 2.2 (2c432af8…, signed, the revision that ran).
RULES_AT: e804811 HEAD: 5c67f62 FRAME_DIFF: read
Frame diff since e804811: CHARTER +1 line (7d8eaea, closed admin moves work back into active; standing triggers). Does not touch this row.

RULINGS (from held/masters/RULINGS_current.md, verbatim; obeyed?):
- L9: "There is no ball, damping, radius, fraction or trust level, and no frozen kernel; nothing is truncated." Obeyed as to the theory: Φ₁ and the 0.37 stop are labelled "[truncation: order 1, Φ₁ normalised …]"; the "half of 20%" noise allowance is "a disclosed convention", not a theory object.
- L23: "No distributional form (no Gaussian) is assumed." Obeyed as labelled: the 0.53 = √(2/7) is stated as "exact for Gaussian group means, an upper value when the noise spreads over many weighted directions", a stated assumption of a design stop, not a theory result (for the theory admin).
- L189 / L191 (§8): obeyed; one-step, per tensor, end loss "§8 L191" not decided.

### R-H0p (whole rev 2.3): PASS
The 5W weighting is labelled "a design choice, not the theory's step (CHARTER L409)"; P̂_c is labelled "[stand-in: one realised draw minus an 8-group noise estimate, 7 dof]"; a stopped state is "indeterminate (never as either side)"; per-step causes only (no path-effect reading); E12 cited for every SE; no ranking. The miss is routed per-step (estimator noise), as CHARTER "per-step causes first" requires.

### Fact search (R-H0b), answered PARTLY_MEASURED
- (a) Every printed noise number matches its log line: `bso_D4/onestep_r22.log` (md5 c3c27760ad7801247afa82b7c2fd9261) L13: "|x| 0.1572 |m-| 0.07717 |x~| 0.1835 cos(m-, x) -0.1229; x half-split 0.3338 |x~| (stop > 0.1); G half-split 0.0548 (stop > 0.2)"; L15 "INVESTIGATE: k=150 x half-split error 0.3338 > 0.1 |x~|"; L16 "[78.1s] stopped (exit 2)" (the contract's "78 s (onestep_r22.log L16)" ✓). Same lines in node/d4_onestep_ce.log (eab4e951…) L42/L44. 0.3338 × 0.1835 = 0.0613 ✓. The wrapper recorded exit=6 (done.txt L178–179; runq.log L1063 rc=6) for the script's exit 2.
- n̂ at |D| = 128/256/512/1024 has no measured value yet (it is what the rerun prints); no fact or log holds D-set noise at other |D| (searched RUNS, knowledge/, held/D4/, bso_D4/; tm5's TEST line D4_theory.md L305 says the same).
- (b) The 8 × 128 save is specified: `<OUT>/x_groups_k<k>.pt` "with its md5", x = mean_j x_j "identical to rev 2.2's x"; 8 × 128 = 1024 = |D| ✓.
- (c) repro_r22 exists: `bso_D4/repro_r22/` (provenance.txt, results.json, states/), REPRO OK, RUNS row L476 (d4_repro_ce, exit 0, done.txt L173). Its results.json "manifest" gives the state md5s and md5sum agrees on all four: state_k150 fcae3116e772a67c7e8d130ba9830d76, k300 99d55941901e7af792616b4cadb29aaf, k500 366d11c86e94ecb6b1be96ed4a571e8b, k550 cc35f86585ccef124b320ce4389975a5. The contract cites them only as "read by path with their saved md5s" (W9).
- (d) Cost: "≈ 4.44e5 F ≈ 6.7e13 flops (rev 2.2's count …)": 4.44e5 × 1.51e8 = 6.70e13 ✓ (rev 2.2's count, checked by km2's round on rev 2.2); group means and tr(WĈ) by quadratic forms on the 8 group means add only O(8 × P) per tensor, consistent with "< 1%".
- (e) No fact answers the 5W question; the k=150 noise numbers are a RUNS-row observation (L478), scored missed by tm5 (D4_theory.md L299) and MISS-ROUTED to this revision (L304), not a fact.

### R-H0b+: FAIL (one STRUCTURAL item, K-D1)
- **K-D1 (STRUCTURAL; TEST item 1, Method item 1): the noise-scaling check cannot fail as written.** Method item 1 defines n̂(|D|) at |D| = 128, 256, 512, 1024 as "√ of the trace of Ĉ scaled to |D|". Ĉ is one estimate (from the 8 group means of 128), so n̂(|D|) = √(tr Ĉ · 1024/|D|) lies exactly on the 1/√|D| line at every size. The TEST's "check ∝ 1/√|D|; a deviation > 30% from the line at 1024 is printed NOISE SCALING OFF" then never fires, and the proposer's prediction "n̂ within 30% of the 1/√|D| line (75%)" is true by construction. That is tm5's WHY-OPEN test (D4_theory.md L305, "check ∝ 1/√|D|"), and it bears on E12's per-unit scaling, so a record that is true by construction would enter knowledge as a measured scaling. Fix: estimate the noise independently at each size from the spread of the group means of that size: |D| = 128 from 8 groups (7 dof), 256 from 4 pairs (3 dof), 512 from 2 halves (1 dof, rev 2.2's half-split), with each dof printed. State that |D| = 1024 has no within-D replicate, so the check at 1024 is an extrapolation (or drop the "at 1024" criterion and test the 128 → 512 slope). Then n̂ can deviate from the line.
- Rest: the k=150 inputs (‖x̃‖, cos, half-split) are compared with their log values above; g*_I beside F5 / OH1 v4 (km2's earlier R-H0b+ item) is kept "unchanged from rev 2.2".

### Earlier D4 items (km2's rounds 1–2, rev 2.1–2.2 wording, km3 W7/W8): all carried or applied
CHANGES item 6 lists W7 (F20's 26 s labelled an estimate) and W8 (TF32 flag per draw beside the set md5s) as worker print items, and km2's items 2–6 as in rev 2.2. Nothing earlier is reopened by the diff.

### R-H2: PASS — no R quantity changed; ρ̂ non-finite stays an INVESTIGATE.
### R-H11: PASS — "1 seed, 4 states (3 in the rule), CE, single-problem, preliminary"; the k=150 numbers labelled "1 seed, 1 state, preliminary".
### R-H12: PASS with W9–W10 — new data saved with md5s; contract md5 pinned via YCONMD5; repro_r22 states pinned by its manifest.
### R-H14: PASS — D4 changes (new result at k=150, new revision); no move.
### R-S1: PASS. ### R-S2: PASS.
### Standing triggers: none new (the k=150 miss is routed to this revision; MSE waits for MSEgap; R5/R10 cited).

### WORDING (none blocking)
- W9: R-H0b says "d4_onestep_ce at k=150 (RUNS row; D4_theory.md L298)". The RUNS rows L476/L478 are auto rows with no numbers. Cite `bso_D4/onestep_r22.log` L13/L15 (c3c27760…) for the k=150 numbers, and list repro_r22's four state md5s from its results.json manifest (or say the code checks each state against that manifest before use).
- W10: note that the script's "exit 2" stop appears as exit=6 in done.txt/runq.log (the wrapper's code), so a reader of the RUN PLAN's "exit 2" stop marker finds it.

QUOTE: bs_optimizer/active/inbox/2026-11-30_1832_active-admin_D4-5W-gain-on-SOAP-rev2.3.md | x half-split noise 0.3338·‖x̃‖ (≈ 0.0613)
DECISION: whether D4 stage 2 is opened (a predictable estimator of g*_{G̃,c} for SOAP-basis memory, then a training run)
R-H0b: PARTLY_MEASURED
SIGN gate=D4 role=knowledge rule=R-H0b verdict=PARTLY_MEASURED by=knowledge_admin:km3 contract_md5=dea75860b6362c883ac61a2b6e413ea2 items=R-H0b
ROW: BLOCK
SIGN gate=D4 role=knowledge rule=ROW verdict=BLOCK by=knowledge_admin:km3 contract_md5=dea75860b6362c883ac61a2b6e413ea2 items=R-H0p,R-H0b+,R-H2,R-H11,R-H12,R-H14,R-S1,R-S2

## Rev 2.4 delta (knowledge_admin:km3 fork, 2026-11-30): contract 2026-11-30_1837_active-admin_D4-5W-gain-on-SOAP-rev2.4.md, md5 50d35c88a9129cbb3b28d9fc045ae718 (md5sum checked; brief from active_admin:am4, socket 913615)
RUNS_AT_NOTE: none
RULES_AT: e804811 HEAD: 2a2eddc FRAME_DIFF: read (CHARTER appendix +1 line, 7d8eaea: closed admin moves work back into active; does not touch this row)

### R-H0p (whole rev 2.4): PASS
- The 0.37 stop and its halving convention are gone; no noise-allowance constant remains. The contrast is z' corrected by each arm's expected noise cost ½a·SD(ĝ)², with known sign, and its jackknife variance enters SE_c. That is a derived correction, labelled "[truncation: order 1 in g, first order in SD]".
- Gains are "unclipped oracle values", stand-ins as rev 2.2 states. E12 (a)(b)(d) is cited for every read, with the KG1 floor 1e-4. The end loss stays §8 L191.
- Stage 2 is held for BESTGAIN (R-H7). The miss is routed per step (target), not as a path effect (owner rule 6c6bc7d). No ranking. A state dominated by noise reads indeterminate through SE_c and is never counted for either side.

### K-D1: CLOSED
- TEST: n̂ is now estimated "separately per size from the spread of means of that size: |D| = 128 from the 8 group means (7 dof), 256 from 4 pair-means (3 dof), 512 from 2 half-means (1 dof)", and "|D| = 1024 has no replicate inside D (not estimated)".
- Each size uses its own replicate spread, so the values no longer lie on the 1/√|D| line by construction, and NOISE SCALING OFF can fire.
- At 3 and 1 group-dof it can fire on noise, as the contract itself says ("a record only (at 3 or 1 dof it can fire on noise)"). It gates nothing: the decision reads z'_c/SE_c, not n̂. So its low power is a record-quality matter, not a block (W11).

### Knowledge lookup (verdict PARTLY_MEASURED, unchanged) and R-H12 on the cited numbers: all match
- k=150 numbers ("‖x‖ 0.1572, ‖m⁻‖ 0.07717, ‖x̃‖ 0.1835, x half-split 0.3338·‖x̃‖, G half-split 0.0548, cos(m⁻, x) −0.1229"): match bso_D4/onestep_r22.log (md5sum c3c27760ad7801247afa82b7c2fd9261) at the k=150 line ("[78.1s] k=150: … |x| 0.1572 |m-| 0.07717 |x~| 0.1835 cos(m-, x) -0.1229; x half-split 0.3338 |x~| … G half-split 0.0548"). The wall time of 78 s matches the same line's timestamp.
- repro_r22 manifest: "results.json md5 4b6c066e", and md5sum gives bso_D4/repro_r22/results.json 4b6c066e28b0db71ebe3a80eddea4504 ✓.
- Prediction "unweighted share ≈ 0.11 (= 0.3338²)": consistent with the code's definition. d4_onestep.py L701: half-split = ‖x₁ − x₂‖/2/‖x̃‖ over two 512-means, and E‖x₁ − x₂‖²/4 = tr Cov(1024-mean). So 0.3338² estimates tr Ĉ/‖x̃‖² at 1 dof ✓.
- Cost "≈ 4.44e5 F ≈ 6.7e13 flops": unchanged from rev 2.3 (checked there). The added jackknife recomputations are scalar traces of saved vectors, so "< 1%" is consistent.
- No fact measures the per-arm noise cost or the per-size noise; the new printed quantities are planned outputs.

### R-H0b+: PASS
The design quantities the run prints (z', SE, SD_jk(ĝ), SD_prop(ĝ)) are printed next to each other, and n̂ is printed with its dof. g*_I is printed beside F5's range and the OH1 v4 CE ppool readings, as in rev 2.2 L23.

### Stage 2 held for BESTGAIN: consistent
BESTGAIN rev 1.3 (ab1f5b52, our row PASS) decides "which gain target and estimator the memory design (D4, D6, DERIV S2) uses on SOAP's step" (its L9). It lists D4 as "not a dependency (cross-check only)" (its L60). D4 now reports conditional on it and holds only the opening of stage 2. There is no cycle: BESTGAIN does not wait on D4.

### Earlier items: W9 and W10 applied
- W9: "bso_D4/onestep_r22.log md5 c3c27760, L13/L15/L16" and "repro_r22 (results.json md5 4b6c066e …; the code checks each state against it before use)".
- W10: "the script's exit 2 appears as exit=6 in done.txt/runq.log". All earlier D4 items stay carried.

### R-H2: PASS. The cap and the r_lin record are unchanged from rev 2.2, and a non-finite ρ̂ stays INVESTIGATE.
### R-H11: PASS. "1 seed, 4 states (3 in the rule), CE, single-problem, preliminary; … outcome conditional on BESTGAIN for stage 2". The n̂ dofs are printed.
### R-H14: PASS. The new revision comes from the rev 2.3 findings; nothing moves.
### R-S1, R-S2: PASS.
### Standing triggers: none new.

### WORDING (none blocking)
- W11: n̂'s group dof (7/3/1) understate its precision when the noise spreads over many directions: tr Ĉ sums over them. Print an effective dof beside each n̂, e.g. 7·(tr Ĉ)²/tr(Ĉ²) from the 8 group means, so a reader of tm5's WHY-OPEN scaling test can tell whether a 30% deviation is resolved. Otherwise the TEST can leave the why open.
- W12: "Var_jk(cost_{A3} − cost_{A2}) from the same jackknife". cost_X is itself built from a leave-one-group-out SD, so its own jackknife variance needs a second level (delete-2, or the moment form 2/7 + κ_g/8 already printed). Say which is used, so the printed SE_c is traceable. The estimator itself is for the theory row.
- W13: say which of cost_X's inputs are saved (only x_groups_k<k>.pt is). Otherwise state that z'_c can be recomputed only by rerunning on GPU, not from the saves.

QUOTE: bs_optimizer/active/inbox/2026-11-30_1837_active-admin_D4-5W-gain-on-SOAP-rev2.4.md | |D| = 1024 has no replicate inside D (not estimated)
DECISION: whether D4 supports opening stage 2 (a predictable estimator of g*_{G̃,c} for SOAP-basis memory, then a training run), or SOAP-basis memory keeps the pooled target (M-b) / fixed β (M-a) on CE
R-H0b: PARTLY_MEASURED
SIGN gate=D4 role=knowledge rule=R-H0b verdict=PARTLY_MEASURED by=knowledge_admin:km3 contract_md5=50d35c88a9129cbb3b28d9fc045ae718 items=R-H0b
ROW: PASS
SIGN gate=D4 role=knowledge rule=ROW verdict=PASS by=knowledge_admin:km3 contract_md5=50d35c88a9129cbb3b28d9fc045ae718 items=R-H0p,R-H0b+,R-H2,R-H11,R-H12,R-H14,R-S1,R-S2

## Rev 2.7 (16eac95a): knowledge row (dispatcher fork of the knowledge expert, job 20261213-204308_D4_audit_932b, HEAD 3db1f43 at issue)
Contract: bs_optimizer/active/inbox/2026-12-01_1430_active-admin-am4_D4-5W-gain-on-SOAP-rev2.7.md, contract_md5 16eac95a336563bb5079b39b963d66e2, the text committed in 796df37. HEAD now holds 678a98da (0d7947c adds a 'Run specs' section, 7 lines before 'Problem set'; L1–L39 are identical). This row covers 16eac95a only. Revs 2.5 and 2.6 reached this row by CARRIED lines; the whole text is read here against the records at HEAD. No signature line is written: the verdict goes in the job's record.

RULINGS: (BEST_STEP.md md5 3840590332a7191c9955fa8656912262, verbatim)
- L9: "**Definition.** The best step is the lowest-loss step inside the region of convergence $R$ of the expansion of the network in its weights about the current weights (§3). The only cap is the edge of $R$. There is no ball, damping, radius, fraction or trust level, and no frozen kernel; nothing is truncated."
- L21: "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result."
- L23: "Batch: the step is computed from the batch; the full dataset is used only by the theory, to judge a step once it is fixed. The full kernel and the uncertainty on each true kernel mode are taken as known ("left as an infinite series on the moments"). No distributional form (no Gaussian) is assumed. No per-mode trust levels. The metric is the expected loss on all the data."
- L189: "The per-mode form of the expected residual for cross-entropy."
- L191: "Anything about more than one step or about the final loss."
- Obeyed: order 1 is labelled a truncation and rho-hat an estimate (L9, L21); second moments and a jackknife only, one gain per tensor, the 5W weighting a labelled design choice (L23); no per-mode cross-entropy claim (L189); one step at replayed states, end loss not decided (L191).

## R-H0p on the whole text: PASS
A0 is a reference, not a bar. The 1e-4 floor is printed as a placeholder (KG1) and can only move a state to indeterminate. A non-PD M reads as a failed reading, not as evidence about the theory. No ranking.

## R-H0b (answer PARTLY_MEASURED)
INDEX.md and ASSETS.md read whole.
- Not measured: the one-step real-loss contrast A3 − A2 with noise-corrected targets and the coupled D_X at SOAP's operator. No d4_onestep_ce_r26 output exists.
- Reused, not remade: repro_r22's four states (DF20). results.json and the four state files give md5sums equal to the recorded ones.
- W14, planned match not cited: S5COMMON rev 1.4 (approved_to_run, not run; ASSETS planned row s5c_readout13_ce_s5) reads the real-loss decrease of D4-A1 and D4-A3 at the same CE states k = 150/300/500/550, on the same scoring set seed 31021, and reports A3 − A1. What differs: its D4 arms are rev 1.2's (uncorrected targets, 8 batches, not ranked, deciding nothing) and it has no A3 − A2 at noise-corrected gains. So D4 is not a repeat. The contract should name it and state this difference.
- W15, facts to cite by id: DF20 (states), DF21 (the k = 150 readings; L13's numbers match it), DF8 (the same trajectory states saved by S5COMMON). DF22 and DF23 measured a loss-weighted (5W-type) gain target on MSE, weight basis, OH1 v4 states, target values only (0.225 against ppool's 0.468 at k = 300): related, a stand-in, no real-loss arm. The contract's 'NOT_MEASURED for 5W' holds for D4's object only.
- W16: the stage-2 hold (L6, Lookups) waits for BESTGAIN's report and names an open miss. BESTGAIN's grids have reported (DF1, DF2) and the gain-target cause is contradicted and re-routed to the prior (DF29, DF32). Restate or drop the hold text; D4's own reading is unaffected.

## Other items
- R-H0b+ PASS: g*_I is printed beside F5's range and the OH1 v4 CE ppool readings (L17 keeps rev 2.2's print list); DF21's x noise at k = 150 is what the noise correction addresses, and a noise-dominated state reads indeterminate through SE_c.
- R-H2 PASS: P-hat_c, Sigma-hat, c* and r_lin are labelled stand-ins or estimates.
- R-H11 PASS: 1 seed, 4 states, CE, single-problem, preliminary.
- R-H12 PASS: k = 150 numbers match onestep_r22 as recorded in DF21; results.json 4b6c066e verified; check24.py md5 1fe08d74 verified; cost 4.8e5 F at 1.51e8 flops is 7.2e13 and equals rev 2.2's 4.44e5 F plus 7.5% (FL1).
- R-H14 PASS: same item, new content; no move. R-H15 N/A: no comparison between optimizers. R-S1, R-S2 PASS.
- Not covered by this verdict (md5 678a98da, for its delta audit): the run spec gives d4_onestep_ce_r26 35 min, while L33 allows ≈ 20–35 min on a shared GPU and names a 60-min timeout.
- Knowledge's own follow-up: the ASSETS planned row for onestep_r26 still names rev 2.6.

DECISION: whether D4 supports opening stage 2 (a predictable estimator of g*_{G̃,c} for SOAP-basis memory, then a training run), or SOAP-basis memory keeps the pooled target (M-b) / fixed β (M-a) on CE
QUOTE: bs_optimizer/active/inbox/2026-12-01_1430_active-admin-am4_D4-5W-gain-on-SOAP-rev2.7.md | Not measured: the jackknife correction of D_A3 − D_A2; the noise's scaling with |D| (TEST).
VERDICT: PASS (no must finding; W14–W16 wording)
R-H0b: PARTLY_MEASURED
ROW: PASS

## Rev 2.7 with run specs (678a98da): knowledge row (dispatcher fork of the knowledge expert, job 20261213-232335_D4_audit_5a52, HEAD afd90ff at issue)
Contract: bs_optimizer/active/inbox/2026-12-01_1430_active-admin-am4_D4-5W-gain-on-SOAP-rev2.7.md, contract_md5 678a98daf381c894bacf5b4fd480e9d6 (md5sum checked). Diff against 796df37 (16eac95a, the text of the row above): only the 7-line 'Run specs' section is added. The whole text was read again. No signature line is written: the verdict goes in the job's record.

RULINGS (BEST_STEP.md, verbatim; obeyed or not)
- L9: "**Definition.** The best step is the lowest-loss step inside the region of convergence $R$ of the expansion of the network in its weights about the current weights (§3). The only cap is the edge of $R$. There is no ball, damping, radius, fraction or trust level, and no frozen kernel; nothing is truncated."
- L21: "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result."
- L23: "Batch: the step is computed from the batch; the full dataset is used only by the theory, to judge a step once it is fixed. The full kernel and the uncertainty on each true kernel mode are taken as known ("left as an infinite series on the moments"). No distributional form (no Gaussian) is assumed. No per-mode trust levels. The metric is the expected loss on all the data."
- L189: "The per-mode form of the expected residual for cross-entropy."
- L191: "Anything about more than one step or about the final loss."
- Obeyed: order 1 is labelled a truncation and rho-hat an estimate (L9, L21); one gain per tensor from second moments and a jackknife, the 5W weighting a labelled design choice (L23); no per-mode cross-entropy claim (L189); one step at replayed states, end loss not decided (L191).

### First item, R-H0b: PARTLY_MEASURED (PASS as answered)
INDEX.md and ASSETS.md read whole (by the expert this fork holds).
- Not measured: the one-step real-loss contrast A3 − A2 at noise-corrected targets with the coupled D_X at SOAP's operator. No folder bso_D4/onestep_r26 exists.
- Reused: repro_r22's four states (DF20). results.json (4b6c066e) and the four state files give the recorded md5 sums. onestep_r22.log is c3c27760 (DF21).
- The added Run specs name the same states as input and a new output folder; they remake no saved product.
- W14: S5COMMON rev 1.4's planned readout (ASSETS planned row s5c_readout13_ce_s5) reads the D4-A1 and D4-A3 decreases at the same CE states and scoring seed; its arms are uncorrected and it has no A3 − A2 at corrected gains, so D4 is not a repeat. Name it and state the difference.
- W15: cite DF20 and DF21 by id; DF22 and DF23 are a related loss-weighted gain target on MSE (stand-in).

### Row
- R-H0p PASS: A0 is a reference, not a bar; the 1e-4 floor is printed as a placeholder and can only move a state to indeterminate; a non-PD M reads as a failed reading. The Run specs add no reading rule. Checked: "A state where M with P̂_c is not positive definite reads indeterminate and prints INVESTIGATE".
- R-H0b+ PASS: g*_I is printed beside F5's range and the OH1 v4 CE ppool readings (rev 2.2's print list, kept).
- R-H2 PASS: P̂_c, c* and r_lin are labelled stand-ins or estimates.
- R-H11 PASS: "Labels: 1 seed, 4 states (3 in the rule), CE, single-problem, preliminary".
- R-H12 PASS: cited hashes rechecked (above); check24.py is 1fe08d74.
- R-H14 PASS: same item, no move.
- R-H15 N/A: no comparison between optimizers.
- R-S1, R-S2 PASS.
- W16: the stage-2 hold still waits for BESTGAIN's report, which has come (DF1, DF2; cause re-routed in DF29, DF32). Restate or drop it.
- W17 (for the active and code rows): the run spec gives d4_onestep_ce_r26 35 min, while L33 expects ≈ 20–35 min on a shared GPU and names a 60-min timeout.
- Knowledge's own follow-up: the ASSETS planned row for onestep_r26 still names rev 2.6.

DECISION: whether D4 supports opening stage 2 (a predictable estimator of g*_{G̃,c} for SOAP-basis memory, then a training run), or SOAP-basis memory keeps the pooled target (M-b) / fixed β (M-a) on CE
QUOTE: bs_optimizer/active/inbox/2026-12-01_1430_active-admin-am4_D4-5W-gain-on-SOAP-rev2.7.md | Not measured: the jackknife correction of D_A3 − D_A2; the noise's scaling with |D| (TEST).
VERDICT: PASS (no must finding; W14–W17 wording)
R-H0b: PARTLY_MEASURED
ROW: PASS

## Rev 2.8 (c1c77993): knowledge row (dispatcher fork of the knowledge expert, job 20261214-003003_D4_audit_5fb3, HEAD 7554a52)
Contract: bs_optimizer/active/inbox/2026-12-01_1430_active-admin-am4_D4-5W-gain-on-SOAP-rev2.7.md (file name kept), contract_md5 c1c77993d0fbb6e14c9ea96851dbfaef (md5sum checked; commit af3db7d). Word diff against 678a98da (0d7947c, the text of the row above) read in full; the rest is the text that row covers. No signature line is written: the verdict goes in the job's record.

RULINGS (BEST_STEP.md, verbatim; obeyed or not)
- L9: "**Definition.** The best step is the lowest-loss step inside the region of convergence $R$ of the expansion of the network in its weights about the current weights (§3). The only cap is the edge of $R$. There is no ball, damping, radius, fraction or trust level, and no frozen kernel; nothing is truncated."
- L21: "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result."
- L23: "Batch: the step is computed from the batch; the full dataset is used only by the theory, to judge a step once it is fixed. The full kernel and the uncertainty on each true kernel mode are taken as known ("left as an infinite series on the moments"). No distributional form (no Gaussian) is assumed. No per-mode trust levels. The metric is the expected loss on all the data."
- L189: "The per-mode form of the expected residual for cross-entropy."
- L191: "Anything about more than one step or about the final loss."
- Obeyed: order 1 labelled a truncation (L9, L21); gains per tensor from second moments and a jackknife, the 5W weighting a labelled design choice (L23); no per-mode cross-entropy claim (L189); one step at replayed states, end loss not decided (L191). The added h term is from THEORY.md Theorem 4.13(1), labelled there "exact for Φ₁; truncation: order 1".

### First item, R-H0b: PARTLY_MEASURED (PASS as answered)
INDEX.md and ASSETS.md read whole (by the expert this fork holds).
- Not measured: the real-loss contrast A3 − A2 at noise-corrected gains with D_X linear term n + h; nor h or n per tensor at any state. No folder bso_D4/onestep_r26 exists.
- Reused: repro_r22's four states (DF20). results.json 4b6c066e and the four state md5s rechecked; onestep_r22.log c3c27760 (DF21).
- Rev 2.8 adds no run and no saved product: n_i, h_i and D_X with and without h are printed readings.
- W14 (kept): S5COMMON rev 1.4's planned readout (s5c_readout13_ce_s5; stopped once with no measurement) would read D4-A1 and D4-A3 at the same states and scoring seed, uncorrected and with no A3 − A2 at corrected gains. Not a repeat; name it and state the difference.
- W15 (kept): cite DF20 and DF21 by id; DF22 and DF23 are a related loss-weighted target on MSE (stand-in).

### Row
- R-H0p PASS: the change makes D_X the g-dependent part of the arm's Φ₁ decrease at the replayed state (Theorem 4.13(1); n_i, h_i as written match it). It adds no option or reading rule: gains, arms and thresholds are unchanged; A0 stays a reference. Checked: "h is zero only in expectation over the law of x̃, not at one replayed state". The leave-one-out choice for h (CHANGES rev 2.8 item 2) is theory's to judge.
- R-H0b+ PASS: the new fact-based prediction uses ‖m⁻‖/‖x̃‖ = 0.42 (0.07717/0.1835) and cos(m⁻, x) = −0.12, both from DF21 and labelled 1 seed, one state; g*_I is still printed beside F5 and the OH1 v4 CE ppool readings.
- R-H2 PASS: stand-ins and estimates stay labelled.
- R-H11 PASS: "Labels: 1 seed, 4 states (3 in the rule), CE, single-problem, preliminary".
- R-H12 PASS: cited hashes rechecked; check24.py is 1fe08d74.
- R-H14 PASS: same item, new content; no move.
- R-H15 N/A: no comparison between optimizers.
- R-S1, R-S2 PASS.
- W16 (kept): the stage-2 hold still waits for BESTGAIN's report, which has come (DF1, DF2, DF29, DF32).
- W17 (kept; active and code rows): run spec 35 min against L33's 20–35 min on a shared GPU and 60-min timeout.
- Knowledge's own follow-up: the ASSETS planned row for onestep_r26 still names rev 2.6 and does not list the n_i, h_i records.

DECISION: whether D4 supports opening stage 2 (a predictable estimator of g*_{G̃,c} for SOAP-basis memory, then a training run), or SOAP-basis memory keeps the pooled target (M-b) / fixed β (M-a) on CE
QUOTE: bs_optimizer/active/inbox/2026-12-01_1430_active-admin-am4_D4-5W-gain-on-SOAP-rev2.7.md | h is zero only in expectation over the law of x̃, not at one replayed state.
VERDICT: PASS (no must finding; W14–W17 wording)
R-H0b: PARTLY_MEASURED
ROW: PASS

NOT-A-RESULT: d4_smoke_cpu_r26 | CPU code smoke of the D4 onestep wrapper on a tiny model (contract rev 2.8 RUN PLAN 1; HEAD 20fdf34; exit 0, SMOKE OK); it checks code paths only, its numbers are not bench measurements, and it leaves no reusable product (D4_theory.md L552-L554 scores it check).
