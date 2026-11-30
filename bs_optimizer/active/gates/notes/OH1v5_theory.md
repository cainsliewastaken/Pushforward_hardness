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
