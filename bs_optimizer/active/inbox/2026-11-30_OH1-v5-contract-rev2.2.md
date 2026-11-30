# Proposal OH1 v5 (rev 2.2): is the coded diagonal transport a material part of the memory's late error q, and does the full Gauss–Newton transport lower it? CE, then MSE
rev 2.2, AUTHOR active_admin:am (fork, proposer), 2026-11-30. One-line text revision of rev 2.1 (f784767a…) after its text check; for the text check and the code audit. Supersedes rev 2.1.
RULES_AT: 1919c28 HEAD: a0d812c FRAME_DIFF: read
**Why question.** OH1 v4's pooled gain levels off late at 0.0955 / 0.120 / 0.0949 (CE s5/6/7, OH1v4_theory L219ff), so by DESIGN M4 the filter adds error q > 0 each step. The pool is basis-invariant (MEMORY_GAIN Theorem 5: "drops no basis rotation, needs no transport at a refresh"), so q comes from the transport or from the rest (drift beyond order 1, curvature off the GN part). Which one, and does replacing the coded diagonal transport (gnd) with the full GN product (gnf) lower q?

## Decision (R-H00)
- **Next decision:** whether the next memory task targets (T) the transport, carrying gnf into the interim design, or (H) the rest (order ≥ 2 drift, p7_item1).
- **Item 0 decides what is worth running; it is not a test of q's size.** Its q̂ equals g·P̂⁻ up to a telescoping term (OH1v5_knowledge: equal to 2–3 digits on all 20 tensors), so g²/(1 − g) holds by construction. Item 0 checks only (a) q > 0, i.e. late Δln P̂⁻ per step > −ḡ, and (b) the per-seed block SE of q̂.
- **Decision tree, per loss:**
  1. Item 0 on that loss's OH1 v4 arm-1 logs. If late q̂ is not > 0 by 2 block SEs: no arm-5 run on that loss, and the reading is recorded.
  2. If item 0's per-seed block SE of q̂ exceeds 0.1 of its mean at 2 or more of the 3 seeds (branch 3 reads per seed): no run, recorded as "not resolvable at this cost".
  3. Otherwise arm 5 runs (3 seeds). Target (T), carrying gnf as interim, if late Ŝ_T = (D̂ − 2N̂_T)/q̂₁ > 0 by 2 block SEs **and** arm 5's late q̂ is below arm 1's by 2 block SEs, at ≥ 2 of 3 seeds. Target (H) if both are within 2 SE of 0. Anything else is "not resolved": both go forward to the next memory task. Seed 5 runs first; if its late block SE of Ŝ_T exceeds 0.1, seeds 6–7 do not run and the reading is "not resolved".
  - SE convention: 5 blocks per tensor and seed where the block is 60 steps (k 301–600), i.e. 4 dof, so "2 SE" is about an 88% two-sided t level (t₄; 94% one-sided); fewer blocks where a tensor's block is longer (Method). A disclosed interim rule.
- **Precision:** the shares to ±0.1 (predicted Ŝ_T 0.1–0.5). Item 0 checks a necessary condition only: it bounds the denominator q̂₁'s part of Ŝ_T's error (≤ 0.05 at a relative SE of 0.1 and Ŝ_T ≤ 0.5). The numerator D̂ − 2N̂_T and its SE exist only after arm 5, so a share whose block SE exceeds 0.1 after the run falls to "not resolved" (branch 3).
- **Effort: medium.** About 60 lines of oh1.py (trans=gnf and its logs) plus a code audit; CPU item 0; 3 CE lines; 3 MSE lines on a node.
- **Stop:** per loss, item 0's q̂ and Δln P̂⁻ against ḡ with block SEs; then, if run, Ŝ_T, N̂_T/q̂₁ and the arm 5 − arm 1 late q̂ with SEs; the branch taken. Nothing tightened.

