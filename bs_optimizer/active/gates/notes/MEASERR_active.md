# MEASERR — active admin note (am3, signing fork; not the author), 2026-11-30
RULES_AT: 1708912 HEAD: 9b6d531 FRAME_DIFF: read (CHARTER appendix 2026-11-30 additions: one login node, login-GPU runs as a class, D6 rev 4, step-back for loops, workers as forks, structural changes after a pass, MACHINERY workers, mechanical lines by script, derive don't recombine, where code runs, cheaper calibration; SWARM_SETUP §0c; none touch BEST_STEP or the active row)

RULINGS (BEST_STEP, verbatim; obey/not):
- L23 "No distributional form (no Gaussian) is assumed." — obeyed: (e) "A normal-quantile reading of 2 SE is a labelled convention, never a theory result (BEST_STEP L23)".
- L191 (§8) "Anything about more than one step or about the final loss." — obeyed: L16 "No §8 claim (L191): every statement is about one step at a fixed state."
- L19 "The only cap is the edge of the region of convergence" — obeyed: (c) "A band point beyond the cap is clipped to the capped step (cap-set, may have left R; BEST_STEP L19, CHARTER L390)".

CONTRACT: bs_optimizer/active/inbox/2026-11-30_1729_active-admin_MEASERR-one-step-error-rev1.md
DECISION: the error and decision rule that D1, D3 and D6 (and every later one-step measurement contract) cite instead of their own
AUTHOR: active_admin:am3-proposer (fork)
QUOTE: bs_optimizer/active/inbox/2026-11-30_1729_active-admin_MEASERR-one-step-error-rev1.md | first-order propagation is valid when r = SE_η/|η̂| ≤ 0.32 (from a ±10% η precision; r² ≤ 0.1) and |N'| ≫ ½|N''|SE_η. Otherwise use the band rule
QUOTE: bs_optimizer/active/inbox/2026-11-30_1729_active-admin_MEASERR-one-step-error-rev1.md | each cite E12 in a WORDING revision where their rule is already equivalent
Verified: md5 cd731796e4b6f33b582592e357951130 at HEAD 9b6d531 (file present in active/inbox; not yet committed at this HEAD).

## Active row
- R-H0p: PASS. Readings in BEST_STEP terms: every statement is about the measurement of one step's decrease on a scoring set F (a stand-in for the full-data loss, Thm 10.4's setting, labelled L4); no theory object treated as a choice; cap handled as the edge with "cap-set, may have left R"; 2 SE a labelled convention, not a probability (L23); no §8 claim; no bar.
- R-H00: FAIL (STRUCTURAL S1). The decision is to end the per-contract rule rounds by one cited rule, with "D1, D3 and D6 … cite E12 in a WORDING revision where their rule is already equivalent" (L20). Stage (c) does not state the rule those contracts passed: (c) uses first-order propagation when "r ≤ 0.32 … and |N'| ≫ ½|N''|SE_η" and the band rule "Otherwise" (L13), while the signed D3 rev 3.3 (600a3726, L9) applies the three-point band rule at every counted arm-state and reads r_η > 0.3 as indeterminate (D3_active.md L32, L50), and D1 rev 2.3 does the same. So (i) the adoption step cannot be a WORDING citation: it would change D3's and D1's rule, i.e. reopen exactly the rounds the decision is meant to end; (ii) "≫" is an undefined threshold, the same kind of first-order switch tm4 rejected in D3 rev 3.2 (t₂ > t₁, D3_theory.md L255). Minimal fix: state (c) as the rule that passed — band rule always for an estimated η, r = SE_η/|η̂| > r_max → indeterminate, r_max = the first-order validity limit derived from the contract's own η precision (0.32 for ±10%, shown as a function, not a constant), with the no-interior-extremum hypothesis, the s_A clause and clipping as written; drop the "≫" branch.
- R-H0a–c / Needed?: PASS. Present (L22–26); R-H0a PARTLY_ANSWERED cites Thm 11, E1, E11 and says no statement covers contrasts on F, crossed designs, η-propagation limits or the indeterminate rule (checked: ESTIMATORS has E1–E11, none on these); R-H0b NOT_MEASURED as a fact; R-H0c NOT_DONE_BEFORE.
- R-H5: PASS. Lookups present (L28–37), each failure case with its note line (spot-checked D1_theory.md L183–186, D6_theory.md L438: match). Not a duplicate of DERIV S5 (S5 validates the derived step against measurement; MEASERR gives the error rule S5 and D1/D3/D6 cite) nor of ESTIMATORS E1–E11.
- R-H6: FAIL (STRUCTURAL, same as S1(ii) and the constant): "r ≤ 0.32 (from a ±10% η precision)" is a constant derived for D3's precision written into a rule every later contract cites; a contract with another η precision would inherit the wrong limit (R-H6 (a)). Fix in S1: r_max as a function of the contract's stated η precision.
- R-H8: PASS. Cost: agent effort, one CPU check of seconds (L40); predictions: the marks per stage (L11–15) stand as the proposer's; theory admin's in its note.
- R-H10: PASS. No GPU; CPU seconds on the login node (CHARTER "Where code runs": CPU work on login05).
- R-H13: N/A (no GPU run).
- R-H14: PASS. New item; no movement history.
- R-S3: PASS. One derivation note; one agent.

WORDING (non-blocking):
- W1 (b): the identity's "− (interaction term)/(B·|F|)" depends on which estimator is plugged in: with empirical variances of batch means and of sequence means, each contains a σ_ab² share, so the sum overcounts the interaction once; say so and state the exchangeability (independent batches, independent sequences of F) the decomposition needs.
- W2 (d): name the resolvability floor per contract (D3 uses 1e-4), or say it is a contract parameter.
- W3 L7 "Effort: medium" vs the brief's "small task": keep medium, it is justified (5 stages plus a check).

ROW: BLOCK
SIGN gate=MEASERR role=active rule=R-H00 verdict=FAIL by=active_admin:am3 contract_md5=cd731796e4b6f33b582592e357951130 runs=d41d8cd98f00b204e9800998ecf8427e items=R-H00,R-H0p
SIGN gate=MEASERR role=active rule=ROW verdict=BLOCK by=active_admin:am3 contract_md5=cd731796e4b6f33b582592e357951130 items=R-H00,R-H6
CONSOLIDATED: PENDING (theory, closed, knowledge)
