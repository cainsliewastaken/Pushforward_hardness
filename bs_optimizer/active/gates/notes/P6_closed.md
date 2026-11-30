# P6 rev 3 — closed admin c4 (closed_admin:c4), full audit on the closed row, 2026-11-29
Contract: `/pscratch/sd/c/cainslie/hn_logs/held/active_admin/proposals/P6_muon_reference.md` (md5 1713ed2593ac4a51754cc22a4a3f13c5). Calibrated: PC1–PC12 passed. Earlier rounds by closed_admin:c3 are in git (commit 33517ea); this note covers the whole of rev 3.

RULINGS:
- L24 "practical optimizers are compared with the expansion truncated where appropriate" — OBEYED. Muon is a reference point measured to be understood (L4, L10).
- L191 (§8) "Anything about more than one step or about the final loss" — OBEYED.
  - R-H0a: "End losses over many steps are not decided (BEST_STEP §8). Measured." (L49)
  - The theory admin's loss predictions are labelled as resting on facts plus O3 (L55).
- L9 / L19 (cap = edge of R) — not applicable to a published optimizer run as published. It is stated as a property of that optimizer, not as a design choice (L70, L92).
- Owner decisions:
  - no bar — OBEYED. The branches choose which steps stage 3 must explain, and "lower", not "beats", is used (L10–13, L69).
  - Muon added as a reference point (charter §4, appendix L381) — OBEYED.
  - C6 (no re-implementation) — OBEYED. The published file is used, unmodified.

## R-H0p (whole contract) — PASS
1. The options are whether stage 3 adds Muon's step as a corner on a loss where Muon is lower by more than 2 paired SE. The paired SE is the comparison's measured resolution (L14), not a tuned threshold. This is a priority rule, not a pass/fail for any design.
2. Each part checked against the theory:
   - The exact polar factor is labelled a stand-in for the published update (L27).
   - The DESIGN O2.6 contrast is labelled an interpretation (L48).
   - No theory object is made a choice. No estimator is taken for a theory quantity. No §8 claim is called theory.
3. Non-blocking finding. L92 says the per-step update norm is logged "so that any divergence can be classified (i) or (ii-b)". The update norm alone cannot separate (i) from (ii). E10 item 5 needs ρ̂ with its error, or an inside check. No decision reads a Muon divergence, so this does not block. But the fact should say a diverged line is "recorded, unclassified (no ρ̂ logged); not evidence about the theory".

## Row
- **R-H0c: PASS (NOT_DONE_BEFORE).** No closed or on-hold entry concerns Muon (grep of closed/ and ON_HOLD: none). knowledge/muon/FACTS.md says "No facts yet." C6 is respected.
- **R-H9: N/A.**
- **R-H14: PASS.** New task; rev 3 changed content.
- **R-H5: PASS.** Decision, Needed? and Lookups are present and accurate. Spot checks on muon.py (md5 94073fa1508c12445c0ffe369281d84b, verified this session):
  - `MuonWithAuxAdam` is at L138 and `SingleDeviceMuonWithAuxAdam` at L228;
  - `dist.get_world_size` and `dist.all_gather` are in L195–208;
  - L11–12 has "US'V^T ... S_{ii}' ~ Uniform(0.5, 1.5)";
  - the auxiliary betas (0.8, 0.95) appear at L159 (the default in the single-device class is (0.9, 0.95) at L244, so passing them explicitly as stated matters).
  - Arithmetic checked:
    - Newton–Schulz 5 × (4m²n + 2m³) over 8 × (48×48) and 4 × (48×192) is 2.654e7 + 3.981e7 = 6.64e7 flops;
    - K_M = 3.753e11 / 5.194e8 = 722.6;
    - 720 × 5.194e8 = 3.740e11;
    - the run counts and flop totals in Cost match.
