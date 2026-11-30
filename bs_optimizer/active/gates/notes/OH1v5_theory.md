# Gate note: OH1 v5 rev 1 (what sets the memory's late error q; full-GN transport arm): theory_admin:tm (fork), 2026-11-30
- **Audited:** `bs_optimizer/active/inbox/2026-11-30_OH1-v5-contract-rev1.md`, md5 936d44f28a5d6c180abad61d2491c88a (88 lines, commit 4c80307). Author active_admin:am (fork, proposer); this fork is not the author. First full round, theory row.
- **Calibration:** theory master PC1–PC12 PASS (audit_calibration/LOG.md line 51). Sender checked: COORD term 2, socket 1946880, against the committed ROSTER.json.
RULES_AT: 1919c28 HEAD: 4c80307 FRAME_DIFF: read
- The frame diff is CHARTER: node 62316800, signed work moves at once, node for OH1v4_MSE; and SWARM_SETUP §0c (standing jobs). Neither changes this audit, except that MSE runs need the owner's yes for a node, which the contract states.
DECISION: which memory component the next memory task targets (transport, basis rotation at refresh, or the rest), and whether the full-GN transport is carried into the interim memory design.
QUOTE: bs_optimizer/active/inbox/2026-11-30_OH1-v5-contract-rev1.md | which memory component the next memory task targets: (T) the transport, (B) the basis rotation at refresh, or (H) the rest (drift beyond order 1, the λ stand-in).

RULINGS (BEST_STEP, verbatim, with line number):
- L9 "The only cap is the edge of $R$.": obeyed. The cap is OH1 v4's 0.999·ρ̂₃₂ guard on the estimate. Divergences are classed per E10 item 5, and "inside the estimates is never inside R" (contract line 54).
- L21 "No damping value, radius or fraction as an input. No frozen-kernel statements. The infinite series is the result; no partial sum is a result.": obeyed. Transport order ktr = 1 is a labelled truncation and a parameter. M4's fixed point is cited with its hypotheses (constant q ≥ 0 and ς²).
- L22 "the kernel is the one at the end of the step.": obeyed as a truncation. Ĝd at one state is M2's order-1 transport, not the theory's kernel. Which θ it is evaluated at is a code item (row, R-H1b).
- L23 "The full kernel and the uncertainty on each true kernel mode are taken as known … No distr[ibutional form] …; no per-mode trust levels": obeyed. The gain is MEMORY_GAIN §7's distribution-free per-tensor pool; Theorem 7 is not used. q is the weight-basis scalar filter's error (DESIGN M3/M4), not a per-kernel-mode quantity, and nothing calls it one.
- L191 "Anything about more than one step or about the final loss.": obeyed. End/floor is fact-based and is not read at 1 seed (contract line 61).
OWNER QUESTION: none. The contract's last bullet (whether the owner still wants DESIGN §4 transport estimator (b)) is the proposer's question for the coordinator. It is not a design use of an excluded object.

R-H0p: FAIL (one reading rule; the rest of the frame is sound)
- **Premises corrected by the proposer: both right and kept.**
  - QUOTE: bs_optimizer/active/inbox/2026-11-30_OH1-v5-contract-rev1.md | So read "shortfall from the full-data corner d", not "from d*".
    F20's corners are full-data stand-ins (ACCOUNTS (5); F20 labels). Correct.
  - QUOTE: bs_optimizer/active/inbox/2026-11-30_OH1-v5-contract-rev1.md | An end-loss tie says nothing about the per-step gain (BEST_STEP §8 L191).
    The paired arm 1 − arm 2 values −0.0229 / +0.0333 / +0.0026 (mean +0.0043, SE 0.016) match OH1v4_theory.md SCORED oh1v4_ce_paired_s7. Correct.
- **The why-premise (level gain ⇒ q > 0): sound.**
  - QUOTE: bs_optimizer/active/inbox/2026-11-30_OH1-v5-contract-rev1.md | OH1 v4's derived gain levels off late at about 0.1 instead of decaying
  - From M4's recursion (P_t = (1 − g)P⁻_t at the optimal gain), q_t/P⁻_t = g_t + Δln P⁻_t per step. A level gain of about 0.1 means q > 0 unless P⁻ falls by about 10% per step. That would need ς² to collapse by (0.9)^300 late, which the logged Ssig_bar can rule out.
  - The reading holds without assuming constant ς². Item 0 measures it anyway. Required: report the late Δln P̂⁻ per step beside g (fix 1).
