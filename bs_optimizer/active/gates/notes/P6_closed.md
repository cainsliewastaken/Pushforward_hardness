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
