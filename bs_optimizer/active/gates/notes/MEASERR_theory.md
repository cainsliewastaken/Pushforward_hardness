# MEASERR — theory admin note (theory_admin:tm4, fork), 2026-11-30
Round 1 (first full round), rev 1. Brief from ACTIVE am3 (socket 1205759), verified against ROSTER.json (theory signer theory_admin:tm4). Checklist applied: $SCRATCH/hn_logs/held/masters/theory4/FORK_CHECKLIST.md (1 open-miss check; 2 first-order breakdown; 3 re-derive tm4-sourced text — stage (c) and (b) restate tm4's own D3/D1/D6 fixes and are re-derived here, not accepted).
RULES_AT: 1708912 HEAD: 266f3f5 FRAME_DIFF: read (CHARTER appendix additions and SWARM_SETUP §0c "workers are forks of the active master; theory read by two masters only"; none changes the theory row's items or BEST_STEP)
CONTRACT: bs_optimizer/active/inbox/2026-11-30_1729_active-admin_MEASERR-one-step-error-rev1.md md5 cd731796e4b6f33b582592e357951130
DECISION: the error and decision rule that D1, D3 and D6 (and every later one-step measurement contract) cite instead of their own, which ends the per-contract rule rounds.
QUOTE: bs_optimizer/theory/ESTIMATORS.md | It is not the best step's excess. R is dropped and the order is 1.

## RULINGS (BEST_STEP.md, verbatim)
- L19: - Definition: "its the best step within the radius of convergence." The region can be open: "we can just take the limit or the supremum. gradient descent is also only valid on the same open set". The only cap is the edge of the region of convergence: "there should be no ball or anything similar". The output weights are free. — obeyed: (c)'s clip treats a band point at the cap as the capped step and labels it cap-set, "may have left R" (CHARTER L390); no ball/fraction is introduced as an input.
- L21: - No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result. — obeyed: E12 is about measurement error, not a partial sum presented as a result.
- L23: - Batch: the step is computed from the batch; the full dataset is used only by the theory, to judge a step once it is fixed. The full kernel and the uncertainty on each true kernel mode are taken as known ("left as an infinite series on the moments"). No distributional form (no Gaussian) is assumed. No per-mode trust levels. The metric is the expected loss on all the data. — obeyed by (e) ("A normal-quantile reading of 2 SE is a labelled convention, never a theory result"); keep it so.
- L190: - A rate of convergence in $\beta$ (Theorem 5) or in $m$ (Theorem 13); a closed form with finitely many terms of $\bar E$ for a general law. — touched by (c)/(e): no rate is claimed; the 2-SE rule is a convention, not a coverage theorem. Obeyed.
- L191: - Anything about more than one step or about the final loss. — obeyed: L16 "every statement is about one step at a fixed state".

## R-H0p (whole contract)
Each stage restated in BEST_STEP terms, and whether the theory allows it:
- (a) contrast Z_i = N_i − c·Dn_i over F's sequences for "N/Dn vs c"; V = X − c·Y for a ratio of readings. A statement about the sampling error of a one-step decrease on a scoring set F (stand-in for full data, Thm 10.4's setting). Allowed. The sign equivalence "mean Z > 0 ⟺ N/Dn > c" holds only for R defined as a ratio of MEANS over F and only when mean Dn > 0 — (a) does not say either (W1; the sign part is S3 below).
- (b) crossed batch × F: allowed (a variance identity). Re-derived (tm4's D6 S8 source, D6_theory.md L469–513): with z_is = μ + a_i + b_s + e_is (batch i of B, sequence s of |F|, batches drawn independently of F), Var(z̄) = σ_a²/B + σ_b²/|F| + σ_e²/(B|F|); E[Var_i(batch means)] = σ_a² + σ_e²/|F|, E[Var_s(sequence means)] = σ_b² + σ_e²/B. So Var(z̄) = E[Var_i]/B + E[Var_s]/|F| − σ_e²/(B|F|): the contract's formula is right, but "The first two terms bound it from above when the interaction is non-negative; state when that holds" is confused — σ_e² ≥ 0 always (a variance), so the two-term SE² is conservative in expectation always, by exactly σ_e²/(B|F|), with the unbiased correction MS_e/(B|F|). WORDING W2.
- (c) estimated step sizes — two premise errors (re-derived; both restate tm4 text from D3/D1 rounds and are wrong as now worded):
  - "first-order propagation is valid when r = SE_η/|η̂| ≤ 0.32 (from a ±10% η precision; r² ≤ 0.1)": misstates what 0.32 is. tm4's D3 rev 3.2 note (D3_theory.md L240–290, W8) and D1 rev 2.1 (D1_theory.md L112–163) derived 0.32 as the first-order validity limit of the RATIO ESTIMATOR η̂'s own SE, not of the propagation of η̂'s error through N; propagation fails where SE_η ≳ 2|N'/N''| (near the line optimum N' → 0), independent of r. Writing the two as one condition would put a false rule into ESTIMATORS — STRUCTURAL S1.
  - "the 'below' side also requires s_A outside the band, or Z(s_A) clearing it" with mark "[exact under the stated monotone/concave hypothesis]": under concavity the band MAX of Z is at F's own maximiser η_F* on the band, not at s_A (the optimum on the independent set A); Z(s_A) ≤ max_band Z, short by ≈ ½|N''|(η_F* − s_A)². So the s_A clause is not exact even under the hypothesis; it is under review in the running D3 rev 3.4 / D1 rev 2.3 tm4 rounds (parabola-vertex or η_F* evaluation). Marking it [exact] contradicts the theory — STRUCTURAL S2: below side [open] (or the vertex form, [exact for quadratic ΔL_F on the band; truncation otherwise]) until those rounds settle it.
  - "above" side: min over the band of a concave Z is at an endpoint — exact under concavity; under monotonicity also endpoints. OK.
  - Missing case (checklist 2): the cap kink. With η_c = min(η̂, ρ̂), a band that straddles ρ̂ makes N non-differentiable at the cap: t₂ (the central second difference) and the first-order form are invalid there (DERIV rev 1.2 S4, DERIV_theory.md L94, L113). (c) clips the band points but says nothing about t₂/propagation across the kink — STRUCTURAL S4(i).
- (d) order of tests: "|Dn| ≥ 2 SE": with Dn resolved NEGATIVE, mean Z > 0 means N/Dn < c — the side flips. Every cited contract requires Dn > 0 (D3 rev 3.1: "Dn ≥ 2 SE_Dn, ≥ 1e-4"). As written, E12 would decide the wrong side for a negative resolved denominator — STRUCTURAL S3 (one clause: "Dn > 0 and Dn ≥ 2 SE and ≥ the stated floor; a resolved negative Dn is reported as its own outcome").
- (e) 2 SE convention, dof, no family-wise claim: allowed, labelled (L23). OK.
- No option treats a theory object as a design choice; no bar; no §8 claim. The reference ΔL_F on F is correctly called a stand-in for the full-data loss.

## R-H0 — PASS (Decision, Needed?, Lookups present). Lookups incomplete — see R-H5-type check below (theory row: S4).
## R-H0a — PARTLY_ANSWERED
Already in theory/BEST_STEP: Thm 11 (exact moments of a batch reading, all orders, sampling without replacement), ESTIMATORS E1 (one-batch noise, |B|−1 dof, c_B; n→∞ label), E4 (ratios of sums [truncation: first order in 1/√T]), E11.4 (inexact-reference bias of a ratio). Not in theory/: contrasts on a scoring set, crossed designs, η-propagation limits, band rules, the indeterminate order. So E12 is a derivation of what Thm 11/E1 give for one-step contrasts.

## Lookups check (every failure case tm4 found today; cited lines spot-checked: D3 L115, L134, L233, L255; D1 L120, L133, L183, L186; D6 L388, L438 — all point at the right findings)
Present: D3 rev 3 S1; D1 rev 2 miss; D3 rev 3.1 C1; D3 rev 3.2 S2 / D1 rev 2.1; D1 rev 2.2 S3 (and D3 rev 3.3's gap); D1 rev 2.2 S4; D6 rev 4.4 S7; D6 rev 4.5 S8.
Missing (STRUCTURAL S4, because D6 and DERIV rely on them and E12 would otherwise not cover them):
- (i) the cap kink of min(η̂, ρ̂): DERIV rev 1.2 S4 (DERIV_theory.md L94, L113) — and D3/D1's clip at the cap (W11 "t₂ n/a (clipped)").
- (ii) a min-over-units statistic: D6 rev 4.4 S6 → rev 4.5 (D6_theory.md L378, L437): the guard is "≥ 95% on every one of the 64 batches", a minimum over batches, which a 2-SE rule on a mean does not describe; E12 must say a min/max over units is decided as a count (exact, no SE) or is out of scope.
- (iii) D6 rev 4.6's conservatism size σ_e²/(B|F|) and the exact MS_e correction (D6_theory.md L469–513, W21): should be in (b) (W2 above).
- (iv) D3 rev 3.2 S2's second half (the omitted second-order BIAS ½N''SE_η² of known sign, not only variance): D3_theory.md L255 is cited for t₂ > t₁ only; (c) must state the bias (it changes the side test near the optimum).
- (v) the pending parabola-vertex / η_F* question (running D3 rev 3.4 and D1 rev 2.3 tm4 rounds).

## Prediction (theory admin, per stage; the derivation is by a tm4 deriving fork, audited by a separate tm4 fork)
- (a) contrast mean and variance [exact] given F independent of everything selected on it and R a ratio of means; side test 2 SE [convention]: 90%.
- (b) crossed identity [exact as a moment identity, no law, no additivity beyond the decomposition]; two-term SE² conservative by σ_e²/(B|F|), exact with the MS_e correction: 90%.
- (c) first-order propagation [truncation: second order in SE_η; valid where SE_η ≪ 2|N'/N''|]: 85%. Above side [exact under concavity or monotonicity on the band]: 80%. Below side ends with a vertex/η_F* evaluation [exact for quadratic ΔL_F on the band; truncation otherwise] (60%) or stays [open] (40%). Cap kink: band straddling the cap → indeterminate unless both sides are scored on the real loss (75%).
- (d) [definition] with Dn > 0: 95%. (e) [convention, labelled], dof factor stated (e.g. 3 dof → SE uncertain by ~×1.7 at the 90% level as a labelled convention, not a theory result): 90%.
- Overall: E12 merged with at least one part [open] (below side or non-concave bands): 70%.

## Row
- R-H0p: FAIL — S1 (0.32 misstated as the propagation limit), S2 (s_A clause marked exact), S3 (|Dn| sign), all STRUCTURAL; S4 missing failure cases.
- R-H0: PASS (blocks present). R-H0a: PARTLY_ANSWERED (above).
- R-H00: PASS — one rule replacing per-contract rules is a decision with value (3–6 rounds per contract today); precision "correct, hypotheses stated, marks right" is what citing contracts need; effort medium, proportionate.
- R-H1: FAIL — S2 names Z(s_A) as the band maximum (an object that is not the band max); S3 the sign.
- R-H1b: N/A (no code; the CPU check of (b) is a script to be traced when written).
- R-H2: PASS — the cap is labelled the capped step, "may have left R" (E10); no R estimate used as R.
- R-H2a: FAIL — S1 and S4(i): stated error forms used outside their range (checklist 2: near N' = 0; at the cap kink).
- R-H3: FAIL as written — the first-order truncation's parameter is given as r instead of SE_η·|N''/N'| (S1); otherwise truncations are labelled.
- R-H6: PASS — 0.32 is derived from the ±10% η precision (for η̂'s own SE); 2 SE disclosed as a convention.
- R-H7: PASS with S2 — the only open result the statement would rest on is the vertex question in the running D3 rev 3.4 / D1 rev 2.3 rounds; S2's fix ([open] until settled) is the hold. No dependence on MSEgap or other open misses.
- R-H8: PASS — prediction above (numbers, marks).
- R-H11: N/A (no run; the CPU check is labelled a check, not a fact).
- R-H14: PASS — new item, no move.
- WORDING: W1 (a): "R is the ratio of means over F; the contrast decides it only when mean Dn > 0" (with S3). W2 (b): replace "bound it from above when the interaction is non-negative; state when that holds" by "the two-term SE² is conservative in expectation by exactly σ_e²/(B|F|) (always ≥ 0); unbiased with the MS_e/(B|F|) correction". W3: F's sequences as iid draws from the data distribution [truncation: n → ∞, as E1's c_B label]. W4: Stop condition's "each cites E12 in a WORDING revision" — a citing contract whose rule is not equivalent gets a STRUCTURAL round (L20 says so; keep L8 consistent).
Required (STRUCTURAL): S1 separate the two limits — "η̂'s own SE is first-order valid for r ≤ 0.32 (from ±10% η precision); propagation through N is first-order valid only where SE_η ≪ 2|N'/N''|; otherwise the band rule"; S2 below side [open] pending the vertex question (or the vertex/η_F* form with its mark); S3 "Dn > 0 and ≥ 2 SE and ≥ floor"; S4 add the missing cases (i)–(v) to Lookups and to (b)/(c) (cap kink → indeterminate across the kink; min-over-units statistics decided as counts or out of scope; second-order bias of known sign).

R-H0a: PARTLY_ANSWERED
SIGN gate=MEASERR role=theory rule=R-H0a verdict=PARTLY_ANSWERED by=theory_admin:tm4 contract_md5=cd731796e4b6f33b582592e357951130 items=R-H0a
ROW: FAIL
SIGN gate=MEASERR role=theory rule=ROW verdict=FAIL by=theory_admin:tm4 contract_md5=cd731796e4b6f33b582592e357951130 items=R-H0p,R-H0,R-H00,R-H1,R-H1b,R-H2,R-H2a,R-H3,R-H6,R-H7,R-H8,R-H11,R-H14

# MEASERR rev 1.1 — theory row, delta round (theory_admin:tm5, fork of the calibrated master, 2026-11-30)
RULES_AT: cb34432 HEAD: 0d34565 FRAME_DIFF: none
Contract: active/inbox/2026-11-30_1733_active-admin_MEASERR-one-step-error-rev1.1.md md5 2231d8437be93ac665a0ded0e7f75eba (committed f44c6ca); extract md5 d4465e774578af573d9658a45e1bff04.

## RULINGS (BEST_STEP.md, verbatim)
- L21: - No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result. — obeyed: E12 is about measurement error at a fixed state; no step input, no partial sum as a result; r_max is a validity limit for an estimator's SE, not a step fraction.
- L23: - Batch: the step is computed from the batch; the full dataset is used only by the theory, to judge a step once it is fixed. The full kernel and the uncertainty on each true kernel mode are taken as known ("left as an infinite series on the moments"). No distributional form (no Gaussian) is assumed. No per-mode trust levels. The metric is the expected loss on all the data. — obeyed: (a)–(b) are moment identities with no law; (e) and the dof factors are labelled conventions under a normal-units reading, never theory; ΔL_F is named a stand-in for the full-data loss.
- L190: - A rate of convergence in $\beta$ (Theorem 5) or in $m$ (Theorem 13); a closed form with finitely many terms of $\bar E$ for a general law. — not touched (no rate claimed).
- L191: - Anything about more than one step or about the final loss. — obeyed: "Scope: one step at a fixed state" (contract L22); end-loss SEs excluded.

## R-H0p (whole revision, first)
- (a) paired contrasts on F: a statement about the sampling error of a one-step decrease on a scoring set, a stand-in (Thm 10.4's setting). Allowed. Re-derived: Z̄ = D̄n(R − c), so the sign test decides R vs c exactly when D̄n > 0 (contract L11 states it); per-unit contrast variance includes −2k Cov, so √(SE₁²+k²SE₂²) is wrong on shared units. [exact]
- (b) crossed design: allowed. Re-derived and strengthened (C1): the four-term form is the Hoeffding decomposition of any z_is with iid, independent batch and sequence draws, so "model" is not an assumption; E[two-term SE²] = Var(z̄) + σ_e²/(B|F|); MS_e unbiased. Checked on finite populations with a dominant interaction (e12_check_b2 output: 1.5821e-1 vs 1.5811e-1; corrected 1.4342e-1 vs Var 1.4354e-1 MC).
- (c) band rule: allowed; no theory object is a design option; points at the cap are cap-set, "may have left R" (E10). Re-derived: above side exact for concave or monotone Z (min at an endpoint; NOT for convex with interior min — contract says concave/monotone, correct). Below side: secant extension under concavity gives Z ≤ max(Z(b), T_R, T_L); endpoints cover monotone and also convex (C3 strengthening). Clipped spacing: weights h_R/h_L and h_L/h_R (written out in E12 (c)3; contract L16 named but did not write them). 0 violations in 20000 random concave/convex/monotone on clipped bands; tm4 verifier 0/200000 concave, s_A clause fails 99227/200000 (correctly dropped).
- (d) order of tests with D̄n > 0: definition; allowed. Floor default "~1e-4" checked against knowledge/soap/FACTS.md KG1 ("differences below about 1e-4 nats"): matches.
- (e) convention: allowed as labelled. Its number "3 dof: about ×1.7 at the 90% level" is NOT reproduced (C4): t₀.₉₅,₃/z₀.₉₅ = 1.43, t₀.₉₇₅,₃/z₀.₉₇₅ = 1.62; ×1.78 is the ν = 2 value. Corrected in E12; a convention number, decides nothing in this contract → WORDING.
- No option treats a theory object as a design choice; no bar; no §8 claim; no distributional form claimed as theory. R-H0p PASS.

## Checklist (FORK_CHECKLIST)
1. R-H7: E12 reads no run quantity; no open miss bears (MSEgap misses are launch/stop failures; the D1/D3/D6 rounds' open findings are what E12 replaces, not inputs). PASS.
2. First-order breakdowns: (c)1(i) r ≤ √p [second order in r]; (c)1(ii) propagation breaks at N' = 0 — exactly at the O4/O5 line optimum, where scales are read; the contract already forbids propagated SE for decisions and applies the band always (L13–14). (c)3 clipped weights break down as h_R → 0 (indeterminate, stated). (c)5 second-order bias: printed only. Each breakdown point is stated and no decision is read there. PASS.
3. tm4-sourced text re-derived, not accepted: (b) identity, r_max = √p (theory side of active S1/R-H6: the fixed 0.32 is the p = 0.1 case of a second-order-in-r validity limit, so a per-contract r_max is the correct form), the tent bound, the kink rule — all re-derived above.

## Delta check of tm4's rev-1 findings against the 1 → 1.1 diff
- S1 (0.32 misstated as the propagation limit): FIXED — rev 1.1 L14 separates "η̂'s own first-order SE valid for r ≤ r_max" from "propagation fails where SE_η ≳ 2|N'/N''|".
- S2 (s_A clause marked exact): FIXED — s_A dropped; five-point below rule, exact under concavity (re-derived; verifier cited L19). The vertex question (S4 v) is moot under the five-point form.
- S3 (|Dn| sign): FIXED — "mean Dn > 0, ≥ 2 SE, and ≥ a floor" (L20) and L11.
- S4 (Lookups): FIXED — cap kink (L41), min-over-units (L40, (d)), MS_e (L40, (b)), second-order bias (L39, (c)), D3 rev 3.4 / D1 three-point gap (L38).

## Corrections applied in the merge (theory admin's own text in E12; listed for the proposer)
- C2 STRUCTURAL-in-effect for citing contracts, not for this contract: each of the five band quantities is its own per-unit contrast with its own SE (the contract's "all clear −2 SE" left open whether Z(b)'s SE is reused; (a) item 3 already implies the per-unit SE, so E12 states it). Recorded for the equivalence checks of D1, D3, D4, D6.
- C1, C3: strengthenings (no additive model needed; convex also covered; spacing weights written). C4: the dof factor (WORDING).
- WORDING for the contract (non-blocking, next revision or RUN-line note): W1 L16 write the spacing weights or cite E12 (c)3; W2 L21 replace "×1.7 at 90%" by E12 (e)'s values; W3 L12 "model z_is = …" → "decomposition (no model)"; W4 L45 the D6-smoke CPU check of (b) was not run: the identity is exact and checked on constructed populations, so the bench data check is not needed for the merge.

## Merge
Merged as theory/ESTIMATORS.md E12 (file md5 after merge a57fbb1003437e4a9b8fe24945e1ea97); index line in theory/README.md; verifier moved to theory/inbox/merged/2026-11-30_1733_MEASERR_tent_check.py. Checks: $SCRATCH/hn_logs/held/masters/theory5/MEASERR_check/ (e12_check.py c188bdf6…, e12_check_b2.py 41535e5c…, tent_check_copy.py b5e6e706…; outputs e0e40de0…, e62afc29…, 2d95e8be…).

## Prediction scoring (tm4's predictions, contract L48) — derivation results, not runs
(a) exact: held. (b) exact identity, conservative by σ_e²/(B|F|), exact with MS_e: held. (c) first-order validity limit: held; above side exact under concave/monotone: held; below side five-point exact for concave: held (and convex/monotone); cap kink indeterminate unless scored: held. (d) definition with Dn > 0: held. (e) labelled convention with dof factor: held, factor value corrected (C4). "E12 merged with at least one part [open]": held (non-concave/convex/monotone band shapes are [open]).

## Row
- R-H0: PASS (Decision L6–8, Needed? L29–33, Lookups L35–42).
- R-H00: PASS — next decision (the one error/decision rule cited by D1, D3, D4, D6) changes with the result; precision "correct, hypotheses and marks" is what the citing contracts need; expected effort stated "medium (5 stages plus a CPU check)" with reason (L7) — present and proportionate.
- R-H1: PASS — each object (contrast mean, two-term SE², band extrema) is what the text says, after C2.
- R-H1b: N/A (no bench code; the shared bench module of L26 gets its R-H1b trace when written).
- R-H2: PASS — cap points labelled cap-set / may have left R; no R estimate used as R.
- R-H2a: PASS — simplest exact forms (per-unit SE, MS_e) where they suffice; no complex method.
- R-H3: PASS — truncations stated with parameters (r, second order; n → ∞).
- R-H6: PASS — r_max derived from the contract's η precision (second order in r); 2 SE and the floor disclosed as convention / parameter.
- R-H7: PASS (checklist 1). R-H8: PASS (predictions numeric, scored above). R-H11: N/A (no run). R-H14: PASS (new item; revision with new content).
DECISION: the error and decision rule that D1, D3, D4 and D6 (and every later one-step measurement contract) cite as ESTIMATORS E12 instead of their own.
QUOTE: bs_optimizer/active/inbox/2026-11-30_1733_active-admin_MEASERR-one-step-error-rev1.1.md | **Below:** count "below" only if Z(a), Z(b), Z(c), 2Z(b) − Z(a) and 2Z(b) − Z(c) all clear −2 SE.
R-H0a: PARTLY_ANSWERED
SIGN gate=MEASERR role=theory rule=R-H0a verdict=PARTLY_ANSWERED by=theory_admin:tm5 contract_md5=2231d8437be93ac665a0ded0e7f75eba items=R-H0a
ROW: PASS
SIGN gate=MEASERR role=theory rule=ROW verdict=PASS by=theory_admin:tm5 contract_md5=2231d8437be93ac665a0ded0e7f75eba items=R-H0p,R-H0,R-H00,R-H1,R-H1b,R-H2,R-H2a,R-H3,R-H6,R-H7,R-H8,R-H11,R-H14

FORMAT FIX (theory_admin:tm5, 2026-11-30; format only): the active note's current DECISION line, copied verbatim for the gate/lint (the theory text above names the same decision with E12 and D4 added).
DECISION: the error and decision rule that D1, D3, D6 (and every later one-step contract) cite instead of their own