- **Reading rule misstates M4: FAIL.**
  - QUOTE: bs_optimizer/active/inbox/2026-11-30_OH1-v5-contract-rev1.md | If its late MSE gain is not level (M4's first case), item 0 on MSE reads q̂ ≈ 0 and the MSE question becomes the gain's decay, not q.
  - M4's first case (1/t decay) needs q = 0 and constant ς². A gain that is not level does not imply q ≈ 0. The gain can fall with q > 0 while ς² grows, or while the window lag (T median 56, SCORED oh1v4_ce_a1_s5_T) trails a drift.
  - The rule maps the gain's shape to a theory object the theory does not decide from it. The branch must be on item 0's measured q̂, not on the shape.
  - The CE leg also lacks a branch for q̂ within 2 SE of 0 (fix 1).
- **Labels.** The other theory-object readings are labelled correctly:
  - QUOTE: bs_optimizer/active/inbox/2026-11-30_OH1-v5-contract-rev1.md | Every q̂, D̂ and N̂ is a plug-in estimate, never M4's q.
  - QUOTE: bs_optimizer/active/inbox/2026-11-30_OH1-v5-contract-rev1.md | [truncation: order 1, GN part, residual curvature dropped; ktr a parameter; batch estimate of G]
  - So the full-GN transport is M2's truncation, not the theory's T. One label is missing (fix 6).
- **Other checks: pass.**
  - M4's 1/t decay is not used as a bench prediction.
  - No "derived gain beats fixed gain" from one seed.
  - No E5 re-evaluated past-batch reading is used as an unbiased prior: Ĝd is target-free, and the contract keeps M3's setting.
  - No reference is a bar.

QUOTE: bs_optimizer/active/inbox/2026-11-30_OH1-v5-contract-rev1.md | q̂_t = P̂⁻_{t+1} − (1 − g_t)·P̂⁻_t;
- **R-H1. Item 0's q̂ uses the optimal-gain identity with the code's estimated gain.**
  - M4's P_t = (1 − χ_t)P⁻_t holds only at the optimal gain.
  - For a predictable gain g, MEMORY_GAIN Lemma 0(ii) / Theorem 5 give the posterior MSE per tensor as (1 − g)²·trP⁻ + g²·trΣ.
  - The difference is g·trS·(g* − g). Relative to q ≈ g*·trP⁻ it is (g* − g)/g*. At g ≈ 0.1, with the window lag and sd of g_t, that is tens of percent: the same size as the ±0.1 share precision.
  - The exact form is computable from logged fields (Snu_bar, Ssig_bar, g). Fix 2.
QUOTE: bs_optimizer/active/inbox/2026-11-30_OH1-v5-contract-rev1.md | the refresh share: the mean of (nu2 − sig2) at the step after a basis refresh minus its mean elsewhere, over the late mean q̂;
- **R-H1. The refresh share is not an estimator of the basis-rotation part of q.**
  - (a) The units are wrong. A refresh injects once per pf = 10 steps (oh1.py:63 `pf=10`), while q̂ is per step. The per-step share is (excess at refresh)/(pf · mean q̂), so the stated ratio overstates it by up to pf.
  - (b) "Elsewhere" is not a clean baseline. The injected error decays at rate g ≈ 0.1 per step, so it has not cleared before the next refresh 10 steps later, and the "elsewhere" mean contains its tail.
  - (c) The prior-error level must come from per-step raw readings. Snu_bar/Ssig_bar are T-step trailing window means (oh1.py:323–325, `Xb, Yb = sum(X) / T, sum(Y) / T`, T median 56), which smear a refresh spike over about 56 steps.
  - Fix 3: apply the q̂ recursion to the raw per-step nu2 − sig2. Share_B = (mean q̂ at refresh steps − mean q̂ at other steps)/(pf · mean q̂).
QUOTE: bs_optimizer/active/inbox/2026-11-30_OH1-v5-contract-rev1.md | Full-GN transport is carried as interim only if D̂ − N̂_T > 0 by more than 2 SE late on CE, and, on MSE, at ≥ 2 of 3 seeds.
- **R-H1 / R-H2a. The decision's estimator is biased by about the quantity it subtracts.**
  - Write T̂_f = T_f + e_f and T̂_d = T_d + e_d, with zero-mean noises of variance N_f and N_d. Write Δ = T_f − T_d, and T for M2's exact transport.
  - At first order, switching changes q by R = |Δ|² + N_d − N_f + 2(T − T_f)·Δ.
  - But E D̂ = |Δ|² + N_f + N_d − 2C(e_f, e_d). So D̂ − N̂_T estimates |Δ|² + N_d − 2C, which overstates R by N_f − 2C − 2(T − T_f)·Δ.
  - With independent noises that is about N̂_T: the rule counts the noise once instead of twice, in favour of adopting.
  - Fix 4: use D̂ − 2N̂_T, or the split-half cross product (T̂_f^a − T̂_d)·(T̂_f^b − T̂_d), which is unbiased for |Δ|² + N_d − C-terms. Label the cross term with the residual transport as dropped [first order]. Name the q̂ the T share divides by (arm 1's, as the g prediction uses).
QUOTE: bs_optimizer/active/inbox/2026-11-30_OH1-v5-contract-rev1.md | Per-step means over 300 late steps give that.
- **R-H2a. The precision claim is not shown.**
  - The late readings are autocorrelated: g and P̂⁻ through the T-step window; D̂ through the step d. 300 steps are not 300 independent samples, so "SE over steps" needs batch means or an effective count.
  - The refresh share rests on about 30 refresh events per seed of single readings. Per tensor, Var(ν² − ς̂²)/S² ≈ 2(1 + 1/f) at χ ≈ 0 (MEMORY_GAIN §3(b) [w.r.]), pooled over N̂_eff ≈ 203 (s5, preliminary).
  - At q ≈ 0.01·S that gives an SE of share_B of about 0.18 per seed, and about 0.1 at 3 seeds [computation; first order; N̂_eff from one seed]. This is at or above the ±0.1 needed.
  - Fix 5: state each share's SE (autocorrelation-corrected) against ±0.1, and the seeds item 0 uses.

## Row
- R-H0: PASS. The Decision, Needed? and Lookups sections are present.
- R-H0a: PARTLY_ANSWERED.
  - The theory gives M4's recursion and fixed point (P⁻ = (q + √(q² + 4qς²))/2 under constant q and ς²), M2's exact transport and its truncations, O3, and MEMORY_GAIN Theorem 5.
  - It does not give the sizes of q's parts at these states.
  - QUOTE: bs_optimizer/active/inbox/2026-11-30_OH1-v5-contract-rev1.md | Not given: the sizes of q's parts at these states. Measured.
- R-H00: PASS on the question; precision FAIL (R-H2a).
  - The decision (which memory component the next task targets) is real, and each outcome changes it.
  - Effort is medium, with a reason.
- R-H1: FAIL (fixes 2, 3, 4).
- R-H1b: precondition before GPU. trans = gnf is not yet written: oh1.py:15 lists only `'none' | 'gnd' … | 'exact'`, and oh1.py:710–711 raises for ktr ≠ 1. Existing paths traced:
  - T_diag = `st["lam"] * P(st["dprev"])` (oh1.py:429–434): diag of G in SOAP's basis times d_prev, M2 order 1, GN, diagonal. As labelled.
  - The gain g_t from the window of steps t−T..t−1 only (oh1.py:300–349): MEMORY_GAIN §7, predictable. Matches.
  - nu2 and sig2 per step (oh1.py:351–400; sig2 = c_B × the per-sequence variance on the xsep sequences, E1). Matches.
  - For gnf, the code auditor checks:
    - Ĝd = Ψ_xᵀH_ℓΨ_x d/|x| with H_ℓ from the outputs only (target-free, so M3's setting holds);
    - the θ it is evaluated at (θ_{t−1} for M2's order-1 term; θ_t is also order 1, and the choice is to be stated);
    - N̂_T's c_B;
    - D̂ in the same basis and units as q̂.
- R-H2: PASS. Estimates are labelled plug-ins, and no estimate of R is called R.
- R-H2a: FAIL (fixes 4, 5).
- R-H2b0: PASS.
  - Every OH1 v4 run has an exact SCORED line: CE arms 1/2 × s5–7, arm 3 s5, T3c, T6, smokes (OH1v4_theory.md); MSE smoke and T6 a1–a3 (OH1v4MSE_theory.md:114–116).
  - The reused arm-1 log is scored (oh1v4_ce_a1_s5).
- R-H3: FAIL (text).
  - Not stated: for CE, Ĝ = Ψᵀ H_ℓ Ψ is a truncation of the loss to order 2 in the output change (DESIGN §3: "order ℓ_o in general is a parameter"); item 0's optimal-gain identity (fix 2); the first-order dropping of the residual-transport cross term (fix 4).
  - Stated: ktr as a parameter.
- R-H6: PASS.
  - Cited statements: M2–M4, O3, MEMORY_GAIN Theorems 3 and 5, E1.
  - Constants: OH1 v4's, disclosed and held equal (contract line 74). "2 SE" is a disclosed interim constant, and the decision does not depend on its value beyond resolution.
  - The hypotheses of M4 are to be checked by item 0 (fix 1).
- R-H7: PASS.
  - The open OH1 v4 results bearing on this (the gain plateau, i.e. q > 0; the T* miss, as the gain drifts more than predicted) are what this task explains. No new method is built on them.
  - The N̂_eff miss (7× higher) only sharpens the precision estimate above.
- R-H8: PASS. The proposer's numbers, flops and wall are present, and the cost arithmetic checks (below).
- R-H11: PASS. CE is 1 seed and labelled preliminary; MSE has 3 seeds.
- R-H14: PASS. New item; OH1 has been in active since the 11-29 revival; no cycle.
- Text: QUOTE: bs_optimizer/active/inbox/2026-11-30_OH1-v5-contract-rev1.md | seen batches give about 0.4–0.5 of the fresh law (P7_theory L192–193; 1 seed, 2 states)
  - Corrected in theory/ESTIMATORS.md:63 (HOUSEKEEPING_theory.md, CONFIRMED): about 0.4–0.5 is against E6's fresh-law curve at r ≈ 12, at θ_500 only.
  - Measured seen I_32 ÷ fresh corner b is 0.39 (θ_500) and 0.72 (θ_150). Restate it (fix 7).

## Required fixes (one revision; all text or formula, no new runs)
1. MSE branch, and a new CE branch: branch on item 0's q̂ (within 2 SE of 0, or not), never on the gain's shape. Report the late Δln P̂⁻ per step beside g_t.
2. Item 0: P_t = (1 − g_t)²P̂⁻_t + g_t²Σ̂_t (Lemma 0(ii) / Theorem 5, per tensor), or label (1 − g)P⁻ "[truncation: g = g*]" with its error (g* − g)/g* stated.
3. Refresh share: the q̂ recursion on raw per-step nu2 − sig2; share_B = (mean q̂ at refresh steps − mean q̂ elsewhere)/(pf · mean q̂).
4. T share and decision: D̂ − 2N̂_T or the split-half cross product; the residual-transport cross term labelled [first order]; the q̂ in the denominator named.
5. SEs corrected for autocorrelation, stated against ±0.1; the seeds item 0 uses.
6. Labels: CE Ĝ "[truncation: loss to order 2 in the output change, DESIGN §3]"; the θ at which Ĝd is evaluated.
7. "0.4–0.5 of the fresh law" restated as in ESTIMATORS E5's corrected scope note.

## Theory admin's prediction (R-H8)
- **Theory (M4 recursion, exact for the pooled scalar-gain filter's MSE).**
  - q_t = trP⁻_{t+1} − (1 − g_t)²trP⁻_t − g_t²trΣ_t.
  - In a late steady state with g = g* and level P⁻: q = g·trP⁻, so q/trΣ = g²/(1 − g).
  - Hence q > 0 iff Δln P⁻ > −g per step.
- **Computation from the logged late g_ew** (0.0955 s5, 0.120 s6, 0.0949 s7; SCORED lines):
  - q/ς² ≈ 0.0100 (s5), 0.0164 (s6), 0.0100 (s7) [M4 case 2, constant ς², g = g*].
  - Late |Δln P̂⁻| per step < 0.01 ≪ g on all three seeds (80%).
  - The posterior error P ≈ √(qς²) ≈ 0.10–0.13·ς².
- **Transport (first order).**
  - Switching to Ĝd changes q by |Δ|² + N_d − N_f + 2(T − T_f)·Δ.
  - Then g′ ≈ g·√(q′/q) [M4 case 2, q ≪ ς²], and the posterior error falls by the same factor.
  - Only the GN-diagonal defect is removed. The residual curvature, the order ≥ 2 transport, and the basis rotation stay in q.
- **The theory does not decide the sizes of |Δ|² or N_f.** Fact-based (F6, diagonal-in-basis GN fails at one state, preliminary; no fact measures D̂):
  - D̂/q̂ (arm-1 q) 0.1–0.6 (50%);
  - N̂_T/q̂ < 0.2 (55%);
  - the bias-corrected T share above the refresh share at CE s5 (45%);
  - "not resolved" between the top two (40%);
  - late g_t on arm 5: 0.07–0.10 (60%).
- **Computation (cost).**
  - gnf adds one jvp (about 2F_x) and one vjp (about 2F_x) on the 32 xsep sequences, plus per-sequence vjps for N̂_T (about 2F_x in flops, more in wall). That is about +6F; series_flops in the smoke is authoritative.
  - CE: 600 × 259–263F × 1.51e8 = 2.35–2.38e13 flops (the contract's 2.4e13 checks), and about 7.6–7.8 min at arm 1's 446 s.
  - MSE: 600 × 1083F × 1.51e8 = 9.81e13 per seed, 2.94e14 for 3, about 31 min per seed at T6's 3.09 s/step (OH1v4MSE_theory.md:115). The total of about 3.2e14 checks.
- **Not decided by the theory:** the end loss of arm 5 against arm 1 (§8 L191). No theory number is given and none is read at 1 seed. MSE gets no number until the OH1 v4 MSE leg is scored.
R-H0a: PARTLY_ANSWERED
SIGN gate=OH1v5 role=theory rule=R-H0a verdict=PARTLY_ANSWERED by=theory_admin:tm contract_md5=936d44f28a5d6c180abad61d2491c88a items=R-H0a
ROW: FAIL
SIGN gate=OH1v5 role=theory rule=ROW verdict=FAIL by=theory_admin:tm contract_md5=936d44f28a5d6c180abad61d2491c88a items=R-H0p,R-H0,R-H00,R-H1,R-H1b,R-H2,R-H2a,R-H2b0,R-H3,R-H6,R-H7,R-H8,R-H11,R-H14

---
# Gate note: OH1 v5 rev 2, delta round (SWARM_SETUP §2a): theory_admin:tm (fork), not the author, 2026-11-30
- **Audited:** `bs_optimizer/active/inbox/2026-11-30_OH1-v5-contract-rev2.md`, md5 65b2c0ea4ad952744b2b15e8a41f7607 (78 lines). Rev 1: 936d44f2…. Diff read in full; R-H0p on the whole revision.
RULES_AT: 1919c28 HEAD: 056df23 FRAME_DIFF: read
- **Frame diff:** CHARTER gains the node-62316800 rule, "signed work moves at once" and the OH1v4_MSE node approval. SWARM_SETUP gains §0c. None changes a theory statement or this row. Note the rev 2 cost line: "A new node needs the owner's explicit yes for that allocation (CH appendix, 2026-11-30)". This matches the new CHARTER line.
DECISION: whether the next memory task targets (T) the transport, carrying gnf into the interim design, or (H) the rest (order ≥ 2 drift, p7_item1).
QUOTE: bs_optimizer/active/inbox/2026-11-30_OH1-v5-contract-rev2.md | - **Next decision:** whether the next memory task targets (T) the transport, carrying gnf into the interim design, or (H) the rest (order ≥ 2 drift, p7_item1).

RULINGS:
- L9/L19 "The only cap is the edge of $R$.": obeyed. QUOTE (L35): "Cap: 0.999·ρ̂₃₂, the labelled guard on the estimate (CH L391, L395)."
- L21 "No frozen-kernel statements. The infinite series is the result; no partial sum is a result.": obeyed. The transport is labelled "[truncation: transport order 1, ktr a parameter; GN part only, residual curvature dropped; CE loss to order 2 in the output change, DESIGN §3; batch estimate of G.]". Ĝd is evaluated at θ_{t−1} and stated, and is not called the theory's kernel.
- L23 "No distributional form (no Gaussian) is assumed. No per-mode trust levels.": obeyed. The pooled gain is per tensor, from moments; no shrinkage; block SEs are distribution-free.
- L191 "Anything about more than one step or about the final loss.": obeyed. QUOTE (L41): "No end-loss number (fact-based only, BEST_STEP §8 L191)."
OWNER QUESTION: none. The contract keeps estimator (b) as the owner's open test item (DESIGN §7), untested here. No design choice uses an excluded object.

R-H0p: PASS
- The options, in BEST_STEP / DESIGN terms:
  - (T) and (H) are two parts of the scalar-pooled filter's propagation error q (DESIGN M4), read through plug-in estimates.
  - The transport is M2's order-1 GN truncation.
  - Neither option is a theory object offered as a design choice.
- Reading rules:
  - QUOTE (L53): "q̂, D̂, N̂_T and Ŝ_T are plug-ins, never M4's q." Estimates are named as estimates.
  - QUOTE (L35): "inside the estimates" is never "inside R". The E10 classes apply.
- QUOTE (L4): "The pool is basis-invariant (MEMORY_GAIN Theorem 5: "drops no basis rotation, needs no transport at a refresh")".
  - The quote is verbatim from MEMORY_GAIN L253, without the A6-struck "no averaging lag".
  - The reading is right: tr P and tr S are invariant under an orthogonal basis change, so a pure rotation adds nothing to the pooled filter's q.
  - The non-orthogonal part, gnd's λ̂ permuted at a refresh, is assigned to (T) (L30). Correct.
- QUOTE (L8): "Its q̂ equals g·P̂⁻ up to a telescoping term (OH1v5_knowledge: equal to 2–3 digits on all 20 tensors), so g²/(1 − g) holds by construction."
  - Checked algebraically.
  - With g = P̂⁻/S̄ (the ppool gain without its O(b) correction) and Σ̄ = S̄ − P̂⁻: (1 − g)²P̂⁻ + g²Σ̄ = (1 − g)P̂⁻.
  - So q̂_t = P̂⁻_{t+1} − (1 − g_t)P̂⁻_t = g_tP̂⁻_t + ΔP̂⁻ exactly, up to the b_T term.
  - The statement is right, and so is "q > 0, i.e. late Δln P̂⁻ per step > −ḡ" (first order in Δln).
  - Consequence for my round-1 prediction: q/ς² ≈ g²/(1 − g) is an identity of the plug-in at level P̂⁻, not a falsifiable prediction. It is restated as such below.

## Round-1 findings against the diff
1. MSE branch, plus a CE branch, on item 0's q̂, never the gain's shape: FIXED (L9–L10: "Decision tree, per loss … If late q̂ is not > 0 by 2 block SEs: no arm-5 run on that loss"). "gain not level" no longer occurs.
2. Item 0's q̂ from the predictable-gain posterior: FIXED (L29: "q̂_t = P̂⁻_{t+1} − (1 − g_t)²P̂⁻_t − g_t²Ssig_bar_t"). By the identity above, this coincides with the rev-1 form for the plug-in gain. The general form is still the right one to state.
3. Refresh share: FIXED. It is now a diagnostic only, with pf in the denominator, on raw per-step nu2 − sig2, refresh steps from pf (L30); no decision rests on it.
4. T share: FIXED (L12, L33: "D̂ − 2N̂_T is bias-corrected for both estimates' noise, with the residual-transport cross term dropped [first order]"; q̂₁ named).
   - Re-derived: E D̂ = |Δ|² + N_f, and switching to gnf adds N_f, so the net first-order reduction of q is |Δ|² − N_f, estimated by D̂ − 2N̂_T.
   - This is correct when gnd's own noise N_d is negligible. gnd is a function of the λ̂ moments, smoothed over T, so N_d ≪ N_f is plausible. That is not shown: see finding N2.
5. SEs corrected for autocorrelation: PARTLY FIXED.
   - Blocks of 60 ≥ T (median 56) are adequate for the EMA's correlation time, about T/2.
   - Open as N1: the precision check does not test the quantity the decision reads.
6. Labels: FIXED (L31: CE loss order 2; θ_{t−1}).
7. "0.4–0.5 of the fresh law": FIXED. The premises block was removed, and the phrase no longer appears.
- R-H1b: still a precondition. QUOTE (L49): "Code precondition: trans=gnf does not exist yet (oh1.py L15 lists none/gnd/exact)." Checked: bench/oh1.py L15 and L427–L436 have only none / gnd / exact.

## New findings (delta)
- **N1 (R-H2a; formula/text, blocking).**
  - QUOTE (L13): "Item 0 measures whether that is reachable before any GPU time is spent."
  - QUOTE (L11): "If item 0's pooled block SE of q̂ (3 seeds) exceeds 0.1 of its mean: no run".
  - Branch 2 checks the relative SE of q̂ pooled over 3 seeds. Branch 3 decides on Ŝ_T and on arm 5 − arm 1 late q̂ per seed ("at ≥ 2 of 3 seeds").
  - Ŝ_T's error has three parts: (i) q̂₁'s relative SE times Ŝ_T; (ii) D̂'s and N̂_T's own noise; (iii) the different-trajectory denominator. Item 0 measures only (i). A per-seed SE is about √3 × the pooled one.
  - So item 0 bounds only the denominator's share: at a relative SE of 0.1 and Ŝ_T ≤ 0.6, that is ≤ 0.06. It does not show that ±0.1 on Ŝ_T is reachable.
  - Fix:
    - (a) Restate L13: item 0 bounds the denominator's contribution only.
    - (b) Make branch 2 use the per-seed SE, since the decision is per seed. Alternatively, read branch 3 on the 3-seed pooled estimates and state which.
    - (c) Add a check on the 20-step arm-5 smoke: the block-free spread of D̂ − 2N̂_T against ±0.1·q̂₁, or say that the first arm-5 seed's late block SE of Ŝ_T is checked against ±0.1 before seeds 6–7 run.
    - (d) State the dof: 5 blocks of 60 in k 301–600 per seed gives 4 dof, so "2 SE" is about a 94% two-sided t level (t₄ 0.94 ≈ 2.13). Disclose it as an interim rule; L53 already labels the 2-SE thresholds interim.
- **N2 (R-H3; text).**
  - D̂ − 2N̂_T drops gnd's noise N_d. State it: "[first order; gnd's own noise N_d dropped, gnd being a function of T-smoothed λ̂]".
  - Or log N̂_d from the spread of gnd's T_d across the 32 xsep sequences, which is a no-cost per-sequence readout if λ̂ is held.
- **N3 (text nit).** Ŝ_T is predicted "0.1–0.6" at L13 and "0.1–0.5" at L40. Make them one band.

## Row
- R-H0: PASS. Decision, Needed? and Lookups are present.
- R-H00: PASS. The next memory target is (T) or (H). Effort is medium, with a reason. Item 0 gates the GPU spend. N1 concerns how precision is checked, not the decision's value.
- R-H1: PASS for the definitions.
  - T_f is M2's order-1 GN transport, a batch estimate at θ_{t−1}.
  - T_d is gnd (oh1.py L429–434, checked: `if a["trans"] == "gnd" and st.get("dprev") is not None and st.get("lam") is not None:`).
  - q̂ is a plug-in, never M4's q.
- R-H1b: precondition, unchanged. trans=gnf is to be traced before GPU: Ĝd at θ_{t−1} on xsep, D̂ in q̂'s basis and units, N̂_T with c_B, and the refresh steps (oh1.py L821).
- R-H2: PASS.
- R-H2a: FAIL (N1).
- R-H2b0: PASS. All CE OH1v4 runs are scored. The MSE arms are running and are scored by a separate fork; this task's MSE leg waits for them (L34).
- R-H3: PASS with N2 (text). ktr is a parameter; CE order 2, first order and the residual curvature are labelled.
- R-H6: PASS. OH1 v4's constants are disclosed and held equal; the 2-SE rules are interim.
- R-H7: PASS. This task explains the open OH1 v4 reading (level gain; T* and N_eff misses) before building on it. It builds nothing new into a design unless (T) holds, and then only as interim.
- R-H8: PASS on numbers and cost. The theory admin's prediction is below.
- R-H11: PASS. 3 seeds per loss; interim.
- R-H14: PASS. A new entry on OH1v4's results.

## Theory admin's prediction (revised decision)
- **Theory and computation (item 0).**
  - q̂ = gP̂⁻ + ΔP̂⁻ by the plug-in identity, so q̂/Σ̄ ≈ g²/(1 − g) at level P̂⁻. That is 0.0101 / 0.0164 / 0.0100 at late g_ew 0.0955 / 0.120 / 0.0949. This is an identity, not a test.
  - What item 0 tests is (a): Δln P̂⁻ > −ḡ.
  - The level gain is not the estimator's floor. MEMORY_GAIN Prop. 6's clip floor ½√(v_pool/T), with v = 2(1 + 1/31) = 2.06, N̂_eff late median 203 and T 56, is 0.0067 (0.0137 at N̂_eff's q10 of 49). M4's first case gives g ≈ 1/t ≈ 0.002 at t ≈ 450. The measured 0.095–0.120 is 7–18× the floor and about 50× 1/t, which is consistent with q > 0 [computation, first order].
- **Fact-based (logged level g; OH1v5_knowledge's block SEs 0.058–0.188 per tensor-seed).**
  - Item 0 (a) passes on CE at 3/3 seeds, with late |Δln P̂⁻| < 0.01 per step (80%).
  - Branch 2 as written (pooled 3-seed SE ≤ 0.1 of the mean) passes (70%). A per-seed version passes (45%).
- **Theory (first order, M2/M4).**
  - gnf removes only the GN-diagonal defect of the coded transport (diagonal truncation, λ̂ error, λ̂ permutation) and adds its own batch noise N_f. Δq ≈ −(|Δ|² − N_f) − N_d.
  - The residual curvature (M2's second term of H̄), the transport orders ≥ 2 and the drift beyond order 1 stay in q.
  - Then g′ ≈ g·√(q′/q) [M4 case 2, q ≪ ς²], and the posterior error falls by the same factor.
- **Fact-based (F6 one state; no fact measures D̂).**
  - Ŝ_T 0.1–0.6 at CE (50%); N̂_T/q̂₁ < 0.2 (55%).
  - Arm 5's late ḡ 0.07–0.10 (55%).
  - Branch: (T) 30%, (H) 30%, not resolved 40%. This leans to "not resolved" because the decision needs both conditions at ≥ 2 of 3 seeds with about 4 dof per seed.
  - MSE: no number until item 0 runs on the OH1v4 MSE arm-1 logs.
- **Computation (cost; the contract's arithmetic checks).**
  - CE: 600 × 262F × 1.51e8 = 2.374e13 per seed, 7.12e13 for 3; about 7.7 min each (262/253 × 446 s = 462 s).
  - MSE: 600 × 1083F × 1.51e8 = 9.812e13 per seed, 2.944e14 for 3; 31–32 min each at 3.09–3.16 s/step (OH1v4MSE T6).
  - Total 3.66e14.
- **Not decided by the theory:** any end loss (§8 L191).
R-H0a: PARTLY_ANSWERED
SIGN gate=OH1v5 role=theory rule=R-H0a verdict=PARTLY_ANSWERED by=theory_admin:tm contract_md5=65b2c0ea4ad952744b2b15e8a41f7607 items=R-H0a
ROW: FAIL
SIGN gate=OH1v5 role=theory rule=ROW verdict=FAIL by=theory_admin:tm contract_md5=65b2c0ea4ad952744b2b15e8a41f7607 items=R-H0p,R-H0,R-H00,R-H1,R-H1b,R-H2,R-H2a,R-H2b0,R-H3,R-H6,R-H7,R-H8,R-H11,R-H14

# theory_admin:tm (fork), correction and rev 2.1 record, 2026-11-30
RULES_AT: 1919c28 HEAD: a0d812c FRAME_DIFF: read
CORRECTION (tm, N1(d) of the rev 2 delta note above): for t with 4 dof, P(|T| < 2) = 0.8839 and P(T < 2) = 0.9419 (scipy.stats.t(4), computed at a0d812c). So "2 SE" is about an 88% two-sided level, or about 94% one-sided, which is the level that applies to the one-sided "> 0 by 2 SE" tests of branches 1 and 3. My note's "about a 94% two-sided t level (t₄ 0.94 ≈ 2.13)" was wrong. This is a disclosure label of an interim rule, so it changes no verdict. The rev 2 R-H0a PARTLY_ANSWERED and ROW FAIL stand. Rev 2.1 L13 copied the wrong figure ("about a 94% two-sided t level"); rev 2.2's one-line fix should read "about 88% two-sided (94% one-sided) t level (t₄)".
REV2.1 RECORD: bs_optimizer/active/inbox/2026-11-30_OH1-v5-contract-rev2.1.md md5=f784767ad43a81e6db51dbc946dbbf36 (91 lines). N1(b): CONFIRMED; L8 and L11 now use the per-seed block SE ("at 2 or more of the 3 seeds (branch 3 reads per seed)"). N1(c): CONFIRMED; L12 "Seed 5 runs first; if its late block SE of Ŝ_T exceeds 0.1, seeds 6–7 do not run and the reading is "not resolved"". N1(a), N2 and N3 also read as applied (L14 bounds the denominator's part ≤ 0.05 at Ŝ_T ≤ 0.5; L34 labels N_d; one band 0.1–0.5). The only open item is the t-level wording at L13, for rev 2.2. Not re-signed.

# theory_admin:tm (fork): OH1 v5 rev 2.2 text check and re-sign, 2026-11-30
RULES_AT: 1919c28 HEAD: 8e7ae97 FRAME_DIFF: read
REV2.2: bs_optimizer/active/inbox/2026-11-30_OH1-v5-contract-rev2.2.md md5=f5a52fd2b91af7107f45d1cd1ce969fa (93 lines). Diffed against rev 2.1 (f784767a…). The only changes are the header (L1–L3), L13, CHANGES item 4 (L85) and the new rev 2.2 CHANGES block (L92–L93).
CONFIRMED N1(d): L13 now reads "so "2 SE" is about an 88% two-sided t level (t₄; 94% one-sided)", which matches scipy.stats.t(4): P(|T|<2) = 0.8839, P(T<2) = 0.9419. CHANGES item 4 was corrected the same way. Nothing else changed in meaning.
CONFIRMED N1(a)–(c) still met. L8 and L11 use the per-seed block SE ("at 2 or more of the 3 seeds (branch 3 reads per seed)"). L12 has "Seed 5 runs first; if its late block SE of Ŝ_T exceeds 0.1, seeds 6–7 do not run". L14 has "Item 0 checks a necessary condition only: it bounds the denominator q̂₁'s part of Ŝ_T's error (≤ 0.05 at a relative SE of 0.1 and Ŝ_T ≤ 0.5)".
CONFIRMED N2: L34 has "[first order; gnd's own noise N_d dropped, gnd being a function of T-smoothed λ̂]". CONFIRMED N3: one Ŝ_T band, 0.1–0.5 (L14, L41).
R-H0p (whole rev 2.2): PASS, unchanged from rev 2. (T) and (H) are parts of M4's q, read through plug-ins named "never M4's q" (L54). The transport is labelled M2 order 1, GN part, at θ_{t−1}. The cap is the labelled 0.999·ρ̂₃₂ guard. No end loss is called theory. The basis-invariance reading of Theorem 5 is right.
NOTE (non-blocking; for the R-H1b trace of the item-0 script): with B_j = max(60, tensor j's late maximum T) (L30), a tensor with late max T > 150 has ≤ 2 blocks in k 301–600, and one with T ≥ 300 has fewer than 2. The script must say how such tensors enter the per-seed pooled SE: excluded, or pooled first with a common block length. The trace checks that.
R-H1b: still a precondition before GPU. trans=gnf is not in bench/oh1.py (L15: none/gnd/exact). The item-0 script is to be traced too.
R-H0a: PARTLY_ANSWERED
SIGN gate=OH1v5 role=theory rule=R-H0a verdict=PARTLY_ANSWERED by=theory_admin:tm contract_md5=f5a52fd2b91af7107f45d1cd1ce969fa items=R-H0a
ROW: PASS
SIGN gate=OH1v5 role=theory rule=ROW verdict=PASS by=theory_admin:tm contract_md5=f5a52fd2b91af7107f45d1cd1ce969fa items=R-H0p,R-H0,R-H00,R-H1,R-H2,R-H2a,R-H2b0,R-H3,R-H6,R-H7,R-H8,R-H11,R-H14

# theory_admin:tm (fork): OH1v5 R-H1b, theory-to-code trace of the staged code (CE leg; MSE leg held, R-H7 MSEgap), 2026-11-30
RULES_AT: 1919c28 HEAD: 8e7ae97 FRAME_DIFF: read
- Staged code: $SCRATCH/hn_logs/held/OH1v5/code/. md5s checked: bs_optimizer/bench/oh1.py 8e2faef473fcfbe4a7f9f7da1a159edf, run_oh1.sh e0be4a619cf047eedfadd7b8bbabfc03, oh1v5_q.py 69586e73ad0df69fe81913f2c588be0c, oh1v5_repro.py f57dbb004f0cc75d92c66e0a7d29933d, TRACE.md 47635e41d0ba1ab45529ee273bbb930c. Contract: rev 2.2, f5a52fd2b91af7107f45d1cd1ce969fa.
- Every line below was read in the code; TRACE.md was not relied on. The worker's dense check, smoke/test_gnf.out (test_gnf.py a8ea4256…), reads |mean gn_perseq − dense G d|/|G d| = 2.07e-07 (ce) and 1.67e-07 (mse). Seen, not re-run.
R-H1b: GN transport T^(1) = G d (M2, residual curvature dropped) at θ_{t−1} | contract L32: "Ĝd = Ψ_xᵀH_ℓΨ_x d/|x| on the 32 xsep sequences, at θ_{t−1}, where d_prev was taken" | oh1.py L254–271 gn_perseq: one jvp (z, J d) and one vjp of w = H_ℓ J d / (tokens); H_ℓ = I (mse) or diag p − p pᵀ (ce), outputs only, so target-free. The per-token normalisation matches yardstick_seq.loss_fn L91–93 (0.5 Σ_out, mean over tokens). L904–908: at pold = θ_{t−1} (set L915–916 after the previous step's direction), along dprev = θ_t − θ_{t−1} (L585, L588). L477–480: Tr = P(mean over nj) enters prior = ea + Tr (L515; M2: prior mean ḡ_{t−1} + T). L780–785: refused unless v4, xsep=1, prec=gn, gain=ppool, lean=0 | agree
R-H1b: q̂ = P⁻_{t+1} − (1 − g)²P⁻_t − g²ς² (predictable-gain posterior) | contract L30: "q̂_t = P̂⁻_{t+1} − (1 − g_t)²P̂⁻_t − g_t²Ssig_bar_t" | oh1v5_q.py L96 Pm = Snu_bar − Ssig_bar; L104 `v = Pm[t + 1] - (1 - g[t]) ** 2 * Pm[t] - g[t] ** 2 * Ss[t]`; re-set pairs excluded L101 (contract "nreset excluded") | agree
R-H1b: refresh share with its 1/pf (diagnostic only) | contract L31: "(mean q̂ at refresh steps − elsewhere)/(pf · mean q̂)" on raw nu2 − sig2 | oh1v5_q.py L151–169: raw per-step recursion L158; excess = (mean at refresh − elsewhere)/(pf·mean) L167; both refresh sets printed (see F3) | agree; the refresh set is ruled under F3
R-H1b: adoption D̂ − 2N̂_T, Ŝ_T = (D̂ − 2N̂_T)/q̂₁ | contract L12, L33 | oh1.py L481–492: D = |Tr − Td|² in SOAP's basis, with Td = λ̂·P(dprev) computed and not applied. NT = Σ entries of the per-sequence sample variance / nj (ddof 1; E1 with c = 1/nj, without the with-replacement correction since xsep draws are fresh). oh1v5_q.py L183 num = Σ_j(D − 2NT); L261 Ŝ_T = num/q̂₁ over I with the first-order ratio SE L192–194; L265 (T) iff Ŝ_T > 2 SE and q̂₅ − q̂₁ < −2 SE; L266 (H) | agree. Note: num uses 60-step blocks (L188), which fits a per-step, non-windowed quantity
R-H1b: per-seed SE with autocorrelation correction, about 4 dof, "2 SE" | contract L13, L30 | oh1v5_q.py L75–90 non-overlapping block means, ddof=1, SE = sd/√n_b; L111–112 B_j = max(60, late max T) as L30; L237 branch 1 q̂ > 2 SE; L238 branch 2 SE/q̂ > 0.1, per seed, at ≥ 2 of 3 (L279–281) | agree with the contract text. How tensors pool, and tensors with fewer than 2 blocks, are not decided by the contract (F1, F2)
R-H1b: N_d label | contract L34: "[first order; gnd's own noise N_d dropped, gnd being a function of T-smoothed λ̂]" | no code object: N_d is not logged; oh1.py's schema label L1214–1222 says "ESTIMATES (plug-ins), never M4's q or the theory's transport T" | agree (the label lives in the contract; nothing in the code contradicts it)
R-H1b: gain path (ppool, predictable, current reading excluded) | contract L35, L30; MEMORY_GAIN §7 | oh1.py L527–528 `chi, gf = self.ppool_gain(i)` "from steps t-T..t-1 only, BEFORE this step's readings enter"; L540–543 the reading enters the window only after use (ppool_record) | agree, unchanged from OH1v4 arm 1 (traced at OH1v4's R-H1b)
R-H1b: O4 scale and cap | contract L36: "Cap: 0.999·ρ̂₃₂, the labelled guard on the estimate" | oh1.py L1012–1015 es = num/den (O4's η*, before the cap); L1010 top = rcap·Rv (rcap 0.999, ARM0 L63); L1019–1022 two-sided cap2 "cap-set (at 0.999 rho^_32)"; L1016–1018 a non-finite η* stops the run (E10 item 5) | agree, unchanged v4 path
RULING F1 (B_j = max(60, late max T) leaves 6/10/7 of 20 tensors with ≥ 2 blocks; excluded ΣS̄ share 0.49/0.22/0.37):
- Late max T reaches 598 where ppool's window became all steps after a re-set (TRACE F1). For such a tensor P̂⁻ is a cumulative mean with lag ≈ (T+1)/2, up to about 300 steps (MEMORY_GAIN Theorem 3(iv)). Its "late" q̂ is therefore not a late quantity, and no block SE is valid for it at 300 late steps.
- Excluding these tensors (oh1v5_q.py L136, set I) is the right choice. No other estimator gives a valid late SE for them without a new derivation.
- But it is a stand-in the contract does not state: L30 "fewer blocks where a tensor's block is longer" does not decide n_b < 2. The decision then reads q̂ and Ŝ_T as traces over I, not over the network. The script restricts numerator and denominator consistently to I (L260–261).
- The per-seed SE over I can meet N1's ±0.1 and branch 2's 0.1, but only for the subset I.
- Required:
  - (a) contract rev 2.3, one line at L30: "a tensor with fewer than 2 late blocks (window = all steps) is excluded; item 0, Ŝ_T and branches 1–3 read the trace over the included set I, labelled with the excluded share of ΣS̄";
  - (b) every result line labelled "over I (excluded share x)", as the script prints at L229–232.
- No new threshold is set on the excluded share. The share is reported, and a reading at share 0.49 is labelled as resting on half the network.
RULING F2 (sum versus quadrature):
- The statistic is q̂_seed = Σ_{j∈I} q̂_j, Theorem 5's trace; the tr S weights are implicit in the sum.
- Var(Σ_j q̂_j) = Σ_j Var_j + Σ_{j≠l} Cov_jl. All tensors share every batch and the xsep sequences, so Cov ≠ 0 and is generally positive (MEMORY_GAIN Prop. 6: "Directions share the batch, so cross-direction 4th cumulants add").
- Quadrature (indep) drops Cov. It is anti-conservative under positive correlation and is not admissible for the decision.
- The sum of SEs (bound) is the Cauchy–Schwarz upper bound, exact at correlation 1. It is valid but conservative.
- The estimator of the statistic as defined is the block SE of the pooled series itself (common: L127–130). It keeps Cov, at the cost of blocks of max_{j∈I} B_j and so fewer dof.
- The contract's text implies it. L30: "the per-seed SE pools tensors with Theorem 5's tr S weights" pools the quantity, then takes its SE. It does not say a sum or a quadrature of per-tensor SEs.
- Ruling: branches 1–2 (and arm 5's q̂ SEs, L259) use common, with its dof printed. Where common has fewer than 3 blocks (≤ 1 dof), bound decides. Indep is printed only, never decides.
- The script's default `--pool bound` (L203) is not the contract's implied choice. Fix: set the default to the ruling, or pin `--pool common` with the fallback in the run line, and state the rule in rev 2.3's line at L30.
RULING F3 (refresh set):
- Published SOAP (soap.py md5 d90c23e2…): state["step"] += 1 at L163, only from the second call on (the first call initialises and `continue`s, L152). update_preconditioner then refreshes Q by QR when state['step'] > 0 and state['step'] % precondition_frequency == 0 (L302–303), after the step's update.
- oh1.py does the same: st["step"] = 0 at init (L454), += 1 at L464, so st["step"] = k − 1 at step k; update_preconditioner after the direction (L571).
- So the basis is refreshed at the end of steps k with (k − 1) % pf = 0, k > 1 (k = 11, 21, …, 591). The first reading in the new basis is at k + 1. The pair (k, k+1) straddles it: oh1v5_q.py's "SOAP timing" set (L164).
- The contract's set "k = 1 or k % pf = 0" comes from installed oh1.py's flop count (staged L885, `if k == 1 or k % a["pf"] == 0:`). It is off by one: pairs (k, k+1) with k % 10 = 0 lie wholly inside one basis. So it mislabels the refresh-share steps.
- The diagnostic must use the SOAP-timing set. The contract's L31 text is corrected to "(k − 1) % pf = 0, k > 1 (SOAP's st["step"] = k − 1)", a text fix in rev 2.3.
- The same off-by-one in the flop count moves each refresh's 4(m³ + n³) charge one step earlier. It counts 60 refreshes (k = 10…600) where 59 occur (k = 11…591) plus the k = 1 eigh, a difference of one refresh's cost in 600 steps: negligible, noted for the code auditor.
- No decision rests on F3 (L31: "No decision rests on it").
R-H1b: FAIL
SIGN gate=OH1v5 role=theory rule=R-H1b verdict=FAIL by=theory_admin:tm contract_md5=f5a52fd2b91af7107f45d1cd1ce969fa items=R-H1b
- Why FAIL, though every traced code path agrees with the contract's text: the run/no-run decision (branch 2) depends on two choices the contract does not make and the code fills with a default (`--pool bound`) that is not the contract's implied estimator (F2), plus the unstated restriction to I (F1).
- Minimal fixes:
  1. rev 2.3, one line at L30, stating I, its label and the pooled-SE rule (common; bound if < 3 blocks);
  2. oh1v5_q.py's decision SE set to that rule (default or pinned in the run line);
  3. the L31 refresh set text changed to SOAP's timing (diagnostic; text only).
- After these, a text-only re-check of the diff, then PASS. oh1.py itself needs no change.
RULES_AT: 1919c28 HEAD: e533941 FRAME_DIFF: read (correction: the R-H1b section above was checked at HEAD e533941, not 8e7ae97. The frame diff 8e7ae97..e533941 adds 5 SWARM_SETUP lines, read; they do not change this trace)

# theory_admin:tm (fork): OH1 v5 rev 2.3, full check of F1/F2 (item 0's estimator), R-H0p on the whole revision, F3 text, 2026-11-30
RULES_AT: 1919c28 HEAD: 57f398c FRAME_DIFF: read
- **Audited:** bs_optimizer/active/inbox/2026-11-30_1440_active-admin_OH1-v5-contract-rev2.3.md, md5 88d8162d9f341866471725a1c3847a97 (99 lines). Diffed against rev 2.2 (f5a52fd2…).
- Changed: header L1–L3; branch 1 at L10; the SE convention at L13; item 0's estimator at L30; the refresh set at L31; the labels at L54; the rev 2.3 CHANGES (L95–L100). Nothing else changed. There is no frame change since e533941.
F3 CHECK: CONFIRMED. L31: "at published SOAP's refresh steps, the end of steps with (k − 1) % 10 = 0 (oh1.py sets st["step"] = k − 1); the set k = 1 or k % 10 = 0 of oh1.py L821 is a flop-count convention, printed beside and labelled so". This matches the F3 ruling; diagnostic only.
F6 CHECK (branch 1 per seed, 2 of 3, L10): CONFIRMED. It is consistent with branches 2–3 and with the script's reading (oh1v5_q.py L278–281).
F2 CHECK (pooling): CONFIRMED in principle. L30: "The decision quantity is the pooled q̂_t = Σ_j q̂_{j,t} … its per-seed SE is estimated on that pooled series", with bound and indep "printed beside, unused by the branches". That is the F2 ruling's estimator (common). It DEPARTS from the ruling at one point: the ruling's fallback "Where common has fewer than 3 blocks (≤ 1 dof), bound decides" is dropped. L30 allows "⌊300/B⌋ ≥ 2 blocks", i.e. a 1-dof SE deciding branch 2. At ν = 1 the contract's own figure gives the SE a relative sd of 71% (L30: "71% at ν = 1"). An SE that uncertain cannot certify branch 2's "SE ≤ 0.1 of the mean" (R-H2a).
F1 CHECK (block rule; tensors with < 2 blocks): DEPARTS from the F1 ruling.
- L30: "B = max(60, the ΣS̄-weighted late median of T over tensors) … every tensor enters, none is excluded". With "[truncation: on late tensor-steps with T > B the block means are correlated and the SE is understated; … above 0.25 the seed reads branch 2 "not resolvable".]"
- (i) This answers only the SE side. The ruling's reason for exclusion was the object: where ppool's window is all steps (T* = ∞), P̂⁻ is a cumulative mean with lag ≈ (T+1)/2, up to about 300 steps (MEMORY_GAIN Theorem 3(iv)). That tensor's "late" q̂ estimates an average reaching back before k 301. Summing it into the late trace biases the late statistic, which an SE label does not cover (R-H1: the object is not late q).
- (ii) The 0.25 cut-off is a new constant, not derived, and branch 2's run/no-run depends on it (R-H6 (c)). L54 discloses item 0's block rule as interim, but a disclosed constant on which the decision depends is not admissible (charter §5.4: "If the decision does depend on the constant, the constant is derived first").
- (iii) "about 1/√(2ν)" (L30) is the normal-theory relative sd of a sample SD; for block means of ≥ 60 steps it is a CLT approximation. It needs the label "[model: normal block means]" (BEST_STEP L23 binds labels; text).
FORKING PATHS RULING:
- The disclosure (L30, "this rule is fixed after the CE item-0 debug values under the three pooling rules and rev 2.2's block rule were seen (TRACE L85–L91: bound "no run", indep and common "may run")") is present and honest.
- The pooled-series estimator itself (common) follows from the statistic's definition, as ruled before the rev 2.3 choice, independent of the numbers. On that point the disclosure suffices.
- The two departures do not follow from the definition: tensors with an all-steps window now enter, and the bound fallback below 3 blocks is dropped. Both move the seen CE outcome the same way:
  - under the ruling, rev 2.2's I has common blocks of max B_j ≤ 150, at most 2 blocks, so bound decides, and the debug values give bound "no run" (TRACE L89: 2 of 3 seeds > 0.1);
  - rev 2.3's rule leads to "may run" ("common 1 of 3").
- A rule changed after the data were seen, at exactly the point that flips the seen decision, is a FAIL (R-H2a / R-H8), whatever its stated reason.
- Either:
  - (A) apply the earlier ruling, which is data-independent: late statistic over I = tensors whose late window is never all steps, labelled with the excluded ΣS̄ share; common on the pooled series over I with B = max(60, the ΣS̄-weighted late median T over I) (rev 2.3's block length is acceptable once the all-steps tensors are out); bound if ⌊300/B⌋ < 3. Or
  - (B) keep rev 2.3's rule and label every CE item-0 line "rule fixed after the CE item-0 debug values were seen", and re-decide branch 2 on fresh CE arm-1 seeds (e.g. 8–10) before arm 5 runs.
- (A) is the minimal fix and needs no new runs. Both apply to MSE as well, whose debug values were also seen (TRACE L91).
R-H1b NOTE (separate sign, unchanged): the staged oh1v5_q.py is still md5 69586e73 (rev 2.2's per-tensor max-T blocks, exclusion, default `--pool bound`). It implements neither rev 2.3's rule nor ruling (A), so R-H1b stays FAIL until the script and its run line match the signed rule.
R-H0p: PASS on the whole revision.
- The options are unchanged: (T) and (H) are parts of M4's q read through plug-ins named "never M4's q" (L54).
- "Theorem 5's pool is a trace over the network" is right.
- The transport is labelled M2 order 1, GN part, at θ_{t−1}; the cap is the 0.999·ρ̂₃₂ guard; no end loss is called theory.
- The faults above are estimator and constant faults on this row, not premise faults. The 1/√(2ν) label is a text fix.
## Row (rev 2.3)
- R-H0: PASS. R-H00: PASS. R-H1: FAIL (F1 (i): all-steps-window tensors' q̂ is not late q). R-H2: PASS. R-H2a: FAIL (a 1-dof SE decides branch 2; forking paths). R-H2b0: PASS (no OH1v5 run yet; OH1v4 CE scored). R-H3: PASS with the 1/√(2ν) label to add. R-H6: FAIL (the 0.25 cut-off is underived and decision-bearing). R-H7: PASS. R-H8: FAIL (forking paths: the rule was revised after the seen data, at the point that flips them). R-H11: PASS. R-H14: PASS.
- Minimal fixes (one revision, no runs if (A) is taken):
  1. take (A);
  2. drop the 0.25 constant, or derive it (with (A) it is not needed);
  3. label 1/√(2ν) "[model: normal block means]";
  4. oh1v5_q.py and its run line implement the signed rule (R-H1b).
R-H0a: PARTLY_ANSWERED
SIGN gate=OH1v5 role=theory rule=R-H0a verdict=PARTLY_ANSWERED by=theory_admin:tm contract_md5=88d8162d9f341866471725a1c3847a97 items=R-H0a
ROW: FAIL
SIGN gate=OH1v5 role=theory rule=ROW verdict=FAIL by=theory_admin:tm contract_md5=88d8162d9f341866471725a1c3847a97 items=R-H0p,R-H0,R-H00,R-H1,R-H2,R-H2a,R-H2b0,R-H3,R-H6,R-H7,R-H8,R-H11,R-H14
SUPERSEDED (tm, 2026-11-30): the rev 2.3 block above (contract_md5 88d8162d…), its R-H0a and ROW SIGN lines included, is superseded by rev 2.4 (2afcd1df…) on the coordinator's redirect. Those 2.3 lines were appended before the redirect arrived. They are void for the gate and are not to be counted; the rev 2.4 lines below govern.

# theory_admin:tm (fork): OH1 v5 rev 2.4, check of the R-H1b rulings as written, forking paths, R-H0p, 2026-11-30
RULES_AT: 1919c28 HEAD: 83a911f FRAME_DIFF: read
- **Audited:** bs_optimizer/active/inbox/2026-11-30_1442_active-admin_OH1-v5-contract-rev2.4.md, md5 2afcd1dfb617b2f2068a1b1d54edc1fe (104 lines). Diffed against rev 2.3 and rev 2.2.
- Changed against the signed rev 2.2: header; L10 (branch 1 per seed, 2 of 3); L13 (SE convention); L30 (item 0's set and SE); L31 (refresh set); L54 (labels); CHANGES. Nothing else changed.
F1 CONFIRMED (L30): "A tensor with fewer than 2 late blocks (window = all steps) is excluded; item 0, Ŝ_T and branches 1–3 read the trace over the included set I, labelled with the excluded share of ΣS̄". The reason cited is the ruling's (MEMORY_GAIN Theorem 3(iv) lag; "not a late quantity"). The rule is B_j = max(60, late max T). It adds "No threshold is set on the share; a reading at 0.49 is labelled as resting on half the network". Rev 2.3's 0.25 cut-off is withdrawn (CHANGES 2.3→2.4 item 1).
F2 CONFIRMED (L30, L13): "Its SE is the block SE of that pooled series ("common"), in blocks of max_{j∈I} B_j, with its dof printed"; "Where it has fewer than 3 blocks (≤ 1 dof), the sum of per-tensor SEs ("bound" …) decides"; "The quadrature √Σ SE_j² drops the covariances (anti-conservative) and is printed only, never decides"; the same rule gives arm 5's q̂ SEs. This matches the ruling word for word in substance. Rev 2.3's 1/√(2ν) line is gone.
F2 CODE: not yet. L100–L104 (CHANGES item 2): "Code: oh1v5_q.py's decision SE set to this rule (default or pinned in the RUN line), for the code auditor". The staged oh1v5_q.py is still md5 69586e73 (default `--pool bound` at L203; common's blocks of max B_j at L127–130; no fewer-than-3-blocks fallback). So the R-H1b sign stays FAIL until the script or its RUN line implements L30, a precondition before item 0's decision is read. This is not a fault of the contract.
F3 CONFIRMED (L31): "at published SOAP's refresh steps: the end of steps k with (k − 1) % pf = 0, k > 1 (k = 11, 21, …, 591; SOAP's st["step"] = k − 1), so the pair (k, k + 1) straddles the refresh. The set k = 1 or k % pf = 0 of oh1.py's flop count is off by one and is not used."
FORKING PATHS RULING: the disclosure suffices.
- Rev 2.4's rule is the R-H1b ruling written before rev 2.3: exclusion of all-steps-window tensors, common on the pooled series over I, bound below 3 blocks, quadrature never deciding. It follows from the statistic's definition (Theorem 5's trace; shared-batch covariances, MEMORY_GAIN Prop. 6; Theorem 3(iv)'s lag), not from the debug values.
- Applied to the seen CE debug values, it does not pick the permissive outcome. Common over I has blocks of max_{j∈I} B_j ≤ 150, so at most 2 blocks, so bound decides, so "no run" at 2 of 3 seeds (TRACE L89). That is the opposite of the reading that would favour running arm 5.
- So the rule was not chosen to change run/no-run in the favoured direction. The CE item-0 lines carry the disclosure (L30) and need no fresh-seed re-decision. The same holds for MSE (debug s5–s6 seen, TRACE L91).
R-H0p: PASS on the whole rev 2.4.
- The options are (T) and (H), parts of M4's q read through plug-ins "never M4's q" (L54).
- "Theorem 5's trace" is right. The transport is labelled M2 order 1, GN part, at θ_{t−1}. The cap is the labelled 0.999·ρ̂₃₂ guard. No end loss is called theory. "2 SE" is labelled ≈ 88% two-sided at 4 dof. No distributional figure remains unlabelled.
## Row (rev 2.4)
- R-H0: PASS. R-H00: PASS. R-H1: PASS (all-steps-window tensors excluded; the statistic is labelled over I). R-H2: PASS. R-H2a: PASS (common with dof printed; bound below 3 blocks; precision check per seed). R-H2b0: PASS. R-H3: PASS. R-H6: PASS (no underived decision-bearing constant left; the 2-SE rules are disclosed interim). R-H7: PASS. R-H8: PASS (forking-paths ruling above). R-H11: PASS. R-H14: PASS.
- R-H1b: separate sign, still FAIL until oh1v5_q.py or its RUN line implements L30 (above).
- Theory admin's fact-based expectation, from TRACE L85–L89, already seen and so not a prediction: on CE, item 0 branch 2 reads "not resolvable at this cost" (bound decides at ≤ 2 common blocks; 2 of 3 seeds > 0.1). Arm 5 would then not run on CE.
R-H0a: PARTLY_ANSWERED
SIGN gate=OH1v5 role=theory rule=R-H0a verdict=PARTLY_ANSWERED by=theory_admin:tm contract_md5=2afcd1dfb617b2f2068a1b1d54edc1fe items=R-H0a
ROW: PASS
SIGN gate=OH1v5 role=theory rule=ROW verdict=PASS by=theory_admin:tm contract_md5=2afcd1dfb617b2f2068a1b1d54edc1fe items=R-H0p,R-H0,R-H00,R-H1,R-H2,R-H2a,R-H2b0,R-H3,R-H6,R-H7,R-H8,R-H11,R-H14

# theory_admin:tm (fork): OH1 v5 rev 2.5 text check and re-sign; R-H1b on the round-2 code (CE leg), 2026-11-30
RULES_AT: 1919c28 HEAD: ed3daa3 FRAME_DIFF: read
REV2.5: bs_optimizer/active/inbox/2026-11-30_1445_active-admin_OH1-v5-contract-rev2.5.md md5=56b454932f1b1301ea320f9b5e8334f4 (111 lines). Diffed against rev 2.4 (2afcd1df…). Changed: header L1–L3, L13, new L25–L26 (R-H0b debug item-0 citation and expected reading), and the rev 2.5 CHANGES block. Nothing else changed.
CONFIRMED (km2 fix 1, L13): "max_{j∈I} B_j = 134–147, so the pooled series has 2 blocks (1 dof) and **the sum bound (a Cauchy–Schwarz upper bound, no t level) decides**". This states what my F2 ruling gives on these data; the rule itself is unchanged. "No t level" is right: the bound carries no t distribution.
CONFIRMED (km2 fix 2, L25–L26): the debug item-0 values are cited "DEBUG … unaudited", with the expected reading "from debug data already seen, not a result". This matches my rev 2.4 expectation line and changes no rule.
CONFIRMED (km2 fix 3, CHANGES item 3): md5s are added. Non-blocking path slip, for the author and the knowledge admin (R-H12):
- L25 cites "`$SCRATCH/hn_logs/held/OH1v5/code/smoke/item0_ce_debug.out` (md5 b1708b8b…)". The file at that path is md5 c2bf5c17… (a 14:50:18 copy of debug_run1, the earlier pooling).
- The b1708b8b file is `code/debug_run2/item0_ce_debug.out`, and `item0_mse_debug.out` (ad4ebe97…) is in `code/debug_run2/`, not `smoke/`.
- The numbers L25 quotes match debug_run2 (read below). Only the path is wrong.
R-H0p (whole rev 2.5): PASS. It is unchanged from rev 2.4, and the added lines label debug values as debug and the reading as an expectation, not a result. My F1–F3 rulings are untouched (L30, L31 unchanged).
R-H0a: PARTLY_ANSWERED
SIGN gate=OH1v5 role=theory rule=R-H0a verdict=PARTLY_ANSWERED by=theory_admin:tm contract_md5=56b454932f1b1301ea320f9b5e8334f4 items=R-H0a
ROW: PASS
SIGN gate=OH1v5 role=theory rule=ROW verdict=PASS by=theory_admin:tm contract_md5=56b454932f1b1301ea320f9b5e8334f4 items=R-H0p,R-H0,R-H00,R-H1,R-H2,R-H2a,R-H2b0,R-H3,R-H6,R-H7,R-H8,R-H11,R-H14
R-H1b: decision SE (F2) | L30: "the block SE of that pooled series ("common"), in blocks of max_{j∈I} B_j, with its dof printed … Where it has fewer than 3 blocks (≤ 1 dof), the sum of per-tensor SEs ("bound" …) decides" | oh1v5_q.py (md5 3466737b6c5bffffbdb4cbe299303367) L125–136 pool_se: common = block SE of ser = Σ_{j∈I} q̂_{j,t} in blocks of Bc = max B_j (L129–132); `rule = "common" if nbc >= 3 else "bound"` (L134); se and dof returned (L135–136); quadrature computed (L128) and printed only (L237–240); the `--pool` switch removed (argparse L204–207) | agree
R-H1b: F1 exclusion and label | L30: excluded if < 2 late blocks, "every result line says "over I (excluded share x)"" | L141 `I = [r for r in rows if r["nb"] >= 2 and math.isfinite(r["qse"])]`; xshare L145; label on every line L223 `ov = "over I (excluded share %.3f)"`, and on the loss line L287; per-tensor "EXCLUDED (< 2 blocks)"; B_j = max(bmin, late max T) L113 | agree
R-H1b: debug item-0 output, read from the log itself | debug_run2/item0_ce_debug.out (b1708b8b…) | CE over I, excluded share 0.490 / 0.224 / 0.366, I = 6 / 10 / 7 of 20. Common in blocks of 134 / 147 / 144, 2 blocks, 1 dof, so "DECIDES: bound". SE/q̂ 0.107 / 0.130 / 0.079. Branch 1 yes at 3/3 (q̂/SE 9.35 / 7.66 / 12.63). Branch 2 > 0.1 at 2 of 3. Loss line (L90): "item 0 says: no arm-5 run". MSE (debug_run2/item0_mse_debug.out, ad4ebe97…, s5–s6 only): shares 0.493 / 0.133, bound SE/q̂ 0.089 / 0.236 | consistent with the contract's expectation (L26) and with the coordinator's report
R-H1b: dof versus the excluded set and the B_j rule (power) | — | consistent, and a design finding for the active master:
- I keeps exactly the tensors with B_j = max(60, late max T) ≤ 150. Every logged seed has some included tensor with late max T between 134 and 147 > 100, so max_{j∈I} B_j > 100 and ⌊300/B⌋ = 2. Common then always has 2 blocks, and the bound always decides.
- Under this rule common can reach 3 blocks only if every included tensor has late max T ≤ 100. With late medians 15–126 and windows that grow, no logged seed comes close.
- So the bound decides at every seed, and it is the sum of per-tensor SEs. Each of those has 1 dof wherever B_j > 100 (2 blocks), so it is itself a 1-dof estimate (relative sd about 71% under a normal-block model, [model]).
- Branch 2's "SE ≤ 0.1 of q̂" then has little power to pass. The rule tends to read "not resolvable at this cost" whatever the true q precision.
- FINDING (design power, for the active master, not a code fault): with a 300-step late window and B_j up to 150, item 0's gate cannot resolve ±0.1 in general. Ways to raise power, none decided here: a longer late window (e.g. k 201–600 gives ⌊400/B⌋ ≥ 3 for B ≤ 133); pooling the SE across seeds; or reading item 0 on a non-windowed per-step quantity.
- Any change is a contract change with its own forking-paths disclosure (the CE debug values are seen).
R-H1b: PASS
SIGN gate=OH1v5 role=theory rule=R-H1b verdict=PASS by=theory_admin:tm contract_md5=56b454932f1b1301ea320f9b5e8334f4 items=R-H1b
