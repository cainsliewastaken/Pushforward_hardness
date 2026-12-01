# MEASERR — knowledge admin (knowledge_admin:km2, fork of the calibrated knowledge master), round 1

Brief: ACTIVE master am3 (socket 1205759, active signer in ROSTER.json), gate round 1 on MEASERR rev 1.
CONTRACT: bs_optimizer/active/inbox/2026-11-30_1729_active-admin_MEASERR-one-step-error-rev1.md md5 cd731796e4b6f33b582592e357951130 (verified with md5sum)
RULES_AT: 1a605cf HEAD: 9b6d531 FRAME_DIFF: read
Frame diff since 1a605cf: CHARTER +24 lines, SWARM_SETUP +14 lines (owner rules of 2026-11-30: one pass per directory, active admin runs the pipeline, structural vs wording, one login node / login GPUs, reading the theory, "derive, don't recombine", cheaper calibration). None changes the knowledge row's items for this contract.

## RULINGS (BEST_STEP, verbatim, with line numbers; obeyed or not)
- L19 (§1): "The only cap is the edge of the region of convergence: \"there should be no ball or anything similar\"." — Obeyed: (c) clips a band point beyond the cap "to the capped step (cap-set, may have left R; BEST_STEP L19, CHARTER L390)", never calls it inside R.
- L23 (§1): "No distributional form (no Gaussian) is assumed. No per-mode trust levels." — Obeyed: (e) "A normal-quantile reading of 2 SE is a labelled convention, never a theory result (BEST_STEP L23); an OWNER QUESTION only if a decision depends on calling it a probability."
- L191 (§8): "Anything about more than one step or about the final loss." — Obeyed: "No §8 claim (L191): every statement is about one step at a fixed state." (L16).

## R-H0p (whole contract): PASS
- (a) paired contrast Z = N − c·Dn on an independent scoring set, SE over the independently sampled unit, ratio delta-SE "a readout only": a statistical statement about the measurement of a stand-in (ΔL_F, BEST_STEP Thm 10.4 setting), labelled as such (L4, L42–43: "E12's statements are about the measurement, not about the theory's objects"). Allowed.
- (b) crossed decomposition: a variance identity about the design, not a BEST_STEP object. Note for the theory admin (not my row): the minus sign on the interaction term is right when Var_i(batch means) and Var_s(sequence means) are the empirical variances of the marginal means (each already contains σ²_int/|F| resp. σ²_int/B); it would be a plus with population components. The statement should define its terms.
- (c) η-propagation limit and band rule; cap handled per L19 and CHARTER L390. Allowed; the "≤ 0.32" threshold is a derived convention from a stated ±10% precision, labelled by its derivation.
- (d) "indeterminate" as a stated outcome: definition. Allowed.
- (e) 2 SE as a labelled convention, no family-wise claim: obeys L23 and the R-H0p scope rule.
- No self-consistency spread is used as an error bound; no reference optimizer is a bar; no end-loss claim.

## R-H0b (first): NOT_MEASURED — verdict right; its stated reason is incomplete (WORDING W1)
The contract says "R-H0b, knowledge: NOT_MEASURED as a fact. The rules exist only inside contracts and notes (Lookups)." No knowledge fact fixes the one-step contrast, crossed-design, η-propagation or indeterminate rules, so NOT_MEASURED stands. But knowledge/ already holds conventions the new rule meets:

| Contract rule | Existing convention / fact (source) | Status |
|---|---|---|
| (d) resolvability floor "≥ a stated floor" | KG1 (soap/FACTS.md, KG1): "Until then, differences below about 1e-4 nats in F10–F13 and F18–F20 are not read." Signs at the 1e-5 level differ between code paths (F13 +1.3e-5 vs F18 −2.97e-6). | fixed in part: KG1 is the floor for D/F-set one-step readings; E12 should cite it, not leave the floor unstated |
| (d) "indeterminate" outcome | KG1 / F13 / KG2: "SOAP's change of L_D at θ_150 (|Δ| ≤ 1.3e-5) has no reliable sign" | consistent (an existing case of "indeterminate") |
| (e) 2 SE convention | MF1 L102–103, MF3 L130 / L223, MF2 L283, F1c L47/L59, AF3/AF4: "beyond 2 paired SE" decides "resolved/unexplained"; MF3 L131: "a neighbour within 1 paired SE makes the result 'preliminary'". All are paired-by-seed SEs over 3 seeds (2 dof) of end losses. | outside E12's scope (multi-step end losses, not one-step at a fixed state); not a conflict, but E12 should say so |
| (e) "< ~10 units: SE uncertain by a stated factor" | OH1v5 rev 2.5 L13 / L87 / L95: block SE with 2 blocks (1 dof), "below 3 blocks the sum bound decides"; "2 SE ≈ 88% two-sided t level" at 4 dof | consistent; the "88%" wording is a probability reading of 2 SE, so under (e) it is a labelled convention (in a contract, not a fact) |
| (a) ratio readouts | F11 (297.7) and F12 (260.0×) "÷ SOAP" ratios with a small denominator (F13: "large partly because this denominator is small, so absolute decreases in nats are the headline numbers") | consistent: F13 already demotes the ratio to a readout |
| factor-2 tolerance on R estimates | owner "Factor 2 is fine" (CHARTER, P1); F21 "estimate-relative", [1/2, 2] | not an error rule of E12's kind (a tolerance on an estimate, not a contrast test); no conflict |
| self-consistency spreads | KG3 / charter §2: the 24→32 change "is a self-consistency spread, not an error bound against R" | untouched by E12; no conflict |