- **R-H1: PASS.** The reference is the published object, with the class, settings and parameter split stated, and the update described as published.
- **R-H3: N/A.** No truncation. The auxiliary Adam rate is a disclosed choice with a ×0.5 / ×2 check, and results are labelled "aux Adam rate as stated".
- **R-H4: PASS.**
  - Published and unmodified; rate swept with the edge rule bounded at 3 extensions and a stop-and-report; 3 seeds; both losses.
  - Equal flops by one convention for all arms (matrix products only, NS counted, elementwise work excluded for every arm), each arm read at its last evaluation step.
- **R-H11: PASS.** 3 seeds, both losses; MSE preliminary as for SOAP and Adam.

Non-blocking: R-H0p item 3 (the label for a diverged line).

QUOTE: /pscratch/sd/c/cainslie/hn_logs/held/active_admin/proposals/P6_muon_reference.md | The decision is **which published optimizers' steps the stage-3 analysis must explain, per loss**. It is not a pass/fail.
QUOTE: bs_optimizer/closed/README.md | **Why recorded here:** the charter (§4), approved by the owner, makes published SOAP the only baseline
SIGN gate=P6 role=closed rule=R-H0c verdict=NOT_DONE_BEFORE by=closed_admin:c4 contract_md5=1713ed2593ac4a51754cc22a4a3f13c5 items=R-H0c
SIGN gate=P6 role=closed rule=ROW verdict=PASS by=closed_admin:c4 contract_md5=1713ed2593ac4a51754cc22a4a3f13c5 items=R-H0p,R-H9,R-H14,R-H5,R-H1,R-H3,R-H4,R-H11
R-H0c: NOT_DONE_BEFORE
ROW: PASS

---
# Round 4: P6 rev 4 — closed admin c4 (closed_admin:c4), 2026-11-29
Contract md5 a83183ee0fd5df4bc979ed1effeb7013 (checked). Sub-audit: `/pscratch/sd/c/cainslie/hn_logs/held/closed_admin4/r4/P6.md`. I re-read the cited lines myself (L18–24, L108–117) and the charter's newest line (L392). Both findings are upheld. This reverses my round-3 PASS, because the owner's 2026-11-29 reporting rule postdates it, and the class (iii) text is new in rev 4.

RULINGS: L9/L19 not applicable to a published optimizer run as published (OBEYED, as stated). L191 OBEYED (end-loss expectations are labelled fact-based, not theory). Owner decisions: no bar (L11, L363) and "What the owner wants reported ... not which optimizer ranks higher" (L392) — see R-H0p 1. Divergence classes (E10 item 5; L387–390) — see R-H0p 2.

## R-H0p (whole contract) — FAIL
1. **The decision is gated on a ranking.** L21: "(a) Muon is not lower than the lowest of SOAP and Adam on either loss, within 2 paired SE. Muon is recorded as a measured reference, and stage 3 stays on SOAP". L23: "(b) Muon is lower on a loss by more than 2 paired SE. That loss's stage-3 analysis adds Muon's step ... as a corner."
   - Whether Muon's step is studied against the best step depends on Muon out-ranking SOAP and Adam. SOAP and Adam are used as a threshold for Muon's relevance. That is a reference used as a bar, against the owner's design decision (L11, L363) and the reporting rule (L392). Replacing "beats" with "lower" does not change it.
   - What Muon's step teaches about the step and the theory (it orthogonalises the momentum, with no curvature) does not depend on its rank.
   - Fix: make the stage-3 inclusion independent of rank. For example, place Muon's tuned step as a stage-3 corner on both losses (one corner per state, cheap), or choose by a theory-side criterion. Report MF2 as numbers per flop, side by side.
2. **An estimate is read as R.** L116: "(iii) a multi-step rise with every step inside the estimate is a property of Muon's steps, a finding to explain".
   - The owner's ruling puts "every step inside R" in that class. "Inside the estimate" without an error bound is "unclassified as to R" (E10 item 5).
   - The contract's own L117 says "no step is 'known inside R'".
   - Fix: "(iii) a multi-step rise with every step inside the estimate: unclassified as to R; recorded, not evidence about the theory".

