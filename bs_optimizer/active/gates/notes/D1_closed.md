# D1 rev 1.1, round 1 (closed row) — contract bs_optimizer/active/inbox/2026-11-30_1700_active-admin_D1-o4-scale-on-muon-rev1.1.md, md5 a2a132ad57530bc0ad17f82d9961bddf; closed_admin:cm fork, 2026-11-30
RULES_AT: 1919c28 HEAD: cec40e3 FRAME_DIFF: read
(Frame read: CHARTER appendix +20 / SWARM_SETUP +30 since 1919c28, incl. "Structural vs wording vs code", "One pass per directory per task", "The active admin runs the audit pipeline", "R is not the focus", "Do not optimize for one problem", "Login-GPU runs as a class". Brief from active_admin:am3, socket 1205759 = ROSTER active role at HEAD 7e83b13; am2 retired.)
CONTRACT: bs_optimizer/active/inbox/2026-11-30_1700_active-admin_D1-o4-scale-on-muon-rev1.1.md, md5 a2a132ad57530bc0ad17f82d9961bddf

RULINGS: (BEST_STEP.md md5 3840590332a7191c9955fa8656912262, verbatim, from held/masters/closed/RULINGS.md)
- L9: - **Definition.** The best step is the lowest-loss step inside the region of convergence $R$ of the expansion of the network in its weights about the current weights (§3). The only cap is the edge of $R$. There is no ball, damping, radius, fraction or trust level, and no frozen kernel; nothing is truncated.
- L19: - Definition: "its the best step within the radius of convergence." The region can be open: "we can just take the limit or the supremum. gradient descent is also only valid on the same open set". The only cap is the edge of the region of convergence: "there should be no ball or anything similar". The output weights are free.
- L21: - No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result.
- L22: - Null space: nothing in the kernel's null space is fitted; the kernel is the one at the end of the step.
- L23: - Batch: the step is computed from the batch; the full dataset is used only by the theory, to judge a step once it is fixed. The full kernel and the uncertainty on each true kernel mode are taken as known ("left as an infinite series on the moments"). No distributional form (no Gaussian) is assumed. No per-mode trust levels. The metric is the expected loss on all the data.
- L191: - Anything about more than one step or about the final loss.
- L9/L19 obeyed: one labelled estimate ρ̂₃₂(u) caps every η and the s_A grid (contract L27); no fraction; r_lin never a cap. L21/L22 obeyed: O4 scales and d_ref = −G_D⁺g_D are labelled order-1 stand-ins ("set-D Φ₁ reference, a stand-in", L11), not the best step. L23 obeyed: m^Mu named "stand-in for Theorem 10's conditional-mean gradient ḡ; M-a fixed-β, not the theory's prior" (L9). L191 obeyed: "One step only; nothing about the end loss" (L2); MF3's −0.1462 is motivation, per step, not equal-flop.

