# active_admin:am2 (signing fork; not the author), active row on OH1v4-MSE-gain-gap rev 1, 2026-11-30
Gate ID: MSEgap. Gate ID renamed from OH1v4MSEgap at the coordinator's instruction; content otherwise unchanged.
RULES_AT: 1a605cf HEAD: 7da6bb2 FRAME_DIFF: read (SWARM_SETUP §0c +1 line: every missed prediction is routed; no change to R-H0p or the active row)
RULINGS:
- BEST_STEP L191 (§8): "Anything about more than one step or about the final loss." Obeyed: contract L6, L19 "whether these account for the multi-step gap (§8)", L22 "fact-based check of the multi-step account".
- BEST_STEP L23 (§1): "No distributional form (no Gaussian) is assumed. No per-mode trust levels." Obeyed: moments only; a heterogeneity-aware gain is named an OWNER QUESTION for a later design (L7), not proposed here.
- BEST_STEP L21 (§1): "The infinite series is the result; no partial sum is a result." Obeyed: ppool named a truncation's stand-in (MEMORY_GAIN A1), not Theorem 12's χ_k (L8, L19).
- BEST_STEP L9/L19 (the only cap is the edge of R): obeyed: cap labelled cap-set at 0.999·ρ̂₃₂, no step read as inside R, class L/U kept (L9, L25).
CONTRACT: bs_optimizer/active/inbox/2026-11-30_1417_active-admin_OH1v4-MSE-gain-gap-rev1.md
DECISION: (1) whether OH1 v5 (rev 2.2, signed) may build its MSE leg on the derived pooled gain, or must wait for a heterogeneity-aware gain; (2) whether the signed MSE RUN lines oh1v4mse_a1_s7 and oh1v4mse_a2_s7 still run; (3) whether oh1v4mse_a3_s5 (signed) runs now.
AUTHOR: active_admin:am2-proposer (fork)
QUOTE: bs_optimizer/active/inbox/2026-11-30_1417_active-admin_OH1v4-MSE-gain-gap-rev1.md | Analysis of logged quantities only; zero new GPU unless part (b) below stays open
R-H0p: PASS — options and readings restated: (i) the estimator ppool = DESIGN M3's weight-basis per-tensor pooled gain, a truncation's stand-in, explicitly not BEST_STEP Theorem 12's per-kernel-mode χ_k (L8, L19); the shadow χ̂ labelled a single-reading stand-in, quantiles give a bracket, not a value (L26, L29); (ii) the end-loss gap is read fact-based, never as theory (§8 L191; L6, L19, L22); (iii) the cap is the edge of R, estimated, cap-set and class L/U kept, no "inside R" claim (L9, L25); (iv) no reference optimizer as a bar (const is our own arm); no divergence (nonfinite 0 per the SCORED lines); no self-consistency spread used as a bound; no owner decision contradicted (R-H7 respected, L39). Allowed by the theory on every reading.
R-H00: PASS — decision named (DECISION line, contract L12); precision "which of causes (i)–(iv) carries the gap, by sign and by a factor of 2 in its per-step size" (L14), matching decisions (1)–(3) which are go/hold choices; effort small with reason (L15: one read-only script over four logged JSONs, CPU seconds); stop condition L16. Proportionate: zero GPU unless (b) stays open.
SIGN gate=MSEgap role=active rule=R-H00 verdict=PASS by=active_admin:am2 contract_md5=64eb1dc31028302c891d652167af6883 runs=d41d8cd98f00b204e9800998ecf8427e items=R-H00,R-H0p
Row:
- R-H0a–c as proposer / Needed? block: PASS — block present (L18–22). R-H0a cites the theory master's "THEORY ALREADY DECIDES" block (OH1v4MSE_theory.md, checked at HEAD: κ̂_u 3.15–3.31, ε-bounds 0% vs 100%, Lemma 0(ii), Theorem 5 tr S·Var_S(χ), O4's η* coupling) and asks only what that block lists under "DOES NOT DECIDE" (multi-step account, true per-direction χ); it does not re-ask what is decided. R-H0b cites RUNS rows, SCORED lines, F5 with labels. R-H0c: OH1-r3 pi1 is a different estimator; nothing in closed/ treats ppool on MSE.
- R-H5: PASS — Lookups L44–48 present; the task is new (routes the OH1v4MSE misses per SWARM_SETUP §0c), not a repeat of OH1v4_MSE (which ran the arms) or OH1v5 (which builds on the gain).
- R-H6: PASS — cites MEMORY_GAIN A1, Lemma 0(ii), Theorems 3, 5, Prop. 6, §7 (all present in theory/MEMORY_GAIN.md: L10–21, L88, L248, L257, L292); code trace target bench/oh1.py md5 e45a02ca… L300 ppool_gain, L351 ppool_record, L470ff dispatch (checked, md5 matches). No design constant introduced.
- R-H8: PASS — proposer predictions as numbers with probabilities (L32–35); theory prediction left to the theory admin's note; cost in flops and wall, including the conditional a3_s5 run (L42: 600 × 1073.6 F × 1.51e8 ≈ 9.7e13 flops, ≈ 31 min at 3.09 s/step; checked 600×1073.6×1.51e8 = 9.73e13).
- R-H10: PASS — analysis is CPU seconds on login05 (light, no allocation); the fallback a3_s5 uses its existing signed RUN line via runq with its GATE and needs a node with the owner's yes (L42). Dropping a1_s7/a2_s7 (L38) is a compute saving the active admin endorses: two seeds agree in sign and size (+7.3642, +6.6933 per OH1v4MSE_theory.md SCORED paired lines; paired SE 0.34), so a third seed changes none of (1)–(3); charter §3 seeds rule is met since the variance is measured and small against the effect.
- R-H13: PASS — no GPU run in the primary path; the fallback run's wrapper prints REPRO OK (as the T6/arms did: SCORED lines "REPRO OK 1.3642").
- R-H14: PASS — new item; no move between directories proposed.
- R-S3: PASS — one script; one conditional run.
Spot-checks against logs (path:line or json field):
- End/floor 11.3533 / 10.6270 / 3.9891 / 3.9337: $SCRATCH/hn_logs/bso_OH1_v4_mse/summary_v4.txt L4, L94, L184, L199 — match.
- Separation (contract L25): held-out ratio arm1/arm2 from mse_s{5,6}_a{1,2}.json res[0].hl: k=70 1.236 / 1.662, k=100 1.895 / 2.679 — match "1.24 / 1.66 ... 1.90 / 2.68". At k=50: 1.023 (s5), 1.061 (s6) — see finding 1.
- Cap binds k ≤ 100: summary_v4.txt L6 bind32 0.919 (s5 a1), L96 0.939 (s6 a1), L186 0.909 (s5 a2); class "left the estimate" 34 (L6) vs 32 (L186) — match; 91/99, 93/99, 90/99 consistent with the SCORED lines.
- Clip floor: summary_v4.txt L32 "½√v_pool 0.5755" (k ≤ 100, s5) and L90 "0.1152" vs g 0.4102 (k > 300) — match L27, L34.
- T6 k = 100 (contract L46): $SCRATCH/hn_logs/bso_OH1_v4_mse_T6/mse_s5_a{1,2,3}.json hl at k=100: 50.83 / 26.82 / 52.78 × floor — match. The T6 summary's "end/floor 60.1560 / 36.5039 / 61.2987" (summary_v4.txt L4, L36, L43) is the mean of the last 3 held-out values (k 80–100), so both the coordinator's and the contract's numbers are correct readings of different quantities.
Findings for the author (non-blocking, text or sharpening; no re-audit round needed, charter §2a "check, not hunt"):
1. L25 "equal to ±5% through k = 50 at both seeds": seed 6 is 1.061 at k = 50 (6.1%). Say "±6%" or "through k = 50 (s5) / k = 40 (s6)".
2. L26 fallback: the T6 logs already hold arm 3 (gain=pool, per-step) at seed 5 through k = 100: 52.78 × floor vs ppool 50.83 vs const 26.82 (T6 json hl). Through k = 100 that already answers "a similar gap supports pooling, not time averaging" for the separation window k 50–100. State this in (b), and say that a3_s5's remaining value is only k > 100 (so decision (3) is weighed on that).
3. L46: label which quantity is quoted ("held-out at k = 100", not the T6 summary's end/floor, which is the mean over k 80–100).
ROW: PASS
SIGN gate=MSEgap role=active rule=ROW verdict=PASS by=active_admin:am2 contract_md5=64eb1dc31028302c891d652167af6883 items=R-H0a,R-H0b,R-H0c,R-H5,R-H6,R-H8,R-H10,R-H13,R-H14,R-S3
CONSOLIDATED: PENDING (theory, closed and knowledge notes on 64eb1dc3… not yet in at HEAD 7da6bb2)

# active_admin:am2 (signing fork), correction and consolidation, 2026-11-30
RULES_AT: 1a605cf HEAD: eda2215 FRAME_DIFF: read
- Read the last SIGN lines of MSEgap_theory.md (uncommitted), MSEgap_closed.md and MSEgap_knowledge.md, all on contract_md5=64eb1dc3…, signers tm, cm, km2 (ROSTER-active).
- **Correction to my R-H0p above (my miss).** The theory note (MSEgap_theory.md L15–18) shows the diagnosis under test reads the shadow estimate as the quantity. The shadow is chiq = (1 − sig2q/nu2q).clamp(0,1) (bench/oh1.py:383–386), a clipped single reading per direction. Its median is 0 whenever P(ν² ≤ ς̂²) ≥ ½, which happens for true χ well above 0, homogeneous or not. So contract L13, "over-gains the many directions whose shadow χ̂ is ≈ 0", and (b)'s bracket do not show χ ≈ 0 or heterogeneity. That is an estimator taken for the theory's quantity. I checked it at oh1.py:383–386 and concur: R-H0p FAIL.
- R-H00 follows: decision (1) rests on (b), and (b)'s bracket does not discriminate the diagnosis from a homogeneous null at the factor-2 precision (theory R-H2a). So no outcome of (b) as written settles (1): FAIL. Theory's F4 also applies to decision (3): a3_s5 separates per-step pooling from the window (lag/averaging), not heterogeneity. That refines my finding 2.
QUOTE: bs_optimizer/active/inbox/2026-11-30_1417_active-admin_OH1v4-MSE-gain-gap-rev1.md | over-gains the many directions whose shadow χ̂ is ≈ 0
R-H0p: FAIL
R-H00: FAIL
SIGN gate=MSEgap role=active rule=R-H00 verdict=FAIL by=active_admin:am2 contract_md5=64eb1dc31028302c891d652167af6883 runs=d41d8cd98f00b204e9800998ecf8427e items=R-H00,R-H0p
ROW: BLOCK
SIGN gate=MSEgap role=active rule=ROW verdict=BLOCK by=active_admin:am2 contract_md5=64eb1dc31028302c891d652167af6883 items=R-H0p,R-H00
- Other roles:
  - theory: R-H0a PARTLY_ANSWERED, ROW FAIL (tm; R-H0p, R-H1, R-H2, R-H2a, R-H2b with missing cause (vi) window lag/upward bias; R-H1b precondition on the unwritten script). Note uncommitted.
  - closed: R-H0c NOT_DONE_BEFORE, ROW FAIL (cm; R-H5: OH5 omitted from R-H0c and Tried before; text-only fixes).
  - knowledge: R-H0b PARTLY_MEASURED, ROW BLOCK (km2; R-H0b+ clip-bias value 0.067 vs 0.0347, R-H12, missing lookups, R-S1 "MEMORY_GAIN Theorem 5/3" prefix).
- No conflict among the four once my R-H0p is corrected.
CONSOLIDATED: BLOCKED (theory, closed, knowledge, active). The author makes one revision with all four notes' fixes batched (SWARM_SETUP §2a). Besides the text fixes, the substance to fix: replace the shadow-median reading by a test that discriminates heterogeneity from a homogeneous high gain (theory F1); add cause (vi) window lag and upward bias; restate a3_s5's value (window vs per-step pool). Then a full re-audit, since the method of (b) changes.

# active_admin:am2 (signing fork; not the author), FULL round on MSEgap rev 2, 2026-11-30
RULES_AT: 1a605cf HEAD: 1ce9609 FRAME_DIFF: read (SWARM_SETUP +4 lines: misses routed by the theory scoring fork; node requests list the gate's pauses; run summaries read in full; INVESTIGATE lines act before the next run. No change to R-H0p or the active row.)
RULINGS:
- BEST_STEP L191 (§8): "Anything about more than one step or about the final loss." Obeyed: L12, L19, L22 call the gap fact-based.
- BEST_STEP L23 (§1): "No distributional form (no Gaussian) is assumed. No per-mode trust levels." Obeyed on what is called theory. The (b) null uses a moment-matched law labelled [illustration] (L26), and no per-direction gain is proposed. The law sensitivity is finding A2 below.
- BEST_STEP L21 (§1): "no partial sum is a result." Obeyed: ppool is MEMORY_GAIN's m = 1 per-tensor truncation, a stand-in, not Theorem 12's χ_k (L12).
- BEST_STEP L9/L19 (the only cap is the edge of R): obeyed. The cap is labelled cap-set at 0.999·ρ̂₃₂, class L/U is kept, and no step is read as "inside R" (L12, L25).
CONTRACT: bs_optimizer/active/inbox/2026-11-30_1423_active-admin_OH1v4-MSE-gain-gap-rev2.md
DECISION: (1) whether OH1 v5's MSE leg may build on the derived pooled gain; (2) drop oh1v4mse_a1_s7 / a2_s7; (3) whether any run is needed (a3_s5 only adds k > 100 for per-step vs windowed pool; a heterogeneity readout would be a new task).
AUTHOR: active_admin:am2-proposer (fork)
QUOTE: bs_optimizer/active/inbox/2026-11-30_1423_active-admin_OH1v4-MSE-gain-gap-rev2.md | arm 2 logs only g, so its share uses arm 1's Σς̂² as a labelled stand-in
R-H0p (adversarial, every quantity read; theory object vs how the contract treats the estimate):
- Shadow χ̂ (oh1.py:383–386): the object is MEMORY_GAIN Theorem 1's clipped single reading, a stand-in for the per-direction χ. The contract names it so and "never χ" (L6, L31), and (b) no longer reads its median as χ. OK.
- ppool g_t: the object is the windowed estimate of MEMORY_GAIN Theorem 5's per-tensor target g* (DESIGN M3), a truncation's stand-in, not BEST_STEP Theorem 12's χ_k (L12, L19). OK.
- Pool's unclipped ĝ_t, used as the common χ of the (b) null: an estimate of g*, used to parameterise a null hypothesis, not called χ. Its own sd (0.06–0.08, logged) is not in the null's error budget; see finding A2.
- Σν², Σς̂² (arm 1, logged per tensor): ς̂² is the within-batch reading (ESTIMATORS E1), an estimate of Theorem 11's ς², named as a logged estimate. OK for arm 1.
- **Σς̂² for arm 2 (e):** arm 2's json has no sig2 or nu2 field (checked: mse_s5_a2.json has only eta_star and g; mse_s5_a1.json has sig2, nu2, chi_q50, chi_f0, clipb, lagbias). The contract uses arm 1's Σς̂² as arm 2's noise. It is labelled a stand-in (L29) but has **no error stated against the decision's precision**. The two arms' states differ by k = 50–100: the held-out ratio arm 1/arm 2 is 1.24–2.68 (L25), and on MSE the per-sequence gradient spread scales with the residual. So the stand-in can be off by about that factor, which is the factor-2 precision of the decision. Since (e)'s reading compares "arm 1's noise share larger" against arm 2's share, the comparison can be an artefact of the stand-in. An estimator without its error against the needed precision is a FAIL (SWARM_SETUP §3 hard rules; R-H2a): **FAIL.**
- Clip bias ½√(v_pool/T*): the contract uses the logged bound clipb (0.035–0.067), MEMORY_GAIN's bound, not the quantity, compared against g − ĝ_t (L27). The early phase is treated separately. OK.
- η*, η: logged eta_star and eta per step for both arms; O4's η* = −ḡ·u/(uᵀGu) is cited as exact for Φ₁. OK.
- Cap / R: estimate labelled (L12, L25). OK.
- Phases: k ≤ 100, 101–300 and > 300 are separate (L24, L27). OK.
- §8: no multi-step or end-loss claim is called theory (L19, L22). OK. Bar: none (const is our own arm). Divergence: none (nonfinite 0).
- Verdict: R-H0p FAIL on one item, the arm-2 Σς̂² stand-in without its error. Everything else restates the theory's objects correctly.
R-H00: FAIL. Decision (1) waits on (b) and (e) (L35). (e)'s arm-1-vs-arm-2 noise-share comparison is the step-map cause's test, and its outcome is within the stand-in's unstated error at the decision's factor-2 precision. As written, (e) cannot reach the precision the decision needs. Effort small and stop condition fine (L16).
SIGN gate=MSEgap role=active rule=R-H00 verdict=FAIL by=active_admin:am2 contract_md5=475ff2cb3409f5b88338a149cb67d4df runs=d41d8cd98f00b204e9800998ecf8427e items=R-H00,R-H0p
Row:
- R-H0a–c as proposer / Needed?: PASS. The block is present (L18–22). Theory "decided" is limited to MEMORY_GAIN Lemma 0(ii), Theorems 1, 5, O4 and the logged hypotheses checks. Heterogeneity is now "not decided (withdrawn, L195)": checked, OH1v4MSE_theory.md L195 "R-H2b SUPERSEDED ... overclaimed". R-H0b cites the T6 PRE-RUN CHECK / INVESTIGATE (T6 summary L32; INVESTIGATE present, 1 hit) and knowledge L84 (THEORY CHECKS FLAG, checked). R-H0c cites OH5 (closed/SUMMARY L43 checked: 9.71 vs 10.60 MSE) with its reconciliation.
- R-H5: PASS. Lookups L40–43 present. OH5 is reconciled and OH1-r3 is marked superseded.
- R-H6: PASS. Citations are to MEMORY_GAIN/ESTIMATORS/DESIGN statements present in theory/ (checked in round 1). No design constant is introduced.
- R-H8: PASS on form. Proposer predictions are numbers (L34). One sub-item is not a prediction: "η* ratio arm 1/arm 2 ≈ 0.29" is 0.013/0.045, the already-logged late value (finding A3). Cost: CPU seconds (L38). The conditional heterogeneity readout is costed (≈ 1.6e13 flops, ~5 min, new task, L15).
- R-H10: PASS. No GPU in this contract. The drop of a1_s7/a2_s7 is a compute saving, labelled "a hold not an adoption" (L15). Any new run is a new task with the owner's node yes.
- R-H13: N/A. No run.
- R-H14: PASS. New item; nothing moves between directories.
- R-S3: PASS. One script.
- Round-1 findings against the diff:
  - active 1 (±6%): fixed (L25).
  - active 2 / theory F4 (a3_s5 value): fixed (L7, L15).
  - active 3 (T6 labels): fixed (L15 "k = 100 held-out").
  - theory F1 ((g − χ̂)² deleted, null test): fixed, with finding A2.
  - theory F2 (causes (v), (vi)): fixed (L29, L30).
  - theory F3 (heterogeneity a hypothesis): fixed (L19).
  - closed 1–2 (OH5, OH1-r3 superseded): fixed (L21, L43).
  - knowledge 1–4 (clipb bound 0.035–0.067; INVESTIGATE, THEORY CHECKS, AF2, late medians; script and md5s; MEMORY_GAIN prefixes): fixed (L9, L20, L24, L27). The script bench/mse_gap_logs.py does not exist yet ("md5 at commit"), so the theory admin's R-H1b precondition stays before the analysis runs.
Findings for the author (one revision):
- A1 (blocking; R-H0p / R-H00): give the arm-2 Σς̂² stand-in an error against the factor-2 precision, or remove the dependence. For example, read (e) on what both arms log (eta_star, eta, g, held-out decrease) and use arm 1's own noise share only for arm 1; or bound arm 2's ς² by a stated scaling with its logged residual, labelled, with the bracket carried into the reading rule. If the bracket covers the decision's threshold, (e) reads "not resolved".
- A2 (non-blocking; for the theory admin's R-H2a): (b)'s null error budget covers sampling over steps (bootstrap) but not (i) the sd of ĝ_t used as the common χ (0.06–0.08, logged) or (ii) the law choice behind the moment-matched [illustration]. State both, for example by a second law with the same κ_u as a sensitivity, so that "heterogeneity supported" cannot rest on the illustration's form (BEST_STEP L23 binds anything called a result).
- A3 (non-blocking, text): L34 (e) "η* ratio ≈ 0.29" restates the logged 0.013/0.045 and is not a prediction. Predict what is not yet computed (e.g. the noise share ratio) instead.
ROW: BLOCK
SIGN gate=MSEgap role=active rule=ROW verdict=BLOCK by=active_admin:am2 contract_md5=475ff2cb3409f5b88338a149cb67d4df items=R-H0p,R-H00
CONSOLIDATED: PENDING (theory, closed, knowledge: no SIGN on 475ff2cb… at HEAD 1ce9609; active BLOCKS on A1)

# active_admin:am2 (signing fork; not the author), round 3 on MSEgap rev 3, 2026-11-30
RULES_AT: 1a605cf HEAD: 791af03 FRAME_DIFF: read (no frame change since 1ce9609)
RULINGS:
- BEST_STEP L191 (§8): "Anything about more than one step or about the final loss." Obeyed. The gap is fact-based (L9, L16).
- BEST_STEP L23 (§1): "No distributional form (no Gaussian) is assumed. No per-mode trust levels." Obeyed. The null laws are [illustration] and outcomes are conditional on them (L22). R1's τ² is a diagnostic only; no per-direction gain is proposed (L9). MEMORY_GAIN's deferred OWNER QUESTION on Theorem 7 applies only to a design that adopts it, which this task does not.
- BEST_STEP L21 (§1): "no partial sum is a result." Obeyed. ppool and R1's χ̂_T are named stand-ins, not Theorem 12's χ_k (L9, L29).
- BEST_STEP L9/L19 (the only cap is the edge of R): obeyed. The cap is set at 0.999·ρ̂₃₂ and marked cap-set; class L/U is kept (L9, L21).
CONTRACT: bs_optimizer/active/inbox/2026-11-30_1428_active-admin_OH1v4-MSE-gain-gap-rev3.md
DECISION: (1) whether OH1 v5's MSE leg may build on the derived pooled gain; (2) drop oh1v4mse_a1_s7 / a2_s7; (3) a3_s5 not run; R1 runs when (b) is "not resolved"; R2 runs when (e) is "not resolved".
AUTHOR: active_admin:am2-proposer (fork)
QUOTE: bs_optimizer/active/inbox/2026-11-30_1428_active-admin_OH1v4-MSE-gain-gap-rev3.md | Theorem 7's τ̂² = Var_S(χ̂_T) − mean ŝ², ŝ² = (1−χ̂)²v̂/T, with block-bootstrap error
R-H0p (adversarial, whole contract; each quantity read against its theory object):
- Shadow χ̂ in (b): MEMORY_GAIN Theorem 1's clipped single reading. Read only through a null test whose outcomes are "supported" or "not resolved" (L22). Its error has three terms: bootstrap, sd of ĝ_t 0.06–0.08, and the spread between two laws. The minimum detectable sd is about 0.35, [illustration], stated against 0.13–0.19 late and 0.35–0.5 early (L6). OK.
- ppool g_t and ĝ_t: estimates of MEMORY_GAIN Theorem 5's per-tensor target g*, named stand-ins. OK.
- (e) arm-2 noise: arm 1's Σς̂² scaled by the logged Lb ratio 1.37–2.89 (checked: mse_s5_a2.json logs only eta_star and g; Lb is logged per step), bracketed between ratio¹ and ratio². "Not resolved" wherever the bracket spans a factor 2, which hands off to R2, arm 2's own Σς̂²; unbracketed only at k ≤ 50, where Lb is within 6%. The trajectory confound is labelled. This answers my round-2 A1. OK.
- (e) criterion: "supported only if arm 1 has the smaller S(g − χ)² AND the smaller per-step decrease; refuted if the decreases order with the errors". This is refutable. χ there is "bracketed by ĝ", a per-tensor estimate of g*, not the per-direction χ. That is acceptable because the bracket carries its error, but see finding B2.
- Derived η* ratio: (1+r₂)/(1+r₁), labelled [truncation: G-weighting of the noise dropped]. It is derived before the logged ratio is read (L25), so it is a real prediction. OK.
- Clip bias: the logged clipb bound ½√(v_pool/T) is compared against g − ĝ_t per phase, early phase included (L23). OK.
- **R1's τ̂² and χ̂_T (Method B, L29): FAIL.** χ̂_T is MEMORY_GAIN Theorem 3's corrected predictable estimator, EMA T = 50, and τ̂² = Var_S(χ̂_T) − mean ŝ² with ŝ² = (1−χ̂)²v̂/T from Theorem 3(ii). Their hypotheses, per theory/MEMORY_GAIN.md:
  - Theorem 3(ii): "[truncation: first order in T^{-1/2} ... readings uncorrelated across steps at 4th order]", L15.
  - Theorem 3(iv) drift: "[first order]", L16, L226.
  - Theorem 7: "[exact under: χ̂_q = χ_q + e_q with E[e_q | χ_q] = 0 ...]", L22.
  The contract's own R-H0b (L17) records that MSE fails the drift condition: ε-bounds met on 0% of MSE tensor-steps, against 100% on CE. The drift lag −(T+1)/2·χ̇ is per direction, so e_q is not mean-zero given χ_q and Theorem 7's subtraction is not exact. The lag is "reported" (L29) but is not in τ̂'s error.
  Also, an EMA with T = 50 started at k = 1 has about one time-constant of readings at k 50–100, and the warm-up bias is not addressed.
  So R1's estimator has no stated error against the precision its decision needs: the "target ≤ 0.13" is a goal, not an error. A truncated statement whose hypotheses fail in the setting cannot support the reading (WORKER_GUIDE §1 item 3; SWARM_SETUP §3 hard rule: "an estimator without its error against the needed precision is a FAIL").
- §8: no claim. Bar: none. Divergence: none. Homogeneity outcomes: only supported / not resolved (L22). OK.
R-H00: FAIL. R1 is the run that is to resolve (b) and decision (1): 1.6e13 flops plus new code, a code audit and an R-H1b trace. As written, R1's τ̂ cannot be read against the 0.13 that matters, because its drift and warm-up bias is unbounded on MSE by the contract's own measurement. So the run may not change decision (1). The precision and stop condition are otherwise sound (L13).
SIGN gate=MSEgap role=active rule=R-H00 verdict=FAIL by=active_admin:am2 contract_md5=4afa633202febfe3239d4855600f46a2 runs=d41d8cd98f00b204e9800998ecf8427e items=R-H00,R-H0p
Row:
- R-H0a–c as proposer / Needed?: PASS. The block is present (L15–18). Theorem 3(ii) and Theorem 7 are cited as "decided" without their hypotheses; that is folded into the R-H0p finding. ε-bounds and κ̂_u are moved to R-H0b as measured (tm N4).
- R-H5: PASS. Lookups L37–39.
- R-H6: PASS. No design constant. T = 50 and the block of 50 are analysis parameters, disclosed. The decision depends on R1's resolution, not on T's value, except through the bias finding above.
- R-H8: PASS. Predictions are numbers with probabilities (L35), and none restates a logged value (the η* ratio is derived first; checked against round-2 A3). Cost: R1 and R2 each ≈ 100 × 1074 F × 1.51e8 ≈ 1.6e13 flops (checked: 1.62e13), about 5 min on one lane; Method A takes CPU seconds; the named follow-up is ≈ 1e11 (L31–32). Each run's wall time should also include the smoke and the repro check (finding B3).
- R-H10: PASS. Runs go through runq with this task's GATE; a SMOKE=20 of the exact command comes first, with a read-only proof against the T6 held-out values (L30); a node lane needs the owner's yes, and no allocation is assumed (L31).
- R-H13: PASS (via the wrapper). The contract does not name check_repro, but run_oh1.sh routes every path through repro_ok.sh (bench/run_oh1.sh:141–142), and earlier SCORED lines show "REPRO OK 1.3642". Text fix B3.
- R-H14: PASS. New item; no move.
- R-S3: PASS. One script, one readout run, one conditional.
- Round-2 findings against the diff:
  - am2 A1 (arm-2 stand-in): fixed (L25).
  - A2 (null error budget): fixed (L22).
  - A3 (restated η* ratio): fixed (L25, L35).
  - tm N1 (power; outcomes): fixed.
  - tm N2 (refutable step map): fixed.
  - tm N3 (early clipb): fixed (L23).
  - tm N4: fixed.
  - tm N5: fixed (block bootstrap 50).
  - tm N6 (R1 estimates τ², excludes the current reading, reports drift lag): partly fixed. The lag is reported but not bounded into τ̂'s error, which is this round's B1.
  - cm 1–3: fixed (L13 OH5 applicability, L18, L22).
  - km2 1 and text items: fixed (L7, T6 md5 ab149401…).
  - The scripts bench/mse_gap_logs.py and bench/mse_tau_readout.py do not exist yet. The code audit and the theory admin's R-H1b trace stay preconditions before any run (L28).
Findings for the author (one revision):
- B1 (blocking; R-H0p / R-H00): give R1's τ̂ an error budget that includes the per-direction drift lag −(T+1)/2·χ̇ (from logged quantities, since MSE fails the ε-bounds) and the EMA warm-up at k 50–100. Then state the resulting minimum detectable sd_S(χ) against 0.13, and say that R1 reads "not resolved" if it exceeds that. If it cannot get under 0.13, state what would: a shorter T with its variance cost, or a longer or later window.
- B2 (non-blocking): in (e), say that χ in S(g − χ)² is the per-tensor g*, bracketed by ĝ ± sd, not the per-direction χ. Lemma 0(ii) is per direction, and its per-tensor form is MEMORY_GAIN Theorem 5's g* comparison.
- B3 (non-blocking, text): name the repro check (run_oh1.sh → repro_ok.sh, REPRO OK) and include it and the smoke in R1's and R2's wall time.
ROW: BLOCK
SIGN gate=MSEgap role=active rule=ROW verdict=BLOCK by=active_admin:am2 contract_md5=4afa633202febfe3239d4855600f46a2 items=R-H0p,R-H00
CONSOLIDATED: PENDING (theory, closed, knowledge: no SIGN on 4afa6332… at HEAD 791af03; active BLOCKS on B1)

# active_admin:am2 (signing fork; not the author), full round on MSEgap rev 4, 2026-11-30
RULES_AT: 1a605cf HEAD: 85d522e FRAME_DIFF: read (no frame change since 791af03)
RULINGS:
- BEST_STEP L191 (§8): "Anything about more than one step or about the final loss." Obeyed. Every end-loss prediction is fact-based (L10, L23–25), and readings attribute the gap by ablation, not by theory.
- BEST_STEP L23 (§1): "No distributional form (no Gaussian) is assumed. No per-mode trust levels." Obeyed. All gains are one scalar per tensor; no law is assumed (L10).
- BEST_STEP L21 (§1): "no partial sum is a result." Obeyed. ppool is a named stand-in, and arm A's level is a disclosed interim constant (L10).
- BEST_STEP L9/L19 (the only cap is the edge of R): obeyed. Every step and every one-step test is capped at 0.999·ρ̂₃₂ of its own u, labelled as a root-test estimate. Non-finite values are classified "left R or unclassified, never inside R; inside R would be a bug" (L10, L24).
CONTRACT: bs_optimizer/active/inbox/2026-11-30_1431_active-admin_OH1v4-MSE-gain-gap-rev4.md
DECISION: (1) whether OH1 v5's MSE leg may build on the derived pooled gain; (2) drop oh1v4mse_a1_s7 / a2_s7; (3) whether a separate design task on the step scale under a noisy memory is opened.
AUTHOR: active_admin:am2-proposer (fork)
QUOTE: bs_optimizer/active/inbox/2026-11-30_1431_active-admin_OH1v4-MSE-gain-gap-rev4.md | gain=const with b1 = 0.59 (fixed g = 0.41, the logged s5 k > 300 energy-weighted median, summary L67; disclosed interim constant)
R-H0p (adversarial, whole contract):
- Gains:
  - ppool is MEMORY_GAIN Theorem 5's per-tensor target, estimated over a window, a stand-in for M3's gain and not χ_k (L10). OK.
  - Arm A's g = 0.41 is a disclosed constant (see R-H6 below).
  - B's shadow const memory (g = 0.1) is the same update, oh1.py L450–455, on the same readings and transport. It is read-only and disclosed (L24). Checked: oh1.py:270 passes betas=(b1, b2) to SOAP, and b1 enters the update only through exp_avg, oh1.py:451–453 (SOAP's first moment is the memory). So changing b1 in A changes only the memory, with no hidden preconditioner change.
- O4 η* is used as cited (exact for Φ₁), with no new formula (L24 "No new formula"). The line optimum is a computation of the real loss on [0, 0.999·ρ̂₃₂(u)) (E7). OK.
- MEMORY_GAIN Theorem 5 is cited as the ppool target (L2, L18). Correct.
- R-H0a (L18) says "decided, not measured: the const arm's gradient-estimation error exceeds ppool's ~30× early and 4–10× late". This rests on the plug-in χ̄_S ≈ ĝ_t (MSEgap_theory.md L302–303, "χ̄_S estimated by ĝ_t (sd 0.06–0.08)").
  - Early the ratio is robust to that sd: (0.1 − 0.62)² against (0.71 − 0.62)².
  - Late it is not: g − ĝ is 0.06–0.09 against an sd of 0.06–0.08, so the 4–10× could be about 1.
  - No decision rule uses it now, since (e) is dropped. Text finding C3.
- §8: not violated. Bar: none. Divergence: classified (L10).
- Verdict: PASS on premise, apart from the R-H6 issue below. That issue is about the constant's value, not a theory object misread.
R-H00: FAIL, through arm A.
- Arm A is meant to separate the gain's LEVEL from the derived ESTIMATOR (L23). Its reading: "with arm 2 → the estimator carries it".
- The arms separate at k = 50–100 (held-out ratio 1.24 / 1.90 at k = 70 / 100, s5). Arm 1's level there is not 0.41. Its energy-weighted g_t median is 0.7127 at k ≤ 100 and 0.626 at 100 < k ≤ 300 (bso_OH1_v4_mse/summary_v4.txt L32, L61; contract L19 "k ≤ 100 0.71, k 101–300 0.63"). 0.41 is only the k > 300 median (L67).
- ppool also uses one level per tensor, while A uses one global b1.
- So an A result "with arm 2" is equally explained by A's lower level in the separation window. It does not show that the estimator carries the gap, and the outcome cannot settle decision (1) in the direction it is meant to.
- Arms B and C have outcomes that change the decisions as stated:
  - B separates the direction from O4's scale at shared states, which bears on (3).
  - C separates windowed from per-step pooling late; T6 already covers it to k = 100.
- Seeds: one seed, paired to the logged arms at the same seed, batches and start, with seed 6 for "between". This is justified (L15): the paired gap is stable (+7.36 / +6.69, SE 0.34), and charter §3 allows one seed for a preliminary label. OK.
SIGN gate=MSEgap role=active rule=R-H00 verdict=FAIL by=active_admin:am2 contract_md5=7db557aca2642b96ab1c9fa25bea8051 runs=d41d8cd98f00b204e9800998ecf8427e items=R-H00,R-H0p
Row:
- R-H0a–c as proposer / Needed?: PASS. The block is present (L17–20). OH5 is reconciled, with A and C as its nearest analogues. OH1-r3 is superseded. R-H0b notes that T6 answers the window question to k = 100, and that both arms are cap-set in the separation window (91/99, 90/99). C3 is noted above.
- R-H5: PASS. Lookups are present (L39–40). B repeats arm 1 (mse_s5_a1). The difference is stated: the shadow plus state saves, with a read-only proof that every held-out point equals mse_s5_a1.json to k = 500, ≤ 1e-6 relative (L31). Why it can change the answer: shared states remove the trajectory confound.
- **R-H6: FAIL.**
  - Arm A's constant 0.41 is disclosed with its source (L23), but the arm's decision depends on its value (R-H6(c)).
  - It is not the measured level for the window the reading concerns: it is the k > 300 value, global rather than per tensor, while the gap forms at k = 50–100 at 0.63–0.71.
  - The interim rule allows an underived constant only when the decision does not depend on it. Here it does.
  - Required fix C1.
- R-H8: PASS.
  - Predictions are numbers per arm with probabilities (L23–25), all labelled fact-based.
  - Cost arithmetic checked:
    - A: 600 × 1081 × 1.51e8 = 9.79e13.
    - B: 500 × 1086 × 1.51e8 = 8.20e13.
    - One-step tests: 4 × 2 × 60 × 32 F = 1.54e4 F, i.e. 2.32e12.
    - C: 9.7e13.
    - Smokes: 2 × 20 × 1085 × 1.51e8 = 6.55e12.
    - Total 2.86e14 ≈ 2.9e14. Wall 600 × 3.1 s = 31 min on 3 lanes. Conditional seed 6 is +9.8e13. All OK.
- R-H10: PASS. Runs go through runq with a GATE; check_repro prints REPRO OK; 2 smokes of SMOKE = 20 come first; OUT_V4 is set to $SCRATCH/hn_logs/bso_MSEgap; the node needs the owner's yes (L22, L30–31, L37). Text fix C2 concerns C's gate and label.
- R-H13: PASS (L31).
- R-H14: PASS. The item is new; the method changed after the charter §6 step-back, which the owner was told of (L3, L6).
- R-S3: PASS. Three runs for three questions (level, direction vs scale, window), plus a conditional seed.
- Earlier findings checked against the diff:
  - am2 B1 (τ̂ drift error): moot, the readout was dropped (L7).
  - B2: moot, (e) was dropped (L8).
  - B3: fixed (L31 check_repro, smokes in cost).
  - tm rev 3 (Theorem 5 decides (e)'s first conjunct; one-step test at a shared state): adopted as B, with (e) dropped.
  - cm rev 3 (labels line): fixed (L33–34).
  - km2 rev 3 (R-H11 labels, OUT_V4, new code md5s): fixed (L30, L33–34).
  - The new code (ARMSET=gap, shadowc, save, bench/mse_gap_onestep.py) does not exist yet. The code audit and the theory master's R-H1b trace remain preconditions (L30). RUN lines: none yet; they come from the code note.
Findings for the author (one revision):
- C1 (blocking; R-H00, R-H6): make arm A's level the measured level of arm 1 where the gap forms. Two ways:
  - Arm 1's per-tensor phase medians (k ≤ 100, 101–300, > 300) from the logged gain fields, as a predetermined schedule. This is "the same levels without the per-step estimator". Cite its source lines.
  - Or justify from the logs that A's reading does not depend on the level within 0.41–0.71, for example a second constant at 0.71, costed.
  - Then restate A's reading: "with arm 2" means the level schedule does not carry the gap, so the per-step fluctuation or the per-tensor dispersion of the estimate does.
- C2 (text; R-H10): say which gate and RUN line arm C runs under. The signed oh1v4mse_a3_s5 is an OH1v4MSE RUN line pinned to that contract's YCONMD5 (fa272f21…), not MSEgap's. Also say where its SCORED line goes.
- C3 (text): label the R-H0a "30× early, 4–10× late" as a ĝ plug-in result. Its late value is within ĝ's sd (0.06–0.08), so "≈ 1–10×" late.
ROW: BLOCK
SIGN gate=MSEgap role=active rule=ROW verdict=BLOCK by=active_admin:am2 contract_md5=7db557aca2642b96ab1c9fa25bea8051 items=R-H00,R-H6
RUN: none yet (from the code note after the code audit)
CONSOLIDATED: PENDING (theory, closed, knowledge: no SIGN on 7db557ac… at HEAD 85d522e; active BLOCKS on C1)

# active_admin:am2 (signing fork; not the author), full round on MSEgap rev 5, 2026-11-30
RULES_AT: 1a605cf HEAD: e71f0c8 FRAME_DIFF: read (SWARM_SETUP +1 line, §0c: fresh instances and incoming coordinators take the failure cases; no change to R-H0p or the active row)
RULINGS:
- BEST_STEP L191 (§8): "Anything about more than one step or about the final loss." Obeyed: every end-loss prediction is fact-based (L11, L24–26).
- BEST_STEP L23 (§1): "No distributional form (no Gaussian) is assumed. No per-mode trust levels." Obeyed. Every arm uses one scalar gain per tensor; A's schedule is per tensor, not per direction (L11).
- BEST_STEP L21 (§1): "no partial sum is a result." Obeyed. ppool is a named stand-in; g*_W is PENDING with nothing resting on it (L19).
- BEST_STEP L9/L19 (the only cap is the edge of R): obeyed. The cap is set at 0.999·ρ̂₃₂, labelled an estimate, with class L/U kept and non-finite values classified (L11).
CONTRACT: bs_optimizer/active/inbox/2026-11-30_1436_active-admin_OH1v4-MSE-gain-gap-rev5.md
DECISION: (1) whether OH1 v5's MSE leg may build on the derived pooled gain; (2) drop oh1v4mse_a1_s7 / a2_s7 and do not run oh1v4mse_a3_s5; (3) whether a design task on the gain's target under the step map (g*_W, once merged) or on O4's scale under a noisy memory is opened.
AUTHOR: active_admin:am2-proposer (fork)
QUOTE: bs_optimizer/active/inbox/2026-11-30_1436_active-admin_OH1v4-MSE-gain-gap-rev5.md | C: window lag alone.** ppool with a fixed window T = 10
R-H0p (adversarial, whole contract):
- A's gain schedule: the readings are logged per-tensor phase medians of ppool's g, used as a fixed predetermined level and named "level schedule without the estimator" (L24). It is not called χ. Source checked: bso_OH1_v4_mse/summary_v4.txt L10–11 header "ppool per tensor (medians over the phase; ESTIMATES, plug-in)" with column g; rows L12–31 cover k ≤ 100 (e.g. emb 0.22, pos 0.6251, b0.q 0.02806, hb 0.6412), and L41–60 and L70–89 cover the later phases. The k ≤ 100 phase median covers the separation window k 50–100 (C1 resolved). OK.
- B:
  - O4's η* has its order-1 value cited from ESTIMATORS E11 (present, theory/ESTIMATORS.md:122, [exact for Φ₁]), not measured.
  - The line optimum is a real-loss computation on the 256 pool (seed 6065). It is disjoint from the 1024 scoring pool (seed 16065): mse_s5_a1.log L4–6 "overlap between the two pools 0".
  - Steps are capped at 0.999·ρ̂₃₂(u), labelled an estimate. OK.
- g*_W is PENDING in theory/inbox and nothing rests on it (L19, L25). OK.
- The R-H0a ratio is labelled a ĝ plug-in, "≈ 30× early, ≈ 1–10× late" (C3 resolved). OK.
- The η medians match: 0.0138 vs 0.0417 (recomputed from mse_s5_a{1,2}.json diag, k > 300: 0.013844, 0.041704; 30 points each).
- T6 numbers are labelled "indicated by a 1-seed timing run" (L9, L20). OK.
- §8: no claim made. Bar: none. Divergence: classified.
- **C is misdescribed as "window lag alone" (L26).**
  - ppool's window is T = min(T*, n) per tensor (oh1.py:312). The logged T* spans about 6–460 by tensor and phase: k ≤ 100 emb 142.9, pos 101.5, b0.q 223.6, hb 9.7 (summary L12–15); k > 300 emb 456.7, pos 201.5, hb 6.6 (L70–89).
  - A fixed T = 10 therefore shortens most tensors' windows by roughly 10–45× and lengthens some (hb).
  - That changes the estimator's sd √(v_pool/T) and its clip bias ½√(v_pool/T), which is upward and is itself one of the candidate causes (MEMORY_GAIN Theorem 3(iii); contract rev 2–3 (c)), together with the lag.
  - So C does not isolate the lag. Treating it as "lag alone" misstates what the arm changes, so its outcome cannot be read as the lag cause. This is a design-of-ablation finding, routed under R-H00 and R-H6 below.
- Verdict: R-H0p PASS on the theory's objects; the flaw in C is carried under R-H00 and R-H6.
R-H00: FAIL.
- C has no reading rule (L26 gives only a prediction, "between or with arm 1 (70%)"). By construction its outcome mixes a lag reduction with larger estimator noise and clip bias, so no outcome attributes the gap to the lag. Its run (9.8e13 flops, a lane) has no stated decision value.
- A and B have reading rules that bear on decisions (1) and (3). OK.
- Decision (2) is OK: a3_s5 is dropped, with three confounded differences named (L8).
- Seeds OK (L16).
SIGN gate=MSEgap role=active rule=R-H00 verdict=FAIL by=active_admin:am2 contract_md5=dbefbfe35bfcf47f9c23cd4c90b4c07c runs=d41d8cd98f00b204e9800998ecf8427e items=R-H00,R-H0p
Row:
- R-H0a–c as proposer / Needed?: PASS (L18–21). E11 has been added; g*_W is PENDING; OH5 is reconciled with A as its analogue.
- R-H5: PASS (L36–37). "Tried before" is extended (g = 0.1 arms, arm 1's trajectory replayed by B, OH5, OH1-r3).
- **R-H6: FAIL.** C's T = 10 is a disclosed interim constant (L31), but the arm's reading depends on its value (R-H6(c)): T sets both the lag and the noise and clip bias, and nothing in the contract derives or justifies 10 against the logged T*. A's schedule is measured, with its source, so A PASSES R-H6. B's shadow is disclosed, so B PASSES.
- R-H8: PASS on form. Predictions per arm are numbers with probabilities (L24–26), all fact-based. Cost arithmetic checked:
  - A, C: 600 × 1081 × 1.51e8 = 9.79e13 each.
  - B: 8.20e13 + 2.3e12.
  - Smokes: 3 × 20 × 1085 × 1.51e8 = 9.83e12.
  - Total 2.90e14; ~31 min on 3 lanes (600 × 3.1 s); +9.8e13 per conditional s6 arm.
- R-H10: PASS. Gate MSEgap, one lane each via runq, OUT_V4 per arm ($SCRATCH/hn_logs/bso_MSEgap_<arm>), check_repro REPRO OK, 3 smokes of SMOKE = 20, B's read-only proof, and the owner's yes for the node (L23, L30, L34). C2 resolved: own label and gate, a3_s5 not run.
- R-H13: PASS (L30).
- R-H14: PASS. New item.
- R-S3: PASS on count (3 runs, 3 questions), but see R-H00 on C's value.
- Round-4 findings checked against the diff:
  - am2 C1: resolved (A schedule, values checked).
  - am2 C2: resolved (own RUN label, gate, OUT_V4; a3_s5 dropped).
  - am2 C3: resolved.
  - tm 1–3 (A level; B line search disjoint and E11 cited; C replaces a3_s5): resolved as written. tm 3's C replacement is the subject of finding D1.
  - km2 1–5 and labels: resolved (L6–9, L31).
  - cm 1–3: resolved (labels; Tried before extended).
- Code (gain=sched, shadowc, save, Tfix, mse_gap_onestep.py, schedule files) does not exist yet. The code audit and theory R-H1b trace are preconditions (L29). The trace should also check that the const path's bias correction mh = ea/(1 − b1^t) (oh1.py:455) with a per-phase b1 has no effect at phase switches (b1^t ≈ 0 for t ≥ 100 at b1 ≤ 0.8; at k ≤ 100, b1 = 1 − g ∈ 0.36–0.97 by tensor, e.g. b0.q g 0.028, so b1^t is not negligible early for low-g tensors: state it).
- RUN: none yet (from the code note after the code audit).
Findings for the author (one revision):
- D1 (blocking; R-H00, R-H6): C must change only the lag, or be dropped. Options:
  - (a) Keep arm 1's own window T = min(T*, n) and remove the lag with the logged per-tensor lag term (−(T+1)/2·ġ, MEMORY_GAIN Theorem 3(iv), first order, labelled). This keeps the estimator's sd and clip bias as in arm 1.
  - (b) Keep T = 10, but state from the logged v_pool and T the predicted change in sd and clip bias per phase, and add a reading rule. The rule says C reads "lag" only where that change is below the factor-2 precision, and "not resolved" otherwise.
  - (c) Drop C. Rev 2–3 found the lag term small against the gap (g − ĝ 0.05–0.09 vs g − 0.1), so record that as the lag's account (fact-based, plug-in) and save 9.8e13 flops.
  - In every case give C a reading rule.
- D2 (text): A's reading "with arm 2 → per-step fluctuation or per-tensor dispersion" should say that A also sets a fixed level from step 1, while ppool's early window is short (n < T*). It should also state the early bias-correction point above for low-g tensors.
ROW: BLOCK
SIGN gate=MSEgap role=active rule=ROW verdict=BLOCK by=active_admin:am2 contract_md5=dbefbfe35bfcf47f9c23cd4c90b4c07c items=R-H00,R-H6
CONSOLIDATED: PENDING (theory, closed, knowledge: no SIGN on dbefbfe3… at HEAD e71f0c8; active BLOCKS on D1)

# active_admin:am2 (signing fork; not the author), confirmation round on MSEgap rev 5.1 (SWARM_SETUP §2a, check not hunt), 2026-11-30
RULES_AT: 1a605cf HEAD: 2e9774b FRAME_DIFF: read (no change to R-H0p or the active row since e71f0c8)
RULINGS: unchanged from the rev 5 block: §8 L191 obeyed, L23 obeyed, L21 obeyed, and L9/L19 obeyed (the cap is the edge of R at 0.999·ρ̂₃₂, labelled).
CONTRACT: bs_optimizer/active/inbox/2026-11-30_1442_active-admin_OH1v4-MSE-gain-gap-rev5.1.md
DECISION: (1) whether OH1 v5's MSE leg may build on the derived pooled gain; (2) drop oh1v4mse_a1_s7 / a2_s7 and do not run oh1v4mse_a3_s5; (3) whether a design task on the gain's target under the step map (g*_W, once merged) or on O4's scale under a noisy memory is opened.
AUTHOR: active_admin:am2-proposer (fork)
QUOTE: bs_optimizer/active/inbox/2026-11-30_1442_active-admin_OH1v4-MSE-gain-gap-rev5.1.md | Arm C DROPPED
R-H0p (whole rev 5.1): PASS. Every reading is unchanged from rev 5 except the following.
- The window lag is now recorded as not carrying the gap "on the logged lag bias (MEMORY_GAIN Theorem 3(iv), plug-in), preliminary". It is labelled plug-in and preliminary, not called a theory result. See text finding E1.
- A's schedule source is now the per-step field. Checked: mse_s5_a1.json res[0].info.steps_log (600 entries) carries gain.<tensor> with schema "g" (info.schema.gain). Unweighted block medians: k 51–100 0.706 (s5) and 0.643 (s6). That is consistent with the stated energy-weighted deviation (s6 0.569 vs the phase value 0.70).
- The bias correction is stated, with no claim about the theory.
R-H00: PASS.
- Without C, A and B still serve the decisions: A answers level vs the estimator's fluctuation and dispersion, for (1); B answers direction vs O4 scale at shared states, for (1) and (3).
- Decision (2) now rests on the recorded lag account. That account has two logged indications below the 0.2–0.6 gap: lag bias < 0.04, and g − ĝ_t 0.05–0.09 (rev 2–3).
- Effort is reduced to two lanes.
SIGN gate=MSEgap role=active rule=R-H00 verdict=PASS by=active_admin:am2 contract_md5=c8c90794d2c7d437a50ff3c42ef194c6 runs=d41d8cd98f00b204e9800998ecf8427e items=R-H00,R-H0p
Row (confirmation against the diff from rev 5):
- D1: resolved by dropping C. The reason is recorded (L6). C's cost, RUN label, OUT_V4 and Tfix code are removed (L34, L39), and the diff shows no other reference to C.
- km2's arm A fixes: resolved.
  - A uses 50-step blocks from the per-step field.
  - The deviations are stated (s6 k 51–100 0.569 vs 0.70; s5 ±0.10 within k 101–300).
  - The script bench/mse_gap_sched.py is named, with its md5 at commit.
  - RUNS L19 is labelled CE.
- D2: resolved. It is stated, and it is a code-trace item (t is the memory's own step count; a block change in b1 does not reset it).
- R-H6: PASS. A's schedule is measured, with its source; B's shadow is disclosed.
- R-H8: PASS. Cost arithmetic checked: A 600 × 1081 × 1.51e8 = 9.79e13; B 8.20e13 + 2.3e12; smokes 2 × 20 × 1085 × 1.51e8 = 6.55e12; total 1.89e14 ≈ 1.9e14; ~31 min on 2 lanes; +9.8e13 per conditional s6 arm.
- R-H10: PASS. Gate MSEgap, check_repro REPRO OK, 2 smokes, B's read-only proof, and the owner's yes for the node.
- R-H0a–c, R-H5, R-H13, R-H14, R-S3: PASS, unchanged from rev 5. Two runs for two questions.
- RUN: none yet. RUN lines come from the code note after the code audit and the theory R-H1b trace.
Finding for the author (text, non-blocking):
- E1: the lag account uses Theorem 3(iv)'s first-order lag. The contract's own R-H0b records that the drift condition fails on MSE (ε-bounds met on 0% of tensor-steps), so label the < 0.04 as first order and indicative, and cite the second logged indication (g − ĝ_t 0.05–0.09) beside it.
ROW: PASS
SIGN gate=MSEgap role=active rule=ROW verdict=PASS by=active_admin:am2 contract_md5=c8c90794d2c7d437a50ff3c42ef194c6 items=R-H0a,R-H0b,R-H0c,R-H5,R-H6,R-H8,R-H10,R-H13,R-H14,R-S3
CONSOLIDATED: PENDING (closed, knowledge: no SIGN on c8c90794… at HEAD 2e9774b; theory: R-H0a PARTLY_ANSWERED and ROW PASS by tm on c8c90794…, present in MSEgap_theory.md but not committed)

# active_admin:am2 (signing fork; not the author), round on MSEgap rev 5.2 (arm A in substance; text fixes confirmed), 2026-11-30
RULES_AT: 1a605cf HEAD: 6874afa FRAME_DIFF: read (no frame change since 2e9774b)
RULINGS: unchanged from the rev 5 block: §8 L191 obeyed; L23 obeyed (one scalar gain per tensor); L21 obeyed; L9/L19 obeyed (cap = edge of R at 0.999·ρ̂₃₂, labelled).
CONTRACT: bs_optimizer/active/inbox/2026-11-30_1445_active-admin_OH1v4-MSE-gain-gap-rev5.2.md
DECISION: (1) whether OH1 v5's MSE leg may build on the derived pooled gain; (2) drop oh1v4mse_a1_s7 / a2_s7 and do not run oh1v4mse_a3_s5; (3) whether a design task on the gain's target under the step map (g*_W) or on O4's scale under a noisy memory is opened.
AUTHOR: active_admin:am2-proposer (fork)
QUOTE: bs_optimizer/active/inbox/2026-11-30_1445_active-admin_OH1v4-MSE-gain-gap-rev5.2.md | A then differs from arm 1 only in where g comes from
R-H0p (whole rev 5.2): PASS.
- Arm A's scheduled g is named a logged level of arm 1's ppool estimate, a stand-in for M3's gain, not χ_k, applied as a predetermined input.
- The lag account is labelled "[first order, MEMORY_GAIN Theorem 3(iv)]; plug-in, preliminary; indicative only, since the drift condition fails on MSE", and its p95 is stated (0.241 / 0.213). It says the lag can carry a share on a minority of tensor-steps. Nothing is called theory beyond its mark.
- No §8 claim, no bar.
- The cap is labelled an estimate.
R-H00 and R-H6 on arm A, in substance: PASS.
- What arm A changes. bench/oh1.py (md5 e45a02ca…, unchanged) L459–471 is the Kalman path: prior = ea + Tr, ν = gp − prior, then the branch on gain. ppool's init is L308–310 (n = 0 → g = 1). A new `sched` branch beside L470 that sets χ from the schedule gives arm A the same prior, transport, innovation and update as arm 1. Only the source of χ differs: the logged block median of arm 1's own g, against ppool_gain's per-step value.
- A against arm 1 therefore isolates the gain level schedule from the estimator's per-step fluctuation and per-tensor dispersion within blocks, which is what the reading needs.
- A against arm 2 (const path L450–455: an EMA on the same transported prior, χ = 1 − b1, plus the bias correction ea/(1 − b1^t)) differs in the level and in the bias correction. The bias correction matters only for b1^t not small, i.e. the first few steps at g = 0.1 (0.9^t < 0.05 after t ≈ 29). So the "with arm 2 ≤ 6 / with arm 1 ≥ 9" reading at 600 steps, a factor-2 placement, is not decided by it.
- g = 0 is now defined (no division, no floor): it holds the transported prior. This removes the 0/0 of rev 5.1 (km2 N4: b0.q 29/50 and b0.k 36/50 steps at 0 in s5 k 51–100).
- R-H6 interim rule: the schedule is a measured input whose source is the logs: mse_s{5,6}_a1.json steps_log gain.<tensor> field g, with input md5s a0bf2041…, 18d2a1a1… and the script and schedule files' md5s at commit. It is not an underived constant. B's shadow is disclosed. PASS.
- Decision (1) is still served by A, and (1) and (3) by B. The reading is decisive at the factor-2 placement. PASS.
SIGN gate=MSEgap role=active rule=R-H00 verdict=PASS by=active_admin:am2 contract_md5=090e6bf1b5dbd359a3621ebb8bed9a23 runs=d41d8cd98f00b204e9800998ecf8427e items=R-H00,R-H0p
Row:
- The code-trace item names file and lines: oh1.py L458–471 (Kalman path), the new branch at L470, L308–310 (init g = 1). The trace checks that the sched branch is ppool's update with χ = the schedule, that g = 0 is defined, and that the logged g equals the schedule exactly. Shadow L450–455, η* per O4 and the line-search set stay in the R-H1b list (L37). PASS.
- Cost: unchanged from rev 5.1 (L39–40). A 9.79e13, B 8.20e13 + 2.3e12, smokes 6.55e12; total 1.89e14; ~31 min on 2 lanes; +9.8e13 per conditional s6 arm. PASS.
- Text fixes confirmed:
  - Lag median and p95, with the [first order] and indicative label: L9–10 (E1 resolved).
  - RUNS L19 "CE, on the bso.py re-implementation, transport bug flagged": L45.
  - Input-json md5s listed: L31.
  - L12 history annotated "(superseded by rev 5.1: C dropped)": L15.
  - The rev 5.1 bias-correction item is moot and replaced.
- R-H0a–c, R-H5, R-H8, R-H10, R-H13, R-H14, R-S3: PASS, unchanged from rev 5.1. Gate MSEgap; check_repro REPRO OK; 2 smokes; B's read-only proof; the owner's yes for the node. RUN: none yet; RUN lines come from the code note after the code audit and the theory trace.
Finding for the author (text, non-blocking):
- E2: g*_W was merged into theory/MEMORY_GAIN.md §10 as Theorem 5W (f7ce376), but the contract still says "g*_W PENDING" (L45) and "(g*_W, once merged)" (L19). Update the citation. Nothing in the method rests on it.
ROW: PASS
SIGN gate=MSEgap role=active rule=ROW verdict=PASS by=active_admin:am2 contract_md5=090e6bf1b5dbd359a3621ebb8bed9a23 items=R-H0a,R-H0b,R-H0c,R-H5,R-H6,R-H8,R-H10,R-H13,R-H14,R-S3
CONSOLIDATED: PENDING (theory, closed, knowledge: no SIGN on 090e6bf1… at HEAD 6874afa)
CARRY-TO-RUN-NOTE: MSEgap rev 5.2 (090e6bf1…), for the RUN-line note, no contract text change: (a) cite g*_W as MEMORY_GAIN §10 Theorem 5W (merged f7ce376), not "PENDING" (tm; am2 E2); (b) arm A k 1–50: the block median of g differs from the ν²-weighted mean by 0.06–0.12 on 13 tensors carrying 77% of the energy (tm) — either label that gap in the run note and the reading of A at k ≤ 50, or put the ν²-weighted mean in the schedule file the code reads (bench/mse_gap_sched_s{5,6}.json, md5 at commit), stated in the code note. by=active_admin:am2
CARRY-TO-RUN-NOTE: (continued, km2's non-blocking text notes on rev 5.2, MSEgap_knowledge.md Round 5.2 items 1–3) (c) bench/mse_gap_sched.py reads g as res[0].info.steps_log[k].gain[<tensor>][GF_PP.index("g")] (oh1.py L154; index 9), never a hard-coded position; (d) add to arm A's stated deviations: s5 k 51–100 sets b0.q and b0.k to g = 0 on all 50 steps, while arm 1's per-step g was non-zero on 21/50 (mean 0.0072) and 14/50 (mean 0.0040) steps; (e) context: at s5 b0.q, b0.k stay at block medians 0.027–0.040 for k 101–600 (s6 0.11–0.67), so A holds these memories nearly fixed for most of seed 5, as arm 1 did. by=active_admin:am2

# active_admin:am2, consolidation check on MSEgap rev 5.2 (md5 090e6bf1…), HEAD 49dfcdc, 2026-11-30
CONTRACT: bs_optimizer/active/inbox/2026-11-30_1445_active-admin_OH1v4-MSE-gain-gap-rev5.2.md
- Theory: last SIGN lines are `SIGN gate=MSEgap role=theory rule=R-H0a verdict=PARTLY_ANSWERED` and `rule=ROW verdict=PASS`, both by=theory_admin:tm with contract_md5=090e6bf1…, committed in c3551b7. MSEgap_theory.md L808 and L810. OK.
- Closed: `SIGN gate=MSEgap role=closed rule=R-H0c verdict=NOT_DONE_BEFORE` and `rule=ROW verdict=PASS`, both by=closed_admin:cm with contract_md5=090e6bf1…, committed in 0ca191b. MSEgap_closed.md L381 and L383. OK.
- Active: R-H00 PASS and ROW PASS by=active_admin:am2 on 090e6bf1…, committed in 43670dd. OK.
- **Knowledge: not countable by the gate.** km2's verdict is PASS (R-H0b PARTLY_MEASURED, ROW PASS), committed in 49dfcdc, and the substance agrees with the other three notes. But its sign lines are the free-form `R-H0b: PARTLY_MEASURED SIGN by=knowledge_admin:km2` and `ROW: PASS SIGN by=knowledge_admin:km2` (MSEgap_knowledge.md L399–400). Every MSEgap knowledge round uses the same form (L96–97, L156–157, L203–204, L270–271, L318–319, L358–359).
  - These lines carry no gate=, role=, rule=, verdict=, contract_md5= or items= fields.
  - gate_check only counts column-0 lines matching `SIGN gate=<ID> role=<role> rule=<item> verdict=<V> by=<signer> contract_md5=<md5> … items=<ids>` (bench/gate_check.py L394 SIGN4; header L20, L32). km2's lines are not column-0 SIGN lines in that format.
  - So the gate sees no knowledge signature on 090e6bf1. Compare km's P7 lines (P7_knowledge.md L429, L431), which are in gate format.
CONSOLIDATED: PENDING (knowledge: km2's PASS on 090e6bf1… is committed but has no gate-format SIGN lines. km2 must append `SIGN gate=MSEgap role=knowledge rule=R-H0b verdict=PARTLY_MEASURED by=knowledge_admin:km2 contract_md5=090e6bf1b5dbd359a3621ebb8bed9a23 items=R-H0b` and `SIGN gate=MSEgap role=knowledge rule=ROW verdict=PASS by=knowledge_admin:km2 contract_md5=090e6bf1b5dbd359a3621ebb8bed9a23 items=R-H0b+,R-H2,R-H11,R-H12,R-H14,R-S1,R-S2`, a text-only re-sign, and commit. Then ALL_FOUR_PASS follows with no new round.)
Preconditions before GPU time: code for arms A and B written, code-audited, theory R-H1b trace; RUN lines from the code note; node needs the owner's yes.

# active_admin:am2, consolidation of MSEgap rev 5.2 (md5 090e6bf1…), HEAD e420730, 2026-11-30
RULES_AT: 1a605cf HEAD: e420730 FRAME_DIFF: read (no change to R-H0p or the active row)
CONTRACT: bs_optimizer/active/inbox/2026-11-30_1445_active-admin_OH1v4-MSE-gain-gap-rev5.2.md
DECISION: (1) whether OH1 v5's MSE leg may build on the derived pooled gain
AUTHOR: active_admin:am2-proposer (fork)
QUOTE: bs_optimizer/active/inbox/2026-11-30_1445_active-admin_OH1v4-MSE-gain-gap-rev5.2.md | applied through the Kalman path with χ = the scheduled g
- The DECISION line is a verbatim substring of the rev 5.2 contract (L18), at least 40 characters. It is found verbatim in MSEgap_theory.md, MSEgap_closed.md and MSEgap_knowledge.md (checked with gate_check's norm()). The earlier DECISION lines in this note paraphrased the contract; this one replaces them, since the gate reads the last DECISION line.
- The verdicts are those of the rev 5.2 round above, re-issued after this DECISION line: R-H00 PASS (arm A isolates level from estimator on ppool's own update path; B separates direction from O4 scale; decisions (1) and (3) served), ROW PASS (R-H6 schedule from logs with md5s; R-H8 cost 1.89e14; R-H10 gate, smokes, owner's yes).
R-H00: PASS
SIGN gate=MSEgap role=active rule=R-H00 verdict=PASS by=active_admin:am2 contract_md5=090e6bf1b5dbd359a3621ebb8bed9a23 runs=d41d8cd98f00b204e9800998ecf8427e items=R-H00,R-H0p
ROW: PASS
SIGN gate=MSEgap role=active rule=ROW verdict=PASS by=active_admin:am2 contract_md5=090e6bf1b5dbd359a3621ebb8bed9a23 items=R-H0a,R-H0b,R-H0c,R-H5,R-H6,R-H8,R-H10,R-H13,R-H14,R-S3
Consolidation, each role's last gate-format SIGN lines on 090e6bf1…, verified committed at HEAD e420730:
- theory: R-H0a PARTLY_ANSWERED and ROW PASS by theory_admin:tm (MSEgap_theory.md L808, L810; last commit of the note e420730). tm's IDENTITY/MERGE check lines were relabelled VOIDED-SIGN in e420730, so no indented or non-gate SIGN line remains for the gate to trip on.
- closed: R-H0c NOT_DONE_BEFORE and ROW PASS by closed_admin:cm (MSEgap_closed.md L381, L383; 0ca191b).
- knowledge: R-H0b PARTLY_MEASURED and ROW PASS by knowledge_admin:km2 (MSEgap_knowledge.md L409, L411; ed3daa3).
- active: R-H00 PASS and ROW PASS by active_admin:am2 (this block).
- All signers are the ROSTER-active ones (tm, cm, km2, am2). There is no conflict between the four notes. The non-blocking text items are carried in the CARRY-TO-RUN-NOTE lines above.
CONSOLIDATED: ALL_FOUR_PASS
SIGN gate=MSEgap role=active rule=CONSOLIDATED verdict=ALL_FOUR_PASS by=active_admin:am2 contract_md5=090e6bf1b5dbd359a3621ebb8bed9a23 items=R-H00
Preconditions before GPU time: code for arms A and B written, code-audited, theory R-H1b trace; RUN lines from the code note; node needs the owner's yes.

# active_admin:am2, RUN lines for MSEgap rev 5.2 (md5 090e6bf1…), after cam's CODE PASS (e8cf118) and the login-node CPU smokes, 2026-11-30
RULES_AT: 1a605cf HEAD: 2e19c9c FRAME_DIFF: read
- What changed in the frame since 1a605cf:
  - CHARTER appendix: "R is not the focus"; "Structural vs wording vs code"; node for P6 + P7; "Approval before the node"; "Smokes on the login node; nodes never idle"; "GPU time only for approved work that fills it"; "Do not optimize for one problem"; owner answers on Theorem 5W.
  - SWARM_SETUP: the matching rules.
- How the changes bear on this block:
  - The smokes ran on the login node on CPU, before any node request, as the new rule requires.
  - "Do not optimize for one problem" is carried below as a label.
  - No change to R-H0p or the active row.
CONTRACT: bs_optimizer/active/inbox/2026-11-30_1445_active-admin_OH1v4-MSE-gain-gap-rev5.2.md
DECISION: (1) whether OH1 v5's MSE leg may build on the derived pooled gain
AUTHOR: active_admin:am2-proposer (fork)
QUOTE: bs_optimizer/active/inbox/2026-11-30_1445_active-admin_OH1v4-MSE-gain-gap-rev5.2.md | applied through the Kalman path with χ = the scheduled g
RUN: msegap_A_s5 | ARMSET=gap ARMI=1 YSEEDS=5 SPS=3.19 YLOSS=mse OUT_V4=$SCRATCH/hn_logs/bso_MSEgap_A YCONMD5=090e6bf1b5dbd359a3621ebb8bed9a23 ./run_oh1.sh 600
RUN: msegap_B_s5 | ARMSET=gap ARMI=2 YSEEDS=5 SPS=3.19 YLOSS=mse OUT_V4=$SCRATCH/hn_logs/bso_MSEgap_B YCONMD5=090e6bf1b5dbd359a3621ebb8bed9a23 ./run_oh1.sh 600
SMOKE-CPU: A PASS $SCRATCH/hn_logs/held/MSEgap/smoke_cpu/coordA.log:13 "SMOKE-CPU A PASS (…/A_20261130_161927_547493)"; schedule check coordA.log:11 "140 tensor-steps ; logged g == schedule exactly (k = 2: 1): yes"
SMOKE-CPU: B PASS $SCRATCH/hn_logs/held/MSEgap/smoke_cpu/coordB.log:27 "SMOKE-CPU B PASS (…/B_20261130_161946_590699)"; replay coordB.log:16–17 "differences > 1e-06: 0" / "REPLAY OK"; one-step coordB.log:20, 22 "u1 reproduces the logged rho^24 0 rho^32 0 eta* 0 (rel) and the taken eta 0" at k = 4 and 8
Smoke verification (read by this fork, not taken from the coordinator's report):
- Both ran on login05 on CPU.
  - run_cpu_smoke.sh (md5 6d04cbae…) L19 sets "export CUDA_VISIBLE_DEVICES= YDEV=cpu OMP_NUM_THREADS=8 MKL_NUM_THREADS=8".
  - A.log and B.log SETTINGS lines print "dev cpu".
  - provenance.txt in both dirs: "host login05", "HEAD e8cf118 tree a8d76970…", rc=0.
- They ran the committed code. Provenance md5s equal the installed bench files at HEAD (bench tree a8d7697095071958036aa54d894c582c66a1a51c = cam's BENCH_TREE):
  - oh1.py 7a18b61a…
  - mse_gap_onestep.py 192f12ab…
  - mse_gap_sched_s5.json 94e6d68f…
- Scope: these smokes are code-path checks on a tiny model (SETTINGS "T=8 O=256 D=16 blocks=2 B=4", K = 8 / 10). They show the schedule is applied exactly and that the replay and one-step path are read-only and exact. They do not check bench-size timing. Each RUN line also runs its own 20-step GPU smoke and gapcheck inside the wrapper first, and stops on failure (run_oh1.sh L254–255, per cam's note).
RUN lines against the signed rev 5.2:
- msegap_A_s5 = arm A (ARMI=1, gain=sched, the s5 schedule).
- msegap_B_s5 = arm B (ARMI=2, replay of arm 1 + shadowc, saves 60/100/300/500, kstop 500).
- Both runs: MSE, seed 5, YCONMD5 = the rev 5.2 md5, and OUT_V4 per arm as contract L30 says.
- No arm C, no a3_s5, no seed-6 line (seed 6 is conditional on "between" and needs its own line).
- runs md5, computed with gate_check's rule (sorted (label, norm(command)), "%s | %s" joined by newlines): 9740587e7d3673f8df750264398ea924, equal to cam's CODE SIGN.
CARRY-TO-RUN-NOTE items, honoured or listed:
- (a) Theorem 5W: cite g*_W as theory/MEMORY_GAIN.md §10 Theorem 5W (f7ce376) in every write-up of these runs, not "PENDING". No code depends on it, and reading g*_W at B's states is allowed now that it is merged.
- (b) k 1–50 weighted mean: honoured in code. The schedule file's block 1 is "nu2-weighted mean of arm 1's g over k 3-50 (CARRY-TO-RUN-NOTE (b)); blocks 2-12: median" (coordA.log:8; mse_gap_sched_s5.json 94e6d68f…). The k 1–2 steps keep ppool's disclosed init g = 1.
- (c) GF_PP index: honoured in code. mse_gap_sched.py (f50b3c26…) L63 uses GF.index("g") with GF = res[0].info.schema.gain.
- (d) and (e) go in the RUN-line note: s5 k 51–100 sets b0.q and b0.k to g = 0 on all 50 steps, where arm 1 was non-zero on 21/50 and 14/50 steps (means 0.0072, 0.0040); A holds those two memories nearly fixed for most of s5, as arm 1 did.
RUN-line note:
- Cost (contract L39, unchanged):
  - A: 600 × ~1082 F × 1.51e8 ≈ 9.8e13 flops.
  - B: 500 steps ≈ 8.2e13, plus one-step tests ≈ 2.3e12.
  - Each RUN line's in-wrapper 20-step GPU smoke ≈ 3.3e12.
  - Total ≈ 1.9e14.
- Wall: ~32 min for A and ~27 min for B at 3.19 s/step (timeout 2871 s + 215 s for the smoke, cam's trace), on 2 lanes.
- Labels: "1 seed, preliminary, single-problem (the one synthetic teacher-sequence MSE bench; CHARTER 2026-11-30 'Do not optimize for one problem')"; end losses are fact-based, not theory (§8 L191).
- OUT_V4: $SCRATCH/hn_logs/bso_MSEgap_A and $SCRATCH/hn_logs/bso_MSEgap_B, new folders; the wrapper refuses a non-empty one.
- Node: only with the owner's yes, in a lane plan that fills the GPUs (CHARTER appendix). The 2026-11-30 ~15:25 approval for P6 + P7 lets MSEgap use idle lanes of that node only within its approved time.
R-H00: PASS
SIGN gate=MSEgap role=active rule=R-H00 verdict=PASS by=active_admin:am2 contract_md5=090e6bf1b5dbd359a3621ebb8bed9a23 runs=9740587e7d3673f8df750264398ea924 items=R-H00,R-H0p
ROW: PASS
SIGN gate=MSEgap role=active rule=ROW verdict=PASS by=active_admin:am2 contract_md5=090e6bf1b5dbd359a3621ebb8bed9a23 items=R-H0a,R-H0b,R-H0c,R-H5,R-H6,R-H8,R-H10,R-H13,R-H14,R-S3
CONSOLIDATED: ALL_FOUR_PASS
SIGN gate=MSEgap role=active rule=CONSOLIDATED verdict=ALL_FOUR_PASS by=active_admin:am2 contract_md5=090e6bf1b5dbd359a3621ebb8bed9a23 items=R-H00
