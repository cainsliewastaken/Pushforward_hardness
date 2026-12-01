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