## Needed? (R-H0)
- **R-H0a: PARTLY_ANSWERED.** The theory gives M4's recursion; with a predictable gain the posterior is P_t = (1 − g)²P⁻_t + g²Σ_t (MEMORY_GAIN Lemma 0(ii) / Theorem 5), so q_t = P⁻_{t+1} − P_t. It also gives M2's transport and its truncations, O3, and Theorem 5's basis invariance (which rules out a refresh component). Not given: the size of the transport defect at these states.
- **R-H0b: PARTLY_MEASURED.**
  - OH1 v4 arm-1 logs (ce_s{5,6,7}_a1.json; RUNS L370–378): Snu_bar, Ssig_bar, nu2, sig2, g, T, nreset per tensor and step. Per-step q̂ autocorrelation late: lag 10 0.24–0.76; 50-step block SE of the late mean 0.058–0.188 of the mean per tensor-seed (OH1v5_knowledge).
  - F6: the diagonal weight-basis order-1 model fails where the full GN quadratic passes (one state, preliminary). This is the measured reason to expect a non-zero diagonal defect.
  - p7_item1 (RUNS L380; 1 seed, stand-in G, estimates): G drift at Δ = 1 is 0.135 / 0.0818 / 0.0535 / 0.0184 at k = 50/150/300/500; plug-in g_next 0.0878 at k = 500. This bears on (H).
  - MSE T6 (RUNS L383–385; timing, not results): cap-set on 90–91 of 100 steps; batch ÷ pool ρ̂ > 2 on 26 of 99.
  - Not measured: D̂, N̂_T, q̂ under gnf.
- **R-H0c: NOT_DONE_BEFORE.** A non-diagonal transport was tried: OH1 v1 arm 5 and the 40-arm grid used trans=exact, estimator (b) (grid end/floor 1.3872, a 600-step end on the re-implementation, C6; v1 debug 1.9047, a 100-step end, ON_HOLD L42; the two are not comparable). gnf differs: it is target-free (a GN product on xsep), so M3's setting holds, where (b) breaks it (DESIGN §4). That can change the answer. OH2/OH3 (transport on SOAP's fixed-β₁ average) are a different object and are not settled here.
- **So the task is:** a computation on existing logs (item 0), then a measurement the theory leaves open, if item 0 allows it.

## Method
- **Item 0** (CPU; per tensor; late k 301–600; window re-set steps, nreset, excluded): P̂⁻ = Snu_bar − Ssig_bar; q̂_t = P̂⁻_{t+1} − (1 − g_t)²P̂⁻_t − g_t²Ssig_bar_t; the mean late Δln P̂⁻ beside ḡ. SEs come from non-overlapping blocks of B_j = max(60, tensor j's late maximum T) steps: 60 is above the late median T (56) but below T on the 12% of late tensor-steps with T ≥ 150 (OH1v4_theory L221), where longer blocks keep the block means nearly uncorrelated. 5 blocks per seed where B_j = 60, fewer where it is longer; the per-seed SE pools tensors with Theorem 5's tr S weights.
- **Diagnostic only** (theory fix 3, closed fix 3): the refresh excess on raw per-step nu2 − sig2, (mean q̂ at refresh steps − elsewhere)/(pf · mean q̂), with refresh steps k = 1 or k % 10 = 0 (oh1.py L821). It is computed on arms 1 and 5. In arm 1 it contains gnd's λ̂ permuted (not rotated) at a refresh (oh1.py L279–290; closed C11 D1), which is part of (T). No decision rests on it.
- **Arm 5 (OH1 v5-T):** OH1 v4 arm 1 exactly, except trans=gnf: Ĝd = Ψ_xᵀH_ℓΨ_x d/|x| on the 32 xsep sequences, at θ_{t−1}, where d_prev was taken (θ_t is also order 1; this is the stated choice). [truncation: transport order 1, ktr a parameter; GN part only, residual curvature dropped; CE loss to order 2 in the output change, DESIGN §3; batch estimate of G.] It is target-free.
- **Logged per step and tensor:** D̂ = |T_f − T_d|² in SOAP's basis, in q̂'s units: the defect of the coded diagonal transport (diagonal truncation + λ̂ error + λ̂ permutation), with gnd computed alongside but not applied. N̂_T: E1's variance of Ĝd as a batch mean (c_B, 32 sequences). q̂ as item 0. The count of directions where T_f and T_d differ in sign (DESIGN O1 remark; OH2 items 2, 6).
- Ŝ_T's denominator is arm 1's late q̂ for the same seed (q̂₁; a different trajectory, labelled). D̂ − 2N̂_T is bias-corrected for both estimates' noise, with the residual-transport cross term dropped [first order; gnd's own noise N_d dropped, gnd being a function of T-smoothed λ̂].
- **Seeds and constants:** CE seeds 5–7 (arm-1 logs exist); MSE seeds 5–7 after the OH1v4 MSE arm-1 logs exist and item 0 passes on them. Every constant is OH1 v4 arm 1's, disclosed there and held equal.
- Divergence classes per E10 item 5; "inside the estimates" is never "inside R". Cap: 0.999·ρ̂₃₂, the labelled guard on the estimate (CH L391, L395).