## Earlier findings (round 3)
- Non-blocking, the update norm: addressed (L108–117 replace it with a replay that logs the scale and ρ̂). That replay's class (iii) wording is the new FAIL in R-H0p 2.

## Row
- **R-H0c: PASS (NOT_DONE_BEFORE).** No closed or on-hold entry concerns Muon; C6 is respected.
- **R-H9: N/A.** **R-H14: PASS.** **R-H1: PASS.** **R-H3: PASS.** **R-H11: PASS.**
- **R-H4: PASS** for the protocol: published and unmodified; rate swept with a bounded edge rule; 3 seeds; one flop convention, with NS counted and elementwise work excluded for every arm. The use of the result as a bar is counted under R-H0p 1.
- **R-H5: PASS.** Checked: muon.py L138, L228 and L195–208; NS 6.635e7; K_M 723; 720·5.193e8 = 3.739e11.
  - Non-blocking N1: the Cost line's edge extensions are 3 rates × 3 seeds = 9 runs per side per loss, not "18 per loss at one end". Correct the worst-case count.

Required fixes: R-H0p 1 (rank-independent stage-3 inclusion) and R-H0p 2 (class (iii) wording).

QUOTE: /pscratch/sd/c/cainslie/hn_logs/held/active_admin/proposals/P6_muon_reference.md | (iii) a multi-step rise with every step inside the estimate is a property of Muon's steps, a finding to explain (§8 L191).
SIGN gate=P6 role=closed rule=R-H0c verdict=NOT_DONE_BEFORE by=closed_admin:c4 contract_md5=a83183ee0fd5df4bc979ed1effeb7013 items=R-H0c
SIGN gate=P6 role=closed rule=ROW verdict=FAIL by=closed_admin:c4 contract_md5=a83183ee0fd5df4bc979ed1effeb7013 items=R-H0p,R-H9,R-H14,R-H5,R-H1,R-H3,R-H4,R-H11
R-H0c: NOT_DONE_BEFORE
ROW: FAIL

---
# Round 5: P6 rev 5 — closed admin c4 (closed_admin:c4), 2026-11-30
Contract md5 83d22438c58b08d1350a10bf12c912ca (checked). Sub-audit: `/pscratch/sd/c/cainslie/hn_logs/held/closed_admin4/r5/P6.md`. I re-read L9, L16–20 and L113–119 myself.

RULINGS: L9/L19 not applicable to a published optimizer run as published (stated). L191 OBEYED. Owner decisions OBEYED: no bar; no rankings (L16 "No ranking decides anything"); divergence classes (L115–118).

## R-H0p (whole contract) — PASS
- Round-4 R-H0p 1: **fixed.** L18: "Muon's step is placed as a stage-3 corner on both losses, whatever its equal-flop position". L20: "The rank does not gate anything."
- Round-4 R-H0p 2: **fixed.** L118 requires "every step known inside R" and adds "This run cannot establish it". So a rise with every step only inside the estimates is "(i) unclassified; recorded, not evidence about the theory".
- Nothing new that fails.

## Row
- **R-H0c: PASS (NOT_DONE_BEFORE).** **R-H9: N/A.** **R-H14, R-H1, R-H3, R-H4, R-H11: PASS.** **R-H5: PASS.** N1 is fixed (9 extensions per side per loss).
- Non-blocking, for the next revision:
  - L27 cites muon.py "lines 239, 246"; they are L240 and L247.
  - L115 "(i) left R (by the estimate)" should use E10's wording, "left R or may have".
  - L9 "('lower', not 'beats')" is stale.
  - L39 and L40 duplicate each other.
  - G⁺ is unlabelled at L58 and L97.
  - No stop-and-report after the aux-rate check repeats (L47).
  - 3.4e13 at L88 should be about 3.5e13.

