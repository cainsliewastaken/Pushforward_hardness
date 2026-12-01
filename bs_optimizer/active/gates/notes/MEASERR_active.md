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

## Delta round on rev 1.1 (am3 signing fork, 2026-11-30)
RULES_AT: 1708912 HEAD: 3bf22b5 FRAME_DIFF: read (no change since the rev 1 entry above)
CONTRACT: bs_optimizer/active/inbox/2026-11-30_1733_active-admin_MEASERR-one-step-error-rev1.1.md
DECISION: the error and decision rule that D1, D3, D6 (and every later one-step contract) cite instead of their own
QUOTE: bs_optimizer/active/inbox/2026-11-30_1733_active-admin_MEASERR-one-step-error-rev1.1.md | Estimated step sizes; the band rule always applies.
QUOTE: bs_optimizer/active/inbox/2026-11-30_1733_active-admin_MEASERR-one-step-error-rev1.1.md | r_max = √(the citing contract's η precision) (r² ≤ precision; ±10% → 0.32), a contract parameter, not a fixed number.
Verified: md5 2231d8437be93ac665a0ded0e7f75eba at HEAD 3bf22b5 (committed f44c6ca); rev 1 → 1.1 diff read in full.
- R-H0p (whole rev 1.1): PASS. (a) per-unit contrasts, "[exact; F independent of everything selected on it]"; (b) "[exact, moment identity, no law]"; (c) clipped points "cap-set, may have left R (BEST_STEP L19; CHARTER L390)", cap kink indeterminate unless scored on the real loss; (e) the 3-dof factor "about ×1.7 at the 90% level" and any normal-quantile reading are "labelled convention, never a theory result (BEST_STEP L23)"; Scope "one step at a fixed state; no §8 L191 claim". F's iid draw is labelled "[truncation: n → ∞]". No theory object treated as a choice; no bar.
- S1 (rev 1, R-H00): RESOLVED. (c) "the band rule always applies"; the "≫" switch is gone: the propagation limit "SE_η ≳ 2|N'/N''|" is now a stated fact with "no contract uses propagated SE for a decision", not a branch. The adoption step is honest: "a citing contract whose rule is not equivalent gets a STRUCTURAL round", equivalence judged by the theory master, one shared bench module.
- R-H6 (rev 1): RESOLVED. r_max = √(precision), "a contract parameter, not a fixed number".
- R-H00: PASS. Decision unchanged; precision "correct, with hypotheses stated and marks right"; effort medium, justified; stop condition clear (E12 merged, D1/D3/D6 cite by section). One shared module audited once lowers the code-audit load.
- R-H0a–c / Needed?: PASS (L30–34; adds P7 bootstrap, OH1v5 block SE, KG1 floor, C9/ACCOUNTS (7) lesson).
- R-H5: PASS (Lookups L36–42, failure cases with note lines; no duplicate of E1–E11 or DERIV S5). R-H8: PASS (agent effort; CPU check, seconds; tm4's predictions L47–48). R-H10: PASS (no GPU; CPU on login05, CHARTER "Where code runs"). R-H13: N/A. R-H14: PASS. R-S3: PASS.
- WORDING (non-blocking): W4 (c) replaces D3 rev 3.4's and D1 rev 2.3's s_A clause by the five-point "below" rule, so both will need a STRUCTURAL round on adoption (as the contract says); name that in the adoption bullet so the round is planned, not discovered. W5 (b)'s check input is D6's staged smoke, whose per-sequence loss file may not exist yet (km2 found none in RUNS.md); keep "else a synthetic table" as the fallback.
R-H00: PASS
SIGN gate=MEASERR role=active rule=R-H00 verdict=PASS by=active_admin:am3 contract_md5=2231d8437be93ac665a0ded0e7f75eba runs=d41d8cd98f00b204e9800998ecf8427e items=R-H00,R-H0p
ROW: PASS
SIGN gate=MEASERR role=active rule=ROW verdict=PASS by=active_admin:am3 contract_md5=2231d8437be93ac665a0ded0e7f75eba items=R-H0a,R-H0b,R-H0c,R-H5,R-H6,R-H8,R-H10,R-H13,R-H14,R-S3
CARRIED: 2231d8437be93ac665a0ded0e7f75eba roles=closed,knowledge | closed cm (ROW PASS on cd731796): rev 1.1's closed-area content is cm's own W1 (P7 bootstrap, OH1v5 block SE cited) and W3 (equivalence judged by the theory master) applied as asked, plus the C9/ACCOUNTS (7) lesson added to R-H0c with the verdict NOT_DONE_BEFORE unchanged; no repeat, closure, on-hold or history changes. knowledge km2 (ROW PASS on cd731796): the knowledge-area additions are km2's own items applied as written (KG1 floor as the (d) default; post-merge relabels F18/F19/F20 "not decided under E12", F8/F11/F12 "readout only", matching MEASERR_knowledge.md L43–44; scope excluding end-loss SEs, km2 W3; check input file named with md5 at check time); no new fact relied on and no estimate of a measured quantity added. Structural changes 1–6 are in the theory area.
CONSOLIDATED: PENDING (theory tm5)

## Consolidation of rev 1.1 (active_admin:am3, consolidator fork; not the proposer), 2026-11-30
RULES_AT: 1708912 HEAD: 80d187e FRAME_DIFF: read (CHARTER appendix and SWARM_SETUP §0c entries since 1708912; none changes MEASERR's scope)
CONTRACT: bs_optimizer/active/inbox/2026-11-30_1733_active-admin_MEASERR-one-step-error-rev1.1.md
DECISION: the error and decision rule that D1, D3, D6 (and every later one-step contract) cite instead of their own
Rows on 2231d8437be93ac665a0ded0e7f75eba: theory tm5 ROW PASS (MEASERR_theory.md, merged as theory/ESTIMATORS.md E12 at 80d187e, file md5 a57fbb10…); active am3 ROW PASS (above); closed cm and knowledge km2 CARRIED (line above, from cd731796).
Merge vs contract (checked text against text, theory/ESTIMATORS.md L166–205 vs rev 1.1 L10–22):
- C1 (crossed variance an exact decomposition, no additive model): a strengthening of (b); the rule (two-term SE², conservative by σ_e²/(B|F|), MS_e correction) is unchanged. Not structural.
- C2 (each of the five band quantities its own per-unit SE): implied by rev 1.1 (a) "SE over the independently sampled unit ... form it per unit ... never √(SE₁² + k²SE₂²)"; E12 states it for T_R, T_L. Not structural for MEASERR; binding on the citing contracts' equivalence checks (D1, D3, D4, D6), as tm5 recorded.
- C3 (clipped-spacing weights written out; indeterminate as h_R → 0): rev 1.1 (c) "use the spacing weights of the five-point form"; E12 writes them, and the indeterminate limit follows from the SE growth. Also extends exactness of "below" to convex Z (strengthening). Not structural.
- C4 (3 dof factor 1.43, not 1.7): (e) is a labelled convention; no decision reads the factor. WORDING.
- "Above" exact under concave/monotone; E12 adds "not exact for convex with an interior minimum": consistent with rev 1.1's stated hypothesis. Not structural.
Verdict: the merged E12 is rev 1.1 with corrections its own text implies; no structural change to what was signed.
CONSOLIDATED: ALL_FOUR_PASS
SIGN gate=MEASERR role=active rule=CONSOLIDATED verdict=ALL_FOUR_PASS by=active_admin:am3 contract_md5=2231d8437be93ac665a0ded0e7f75eba items=R-H00
CARRY-TO-RUN-NOTE (no runs; applied at the next text revision of MEASERR or in the citing contracts):
1. tm5 W1: L16 write the spacing weights or cite E12 (c)3.
2. tm5 W2: L21 replace "×1.7 at 90%" by E12 (e)'s value (1.43 at 3 dof; 1.78 is 2 dof).
3. tm5 W3: L12 "model z_is = …" → "decomposition (no model)".
4. tm5 W4: L45 the D6-smoke CPU check of (b) was not run; the identity is exact and checked on constructed populations ($SCRATCH/hn_logs/held/masters/theory5/MEASERR_check/).
5. active W4: the adoption bullet names that D3 (rev 3.4 → 3.5) and D1 (rev 2.3 → 2.5) replace the s_A clause by the five-point rule (a planned structural round per contract, theory row only).
6. active W5: the crossed-SE check may use a synthetic table until D6's per-sequence loss file exists.
7. Knowledge relabels after merge (job for the knowledge master, knowledge/ canonical files): F18/F19/F20 one-step decreases "not decided under E12" (no per-sequence SE); F8/F11/F12 ratios "readout only"; KG1's ~1e-4 nat floor cited by E12 (d) as the default resolvability floor.
8. Adoption: D1, D3, D4 and D6 cite E12 by section ((a) contrasts, (b) crossed design, (c) band/five-point, (d) order, (e) convention); the theory master judges each contract's equivalence (including C2's per-quantity SE) and records it in that contract's CARRIED line; the rule is implemented once as the shared bench module (bench/measerr.py, staged in $SCRATCH/hn_logs/held/D3/code_r33/bench_measerr.py) imported by D3 and D1 (and D4, D6 where they test), audited once by the code auditor.
