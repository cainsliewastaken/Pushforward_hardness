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
