# D1 rev 1.1 — theory admin, full first round (theory_admin:tm4 fork, 2026-11-30)
Brief: ACTIVE master am3 (socket 1205759, ROSTER.json at 2874501). Contract read in full, md5 verified; theory extract (2026-11-30_1700_active-admin_D1-rev1.1-theory-extract.md) read; code opened where cited.
RULES_AT: 1708912 HEAD: b3d7eed FRAME_DIFF: read (CHARTER appendix: one login node for the whole swarm; login-GPU runs as a class; D6 rev 4 / no drop for drafting, tm4 pre-checks theory statements; what the two-blocks step-back is for — none changes the theory row's items)
CONTRACT: bs_optimizer/active/inbox/2026-11-30_1700_active-admin_D1-o4-scale-on-muon-rev1.1.md md5 a2a132ad57530bc0ad17f82d9961bddf
DECISION: (1) whether a Muon-direction design derives its scale by O4 (+0.48–0.72× SOAP/step; DSCOUT L16) and gets a training-stage contract; (2) whether the polar operator is where Muon's step-level gain sits, which decides if D2's missing theory statement (polar map linearised about m; DSCOUT L27) is drafted next.
QUOTE: bs_optimizer/theory/ESTIMATORS.md | It is not the best step's excess. R is dropped and the order is 1.

## RULINGS (BEST_STEP.md, verbatim; obeyed?)
- L9: "The only cap is the edge of $R$ (§3). There is no ball, damping, radius, fraction or trust level, and no frozen kernel; nothing is truncated." — obeyed for the theory's object: every η and s_A capped at ρ̂₃₂ (labelled estimate, L27); O4/E11 are labelled order-1, R-dropped stand-ins (contract L11–12, L20), not the best step.
- L19: "The region can be open: 'we can just take the limit or the supremum ...' ... The only cap is the edge of the region of convergence" — obeyed (cap, no fraction; cap-set flags, L13).
- L21: "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." — obeyed: G at θ_k and CE's order-2 loss are labelled truncations of stand-ins (L10), not results about the best step.
- L23: "No distributional form (no Gaussian) is assumed. No per-mode trust levels." — obeyed (SEs by delta method/quarters; no law assumed).
- L24: "a theoretical object that can't ever be computed. its just the guide" — obeyed (d_ref is a set-D Φ₁ stand-in, L11).
- §8 L191: "Anything about more than one step or about the final loss." — obeyed after the pre-check fix (L2: "no reading attributes the end-loss gap (L191; at most a facts-based account)").

## Pre-check fixes (verified in text)
1. L2 why line and L16 "(same)" branch: applied verbatim. 2. L9 m^Mu as the step-(k+1) input, t = k+1: applied. 3. L15 Q's bias of unknown sign beside the residual gate: applied. 4. L12 (H1) exact for g_D on CE, m^Mu pairs need (H3) only: applied.

## R-H0p (premise), on the whole contract
- Decision (1) / rule (1) (L13–L14): R(η) = N/Dn of O4's η* (exact for Φ₁, R dropped; DESIGN O4 L102) against the real-loss line optimum s_A (E7: outside the radius the line objective is the real loss), capped at ρ̂₃₂ (E10 items 1–2; cap = edge of R; rough R suffices, CHARTER L401). Branches (a)/(b-mem)/(b-op)/(c)/(u) are design routings read from one-step numbers; none treats a theory object as a design option, none reads a divergence as evidence (classes L40, CHARTER L390). It is the Muon twin of D3's rule, which this role passed (D3_theory.md, tm3, contract bde60c8a). Allowed.
- **S1 STRUCTURAL (R-H0p/R-H1/R-H00): readout (2) does not isolate the operator that decision (2) is about.** Decision (2) (L6): "whether the polar operator is where Muon's step-level gain sits, which decides if D2's ... statement (polar map linearised about m) is drafted next"; rule (2) names its branches (op-Mu)/(op-SOAP) and (op-Mu) triggers D2 (L16). But ĉ² := cos²_{G_D}(u, d_ref) with d_ref = −G_D⁺g_D (L12) compares each optimizer's direction with the set-D Gauss–Newton step built from the **full-data gradient**. u_Muon = polar(m^Mu) ⊕ aux-Adam step; u_SOAP = SOAP's preconditioned m. So 1 − ĉ² mixes the **information** error (m vs g_D; F20 cos(m, g_D) 0.049/0.075 for SOAP at θ_150/θ_500 — information was 0.954 of SOAP's split) with the **operator** error (polar / SOAP preconditioner vs G_D⁺). Q ≥ 2 can come from Muon's memory (β 0.95 Nesterov input, Adam 0.8 aux) carrying more of g_D, with no operator advantage; D2 would then be drafted on an information effect. E11's statement is for "d = d_GN = −G⁺ḡ" (ESTIMATORS L131): the operator-only comparison needs ḡ = each optimizer's own memory. Fix (structural): add a memory-matched reference per direction, d_m = −G_D⁺P_range(m) (E9 projection; (H1) for m is NOT automatic, so projected and the residual gated as for d_ref), read the **operator** fraction as ĉ²_op = cos²_{G_D}(u, d_m) (Q_op = Muon/SOAP) and the **information** part separately (e.g. cos²_{G_D}(d_m, d_ref)); key (op-Mu)/(op-SOAP) and the D2 trigger on Q_op only. Or, minimally, rename decision (2) to "direction quality (information + operator)" and drop the D2 trigger. Cost: +4 CG solves (≈ +5.8e13 flops), or none for the rename.
- "Same step index, different trajectories" (L15) is labelled; a Q at different states is a facts-based comparison, not a statement about one state. Allowed as labelled.
- No Gaussian, per-mode trust, fraction, partial-sum-as-result, bar or ranking. Muon's memory labelled a stand-in (L9). No OWNER QUESTION needed.

## R-H0 — PASS. Decision (L5–17), Needed? (L19–22), Lookups (L45–50) present; R-H0a answer correct (below).
## R-H0a — PARTLY_ANSWERED. Given: O4's η* exactly for Φ₁ (DESIGN L102); E11 items 1–4 (ê = 1 − cos²_G, inexact-reference bias); E9; E10 (cap). Not given: η* vs s_A along Muon on the real loss; any statement on the polar map (DSCOUT D2 row: "needs a statement first"); the information/operator split of Muon's direction. The contract's answer (L20) matches.

## Prediction (theory admin)
- [theory, exact] ĉ² = c²·D/(D − δ₀) (E11 item 4 rearranged: ĉ² − c² = δ₀c²/(D − δ₀)), so each ĉ² is c² times one factor ≥ 1 per state, the same for every direction scored against that d_ref; Q's bias factor lies in [1 − f_S, 1/(1 − f_M)], f = δ₀/D the unreached fraction of D at each state. With the 250→1000 gate this is well inside factor 2.
- [fact-based; the theory has no statement on the polar map or on Muon's memory] ĉ²(SOAP) 0.02–0.15 at θ_150/θ_500 (F20: Euclidean cos(m, g_D) 0.049/0.075; G-weighting raises it); ĉ²(Muon) 0.02–0.2. Rule (2) as written: (same) 45%, (u2) 35%, (op-Mu) 12%, (op-SOAP) 8%. If S1's ĉ²_op is added: ĉ²_op(SOAP) 0.2–0.6, ĉ²_op(Muon) 0.1–0.5 (polar flattens the spectrum G weights), Q_op in (0.5, 2) 55%.
- [fact-based] Rule (1): η*_D/1 between 0.5 and 3 late; (u) 35%, (c) 30%, (a) 20%, (b-mem) 10%, (b-op) 5% (F3/F16: SOAP's own steps within ~0.6–1.3 of the line optimum; MF3: Muon at its tuned pair; no Muon line-optimum fact). Non-finite losses 0 (any inside ρ̂₃₂/2 = INVESTIGATE).
- Cost [computation]: as contract L35–37, ≈ 6e13 flops (+5.8e13 with S1's d_m solves).

## Row
- R-H00 — FAIL with S1 (decision (2) has no outcome that isolates the operator); decision (1) PASS (precision factor 2 outside 2 SE; effort small, stated).
- R-H1 — FAIL (S1: ĉ² is a direction-vs-full-data-GN object, named as an operator readout). Otherwise: m^Mu named stand-in (L9); η*_D and d_ref named set-D stand-ins (L11, extract item 9); ρ̂₃₂ labelled; "best" not used. PASS on those.
- R-H1b — traced: Muon update muon.py L35–37 (momentum.lerp_(grad, 1−beta); update = grad.lerp_(momentum, beta) if nesterov) matches m^Mu (L9); muon_replay.py md5 26b90140… and a1s3_split.py md5 dd0ce4ed… match the cited md5s; stepgap.cg at bench/stepgap.py L94; bso.muon_build L482, muon_set_lr L492. New code bench/d1_scale.py: **the code audit must trace** (i) m^Mu read after applying g_{k+1} with t = k+1, from the replayed optimizer state; (ii) u = θ_{k+1} − θ_k of the replayed composite step; (iii) uᵀG_D u via jvp with H_ℓ (CE softmax Hessian), (H3) printed; (iv) CG on P_range(g_D) (and on P_range(m) if S1 is adopted), residuals at 64/250/1000 and Φ₁(d_ref) at each; (v) ĉ² = 1 − ê_c per E11 items 2, 4; (vi) cap at ρ̂₃₂ for every η and the s_A grid. PASS as a trace list for the code audit.
- R-H2 — PASS: ρ̂₃₂ "labelled estimate, not checked along Muon's direction", "never 'inside R'" (L27); classification of non-finite steps (L40).
- R-H2a — PASS with WORDING W2: the ĉ² bias is multiplicative (prediction item 1); print Φ₁(d_ref) at 64/250/1000 so f = δ₀/D can be bounded instead of "not printed". SE of ĉ² "spread/2" over 4 quarters: say sd/√4.
- R-H3 — PASS: order 1, R dropped, CE loss to order 2, finite K, CG iterations, set D as full data all stated.
- R-H6 — PASS: thresholds 0.5, factor 2, 2 SE, 1e-4 nats, ≤ 0.1 residual, ≤ 10% spread disclosed; interim test, decision precision stated (L17), as D3.
- R-H7 — PASS: no open result bears on this method; Tb signed, not run, shares states only (L22).
- R-H8 — PASS for the proposer's predictions (labelled facts-based, numbers); the theory admin's prediction is above.
- R-H11 — PASS: 1 seed, CE, single-problem, preliminary (L49).
- R-H14 — PASS: new item, child of DSCOUT.
- WORDING W1: L8 "u = d_k/|d_k| ... s = 1 is Muon's own scale": with u unit-norm, s = 1 is a weight-norm step of 1, not Muon's step; state one unit for η, s_A and s = 1 (e.g. u = d_k, s = 1 = Muon's step; ρ̂₃₂ computed on d_k/|d_k| and rescaled by |d_k|). R is unit-free only if all share it.

R-H0a: PARTLY_ANSWERED
SIGN gate=D1 role=theory rule=R-H0a verdict=PARTLY_ANSWERED by=theory_admin:tm4 contract_md5=a2a132ad57530bc0ad17f82d9961bddf items=R-H0a
ROW: FAIL
SIGN gate=D1 role=theory rule=ROW verdict=FAIL by=theory_admin:tm4 contract_md5=a2a132ad57530bc0ad17f82d9961bddf items=R-H0p,R-H0,R-H00,R-H1,R-H1b,R-H2,R-H2a,R-H3,R-H6,R-H7,R-H8,R-H11,R-H14
Required (STRUCTURAL): S1 — separate operator from information in readout (2) (memory-matched reference d_m, Q_op keys the D2 trigger), or rename decision (2) and drop the D2 trigger. WORDING: W1 (one unit for u, η, s), W2 (print Φ₁(d_ref) per iteration count; ĉ²'s bias is multiplicative; SE as sd/√4).
Note on the pre-check: tm4's pre-check of the extract did not raise S1; it is found here on the whole contract (R-H0p every round).

# D1 rev 2 — theory admin, delta round (theory_admin:tm4 fork, 2026-11-30)
Brief: ACTIVE master am3 (socket 1205759, ROSTER.json). Contract committed at c880caa, md5 verified 71156becbf2375f5e3ca253bc60a0457; extract 2026-11-30_1705_active-admin_D1-rev2-theory-extract.md md5 6d038ca2cf8a4174ab211a7fd5b519c6 verified. R-H0p on the whole of rev 2; S1 checked against the rev 1.1 → rev 2 text; code opened where cited.
RULES_AT: 1708912 HEAD: 6a57766 FRAME_DIFF: read (CHARTER appendix: one login node; login-GPU runs as a class; D6 rev 4 / never drop for drafting; two-blocks step-back is for loops; theory read by theory and active masters only, workers as forks; structural changes after a pass go to the areas they touch; MACHINERY workers — none changes the theory row's items)
CONTRACT: bs_optimizer/active/inbox/2026-11-30_1705_active-admin_D1-o4-scale-on-muon-rev2.md md5 71156becbf2375f5e3ca253bc60a0457
DECISION: (2) whether D2's missing theory statement (the polar map linearised about m; DSCOUT L27) is drafted next, i.e. whether Muon's polar operator, against SOAP's on the same block, is where a step-level difference sits.
QUOTE: bs_optimizer/theory/ESTIMATORS.md | It is not the best step's excess. R is dropped and the order is 1.

## RULINGS (BEST_STEP.md, verbatim; obeyed?)
- L9: "The only cap is the edge of $R$ (§3). There is no ball, damping, radius, fraction or trust level, and no frozen kernel; nothing is truncated." — obeyed for the theory's object: η and s_A capped at ρ̂₃₂, a labelled estimate (contract L68); O4 and E11 are order-1, R-dropped stand-ins (extract items 1, 3), never the best step.
- L19: "The region can be open: 'we can just take the limit or the supremum ...' ... The only cap is the edge of the region of convergence" — obeyed (no fraction; cap-set flags, L18, L26).
- L21: "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." — obeyed: G at θ_k, CE loss to order 2 and the block restriction are truncations of stand-ins (W3 asks the block restriction to carry its label), not results about the best step.
- L23: "No distributional form (no Gaussian) is assumed. No per-mode trust levels." — obeyed (SEs by quarters and the delta method; no law assumed).
- L24: "a theoretical object that can't ever be computed. its just the guide for design decisions." — obeyed (d_m^X, d_ref are set-D Φ₁ stand-ins).
- §8 L191: "Anything about more than one step or about the final loss." — obeyed (L2, L6: "No reading attributes the end-loss gap (L191; at most a facts-based account)").

## R-H0p (premise), on the whole of rev 2
- Decision (1) / rule (1) (L10, L26–33): unchanged from rev 1.1 except W1's units (L12). O4's η* (exact for Φ₁, R dropped) against the real-loss line optimum s_A (E7), capped at ρ̂₃₂ (E10; rough R suffices, CHARTER L401); branches are design routings from one-step numbers; non-finite steps classified (L95–96). Allowed.
- Decision (2) / readout (2) / rule (2) (L11, L19–24, L34–42): c²_op(X) = cos²_{G_μ}(P_μu_X, d_m^X), d_m^X = −G_μ⁺P_μm^X. My derivation: for steps x supported on block μ, Φ₁(x) = m·x + ½xᵀG_Dx = (P_μm)·x + ½xᵀG_μx, so d_m^X is the exact minimiser of the order-1 objective over the subspace span(μ) with the other blocks' steps held at 0 (least norm), and E11 items 1–2 applied on that subspace give c²_op = the fraction of that restricted order-1 decrease, available from X's own memory, that X's own direction keeps once scaled. Information is held equal within each optimizer (own memory on both sides), so the ratio Q_op isolates the operators on block μ, up to (i) different states/trajectories (labelled, L34) and (ii) the block restriction [truncation: steps restricted to block μ; cross-block G terms and the aux group dropped]. This answers decision (2) as worded ("against SOAP's on the same block"). Allowed. **S1 resolved.**
- D2 trigger keyed on Q_op only (L39); the composite and d_ref cosines are "Record only, no branch keyed" (L24). Checked: no branch of rule (2) reads ĉ² against d_ref. Allowed.
- u_X on block μ: u_Mu = P_μ d_k, the published polar update of the Muon group (muon.py L35–40: momentum.lerp_, Nesterov update, zeropower_via_newtonschulz5, then ×max(1, rows/cols)^0.5 per matrix — the per-matrix factor is part of Muon's operator, carried by u = d_k); u_SOAP = P_μ d_soap on the same parameter set (L19, L66). m^X is each step's own input: muon.py L35–36 for Muon (L15); for SOAP, `m.pt` is "SOAP's first moment used by call YSTATE+1 (its exp_avg after that call's update, projected back)" (a1s3_split.py L6), the input d_soap preconditions. cos² is invariant to scalar factors of ḡ and u, so bias corrections and learning rates do not enter Q_op. Consistent.
- (H1) on the block (extract item 6: "the CG right-hand side is projected onto range(G)"): for the block problem the hypothesis is P_μm^X ∈ range(G_μ). Since G_μ ⪰ 0 and xᵀG_μx = xᵀG_Dx on span(μ), null(G_μ) = null(G_D) ∩ span(μ). It is not automatic for a momentum (gradients at earlier weights, E9). The E9 projector in code (a1late.py L323–395, make_project) removes linear nulls per tensor, the q/k and v/o Sylvester generators (all in μ), and a scale direction c·θ_S over S = {emb, pos, o, w2, c2}, which is NOT in span(μ): applied to P_μm and masked, that step also removes the component of P_μm along P_μθ_S, a direction that is not null for G_μ. Then E11 holds for the projected ḡ′, not exactly for P_μm^X. Small and printed only if asked; → WORDING W4 + code-audit item. Not a premise failure (the reading is still E11 for a stated ḡ, "projected norm printed", L48).
- (H2) P_μm^X ≠ 0 and (H3) (P_μu_X)ᵀG_μ(P_μu_X) > 0 for the block readout are not listed among the printed checks (L102 prints (H3) for the η*s on G_D). → WORDING W5.
- Inexact reference (L25, L35–36): ĉ² = c²·D/(D − δ₀) (E11.4), f̂ a spread not a bound, gate f̂ ≤ 0.1 and residual ≤ 0.1, the band "[0.9, 1/0.9] if f ≤ f̂ ... not an error bound" — labelled correctly.
- No Gaussian, per-mode trust, fraction, partial-sum-as-result, bar or ranking. No OWNER QUESTION.

## S1 delta (rev 1.1 → rev 2)
- Rev 1.1 L12/L16: ĉ² against d_ref = −G_D⁺g_D keyed the D2 trigger (information + operator mixed). Rev 2 L21–24, L34, L39: memory-matched d_m^X on block μ; Q_op keys every operator branch and the D2 trigger; d_ref and the composite kept as record. CHANGES item 1 classifies it STRUCTURAL. **S1: RESOLVED.**
- W1 (units, L12) and W2 (Φ₁ at 64/250/1000, multiplicative bias, f̂, sd/√4, L25, L34) applied.

## R-H0 — PASS. Decision (L8–43), Needed? (L45–58), Lookups (L108–113) present; R-H0a answer correct.
## R-H0a — PARTLY_ANSWERED. Given: O4 (exact for Φ₁), E11 items 1–4 (now on span(μ)), E9, E10. Not given: η* vs s_A along Muon on the real loss; any statement on the polar map (DSCOUT L27); c²_op's values. Contract L46–50 matches.

## Prediction (theory admin; final values for rev 2)
- [theory, exact] ĉ²_op = c²_op·D/(D − δ₀) per solve; Q_op's bias factor (1 − f_SOAP)/(1 − f_Mu); with f ≤ f̂ ≤ 0.1 it lies in [0.9, 1.11] (a spread-based band).
- [fact-based; no statement on the polar map or on Muon's memory] c²_op(SOAP) 0.2–0.6 (SOAP's Kronecker eigenbasis approximates G_μ's per-tensor blocks; cross-tensor terms missed); c²_op(Muon) 0.1–0.5 (the polar map flattens the singular values that G_μ weights); Q_op in (0.5, 2) at both k 55%. Rule (2): (same) 40%, (u2) 35% (the memory-reference residual/f̂ gates at θ_500 may fail; F20 corner c, E9), (op-SOAP) 15%, (op-Mu) 10%. Changed from rev 1.1 only by stating the rule-(2) split for Q_op (rev 1.1 gave it for ĉ²).
- [fact-based] Rule (1) unchanged: η*_D between 0.5 and 3 late; (u) 35%, (c) 30%, (a) 20%, (b-mem) 10%, (b-op) 5%. Non-finite losses 0 (any inside ρ̂₃₂/2 = INVESTIGATE).
- Cost [computation]: as contract L82–86 (≈ 1.7e14 flops, ≈ 35 min wall, login-GPU class).

## Row
- R-H00 — PASS: decision (2) now has outcomes ((op-Mu) drafts D2; (op-SOAP)/(same) do not) and precision factor 2 outside 2 SE; effort small.
- R-H1 — PASS: m^Mu, m^SOAP named M-a stand-ins; d_m^X, d_ref set-D stand-ins; ρ̂₃₂ labelled; "best" not used. W4 (block projector) is an object-precision item for the code audit, below.
- R-H1b — traced: muon.py L35–40 (Nesterov input, polar update, shape factor); a1s3_split.py L6 (m.pt = the input of d_soap); stepgap.cg at bench/stepgap.py L94 (default iters=250, snaps ≤ 250: d1_scale.py must pass iters=1000 and snaps 64/250/1000); masked product as tb_split.py L24–26 (P_x G_D P_x); E9 projector a1late.py L323–395. New code bench/d1_scale.py: **the code audit must trace** (i) m^Mu after g_{k+1}, t = k+1; (ii) u = θ_{k+1} − θ_k of the replayed composite step, P_μ = the Muon group (Tb's mask precondition); (iii) the block projector = removal of null(G_D) ∩ span(μ) (W4); (iv) CG on G_μ with the masked product, residuals and Φ₁ at 64/250/1000, f̂; (v) c²_op = 1 − ê_c per E11 items 2, 4 on G_μ with (H2), (H3) printed (W5); (vi) η*s per O4 with H_ℓ, cap at ρ̂₃₂. PASS as a trace list.
- R-H2 — PASS: ρ̂₃₂ "a labelled estimate, not checked along Muon's direction; never 'inside R'" (L68); classification of non-finite steps (L95–96).
- R-H2a — PASS: f̂ labelled a spread, not a bound; gates stated; SE sd/√4.
- R-H3 — PASS with W3: order 1, R dropped, CE loss to order 2, finite K, CG iterations, set D as full data stated; the block restriction is defined (L19) but not labelled a truncation.
- R-H6 — PASS: thresholds 0.5, factor 2, 2 SE, 1e-4 nats, ≤ 0.1 residual and f̂ disclosed; interim test, decision precision stated (L43).
- R-H7 — PASS: no open result bears on this method; Tb signed, not run, shares states only (L56).
- R-H8 — PASS: proposer's predictions numeric and labelled fact-based; theory admin's above.
- R-H11 — PASS: 1 seed, CE, single-problem, preliminary (L112).
- R-H14 — PASS: new item (L113).
- WORDING (non-blocking): W3 — label the block restriction: "[truncation: steps restricted to block μ; cross-block G terms and the aux group dropped]" (extract items 2–3, contract L19). W4 — extract item 6 / L20: "projected onto range(G_μ) = the complement of null(G_D) ∩ span(μ)"; E9's scale direction θ_S is not in span(μ), so the block projector omits it (or prints the fraction of |P_μm^X|² it removes). W5 — print (H2) |P_range P_μm^X| > 0 and (H3) (P_μu_X)ᵀG_μ(P_μu_X) > 0 per optimizer and k.

R-H0a: PARTLY_ANSWERED
SIGN gate=D1 role=theory rule=R-H0a verdict=PARTLY_ANSWERED by=theory_admin:tm4 contract_md5=71156becbf2375f5e3ca253bc60a0457 items=R-H0a
ROW: PASS
SIGN gate=D1 role=theory rule=ROW verdict=PASS by=theory_admin:tm4 contract_md5=71156becbf2375f5e3ca253bc60a0457 items=R-H0p,R-H0,R-H00,R-H1,R-H1b,R-H2,R-H2a,R-H3,R-H6,R-H7,R-H8,R-H11,R-H14

# D1 rev 2.1 — theory admin, delta round (theory_admin:tm4 fork, 2026-11-30)
Brief: ACTIVE master am3 (socket 1205759, ROSTER.json at 2874501). Contract committed at 6fa65cb, md5 verified 01dc57a0e5d34b659cd1741ca9bc6c47; extract 2026-11-30_1725_active-admin_D1-rev2.1-theory-extract.md md5 0528c178e55093f1f667dffb6f1f45bd verified. R-H0p on the whole of rev 2.1; delta read against rev 2 (71156bec) by diff. The count rule and its range rule are copied from D3 rev 3.2 and were judged in tm4's D3 round 5 (D3_theory.md L240–290); that judgement is re-applied here to D1's text, not assumed: D1's own precision line (L54) and arms were checked.
RULES_AT: 1708912 HEAD: b3b7eef FRAME_DIFF: read (CHARTER appendix since 1708912: one login node; login-GPU runs as a class; never drop for drafting; two-blocks step-back for loops; reading the theory / workers as forks; structural changes after a pass; MACHINERY workers; mechanical lines by script; derive, don't recombine (68c9b8f). None changes this row's items; derive-don't-recombine: D1 is a reference measurement of two published operators, allowed under its rule (2))
CONTRACT: bs_optimizer/active/inbox/2026-11-30_1725_active-admin_D1-o4-scale-on-muon-rev2.1.md md5 01dc57a0e5d34b659cd1741ca9bc6c47
DECISION: (2) whether D2's missing theory statement (the polar map linearised about m; DSCOUT L27) is drafted next, i.e. whether Muon's polar operator, against SOAP's on the same block, is where a step-level difference sits.
QUOTE: bs_optimizer/theory/ESTIMATORS.md | It is not the best step's excess. R is dropped and the order is 1.

## Theory-row miss on rev 2 (recorded for calibration)
- tm4's D1 rev 2 round (above, ROW PASS on 71156bec) passed rule (1)'s count keyed on the paired delta-method SE_R ("R(η*_B) > 0.5 at ≥ 2 ... SE_R by the paired per-sequence delta method on F plus the η's set-D SE", rev 2 Readout (1)), the same first-order-SE_R flaw tm4 had already found in D3 rev 3 (S1, D3_theory.md L101–153) and rev 3.1 (C1). The rev 2 round checked only S1 (readout (2)) and did not re-read rule (1) against that finding. Found at staging (am3 / coordinator). This is a theory-row miss: a calibration-case candidate for the coordinator (charter §9 "Learn from every failure"). Lesson applied here: every round re-checks each decision rule against findings already made on sibling contracts.

## RULINGS (BEST_STEP.md, verbatim; obeyed?)
- L9: "The only cap is the edge of $R$ (§3). There is no ball, damping, radius, fraction or trust level, and no frozen kernel; nothing is truncated." — obeyed: every η, s_A and the range-rule points capped at the labelled ρ̂₃₂ (L32, L79); O4 and E11 are order-1 R-dropped stand-ins, not the best step.
- L21: "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." — obeyed: the SE_η propagation is labelled a truncation (L28), not a result.
- L23: "No distributional form (no Gaussian) is assumed. No per-mode trust levels." — obeyed in the text; but the 2-SE guarantee of the range rule depends on the unmeasured law of δ = η̂ − η (S2 below).
- §8 L191: "Anything about more than one step or about the final loss." — obeyed (L6).

## R-H0p (premise), on the whole of rev 2.1: PASS
- Objects and readings unchanged from rev 2 except the count: η*_B, η*_m, η*_D are O4's Φ₁ minimisers [truncation: order 1, R dropped, kernel at θ; CE G to order 2] (L18); s_A the capped real-loss line optimum on the independent set A (L18, E7); c²_op on block μ as rev 2. The new count (L27–30): R = N/Dn is a ratio of means over F (L26), so for Dn > 0, R > 0.5 ⟺ mean(Z) > 0 exactly; resolvability Dn ≥ 2 SE_Dn and ≥ 1e-4 is checked before the side (L29); Z_i paired per sequence on F's 2048 sequences (L28); s_A and the η*s are chosen on A and D, not on F (no selection on F). R and SE_R a labelled readout only (L26, extract item 3); no branch reads R directly (rule (1) L37–43 reads "counts", defined by Z). Gate of readout (2) on the two memory-matched solves only (L45); d_ref and the composite record-only. The range rule is a decision rule on an estimate's range, not a claim about a theory object; its defect is R-H2a (S2), not a premise error. No end-loss claim, bar, fraction of R, Gaussian, per-mode weight. No OWNER QUESTION.

## Delta (rev 2 → rev 2.1)
1. **Count by Z (CHANGES 1): applied correctly** (L27–30, extract items 1, 3).
2. **Range rule "r_η > 0.3 or t₂ > t₁ → indeterminate" (L31–35, extract item 2): STRUCTURAL S2 (R-H2a), inherited from D3 rev 3.2 S2 (D3_theory.md L240–290).** Re-derived for D1's arms: N(η+δ) = N(η) + N'δ + ½N''δ² + O(δ³) (ΔL_F analytic inside ρ(u), O5); t₂ (L32, central second difference with SE_η step) = ½|N''|SE_η² is the magnitude of the second-order term and its mean (a bias of sign N''); t₁ = |N'|SE_η.
   - (i) At an arm near the line optimum N' → 0 (s_A maximises ΔL_F along u, F ≈ A), so t₁ → 0 < t₂ for any SE_η > 0 and the rule marks the arm indeterminate exactly where R ≈ 1. Hits (b-mem) (needs R(η*_D) above 0.5, L40), (b-op) (needs R(η*_m) above 0.5, L41): they cannot fire when O4 on D or on the memory recovers the scale; the rule selects on the outcome.
   - (ii) Where t₂ ≤ t₁, SE(Z)² = SE_paired² + t₁² omits the bias (≤ t₂) and the variance t₂²(k_δ − 1); at t₂ = t₁ the 2-SE margin keeps only 1/√k_δ of the true SE (0.58 at k_δ = 3, less for heavier tails; k_δ unmeasured, L23). "read only outside 2 SE" (L54) is then not true. Hits (c) (R(η*_D) below 0.5, L42) as well.
   - **Fix (exact in N, same cost):** score ΔL_F on F at η̂ − 2SE_η and η̂ + 2SE_η (clipped to [0, ρ̂₃₂], flagged) in place of η̂ ± SE_η; an arm-state counts above 0.5 only if mean(Z) ≥ 2 SE_paired(Z) at all three points η̂, η̂ ± 2SE_η, below only if mean(Z) ≤ −2 SE_paired(Z) at all three, else indeterminate. Keep r_η > 0.3 → indeterminate (below), t₁, t₂ and SE(t₂) as printed readouts. Applies to η*_m and η*_D; η*_B has no sampling SE (L31), unchanged.
3. **The 0.3 limit for D1:** D1's precision line is "η to ±10%" (L54), the same as D3's. η̂ = −ā/b̄ is a ratio of set-D means whose delta-method SE_η is first order with relative error O(r_η²) (dominated by (SE_b̄/b̄)²); r_η² ≤ 0.1 ⟺ r_η ≤ 0.32. So 0.3 is derived at first order from D1's own ±10% η precision, as **the validity limit of SE_η itself**, not the range of the propagation through N (that fails at SE_η ≈ 2|N'/N''|). R-H6 (c) is met by this derivation; the rationale text (L34) names the wrong quantity → WORDING W8.
4. **Solve gate (CHANGES 2): applied** (L45). The bias band "(1 − f_SOAP)/(1 − f_Mu) in [0.9, 1/0.9] if f ≤ f̂ ... a spread-based band, not an error bound" (L46) is labelled correctly.
5. **c²_op with operator flop cost per optimizer (CHANGES 3): applied** (L53), "different trajectories" labelled.
6. **Rev 2 WORDING W3, W4, W5: NOT applied** (no hit for a block-restriction truncation label; L20 and extract item 4 still say "projected onto range(G), E9", not range(G_μ); (H2)/(H3) printed only for the η*s on G_D, L113). Carried below; W4 remains a code-audit item.

## R-H7: every quantity the branches read, against open results
- Rule (1) reads N, Dn on F at η*_B, η*_m, η*_D, s_A, and ρ̂₃₂ (batch k32); rule (2) reads c²_op from two CG solves on block μ. Open results checked (active/gates/notes/*_theory.md, active/inbox why-tasks): MSEgap miss (ppool on MSE) — no gain estimator in D1, CE only; OH1v4 CE N̂_eff/T* misses — not read; p7r5_item2 (rho_of overflow, x outside range(G_lag)) — D1's ρ̂₃₂ is on d_k/|d_k| (L12) and the CG right-hand sides are projected (W4); D3 S2 — the same rule as S2 here, open on both; D6 MSE hold, DERIV — not read. No branch rests on an open miss other than S2 itself. PASS.

## Items (rev 2.1)
- R-H0 — PASS (Decision L8–54, Needed? L56–69, Lookups L119–124).
- R-H0a — PARTLY_ANSWERED (unchanged: O4 exact for Φ₁; E11 on span(μ); E9; E10; not given: η* vs s_A along Muon, the polar map, c²_op's values).
- R-H00 — PASS (decisions, precision factor 2 outside 2 SE, η ±10%, effort small).
- R-H1 — PASS (stand-ins labelled; "best" not used).
- R-H1b — new code bench/d1_scale.py; the code audit must trace, in addition to rev 2's list (i)–(vi): Z_i pairing per sequence on F; resolvability before the side; the three-point side rule at η̂, η̂ ± 2SE_η (under the fix); clipping and flag; r_η > 0.3 → indeterminate; t₁, t₂, SE(t₂) printed; the gate on the two memory-matched solves only. PASS as a trace list.
- R-H2 — PASS. **R-H2a — FAIL (S2).** R-H2b0/R-H2b — N/A (no runs). R-H3 — PASS with W3 and W8. R-H6 — PASS (0.3 derived as SE_η's validity limit from D1's ±10% η precision; other thresholds disclosed). R-H7 — PASS. R-H8 — PASS (prediction below; cost ≈ 1.7e14 flops, arithmetic of the +1.5e3 F checks: 2 × 6 × 2 × 64 = 1,536 F). R-H11 — PASS (1 seed, CE, single-problem, preliminary; W7). R-H14 — PASS (each revision narrows a finding; not a loop).
- **WORDING (non-blocking):** W3 (rev 2) label "[truncation: steps restricted to block μ; cross-block G terms and the aux group dropped]". W4 (rev 2) "projected onto range(G_μ) = the complement of null(G_D) ∩ span(μ)"; E9's scale direction θ_S is not in span(μ) — omit it from the block projector or print the fraction of |P_μm^X|² it removes. W5 (rev 2) print (H2) and (H3) for the block readout per optimizer and k. W7 "per state, 2 SE; no family-wise error claim" (L123). W8 re-word L34: 0.3 is the validity limit of the ratio estimator's SE_η (first order in r_η, from the ±10% η precision); the propagation's truncation is "first order in SE_η·|N''/N'|" (L28, extract item 2), not "in SE_η/|η|". W9 print SE(t₂).

## Prediction (theory admin; rev 2.1)
- [exact] η*_B/η*_m = uᵀG_D u / uᵀG_B u; η*_m/η*_D = m^Mu·u / g_D·u; ĉ²_op = c²_op·D/(D − δ₀).
- [facts-based, 1 seed] As written (t₂ > t₁ rule): η*_D or η*_m indeterminate at ≥ 1 resolvable late state 60%, mostly near-optimal arms; rule (1): (u) 40%, (c) 30%, (a) 20%, (b-mem) 6%, (b-op) 4%. With the S2 fix: as rev 2 — (u) 35%, (c) 30%, (a) 20%, (b-mem) 10%, (b-op) 5%. r_η > 0.3 for η*_D at ≥ 1 resolvable late state 35%.
- Rule (2) unchanged: (same) 40%, (u2) 35%, (op-SOAP) 15%, (op-Mu) 10%. Non-finite losses 0. No end-loss prediction (L191).

VERDICT: BLOCK
R-H0a: PARTLY_ANSWERED
SIGN gate=D1 role=theory rule=R-H0a verdict=PARTLY_ANSWERED by=theory_admin:tm4 contract_md5=01dc57a0e5d34b659cd1741ca9bc6c47 items=R-H0a
ROW: FAIL
SIGN gate=D1 role=theory rule=ROW verdict=FAIL by=theory_admin:tm4 contract_md5=01dc57a0e5d34b659cd1741ca9bc6c47 items=R-H0p,R-H0,R-H00,R-H1,R-H1b,R-H2,R-H2a,R-H3,R-H6,R-H7,R-H8,R-H11,R-H14

# D1 rev 2.2 — theory admin, delta round (theory_admin:tm4 fork, 2026-11-30)
Brief: ACTIVE master am3 (socket 1205759, ROSTER.json). Contract md5 verified 8bcde02fd66048fc4073955bc688f5b7; delta read against rev 2.1 (01dc57a0) by diff. The three-point rule is tm4-sourced text (D3 rev 3.3 S2 fix): re-derived here for D1's arms, not accepted (FORK_CHECKLIST item 3).
RULES_AT: 1708912 HEAD: 059c047 FRAME_DIFF: read (CHARTER appendix: one login node; login-GPU runs as a class; D6 rev 4 / never drop for drafting; two-blocks step-back is for loops; reading the theory, workers as forks; structural changes after a pass; MACHINERY workers; mechanical lines by script; derive, don't recombine; where code runs; cheaper calibration. SWARM_SETUP: structural-vs-wording line. None changes this row's items)
CONTRACT: bs_optimizer/active/inbox/2026-11-30_1735_active-admin_D1-o4-scale-on-muon-rev2.2.md md5 8bcde02fd66048fc4073955bc688f5b7
DECISION: (2) whether D2's missing theory statement (the polar map linearised about m; DSCOUT L27) is drafted next, i.e. whether Muon's polar operator, against SOAP's on the same block, is where a step-level difference sits.
QUOTE: bs_optimizer/theory/ESTIMATORS.md | It is not the best step's excess. R is dropped and the order is 1.

## RULINGS (BEST_STEP.md, verbatim; obeyed?)
- L9: "The only cap is the edge of $R$ (§3). There is no ball, damping, radius, fraction or trust level, and no frozen kernel; nothing is truncated." — obeyed: every η, s_A and band point is capped at the labelled ρ̂₃₂ (L32, L35); O4/E11 are labelled order-1 stand-ins.
- L21: "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." — obeyed.
- L22: "Null space: nothing in the kernel's null space is fitted; the kernel is the one at the end of the step." — kernel at θ labelled a truncation (DESIGN L78 cited, L17); block projection onto range(G_μ) (L20).
- L23: "No distributional form (no Gaussian) is assumed. No per-mode trust levels." — obeyed: the three-point rule needs no law of δ (L33); 2 SE is a convention (L37, L125).
- §8 L191: "Anything about more than one step or about the final loss." — obeyed (L6).

## R-H0p (premise), on the whole of rev 2.2: PASS
Objects and readings as rev 2.1 (O4's η*s [order 1, R dropped, kernel at θ; CE G to order 2], s_A on the independent set A, ρ̂₃₂ on d_k/|d_k|, c²_op on block μ against each optimizer's own memory [truncation: block μ, cross-block and aux dropped; L20]). Readout (2) reads a kept fraction (E11 item 2 with ḡ := P_μm^X), not a per-flop value: L51 "keeps ≥ 2× SOAP's operator's fraction of its own memory's order-1 decrease", L63 "Not decided: … c²_op's value". No theory object is an option; no bar; no end-loss reading.

## Delta (rev 2.1 → rev 2.2)
1. **Three-point rule (CHANGES 1): transfers to D1, with one gap (S3).** N = ΔL_F(η) − ΔL_F(1), Dn = ΔL_F(s_A) − ΔL_F(1) (L26): Dn does not depend on η, so Z(η) = ΔL_F(η) − ΔL_F(1) − 0.5·Dn has ΔL_F's shape along u, and W10's hypothesis is the right one (L34). s_A exists on the independent set A (L18), so the free check exists. Clipping at [0, ρ̂₃₂] and the lower-clip argument are stated (L32, L36). t₂ > t₁ is gone; t₁, t₂, SE(t₂), "n/a (clipped)" are readouts (L36).
   - **S3 STRUCTURAL (R-H2a; checklist item 2): the "below 0.5" side is counted exactly where the contract's own hypothesis fails.** L34: "The three points bound N over the band only where ΔL_F has no interior extremum inside it (concave near the line optimum, or monotone)". A concave ΔL_F whose line optimum lies inside the band HAS an interior extremum, a maximum. For "above" the rule needs min over the band ≥ threshold, and a concave function's minimum over an interval is at an endpoint, so "above" is safe. For "below" it needs max over the band ≤ threshold, and three points do not bound a concave function's interior maximum. The case is concrete: if the line optimum (≈ s_A) lies in [η̂ − 2SE_η, η̂ + 2SE_η], Z there is ≈ Dn − 0.5·Dn = 0.5·Dn > 0, so the arm-state must not count "below", yet all three points can sit at ≤ −2 SE_paired (r_η up to 0.3 gives a band of ±60% of η̂). The s_A-in-band check is printed only (L34, L118), so the rule does not act on it. Hits (b-mem) (R(η*_m) below, L42) and (c) (R(η*_D) below, L44). **Fix (free; ΔL_F(s_A) is already computed for Dn):** an arm-state counts "below 0.5" only if, in addition, s_A ∉ [η̂ − 2SE_η, η̂ + 2SE_η], or Z(s_A) (s_A clipped into the band) is also ≤ −2 SE_paired; otherwise indeterminate. "Above" unchanged. Restate L34 as "the three points bound the band's minimum where ΔL_F is concave or monotone on it (sufficient for 'above'); for 'below' the band's maximum is bounded only with the s_A point".
   - The same gap is in D3 rev 3.3 L9, which tm4's rev 3.3 round passed (D3_theory.md L291–347): a theory-row miss there, for the coordinator; D3 needs the same one-clause fix.
2. **S4 STRUCTURAL (R-H2a; checklist item 2), present since rev 2 and missed by tm4's rev 2 and rev 2.1 rounds:** rule (2) reads Q_op ± 2 SE_Q with "SE_Q by the delta method" (L46) on a ratio of two c²'s whose SEs come from 4 quarters of D (sd/√4, 3 dof). The first-order SE of a ratio breaks down when the denominator's relative SE is not small (the FL22–FL24 pattern), and the branches (op-Mu) Q ≥ 2, (op-SOAP) Q ≤ 0.5 and (same) read Q exactly at those thresholds. **Exact, free fix (as D3's Z):** for c²_SOAP resolved (c²_SOAP ≥ 2 SE), Q ≥ 2 ⟺ V₂ = c²_Mu − 2c²_SOAP ≥ 0 and Q ≤ 0.5 ⟺ V_½ = 2c²_Mu − c²_SOAP ≤ 0; SE(V₂) = √(SE_Mu² + 4SE_SOAP²), SE(V_½) = √(4SE_Mu² + SE_SOAP²) (independent trajectories: exact linear propagation, no truncation). (op-Mu) if V₂ ≥ 2 SE(V₂) at both k; (op-SOAP) if V_½ ≤ −2 SE(V_½); (same) if V₂ ≤ −2 SE(V₂) and V_½ ≥ 2 SE(V_½); c²_SOAP unresolved → (u2). Q_op and SE_Q stay as a labelled readout. Also label the 4-quarter SE "3 dof; 2 SE is a convention (t₃: ≈ 86% two-sided)" (WORDING).
   - Record: S4 was present in rev 2 (71156bec) and rev 2.1 (01dc57a0); tm4's rounds on both passed rule (2)'s SE_Q. A second theory-row miss on D1, calibration candidate.
3. **W8, W10, W11, W3, W4, W5, W7, W9: applied verbatim** (L35, L34, L36, L20, L20/L116, L61, L37/L125, L36). W4's projector and removed fraction remain a code-audit item.
4. Nothing else structural changed (diff: title, RULES_AT, L20, L27–37, L42–44 wording "three-point rule", L61, L90–93 prediction, L116–118, L125, CHANGES).

## R-H7 (checklist item 1): every quantity the branches read, against open results
Rule (1): N, Dn on F at η*_B, η*_m, η*_D, s_A; ρ̂₃₂ (batch k32, on d_k/|d_k|). Rule (2): c²_op from two CG solves on block μ. Open: MSEgap (ppool) — no gain estimator in D1, CE only; OH1v4 CE N̂_eff/T* — not read; p7r5_item2 — ρ̂ normalised (L12), right-hand sides projected (L20); DERIV audit stage 3 (an operator piece's per-flop value under noise is δ(D₁cos²) − δI − δX) — D1 reads a kept fraction at full information for its own memory, not a per-flop value (L51, L63); no branch reads a value → WORDING W17 (label Q_op "operator kept fraction at full information for its own memory, not per-flop value under noise"); D6 MSE hold — not read. PASS apart from S3 and S4 (method, not open-result dependence).

## Items (rev 2.2)
- R-H0 — PASS. R-H0a — PARTLY_ANSWERED (unchanged). R-H00 — PASS. R-H1 — PASS. R-H1b — new code bench/d1_scale.py; the code audit traces rev 2.1's list plus: the three-point rule with clipping, the s_A-point clause (S3 fix), V₂ and V_½ with their SEs (S4 fix), the block projector without θ_S and its removed fraction. PASS as a trace list.
- R-H2 — PASS. **R-H2a — FAIL (S3, S4).** R-H3 — PASS. R-H6 — PASS (0.3 derived; thresholds disclosed). R-H7 — PASS. R-H8 — PASS (prediction below). R-H11 — PASS (1 seed, CE, single-problem, preliminary; W7). R-H14 — PASS (each revision narrows findings).
- WORDING: W17 (above); W18 label the quarter SEs "3 dof; 2 SE a convention".

## Prediction (theory admin; rev 2.2)
- [exact] as rev 2.1.
- [facts-based, 1 seed] Rule (1) with S3's fix: (u) 35%, (c) 30%, (a) 20%, (b-mem) 10%, (b-op) 5%; as written (S3 open) (c) and (b-mem) can be overcounted at near-optimal arms: s_A in a counting "below" band at ≥ 1 late state 20%. Rule (2) with S4's fix: (same) 35%, (u2) 40%, (op-SOAP) 15%, (op-Mu) 10% (more (u2) from c²_SOAP unresolved at 3 dof). Non-finite losses 0. No end-loss prediction (L191).

VERDICT: BLOCK
R-H0a: PARTLY_ANSWERED
SIGN gate=D1 role=theory rule=R-H0a verdict=PARTLY_ANSWERED by=theory_admin:tm4 contract_md5=8bcde02fd66048fc4073955bc688f5b7 items=R-H0a
ROW: FAIL
SIGN gate=D1 role=theory rule=ROW verdict=FAIL by=theory_admin:tm4 contract_md5=8bcde02fd66048fc4073955bc688f5b7 items=R-H0p,R-H0,R-H00,R-H1,R-H1b,R-H2,R-H2a,R-H3,R-H6,R-H7,R-H8,R-H11,R-H14

# D1 rev 2.3 — theory admin, delta round (theory_admin:tm4 fork, 2026-11-30)
Brief: ACTIVE master am3 (socket 1205759, ROSTER.json). Contract md5 verified bbb7d4e7d4bd4c21f896bcbd86c27466; delta read against rev 2.2 (8bcde02f) by diff. S3 and S4 fixes are tm4-sourced: re-derived here, not accepted (FORK_CHECKLIST item 3).
RULES_AT: 1708912 HEAD: b77330c FRAME_DIFF: read (CHARTER appendix as listed in the rev 2.2 section, plus: where code runs; cheaper calibration; workers as forks of the active master. None changes this row's items)
CONTRACT: bs_optimizer/active/inbox/2026-11-30_1745_active-admin_D1-o4-scale-on-muon-rev2.3.md md5 bbb7d4e7d4bd4c21f896bcbd86c27466
DECISION: (2) whether D2's missing theory statement (the polar map linearised about m; DSCOUT L27) is drafted next, i.e. whether Muon's polar operator, against SOAP's on the same block, is where a step-level difference sits.
QUOTE: bs_optimizer/theory/ESTIMATORS.md | It is not the best step's excess. R is dropped and the order is 1.

## RULINGS (BEST_STEP.md, verbatim; obeyed?)
- L9: "The only cap is the edge of $R$ (§3). There is no ball, damping, radius, fraction or trust level, and no frozen kernel; nothing is truncated." — obeyed: η, s_A and band points capped at the labelled ρ̂₃₂ (L32); O4/E11 labelled order-1 stand-ins.
- L21: "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." — obeyed.
- L22: "Null space: nothing in the kernel's null space is fitted; the kernel is the one at the end of the step." — kernel at θ labelled a truncation (L17); block projection onto range(G_μ) (L20).
- L191: "Anything about more than one step or about the final loss." — obeyed: "No reading attributes the end-loss gap (L191 …)" (L7); no end-loss prediction.

## R-H0p on the whole of rev 2.3 — PASS
Options and readings in BEST_STEP terms: (1) whether O4's order-1 scale along Muon's own step recovers the real-loss line optimum (a one-step computation at saved states, stand-ins labelled; allowed); (2) whether Muon's operator keeps more of its own memory's order-1 decrease than SOAP's on block μ (E11 item 2 on a block truncation, labelled "kept fraction at full information for its own memory, not a per-flop value under noise", L46; allowed as a reference measurement under CHARTER L422 rule (2)). No cap option, no bar, no Gaussian, no per-mode trust level, no end-loss claim, no estimator called the theory's object (m^Mu "[stand-in for Theorem 10's conditional-mean ḡ …]", L15).

## S3 (rev 2.2) against the diff — NOT resolved; new STRUCTURAL S5 (R-H2a)
Quote (L33): "below only if mean(Z) ≤ −2 SE_paired(Z) at all three **and**, in addition, s_A ∉ [η̂ − 2SE_η, η̂ + 2SE_η] or Z(s_A) (s_A clipped into the band; ΔL_F(s_A) is already computed for Dn) is also ≤ −2 SE_paired".
Re-derivation:
1. **The Z(s_A) clause is vacuous.** N = ΔL_F(η) − ΔL_F(1) and Dn = ΔL_F(s_A) − ΔL_F(1) (L26), so Z(s_A) = Dn − 0.5·Dn = 0.5·Dn, and a counted state is resolvable, Dn ≥ 2 SE_Dn > 0 (L29). So Z(s_A) ≤ −2 SE never holds (up to clipping of s_A into the band): the rule is in effect "below only if the three points clear and s_A ∉ band". That reading is sound as far as it goes (if s_A is in the band, the band holds a scale with Z = 0.5Dn > 0, so "below" is correctly refused), but the text should say so (W19).
2. **The s_A clause is not a bound on the band maximum.** "Below" needs max over the band of Z ≤ −2 SE. Under W10's hypothesis (ΔL_F concave on the band), the maximum is at F's own maximiser η_F* when it is interior; s_A is A's maximiser, an independent estimate of the same line optimum, so s_A ∉ band does not imply η_F* ∉ band. In the case η_F* ∈ band, s_A ∉ band: Z(η_F*) ≥ Z(s_A clipped)… and the true band maximum exceeds the largest of the three points by up to ½|N''|·(distance from η_F* to the nearest scored point)², which the rule neither bounds nor prints. The case needs only the A-vs-F optimum difference to straddle a band edge; at r_η up to 0.3 the band is ±60% of η̂, so it is not excluded. The rule's error is unstated where the decision is read (checklist 2), and an exact, free alternative exists → R-H2a FAIL, STRUCTURAL.
3. **Exact, free fix (no extra F-score).** With scored points a < c < b (a = η̂ − 2SE_η, c = η̂, b = η̂ + 2SE_η, after clipping), a concave function on [a, b] satisfies, by the chord-extension property of concave functions:
   - on [a, c]: f(x) ≤ f(c) + (f(c) − f(b))·(c − x)/(b − c), so max ≤ E_a := f(c) + (f(c) − f(b))·(c − a)/(b − c) when f(c) ≥ f(b), else ≤ f(c);
   - on [c, b]: max ≤ E_b := f(c) + (f(c) − f(a))·(b − c)/(c − a) when f(c) ≥ f(a), else ≤ f(c).
   Rule: an arm-state counts "below 0.5" only if each of Z(a), Z(c), Z(b), E_a, E_b is ≤ −2 SE_paired (each a fixed linear combination of the paired per-sequence Z_i on F, so its SE_paired is exact; no selection, since all five are required). This bounds the band maximum exactly when ΔL_F is concave on the band, and reduces to the endpoints when it is monotone, so it is valid under W10's hypothesis as stated (L34). Keep the s_A-in-band check as the printed W10 check and as the stated reason "s_A ∈ band ⇒ indeterminate".
4. **"Above" is correct as written**: it needs the band minimum, which for a concave or monotone function on an interval is at an endpoint; the three points cover it.
5. **The same gap is in D3 rev 3.4** wherever D3's Dn is also scored at s_A on F and its "below" clause uses s_A: the same five-statistic fix applies there.

## S4 (rev 2.2) against the diff — equivalences correct; new STRUCTURAL S6 (R-H2a) on the SE
Quote (L46): "SE(V₂) = √(SE_Mu² + 4SE_SOAP²) … (independent trajectories: exact linear propagation, no truncation)".
- Equivalences: for c²_SOAP > 0 (resolved), V₂ ≥ 0 ⟺ Q ≥ 2 and V_½ ≤ 0 ⟺ Q ≤ ½; rule (2)'s branches map consistently (op-Mu: V₂ ≥ 2 SE(V₂); op-SOAP: V_½ ≤ −2 SE(V_½); same: V₂ ≤ −2 SE(V₂) and V_½ ≥ 2 SE(V_½); precedence total, (u2) fallback printed). Correct.
- **The SE formula rests on the wrong independence.** The SEs are D-sampling SEs: "sd/√4 over 4 disjoint 256-sequence quarters of D" (L46), and D is one fixed set (L80: "D (1024 sequences, seed 31001)") used for both optimizers (G_μ = P_μG_DP_μ, L19). The trajectories are independent, but the sampling error of c²_Mu and c²_SOAP comes from the same 4 quarters of the same sequences, so Var(V₂) = Var_Mu + 4Var_SOAP − 4Cov(c²_Mu, c²_SOAP), with the covariance of unknown sign. The stated formula is exact only if that covariance is 0, which nothing shows; with a negative covariance it understates the SE exactly where the branch is read. Exact, free fix: compute V₂,q = c²_Mu,q − 2c²_SOAP,q and V_½,q per quarter q on the same quarter, and SE(V) = sd_q(V_q)/√4 (3 dof, paired); likewise SE(c²_SOAP) for resolvability. Not first-order; no extra solve beyond what per-quarter c² already needs. → R-H2a FAIL, STRUCTURAL.
- WORDING W20: state whether each c²_X is the full-D value or the mean of the four quarter values; with quarter SEs the point estimate should be the quarter mean (otherwise the SE is first order in the quarter spread of a ratio; the denominators uᵀG_μu, d_mᵀG_μd_m are > 0 by (H3), so this is not a near-zero-denominator case — checklist 2 satisfied there). If per-quarter c² needs per-quarter G_μ and d_m, say whether the CG reference is solved per quarter and update the cost line.
- WORDING W21: the CG-inexactness band is stated for Q ("multiplicative bias … in [0.9, 1/0.9]", L49), but rule (2) now reads V. For V the bias is additive: V̂₂ − V₂ = c²_Mu f_Mu/(1 − f_Mu) − 2c²_SOAP f_SOAP/(1 − f_SOAP), of either sign, |·| ≤ (f/(1 − f))(c²_Mu + 2c²_SOAP) for f ≤ f̂. Restate the band for V₂ and V_½ (still spread-based, not a bound).
- W18 verified (3 dof, t₃ ≈ 86% two-sided; P(|t₃| < 2) = 0.861). W17 verified verbatim (L46).

## Checklist 2 on every stated SE
- SE_paired(Z) at a fixed η: linear in the per-sequence terms, exact. Breaks only through the η-band, handled by the three-point rule (S5 for "below").
- SE_η of η*_m, η*_D: ratios with denominator uᵀG_Du > 0 by (H3); the numerator m·u or g_D·u can approach 0, making r_η large → r_η > 0.3 indeterminate (L35). Handled.
- SE_R, SE_Q: delta-method readouts only, labelled first order, not read. Handled.
- SE(V): see S6. t₂, SE(t₂): printed readouts only.

## Checklist 1 (R-H7): quantities the branches read vs open misses
m^Mu (published Muon state), g_D, G_D/G_B with H_ℓ (CE), s_A (real loss on A), ρ̂₃₂ caps (CE; F21: within 2× at all 40 CE points, along SOAP/GN directions — along Muon's direction not measured; rough R suffices, CHARTER L401, and cap-set states are flagged), the CG references (gated). No pooled gain (MSEgap, OH1v4 ppool misses do not apply); no MSE leg; no lag (p7r5_item2's lagged range issue does not apply; u normalised before the root test, L12). The DERIV audit's stage-3 point (an operator piece's value under noise is δ(D₁cos²) − δI − δX) is addressed by W17's label; no branch reads Q as a per-flop value. PASS.

## Nothing else structural vs rev 2.2
The diff (title, header, L33–L34, L46, rule (2), predictions, code items L118, CHANGES rev 2.3) contains only the S3, S4, W17, W18 changes and the inserted prediction. Classification in CHANGES is right (1, 2 STRUCTURAL; 3–5 WORDING).

## Row
- R-H0: PASS (Decision, Needed?, Lookups present). R-H0a: PARTLY_ANSWERED (O4, E11 give the objects exactly as computations; η* vs s_A along Muon and c²_op's values are not decided).
- R-H00: PASS (two downstream decisions named, precision factor 2 and η ±10%, small effort).
- R-H1: PASS (stand-ins named: m^Mu, m^SOAP, η*_D set-D reference, ρ̂₃₂ estimate, block truncation).
- R-H1b: code audit owed: the five-statistic "below" rule (S5 fix) and the per-quarter paired V (S6 fix), plus the items listed at L115–L118.
- R-H2: PASS (ρ̂₃₂ labelled an estimate; cap-set flags).
- R-H2a: FAIL — S5 (band maximum not bounded for "below"; exact free fix exists), S6 (SE(V) assumes zero covariance across a common D; exact free paired fix exists).
- R-H3: PASS (truncations labelled: order 1, block, CE loss order 2, finite K).
- R-H6: PASS (0.3 derived from ±10%; 2 SE a disclosed convention; 1e-4 floor KG1).
- R-H7: PASS (checklist 1). R-H8: prediction below. R-H11: PASS (1 seed, preliminary, labelled). R-H14: PASS.

## Prediction (fact-based, 1 seed; [exact] parts as rev 2.2)
- Rule (1) with the S5 fix: (u) 35%, (c) 30%, (a) 20%, (b-mem) 10%, (b-op) 5% (unchanged; the five-statistic rule turns ≤ 1 late "below" arm-state into indeterminate with probability 25%).
- Rule (2) with the S6 fix: (same) 35%, (u2) 40%, (op-SOAP) 15%, (op-Mu) 10% (unchanged; Cov(c²_Mu, c²_SOAP) over common quarters > 0 at both k 60%, which makes the paired SE smaller than the stated one).
- Non-finite losses 0. No end-loss prediction (L191).

## Cross-check with the parallel D3 rev 3.4 round (bs_optimizer/active/gates/notes/D3_theory.md L348–387)
That round reached the same verdict independently: the s_A clause is not a bound (its toy, `$SCRATCH/hn_logs/held/masters/theory4/D3_r34_check/tent.py` md5 b5e6e706…: the three points plus Z(s_A) under-read the band maximum in 99,227 of 200,000 concave cases), and the same exact free fix (its notation: band [a, c], midpoint b; five statistics Z(a), Z(b), Z(c), 2Z(b) − Z(a), 2Z(b) − Z(c), clipped-spacing weights h₁/h₂; 0 violations in 200,000). The five statistics above (midpoint written c here) are the same rule; D1 and D3 should use one wording.

## Required fixes
1. STRUCTURAL S5: replace the "below" clause by: counts below only if Z(a), Z(c), Z(b), E_a and E_b (definitions above, after clipping) are each ≤ −2 SE_paired; else indeterminate; keep "s_A ∈ band ⇒ indeterminate" as the printed reason. Same fix for D3 rev 3.4.
2. STRUCTURAL S6: SE(V₂), SE(V_½) and the c²_SOAP resolvability SE from per-quarter paired values on the common quarters of D (3 dof).
3. WORDING W19 (Z(s_A) = 0.5Dn > 0: the clause reduces to s_A ∉ band), W20 (point estimate = quarter mean; per-quarter solves and cost), W21 (CG band restated additively for V).

VERDICT: BLOCK
R-H0a: PARTLY_ANSWERED
SIGN gate=D1 role=theory rule=R-H0a verdict=PARTLY_ANSWERED by=theory_admin:tm4 contract_md5=bbb7d4e7d4bd4c21f896bcbd86c27466 items=R-H0a
ROW: FAIL
SIGN gate=D1 role=theory rule=ROW verdict=FAIL by=theory_admin:tm4 contract_md5=bbb7d4e7d4bd4c21f896bcbd86c27466 items=R-H0p,R-H0,R-H00,R-H1,R-H1b,R-H2,R-H2a,R-H3,R-H6,R-H7,R-H8,R-H11,R-H14

## Theory row, rev 2.6 (md5 62a588cb2c9641e18a9623e25661e0c6), theory_admin:tm5 (fork), 2026-11-30: delta on revs 2.4–2.6 (E12 adoption) after tm4's rev 2.3 round (S5, S6)
RULES_AT: cb34432 HEAD: 0547565 FRAME_DIFF: none

### RULINGS (BEST_STEP.md, verbatim; obeyed?)
- L9 "The only cap is the edge of $R$. There is no ball, damping, radius, fraction or trust level, and no frozen kernel; nothing is truncated." — obeyed: ρ̂₃₂ is a labelled estimate of the edge (L80); bands are clipped to it and flagged cap-set; no fraction is an input (r_max is a validity limit on SE_η, not a step input).
- L21 "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result." — obeyed: G at θ_k, order 1 (O4, E11) labelled truncations; no result is called the best step.
- L23 "No distributional form (no Gaussian) is assumed." — obeyed: 2 SE is E12 (e)'s convention; the t/z factors (C4) are labelled "under a normal-units reading", no probability claimed (L42).
- L191 "Anything about more than one step or about the final loss." — obeyed: one step at saved states; MF3 only motivates (L2, L6).

### R-H0p on the whole of rev 2.6 — PASS
Each reading restated: rule (1) counts, per state and arm, the side of 0.5 of the share of the line-optimum headroom an O4 scale recovers (paired Z on F, E12 (a)1, (d)), with η̂'s uncertainty handled by E12 (c)'s band rule, never by propagated SE; rule (2) compares two operators' kept fraction of their own memory's order-1 decrease on block μ (E11 item 2, a truncation: order 1, R dropped, block restriction) by per-quarter paired contrasts (E12 (a)3). No theory object is a design option (the cap stays the edge of R, estimated), no estimate is taken for the theory's quantity (m^Mu, m^SOAP, η*_D, c²_op each named a stand-in, L15–L23), no spread is called a bound (f̂ "a spread, not a bound", L25, L47), Muon is a reference (MF3 motivates; no bar, no "beats"), and decision (1)'s design would take its scale from O4 (a theory result), so it is a test of a theory piece, not a recombination (CHARTER appendix "derive, don't recombine" (2)). No §8 non-result is presented as theory.

### Instance vs E12 (judged equivalent, item by item; cm's W3 on MEASERR)
- E12 (a)1 + (d): Z_i = N_i − 0.5·Dn_i, units F's 2048 sequences independent of u, η's, s_A, batch k+1; resolvability first with floor 1e-4 (KG1); resolved negative Dn reported, not counted (L27). EQUIVALENT.
- E12 (a)4: R and its delta-method SE_R readout only (L26). EQUIVALENT.
- E12 (c)1(i): r_max = √p, p = 0.1 = D1's stated η precision (L55), r_max ≈ 0.316; r_η > r_max → indeterminate (L28). EQUIVALENT. (c)1(ii): no decision on propagated SE. EQUIVALENT.
- E12 (c)2 "above" (Z(a), Z(b), Z(c) each ≥ +2 SE) and (c)3 "below" (five points, own per-unit SEs C2, clipped-spacing weights and indeterminacy as h_R → 0 C3): L28. EQUIVALENT.
- E12 (c)4 at the cap: the band is clipped to [0, ρ̂₃₂]. Re-derived: the arm's applied scale is min(η, ρ̂₃₂), so Z over the applied band is Z on [a, min(c, cap)], scored on the real loss with no kink inside it; points at the cap are cap-set (L30). EQUIVALENT (the "does not straddle" wording is right for the applied scale).
- E12 (c)5: t₂ = ⅛|ΔL_F(c) + ΔL_F(a) − 2ΔL_F(b)| = ½N''SE_η² with the finite-difference N'' at spacing 2SE_η; printed only. EQUIVALENT.
- E12 (e) and C4: "2 SE" a per-state convention; 3 dof: t/z 1.43 at 90% one-sided, P(|t₃| > 2) = 0.139 (L42). Values agree with E12 C4. EQUIVALENT.
- E12 (a)3 for rule (2): V₂,q = c²_Mu,q − 2c²_SOAP,q, V_½,q likewise, units = 4 disjoint quarters of D common to both optimizers, SE = sd_q/√4, 3 dof (L42–L43); the covariance of the two c² over common quarters is carried exactly. EQUIVALENT. tm4's S6 (rev 2.3) is RESOLVED.
- tm4's S5 (rev 2.3, the s_A clause not bounding the band maximum) is RESOLVED by the five-point rule (rev 2.4, now E12 (c)3); s_A is not used for counting (L28).

### The listed STRUCTURAL changes (CHANGES rev 2.6 item 1), checked
- a. r 0.3 → √0.1: right form (E12 (c)1(i)). Changes only states with r_η ∈ (0.300, 0.316].
- b. resolved negative D̄n reported: E12 (d). No count changes.
- c. branch (a)'s 5-of-6 bare sign → "not resolved negative" (mean(N) > −2 SE(N)): N is linear in per-sequence terms, so SE(N) is exact (no first-order breakdown). Under N = 0 at every state, a state fails with ≈ 0.023 (normal-units convention, 2048 units) and P(≥ 2 of 6 fail) ≈ 0.007 (D1_26_check/quarter_bias.py tail, by hand: 1 − (1−p)⁶ − 6p(1−p)⁵). So the guard now blocks (a) only on a resolvable loss of η*_B against s = 1 — the intent (F17-type harm), and the side of 0.5 is carried by the R count. Direction right; it makes (a) more reachable when N ≈ 0 (prediction below).
- d. convex added to "below": E12 (c)3 C3, exact for convex. Re-derived also: for a unimodal Z concave between the far band point and its maximum, the secant extension still bounds Z (chord property), so the generic smooth line-optimum case is covered; a convex-flanked peak is not ([open], as E12 says).
- e. C4 restated: no decision changes. Agreed.

### Checklist (theory5/FORK_CHECKLIST.md)
1. R-H7: quantities read (η*_B, η*_m, η*_D, s_A, ρ̂₃₂, N, Dn, c²_op per quarter) against open misses and MISS-ROUTED lines in gates/notes and active/inbox: none bears (P6_aux_mse is MSE; P1_rough's k32 batch-above-reference miss is MSE and the cap is labelled an estimate here; MF3's lr_M margin carried L74). PASS.
2. First-order breakdowns: SE(Z), SE(N), SE(Dn) exact (linear per unit); SE_η first-order, used only for r ≤ r_max and never propagated (E12 (c)1); the band rule fails only for shapes E12 marks [open]; SE(V) exact for the per-quarter object (see W2 for which object). R's delta SE is a readout. No decision is read where a first-order form fails. PASS.
3. tm4-sourced text re-derived: the five-point rule (E12 (c)3, re-derived above), per-quarter pairing (re-derived; see W2), the CG band V̂₂ − V₂ = c²_Mu f_Mu/(1−f_Mu) − 2c²_SOAP f_SOAP/(1−f_SOAP) from ĉ² = c²/(1−f) (E11.4): correct.
4. R-H00 expected effort: present ("Effort: small.", L55) with the cost basis in the Cost section (≈ 1.7e14 flops, ≈ 35 min wall); the reason is not on the effort line (W1).

### Findings (all WORDING; none blocks)
- W1 (R-H00): give the effort line its one-line reason ("small: ≈ 35 min wall on one login-GPU lane, saved states, no training", from Cost).
- W2 (R-H1, labelling): since rev 2.5 the point estimate of c²_op is the quarter mean (L41), i.e. c²_op at the 256-sequence G_μ,q, not at G_μ on D; label it so ("[stand-in: 256-sequence quarter G]"). A toy (D1_26_check/quarter_bias.py, md5 23236976620031038d33e8bca31ea140; [model: random-feature toy, not the bench]) puts the quarter mean 11–12% below the full-set c² for both directions tested, a near-common shift; V₂ and V_½ read a factor-2 contrast, so a common multiplicative shift does not move their sign, and a differential shift of that size is well inside factor 2. Not decision-changing at the stated precision; labelling only.
- W3: code-audit item L120 still says "r_η > 0.3 → indeterminate"; L28 says r_max = √0.1 ≈ 0.316. Make L120 say r_max = √0.1 so the code implements L28 (the code auditor checks L28).
- W4 (E12 Scope "state and support"): the shape hypothesis is supported by the printed s_A-grid shape on A over the band (L28). Suggest the code print, per counted "below", whether that grid shape is concave, convex or monotone on the band, and the indeterminate reason "shape outside E12 (c)3" when it is not (a print, or a gate if the proposer prefers; either is acceptable).
- W5: the proposer and tm4 predictions (L85–L92) predate rev 2.6; keep them as record and add this round's (below).

### Row
- R-H0: PASS (Decision L8–L55, Needed? L57–L70, Lookups L123–L128).
- R-H00: PASS (decisions (1), (2); precision L55; effort L55 + Cost; W1).
- R-H1: PASS (stand-ins named L15–L25; W2 labelling).
- R-H1b: code not yet written (bench/d1_scale.py new); trace owed at the code stage on L115–L121, incl. W3.
- R-H2: PASS (ρ̂₃₂ labelled estimate, never "inside R", L80).
- R-H2a: PASS (exact paired SEs; band rule; S5 and S6 resolved).
- R-H3: PASS (order 1, block truncation, CE loss to order 2, CG iteration counts stated).
- R-H6: PASS (r_max derived from the stated precision; 1e-4 floor from KG1; 2 SE a labelled convention; f̂ ≤ 0.1 and residual ≤ 0.1 gates disclosed, decision not resting on their exact values beyond gating).
- R-H7: PASS (checklist 1). R-H8: PASS (predictions numeric; cost in flops and wall). R-H11: PASS (1 seed, preliminary, L127). R-H14: PASS (new item; revisions each bring a change).

### Prediction (theory admin tm5; fact-based, 1 seed; [exact] parts as tm4's L90)
- Rule (1): (u) 35%, (c) 28%, (a) 22%, (b-mem) 10%, (b-op) 5% (change c raises (a) by ≈ 2 points: the N guard now fails only on a resolvable loss).
- Rule (2): (same) 35%, (u2) 40%, (op-SOAP) 15%, (op-Mu) 10% (unchanged). Quarter-mean c²_op below the full-D value for both optimizers (60%, if a full-D block solve is ever printed).
- Non-finite losses 0. No end-loss prediction (L191).

DECISION: (2) whether D2's missing theory statement (the polar map linearised about m; DSCOUT L27) is drafted next, i.e. whether Muon's polar operator, against SOAP's on the same block, is where a step-level difference sits.
QUOTE: bs_optimizer/theory/ESTIMATORS.md | Two quantities measured on the same units u: form V_u = c₁,u − k·c₂,u per unit; SE = sd_u(V)/√n_u, n_u − 1 dof.

R-H0a: PARTLY_ANSWERED
SIGN gate=D1 role=theory rule=R-H0a verdict=PARTLY_ANSWERED by=theory_admin:tm5 contract_md5=62a588cb2c9641e18a9623e25661e0c6 items=R-H0a
ROW: PASS
SIGN gate=D1 role=theory rule=ROW verdict=PASS by=theory_admin:tm5 contract_md5=62a588cb2c9641e18a9623e25661e0c6 items=R-H0p,R-H0,R-H00,R-H1,R-H1b,R-H2,R-H2a,R-H3,R-H6,R-H7,R-H8,R-H11,R-H14

## R-H1b TRACE (rev 2.6 code) — theory_admin:tm5 fork, 2026-11-30 (brief: cam, code_auditor, standing permission)
RULES_AT: cb34432 HEAD: 56349c4 FRAME_DIFF: read (CHARTER appendix "Rankings of published optimizers are not results"; does not touch this trace)
Code: $SCRATCH/hn_logs/held/D1/code_r26/bench_d1_scale.py md5 431b34c0eab320fed4bd92e794f2e87d (staged as bench/d1_scale.py); TRACE.md 7e06a1a5…, RUN.md 7089be11… (md5s verified; read, not relied on). Contract 62a588cb2c9641e18a9623e25661e0c6. Smoke $SCRATCH/hn_logs/held/D1/smoke_r26/ (SMOKE, labelled not usable). Imports read: bench/stepgap.py cg (L94–125), bso.muon_split (L466–472). Checks: $SCRATCH/hn_logs/held/masters/theory5/D1_26code_check/below_branch.py (825e5077…; e12_band copied verbatim by ast) → below_branch_out.txt (891aefb4…); cg_gate.py (ba2944f6…) → cg_gate_out.txt (cd710b63…). Login CPU, seconds.
RULINGS: L21 "No frozen-kernel statements." — G_μ,q, G_D, G_B at θ_k are labelled order-1 stand-ins (contract L17, L20); obeyed. L23 "No distributional form" — 2 SE is E12 (e)'s convention, printed so; obeyed. L191 — one step only; obeyed. CHARTER 0.999 guard — cap-set steps labelled "left R or unclassified"; obeyed.
Trace (theory statement / code / verdict):
- η*_B, η*_m, η*_D: DESIGN O4 −ḡ·u/(uᵀGu) with G = ΨᵀH_ℓΨ/n / readout1 L457–462 via forms L236–257 (per-sequence Σ_t dz_uᵀH dz_u/T, H = diag p − ppᵀ; g·u with softmax − onehot) / AGREE. SE_η: η*_D paired delta method on (g·u, uᵀGu) over D, η*_m on uᵀG_Du only, η*_B 0 (contract L27) / L463–467 / AGREE (first order, used only where r ≤ r_max).
- r_max: E12 (c)1(i) √p, p = 0.1 / L373 `R_MAX = math.sqrt(0.1)` / AGREE (my rev 2.6 W3 is satisfied in code; the contract's L120 code-audit text "r_η > 0.3" remains a wording slip).
- Resolvability first: E12 (d) / e12_resolve L383–393 (D̄n > 0, ≥ 2 SE, ≥ 1e-4; resolved negative its own outcome) / AGREE.
- Point test (η*_B): E12 (a)1, Z_i = N_i − 0.5Dn_i paired over F / e12_point L395–399 with Nv − 0.5·Dn, N = dec(s) − dec(1), Dn = dec(s_A) − dec(1), all per sequence on F / AGREE.
- Band (η*_m, η*_D): E12 (c)2–4 and C2, C3 / e12_band L402–443: a, b, c = η̂ ∓ 2SE_η clipped to [0, cap]; b ≥ cap → indeterminate ((c)4); h → 0 → indeterminate (C3); above iff Z(a), Z(b), Z(c) ≥ 2 SE; below iff all five ≤ −2 SE with T_R = Z(b) + (Z(b) − Z(a))h_R/h_L, T_L = Z(b) + (Z(b) − Z(c))h_L/h_R, each its own per-sequence SE / AGREE. Synthetic drive of the copied function (below_branch_out.txt): convex, monotone and cap-clipped "below" → <0.5; concave with max −0.01 → indeterminate (E12's stated looseness); above-concave → >0.5; centre at cap → (c)4 indeterminate; r = 0.35 → indeterminate, r = 0.316 → read; an interior bump (outside E12's shapes, [open]) reads <0.5 while the true band max is +0.02 — the contract's shape hypothesis is what excludes it (E12 Scope), and the code's 3-point L_A shape print cannot detect a bump (W2).
- t₂: E12 (c)5 ½N''Var(η̂) / L435–437, N'' by the clipped-spacing second divided difference, signed / AGREE as a record (contract L28 writes ⅛|…|, the absolute value of the same term at symmetric spacing; W3).
- Rule (1) order and counts: contract L32–38 / rule1 L557–586 / AGREE (both-cap-set states count for (a) only, excluded from (b-mem), (b-op), (c); (a)'s guard over all 6 states, mean(N) > −2 SE).
- Block μ: Muon's 2-D hidden group / bso.muon_split asserts {b·.q,k,v,o,w1,w2} / AGREE. G_μ = P_μG P_μ: `restricted` binds stepgap.Gv masked in and out / AGREE.
- d_m,q^X = −G_μ,q⁺P_μm^X: E9 restricted to μ, E11 item 2 / solve L602–638 (stepgap.cg from 0, no preconditioner, on the quarter's 256 sequences, rhs = P_μ(mask(m))), cos2_on L641–645 = (uᵀGd)²/(uᵀGu·dᵀGd) on the same quarter / AGREE. c²_op point = quarter mean, SE sd/√4 (stand-in label, my W2) / AGREE.
- Gate: contract L46, true residual ≤ 0.1 and f̂ ≤ 0.1 on all 8 quarter solves per k / L624–631, rule2_k L747–755 (`counts = all(gates)`; NaN f̂ fails) / AGREE. V₂,q, V_½,q paired by quarter, SE sd/√4, c²_SOAP resolved first, order (u2), (op-Mu), (op-SOAP), (same), (u2) / rule2_k, rule2 L740–789 / AGREE. Q_op and its SE printed only / AGREE.
Coordinator's question — the block projector removes symmetry nulls only, data nulls left to the residual gate: this is what E9/E11 need here.
- E9's rule is "project onto range(G), or remove the known exact null directions"; E11's (H1) note: removing the symmetry nulls secures (H1) only if G has no other null directions ḡ reaches. On block μ (2 blocks × (4·48² + 2·4·48²) = 55,296 weights) a quarter's G_μ,q has data rank up to 256 seq × 32 tok × 255 classes ≈ 2.1e6 ≫ 55,296, so exact data nulls on μ are not generic at contract sizes; what remains is near-null conditioning, a convergence question.
- The gate does not separate the two causes, and need not: cg_gate_out.txt (toy, not a bench fact) — with any exact-null RHS part (5% or 20%) stepgap-style CG does not plateau at a residual floor; the null component of x grows (true residual 4–1.6e9, f̂ ≈ 0.9–1) and c² collapses, so the gate fails; near-null consistent spectra that are not converged also fail it (f̂ 0.48–0.84). Every failure → that k does not count → (u2), a stated outcome. The one passing case had |c² error| 0.0000. c² itself is invariant to null components of d (only Gd enters).
- The O3/E11 error of a passing solve is not bounded by the residual (near-null λ), which is why f̂ and the additive band are there; both are spread-based and labelled so (contract L47). Against factor 2 in V at f̂ ≤ 0.1 the band is ≤ 0.111 × (c²_Mu + 2c²_SOAP): inside the decision's precision whenever |V| exceeds it, and printed per k.
- The smoke's rising CG residuals (1.4 → 3.7 at 8 iterations) come from 8-sequence quarters (rank ≈ 65,280, barely above |μ|) and 8 iterations; not informative at contract sizes.
Smoke vs predictions (R-H7): smoke cut sizes, labelled not usable; no stop marker, no non-finite value; the forced-NaN ρ̂ negative test stops with INVESTIGATE, exit 9 (neg_nanrho.log). Nothing stops the plan on theory grounds.
WORDING (non-blocking, next code touch or RUN-line note):
- W-T1: replace the H1 note "the CG gate (true residual <= 0.1) catches a failure of (H1) on a quarter" by: "exact data nulls on block μ are not generic at 256 sequences (rank ≈ 2.1e6 ≫ 55,296); a residual or f̂ failure from either a null RHS part or non-convergence makes the k not count ((u2)); c²_op,q is cos²_{G_μ,q}(P_μu, −G_μ,q⁺P_μm) under (H1) on the quarter".
- W-T2: label the 3-point `shape_on_A` print as unable to detect an interior extremum (E12 Scope: the shape hypothesis is the contract's).
- W-T3: t₂ is printed signed; say "signed; the contract's ⅛|…| is its absolute value at symmetric spacing".
R-H1b: PASS
(coordinator term 2, 2026-11-30, format fix on the signer's request: the line below had extra code_md5=/wrapper_md5= fields the gate rejects; its verdict is restated in gate form further down) superseded-sign: gate=D1 role=theory rule=ROW verdict=PASS by=theory_admin:tm5 contract_md5=62a588cb2c9641e18a9623e25661e0c6 code_md5=431b34c0eab320fed4bd92e794f2e87d items=R-H1b

FORMAT FIX (theory_admin:tm5, COORD term 2, 2026-11-30; format only, no verdict or substance changed). The R-H1b trace SIGN line above for rev 2.6 code ("rule=ROW verdict=PASS ... items=R-H1b") carried a code_md5= field outside the gate's SIGN syntax. Restated below in gate form; code md5 in prose: bench_d1_scale.py 431b34c0eab320fed4bd92e794f2e87d, R-H1b PASS. The malformed original still needs removing in place for the gate to parse this note.
SIGN gate=D1 role=theory rule=ROW verdict=PASS by=theory_admin:tm5 contract_md5=62a588cb2c9641e18a9623e25661e0c6 items=R-H1b

## Scoring of d1_repro (tm5 fork, 2026-11-30, COORD term 2 brief)
Log read: $SCRATCH/hn_logs/node/d1_repro.log. GATE OK, REPRO OK, PINS OK, RUNQ OK, then run_d1.sh could not write $SCRATCH/hn_logs/bso_D1/ (directory never created: every tee/redirect "No such file or directory"); "d1_scale.py repro exit 1"; no measurement line, no D1 REPRO OK, no output directory exists. Prediction: contract rev 2.6 L106, "`d1_repro`: lane check_repro `REPRO OK`, and replay 150 → 160 to 1e-6 rel; pass `D1 REPRO OK`".
R-H2b: not a theory miss — no measurement; cause (3), a bug in the wrapper (missing mkdir), fixed in code_r26c (run_d1.sh L20 `mkdir -p "$(dirname "$OUTD")"`).
R-H7: code_r26b → code_r26c changes only run_d1.sh (bench_d1_scale.py 5227b20f… identical). But the Python that runs (5227b20f…, from code_r26b) is NOT the 431b34c0… my R-H1b trace above signed: r26b changed rule (1)'s cap-set exclusion to per-branch (cam fix 1, contract L30), the t2 print (signed, = my W-T3), labels (cam S2, W2) and added rule1_selftest. Rule (1) is a decision rule, so the rerun needs a tm5 R-H1b delta on 5227b20f… first; otherwise nothing stops the rerun on theory grounds.
SCORED: d1_repro | replay 150 → 160 to 1e-6 rel, pass `D1 REPRO OK` (contract rev 2.6 L106) | none: aborted before measurement (wrapper mkdir bug, exit 6, $SCRATCH/hn_logs/node/d1_repro.log) | missed | no prediction tested; rerun under the same RUN line
MISS-ROUTED: d1_repro | no task: code fix FL29 (run_d1.sh mkdir, fixed in code_r26c; rerun under the same RUN line)

## R-H1b TRACE delta (code_r26b/c) — theory_admin:tm5 fork, 2026-11-30
RULES_AT: 6c6bc7d HEAD: d6fbcb8 FRAME_DIFF: read (CHARTER/SWARM_SETUP: every open why gets a test; admins propose tasks; closed moves work back — none touches this trace)
Code as it will run: $SCRATCH/hn_logs/held/D1/code_r26c/bench_d1_scale.py md5 5227b20f2ef8e00ba321a21f090f6f4a (identical to code_r26b), run_d1.sh (r26c) md5 b7b86967bae88d2bcdc643ce7ff83e6e. Previous traced file: code_r26 bench_d1_scale.py md5 431b34c0eab320fed4bd92e794f2e87d. Contract D1 rev 2.6 md5 62a588cb2c9641e18a9623e25661e0c6 (author: active admin, not tm5).
Diff 431b34c0 → 5227b20f, every hunk traced:
- Rule (1) cap-set exclusion per branch (cam fix 1): `nob(pool, arms)` (L567–568) excludes a late state from a branch only if an R in that branch's condition is cap-set — (b-mem) arms (eta_D, eta_m), (b-op) (eta_m, eta_B), (c) (eta_D) (L578–582); (a) still counts cap-set states, labelled. This is exactly contract L30 ("(b-mem), (b-op) and (c) count a state only if no R in their condition is cap-set"); the old code excluded a state from every branch when any arm was cap-set, which L30 does not state (it could block (c) on an η*_B cap). The per-branch cap-set counts are printed (L570–572), as L30 asks. AGREE.
- t₂ print: now signed with |t₂| in the label (L439–440). Contract L28's t₂ = ⅛|ΔL_F(c) + ΔL_F(a) − 2ΔL_F(b)| equals ½|N''|SE_η² for the ±2SE band; printed only, not a decision term. Answers my W-T3. AGREE.
- Labels: s_A grid stand-in label (cam S2, L479–480) and Q_op readout label "ignores the quarter covariance (E12 (a)3)" (cam W2, L765–766): records only. AGREE.
- Repro: criterion max|diff| ≤ 1e-6 absolute (stricter than the RUN PLAN's 1e-6 rel; fails safe, cam S4); pass marker "D1 REPRO OK" now printed after PROVENANCE (L911–913, cam fix 2). No theory quantity. AGREE.
- run_measure() refactor (moved body), YBENCH removal, GPU-memory print (cam S6): no theory quantity.
- rule1_selftest (smoke only, L811–833): three constructed cases incl. "c_with_etaB_capset" — exactly the case the old exclusion got wrong. Run on login05 CPU (env YDEV=cpu YLOSS=ce YSEED=5, harness $SCRATCH/hn_logs/held/masters/theory5/D1_26c_check/t.py): all 3 OK. My own added cases: η_B cap-set excludes from (b-op) only (cap_set_excluded_late b-op [500,540,580], b-mem [], c []); η_B cap-set leaves (b-mem) reachable; η_D cap-set blocks (b-mem) → (u). All as L30.
- run_d1.sh r26b → r26c: one added line (L20) `mkdir -p "$(dirname "$OUTD")"` (the d1_repro exit-6 fix, FL29); computes the same.
Nothing else in the diff touches a theory quantity. W-T1 (projector note L696) and W-T2 (3-point shape print) remain wording, non-blocking.
R-H7: on theory grounds d1_repro may rerun under its RUN line with code_r26c.
SIGN gate=D1 role=theory rule=ROW verdict=PASS by=theory_admin:tm5 contract_md5=62a588cb2c9641e18a9623e25661e0c6 items=R-H1b

## Scoring of d1_repro, attempt 2 (2026-11-30 18:42 PT, login02, code_r26c) — theory_admin:tm5 fork
RULES_AT: 6c6bc7d HEAD: 5daf403 FRAME_DIFF: read (e804811 proposer rule; 6c6bc7d per-step causes first; no D1 bearing)
Read in full: $SCRATCH/hn_logs/bso_D1/d1_repro.log (7 lines), d1_repro_provenance.txt, d1_repro/results.json. Provenance: commit 5daf403 clean; d1_scale.py 5227b20f (my delta-traced file), run_d1.sh b7b86967 (r26c), bso.py 6e264a04, muon.py 94073fa1; YDEV=cuda on login02 A100-PCIE-40GB; TF32 False; REPRO OK on the lane; PINS OK; PROVENANCE UNCHANGED. Exit 9 on the designed stop.
Measured: replay of Muon (lr_M 0.04, aux 0.16, CE seed 5) from bso_P6_muon/lrgrid_ce/states/ce_s5_l0.04/lr0.04_aux0.16/state_00150.pt for 10 steps against state_00160.pt: max |diff| 0.3639 (abs), relative (Frobenius over all params) 0.01377. Only the endpoint is compared (states are saved every 10 steps), so the log cannot show at which step the difference starts or how it grows.
SCORED: d1_repro (attempt 2, 18:42 PT) | replay 150 → 160 to 1e-6 rel, pass `D1 REPRO OK` (contract rev 2.6 L106; code criterion 1e-6 abs, stricter, cam S4) | max |diff| 0.364 abs, rel 0.0138; designed STOP "REPLAY DOES NOT REPRODUCE", exit 9 | missed | replay is not bitwise the saved run; cause not yet separated (hardware/kernel path vs state restore vs pool), see TEST
R-H2b, per-step causes first (the prediction is a reproduction check):
(1) Same object? The saved trajectory was written by the P6 lrgrid run on compute node nid003861 (knowledge/muon/FACTS.md L34; json/state mtime 11-30 15:31), bso.py 6e264a04 (same as now), muon.py 94073fa1 (same). The replay runs on login02's A100-PCIE with TF32 explicitly False; the saved run's TF32 / cuBLAS settings are not logged (ce_s5_l0.04.log has no device or TF32 line). Published Muon runs Newton–Schulz in bfloat16 (muon.py L17), and the embedding backward uses atomic adds; both make bitwise identity across GPU SKUs/kernel choices unlikely, and a sign-like orthogonalisation amplifies per-step rounding. P6's own reproduction (FACTS L127: difference 0) was a full rerun on the same node path, which shows same-path determinism, not cross-path. Not ruled out; leading candidate.
(2) Estimator: n/a (no estimate is read).
(3) Readout: the compared object is right (params after 10 published Muon steps vs the saved params). The tolerance (1e-6, abs in code / rel in contract) presumes bitwise reproduction on the same path; it is not derived for a cross-node replay. Whether 0.0138 relative after 10 steps is rounding amplification or a systematic difference cannot be told from an endpoint-only comparison.
(4) Code: restore of Muon momentum buffers and aux Adam exp_avg/exp_avg_sq/step (bench_d1_scale.py replay(), L345–369), lr via bso.muon_set_lr(opt, ARM, k, K_RUN), batch k = pool[(k−1)B:kB] — consistent with muon_step's indexing and with the published step; no fault found by reading, but a restore error (e.g. a state field not saved or a different step count convention in the saving code) would also give a systematic ~1% difference. Not ruled out.
So: not a theory miss; the cause is one of (1) cross-path nondeterminism or (4) a restore/replay difference, and the log cannot separate them.
INVESTIGATED: $SCRATCH/hn_logs/bso_D1/d1_repro.log | designed stop correct; replay 150→160 differs (abs 0.364, rel 0.0138) from the saved P6 state; cause unseparated between cross-hardware/kernel nondeterminism (saved on nid003861, replayed on login02 A100-PCIE, bf16 Newton–Schulz) and a state-restore difference; see TEST
WHY-OPEN: d1_repro | D1 replay diagnosis (am4, pending) | the reproduction gate cannot pass until it is known whether the saved Muon states are reproducible off their node at all; D1's readings depend on replaying from them
TEST: d1_repro | (a) replay 0→10 from state_00000 (fresh optimizer: no momentum/Adam restore) and 150→160 on the same login GPU, each twice, with torch.use_deterministic_algorithms(True) where available: if 0→10 reproduces and 150→160 doesn't → restore difference (cause 4); if both differ at a similar relative size and the two same-GPU repeats agree bitwise → cross-path nondeterminism (cause 1); if the repeats themselves differ → in-run nondeterminism; (b) cheapest fallback if (a) shows cause 1: regenerate states 150 and 160 on the replay's own path (one 160-step run, seconds) and replay against those, keeping the 1e-6 criterion; (c) print the per-step relative difference by saving every step in the regeneration run. am4 is diagnosing; this is the test I propose, not a run I start.
R-H7: confirmed — the contract's own rule (L112: "A replay mismatch → REPLAY DOES NOT REPRODUCE, halt") stops D1's later labels until a replay passes.

## Ruling on the d1_repro diagnosis (theory_admin:tm5 fork, 2026-11-30; on $SCRATCH/hn_logs/held/D1/diag_replay/DIAGNOSIS.md)
Read: DIAGNOSIS.md, cpu_det.out, cpu_selfreplay.out, inspect.out (am4 fork, CPU only).
1. Cause. Established on CPU, pending one GPU check: chaotic amplification of last-bit (reduction-order) differences along the Muon trajectory, not a restore or schedule fault.
   - Direct evidence: the same code, init and pool, 0→10 twice: 1 thread bitwise (0.0), 4 threads 0.188 (cpu_det.out). So reduction order alone grows to O(0.1) in ≤ 10 steps.
   - Restore and lr ruled out (complete state incl. Muon momentum and aux-Adam moments; lr at k=151 identical). My attempt-2 open cause (state restore) is closed.
   - 0.364 (GPU node → login GPU, bf16 Newton–Schulz, atomic-add backward, image-forced TF32) vs 0.0045 (CPU self-replay from a mid-run state) is consistent: the GPU path's per-step differences are larger than CPU threading's, and the same amplification applies.
   - What would change this ruling (the coordinator's GPU diagnostic decides): (i) the pool md5 differs between allow_tf32 settings → a systematic difference in the data, not noise → fix pool generation first; (ii) same-GPU repeats with deterministic flags differ → in-run nondeterminism → (a) below cannot give bitwise identity and (b) becomes the route; (iii) the saved states match the replay under one TF32 setting to ≲ 1e-6 → a systematic precision mismatch, fixed by setting that flag, not by regeneration.
2. (a) vs (b). The replay check exists to certify object identity (R-H1): that the states D1 measures on are the states it says they are. Recommend (a): regenerate the seed-5 Muon run on the replay's own path with deterministic flags and TF32 stated, pin the new state md5s, keep the bitwise check, and tie the regenerated run to the reference facts by one end/floor compared against P6's seed-5 cell. Condition: that end/floor within P6's stated seed spread (or its run-to-run spread on the old path), labelled "regenerated states, cross-path to P6". (b), a tolerance, is acceptable only if derived from D1's own sensitivity: the change in D1's decision quantities (Z_i, c² contrasts) between two reduction-order runs, shown below their own SE. An underived tolerance is R-H6(c). (a) is simpler and keeps the check meaningful.
3. Routing: a contract change (rev 2.6 L63, L65 pin the states and the 1e-6 check), so a D1 revision by the active admin. The why is answered up to the GPU check.
WHY-OPEN: d1_repro | D1 contract revision (am4): regenerate seed-5 Muon states on the replay path, bitwise check, P6 end/floor cross-check | cause: chaotic amplification of last-bit/cross-path differences (CPU: 1 thread bitwise, 4 threads 0.188 in 10 steps), restore and schedule ruled out; TEST: GPU diagnostic (coordinator: pool md5 under both TF32 settings, deterministic same-GPU repeats) + regenerate-and-bitwise-check

## Replay diagnostic 2026-12-01 and rev 2.7 decision (theory_admin:tm5, expert fork theory2, 2026-12-01)
RULES_AT: 66e622a HEAD: 2661235 FRAME_DIFF: read (CHARTER appendix 2026-12-01: GPU node need not be empty; PS11 key; administrators commit own notes; D1 unsigned GPU diagnostic approved. None changes the theory row.)
Label for everything below: 1 seed (seed 5), CE, seed-5 P6 states; the diagnostic is unsigned and not a gated measurement (owner yes, CHARTER appendix 2026-12-01). It produces no fact and no SCORED line of its own.
Read: $SCRATCH/hn_logs/held/D1/diag_replay/gpu_replay_2026-12-01.log (L1–L8, .done exit 0), LAUNCH_2026-12-01.txt (login06, 6 other compute apps on the GPU), COMMAND.md §4, gpu_replay_test.py (md5 1dae460cfc9ac8082c1c2be88de9a805, verified); bench/bso.py (6e264a04) L64–67 make_pool, L512–562 muon_save/run_muon; bench/yardstick_seq.py L78–89 draw; bench/d1_scale.py (5227b20f) L304–369 muon_step/replay, L875–882 main; bench/sweepM.sh L307; contract rev 2.6 (62a588cb2c9641e18a9623e25661e0c6) L75–79, L106, L112.
Measured (log): TF32 False: pool md5 18eb45c8…, A init→10 max|diff| 0.833, B 150→160 0.364, repeats bitwise equal. TF32 True: pool md5 718b0b1b…, A and B max|diff| 0 (REPRODUCES), repeats bitwise equal. Env override TORCH_ALLOW_TF32_CUBLAS_OVERRIDE=1 under both.
Checked independently (login05, CPU, seconds, no GPU; shifter nersc/pytorch:26.01.01): the image default is torch.backends.cuda.matmul.allow_tf32 = True, float32_matmul_precision 'high', cudnn.allow_tf32 True, override 1.

(i) The d1_repro stop is explained — not by cross-path noise, but by a TF32 mismatch that changes the training batches.
- The saved states: sweepM.sh L307 runs bso.run_muon with YSTATE; run_muon (bso.py L521ff) and make_pool (bso.py L64–67) never set the TF32 flag, so P6's lrgrid run used the image default, TF32 on (checked above). The state files were written by muon_save (bso.py L512–518) on that path.
- D1: d1_scale.py main sets allow_tf32 = False at L877 BEFORE POOL = bso.make_pool(K_RUN) at L882, then replay() (L345–369) runs the published steps on POOL at TF32 off. Contract rev 2.6 L79 asks for "TF32 off" without exempting the pool or the replay.
- The log decides it: under TF32 True the same code reproduces both the init→10 path and the restored 150→160 path with max|diff| 0, on a different GPU node (login06) from the one that saved them (nid003861). Under False, B is 0.364 — d1_repro's 0.3639 exactly (L411 above). So the states and the restore are correct; the stop came from D1's flag setting.
- This replaces my 2026-11-30 ruling's cause (chaotic amplification of cross-path rounding, L425–L428): its condition (iii) ("the saved states match the replay under one TF32 setting to ≲ 1e-6 → a systematic precision mismatch, fixed by setting that flag, not by regeneration") is what the log shows. The CPU spreads (0.188, 0.0045) remain true on CPU and are not the cause here. Same-GPU repeats are bitwise equal under both settings, so the replay is deterministic with the test's flags.

(ii) Why the pool md5 depends on the flag. bso.make_pool draws the training stream with ys.draw (yardstick_seq.py L78–89): for CE each token is torch.multinomial on softmax(TEMP · fwd(TEACH, x)) (L86–87), a teacher forward in float32 matmuls. TF32 on/off changes those probabilities in the low bits; a token whose uniform draw lies near a cumulative boundary flips, and every later token of that sequence is conditioned on it. So the data themselves depend on a global arithmetic flag set before the call. (Which kernel honours the flag despite the cuBLAS override is not established here; the md5s show that some op does.) Is it a defect? Not in P6 (it drew and trained on one setting). It is a bench-wide hazard: any task that changes the flag before make_pool (D1 at L877/L882; by grep also a1s2_ladder.py L132 and a1s1b_red.py L464, to be checked for whether they call make_pool after) trains on, or replays, a different data stream while citing the reference run's pool. KG2 and the CE floor note (knowledge/soap/FACTS.md L8, L285, L315) already record that draws depend on the path. Route to the code administrator: a guard, not a change of the draw (changing make_pool would orphan every pinned trajectory): make_pool callers that replay or extend a saved run assert the pool md5 recorded for that run, and run_muon/run_soap log the TF32 setting and the pool md5 in their result json.

(iii) Choice for rev 2.7: replay with the saved run's setting (TF32 on = image default) for the reference trajectory; keep TF32 off for D1's own measurement. Not regeneration, not a tolerance.
- What must match P6: everything that defines "Muon's step at θ_k" — POOL (batch k+1), replay(), and muon_step() (d1_scale.py L304–343: batch k+1 = POOL[kB:(k+1)B], Muon's update d_k and m^Mu are computed on DEV at the global flag). Under TF32 off, muon_step reads a different batch k+1 and different arithmetic, so d_k and m^Mu would be a Muon step, not Muon's step along MF3's trajectory (R-H1 object identity). Under TF32 on they are bitwise Muon's (log B: 10 consecutive steps exact).
- What D1 measures with its own sets: D, A, F (seeds 31001, 31021, 31002), s_A grids, scores on F, the CG references, Gauss–Newton products and ρ̂₃₂ — the per-state one-step readouts compared with F20's SOAP states (readout (2)) and with D3/D4, whose sets are drawn TF32 off (run_d4.sh L68; run_a1late.sh L66). E12 (d) resolves decreases down to about 1e-4 nat (KG1); TF32's ~1e-3 relative matmul error can reach that scale, so these stay TF32 off (KG2), as rev 2.6 L79 intends. muon_step already lifts θ_k, d_k, m to float64 (to64, L342) for the readouts.
- Why not (a) regenerate: the exact match is available, so regeneration would only cut D1's states off MF3 (knowledge/muon/FACTS) and from Tb rev 2.2, which reads the same lr0.04_aux0.16 states with "replay TF32 at the image default" (run_tb.sh L58) — D1 and Tb would then measure different trajectories. Why not (b) a tolerance: an exact reproduction is the simplest method that meets the need (R-H2a); a tolerance would admit a different object.
- Precision needed: bitwise (max|diff| ≤ 1e-6 abs, rev 2.6 L77/L106 and code); expected 0, as in the log.

(iv) What rev 2.7 needs.
Active side (contract): L79 "Sets and flags": replace "TF32 off" by: the reference trajectory — POOL construction, replay 150 → 160, and muon_step (batch k+1, Muon's d_k, m^Mu) — at TF32 on, the image default that wrote the P6 states; D, A, F and every readout (s_A, scores, CG, products, ρ̂₃₂) at TF32 off (KG2); both settings logged per phase; POOL md5 pinned 718b0b1ba5c9ac500396aa6699f3d693 and checked before the replay. L77/L106: criterion unchanged (bitwise, 1e-6 abs). L112 unchanged. Add a stop marker POOL MD5 MISMATCH. Lookups: cite this section. Classification: STRUCTURAL for the theory and code rows only (it changes how the reference object is computed, restoring the object the contract names; the question, arms, rules and predictions are unchanged); theory row: this section is my answer, a delta check of the revised L79 against it suffices. Prediction for the rerun: d1_repro max|diff| 0 (bitwise) at TF32 on, 90% (log B on login06; residual risk a different GPU SKU or kernel on the run's node); D1's other predictions (L85–L91) unchanged, since rev 2.6 never measured.
Runs: d1_repro under its RUN line after the code change (≈ 10 Muon steps, seconds; cost class small, login-GPU class), then d1_scale and d1_ehat as signed (rev 2.6 L95 cost, unchanged). The unsigned diagnostic needs no SCORED line; d1_repro's attempt-2 miss is routed below.
Code side (code administrator, delta audit of d1_scale.py): (1) set TF32 True around POOL = bso.make_pool, replay() and the forward/backward/opt.step inside muon_step(), restoring False for everything else, with the flag logged per phase; (2) compute and assert the POOL md5 (as gpu_replay_test.py L33) against the pinned value, stop on mismatch; (3) R-H1b note for me: confirm that every readout path (s_A, F scores, CG, uGu, root_R) still runs at False after muon_step returns; (4) the bench-wide guard of (ii), as a separate MACHINERY item, not blocking D1.
MISS-ROUTED: d1_repro | cause found (R-H2b (1) object/readout): D1 replayed and rebuilt the pool at TF32 off while the P6 states were written at the image default TF32 on; at TF32 on the replay is bitwise (unsigned GPU diagnostic 2026-12-01, max|diff| 0); fixed by contract rev 2.7 L79 and a d1_scale.py code change, then rerun under the same RUN line
R-H7: d1_scale and d1_ehat stay stopped until rev 2.7's code passes the code audit and d1_repro passes bitwise.

## Delta audit of rev 2.7 (theory_admin:tm5, expert fork theory2, 2026-12-01)
RULES_AT: 66e622a HEAD: 129d33c FRAME_DIFF: read (CHARTER appendix 2026-12-01 only: GPU node need not be empty; PS11 key; administrators commit own notes; D1 unsigned GPU diagnostic. None changes the theory row.)
CONTRACT: bs_optimizer/active/inbox/2026-12-01_1243_active-admin_D1-o4-scale-on-muon-rev2.7.md md5 41ee190f68f8c6aa795a3842546ca5af (verified); previous rev 2.6 md5 62a588cb2c9641e18a9623e25661e0c6.
Delta (diff rev 2.6 → rev 2.7, read in full, not taken from the brief): L1 title (rev 2.7 note); L6 RULES_AT/HEAD; L79 "Sets and flags" replaced by L79–L84; L98 added (my rerun prediction and its mark); L119 added (stop marker POOL MD5 MISMATCH); L131, L133 Lookups (cite L434–L460 and the two scored d1_repro attempts); CHANGES (rev 2.7). Nothing else: the question, arms, rules (1)–(2), the other predictions, cost, L77, L106, L112 and the RUN PLAN are byte-identical. The delta matches the brief.
Check against my decision (this note, L434–L460, section (iv)):
- Reference trajectory at TF32 on for POOL (bso.make_pool), replay 150 → 160 and muon_step (batch k+1, d_k, m^Mu): as (iv). This restores the object the contract names (Muon's step along MF3's trajectory; R-H1).
- D, A, F, s_A grids, F scores, CG, GN products and ρ̂₃₂ at TF32 off (KG2): as (iv). Settings logged per phase: as (iv).
- POOL md5 718b0b1ba5c9ac500396aa6699f3d693 pinned, checked before the replay, stop `POOL MD5 MISMATCH`: as (iv); equals the log's TF32-True md5 (gpu_replay_2026-12-01.log L6).
- Basis bullet (L84) against the log: TF32 False pool 18eb45c8…, B 0.364 (L3, L5); TF32 True pool 718b0b1b…, A and B max|diff| 0 (L6–L8); repeats bitwise equal under both (L4–L8). Correct, and labelled 1 seed, unsigned, no fact.
- L98 prediction: verbatim my (iv) prediction (bitwise, 90%), with the mark held ≤ 1e-6 abs and D1 REPRO OK, missed otherwise or on POOL MD5 MISMATCH. Correct.
- No tolerance, no regeneration: as (iii).
R-H0p on the whole contract: the delta adds no theory object as an option, no estimate called R, no bar, no end-loss reading; one step only (§8 L191) unchanged. The rev 2.6 rulings check stands.
Classification: STRUCTURAL in the theory and code areas only (how the reference object is computed; d1_scale.py changes) — right under CHARTER L419 and SWARM_SETUP §0c "Structural vs wording vs code". CARRIED 41ee190f roles=closed,knowledge (D1_active.md L179) is allowed: no repeat, closure, history, fact or measured value changes (KG2 already records the flag dependence; the diagnostic is labelled no fact).
R-H1b: owed on the d1_scale.py change (code items (1)–(3) at L458) when the code round arrives; not part of this contract check. R-H7: d1_scale and d1_ehat stay stopped until that code passes and d1_repro passes bitwise (L460, unchanged).
WORDING (non-blocking): W1 RUN PLAN L106 still reads "to 1e-6 rel" while the L98 mark and the code use 1e-6 abs (stricter); align at the next revision.
Musts: none.
VERDICT: PASS
R-H0a: PARTLY_ANSWERED
SIGN gate=D1 role=theory rule=R-H0a verdict=PARTLY_ANSWERED by=theory_admin:tm5 contract_md5=41ee190f68f8c6aa795a3842546ca5af items=R-H0a
ROW: PASS
SIGN gate=D1 role=theory rule=ROW verdict=PASS by=theory_admin:tm5 contract_md5=41ee190f68f8c6aa795a3842546ca5af items=R-H0p,R-H1,R-H2,R-H2a,R-H3,R-H6,R-H7,R-H8
QUOTE: best_step/BEST_STEP.md | The best step is a theoretical reference for designing optimizers: it is not computed in training.

## R-H1b trace of the staged TF32 set, code_r01 (theory_admin:tm5, expert fork theory2, 2026-12-01)
RULES_AT: 100f12d HEAD: 14363e5 FRAME_DIFF: none
Staged: $SCRATCH/hn_logs/held/machinery/tf32pool/code_r01/ (md5s verified: bso.py 9b09d4b0, d1_scale.py 6143fa07, run_d1.sh 4835f7d4; README read; d1_scale.vs_r27.diff and bso.py.vs_installed.diff read). Decision traced against: this note L434–L460 (item (iv), code items (1)–(3) at L458) and contract rev 2.7 (41ee190f, L79–L84). Smoke read: smoke_r01/d1_smoke.log (md5 544f957d…). No GPU, no run.
Trace, each quantity the contract reads, to the line that computes it, with the flag in force there (staged line numbers):
- Flags in force. main L904 sets cuda.matmul.allow_tf32 False first (KG2 default). The local `tf32` context (L140–L152) sets and restores only cuda.matmul.allow_tf32; on this image float32_matmul_precision follows it (smoke: True → 'high', False → 'highest'; bso.tf32_set docstring). cudnn.allow_tf32 stays at the image default True in every phase. That is the saved run's setting for the reference, and it is inert for the readouts: ys.fwd has no cudnn op (attention by explicit matmul, yardstick_seq.py L66; no conv). Contract L80 defines "on" by the matmul flag only, so the code matches it.
- POOL (reference, L80–L81): L913–L915, `tf32(True, …)` around bso.make_pool_at(K_RUN, True, want). make_pool_at (bso.py L112–L134) draws under tf32_set(True), hashes pool[0] as gpu_replay_test.py L33 (bso.py L73–L76), and checks it against POOL_MD5 = 718b0b1b… (L40; `want` = the pin outside smoke, L910). It raises before the pool is returned. L916–L918 then stop "POOL MD5 MISMATCH" with no replay and no readout (L919–L920). Both context managers restore on the exception path. Agrees with item (iv).
- Replay 150 → 160 (reference): L923–L924 at True. The batch for step k is POOL[(k−1)B:kB] (replay L380). Criterion: 1e-6 abs. Agrees.
- muon_step (reference: batch k+1, d_k, m^Mu), L327–L370. The TF32-on block (L344–L364) covers muon_set_lr, the forward and backward on batch k+1 = POOL[kB:(k+1)B] (L343), the gradient g, m^Mu (Muon group lerps; aux exp_avg / bias correction), θ_k (cloned before the step) and opt.step(). d_k = θ_{k+1} − θ_k is formed in float64 after the block (L366). Nothing in the block is a readout: info["batch_loss"] (L367) is a record, not a decision quantity. Agrees with item (iv) and L80.
- The KG2 boundary (the brief's question). Every readout is computed after muon_step returns, at False: readout1 L472ff (and readout2_state L700ff), entered from run_measure, which asserts the flag False (L861) and logs the phase (L862). Off: the D/A/F draws (L864–L867); forms on D and on the batch inputs xb, i.e. uᵀG_Du, uᵀG_Bu and g_D·u (L475–L478); rho32 (L492); the s_A grid on A (L500); F scores (dec, L514ff); CG and the GN products of readout (2) (L700ff, gD by sg.big_grad on XD); the SOAP side's θ, d and m loaded from F20 files. The O4 numerators mix the two phases exactly as the contract states: η*_B = −m^Mu·d/uᵀG_Bu and η*_m = −m^Mu·d/uᵀG_Du (L480) take the reference objects m^Mu and d (computed on, then lifted to float64) over curvature read at off on the batch or on D; η*_D = −g_D·d/uᵀG_Du is all off. That is L80 (d_k, m^Mu reference) plus L82 (products, scores, s_A at off), so the boundary sits where the contract's KG2 puts it. The line optimum s_A (on A, off) is compared with η read against the same off arithmetic, so like is compared with like.
- D/A/F sampling depends on the flag (yardstick_seq.py L86–L87). They are drawn at off (L864–L867, asserted at L861), as L82 says, and as D3/D4's sets (F20's comparison side) were drawn. Rev 2.7 asks for no overlap check of D/A/F against POOL (they are independent by generator seed only), and the code has none. That is consistent with the contract; recorded here so no one reads one into it.
- Logging per phase: the phase lines are L148 (on) and L862 (readouts). Smoke L4–L20: main False; pool True; readouts False; muon_step True (twice). The restore after muon_step is silent but certain (context manager); the next readout runs inside run_measure's asserted-False scope.
- Like with like: D1 has no check_f1c-type cross-run record. Its only comparison with a saved run is the bitwise replay, on at both ends. Like with like.
Findings for the code auditor (none is a theory must; none moves a decision quantity off its stated flag):
- S1 (should): D1 sets no torch.use_deterministic_algorithms / cudnn.deterministic. The diagnostic that showed "repeats bitwise equal" set them (gpu_replay_test.py L10), and P6's run did not. If the replay is not bitwise without them, d1_repro stops with REPLAY DOES NOT REPRODUCE. That fails safe: it is not a wrong reading. cam to judge whether to match the diagnostic's flags in the replay and muon_step phases.
- S2 (should): on a GPU smoke without YPOOL_MD5, make_pool_at raises ValueError (bso.py L120–L121). d1_scale catches only PoolMD5Mismatch (L916), so the run ends with a traceback, not a stop line. Fails safe.
- S3 (wording): the readouts phase line (L862) prints the matmul flag only. Printing bso.tf32_flags() there would put the precision string and cudnn in the log too.
- The pin is CE, seed 5, K 600. pool_md5 hashes tokens only (bso.py L73–L76). D1 is CE seed 5, so it applies as is.
R-H1b: PASS (d1_scale.py 6143fa07, bso.py 9b09d4b0, run_d1.sh 4835f7d4: every quantity of rev 2.7 L79–L84 is computed at the flag item (iv) requires; POOL md5 checked before the replay with the column-0 INVESTIGATE line; flags restored on every path). Musts: none. R-H7 (L460) unchanged: d1_scale and d1_ehat wait for the code sign, the install and d1_repro bitwise.
QUOTE: bs_optimizer/theory/ESTIMATORS.md | An inexact reference solve makes the computed ratio too small, i.e. it errs toward accepting the direction.

## Theory audit of D1 rev 2.7, contract 41ee190f, under the current theory (theory expert fork, job 20261213-204308_D1_audit_40dc)
HEAD: 3db1f43 at dispatch (the repository has moved on since).

Version audited: md5 41ee190f68f8c6aa795a3842546ca5af, the text at a1e6cab~1, read through the diff against the file on disk. The file on disk is now md5 44052316d1a90c49f785e0e27568ba36 (a1e6cab: RUN PLAN L109-L120 and its CHANGES entry). Lines L1-L108 are identical in both. That later revision is NOT covered by this section. No SIGN line is written: note_lint compares a SIGN line's md5 with the file on disk, and theory's SIGN lines on 41ee190f are already above (tm5, 2026-12-01 delta audit).

### RULINGS (BEST_STEP.md, verbatim; obeyed?)
- L9 "The only cap is the edge of $R$. There is no ball, damping, radius, fraction or trust level, and no frozen kernel; nothing is truncated." Obeyed: the cap is the labelled estimate of R's edge; the order-1 scale is called a stand-in and a truncation, never the theory's step.
- L22 "Null space: nothing in the kernel's null space is fitted; the kernel is the one at the end of the step." The block solves project onto range(G_mu). The kernel is at theta_k: a truncation, D1's object is not the best step.
- L23 "The metric is the expected loss on all the data." Readouts are on a held-out set F, a stand-in for it.
- L191 "Anything about more than one step or about the final loss." Obeyed: MF3's end/floor motivates the question only; no branch reads an end loss.

### R-H0p on the whole contract: PASS
Arms, rules (1)-(2) and the routes claim one-step facts about named stand-ins (eta*_B, eta*_m, eta*_D, c^2_op on block mu) at one state each. No cap option, no bar, no estimate called R, no partial sum called the result. d_ref and d_m are CG iterates of the order-1 model, never called the best step. Branch (a) asks for a further contract, not a design adoption.

### Items
R-H0 PASS: Decision block and Needed? block present, with the three answers.
R-H0a is PARTLY_ANSWERED, as before. The theory gives the order-1 scale along u for a given (g, G) (theory/THEORY.md Theorem 2.4) and the kept fraction (Theorem 2.5). It does not give the line optimum along Muon's step on the real loss, the value of c^2_op, or any statement on the polar map. One exact remark that bears on the reading: on the Muon group, m^Mu is the matrix the polar step acts on, so -m^Mu . u there is the learning rate times a sum of nuclear norms (up to the Newton-Schulz approximation) and is positive whatever the data gradient says. eta*_B and eta*_m are therefore self-projection readings; eta*_D is the arm with an independent numerator.
R-H1 PASS: each object is named with its stand-in mark. R-H1b: the rev 2.7 TF32 code is not installed (bench/d1_scale.py 5227b20f); the staged set was traced above (code_r01). d1_repro, d1_scale, d1_ehat wait for that install.
R-H2, R-H2a PASS: rho_hat_32 is labelled an estimate; the band rule and resolvability follow theory/THEORY.md section 8 (the contract cites it as ESTIMATORS E12; theory/history/ID_MAP.md maps the ids). One wording gap on the floor, below.
R-H3 PASS: order 1, block restriction, loss to order 2 and the CG iteration counts are stated.
R-H6 PASS: the constants are disclosed; the one the theory has since marked unmeasured (1e-4 nat) cannot change a branch of rule (1) (finding 1).
R-H7 PASS: the d1_repro misses are diagnosed and routed (above). D3's cap-set eta*_B on SOAP is explained (DF10), so no open result stops this run.
R-H8 PASS: numeric predictions present; updated below for rule (1).
R-H11 PASS: 1 seed, CE, single problem, preliminary. R-H14 PASS: no move.

### Findings (all WORDING; none blocks; apply with the next structural revision or its audit round)
1. L27 states the floor D_n >= 1e-4 nat (KG1) as part of E12 (d). theory/THEORY.md section 8(d) now has no default floor: a contract that still prints one labels it "[placeholder, no measured basis]", prints the verdict without it beside it, and reads a state where the two differ as indeterminate. Under rule (1) a state with 2 SE <= mean < 1e-4 is not resolvable either way, so the branch is the same.
2. Stop markers (L122 on disk, same text in 41ee190f): a non-finite loss is labelled "left R or unclassified" and gets INVESTIGATE only when the scale is at most half of rho_hat_32. theory/THEORY.md Theorem 6.1 item 5 and class (ii): on this bench a non-finite loss after any finite real step comes from the arithmetic, inside or outside R. It should read "bug; INVESTIGATE" at every scale. In the installed code every stop marker already denies the pass line and gives a nonzero exit (bench/d1_scale.py L128, L909), so no result of such a run is used; only the label is wrong.
3. eta*_B and eta*_m use m^Mu unprojected (theory/THEORY.md section 2.8: a right-hand side not computed at theta can leave range(G)). Label the two arms as self-projection stand-ins and, if code is touched anyway, print the share of m^Mu . u that lies on the known null directions. eta*_D is unaffected.
4. Carried from the 2026-12-01 delta audit: the RUN PLAN's "1e-6 rel" is corrected on disk; nothing left of that item.

### Prediction, rule (1) (fact-based, 1 seed; replaces tm5's rule (1) numbers for scoring; rule (2) and d1_repro unchanged)
Basis: DF10 and DF6 (on SOAP CE the self-memory numerator gave cap-set scales that raised the F loss; an independent numerator did not) and the self-projection remark above. These are other optimizer directions, so the transfer to Muon is not derived.
eta*_m / eta*_D = (m^Mu . u) / (g_D . u) > 2 at 4 or more of the 6 states: 70%.
Rule (1): (u) 37%, (c) 32%, (a) 8%, (b-mem) 18%, (b-op) 5%.

VERDICT: PASS
DECISION: whether a Muon-direction design derives its scale by O4
QUOTE: bs_optimizer/theory/THEORY.md | A contract that still prints a $10^{-4}$ floor prints it as "[placeholder, no measured basis]" beside a verdict without the floor

## Rev 2.7 with run specs, theory audit (theory expert fork, job 20261213-232437_D1_audit_3964)
HEAD: a7868f7
CONTRACT: bs_optimizer/active/inbox/2026-12-01_1243_active-admin_D1-o4-scale-on-muon-rev2.7.md
contract_md5: 44052316d1a90c49f785e0e27568ba36 (checked)

Delta against the version of my last section (41ee190f): the RUN PLAN (L109-L120) and its CHANGES entry (L195-L196). L1-L108 are unchanged.

### RULINGS (BEST_STEP.md; obeyed?)
- L9 "The only cap is the edge of $R$. There is no ball, damping, radius, fraction or trust level, and no frozen kernel; nothing is truncated." Obeyed: the cap is the labelled estimate of R's edge; every order-1 object is named a stand-in or truncation.
- L22 "Null space: nothing in the kernel's null space is fitted; the kernel is the one at the end of the step." The block solves project onto range(G_mu); the kernel is at theta_k, a truncation. D1's objects are never called the best step.
- L23 "The metric is the expected loss on all the data." Set F is a stand-in for it.
- L191 "Anything about more than one step or about the final loss." Obeyed: one step only.

### R-H0p on the whole contract: PASS
In BEST_STEP terms: rule (1) reads where the line optimum along Muon's step lies against s = 1, and which order-1 scale of the Phi_1 truncation recovers it; rule (2) reads the fraction of the order-1 block decrease each operator keeps from its own memory. Both are one-step readings of named stand-ins at saved states. Neither is a claim about d* or about R. No cap option, no bar, no estimate called R, no end-loss reading. The new run specs add labels, commands, times and memory, and no option or reading.

### Row
- R-H0 PASS: Decision and Needed? blocks present.
- R-H0a PARTLY_ANSWERED: Theorems 2.4 and 2.5 give the order-1 scale and kept fraction for a given (g, G); the real-loss line optimum along Muon, c^2_op and the polar map are not given.
- R-H00 PASS: the decision, the precision (factor 2; eta to 10%) and the effort are named.
- R-H1 PASS. R-H1b PASS on the contract text: the run specs compute no theory quantity. The trace of the TF32 set (code_r01) stands; the code round that installs it and pins this md5 is the code role's, and it returns to theory if a theory quantity's code path changes.
- R-H2, R-H2a PASS: unchanged; the floor wording below.
- R-H2b N/A for the new labels (none has run); the two d1_repro misses stay scored and routed.
- R-H3 PASS: unchanged.
- R-H6 PASS: the added numbers (minutes, MiB) are run settings, not theory constants.
- R-H7 PASS: d1_scale and d1_ehat still require a passed d1_repro by the same d1_scale.py md5 (bench/run_d1.sh), and the plan orders d1_repro_r27 first.
- R-H8 PASS: the d1_repro prediction is assigned to d1_repro_r27. The rule (1) numbers in my section for 41ee190f carry to this md5 unchanged: (u) 37%, (c) 32%, (a) 8%, (b-mem) 18%, (b-op) 5%.
- R-H11 PASS. R-H14 PASS: new labels, no move.

### Wording (none blocks; carried from the 41ee190f section, still not applied)
1. L27: the 1e-4 nat floor is no longer a default (theory/THEORY.md section 8(d)); label it "[placeholder, no measured basis]" and print the verdict without it. No branch changes.
2. Stop markers: on this bench a non-finite loss comes from the arithmetic at every scale (theory/THEORY.md Theorem 6.1 item 5); label it a bug.
3. eta*_B and eta*_m are self-projection stand-ins with m^Mu unprojected (theory/THEORY.md section 2.8).

QUOTE: bs_optimizer/active/inbox/2026-12-01_1243_active-admin_D1-o4-scale-on-muon-rev2.7.md | Question, arms, rules (1)–(2), predictions and cost unchanged.
QUOTE: bs_optimizer/active/inbox/2026-12-01_1243_active-admin_D1-o4-scale-on-muon-rev2.7.md | No reading attributes the end-loss gap (L191; at most a facts-based account).
DECISION: whether a Muon-direction design derives its scale by O4
R-H0a: PARTLY_ANSWERED
ROW: PASS

VERDICT: PASS

SCORED: d1_smoke_cpu_r27 | ends in `D1 SMOKE OK` (contract rev 2.7 L111) | `D1 SMOKE OK [SMOKE: not usable]`, exit 0, PROVENANCE UNCHANGED (node/d1_smoke_cpu_r27.log L43-L44) | held | check | code smoke on CPU at cut sizes: nothing measured is kept; PRED (1) and (2) are about d1_scale/d1_ehat and are not scored here

SCORED: d1_repro_r27 | replay 150 → 160 max|diff| 0 (bitwise) at TF32 on, 90%; held if ≤ 1e-6 abs and `D1 REPRO OK`, missed otherwise or on `POOL MD5 MISMATCH` (contract rev 2.7 L113; theory tm5 rev 2.7 decision) | max|diff| 0 abs, rel 0; `POOL MD5 OK` 718b0b1b; `REPRO OK` on the lane (login13, A100-PCIE-40GB); `D1 REPRO OK`, `D1 OK`, exit 0, PROVENANCE UNCHANGED (node/d1_repro_r27.log L3, L8, L14-L17) | held | check | reproduction check only (seed 5, CE, 1 seed, preliminary): PRED (1) and (2) are about d1_scale/d1_ehat and are not scored here

## Rev 2.8 (direct range projection), theory audit (dispatcher fork of the theory expert, job 20261214-043218_D1_audit_2f67, HEAD cff430e)
Contract: bs_optimizer/active/inbox/2026-12-14_0253_propose-next_active.md, contract_md5 4d7d37ca93ec51b8629d46c81942b7fc (md5sum checked). Scored on the whole contract. No signature line: the verdict goes in the job's record.

VERDICT: PASS (no must finding; non-blocking notes below)

### RULINGS (BEST_STEP.md) touched
L9 and L21 (the only cap is the edge of R; no damping, radius or fraction; no partial sum as a result), L22 (kernel at the end of the step: theta_k is a truncation, D1's objects are never called the best step), L191 (one step only). Obeyed. The 1e-10 residual bound and rank cut are parameters of the projection's arithmetic, not of the step.

### Checked here
- R-H0p PASS (whole contract): one-step readings of named stand-ins at saved states; rev 2.8 changes how P_range is computed, not which object; no cap option, no bar, no estimate called R.
- Block projector [exact]: q, k, v, o, w1, w2 are all in mu, so every symmetry tangent lies in the block; the SVD of [mean | tangent] directions per block and pair gives the limit of the rounds (E9R round 1 and round 2; bench/e9r_rounds.py md5 36cef7cb, pair_columns and Limit read).
- Full projector [exact]: the local constraint space is an orthogonal sum over disjoint tensors, so x = P_loc a - (P_loc a . t / |t|^2) t with t = P_loc theta_S projects onto the complement of span(local) + span(theta_S), the limit of the installed full rounds. For that x the installed nl_null vanishes (x . theta_S = 0 because x is in range(P_loc) and x . t = 0), so the stated residual check is the right one. theta_S is null only up to eps_LN, as stated; these solves gate nothing.
- CG has no projector inside (bench/stepgap.py cg, L94-L121): projecting the right-hand side is the whole change, and in exact arithmetic the iterates stay in range(G).
- Rule (1)'s path calls no projector (make_project is called only at bench/d1_scale.py L714-L715, readout (2)), so d1_scale_r27 keeping its label is right.

### Row
- R-H0 PASS. R-H00 PASS: decisions (1) and (2) are still open (DF70 has no eta* and no c^2).
- R-H0a PARTLY_ANSWERED: THEORY.md 2.8 gives the object, Theorems 2.4 and 2.5 the order-1 scale and kept fraction for a given (g, G). Propositions 5.12b and 5.12c (merged since the last audit) are identities about a scheduled step and about one part of Muon's step; they give no eta*, s_A or c^2.
- R-H1 PASS. R-H1b PASS on the contract text: the rev 2.8 code is not written (bench/d1_scale.py ac3bb8cf); the trace of the copied projector is owed at the code round (columns equal pair_columns, on the run's device, theta_S step, no rounds argument on a solved right-hand side).
- R-H2, R-H2a PASS: residual bound and stop marker fail safe; more rounds is rejected on DF66's e_12/e_6 = 0.754. R-H2b N/A (no new run). R-H3 PASS. R-H6 PASS. R-H7 PASS: d1_repro_r28 precedes d1_scale_r27 and d1_ehat_r28.
- R-H8 PASS, updated below. R-H11 PASS: 1 seed, CE, single problem, preliminary. R-H14 PASS: a revision on new evidence (DF66), no move.

### Notes (WORDING, none blocks)
1. L20 "range(G_mu) = the complement of null(G_D) ∩ span(mu)": P_inf removes the KNOWN symmetry nulls only. range(G_mu) lies inside the complement of their span; equality is not proved (THEORY.md 2.8 and Theorem 2.5; the code's H1 note says the same and the CG gate catches a failure). The "Range projection" section states the object correctly.
2. Carried: the 1e-4 nat floor is labelled "[placeholder, no measured basis]" (THEORY.md 8(d)); a non-finite loss on this bench is arithmetic at every scale (Theorem 6.1 item 5).
3. DF70 (committed after the draft) has s_A of Muon's step at theta_150 and theta_500, CE: 0.3522 and 0.5287. L70's "any ... s_A" is out of date (the knowledge and closed sections carry this).

### Predictions (fact-based, 1 seed; written before d1_scale or d1_ehat has run)
- d1_repro_r28: max|diff| 0 (bitwise), 95% (d1_repro_r27 held; rev 2.8 does not touch the replay).
- DF70 changes the basis. [truncation: quadratic line model] R(eta) > 0.5 iff |eta - s_A| < |1 - s_A|/sqrt 2, so at s_A = 0.53 an arm counts above for eta in (0.20, 0.86); at theta_150 the measured s = 1 value is far from the quadratic one, so the interval is not used there. eta*_D is unmeasured.
- Rule (1): (u) 35%, (b-mem) 30%, (c) 20%, (a) 10%, (b-op) 5% (replaces the numbers for 41ee190f/44052316). The proposer's late eta*_B band 1-4 reaching s_A: unlikely, since s_A is 0.53 at theta_500.
- Rule (2): unchanged from tm4's: (same) 35%, (u2) 40%, (op-SOAP) 15%, (op-Mu) 10%.

QUOTE: bs_optimizer/active/inbox/2026-12-14_0253_propose-next_active.md | so the target is the one rev 2.7 named; only its computation changes.
QUOTE: bs_optimizer/theory/THEORY.md | The order-1 object is $-G^+P_{\rm range}m$: project onto ${\rm range}(G)$
DECISION: whether a Muon-direction design derives its scale by O4
R-H0a: PARTLY_ANSWERED
ROW: PASS

## Rev 2.9 (DF70 cited), theory audit (dispatcher fork of the theory expert, job 20261214-043939_D1_audit_865e, HEAD 902571d)
Contract: bs_optimizer/active/inbox/2026-12-14_0253_propose-next_active.md, contract_md5 47f12e6d23eaf3ba08a34174cf138cb1 (md5sum checked). Scored on the whole contract. No signature line: the verdict goes in the job's record.

VERDICT: PASS (no must finding; three wording notes)

Delta against 4d7d37ca (git diff 13e46fb 7f4a808, read): title, the two THEORY.md line cites in R-H0a, R-H0b's DF70 bullets, R-H0c, Lookups, CHANGES (rev 2.9). Question, arms, rules (1)-(2), range projection, predictions, cost, run plan and stop markers are unchanged, so the rev 2.8 section's checks stand.

### RULINGS (BEST_STEP.md) touched
L9 (the only cap is the edge of R), L22 (kernel at the end of the step; theta_k is a truncation), L191 (one step only). Obeyed. DF70's s_line is a measured line optimum on set A along Muon's own step, a stand-in; the text calls it nothing more.

### Checked here
- THEORY.md:207 and :209 hold the two statements R-H0a cites.
- DF70 (knowledge/facts/DF70.md:10, 19-25): the values match; Dn = 1.8107e-02 + 1.5029e-02 = 3.31e-02 and 1.4809e-03 - 1.359e-04 = 1.35e-03. tb_ce.log's replay line shows saved states 0.0 at 150, 300, 500.
- "s_A may differ by up to 10^{1/3} [shape: L_A unimodal]" is right: both grids have ratio 10^{1/6} (bench/stepgap.py:137-141), and on a unimodal L_A each grid minimiser is within one ratio of the optimum.
- "Delta L_F(1) agrees to DF70's printed digits": both codes score per sequence in float64 on the same F seed and size at TF32 off (bench/d1_scale.py seq_losses, bench/tb_split.py seq_losses).

### Row
- R-H0p PASS (whole contract). R-H0 PASS. R-H00 PASS: DF70 gives no eta* and no c^2, so decisions (1) and (2) are open.
- R-H0a PARTLY_ANSWERED, unchanged. R-H0b PARTLY_MEASURED and R-H0c DONE_IN_PART now agree with DF70.
- R-H1 PASS; R-H1b on the contract text only, as for rev 2.8 (bench/d1_scale.py ac3bb8cf, projector not yet written; its trace is owed at the code round).
- R-H2, R-H2a, R-H3, R-H6, R-H7 PASS. R-H2b N/A (no new run). R-H11 PASS: 1 seed, CE, single problem, preliminary. R-H14 PASS.
- R-H8 PASS: the contract's predictions are unchanged and it says DF70 came after them. The rev 2.8 section's numbers were written with DF70 seen and stand for this md5; no d1_scale log exists yet.

### Wording (none blocks)
1. L27: still a 1e-4 nat floor without the label of theory/THEORY.md section 8(d), and theory/ESTIMATORS.md no longer exists (merged into THEORY.md section 8). No branch changes: a state where floor and no-floor verdicts differ reads indeterminate under 8(d), and is not counted either way. At k = 500 DF70's Dn is 13 times the floor.
2. L20: "range(G_mu) = the complement of null(G_D) ∩ span(mu)": the projector removes the known nulls only (THEORY.md 2.8); equality is not proved. The "Range projection" section states the object correctly.
3. Stop markers: a non-finite loss on this bench is arithmetic at every scale (THEORY.md Theorem 6.1 item 5); "left R or unclassified" should read as a bug.

QUOTE: bs_optimizer/active/inbox/2026-12-14_0253_propose-next_active.md | Question, arms, rules (1)–(2), predictions, cost, RUN lines and run labels (`_r28`) are unchanged.
QUOTE: bs_optimizer/theory/THEORY.md | so the default is no floor.
DECISION: whether a Muon-direction design derives its scale by O4
R-H0a: PARTLY_ANSWERED
ROW: PASS

SCORED: d1_smoke_cpu_r28 | ends in `D1 SMOKE OK` (contract rev 2.8 and 2.9 RUN PLAN, active/inbox/2026-12-14_0253_propose-next_active.md) | `D1 SMOKE OK [SMOKE: not usable]`, exit 0 (node/done.txt L267), PROVENANCE UNCHANGED (node/d1_smoke_cpu_r28.log L61-L62, md5 c7a58c55); the direct projector's residual lines read OK at k=150 (L29-L32, L45-L48) | held | check | code smoke on CPU at cut sizes (N 32, NF 32, NA 32, CG 8), POOL md5 not checked: nothing measured is kept; the record expectations of "Range projection" and PRED (1), (2) belong to d1_ehat/d1_scale and are not scored here

SCORED: d1_repro_r28 | replay 150 → 160 max|diff| 0 (bitwise) at TF32 on; held if ≤ 1e-6 abs and `D1 REPRO OK`, missed otherwise or on `POOL MD5 MISMATCH` (90%, contract rev 2.9 L117; 95%, rev 2.8 audit section above) | max|diff| 0 abs; `POOL MD5 OK` 718b0b1b; `REPRO OK` on the lane (login13); `D1 REPRO OK`, `D1 OK`, exit 0, PROVENANCE UNCHANGED (node/d1_repro_r28.log L3, L8, L14, L16-L17, md5 7cdb701e; node/done.txt L296) | held | check | reproduction check only (seed 5, CE, 1 seed, preliminary): PRED (1) and (2) are about d1_scale/d1_ehat and are not scored here

## Scoring of d1_scale_r27 (dispatcher fork of the theory expert, job 20261214-112429_D1_score_judgement_8412, HEAD b75f25be)
Read: $SCRATCH/hn_logs/bso_D1/d1_scale_r27.log (md5 8cff8ba2, whole), its results.json (rule1, stop, the per-state fields) and provenance; node/d1_scale_r27.log and .done (exit 0). Label: 1 seed (seed 5), CE, one step per state, preliminary. POOL md5 OK, TREE CLEAN, PROVENANCE UNCHANGED, `D1 SCALE OK`; stop and flag lists empty; no eta or s_A cap-set.

SCORED: d1_scale_r27 | contract 47f12e6d L109-L110, L115; theory sections for 41ee190f (eta_m/eta_D) and rev 2.8 (rule (1)) | eta*_B 0.719, 0.724, 1.25 at k = 100, 150, 300 and 3.08, 4.27, 11.6 at k = 500, 540, 580; late states resolvable 2 (500, 540); branch (u); eta*_m/eta*_D 1.56, 1.96, 2.20, 6.39, 6.39, 7.38; r_eta of eta*_D 0.108 at 500 and 540 | missed | missed: the proposer's late eta*_B band 1-4 (540 and 580 above it). Held: eta*_B 0.5-2 at k <= 300; >= 2 late states resolvable; branch (u), the modal branch of proposer, tm4 and theory; eta*_m/eta*_D > 2 at 4 of 6 states; r_eta <= 0.3; no non-finite loss

Readings (one step, 1 seed): the F decrease of the eta*_D step matches the line optimum's (R 1.02-1.06 at k = 100-540; k = 580 unresolved). R(eta*_B) and R(eta*_m) are above 0.5 at k = 100, 150 and below at k = 300, 500, 540. (b-mem) needs two states and has one (k = 500): at k = 540 the eta*_D band is not cleared at 2 SE (Z(a) = 6.6e-05 +- 9.4e-05, Dn = 2.27e-04 +- 7.3e-05), so (u) is taken.
Beside DF70 (contract L71): s_A 0.3495 and 0.5756 at k = 150, 500 against 0.3522 and 0.5287 (ratios 1.008 and 1.089, inside 10^{1/3}); Dn 3.309e-02 and 1.323e-03 against 3.314e-02 and 1.345e-03 (from DF70's decreases). The contract's Delta L_F(1) comparison cannot be read: the log and results.json do not save Delta L_F(1) alone. Dn's agreement is consistent with it and does not establish it; a fact written from table (1) says so.

MISS-ROUTED: d1_scale_r27 | no task: the late eta*_B miss is the numerator, read off the run's own arms. eta*_B/eta*_m is 0.89-0.96 (curvature, batch against D), eta*_m/eta*_D = m^Mu.u / g_D.u is 6.4-7.4 at k >= 500, and eta*_D matches the line optimum's decrease. u contains the polar map of m^Mu, so m^Mu.u is positive whatever g_D says (self-projection; section for 41ee190f). Same cause as D3 on SOAP, knowledge/facts/DF10.md
