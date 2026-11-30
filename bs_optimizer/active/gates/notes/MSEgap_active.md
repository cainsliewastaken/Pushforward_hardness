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
