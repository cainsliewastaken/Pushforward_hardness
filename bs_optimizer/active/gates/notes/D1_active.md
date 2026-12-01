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
