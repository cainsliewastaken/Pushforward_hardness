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
