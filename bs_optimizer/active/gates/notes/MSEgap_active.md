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