## Predictions
- **Theory admin:** in its note.
- **Proposer:** item 0 passes on CE, all 3 seeds, with late |Δln P̂⁻| < 0.01 ≪ ḡ (80%); per-seed block SE ≤ 0.1 of the mean at ≥ 2 of 3 seeds (45%).
- Arm 5 CE: Ŝ_T 0.1–0.5 (50%); N̂_T/q̂₁ < 0.2 (55%); late ḡ 0.07–0.10 [first order; M4's scalar fixed point applied to the per-tensor pool: truncation, equal SNR within a tensor, constant q and ς² late].
- Branch: (T) 35%, (H) 30%, not resolved 35%. No end-loss number (fact-based only, BEST_STEP §8 L191).

## Cost
- CE: about +9F/step over arm 1's 253F (one jvp and one vjp on xsep, plus per-sequence vjps; series_flops in the smoke is authoritative). 600 × 262F × 1.51e8 = 2.37e13 per seed, 7.1e13 for 3; about 7.7 min each (arm 1: 446 s) on the login05 GPU via runq.
- MSE: 600 × 1083F × 1.51e8 = 9.81e13 per seed, 2.94e14 for 3; about 32 min each at the measured MSE T6 rate of 3.1–3.2 s/step. A new node needs the owner's explicit yes for that allocation (CH appendix, 2026-11-30).
- Item 0: CPU seconds. Total at most 3.66e14.

## Pre-run checks (R-H10, R-H13)
- Code precondition: trans=gnf does not exist yet (oh1.py L15 lists none/gnd/exact). It must be written, code-audited, and traced by the theory admin (R-H1b) before GPU time.
- REPRO OK in the session. An arm-1 reproduction smoke (20 steps) at the tree arm 5 runs on, after the install, matching ce_s5_a1.json exactly. A 20-step arm-5 smoke printing D̂, N̂_T, q̂ and F/step against the predictions. Gate notes from all four admins and the code auditor, with RUN lines from the code audit.

## Labels
CE 3 seeds, MSE 3 seeds, one bench; interim. Conditional on OH1 v4's disclosed constants (b2 0.95, pf 10, gne 2, lamavg pi1, jsub 32, the 0.999 guard, ppool re-set 50, ε 0.05). q̂, D̂, N̂_T and Ŝ_T are plug-ins, never M4's q. The 2-SE thresholds (about 4 dof per seed) are disclosed interim rules.

## Code-audit items (R-H1, R-H1b)
T_f: M2's order-1 GN transport, a batch estimate on xsep, target-free, at θ_{t−1}. T_d: gnd (oh1.py L429–434: λ̂ · P(d_prev)). D̂: the defect of the coded diagonal transport, in q̂'s basis and units. N̂_T: E1 with c_B. q̂: item 0's formula (predictable-gain posterior). Refresh steps from pf.

## Lookups
- **Theory:** DESIGN M2–M4, §3, §4, O1, O3; MEMORY_GAIN Lemma 0, Theorems 3, 5, §7; ESTIMATORS E1, E2, E10; BEST_STEP §7, §8. New mathematics: none.
- **Facts:** F6 (preliminary); OH1v4 SCORED lines (OH1v4_theory L219–233); p7_item1 and the MSE T6 rows (RUNS L380, L383–385); closed/README C11 D1.
- **Tried before:** OH1 v1–v4 (gnd; v1 and the grid also trans=exact, (b)); OH2/OH3 (on hold). What is different: a target-free full GN transport with its defect measured; since M4 makes the late error scale with √q, any part of q it removes shows in g_t.
- **Movement** (STATUS.json): OH1 on hold since 11-29, superseded by the OH1v4 entry; OH1v4 done (MSE leg OH1v4_MSE). OH1 v5 is a new entry on OH1v4's results (the coordinator adds it). Stuck loop: no.
- DESIGN §7 (owner, 2026-11-28: test both transport estimators): (b) stays in the owner's test plan, untested here.

## CHANGES (rev 1 → rev 2)
1. active 1 / theory 3 / closed 3: option (B) dropped (Theorem 5); the refresh excess is kept as a diagnostic on both arms, with pf in the denominator and computed on raw nu2 − sig2; λ̂ permutation assigned to (T); C11 D1 cited.
2. knowledge R-H0b+ 1 / active 5: item 0 stated as not a test (q̂ ≡ g·P̂⁻); it checks q > 0 and the SE only.
3. theory 1 / active 3: branch on item 0's q̂ per loss (CE and MSE), never on the gain's shape; cancel branches 1–2.
4. theory 2: q̂ from the predictable-gain posterior (1 − g)²P⁻ + g²Σ.
5. theory 4: D̂ − 2N̂_T, first-order label, q̂₁ named as the denominator.
6. theory 5 / knowledge R-H0b+ 2 / active 4: block SEs of 60 steps ≥ T; ±0.1 checked by item 0; CE moved to 3 seeds.
7. theory 6: CE Ĝ order-2 label; θ_{t−1} stated.
8. theory 7 / active 9: the premises block and the coordinator note removed; length cut.
9. active 2: D̂ renamed (diagonal + λ̂ error + permutation); the λ stand-in moved out of (H).
10. active 6: re-set steps excluded; refresh steps from pf.
11. active 7 / closed 1, 2 / knowledge 1–3: Theorem 5, F6, p7_item1, MSE T6 rows, OH1 v1 trans=exact cited; movement line fixed.
12. active 8: reproduction smoke at the tree arm 5 runs on. active 10: MSE wall from the measured MSE T6.
13. theory R-H1b: trans=gnf as a code precondition. closed (non-blocking): sign-flip count logged. knowledge R-S2: √q. active non-blocking: (b) in the owner's plan.

## CHANGES (rev 2 → rev 2.1, text only; decision, method and cost unchanged)
1. theory N1(a) / active T1: L14 says item 0 checks a necessary condition, bounding only the denominator's part of Ŝ_T's error; the numerator's SE exists only after arm 5.
2. theory N1(b): branch 2 (L11) and L8 use the per-seed block SE, since branch 3 reads per seed.
3. theory N1(c): seed 5's late block SE of Ŝ_T is checked against ±0.1 before seeds 6–7 run (L12).
4. theory N1(d): 5 blocks of 60 per seed, 4 dof, "2 SE" ≈ 88% two-sided t level (94% one-sided; corrected in rev 2.2), disclosed interim (L13, L54).
5. theory N2: N_d dropped, labelled (L34).
6. theory N3: one Ŝ_T band, 0.1–0.5 (L14, L41).
7. active T2: block length max(60, the tensor's late maximum T), with the 12% of late tensor-steps at T ≥ 150 cited (L30).
8. active T3 / knowledge: 1.3872 and 1.9047 labelled as non-comparable ends (L26).
9. Proposer's SE prediction restated per seed (L40).

## CHANGES (rev 2.1 → rev 2.2, text only; decision, method and cost unchanged)
1. active text check of rev 2.1 / theory N1(d): at 4 dof, P(|t|<2) = 0.884, so "2 SE" is about 88% two-sided (0.942 one-sided), not 94% two-sided (L13; the same figure in CHANGES item 4 of rev 2.1, L85).