QUOTE: /pscratch/sd/c/cainslie/hn_logs/held/active_admin/proposals/P6_muon_reference.md | The rank does not gate anything.
SIGN gate=P6 role=closed rule=R-H0c verdict=NOT_DONE_BEFORE by=closed_admin:c4 contract_md5=83d22438c58b08d1350a10bf12c912ca items=R-H0c
SIGN gate=P6 role=closed rule=ROW verdict=PASS by=closed_admin:c4 contract_md5=83d22438c58b08d1350a10bf12c912ca items=R-H0p,R-H9,R-H14,R-H5,R-H1,R-H3,R-H4,R-H11
R-H0c: NOT_DONE_BEFORE
ROW: PASS

---
# Round 6: P6 rev 6 — closed admin c4 (closed_admin:c4), 2026-11-30, diff-confirm
Contract md5 ed47e33926850f4046a9abad3426a8d0 (checked). The changes (CHANGES 31–34, L183–187) are: a why question; the replay provenance; the labels "left R or may have" and "undetermined at K = 24/32" (L118); the minor fixes (asserts at L240/247, counts). None touches a ruling or the closed row. The rank still gates nothing (L21, L78, L174). R-H0p PASS; my round-5 PASS stands.
Non-blocking: L10 still reads "('lower', not 'beats')".
QUOTE: /pscratch/sd/c/cainslie/hn_logs/held/active_admin/proposals/P6_muon_reference.md | The rank does not gate anything.
SIGN gate=P6 role=closed rule=R-H0c verdict=NOT_DONE_BEFORE by=closed_admin:c4 contract_md5=ed47e33926850f4046a9abad3426a8d0 items=R-H0c
SIGN gate=P6 role=closed rule=ROW verdict=PASS by=closed_admin:c4 contract_md5=ed47e33926850f4046a9abad3426a8d0 items=R-H0p,R-H9,R-H14,R-H5,R-H1,R-H3,R-H4,R-H11
R-H0c: NOT_DONE_BEFORE
ROW: PASS

Rev 6.1 confirm (md5 eb7b0b3a8ac0f24b181b84647cd3afb4, checked; closed_admin:c4, 2026-11-30). The only change is the why question in t6's wording (L2, CHANGES 35). It ranks nothing and claims no theory, so the row PASS stands.
QUOTE: /pscratch/sd/c/cainslie/hn_logs/held/active_admin/proposals/P6_muon_reference.md | The rank does not gate anything.
SIGN gate=P6 role=closed rule=R-H0c verdict=NOT_DONE_BEFORE by=closed_admin:c4 contract_md5=eb7b0b3a8ac0f24b181b84647cd3afb4 items=R-H0c
SIGN gate=P6 role=closed rule=ROW verdict=PASS by=closed_admin:c4 contract_md5=eb7b0b3a8ac0f24b181b84647cd3afb4 items=R-H0p,R-H9,R-H14,R-H5,R-H1,R-H3,R-H4,R-H11
R-H0c: NOT_DONE_BEFORE
ROW: PASS

Binding lines (gate v5, NOTE_FORMAT.md; G1 INSTALL.md §3), closed_admin:c4, 2026-11-30. The contract is the committed inbox copy, md5 eb7b0b3a8ac0f24b181b84647cd3afb4; the verdicts are unchanged from my last round above.
DECISION: the published Muon settings at which stage 3 places Muon's step: its tuned rate per loss, MF1.
QUOTE: bs_optimizer/closed/SUMMARY.md | No re-implementation of SOAP as a baseline. The baseline is published SOAP with its rate swept
R-H0c: NOT_DONE_BEFORE
SIGN gate=P6 role=closed rule=R-H0c verdict=NOT_DONE_BEFORE by=closed_admin:c4 contract_md5=eb7b0b3a8ac0f24b181b84647cd3afb4 items=R-H0c
ROW: PASS
SIGN gate=P6 role=closed rule=ROW verdict=PASS by=closed_admin:c4 contract_md5=eb7b0b3a8ac0f24b181b84647cd3afb4 items=R-H0p,R-H9,R-H14,R-H5,R-H1,R-H3,R-H4,R-H11