## R-H0p (whole contract)
- Readout (1) (L13–L14): R(η) = real-loss decrease ratio on F along Muon's own u, η*_B/η*_m/η*_D O4 stand-ins, capped at ρ̂₃₂, cap-set states labelled and excluded from (b)/(c); divergence: "a non-finite loss at a scored step → "left R or unclassified" (E10 item 5)" (L40). Allowed (mirrors D3 rev 2/3, which passed this row).
- Muon and SOAP as reference points: no bar, no ranking read as a finding; MF3 per-step difference labelled "per step, not equal-flop" (L2). Allowed. Published Muon replayed by bso.muon_build / muon_replay.py 26b90140… (P6's pinned path; muon.py 94073fa1…, L36–37 match the Nesterov input as quoted, checked). Allowed.
- **Readout (2) / decision (2) (L6, L15–L16): FAIL (STRUCTURAL S1).** Decision (2) reads Q as "(2) whether the polar operator is where Muon's step-level gain sits" and branch (op-Mu) sends D2's polar-map statement to drafting. But the object measured is not the polar operator: u is "Muon's composite step (Muon group + auxiliary Adam group)" (L8), and Q compares it with SOAP's direction on another trajectory ("Same step index, **different trajectories**, labelled so (not shared states)", L15). Q therefore carries (i) the auxiliary-Adam group's share of the direction (exactly what Tb, signed and unrun, splits by group) and (ii) the state difference between two trajectories (different loss level and kernel at the same k). The label "different trajectories" is printed, but the reading rule still attributes the ratio to the polar operator. Same pattern as MSEgap rev 5 arm C (a reading labelled as isolating one cause while two move). R-H0p (a reading that misstates what the object is) and R-H1 (object compared is not what the text says).
- Rule (1)(c) "keep Muon's scale" from 1 seed: not a closure in substance, but unlabelled (W1 below).

## R-H0c (first among the row): NOT_DONE_BEFORE
- P6 / MF3 / MF2: the six states are P6 lrgrid_ce states (lr_M 0.04, aux 0.16, seed 5), md5s f6ff4d45…, 4e756b89…, d96052fb…, ee55b7be…, 8347bc1c…, 45cbe4f5… — all six checked equal on disk; state_00110/00160 exist for the replay check. MF3 (knowledge/muon/FACTS.md L112–L118, L223) and MF2 (preliminary, L242–L251) cited with labels. P6 measured end losses only; no one-step quantity at these states. Not a repeat.
- Tb (rev 2.2, signed ALL_FOUR_PASS, no RUNS.md row, not run): shares states, splits s = 1's decrease by parameter group; D1 reads scale and E11 direction quality for the whole step. Different quantities; stated (L22). Not a repeat (but see S1: D1's reading needs Tb's split).
- D3 (SOAP twin; my rows: rev 1 BLOCK, rev 2 PASS; rev 3 at 1645 in inbox): D1 reuses D3's readout and rules, sets D/A/F seeds, cap and divergence rule. Consistent. D1 re-reads SOAP's direction only for readout (2) at F20's θ_150/θ_500, a quantity D3 does not compute (D3 reads scale, not ĉ²). Not a repeat.
- F20 (corner d = −G_D⁺g_D at θ_150/θ_500, CG 250): D1 redoes d_ref at 64/250/1000 iterations with one procedure for both directions; difference and reason stated (L26). Allowed.
- P7 rev 5.1 item 2 (knowledge/RUNS.md L447, run done): u_0 = −G_k⁺ḡ by CGLS at SOAP's k = 400/500/550 converged at every L = 0 (4 of 15 solves converged overall; NONFINITE 5). Same kind of reference solve at θ_500, different sets and quantity (r(L), ê(L)); not a repeat, but not cited (W3).
- R9 (active/inbox/2026-11-30_1449_active-admin-am2_R9-answer.md): "NOT NEEDED NOW … not a closure"; trigger = MF3 beyond 2 SE at an interior pair AND P6 stage 3 + Tb + F20 not accounting for it. D1 says MF3 meets the first condition (true: −0.1462, se 0.0097, both rates interior) and that it answers the step-level part in part; R-H14: a deferral, not a move, and MF3 is new evidence — not a loop. R11 is "COVERED IN PART by Tb; rest NOT NEEDED NOW", not "not needed now" (W2).
- closed/: C6 (no re-implemented baseline: published Muon/SOAP used), C8–C11 untouched; closed/SUMMARY "must not be repeated": r_lin as R/cap/constraint — obeyed ("r_lin is reported, never a cap.", L27); one-step results not read as end-loss — obeyed. ON_HOLD: OH4 (diagonal model) not used (G products full, not diagonal); OH6 not touched (no settings solve). P5 lesson: a why-question is stated (L2).

## Row
- R-H9 PASS: no closure; branches (b)/(c) route or keep, (u) undecided; R9 not closed. Wording W1.
- R-H14 PASS: new item (child of DSCOUT rev 2); R9 deferral reopened on new evidence (MF3).
- R-H5 PASS with WORDING: Lookups present ("Tried before: Tb, D3, R9/R11 answers, A5, P6."); R11's status misstated (W2); P7 item 2 missing (W3).
- R-H1 FAIL: S1 (decision (2) attributes Q to the polar operator; measured object is the composite step on another trajectory). Readout (1)'s objects are named stand-ins: PASS.
- R-H3 PASS: order 1 (O4, Φ₁, H_ℓ to order 2) stated; K = 32 and CG iterations 64/250/1000 as parameters.
- R-H4 PASS: published Muon at MF3's pair (unmodified, P6 path) and published SOAP at F1c's 0.025 (F20 states); per step, not equal-flop, labelled; no per-flop claim.
- R-H11 PASS with WORDING: "1 seed, CE, single-problem, preliminary" (L49); seeds 6–7 only on (a)/(op-Mu). MF3's lr_M 0.04 is barely resolved against 0.02 (FACTS L210: +0.0029, se 0.0024, 1.2 SE) — W4.

## Findings
- S1 STRUCTURAL (R-H0p, R-H1; contract L6, L15–L16): decision (2) / rule (2) read Q as the polar operator's share; Q compares Muon's composite step (polar Muon group + auxiliary Adam group) with SOAP's on a different trajectory.
  Fix (text-only possible): restate decision (2) and branch (op-Mu) as "Muon's composite direction at its own states keeps ≥ 2× SOAP's order-1 fraction at its states (operator, aux-group share and trajectory state together)", and make drafting D2's polar-map statement conditional on Tb's group split showing the Muon group carries the difference (or compute ĉ² for the Muon-group block of u alone beside the composite); keep the "(same)" reading two-sided likewise.
- W1 WORDING: rule (1)(c) "keep Muon's scale" needs "1 seed, preliminary; not a closure of the O4-scale line" (as D3 rev 3 L14).
- W2 WORDING: L22 says R11 is answered "not needed now"; R10–R11 answer says "COVERED IN PART by Tb; rest NOT NEEDED NOW".
- W3 WORDING: cite P7 rev 5.1 item 2 (RUNS L447): L = 0 reference solves at SOAP's k = 400/500/550 converged; lagged ones mostly did not — bears on readout (2)'s residual gate at θ_500.
- W4 WORDING: label the states' lr_M 0.04 as "barely resolved against 0.02 (MF3 L210)".

(coordinator term 2, 2026-11-30, on the signer's request: the round-1 block's 9 binding lines here were unrendered template placeholders written by a closed-admin fork ({sq}, {C}, {dec}, {K % ...}); they are replaced by this prose line. Round-1 verdicts as relayed: R-H0c NOT_DONE_BEFORE, ROW FAIL on contract a2a132ad; superseded by the rev 2 block below. Original text: git show 903dfdb.)

## Rev 2 delta (round 2), closed row, 2026-11-30 — contract md5 71156becbf2375f5e3ca253bc60a0457
RULES_AT: 1919c28 HEAD: b32b79e FRAME_DIFF: read
CONTRACT: bs_optimizer/active/inbox/2026-11-30_1705_active-admin_D1-o4-scale-on-muon-rev2.md, md5 71156becbf2375f5e3ca253bc60a0457
Frame diff read: CHARTER appendix 2026-11-30 (structural vs wording; one pass per directory; structural changes after a pass; R is not the focus; owner design-scout answers; active admin runs the pipeline) and SWARM_SETUP §0c. No change to BEST_STEP.

RULINGS: (BEST_STEP.md, verbatim; the lines rev 2 touches)
- L9: - **Definition.** The best step is the lowest-loss step inside the region of convergence $R$ of the expansion of the network in its weights about the current weights (§3). The only cap is the edge of $R$. There is no ball, damping, radius, fraction or trust level, and no frozen kernel; nothing is truncated.
  Obeyed: the cap is ρ̂₃₂ by batch k32, "a labelled estimate ... never 'inside R'" (L68); r_lin reported, never a cap (L68).
- L19: - Definition: "its the best step within the radius of convergence." The region can be open: "we can just take the limit or the supremum. gradient descent is also only valid on the same open set". The only cap is the edge of the region of convergence: "there should be no ball or anything similar". The output weights are free.
  Obeyed: no ball, fraction or damping input; η's are O4 scales or line optima under the labelled cap.
- L21: - No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result.
  Obeyed: no partial sum called a result; Φ₁/E11 objects are order-1 truncations used as readouts (see W9 for the missing label).
- L191: - Anything about more than one step or about the final loss.
  Obeyed: "One step only (BEST_STEP §8 L191; F17)" (L6); MF3's end-loss gap only motivates (L2).

## R-H0p (whole of rev 2): PASS
- Readout (1) and rule (1): unchanged in substance from rev 1.1 (passed on R-H0p in round 1); (c) now "1 seed, preliminary; not a closure of the O4-scale line" (L32).
- New readout (2): c²_op(X) = cos²_{G_μ}(P_μu_X, −G_μ⁺P_μm^X), each optimizer's operator against the order-1 GN step from its own memory on block μ (L19–L23). In BEST_STEP terms: an order-1, R-dropped, block-restricted operator readout (E11 item 2 with G := G_μ, PSD; ḡ := P_μm^X), a stand-in comparison, not the best step and not Theorem 12's χ. m^Mu and m^SOAP are named stand-ins for Theorem 10's conditional mean (L15–L16). Allowed.
- Trajectories: Q_op = c²_op(Mu at θ^Mu_k)/c²_op(SOAP at θ^SOAP_k), "Same step index on **different trajectories** (not shared states), labelled so." (L34). Each c² is normalised to its own memory's order-1 decrease at its own state, which removes the aux-group and information parts; the state (G_μ, m) still differs between the two ratios' terms. The readings of rule (2) name "the operators" without that qualifier (W5 below). Allowed as labelled at L34; the branch readings need the label.
- Cap and divergence (as D3 rev 2): L68 cap = labelled ρ̂₃₂; L95 non-finite → "left R or unclassified" (E10 item 5), INVESTIGATE if ≤ ρ̂₃₂/2. No r_lin as R. PASS.
- No bar: MF3 motivates only (L2); Muon and SOAP are compared per step, labelled not equal-flop. No §8 claim. PASS.
- f̂ band (L36): "a spread-based band, not an error bound". PASS.

## Round-1 findings against the diff
- S1 (STRUCTURAL; R-H0p, R-H1): FIXED. Rev 1.1's Q compared Muon's composite step (Muon group + aux Adam) with SOAP's direction against d_ref = −G_D⁺g_D (information + operator) on another trajectory. Rev 2's readout (2) restricts both directions to block μ (the hidden 2-D matrices, L19), so the aux-Adam share (Tb's split) is out of the keyed readout, and measures each operator against its own memory's GN step (L21–L23), so information is out. The composite and d_ref readings are "Record only, no branch keyed" (L24). What remains is the trajectory-state difference, which my round-1 fix allowed to stand when labelled; L34 labels it, the branch readings do not (W5).
- W1 (rule 1 (c) label): FIXED, L32.
- W2 (R11 status): FIXED, L57 "R11: covered in part by Tb; rest not needed now".
- W3 (P7 item 2): FIXED, L53 (RUNS L447 checked: L = 0 solves at SOAP k = 400/500/550 converged).
- W4 (lr_M 0.04 margin): FIXED, L62 "(MF3 L210: +0.0029, se 0.0024)".

## R-H5 duplication with Tb (rev 2.2, signed, not run; no Tb row in RUNS.md at HEAD)
- Tb at Muon's θ_150/θ_500 computes: s = 1 decrease shares by group (d_μ, d_a, interaction) on F, and "direction quality, scale removed": each of d, d_μ, d_a, r_μ, r_a at its real-loss line optimum, fractions dec(d_x at s_line)/dec(r_x), with r_x the restricted order-1 ray on g_D (Tb L29–L32).
- D1's block μ computes cos²_{G_μ} against −G_μ⁺P_μm^Mu: the right-hand side is the memory, not g_D, and the readout is the order-1 E11 fraction, not a real-loss line-optimum fraction. Same states and mask, different quantities: NOT a repeat. Tb's mask and code are reused, not re-derived (L69, L103). PASS. (Tb's r_μ is the information-inclusive counterpart of D1's d_m^Mu at the same states; citing it would let the two be read together: part of W7.)

## CHANGES classification check
- Change 1 STRUCTURAL: correct.
- Change 2 (listed WORDING) includes the extended residual gate "for all four solves in its ratio ... f̂ ≤ 0.1" (L35) and the f̂ band (L36): a decision-gate change. It follows from change 1 and is audited here on the whole revision, so nothing is lost, but it belongs under change 1 (W8). Changes 3–6: wording, correct.

## R-H0c and the row (changed parts)
- R-H0c: NOT_DONE_BEFORE. Checked: Tb (above); D3 rev 2 (SOAP twin; same cap/divergence rules, own states); P6/MF3 (states only; no step-level readout); F20 (SOAP's split at θ_150/θ_500: corner c = CG on m without projection, corner d = −G_D⁺g_D at 250 iterations, residual 0.053/0.072); P7 item 2 (converged L = 0 reference at SOAP k = 500); R9 answer; closed/README C6, C8–C11 untouched; ON_HOLD OH4/OH6 not touched (no diagonal model; no settings solve). Rev 2's record-only solves at SOAP's states (d_m^{SOAP,full} and d_ref at θ_150/θ_500) redo F20's corners c and d at 1000 iterations with projection, and at θ_500 overlap P7 item 2's converged L = 0 solve if the set is the same; the reason ("the same CG procedure is used for both optimizers", L66) is stated for the keyed solves but the overlap with F20/P7 is not cited (W7).
- R-H9: PASS with W5. Rule (1) (c) labelled (L32). Rule (2)'s (op-SOAP) "D2 is not drafted for operator reasons" and (same) "the operators do not separate at factor 2 on block μ. The operator part of R9 is not located there, at the step level only." (L40–L41) are 1-seed, different-trajectory readings with no "preliminary; not a closure" label in the branch text; the R9 answer's reopen shape is "one-step, shared states, 3 seeds before any explanation" (R9 answer L17). With the label (W5) this is a hold, not a closure. Text-only.
- R-H14: PASS. New item (child of DSCOUT rev 2); R9's deferral is touched in part with new evidence (MF3 meets R9's first trigger condition), not a loop.
- R-H5: PASS with W6/W7. Lookups present (L108–L113); L57 "R9: not needed now (trigger per its answer)" omits that MF3 meets R9's first trigger condition (rev 1.1 said so), while L11 says D1 answers R9's step-level question in part; F20 corners and P7 item 2's solve are not listed as tried-before for the record solves.
- R-H1: PASS. Every compared object is named: d_k composite (L14), m^Mu/m^SOAP stand-ins (L15–L16), η*_D and d_ref set-D stand-ins (L18, L22), block μ (L19), c²_op (L23), ĉ² overstating (L25). "best" not used.
- R-H3: PASS with W9. H_ℓ "[truncation: CE loss to order 2]" (L17), ρ̂₃₂ labelled (L68); c²_op and d_m rest on E11 "[truncation: order 1, R dropped]" (ESTIMATORS L122), which the contract does not repeat.
- R-H4: PASS. Published Muon via bso.muon_build/muon_set_lr (L64) at MF3's settled CE pair; published SOAP at F1c's 0.025 (F20 states); per step, not equal-flop, labelled (L2).
- R-H11: PASS with W5. Labels "1 seed, CE, single-problem, preliminary" (L112); rule (2) branch texts need the label.

## Findings
- S1 (round 1): FIXED (see above). No new STRUCTURAL finding.
- W5 WORDING (R-H9, R-H11, R-H1; L39–L41): rule (2)'s readings name "the operators" / "the operator part of R9 is not located there". Add to each branch: "each operator at its own optimizer's state (state differences in G_μ and m not separated); 1 seed, preliminary; not a closure of D2 or of R9's operator part; R9's reopen shape (shared states, 3 seeds) unchanged". Optional (not required by this row; a STRUCTURAL addition if adopted): one shared-state control at no extra solve, the polar map applied to P_μm^SOAP at θ^SOAP_k scored against the same d_m^SOAP, which compares the two operators on one state and one memory, the shape R9's answer names.
- W6 WORDING (R-H5; L57 vs L11): say MF3 meets R9's first trigger condition and the second (P6 stage 3 + Tb + F20 not accounting) is open; D1 is not R9's shared-state shape.
- W7 WORDING (R-H5; L22, L66, L111): cite F20 corners c/d and P7 item 2's θ_500 L = 0 solve as tried-before for the record-only SOAP solves (reuse where the set matches, or say why redone: one procedure, 1000 iterations, projection); cite Tb's r_μ as d_m^Mu's information-inclusive counterpart at the same states.
- W8 WORDING (classification): list the four-solve f̂ gate and band (L35–L36) under CHANGES item 1 (STRUCTURAL), not item 2.
- W9 WORDING (R-H3; L23): label c²_op and d_m "[truncation: order 1, R dropped; E11]".
- FORMAT (not a verdict; for the coordinator): this note's committed round-1 block (L47–L55) carries unfilled template placeholders: "QUOTE: bs_optimizer/closed/SUMMARY.md | {sq}", "QUOTE: {C} | ...", "DECISION: {dec}", "{K % (...)}", and no SIGN lines. gate_check refuses a note with an in-set quote not found (L765–L766), so the "{sq}" line makes this file fail the gate even with the valid lines below. It needs a format-only fix by the coordinator's script (remove or correct L47–L55); this fork may not edit earlier lines.

QUOTE: bs_optimizer/closed/SUMMARY.md | No use of the linearised, batch-only estimate of R as R, as a cap or as a constraint.
QUOTE: bs_optimizer/closed/SUMMARY.md | No closure from one seed, an untuned or re-implemented baseline, or a setup with an open bug.
QUOTE: bs_optimizer/active/inbox/2026-11-30_1705_active-admin_D1-o4-scale-on-muon-rev2.md | Same step index on **different trajectories** (not shared states), labelled so.
QUOTE: bs_optimizer/active/inbox/2026-11-30_1705_active-admin_D1-o4-scale-on-muon-rev2.md | the operators do not separate at factor 2 on block μ. The operator part of R9 is not located there, at the step level only.
QUOTE: bs_optimizer/active/inbox/2026-11-30_1705_active-admin_D1-o4-scale-on-muon-rev2.md | r_lin is reported, never used as a cap.
DECISION: whether a Muon-direction design derives its scale by O4
R-H0c: NOT_DONE_BEFORE
SIGN gate=D1 role=closed rule=R-H0c verdict=NOT_DONE_BEFORE by=closed_admin:cm contract_md5=71156becbf2375f5e3ca253bc60a0457 items=R-H0c
ROW: PASS
SIGN gate=D1 role=closed rule=ROW verdict=PASS by=closed_admin:cm contract_md5=71156becbf2375f5e3ca253bc60a0457 items=R-H0p,R-H9,R-H14,R-H5,R-H1,R-H3,R-H4,R-H11

## Rev 2.7, closed row (closed expert fork, job 20261213-204308_D1_audit_878a)
HEAD: b919fc5 (job issued at 3db1f43)
CONTRACT: bs_optimizer/active/inbox/2026-12-01_1243_active-admin_D1-o4-scale-on-muon-rev2.7.md, md5 41ee190f68f8c6aa795a3842546ca5af (checked)
The last closed row on a full text was on rev 2 (71156bec); revs 2.6 and 2.7 came by CARRIED lines. This row reads the whole of rev 2.7 against the records at HEAD.

RULINGS: (BEST_STEP.md md5 3840590332a7191c9955fa8656912262, verbatim)
- L9: - **Definition.** The best step is the lowest-loss step inside the region of convergence $R$ of the expansion of the network in its weights about the current weights (§3). The only cap is the edge of $R$. There is no ball, damping, radius, fraction or trust level, and no frozen kernel; nothing is truncated.
- L19: - Definition: "its the best step within the radius of convergence." The region can be open: "we can just take the limit or the supremum. gradient descent is also only valid on the same open set". The only cap is the edge of the region of convergence: "there should be no ball or anything similar". The output weights are free.
- L191: - Anything about more than one step or about the final loss.
- Obeyed: ρ̂₃₂ is a labelled estimate of the edge and never "inside R" (contract L85); one step only, no end-loss attribution (L6).

## R-H0c (first): NOT_DONE_BEFORE
- D1's own runs: only d1_repro, stopped (exit 6, replay at TF32 off); $SCRATCH/hn_logs/bso_D1 holds d1_repro alone. d1_scale and d1_ehat never ran; the rev 2.7 rerun has not run.
- closed/INDEX.md read whole: no entry asks D1's question. C11 (bso.py v handling), C6, C8-C10 untouched; OH4 (diagonal model) and OH6 (settings solve) not used.
- Nearest records: DF10 (D3, the same readout and rules on SOAP's direction) and DF28 (Tb smoke, published Muon's s = 1 against its line optimum at one state, smoke sizes). Neither measures D1's quantities on Muon at its states and sizes: not a repeat.

## Row
- R-H0p PASS: rev 2.7 changes only how the reference trajectory is computed (L80); readings as before. No bar, no estimate called R.
- R-H9 PASS, wording: no closure. Rule (2)'s (op-SOAP) and (same) texts (L51-L52) still carry no "own states, 1 seed, preliminary, not a closure" label (cm W5, carried, not applied).
- R-H14 PASS: same item, new content (TF32 flag, pool md5 pin); no move between directories.
- R-H5 PASS, wording. Lookups are present (L130-L135), but two records bear on the run and are not stated:
  1. DF10: D3 is named "the SOAP twin" (L70) and in Tried before (L133) without its result. D3 took branch (u); η*_B and η*_m were cap-set at every state and the η*_B step raised the F loss at every state; the cause is the self-projection numerator. D1's η*_B and η*_m have the same form (L18). The survey active/inbox/2026-11-30_1934_active-admin_O4-self-numerator-survey.md judged D1 "not affected" (self by design) and asked that η_m and η_B be named self-projection readings; rev 2.7 does not. Not a must: the side of 0.5 is scored on the independent set F, so the bias cannot make branch (a) pass falsely; Muon's direction differs from SOAP's, so D3 does not decide D1's outcome; (c) uses η*_D (independent). It does raise the chance of (u) for (b-mem) and (b-op), which exclude cap-set states.
  2. DF28: L66 "Not measured: any η*, s_A or c² along Muon" is out of date for the line optimum: the Tb smoke has d's line optimum 0.5144 on A at θ_150 (s = 1 about 1.94 times it). Smoke sizes, one state, 1 seed: cite it; it does not replace s_A.
  3. Carried, not applied: L69 "R9: not needed now" omits that MF3 meets R9's first trigger condition (cm W6).
- R-H1 PASS: objects and stand-ins named (L14-L25); the TF32 setting now makes d_k the step along MF3's trajectory. Wording: L127 says "r_η > 0.3" where L28 sets r_max ≈ 0.316 (theory's W3, carried to code).
- R-H3 PASS, wording: c²_op and d_m still lack "[truncation: order 1, R dropped; E11]" (cm W9).
- R-H4 PASS: published Muon at MF3's pair, published SOAP states at F1c's rate; per step, labelled not equal-flop.
- R-H11 PASS with the W5 wording above: "1 seed, CE, single-problem, preliminary" (L134).

QUOTE: bs_optimizer/active/inbox/2026-12-01_1243_active-admin_D1-o4-scale-on-muon-rev2.7.md | Not measured: any η*, s_A or c² along Muon.
QUOTE: bs_optimizer/active/inbox/2026-12-01_1243_active-admin_D1-o4-scale-on-muon-rev2.7.md | D3 is the SOAP twin.
DECISION: whether a Muon-direction design derives its scale by O4
R-H0c: NOT_DONE_BEFORE
ROW: PASS

## Rev 2.7 with run specs, closed row (closed expert fork, job 20261213-232437_D1_audit_014f)
HEAD: a7868f7
CONTRACT: bs_optimizer/active/inbox/2026-12-01_1243_active-admin_D1-o4-scale-on-muon-rev2.7.md, md5 44052316d1a90c49f785e0e27568ba36 (checked)
Delta against my last row (41ee190f, = a1e6cab~1): the diff of a1e6cab is the RUN PLAN (L109-L120) and its CHANGES entry (L195-L196). Question, arms, rules (1)-(2), predictions and cost are unchanged.

RULINGS: (BEST_STEP.md md5 3840590332a7191c9955fa8656912262, verbatim)
- L9: - **Definition.** The best step is the lowest-loss step inside the region of convergence $R$ of the expansion of the network in its weights about the current weights (§3). The only cap is the edge of $R$. There is no ball, damping, radius, fraction or trust level, and no frozen kernel; nothing is truncated.
- L191: - Anything about more than one step or about the final loss.
- Obeyed: the change adds commands, labels, times and memory; the cap stays the labelled ρ̂₃₂; one step only.

## R-H0c (first): NOT_DONE_BEFORE
- D1 launches in node/done.txt are all d1_repro (exit 6, or 77 refusals). $SCRATCH/hn_logs/bso_D1 holds d1_repro alone. No `_r27` label has run; d1_scale and d1_ehat never ran.
- held/D1/smoke_r27 holds smokes of the staged code (checks, not the contract's runs).
- d1_gpu_replay_diag (unsigned, login06; RUNS L539, KG2) already saw 150 -> 160 bitwise at TF32 on. d1_repro_r27 repeats it as the gated reproduction step on the run's node, stated at L84 and L98: allowed.
- Since my last row, closed/ and knowledge/ did not change. The D4, BGKSTEP and BGPRIOR revisions in between are other questions.

## Row
- R-H0p PASS (whole contract): no reading changed. "1e-6" at L113 (was "1e-6 rel") agrees with the absolute criterion at L98.
- R-H9 PASS: no closure. R-H14 PASS: no move. The `_r27` labels are new content, and attempts 1 and 2 stay scored and routed (D1_theory.md L389-L390, L411, L459).
- R-H5 PASS, wording: the new labels write to d1_repro_r27/, d1_scale_r27/, d1_ehat_r27/, while the planned rows in knowledge/ASSETS.md (L188-L190) still name d1_repro/, d1_scale/, d1_ehat/ (knowledge to update).
- R-H1, R-H3, R-H4, R-H11 PASS: objects, truncations, baselines and labels unchanged.
- Carried wording from the 41ee190f row, still not applied, none blocking: DF10's D3 result and the self-projection label (L70); DF28 against "Not measured ... along Muon" (L66); R9's first trigger condition met (L69); "own states, 1 seed, not a closure" on rule (2)'s branches (L51-L52); "[truncation: order 1, R dropped; E11]" (L23).

QUOTE: bs_optimizer/active/inbox/2026-12-01_1243_active-admin_D1-o4-scale-on-muon-rev2.7.md | the `_r27` labels keep the outputs of the earlier `d1_repro` attempts untouched
QUOTE: bs_optimizer/active/inbox/2026-12-01_1243_active-admin_D1-o4-scale-on-muon-rev2.7.md | Question, arms, rules (1)–(2), predictions and cost unchanged.
DECISION: whether a Muon-direction design derives its scale by O4
R-H0c: NOT_DONE_BEFORE
ROW: PASS

## Rev 2.8, closed row (closed expert fork, job 20261214-043218_D1_audit_7391)
HEAD: cff430e
CONTRACT: bs_optimizer/active/inbox/2026-12-14_0253_propose-next_active.md, md5 4d7d37ca93ec51b8629d46c81942b7fc (checked)
Read against my last rows (41ee190f, 44052316) and the records at HEAD. Rev 2.8 changes the projector (E9R end state (b)) and takes up the carried wording items.

RULINGS: (BEST_STEP.md md5 3840590332a7191c9955fa8656912262, verbatim)
- L9: - **Definition.** The best step is the lowest-loss step inside the region of convergence $R$ of the expansion of the network in its weights about the current weights (§3). The only cap is the edge of $R$. There is no ball, damping, radius, fraction or trust level, and no frozen kernel; nothing is truncated.
- L19: - Definition: "its the best step within the radius of convergence." The region can be open: "we can just take the limit or the supremum. gradient descent is also only valid on the same open set". The only cap is the edge of the region of convergence: "there should be no ball or anything similar". The output weights are free.
- L191: - Anything about more than one step or about the final loss.
- Obeyed: rho_32 stays a labelled estimate; one step only; the projector change touches no cap, ball or damping.

## R-H0c (first): DONE IN PART, not stated in the contract
- DF70 (tb_ce, made 2026-12-14 03:29, after the draft was committed at 03:03) has, for published Muon at D1's pair, loss, seed and states 150 and 500, the line optimum of the whole step on D1's set A (1024, seed 31021), TF32 off, under 0.999 rho_32: s_line 0.3522 and 0.5287, with the F decreases at s = 1 and at s_line on set F (2048, seed 31002). Tb's replay equals the saved states 150, 300, 500 to 0.0 (node/tb_ce.log L60), so the step is D1's d_k.
- These are D1's s_A and the two terms of Dn at k = 150 and at the late state 500. Contract L70 says "Not measured at D1's sizes: any η*, s_A or c² along Muon", which is false at HEAD. DF70 is cited nowhere (L65-L71, L74, L158-L159), and bso_Tb/ce (saved d, per-sequence F losses; ASSETS) is not listed as reused.
- tb_ce_k300 (ASSETS planned row, Tb rev 2.2; due per DF70) would produce the same d and line optimum at k = 300, D1's third state. Not cited.
- Not measured by DF70, so D1 is not a repeat as a whole: eta*_B, eta*_m, eta*_D, the states 100, 300, 540, 580, and c²_op on block mu (Tb's fractions are against g_D rays, not the memory). Rules (1) and (2) are still open.

## Row
- R-H0p PASS (whole contract): readings unchanged; no bar, no estimate called R; rule (2)'s branches now carry "own state, 1 seed, preliminary, not a closure" (L48).
- R-H9 PASS: no closure. R-H14 PASS: same item, new content (E9R end state (b), DF66); no move.
- R-H5 FAIL: finding 1 below. The E9R relation is stated correctly (L73; DF66 L19-L20 checked); e9r_rounds.py md5 36cef7cb checked.
- R-H1 PASS: the projector's target is the one rev 2.7 named; the direct solve's rank cut 1e-10 is stated.
- R-H3 PASS: truncations labelled (L17, L19-L23). R-H4 PASS: published Muon and published SOAP, per step, not equal-flop. R-H11 PASS: "1 seed, CE, single-problem, preliminary" (L160).

## Findings
1. MUST (R-H0b/R-H0c/R-H5; L65-L76, L159): cite DF70 and correct L70; say that s_A and Dn at k = 150, 500 are already measured, and either reuse bso_Tb/ce (s150, s500) or say that d1_scale recomputes them and why (for example a cross-check at small cost, with what a disagreement means); cite tb_ce_k300 as the same product at k = 300. DF70 is preliminary and its run ended exit=5 (PROVENANCE CHANGED): carry that label. Text only; no change to arms, rules or RUN lines is asked.
2. WORDING (R-H5; L159, L127-L128): "Tried before" names d1_repro attempts 1 and 2 only; d1_smoke_cpu_r27 and d1_repro_r27 also ran under rev 2.7 and exited 0 (node/done.txt, 2026-12-14 02:41, 03:06).

QUOTE: bs_optimizer/active/inbox/2026-12-14_0253_propose-next_active.md | Not measured at D1's sizes: any η*, s_A or c² along Muon
QUOTE: bs_optimizer/knowledge/facts/DF70.md | published Muon's s = 1 step passes the line optimum of the whole step and of its aux part at states 150 and 500
DECISION: whether a Muon-direction design derives its scale by O4
R-H0c: DONE_IN_PART (DF70; s_A and Dn at k = 150, 500)
ROW: FAIL

## Rev 2.9, closed row (closed expert fork, job 20261214-043939_D1_audit_b9df)
HEAD: 902571d
CONTRACT: bs_optimizer/active/inbox/2026-12-14_0253_propose-next_active.md, md5 47f12e6d23eaf3ba08a34174cf138cb1 (checked)
Delta against my rev 2.8 row (4d7d37ca): title, the two THEORY.md line cites, the R-H0b DF70 bullets, R-H0c, Lookups Facts, CHANGES (rev 2.9). Question, arms, rules (1)-(2), predictions, cost and RUN lines are unchanged. The whole contract was re-read for R-H0p.

RULINGS: (BEST_STEP.md md5 3840590332a7191c9955fa8656912262, verbatim)
- L9: - **Definition.** The best step is the lowest-loss step inside the region of convergence $R$ of the expansion of the network in its weights about the current weights (§3). The only cap is the edge of $R$. There is no ball, damping, radius, fraction or trust level, and no frozen kernel; nothing is truncated.
- L19: - Definition: "its the best step within the radius of convergence." The region can be open: "we can just take the limit or the supremum. gradient descent is also only valid on the same open set". The only cap is the edge of the region of convergence: "there should be no ball or anything similar". The output weights are free.
- L191: - Anything about more than one step or about the final loss.
- Obeyed: rho_32 stays a labelled estimate; the DF70 comparison is one-step; no new cap, ball or damping.

## R-H0c (first): DONE_IN_PART, now stated
- Finding 1 of the rev 2.8 row is met. L70 cites DF70 with its labels (1 seed, preliminary, one step per state, exit=5 PROVENANCE CHANGED). The numbers match DF70 L10 and L23 (s_line 0.3522, 0.5287; F decreases); Dn by subtraction is 3.31e-02 and 1.35e-03 (checked). Replay 0.0: node/tb_ce.log L60 (checked).
- L71 says why d1_scale computes s_A and Dn again (paired per-sequence Z_i and N in one pass; no rule reads DF70) and what a disagreement means. The caps differ as stated: Tb's from set D (tb_split.py header L30), D1's from the batch (d1_scale.py L494-L502). L72 cites tb_ce_k300 (ASSETS.md L256, not run). L73 and L75 are corrected; L161 lists DF70.
- Since DF70 nothing has measured eta*_B, eta*_m, eta*_D, c²_op along Muon, or s_A and Dn at states 100, 300, 540, 580. DF71 is the MSE leg; D1 is CE. No `_r28` label and no d1_scale or d1_ehat has run (node/done.txt; bso_D1).

## Row
- R-H0p PASS (whole contract): readings unchanged; the DF70 comparison is a code check, labelled [shape: L_A unimodal], with no theory claim.
- R-H5 PASS. Wording, non-blocking: the existing per-sequence F losses (bso_Tb/ce/s150, s500: F_seq_losses_s1.pt, F_seq_losses_line.pt) are not named; recomputing them inside D1's one pass is small against about 9e3 F, so nothing changes.
- R-H9 PASS: no closure. R-H14 PASS: same item, new content; no move.
- R-H1, R-H3, R-H4, R-H11 PASS: objects, truncations, baselines and labels unchanged.
- Carried wording from the rev 2.8 row (finding 2, non-blocking): "Tried before" (L162) still omits d1_smoke_cpu_r27 and d1_repro_r27 (exit 0 under rev 2.7). The planned ASSETS rows' `_r28` folder names are knowledge's to update.

QUOTE: bs_optimizer/active/inbox/2026-12-14_0253_propose-next_active.md | s_A and Dn at k = 150, 500: DF70, above; the rest of D1 not done before
QUOTE: bs_optimizer/knowledge/facts/DF70.md | published Muon's s = 1 step passes the line optimum of the whole step and of its aux part at states 150 and 500
DECISION: whether a Muon-direction design derives its scale by O4
R-H0c: DONE_IN_PART (DF70; s_A and Dn at k = 150, 500; cited)
ROW: PASS