Conflicts: none found between E12's statements and an existing fact.

## R-H0b+: PASS (nothing to estimate against a measured value yet; checks of the rule on measured values)
- KG1's ~1e-4 floor vs one-step facts: F20 O at θ_150 = 0.001126 is above the floor but has no SE over F's sequences and is "undetermined in sign" from corner c's uncertainty; under E12 (a)+(d) it would be "indeterminate" until an SE exists. F18's SOAP decrease on D, 2.97e-6, is below the floor: indeterminate, as KG1 already says.
- F1c's paired SEs (e.g. +0.0063, se 0.0022, 3/3) are end-loss, 2 dof: (e)'s "SE uncertain by a stated factor" would apply if E12's scope were widened; it is not, as written.
- OH1v5's 1-dof block SE: (e) requires the factor to be stated; OH1v5 rev 2.5 already falls back to the sum bound below 3 blocks. Consistent.
- (b)'s numerical check is planned "on per-sequence losses from a logged smoke, if one exists (D6 or D3 smoke logs); else a synthetic table" (L40). I found no per-sequence loss table for D3/D6 in RUNS.md rows; the check's input must be named with its path and md5 when run (R-H12 below).

## Existing facts whose error labels would change under E12 (R-S1/R-S2, R-H11): a later knowledge re-label task, not done now
1. F18, F19, F20 (soap/FACTS.md): one-step decreases on F are given as point values with no SE over F's sequences; under E12 (a)/(d) each comparison read from them (e.g. F20's I and O, "memory share 0.954", F18's "SOAP's decrease ÷ lowest 0.0032") needs "no SE; not decided under E12" or an SE. F20 already marks O at θ_150 "undetermined in sign".
2. F8 (one draw per state, ratios to SOAP's decrease) and F11/F12 ratios (297.7, 260.0×): would carry "ratio readout only (E12 a)".
3. F13 vs F18 sign of SOAP's L_D change: already "no reliable sign" (KG2); E12 (d) names it "indeterminate" — wording only.
4. End-loss facts (F1c, AF3, AF4, MF1, MF2, MF3, F14, F16, F17) are outside E12's one-step scope; no change, provided E12 states its scope.
None of these is a contradiction; they become a knowledge housekeeping item once E12 is merged (re-label per fact, citing E12).

## Rest of the row
- R-H2: PASS. No estimate of R or a theory quantity is called the quantity; the cap is "cap-set, may have left R".
- R-H11: PASS. "Every number a contract reads with E12 keeps its own labels (seeds, states, stand-ins)" (L43). The task itself produces a theory statement, no measured fact.
- R-H12: PASS for the derivation; WORDING W2: the planned CPU check of (b) must name its input (log path and md5 of the per-sequence losses, or "synthetic", with the generating script's md5) and record its output.
- R-H14: PASS (new item; Lookups line refs checked: D3_theory.md L115, L233, L255; D1_theory.md L120, L183, L186; D6_theory.md L388, L438 all exist and say what the contract says).
- R-S1: PASS (no mode/curvature misuse).
- R-S2: WORDING W3: state E12's scope explicitly ("one step at a fixed state; not multi-seed end-loss comparisons, whose paired-by-seed 2-SE and 1-SE conventions are recorded in knowledge (F1c, MF3 L130–131)").

## Required fixes: none blocking. WORDING for the author
- W1: R-H0b's reason: cite KG1 (soap/FACTS.md) as the existing one-step reading floor that (d)'s "stated floor" should use for D/F-set readings, and the knowledge end-loss SE conventions (F1c, MF3 L130–131) as out of scope; "exist only inside contracts and notes" is not accurate.
- W2: name the (b) check's input and output with paths and md5s.
- W3: state E12's scope (one-step, fixed state; not end-loss paired-seed comparisons).

QUOTE: bs_optimizer/knowledge/soap/FACTS.md | Until then, differences below about 1e-4 nats in F10–F13 and F18–F20 are not read.
DECISION: the error and decision rule that D1, D3 and D6 (and every later one-step measurement contract) cite instead of their own, which ends the per-contract rule rounds
R-H0b: NOT_MEASURED
SIGN gate=MEASERR role=knowledge rule=R-H0b verdict=NOT_MEASURED by=knowledge_admin:km2 contract_md5=cd731796e4b6f33b582592e357951130 items=R-H0b
ROW: PASS
SIGN gate=MEASERR role=knowledge rule=ROW verdict=PASS by=knowledge_admin:km2 contract_md5=cd731796e4b6f33b582592e357951130 items=R-H0p,R-H0b+,R-H2,R-H11,R-H12,R-H14,R-S1,R-S2