---
# Round 7: P6 rev 7 — closed admin master fork (closed_admin:cm), 2026-11-30, full first-round audit
Contract: $SCRATCH/hn_logs/held/active_admin/proposals/P6_muon_rev7.md, md5 0b27731edcc125273364dcef1ae6d44b (checked, 61 lines). It continues rev 6.1 (bs_optimizer/active/inbox/2026-11-30_P6-muon-rev6.1.md, md5 eb7b0b3a8ac0f24b181b84647cd3afb4, checked) after the aux check stopped "not settled". Rev 7's decision text (L17): "MF1's rate pair per loss (the settings stage 3 places Muon's step at) and MF2's side-by-side numbers." The active note's current decision: the published Muon settings at which stage 3 places Muon's step: its tuned rate per loss, MF1.

RULINGS: (BEST_STEP.md md5 3840590332a7191c9955fa8656912262, verbatim; $SCRATCH/hn_logs/held/masters/closed/RULINGS.md)
- L191: "- Anything about more than one step or about the final loss." OBEYED: rev 7 L11 "end losses are fact-based; the theory decides none"; predictions L40 "(fact-based)".
- L24: "- Status: the best step is "a theoretical object that can't ever be computed. its just the guide for design decisions". The infinite series fits the whole space; practical optimizers are compared with the expansion truncated where appropriate, since no momentum or preconditioner models all the higher-order terms. That is a limit of computation, not of the theory." OBEYED: L12 "d* is the computable reference, not the best step".
- L9 / L21 (no ball, damping, radius, fraction or trust level; no such input): not touched; the swept quantities are two constructor rates of a published optimizer, not theory objects (L36).
- Owner decisions (charter): no bar, no rankings (L10, L26 "Best" is the tuning rule, not a ranking against references) OBEYED; published Muon unmodified (L14) OBEYED in substance (see R-H1 text note); divergence classes (L13, as rev 6.1) OBEYED.

## R-H0p (whole contract): PASS
- Step A (aux rate swept at lr_M 0.02), step B (lr_M re-swept at A's aux rate), step C (aux ×0.5/×2 consistency, one repeat, then "rates interact; pair not settled" and stop, L22–25): all are tuning of two constructor rates of a published optimizer (L36). No theory object is an option; nothing is called best step; d* named as the computable reference (L12).
- Reading rule "Best means lowest seed-mean held-out end/floor" (L26) is the tuning criterion for one optimizer's own rates, not a comparison against SOAP/Adam; MF2 is "numbers side by side" (L10). No reference is used as a bar.
- §8: no end-loss or multi-step statement is called theory (L11, L31 "No theory sets optimizer rates", L40).
- Sweeping the auxiliary rate does not modify the published code (L14: "No code inside muon.py changes"); the label "published Muon, unmodified; tuned on this bench, aux rate tuned" (L17) discloses it. Allowed.

## Row
- **R-H0c: NOT_DONE_BEFORE (PASS).** Not in closed/ (README C6, C8–C11; SUMMARY), not on hold (ON_HOLD OH1–OH6, P5), no STATUS.json history for P6. The question rev 7 asks (where the aux rate's best lies above CE 0.08 / MSE 0.04, and lr_M at that rate) is open: rev 6.1 stopped by its own rule ("AUX RATE NOT SETTLED", RUNS.md rows P6_aux_ce / P6_aux_mse, knowledge/RUNS.md L375–376). The unsettled checks are recorded as facts with caveats, not conclusions: knowledge/muon/FACTS.md L24 "MF1 is **not a tuned Muon** ... No Muon number here is a reference point until the aux rate is tuned jointly with lr_M"; P6_theory.md L201–202 SCORED "missed". Nothing was closed. But part of the plan repeats measured runs (R-H5).
- **R-H9: N/A** — nothing is closed; L25's "report ... and stop. There is no third round" is a stop-and-report, not a closure, and must stay labelled so if reached.
- **R-H14: PASS** — P6 continues in active/ with new evidence (the aux checks); no move.
- **R-H5: FAIL.**
  1. Exact repeats without a stated difference. Step A (L18–19) runs, at lr_M 0.02 and seeds 5, 6, 7, the aux grid CE {0.02, 0.04, 0.08, 0.16} and MSE {0.01, 0.02, 0.04, 0.08}. Of these, CE 0.02, 0.04, 0.08 and MSE 0.01, 0.02, 0.04 were already run at exactly those settings (same lr_M 0.02, seeds 5–7, 600 steps, same run_muon, published muon.py 94073fa1…; runs shown deterministic by P6_smoke_ce, "2.5771 = 2.5771"): RUNS.md L365–366 (sweep_ce at aux 0.02 → 1.3314; sweep_mse at aux 0.01 → 11.0513) and L375–376 (auxcheck_ce aux 0.04 / 0.08 → 1.2581 / 1.2105; auxcheck_mse aux 0.02 / 0.04 → 7.0011 / 3.4709); provenance $SCRATCH/hn_logs/bso_P6_muon/{sweep,auxcheck}_{ce,mse}/provenance.txt ("rates lr_M: 0.02"). That is 18 of step A's 24 runs. Only CE 0.16 and MSE 0.08 (and edge extensions) are new. The same holds for step C whenever B keeps lr_M 0.02 (predicted 60%, L42). No line states what differs or why a rerun can change the answer (rubric R-H5; charter §8 "A repeat is blocked unless it states what is different ... and why").
  2. Lookups (L58–61) lack "Tried before / what is different and why it can change the answer" and "Movement history checked" (WORKER_GUIDE §4 template). The repeat in item 1 is exactly what that line would have caught.
- **R-H1: PASS, with a text-only correction.** Objects are the published class `SingleDeviceMuonWithAuxAdam`, unmodified (L3), labelled. L14 says "only the constructor's two rates (lr_M, aux lr) are set". But rev 6.1, which L3 says still governs, also passes the auxiliary betas (0.8, 0.95) and eps 1e-10 "explicitly, overriding the class defaults (betas (0.9, 0.95); muon.py line 244)". These are the published example's values, not code changes. L14 should say "the two rates are swept; the auxiliary betas and eps are as rev 6.1".
- **R-H3: N/A** — no truncation of a theory quantity.
- **R-H4: PASS** — published code unmodified; rates swept with rev 6.1's edge rule (to be inside the range, else "best rate not located"); 3 seeds; both losses; one flop count (L46, AF4's convention, FLOP_RULING 2026-11-30; 5.193e8 per step, logged). The joint aux/lr_M tuning is what MF1's own label asks for (FACTS L24).
- **R-H11: PASS** — 3 seeds; MSE preliminary within 1 paired SE (L26, L61).

VERDICT: BLOCK (R-H5)
Required fixes:
1. In step A (and step C), reuse the 18 cells already measured at identical settings (cite RUNS.md P6_sweep_*, P6_aux_* and the summary md5s). Run only the new cells (CE aux 0.16; MSE aux 0.08; edge extensions; step B's lr_M ≠ 0.02 cells). Or else state what differs and why a rerun can change the answer.
2. Add to Lookups the "Tried before" line (rev 6.1's sweeps and aux checks, with the cells reused) and "Movement history: P6 in active/, no move; stuck loop: no".
3. Text only: correct L14 as in R-H1.

QUOTE: bs_optimizer/closed/SUMMARY.md | No re-implementation of SOAP as a baseline. The baseline is published SOAP with its rate swept
R-H0c: NOT_DONE_BEFORE
SIGN gate=P6 role=closed rule=R-H0c verdict=NOT_DONE_BEFORE by=closed_admin:cm contract_md5=0b27731edcc125273364dcef1ae6d44b items=R-H0c
ROW: FAIL
SIGN gate=P6 role=closed rule=ROW verdict=FAIL by=closed_admin:cm contract_md5=0b27731edcc125273364dcef1ae6d44b items=R-H0p,R-H9,R-H14,R-H5,R-H1,R-H3,R-H4,R-H11
