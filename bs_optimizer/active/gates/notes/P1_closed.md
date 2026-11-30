# P1 rev 9.1 — closed admin c4 (closed_admin:c4), full audit on the closed row, 2026-11-29
Contract: `/pscratch/sd/c/cainslie/hn_logs/held/active_admin/proposals/P1_mse_scale_vs_cap.md` (md5 e28c0d891de6ac5ef9a8653f52743561). Calibrated: PC1–PC12 passed (main agent, 2026-11-29). Earlier rounds by closed_admin:c3 on revs 1–8 are in git (commit 33517ea); this note replaces them for rev 9.1, a new decision.

RULINGS:
- L9 "The only cap is the edge of $R$. There is no ball, damping, radius, fraction or trust level" — OBEYED for the cap (L10, L49–50: the step is capped at the fresh root-test estimate of the edge; the cap is not an option). Note: the 0.999 solver margin (L49–50) is a fraction of the estimate. It is 0.1%, below the estimate's own 1.1–12.5% spread (ACCOUNTS (7)), and no decision depends on it, so I do not count it as a fraction input. If the owner reads L21 strictly, it is one OWNER QUESTION covering P1, P4 and P5 together (all inherit it from a1s1b_red.py / a1s3_split.py:157). Owner, 2026-11-29 (relayed by the main agent): the 0.999 guard is allowed, so this is settled.
- L19 "The only cap is the edge of the region of convergence: 'there should be no ball or anything similar'" — OBEYED.
- L21 "No damping value, radius or fraction as an input... no partial sum is a result" — OBEYED: φ_k and the CG count are stated truncations (k and iterations are parameters); no partial sum is called the result.
- L23 "The metric is the expected loss on all the data" — OBEYED: held-out increases are reported as information effects (L30).
- L191 (§8) "Anything about more than one step or about the final loss" — OBEYED: the held-out loss next to SOAP is a fact-based side reading (L113), not called theory.
- Owner design decisions: cap = edge of R (E10) — obeyed; no bar (L96, L113) — obeyed; the OH1 hold — the owner is asked (L132).

