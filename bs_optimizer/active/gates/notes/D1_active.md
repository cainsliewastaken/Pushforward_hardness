# D1 — active admin note (am3, signing fork; not the author), 2026-11-30
RULES_AT: 1708912 HEAD: 7e83b13 FRAME_DIFF: read
(Frame diff 1708912..7e83b13: CHARTER appendix only — "One login node for the whole swarm" (5bef1fe), "Login-GPU runs as a class" (8783a8a), D6 rev 4 / "never drop a task because its contract is hard to write" (0276c76), two-blocks step-back only for loops (6faf59b). None changes the active row's items; R-H10 reads the login-GPU class rule.)

RULINGS (BEST_STEP, verbatim; obey/not):
- L9 "The only cap is the edge of $R$. There is no ball, damping, radius, fraction or trust level" — obeyed: L27 "every η and the s_A grid capped at it; never \"inside R\"", ρ̂₃₂ "labelled estimate, not checked along Muon's direction"; r_lin "reported, never a cap".
- L21 "No damping value, radius or fraction as an input." — obeyed: η*_B, η*_m, η*_D are O4 scales computed from the state (L11), not input fractions.
- L23 "No distributional form (no Gaussian) is assumed." — obeyed: SEs by paired per-sequence delta method and disjoint quarters (L13, L15), no distributional model.
- L191 (§8) "Anything about more than one step or about the final loss." — obeyed: L2 "no reading attributes the end-loss gap (L191; at most a facts-based account)"; "One step only; nothing about the end loss".

CONTRACT: bs_optimizer/active/inbox/2026-11-30_1700_active-admin_D1-o4-scale-on-muon-rev1.1.md
DECISION: whether a Muon-direction design derives its scale by O4
AUTHOR: active_admin:am3-proposer (fork)
QUOTE: bs_optimizer/active/inbox/2026-11-30_1700_active-admin_D1-o4-scale-on-muon-rev1.1.md | 3. (b-mem) route to memory if R(η*_D) > 0.5 and R(η*_m) < 0.5 at ≥ 2. 4. (b-op) if R(η*_m) > 0.5 and R(η*_B) < 0.5 at ≥ 2.
Verified: md5 a2a132ad57530bc0ad17f82d9961bddf at HEAD 7e83b13 (committed 7e83b13).

## Active row
- R-H0p: PASS. Readings in BEST_STEP terms: u is Muon's actual composite step (L8); η*_B = −m^Mu·u/(uᵀG_B u), η*_m = −m^Mu·u/(uᵀG_D u), η*_D = −g_D·u/(uᵀG_D u) are O4 order-1 scales (exact for Φ₁) from different estimates, η*_D "set-D Φ₁ reference, a stand-in" (L11); m^Mu "[stand-in for Theorem 10's conditional-mean gradient ḡ; M-a fixed-β, not the theory's prior]" (L9) — no estimator taken for the theory's quantity. ĉ² = 1 − ê_c labelled as overstating cos²_G with "Q's bias has unknown sign" (L12, L15); CG 250→1000 change "a self-consistency spread, not an error bound" (L15). The one-step split is not attributed to the 600-step gap (L2). No bar: Muon/SOAP compared as numbers, branches route the next design or theory statement. The cap is the edge of R by a labelled estimate; non-finite loss classified "left R or unclassified", INVESTIGATE when η ≤ ρ̂₃₂/2 (L40; CHARTER L390). Readout (2) is "Same step index, different trajectories, labelled so" (L15).
- R-H00: PASS. Decisions (L6): (1) "whether a Muon-direction design derives its scale by O4 (+0.48–0.72× SOAP/step; DSCOUT L16)" and (2) whether D2's missing polar statement (DSCOUT L27 checked: "needs a statement first (theory/inbox: e.g. the polar map linearised about m …)") is drafted next. Plausible outcomes change both (branches (a)/(b-mem)/(b-op)/(c) and (op-Mu)/(same)). Precision "factor 2 in R and in Q, read only outside 2 SE; η to ±10%" (L17) matches a route-or-not decision. Effort small: one script, saved states, ≈6e13 flops.
- R-H0a–c / Needed?: PASS. Block present (L19–22). R-H0a names what theory decides (O4 for Φ₁, E11, E9, cap, §8) and what not (polar map: no statement; η* vs s_A along Muon; ĉ² values). R-H0b cites MF3 (checked: knowledge/muon/FACTS.md L223 "CE −0.1462 (se 0.0097, 3/3 …)"), MF2 preliminary, F20, F16/F3, F21 with labels, and the search. R-H0c: Tb, D3, R9/R11, C-entries.
- R-H5: PASS. Lookups L45–50. Duplication in active/: Tb (signed, not run) reads Muon's s = 1 decrease split by parameter group at the same states; D1 reads O4 scale vs line optimum and E11 direction quality for the whole step — shared states, different quantities (L22). D3 is the SOAP twin with the same readout (L13 "as D3 rev 3 L7–L8"); D1 reuses its code when signed (L28); no duplicate measurement.
- R-H6: PASS. Statements cited (O4 L102, E9, E10, E11 L122–143, BEST_STEP L9/L19/L191); facts MF3, MF2, F20, F21, KG1, KG2; constants disclosed and interim (thresholds 0.5, factor 2, 2 SE, 1e-4 nats from KG1, ≥5 of 6, residual ≤ 0.1, 10%); seeds 6–7 only on (a)/(op-Mu) (L49). Branches have explicit precedence ending "6. Otherwise (u)" (L14) and "5. Otherwise (u2)" (L16); ratios R and Q carry SE_R, SE_Q; rule (1)'s "≥ 2" over 3 late states (k 500, 540, 580) is satisfiable with one unresolvable state.
- R-H8: PASS. Predictions numeric with probabilities (L31–32). Cost checked: (1) ≈ 9.2e3 F × 1.51e8 ≈ 1.4e12; (2) 4 × 9.5e4 F × 1.51e8 ≈ 5.7e13 (= Tb's 3.6e12 × 4 × 4); total ≈ 6e13 flops, 6e13 × 5.6e-12 s ≈ 5.6 min compute, ≈ 20 min wall (L35–37). "Why" question stated (L2).
- R-H10: PASS. Login-GPU lane under CHARTER "Login-GPU runs as a class", coordinator-scheduled, ≈ 20 min ≤ ~1 h (L37); CPU smoke first `env CUDA_VISIBLE_DEVICES= YDEV=cpu` (L40); RUN PLAN with pass and stop markers; one login node (no node elsewhere named).
- R-H13: PASS. `d1_repro` runs the lane check_repro (`REPRO OK`) and replays 150 → 160 against state_00160 (L40); states exist and md5 prefixes match (f6ff4d45, 4e756b89, d96052fb, ee55b7be, 8347bc1c, 45cbe4f5 checked); bench/muon_replay.py md5 26b90140 checked.
- R-H14: PASS. New item, child of DSCOUT; no move.
- R-S3: PASS. One script, one lane, four labels.

## Findings for the author (all WORDING; none blocks)
- W1: rule (1) branch 2's "ΔL_F(η*_B) ≥ ΔL_F(1) at ≥ 5 of all 6 states" is a sign count without SE; print each state's difference and its paired SE (as D3's carried W2).
- W2: branch 4 "(b-op)" names no route; say it routes to an operator item (the G_B share), as D3 rev 3 does.
- W3: branch (a) leads to a training-stage contract; carry D3's condition that it must state how it avoids F17's result (one-step optimum, higher end loss).
- W4: L9 cites muon.py "L36–37"; the lines are L35 (`momentum.lerp_(grad, 1 - beta)`) and L36 (`update = grad.lerp_(momentum, beta)`).
- RUN lines: none yet; they come from the code note (`bench/d1_scale.py`, new).

R-H00: PASS
SIGN gate=D1 role=active rule=R-H00 verdict=PASS by=active_admin:am3 contract_md5=a2a132ad57530bc0ad17f82d9961bddf runs=d41d8cd98f00b204e9800998ecf8427e items=R-H00,R-H0p
ROW: PASS
SIGN gate=D1 role=active rule=ROW verdict=PASS by=active_admin:am3 contract_md5=a2a132ad57530bc0ad17f82d9961bddf items=R-H0a,R-H0b,R-H0c,R-H5,R-H6,R-H8,R-H10,R-H13,R-H14,R-S3
CONSOLIDATED: PENDING (theory tm4, closed cm, knowledge km2)

## Delta round, rev 2 (active row; signer active_admin:am3, a non-writer fork), 2026-11-30
RULES_AT: 1708912 HEAD: c880caa FRAME_DIFF: read (CHARTER appendix: one login node; login-GPU runs as a class; never drop for drafting; step-back only for loops; "Reading the theory, and workers as forks"; "Structural changes after a pass" fc80909; SWARM_SETUP §0c)
CONTRACT: bs_optimizer/active/inbox/2026-11-30_1705_active-admin_D1-o4-scale-on-muon-rev2.md
DECISION: whether a Muon-direction design derives its scale by O4
AUTHOR: active_admin:am3-proposer (fork)
R-H0p (whole of rev 2): PASS. Readings checked: L6 "No reading attributes the end-loss gap (L191; at most a facts-based account)"; L15 "m^Mu [stand-in for Theorem 10's conditional-mean ḡ; M-a fixed-β, not the theory's prior]"; L68 "ρ̂₃₂ ... a labelled estimate ... never 'inside R'"; L34 "Same step index on **different trajectories** (not shared states), labelled so"; L25 "It is a spread, not a bound, on f = δ₀/D"; L36 "This is a spread-based band, not an error bound". No bar, no fraction, no Gaussian, no per-mode trust level, no §8 claim as theory.
R-H00 (delta): PASS. Decision (2) is now keyed on Q_op (L37–42), each operator against its own memory on block μ, which is what decision (2) asks (L11). Cost restated L83–85: 12 CG solves × 1000 iterations × ≈95 F ≈ 1.1e6 F × 1.51e8 ≈ 1.7e14 flops (checked); ×5.6e-12 s/flop ≈ 950 s ≈ 16 min compute, 35 min wall. In proportion: free login-GPU lane, small decision set (one training-stage contract; one theory draft).
R-H0a–c (proposer check) and Needed? block: PASS (L45–58; (H1) for g_D exact on CE, E9 for m^X, L48).
R-H5: PASS (Lookups L108–113; Tb and D3 overlap stated, L56–58).
R-H6: PASS (O4, E11 item 2 with ḡ := P_μm^X, E9; facts MF3, F20).
R-H8: PASS (numeric predictions L72–80; cost in flops and wall; why question L2–4).
R-H10: PASS. L86 "Runs in the login-GPU lane (CHARTER "Login-GPU runs as a class"), scheduled by the coordinator", ≤ ~1 h; CPU smoke first (L90).
R-H13: PASS (L91 d1_repro: check_repro REPRO OK plus replay 150→160).
R-H14: PASS (new item). R-S3: PASS with a WORDING note (W5).
Earlier active findings W1–W4: applied (L26 end; L31; L29; L15 muon.py L35–36).
Branch order: rule (1) L27–33 ends "Otherwise (u)"; rule (2) L37–42 ends "Otherwise (u2)"; SE_R and SE_Q defined (L26, L34).
WORDING W5 (R-S3, non-blocking): 8 of the 12 solves (d_m^{full} and d_ref, both optimizers, both k) are record-only (L24) and carry about two thirds of the 1.7e14 flops. State in one line why each record column is kept (the composite answers cm's "beside the composite"; SOAP's d_ref at 1000 iterations re-solves F20's corner at 250, so say which label it changes) or drop the SOAP composite, which for SOAP equals the full-model d_m.
WORDING W6 (for tm4's area; flagged, not judged here): G_μ = P_μG_DP_μ (L19) drops cross-block coupling; label it "[truncation: block restriction, cross-block G dropped]" next to d_m^X.
ROW: PASS
R-H00: PASS
SIGN gate=D1 role=active rule=R-H00 verdict=PASS by=active_admin:am3 contract_md5=71156becbf2375f5e3ca253bc60a0457 runs=d41d8cd98f00b204e9800998ecf8427e items=R-H00,R-H0p
SIGN gate=D1 role=active rule=ROW verdict=PASS by=active_admin:am3 contract_md5=71156becbf2375f5e3ca253bc60a0457 items=R-H0a,R-H0b,R-H0c,R-H5,R-H6,R-H8,R-H10,R-H13,R-H14,R-S3
CARRIED: 71156becbf2375f5e3ca253bc60a0457 roles=knowledge | km2 ROW PASS on a2a132ad; rev 2's only STRUCTURAL change (CHANGES 1: readout (2) → Q_op on block μ against each optimizer's own memory, record columns, cost) relies on no new fact, estimates no quantity measured in knowledge/ (c²_op along either optimizer is unmeasured, L54), and adds no fact to trace; the cost lines follow km2's own FL1 convention (km2 W1–W3, WORDING). The SOAP d_ref re-solve was already in rev 1.1, which km2 passed.
CONSOLIDATED: PENDING (theory tm4, closed cm deltas on 71156bec)

## Consolidation, D1 rev 2 (active_admin:am3 consolidator fork, not the proposer; 2026-11-30)
RULES_AT: 1708912 HEAD: 819b734 FRAME_DIFF: read (CHARTER appendix and SWARM_SETUP §0c since 1708912: one login node; login-GPU runs as a class; D6 rev 4 / no drop; step-back only for loops; workers as forks; structural changes after a pass, CARRIED lines)
CONTRACT: bs_optimizer/active/inbox/2026-11-30_1705_active-admin_D1-o4-scale-on-muon-rev2.md
DECISION: whether a Muon-direction design derives its scale by O4
- Rows on 71156becbf2375f5e3ca253bc60a0457: theory tm4 ROW PASS (D1_theory.md L109–110, "S1 resolved", no new STRUCTURAL); closed cm ROW PASS (D1_closed.md L114–115, "No new STRUCTURAL"); active am3 ROW PASS (this note L60–63); knowledge CARRIED (L64, km2 ROW PASS on a2a132ad). No STRUCTURAL finding is open in any row. The DECISION quote above is a verbatim substring of rev 2 (1 occurrence) and appears in all four notes (theory L5, closed L111, knowledge L32, active L12/L45).
- tm4 W4 judged WORDING (code-audit item), not STRUCTURAL: the contract's object is the memory projected onto range(G_μ) (rev 2 L20, L48 "the E9 projection makes (H1) hold"; Q_op is defined against −G_μ⁺P_μm^X, L34–41). G_μ⁺ already annihilates null(G_D) ∩ span(μ), so the projector exists only to make (H1) hold for E11's cosine. Removing the μ-restriction of E9's scale direction θ_S (S = {emb, pos, o, w2, c2}, not in span(μ); D1_theory.md L75) would remove a non-null component, i.e. the code would compute a different object from the one stated. The fix (omit that term; print the fraction of |P_μm^X|² it would remove) implements the stated object and changes no reading, rule or branch. A code that keeps the term fails R-H1 at code audit.
- Format defect, not edited here (notes are append-only; script fix is the coordinator's job, cm reported it): D1_closed.md L47–55 (commit 903dfdb, cm's round-1 block on a2a132ad) holds unrendered placeholders ({sq}, {C}, {dec}, {K % …}) in its QUOTE/DECISION/SIGN lines; gate_check refuses that note until fixed. The round-1 verdict there was FAIL on a superseded md5 and does not bear on this consolidation.
CONSOLIDATED: ALL_FOUR_PASS
SIGN gate=D1 role=active rule=CONSOLIDATED verdict=ALL_FOUR_PASS by=active_admin:am3 contract_md5=71156becbf2375f5e3ca253bc60a0457 items=R-H00
CARRY-TO-RUN-NOTE (WORDING, applied in the RUN-line note or the next structural revision; none blocks):
1. tm4 W3 / am3 W6: label the block restriction "[truncation: steps restricted to block μ; cross-block G terms and the aux group dropped]" (G_μ = P_μ G_D P_μ).
2. tm4 W4 (code audit, R-H1): block projector = removal of null(G_D) ∩ span(μ) only; omit E9's θ_S scale-direction term (not in span(μ)); print the fraction of |P_μm^X|² that term would remove, per optimizer and k.
3. tm4 W5 (code audit): print (H2) |P_range P_μm^X| > 0 and (H3) (P_μu_X)ᵀG_μ(P_μu_X) > 0 per optimizer and k.
4. cm W5: label rule (2)'s readings "own states, 1 seed, preliminary, not a closure of D2/R9" (optional free control: Muon's polar map on SOAP's memory at SOAP's state).
5. cm W6: L57, MF3 meets R9's first trigger.
6. cm W7: cite F20 corners c/d, P7 item 2's k = 500 solve (RUNS L447) and Tb's r_μ for the record solves.
7. cm W8: the four-solve gate belongs under CHANGES item 1.
8. cm W9: label c²_op and d_m "[truncation: order 1, R dropped]".
9. am3 W5 (R-S3): 8 of the 12 CG solves are record-only (~2/3 of the cost): justify each in the RUN-line note or drop the SOAP composite record.
10. R-H1b trace owed at code audit for new bench/d1_scale.py (tm4, D1_theory.md L96): (i) m^Mu after g_{k+1}, t = k+1; (ii) u = θ_{k+1} − θ_k of the replayed composite step, P_μ = the Muon group (Tb's mask precondition); (iii) the block projector as item 2; (iv) stepgap.cg called with iters=1000 and snaps 64/250/1000 (default iters=250, bench/stepgap.py L94); Φ₁(d_ref) printed per iteration count.
11. GPU: login-GPU lane (CHARTER "Login-GPU runs as a class"), coordinator-scheduled, on the swarm's one login node; CPU smoke on login05 first; ~1.7e14 flops, ~35 min.

## Active row, delta on rev 2.6 (am3 signer fork, 2026-11-30; adoption of E12)
RULES_AT: 1708912 HEAD: cd747be FRAME_DIFF: read (CHARTER appendix through "derive, don't recombine" and "structural changes after a pass")
CONTRACT: bs_optimizer/active/inbox/2026-11-30_1810_active-admin_D1-o4-scale-on-muon-rev2.6.md
DECISION: whether a Muon-direction design derives its scale by O4
- R-H0p: PASS on the whole revision. Checked: "No reading attributes the end-loss gap (L191; at most a facts-based account)" (L5); m^Mu "[stand-in for Theorem 10's conditional-mean ḡ; M-a fixed-β, not the theory's prior]"; ρ̂₃₂ "a labelled estimate of the edge of R"; Q_op "a labelled readout only" with "Same step index on different trajectories"; no bar. Muon appears as a reference whose operator is measured (CHARTER "derive, don't recombine" (2): a test of a theory piece, the M-op reference points for DERIV), not as a design.
- R-H00: PASS. Rule (1): same structural changes as D3 rev 3.6 (CHANGES 2.6 a–d); branch (a)'s "not resolved negative (mean(N) > −2 SE(N))" can only add states; "resolved negative" is reported and "does not count", feeding step 1's (u) with the printed reason. Rule (2): unchanged in decision (CHANGES 2.6 e: "no decision changes"); outcomes (u2), (op-Mu) → D2 drafted, (op-SOAP), (same) each state what happens next. Precision factor 2 in R and Q_op, η ±10% → r_max = √0.1. Note (not a finding): with 4 quarters (3 dof) rule (2) may often end (u2) (tm4 predicts 40%); that outcome is stated and costs no further run.
- R-H8: PASS. Cost restated and unchanged by the adoption: ≈1.7e14 flops, ≈35 min wall (Cost section). WORDING carried (am3 W5, rev 2): 8 of 12 CG solves are record-only (~2/3 of the cost).
- R-H10: PASS. "Runs in the login-GPU lane (CHARTER \"Login-GPU runs as a class\"), scheduled by the coordinator"; ≈35 min ≤ ~1 h; CPU smoke first (RUN PLAN 1).
- R-H13: PASS (d1_repro: lane check_repro and replay 150→160). R-H14: PASS. R-S3: PASS.
- R-H0a–c, R-H5, R-H6: PASS; Needed? block and Lookups present.
ROW: PASS
SIGN gate=D1 role=active rule=R-H00 verdict=PASS by=active_admin:am3 contract_md5=62a588cb2c9641e18a9623e25661e0c6 items=R-H00,R-H0p
SIGN gate=D1 role=active rule=ROW verdict=PASS by=active_admin:am3 contract_md5=62a588cb2c9641e18a9623e25661e0c6 items=R-H0a,R-H0b,R-H0c,R-H5,R-H6,R-H8,R-H10,R-H13,R-H14,R-S3
CARRIED: 62a588cb2c9641e18a9623e25661e0c6 roles=closed,knowledge | closed cm (PASS 71156bec) and knowledge (km2 PASS a2a132ad, carried to 71156bec): revs 2.1–2.6 changed only the count/contrast rules (Z, band, five-point, per-quarter V, E12 adoption; theory area) and branch (a)'s test (active area); no repeat/closure/history change, no new or re-measured fact (MF3, F20 states and md5s unchanged)
CONSOLIDATED: PENDING (theory tm5 delta on 62a588cb)

## Consolidation, rev 2.6 (active_admin:am3, consolidator fork; not the proposer), 2026-11-30
RULES_AT: 1708912 HEAD: e6e3b5e FRAME_DIFF: read (CHARTER appendix entries since 1708912: one login node, Login-GPU runs as a class, D6 rev 4/no drop, step-back only for loops, structural changes after a pass (CARRIED), workers as forks, derive don't recombine; SWARM_SETUP §0c pipeline)
CONTRACT: bs_optimizer/active/inbox/2026-11-30_1810_active-admin_D1-o4-scale-on-muon-rev2.6.md
DECISION: whether a Muon-direction design derives its scale by O4
- Rows standing on 62a588cb: theory tm5 ROW PASS (D1_theory.md, Round on rev 2.6; findings W1–W5 all WORDING, "none blocks"); active am3 ROW PASS (this note, L99–L101); closed cm and knowledge km2 by CARRIED (L102: revs 2.1–2.6 changed only the count/contrast rules, which are theory-area; no fact relied on, no repeat/closure/history touched). No STRUCTURAL finding open in any row.
CONSOLIDATED: ALL_FOUR_PASS
SIGN gate=D1 role=active rule=CONSOLIDATED verdict=ALL_FOUR_PASS by=active_admin:am3 contract_md5=62a588cb2c9641e18a9623e25661e0c6 items=R-H00
CARRY-TO-RUN-NOTE (apply at the RUN-line note or the next structural revision; none blocks):
1. tm5 W1: the effort line gets its reason ("small: ≈ 35 min wall on one login-GPU lane, saved states, no training").
2. tm5 W2: label the c²_op point estimate as the quarter mean, "[stand-in: 256-sequence quarter G]".
3. tm5 W3 (CODE-AUDIT): contract L120 / code must use r_max = √0.1 ≈ 0.316 (L28), not "r_η > 0.3".
4. tm5 W4 (CODE-AUDIT): per counted "below", print whether the s_A-grid shape over the band on A is concave, convex or monotone (E12 Scope).
5. tm5 W5: keep the older predictions (L85–L92) as record; add tm5's rev 2.6 prediction.
6. CODE: count and contrast rules from the shared module bench_measerr (theory/ESTIMATORS.md E12 with tm5's C1–C4: per-quantity per-unit SE, clipped-spacing weights, crossed variance exact, 3-dof convention 1.43 at 90%), imported, not re-implemented.
7. CODE: print per state and optimizer c²_op on block μ with its operator flop cost (FL1 method), labelled "different trajectories".
8. CODE: R-H1b theory-to-code trace of L115–L121 before any GPU run (theory master), plus the code audit (cam).
9. LANE: login-GPU lane (CHARTER "Login-GPU runs as a class"), coordinator-scheduled; ≈ 1.7e14 flops, ≈ 35 min.
CODE-WORKER NOTE: the staged `$SCRATCH/hn_logs/held/D1/code/` (rev 2) is updated to rev 2.6 in a NEW folder `code_r26/` (leave `code/` unchanged), importing bench_measerr from D3's `$SCRATCH/hn_logs/held/D3/code_r33/`.

## RUN lines for rev 2.6 (active_admin:am3 fork, 2026-11-30, after install a97b558, bench tree 53124774…)
RULES_AT: 1708912 HEAD: 79324d2 FRAME_DIFF: read (CHARTER appendix through 6c6bc7d; none changes these lines)
Install check: bench/d1_scale.py 5227b20f2ef8e00ba321a21f090f6f4a and bench/run_d1.sh 72efc54e434c1c72af90b689452c19c8 at a97b558 equal the staged held/D1/code_r26b/ files; cam's delta on code_r26b: "CODE: PASS" (D1_code.md, latest section).
RUN: d1_repro | YLOSS=ce YSEED=5 YDEV=cuda YMODE=repro YOUT=$SCRATCH/hn_logs/bso_D1/d1_repro ./run_d1.sh
RUN: d1_scale | YLOSS=ce YSEED=5 YDEV=cuda YMODE=scale YOUT=$SCRATCH/hn_logs/bso_D1/d1_scale ./run_d1.sh
RUN: d1_ehat | YLOSS=ce YSEED=5 YDEV=cuda YMODE=ehat YOUT=$SCRATCH/hn_logs/bso_D1/d1_ehat ./run_d1.sh
PLAN: d1_repro > d1_scale > d1_ehat
PASSMARK: d1_repro | D1 OK
PASSMARK: d1_scale | D1 OK
PASSMARK: d1_ehat | D1 OK
runs md5 by gate_check's rule: 958f423bcd604b08fa57512c5b25d40c.
RUN NOTE (carry items that bear on the runs):
- Lane: login-GPU lane on the swarm's one login node (CHARTER "Login-GPU runs as a class"), coordinator-scheduled; ≈ 1.7e14 flops, ≈ 35 min wall in all; labels in order, each only after the previous ended with "D1 OK" (wrapper rule: scale/ehat require the repro provenance to end "D1 OK" with the same d1_scale.py md5).
- Rules per theory/ESTIMATORS.md E12 (inline in d1_scale.py, as audited): rule (1) three-point/five-point band, r_max = √0.1 ≈ 0.316; rule (2) per-quarter paired V₂/V_½, 3 dof (2 SE ≈ 1.43 at 90%), Q_op a readout; c²_op printed with its operator flop cost, labelled "different trajectories".
- Labels: Muon memory a stand-in; caps ρ̂₃₂ "cap-set, may have left R", never "inside R"; 1 seed, CE, one bench, preliminary; no attribution to the end-loss gap (§8 L191). D1 is held for M-op per DERIV rev 1.9 for its operator readings; the per-state outputs are records for M-op.
- Open WORDING carried to the write-up: tm5 W1–W5, cm W5–W9, km2 W1–W3 (D1_active.md L112 list).
R-H00 RUN-CALL: PASS — lines match the signed rev 2.6 (three modes, CE, seed 5), the installed code is cam's passed code_r26b, cost and lane as signed.
SIGN gate=D1 role=active rule=R-H00 verdict=PASS by=active_admin:am3 contract_md5=62a588cb2c9641e18a9623e25661e0c6 runs=958f423bcd604b08fa57512c5b25d40c items=R-H00

## R-H00 RUN-CALL on the RUN block above (active_admin:am4 fork, 2026-11-30; independent check of am3's block)
RULES_AT: 7d8eaea HEAD: 1787875 FRAME_DIFF: none
SUPERSEDES: am3 SIGN in this block (signed after am3's retirement at aaa1c03)
Checked: (1) installed bench/d1_scale.py md5 5227b20f2ef8e00ba321a21f090f6f4a, bench/run_d1.sh 72efc54e434c1c72af90b689452c19c8 (mode 755) = cam's passed code_r26b; cam's SIGN at the installed tree (D1_code.md, uncommitted section): CODE PASS, bench_tree 531247743e81420f19b256587e5993bd40eff5e7, runs 958f423bcd604b08fa57512c5b25d40c. (2) No bench_measerr dependency: d1_scale.py imports only yardstick_seq, stepgap, series, rootR, bso (L77–81); E12 rules are an audited inline copy (L371; cam fix 4: the swap to the shared module is a later code change with its own audits), so the missing held/D3/code_r33 does not block D1. (3) The three RUN lines above equal the code note's set; runs md5 by gate_check.run_lines/runs_md5 on this note and on D1_code.md: 958f423bcd604b08fa57512c5b25d40c (both). (4) Contract md5 62a588cb2c9641e18a9623e25661e0c6 = last CONTRACT and CONSOLIDATED ALL_FOUR_PASS. (5) RUN PLAN against contract L103–113: am3's PLAN omits item 1 (d1_smoke_cpu) and names only the wrapper's "D1 OK"; the PLAN below restores the contract order and markers (no RUN-line change; runs md5 unchanged).
PLAN: d1_smoke_cpu (login CPU, env CUDA_VISIBLE_DEVICES= YDEV=cpu, θ_150; pass: D1 SMOKE OK; SCORED line + RUNS row before the GPU labels) -> d1_repro (pass: REPRO OK, D1 REPRO OK, then wrapper D1 OK | stop: REPLAY DOES NOT REPRODUCE, INVESTIGATE, ABORT, PROVENANCE CHANGED, exit ≠ 0) -> d1_scale (pass: D1 SCALE OK, D1 OK | stop: INVESTIGATE, ABORT, PROVENANCE CHANGED, exit ≠ 0) -> d1_ehat (pass: D1 EHAT OK, D1 OK | stop: INVESTIGATE, ABORT, PROVENANCE CHANGED, exit ≠ 0). Wrapper prints D1 OK only after exit 0 and an unchanged provenance (run_d1.sh L79–82); scale/ehat refuse to start unless the repro provenance ends D1 OK with the same d1_scale.py md5 (L67–71).
Gate format note for the coordinator: D1_code.md committed L71 is a column-0 prose "SIGN after install …" line that gate_check reads as a malformed SIGN (cam's own note says so); reword it (format fix) before the gate is run.
R-H00 RUN-CALL: PASS — RUN lines match the signed rev 2.6 RUN PLAN (CE, seed 5, three GPU modes after the CPU smoke), the installed code is cam's passed code at the signed tree, lane and cost as signed (≈ 1.7e14 flops, ≈ 35 min, login-GPU class).
SIGN gate=D1 role=active rule=R-H00 verdict=PASS by=active_admin:am4 contract_md5=62a588cb2c9641e18a9623e25661e0c6 runs=958f423bcd604b08fa57512c5b25d40c items=R-H00
QUOTE: bs_optimizer/active/inbox/2026-11-30_1810_active-admin_D1-o4-scale-on-muon-rev2.6.md | RUN PLAN (RUN lines come from the code note; order fixed in code)
QUOTE: bs_optimizer/active/inbox/2026-11-30_1810_active-admin_D1-o4-scale-on-muon-rev2.6.md | with table (2), the record columns, Φ₁ per iteration count, f̂, and the branch

## v6 RUN PLAN and am4 re-signs (active_admin:am4 fork, 2026-11-30; gate v6 rev4 installed 258390b, gate_check ae51ac1b)
RULES_AT: 7d8eaea HEAD: 5732f1e FRAME_DIFF: none
Why: under v6 the runs digest includes every column-0 PLAN/PASSMARK/PLANLOG line, and the gate reads the LAST PLAN line split on ">"; my earlier prose PLAN line (with "->" and markers in parentheses) does not parse as labels. The plan below is the v6 form; it is the last PLAN line. d1_smoke_cpu is a login-CPU step with no RUN line, so it is not a planned label: it runs before d1_repro is queued, with its SCORED line and RUNS row written then (contract RUN PLAN item 1; SWARM_SETUP §0c smokes on the login node). PASSMARK is "D1 OK", the wrapper's whole final line, printed only after exit 0 and an unchanged provenance (run_d1.sh L79–82); D1 REPRO/SCALE/EHAT OK lines carry trailing text, so they are not whole-line marks. Stop markers per contract L109–112 (INVESTIGATE, REPLAY DOES NOT REPRODUCE, non-finite) and the wrapper's ABORT/PROVENANCE CHANGED are printed by the code.
PLAN: d1_repro > d1_scale > d1_ehat
PASSMARK: d1_repro | D1 OK
PASSMARK: d1_scale | D1 OK
PASSMARK: d1_ehat | D1 OK
Re-signs: v6 refuses a note whose counted SIGNs carry two signer names; am3's ROW and CONSOLIDATED on 62a588cb (L101, L111, committed before its retirement) are re-signed here by am4. Basis: contract md5 62a588cb2c9641e18a9623e25661e0c6 unchanged; no frame change since 7d8eaea; R-H0p re-read on the contract's L2–40: stand-ins named (m^Mu, m^SOAP, η*_D, G truncation), ρ̂₃₂ a labelled estimate and cap-set steps never "inside R", single problem, one step only, no end-loss attribution (§8 L191) — premise sound. R-H00: decisions (1) and (2) named, precision p = 0.1 on η, effort small (≈ 35 min login GPU). R-H0a–c, R-H5 (Lookups), R-H6 (DESIGN O4, E9, E11, E12), R-H8, R-H10 (runq, login-GPU class, smoke first), R-H13 (d1_repro), R-H14, R-S3: as am3's committed row, unchanged text. Rows: theory tm5 PASS on 62a588cb (D1_theory.md); closed cm (71156bec) and knowledge km2 (a2a132ad) carried by CARRIED L102 (roles=closed,knowledge), which these SIGNs follow.
R-H00 RUN-CALL: PASS — the RUN lines and this v6 plan are the contract's RUN PLAN items 2–4; the installed code is cam's passed code_r26b at 53124774.
SIGN gate=D1 role=active rule=R-H00 verdict=PASS by=active_admin:am4 contract_md5=62a588cb2c9641e18a9623e25661e0c6 runs=bcec6e9bfb4da818ac03b484faabbdcb items=R-H00,R-H0p
SIGN gate=D1 role=active rule=ROW verdict=PASS by=active_admin:am4 contract_md5=62a588cb2c9641e18a9623e25661e0c6 items=R-H0a,R-H0b,R-H0c,R-H5,R-H6,R-H8,R-H10,R-H13,R-H14,R-S3
SIGN gate=D1 role=active rule=CONSOLIDATED verdict=ALL_FOUR_PASS by=active_admin:am4 contract_md5=62a588cb2c9641e18a9623e25661e0c6 items=R-H00

RE-SIGN (gate v6 rev7 carried= form; active_admin:am4, 2026-11-30, prepared at repo HEAD 1dc72c0): same verdicts and items as the last am4 SIGNs on this note's current contract, re-written by rev7 node/sign.py with carried= matching the note's last CARRIED line; no audit content changed.
SIGN gate=D1 role=active rule=R-H00 verdict=PASS by=active_admin:am4 contract_md5=62a588cb2c9641e18a9623e25661e0c6 runs=bcec6e9bfb4da818ac03b484faabbdcb carried=closed,knowledge items=R-H00,R-H0p
SIGN gate=D1 role=active rule=ROW verdict=PASS by=active_admin:am4 contract_md5=62a588cb2c9641e18a9623e25661e0c6 carried=closed,knowledge items=R-H0a,R-H0b,R-H0c,R-H5,R-H6,R-H8,R-H10,R-H13,R-H14,R-S3
SIGN gate=D1 role=active rule=CONSOLIDATED verdict=ALL_FOUR_PASS by=active_admin:am4 contract_md5=62a588cb2c9641e18a9623e25661e0c6 carried=closed,knowledge items=R-H00

## Rev 2.7 (contract revision; active_admin:am4-proposer, fork of the active expert, GATE: D1, 2026-12-01)
RULES_AT: 66e622a HEAD: 8c2a6e0 FRAME_DIFF: read (CHARTER appendix 2026-12-01, ca437b7 and def7b26: PS11, administrators commit own notes, D1 unsigned GPU diagnostic, GPU node need not be empty; none changes the active row)
CONTRACT: bs_optimizer/active/inbox/2026-12-01_1243_active-admin_D1-o4-scale-on-muon-rev2.7.md
DECISION: whether a Muon-direction design derives its scale by O4
AUTHOR: active_admin:am4-proposer (fork)
What changed (contract CHANGES rev 2.7): L79 "Sets and flags" only, per theory's decision (D1_theory.md L434–L460, fb06096): reference trajectory (POOL, replay 150 → 160, muon_step) at TF32 on, the setting that wrote the P6 states; D, A, F and all readouts at TF32 off (KG2); setting logged per phase; POOL md5 718b0b1ba5c9ac500396aa6699f3d693 pinned, stop marker POOL MD5 MISMATCH. L77, L106, L112, the question, arms, rules, cost unchanged. Basis labelled: the 2026-12-01 GPU replay diagnostic is 1 seed, unsigned, not a gated measurement.
Classification (CHARTER L419, SWARM_SETUP §0c "Structural vs wording vs code"): STRUCTURAL in the theory and code areas only. Re-audit: theory (delta check of the new L79 against D1_theory.md L434–L460) and code (delta audit of the d1_scale.py change, tm5's code items (1)–(3) at D1_theory.md L458). Carry: closed and knowledge (no repeat, closure, history, fact or measured value changes). Active: the active row is re-signed on the new md5 by an active signer fork other than this author (the CARRIED line below binds only through that SIGN, gate_check L817–L833).
CARRIED: 41ee190f68f8c6aa795a3842546ca5af roles=closed,knowledge | rev 2.7 changes only how the reference trajectory is computed (TF32 on for POOL, replay, muon_step; pool md5 pin and stop marker), theory and code areas; no repeat, closure, history, fact or measured value touched for closed or knowledge
RUN lines: kept, unchanged (labels and commands as above; runs digest bcec6e9bfb4da818ac03b484faabbdcb unchanged). Before the rerun, the existing outputs of attempt 2 block the same RUN line (run_d1.sh L17, L19 refuse an existing YOUT and provenance): the launching active administrator renames $SCRATCH/hn_logs/bso_D1/d1_repro, d1_repro_provenance.txt and d1_repro.log to *.stopped2 first (as S5COMMON's .stopped1).
Prediction (theory tm5, fb06096), written before the run: d1_repro replay 150 → 160 max|diff| 0 (bitwise) at TF32 on, 90%. Mark: held if max|diff| ≤ 1e-6 abs and D1 REPRO OK then D1 OK; missed otherwise or on POOL MD5 MISMATCH.
Runs, after the code change passes cam's delta audit and is installed (R-H7: d1_scale and d1_ehat stay stopped until d1_repro passes bitwise):
- d1_repro: `GATE=D1 RUNQ_LOCK=<lane lock> ./runq.sh d1_repro env YLOSS=ce YSEED=5 YDEV=cuda YMODE=repro YOUT=$SCRATCH/hn_logs/bso_D1/d1_repro ./run_d1.sh`; login-GPU class (CHARTER "Login-GPU runs as a class"), the swarm's one GPU node, never login05; wall ≈ 14 s plus check_repro (attempt 2: DONE 14s); GPU memory 0.11 GB max allocated (attempt 2 log); a shared GPU does not slow it materially (small, seconds; CHARTER L432 as changed def7b26).
- d1_scale, then d1_ehat: same form with YMODE=scale / ehat and YOUT .../d1_scale, .../d1_ehat; login-GPU class, same node; ≈ 1.7e14 flops, ≈ 35 min wall for both (contract Cost; estimate); GPU memory not measured (G products on 1024 sequences; d1_repro's 0.11 GB is not a guide). A busy GPU would slow these (compute-bound CG and products): put them on a node whose GPU is free enough (CHARTER L432, def7b26), queued behind no other heavy job.

## Rev 2.7 active row (active_admin:am4, active expert fork, GATE: D1, 2026-12-01; not the author, who is active_admin:am4-proposer)
RULES_AT: 66e622a HEAD: 7db941e FRAME_DIFF: read (CHARTER appendix 2026-12-01: GPU node need not be empty (def7b26); PS11, administrators commit own notes, D1 unsigned GPU diagnostic (ca437b7); SWARM_SETUP §0 lean entries; gate v6 rev7 installed 6699a9e). None changes the active row.
Contract: bs_optimizer/active/inbox/2026-12-01_1243_active-admin_D1-o4-scale-on-muon-rev2.7.md, md5 41ee190f68f8c6aa795a3842546ca5af (verified, committed 7db941e).
RULINGS touched: BEST_STEP §8 L191 (one step only; no end-loss attribution: contract L6, unchanged); L9/L19 (cap = edge of R; ρ̂₃₂ a labelled estimate, cap-set steps never "inside R": unchanged rev 2.6 text).
- Diff against rev 2.6 (62a588cb), read line by line: L1 title (adds the rev 2.7 author and its reason), L6 RULES_AT/HEAD, L79–L84 "Sets and flags (rev 2.7)", L98 tm5's d1_repro prediction, L119 new stop marker `POOL MD5 MISMATCH`, L131 and L133 Lookups (theory section; the two scored d1_repro attempts), CHANGES (rev 2.7). The brief's three areas plus L1, L6, L119, L131, L133: L1, L6, L131 and L133 are wording; L119 is part of CHANGES 1 (the pin and its stop marker). Question, arms, rules (1)–(2), the other predictions, cost and the RUN lines are unchanged. No undeclared change.
- R-H0p on the whole revision: L79–L84 split the reference trajectory (POOL, replay 150 → 160, muon_step) at TF32 on, the setting that wrote the P6 states, from D1's own sets and readouts at TF32 off (KG2). This makes d_k Muon's step along MF3's trajectory (R-H1 object identity), as D1_theory.md L434–L460 (fb06096) decides. No tolerance and no regeneration; bitwise ≤ 1e-6 abs kept (L77, L106). No theory object is made a design option, no estimate is called R, no ranking. Premise sound.
- Classification and CARRIED (CHARTER L410, L419; SWARM_SETUP §0c): STRUCTURAL (how the reference object is computed, plus a stop condition), touching theory (object identity, the prediction) and code (d1_scale.py: flag per phase, pool md5 assert). Closed: no repeat of finished work. d1_repro is the same signed RUN line rerun after a stop whose cause is found and MISS-ROUTED (D1_theory.md L459), and what differs is stated with why it changes the answer (L84, L133). No closure, hold or history move. Knowledge: no fact changes; KG2 (TF32 off for readouts) is kept; the diagnostic's numbers enter only as a labelled basis ("not a gated measurement, no fact", L84) of theory's decision. So CARRIED roles=closed,knowledge (L179) is allowed by the written rule, and binds through these SIGNs (gate_check L817–L833).
- WORDING, non-blocking, routed to knowledge: the unsigned 2026-12-01 replay diagnostic (`held/D1/diag_replay/gpu_replay_2026-12-01.log`, login06) has no knowledge/RUNS.md row. Charter §7 asks for a row for every run of any kind, so the knowledge administrator adds one (label, log, key numbers 0.364 / 0, "not used as a fact; basis of D1 rev 2.7 L79").
- Prediction (L98; note L181): tm5's, written before the run (fb06096 precedes any rerun; d1_repro attempt 3 has not run). Number: 0 bitwise, 90%. Mark: held if max|diff| ≤ 1e-6 abs and D1 REPRO OK then D1 OK; missed otherwise or on POOL MD5 MISMATCH. PASS (R-H8).
- Diagnostic label: "1 seed, seed 5, CE, login06; not a gated measurement, no fact" (L84). PASS.
- RUN lines: unchanged (L127–L133 of this note). sign.py computes runs=bcec6e9bfb4da818ac03b484faabbdcb, the same digest as on 62a588cb. Renaming attempt 2's outputs to *.stopped2 before the rerun (L180) is a launch step, not a RUN-line change. PASS.
- Cost and node class (L182–L184): d1_repro ≈ 14 s, 0.11 GB, login-GPU class, the one GPU node, never login05. d1_scale + d1_ehat ≈ 1.7e14 flops, ≈ 35 min, login-GPU class, on a GPU free enough not to slow them (CHARTER def7b26). R-H7 order: d1_scale and d1_ehat wait for cam's delta PASS, install and a bitwise d1_repro. PASS (R-H10). R-H13: check_repro before d1_repro, as the RUN NOTE says.
- Row: R-H00 PASS (decisions unchanged; the change is what makes decision (1)'s object the right one). R-H0a–c PASS (Needed? block unchanged; theory decision cited). R-H5 PASS (Lookups updated, L131, L133). R-H6 PASS (no new constant; the md5 pin is a measured identity, not a tuned value). R-H8 PASS. R-H10 PASS. R-H13 PASS. R-H14 PASS (same item, new content). R-S3 PASS.
CONSOLIDATED on 41ee190f: WAITS. It needs the theory row (tm5 delta check of L79 against D1_theory.md L434–L460, SIGN on 41ee190f) and the code delta audit of the d1_scale.py change (cam, items (1)–(3) at D1_theory.md L458). Closed and knowledge carry by the CARRIED line above.
SIGN gate=D1 role=active rule=R-H00 verdict=PASS by=active_admin:am4 contract_md5=41ee190f68f8c6aa795a3842546ca5af runs=bcec6e9bfb4da818ac03b484faabbdcb carried=closed,knowledge items=R-H00,R-H0p
SIGN gate=D1 role=active rule=ROW verdict=PASS by=active_admin:am4 contract_md5=41ee190f68f8c6aa795a3842546ca5af carried=closed,knowledge items=R-H0a,R-H0b,R-H0c,R-H5,R-H6,R-H8,R-H10,R-H13,R-H14,R-S3