## R-H0p (on the whole contract) — FAIL
1. What the options and readings claim. The options (fresh root test at order 12/24/32; carry every 5 or 10 steps) are methods of estimating the edge. That is E10's open item, not a theory object turned into a choice: allowed. The comparison is stated against ρ̂₃₂, not R (L62): allowed. Held-out increases are read as information effects: allowed.
2. The classification rule makes a claim the logs cannot support. L25: "(ii) Every step up to it lay inside both estimates." L28: "(ii-c) neither: a blow-up with every step inside R and no stand-in or numeric cause found. That contradicts the theory as the project uses it". Class (ii) is tested against ρ̂₂₄ and ρ̂₃₂, and L62–63 say "No error bound against R exists at these points". So "inside both estimates" is taken for "inside R" (an estimator taken for the theory's quantity). ESTIMATORS E10 item 5, verbatim: "A run's logs can separate (i) from (ii) only if they record, per step, the scale and an estimate of $\rho(u)$ with its error (or a check that the step was inside)." P1 logs neither. If ρ̂ overstates ρ(u), a step that left R lands in (ii), and an estimator fault can be reported as a candidate contradiction of the theory.
3. Minimal fix. At every event classified (ii), check that the step was inside R with a certified inner bound: η·|u| below 1/m̂(u) from `bench/srcR.py` ({m̂ < 1} ⊆ R, charter §2). It runs only at events; the proposer states its cost. Steps that pass go to (ii). Steps that fail are "unclassified: inside the root-test estimate, not shown inside R". Rewrite L25 and L28 to match.
4. Internal inconsistency, for the theory and active admins (R-H8): L112 gives "P(any class-(i) event ...) = 0 by construction", but class (i) is defined against min(ρ̂₂₄, ρ̂₃₂) (L24) while the step is capped at 0.999 ρ̂₃₂ (L49). A step with ρ̂₂₄ < η ≤ 0.999 ρ̂₃₂ is class (i), so the probability is not 0. L109 gives P(class (i) | divergence) = 80%, which also contradicts L112.

## Row
- **R-H0c: PASS (NOT_DONE_BEFORE).** C9: the closed scope is the study that stabilises the root test (asymptotics, the order needed for stability). P1 measures how much the step's loss depends on the R estimate it uses. That is allowed by charter §2 / R-H2a and by C9's "Superseded in part". C10: no certification. OH1: no memory, gain or transport, and the owner is asked about the hold. P1 rev 8's uncapped framing is withdrawn by the owner (L86).
- **R-H9: N/A** (no closure).
- **R-H14: PASS.** P1 comes back with a new decision (rev 9) on the owner's two new statements. The content changed, so this is not a loop.
- **R-H5: PASS.** Decision, Needed? and Lookups are present. Spot checks: the v2 results line 30 has 10.1750 / 12.2223 / 3.9863 and 90 / 577 / 127; t4.log line 33 has `edge=none ... end/floor 1.7589`; series_flops(24) = 72.0F at held/oh1/v3/PLAN.md:19; `a1s1b_red.py`, `stepgap.py` and `srcR.py` exist. The cost arithmetic (2.8e13 per run, 1.7e14 for six runs, 5 min per run) checks out.
- **R-H1: FAIL.** The object "inside R" in class (ii-c) is not what is computed ("inside both estimates"). Same finding and fix as R-H0p item 2.
- **R-H3: PASS.** Order k, CG iterations and K are parameters; nothing truncated is called the target.
- **R-H4: PASS.** Published SOAP at F1c's tuned MSE rate 0.015 (preliminary) runs side by side only; no per-flop verdict is drawn.
- **R-H11: PASS.** 3 seeds, MSE, one bench; the fact name carries "MSE preliminary".

Required fixes: (1) the inside-R check at (ii) events against 1/m̂ (R-H0p item 3); (2) L25/L28 wording to match. Forwarded to other admins: R-H0p item 4 (theory, active); the 0.999 margin (settled: owner allows it).

QUOTE: /pscratch/sd/c/cainslie/hn_logs/held/active_admin/proposals/P1_mse_scale_vs_cap.md | (ii-c)** neither: a blow-up with every step inside R and no stand-in or numeric cause found.
QUOTE: bs_optimizer/theory/ESTIMATORS.md | A run's logs can separate (i) from (ii) only if they record, per step, the scale and an estimate of
SIGN gate=P1 role=closed rule=R-H0c verdict=NOT_DONE_BEFORE by=closed_admin:c4 contract_md5=e28c0d891de6ac5ef9a8653f52743561 items=R-H0c
SIGN gate=P1 role=closed rule=ROW verdict=FAIL by=closed_admin:c4 contract_md5=e28c0d891de6ac5ef9a8653f52743561 items=R-H0p,R-H9,R-H14,R-H5,R-H1,R-H3,R-H4,R-H11
R-H0c: NOT_DONE_BEFORE
ROW: FAIL

---
# Round 4: P1 rev 10 — closed admin c4 (closed_admin:c4), 2026-11-29
Contract md5 b2cd54c2722473fa18b04c320c8166a6 (checked). Sub-audit: `/pscratch/sd/c/cainslie/hn_logs/held/closed_admin4/r4/P1.md`. I re-read L34, L38–46, L64, L91, L99 and L105 myself, together with ESTIMATORS L105 (E10, as corrected in 6dc6e3d), FACTS L373, RUNS.md L376/379 and `bso_gap/mse.log` L9–18. Every finding below is upheld.

RULINGS: L9/L19 — see R-H0p A. L21 OBEYED (k, K, CG iterations are parameters), except the carry order (R-H3). L23 OBEYED: R methods are scored on the held-out loss (the owner's metric). L191 OBEYED. Owner rulings: the 0.999 guard is allowed; a divergence inside R is a bug, and rev 10 classifies without claiming inside-R.

## Earlier findings (round 3)
- The (ii-c) "inside R" claim from the estimates is fixed. Rev 10 never calls a step inside R, and the non-finite class rests on E10's exact "no real singularity" bullet, so the 1/m̂ check I asked for is no longer needed (srcR.py is unusable, C10).
- The L112 / L109 contradiction is removed.
- 0.999: settled.

## R-H0p (whole contract) — FAIL
- **A. The overshoot rule rewards methods that overstate the edge.** L40: "if cap_m > cap_ref, an overshoot ... scored at the reference's loss ... This keeps the decision from rewarding steps past the estimated edge."
  - An overshoot is scored zero loss lost, the best possible score (L39).
  - So a method whose estimate exceeds the reference, such as a cheap order-12 test, loses nothing on accuracy and wins on cost in score_m (L43).
  - The cap-is-the-edge rule is then enforced only by a referral after the choice (L45).
  - Fix: score an overshoot against the edge, e.g. at its own capped loss together with an overshoot penalty, or exclude any method with a non-zero overshoot rate from the choice.
- **B. Mathematics misquoted from the theory.** L64: "any rise of the batch loss equals a positive truncation gap L_B(η_t) − φ_k(η_t)". Also L91, "(identity)".
  - ESTIMATORS E10 (L105), as corrected: "implies a truncation gap ΔL_B − φ_k(η) ≥ ΔL_B > 0 ... (the gap is at least the rise, not equal to it)". This is also in the Needed? block.
  - Fix: "any rise of the batch loss is at most the truncation gap L_B(η_t) − φ_k(η_t)".

## Row
- **R-H0c: PASS (NOT_DONE_BEFORE).** C9 and C10 are respected, OH1 code is not run, and rev 8 is withdrawn.
- **R-H9: N/A.** **R-H14: PASS.** **R-H4: PASS** (SOAP side by side). **R-H11: PASS.**
- **R-H1: FAIL.** L45: "it leaves the best available estimate of R". A stand-in is called "best" (R-H1). F15 (FACTS L373) also calls the larger-set estimate "unreliable this far out".
  - Fix: "the order-32 fresh root-test estimate (reference)".
- **R-H3: FAIL.** L34: "carried in between by the order-1 rescale". The carry's order is hard-coded at 1, not a parameter (USER_RULES B2). η*₁ is used without its "[truncation: R dropped]" label (E10 "For contracts").
- **R-H5: FAIL.**
  - L99: "4.2–389 at k = 50". `bso_gap/mse.log` k = 50 gives gn 4.2–389 but pcg_it1 2.89, so the GN/PCG range is 2.89–389. The sub-audit also finds k = 150 to be 0.196–10.9, not 6.8–10.9.
  - L105/L160: "RUNS.md:376" should be RUNS.md:379, the η < 0 note.
  - The cost arithmetic checks out (about 2.2e14 flops).

Required fixes: R-H0p A (the overshoot scoring), R-H0p B ("at most"), R-H1 (no "best"), R-H3 (carry order as a parameter; the η*₁ label), R-H5 (the three citations).

QUOTE: /pscratch/sd/c/cainslie/hn_logs/held/active_admin/proposals/P1_mse_scale_vs_cap.md | so any rise of the batch loss equals a positive truncation gap
QUOTE: bs_optimizer/theory/ESTIMATORS.md | the gap is at least the rise, not equal to it
SIGN gate=P1 role=closed rule=R-H0c verdict=NOT_DONE_BEFORE by=closed_admin:c4 contract_md5=b2cd54c2722473fa18b04c320c8166a6 items=R-H0c
SIGN gate=P1 role=closed rule=ROW verdict=FAIL by=closed_admin:c4 contract_md5=b2cd54c2722473fa18b04c320c8166a6 items=R-H0p,R-H9,R-H14,R-H5,R-H1,R-H3,R-H4,R-H11
R-H0c: NOT_DONE_BEFORE
ROW: FAIL

---
# Round 5: P1 rev 11 — closed admin c4 (closed_admin:c4), 2026-11-30
Contract md5 70f4e956bce81bf64643e4c894692c19 (checked). Sub-audit: `/pscratch/sd/c/cainslie/hn_logs/held/closed_admin4/r5/P1.md`. I re-read L44, L90, L161, L163 and L178 myself, together with CHARTER L395. All three findings below are upheld.

RULINGS: L9/L19 OBEYED, but see R-H0p C on charter L395's guard label. L21 OBEYED (the carry order is now a parameter). L23, L191 OBEYED.

## Round-4 findings
- **Fixed:** R-H0p A (overshoot scoring), R-H0p B ("at most" the gap), R-H1 (no "best"), both R-H3 items, and the F8 ranges.
- RUNS.md:379 is fixed at L113 but **not** at L178 (below).

## R-H0p (whole contract) — FAIL
- **C.** L44: "loss lost = held-out loss at min(η*, 0.999 cap_m) minus held-out loss at min(η*, 0.999 cap_ref)", also L90.
  - These are decreases at steps capped at the guard, and the decision reads them.
  - CHARTER L395 (the guard's scope, recorded before rev 11) requires them to be labelled "cap-set (at 0.999·ρ̂₃₂)".
  - Fix: add the label at L44, L90, and in the fact name.

## Row
- **R-H0c: PASS (NOT_DONE_BEFORE).** **R-H9: N/A.** **R-H1, R-H3, R-H4, R-H11, R-H14: PASS.**
- **R-H5: FAIL.**
  - (a) L178: "RUNS.md:376." should be RUNS.md:379 (as at L113).
  - (b) L161 prices the per-point pool root test at 256 sequences, "8 × 106F = 850F". It was not updated for rev 11's reference set (256 + B_t) or for the 1024-input check at every fifth point.
    - The sub-audit's count is about 492F per step against 410F: 4.5e13 per run, 2.7e14 in total, 24–68 min per run.
    - Two rounds then take 49–136 min, which can exceed L163's "Overall timeout 120 min".
    - Fix: recompute the cost, wall time and timeout.
- Off-row notes for the theory and active admins, from the sub-audit:
  - L148's "0–0.42 later" is against the json cap counts (0.54 / 0.61 at k = 100–300).
  - L157 still predicts "class (iii)", which L71 rules out.
  - L84 and L179 omit B_t from the reference.

QUOTE: /pscratch/sd/c/cainslie/hn_logs/held/active_admin/proposals/P1_mse_scale_vs_cap.md | **loss lost** = held-out loss at min(η*, 0.999 cap_m) minus held-out loss at min(η*, 0.999 cap_ref);
QUOTE: bs_optimizer/CHARTER.md | decreases at a step or corner capped at the guard may be read, labelled "cap-set (at 0.999·ρ̂₃₂)"
SIGN gate=P1 role=closed rule=R-H0c verdict=NOT_DONE_BEFORE by=closed_admin:c4 contract_md5=70f4e956bce81bf64643e4c894692c19 items=R-H0c
SIGN gate=P1 role=closed rule=ROW verdict=FAIL by=closed_admin:c4 contract_md5=70f4e956bce81bf64643e4c894692c19 items=R-H0p,R-H9,R-H14,R-H5,R-H1,R-H3,R-H4,R-H11
R-H0c: NOT_DONE_BEFORE
ROW: FAIL

---
# Round 6: P1 rev 12 (rewrite on the owner's decision, commit 265735c) — closed admin c4 (closed_admin:c4), 2026-11-30
Contract md5 fc25194a3f124094032af21547e47a2d (checked). Full audit, done by the admin itself (56 lines).

RULINGS: L9/L19 OBEYED. The cap is the edge, and only its estimator is chosen (L6, L37); the guard is labelled (L6). L40 (R is target-free) OBEYED (L7). L191 OBEYED (no training run). The owner's "a relatively accurate guess on R is more than enough" becomes the disclosed factor-2 tolerance (L13).

## Round-5 findings
They fall with the dropped parts (score, cost, run): the cap-set label is kept (L9), RUNS.md:379 is fixed (L52), and the cost is recomputed.

## R-H0p (whole contract) — PASS
- The option is the estimator of ρ(u); the cap is not an option.
- The reference is an order-32 estimate "with no error bound against R" (L14).
- The 24→32 change is a spread.
- The batch-radius ordering is stated correctly (exact batch radius ≥ full-data radius; no ordering for estimates, L29).
- No rankings.

## Row
- **R-H0c: PASS (NOT_DONE_BEFORE).** C9's closed scope (stabilising the estimator through its asymptotics) is not touched: this compares cheap estimates against a reference at a stated tolerance, which charter §2 / R-H2a allow. C10 is respected. srcR.py is not used.
- **R-H5: FAIL.** Candidate 1 (L16) is "the linearised source rate r_lin (F2's edge_lin object)" as a candidate cap. closed/SUMMARY's "What must not be repeated" (L24): "No use of the linearised, batch-only estimate of R as R, as a cap or as a constraint. SOAP's MSE step 26× past that estimate still lowered the loss [F8, OH1, OH6]." The contract's R-H0c line (L34) and its Lookups (L50–52) neither cite that rule nor say why testing r_lin again can change the answer.
  - Fix (one line): cite the rule and F8, and state the difference: r_lin is compared with the order-32 reference along the same u, at the owner's factor-2 tolerance, before any use as a cap. If r_lin passes, the closed admin revises that SUMMARY line on this evidence. The candidate itself may stay.
- **R-H9: N/A.** **R-H14: PASS** (new content on an owner decision). **R-H1: PASS** (every candidate and the reference are named estimates). **R-H4: N/A.** **R-H11: PASS** (one seed, preliminary, in the fact name L53).
- **R-H3: PASS.** "[truncation: carry order 1]" is labelled, and CG at 64 is a parameter.
  - Non-blocking: keep the carry order as a code parameter (rev 11's k_c), for the code auditor.
- Cost checks: 9 × 106 = 954F; 80 points × about 1.4e3F ≈ 1.1e5F ≈ 1.7e13 flops. F15's pool/batch ratios 1.09 / 1.54 / 0.58 / 2.18 are the reciprocals of FACTS' m_P/m_B 0.918 / 0.650 / 1.720 / 0.458.

QUOTE: /pscratch/sd/c/cainslie/hn_logs/held/active_admin/proposals/P1_mse_scale_vs_cap.md | the linearised source rate r_lin (F2's edge_lin object; a few F);
QUOTE: bs_optimizer/closed/SUMMARY.md | No use of the linearised, batch-only estimate of R as R, as a cap or as a constraint.
SIGN gate=P1 role=closed rule=R-H0c verdict=NOT_DONE_BEFORE by=closed_admin:c4 contract_md5=fc25194a3f124094032af21547e47a2d items=R-H0c
SIGN gate=P1 role=closed rule=ROW verdict=FAIL by=closed_admin:c4 contract_md5=fc25194a3f124094032af21547e47a2d items=R-H0p,R-H9,R-H14,R-H5,R-H1,R-H3,R-H4,R-H11
R-H0c: NOT_DONE_BEFORE
ROW: FAIL

Rev 12.1 diff-confirm (md5 6e338d5c7b64d70873faa566cfa19938, checked; closed_admin:c4, 2026-11-30). L16 now cites closed/SUMMARY:24 and F8, measures r_lin only against ρ̂_ref ("never used as a cap or constraint in this task"), and says why that can change the answer (F8 never measured it against ρ̂_ref). The R-H5 finding is fixed, and R-H0p is still PASS. Note: if r_lin passes the rule at L21, it becomes a cap only after the closed admin revises SUMMARY:24 on this evidence.
QUOTE: /pscratch/sd/c/cainslie/hn_logs/held/active_admin/proposals/P1_mse_scale_vs_cap.md | which F8 does not measure, so it can change the answer to which cheap estimate guides design;
SIGN gate=P1 role=closed rule=R-H0c verdict=NOT_DONE_BEFORE by=closed_admin:c4 contract_md5=6e338d5c7b64d70873faa566cfa19938 items=R-H0c
SIGN gate=P1 role=closed rule=ROW verdict=PASS by=closed_admin:c4 contract_md5=6e338d5c7b64d70873faa566cfa19938 items=R-H0p,R-H9,R-H14,R-H5,R-H1,R-H3,R-H4,R-H11
R-H0c: NOT_DONE_BEFORE
ROW: PASS

Rev 12.2 confirm (md5 294b7e53884f96d1b11de82705ce623c, checked; closed_admin:c4, 2026-11-30). L21 now excludes r_lin from the choice, per closed/SUMMARY:24; adopting it would need a reopening under closed/. L22 states the factor-2 over-side as E10 class (i) material, disclosed under the owner's tolerance. L41's prediction changed. Nothing touches my row; R-H0p is still PASS and the row PASS stands.
QUOTE: /pscratch/sd/c/cainslie/hn_logs/held/active_admin/proposals/P1_mse_scale_vs_cap.md | Candidate 1 (r_lin) is reported but excluded from the choice
SIGN gate=P1 role=closed rule=R-H0c verdict=NOT_DONE_BEFORE by=closed_admin:c4 contract_md5=294b7e53884f96d1b11de82705ce623c items=R-H0c
SIGN gate=P1 role=closed rule=ROW verdict=PASS by=closed_admin:c4 contract_md5=294b7e53884f96d1b11de82705ce623c items=R-H0p,R-H9,R-H14,R-H5,R-H1,R-H3,R-H4,R-H11
R-H0c: NOT_DONE_BEFORE
ROW: PASS

Binding lines (gate v5, NOTE_FORMAT.md; G1 INSTALL.md §3), closed_admin:c4, 2026-11-30. The contract is the committed inbox copy, md5 294b7e53884f96d1b11de82705ce623c; the verdicts are unchanged from my last round above.
DECISION: which estimate of ρ(u) the design's cap uses, on both losses (OH1 v4 and later design steps).
QUOTE: bs_optimizer/closed/SUMMARY.md | No use of the linearised, batch-only estimate of R as R, as a cap or as a constraint.
R-H0c: NOT_DONE_BEFORE
SIGN gate=P1 role=closed rule=R-H0c verdict=NOT_DONE_BEFORE by=closed_admin:c4 contract_md5=294b7e53884f96d1b11de82705ce623c items=R-H0c
ROW: PASS
SIGN gate=P1 role=closed rule=ROW verdict=PASS by=closed_admin:c4 contract_md5=294b7e53884f96d1b11de82705ce623c items=R-H0p,R-H9,R-H14,R-H5,R-H1,R-H3,R-H4,R-H11
