# P5 rev 4 — closed admin c4 (closed_admin:c4), full audit on the closed row, 2026-11-29
Contract: `/pscratch/sd/c/cainslie/hn_logs/held/active_admin/proposals/P5_split_on_mse.md` (md5 4d93240b14ad39dc27b0eaee5250da80). Calibrated: PC1–PC12 passed. Earlier rounds by closed_admin:c3 are in git (commit 33517ea); this note covers the whole of rev 4.

RULINGS:
- L9 / L19 (the only cap is the edge of R) — OBEYED. Every corner is scaled inside the root-test region (0.999 ρ̂₃₂, a1s3_split.py:157). Edge-bound corners are labelled (E8). The 0.999 margin note is the same as in P1_closed.md. Owner, 2026-11-29 (relayed by the main agent): the 0.999 guard is allowed, so this is settled.
- L21 "no partial sum is a result" — OBEYED. P1 is order-1 GN (n a parameter), G⁺ is CG/MINRES (iterations a parameter), and "The order part of stage 3 is not measured on MSE" (L49).
- L22 "the kernel is the one at the end of the step" — not touched: one-step corners at the state, the same as P2.
- L23 (metric: expected loss on all the data) — OBEYED. Scores are on fresh F.
- L191 (§8) — not touched. One-step quantities only.
- Owner decisions: no bar (L68) — obeyed; no OH1 code (L69) — obeyed.

## R-H0p (whole contract) — PASS
1. The option is the effort split between memory and operator per loss, a design-priority choice. The reading takes nats means of I and max(O, 0) with no threshold, against a CE comparator recomputed without the unconverged corner c.
2. Each part checked against the theory:
   - The corners are named stand-ins.
   - E9's range projection is applied before the solve, so the object is −G⁺P_range m (the theory's object).
   - The CG acceptance is a disclosed truncation, with both-versions robustness.
   - The 24→32 change is a spread.
   - DESIGN O3 gives only the direction of the CE/MSE difference (L44).
   - No estimator is taken for a theory quantity, and no reference is used as a bar.
3. Non-blocking finding. At edge-bound states the contract cites E8: decreases "compare how far each ray can go inside the region, not the operators" (L31). Yet O and I there still enter the decision with only a label. That is acceptable for this decision, because the attainable gain inside R is what an effort split needs, and the best step is also inside R. But the fact should name it "the region-limited gain of the operator change (E8)" rather than "the operator's share". Suggested wording, not a fix.

## Row
- **R-H0c: PASS (NOT_DONE_BEFORE).**
  - OH4 (the diagonal model) is not touched: P5 uses the full-coupled order-1 GN. It does not settle OH4 either (as P2, `held/closed_admin/gate_P2.md`, present).
  - F8's MSE rows are a stand-in (linearised R, rate 0.01, one draw), and the label they change is stated (L52).
  - C9 and C10 are untouched. Nothing in closed/ fixes a per-loss split.
- **R-H9: N/A.**
- **R-H14: PASS.** Rev 4 changed content (comparator without c, KG labels, E9 projection). It is new, not a loop.
- **R-H5: PASS.** Decision, Needed? and Lookups are present and accurate. Spot checks:
  - The P2 contract path, `P2_after_run.md` and `gate_P2.md` exist.
  - provenance.txt:30 has "projection 129.35… s", and state500.log:7 has "DONE 12s".
  - run_a1s3.sh:81 hard-codes `YLOSS=ce YSEED=5`.
  - F1c's MSE 0.02 seeds are 14.53 / 8.98 / 12.00.
  - F20's corners (θ_150 a 0.001883, b 0.06896, d 0.06659; θ_500 a 0.000984, b 0.01709, d 0.02314) reproduce mean I 0.0416, mean max(O, 0) 0.0030, share 0.932, and the shares reading 0.863.
- **R-H1: PASS.** Corner a is SOAP's direction at s_A, labelled whenever s_A ≠ 1. With c excluded, I = b − a and O = d − b, and the comparator is recomputed the same way. 0.932 is distinguished from F20's fixed-order 0.932.
- **R-H3: PASS.** The truncations are stated in the fact name; the order part is not measured and is said so.
- **R-H4: N/A.** No baseline comparison; AF4 is cited as context.
- **R-H11: PASS.** 3 seeds at 2 MSE states (MSE preliminary). The CE comparator is "a point value, 1 seed, one D/F draw (KG1), preliminary", with a rule to add CE seeds if the shares come within ±0.1.

Non-blocking: R-H0p item 3 (the wording of edge-bound O in the fact name).

QUOTE: /pscratch/sd/c/cainslie/hn_logs/held/active_admin/proposals/P5_split_on_mse.md | **The order part of stage 3 is not measured on MSE.**
QUOTE: bs_optimizer/closed/README.md | **Scope:** only the certification of the exact edge of R
SIGN gate=P5 role=closed rule=R-H0c verdict=NOT_DONE_BEFORE by=closed_admin:c4 contract_md5=4d93240b14ad39dc27b0eaee5250da80 items=R-H0c
SIGN gate=P5 role=closed rule=ROW verdict=PASS by=closed_admin:c4 contract_md5=4d93240b14ad39dc27b0eaee5250da80 items=R-H0p,R-H9,R-H14,R-H5,R-H1,R-H3,R-H4,R-H11
R-H0c: NOT_DONE_BEFORE
ROW: PASS

---
# Round 4: P5 rev 5 — closed admin c4 (closed_admin:c4), 2026-11-29
Contract md5 907a0c3d94dd890b737d907b8b633a00 (checked). Sub-audit: `/pscratch/sd/c/cainslie/hn_logs/held/closed_admin4/r4/P5.md`. I re-read L6, L20 and L38–44 myself, and checked F20's saved outputs (`bso_A1s3_r1/s150/`: results.json with scalar corner records, and tensors/corner_{a,b,c,d}.pt, g_D.pt, m.pt; no per-sequence F losses). All three findings are upheld.

RULINGS: L9/L19 — see R-H0p 2. L21 OBEYED (order-1 GN, CG iterations, K are parameters; the order part is not measured). L23 OBEYED. L191 OBEYED. Owner ruling on the guard (charter L391): "a labelled numerical guard on the estimate (never part of the theory's step; no result read from it)".

## R-H0p (whole contract) — FAIL
1. **An iterate difference used as an error bound.** L40: "|dec_F(1000) − dec_F(250)| ≤ 0.02·(d − a). The 0.02 is derived from the decision's ±0.1 on the share: a corner change of 0.02 of the I + O scale moves the share by at most about 0.02".
   - The change between two CG iterates is a self-consistency check. The "at most about 0.02" assumes the 1000-iterate is the G⁺ solve.
   - The contract's own L39 says a stall "bounds nothing".
   - Fix: label the rule a stated acceptance setting [truncation: CG at 1000 iterations], not derived from the precision, and keep the robustness rule (a) as the only basis for a decision.
2. **The guard is described as part of the theory's step.** L6: "corners are capped at 0.999·ρ̂, a numerical stand-in for the supremum at the open edge".
   - The owner's wording is a numerical guard on the estimate, never part of the theory's step.
   - Fix: use the owner's wording.
- Earlier round-3 note (E8 naming of edge-bound O): adopted (L44).

## Row
- **R-H0c: PASS (NOT_DONE_BEFORE).** OH4 is not settled (no diagonal model, MSE only, no order part); C9 and C10 are untouched.
  - Non-blocking: cite C11's reopen condition (b) (the operator part of SOAP's gap) in Lookups, since P5 measures that part on MSE.
- **R-H9: N/A.** **R-H14: PASS.** **R-H1: PASS.** **R-H3: PASS.** **R-H4: N/A.** **R-H11: PASS.**
- **R-H5: FAIL.** L20: "a per-sequence bootstrap of F20's saved F losses at its corners (KG1)". F20 saved no per-sequence F losses, only scalar dec_F values and the corner tensors.
  - Fix: recompute them from the saved corner tensors (add the step to the run order and the cost), or drop the claim.
  - Non-blocking (from the sub-audit): the total is 1.02e14 against the stated "≤ 1e14"; F8's seed has no source line.

Required fixes: R-H0p 1, R-H0p 2, R-H5.

QUOTE: /pscratch/sd/c/cainslie/hn_logs/held/active_admin/proposals/P5_split_on_mse.md | a per-sequence bootstrap of F20's saved F losses at its corners (KG1)
SIGN gate=P5 role=closed rule=R-H0c verdict=NOT_DONE_BEFORE by=closed_admin:c4 contract_md5=907a0c3d94dd890b737d907b8b633a00 items=R-H0c
SIGN gate=P5 role=closed rule=ROW verdict=FAIL by=closed_admin:c4 contract_md5=907a0c3d94dd890b737d907b8b633a00 items=R-H0p,R-H9,R-H14,R-H5,R-H1,R-H3,R-H4,R-H11
R-H0c: NOT_DONE_BEFORE
ROW: FAIL

---
# Round 5: P5 rev 6 — closed admin c4 (closed_admin:c4), 2026-11-30
Contract md5 83b4d3bb23506c6e92e40acb6b5eb417 (checked). Sub-audit: `/pscratch/sd/c/cainslie/hn_logs/held/closed_admin4/r5/P5.md`. I re-read L20, L40–41 and L95 myself, together with `bench/a1s3_split.py` L156–168. Both findings below are upheld.

RULINGS: L9/L19 OBEYED; L6 now uses the owner's guard wording. L21, L23 and L191 OBEYED.

## Round-4 findings
- R-H0p 1 (an iterate difference used as an error bound): **fixed** at L40–41 ("a stated acceptance setting ... not an error bound ... not derived from the precision"; the decision is conditional on corner d's 1000-iterate). A leftover remains at L95 (below).
- R-H0p 2 (the guard wording): **fixed** (L6).
- R-H5 (missing per-sequence F losses): the gap is admitted, and a re-evaluation is added to the run order and the cost, but it is misdescribed (below).
- Non-blocking: C11 (b) is cited (fixed); the 1.02e14 total is fixed; F8's seed source is not fixed (mse.log prints no seed; it is yardstick_seq.py's YSEED default).

## R-H0p (whole contract) — FAIL
- L95, the proposer's self-check: "CG corners are accepted by their effect on the scored decrease (derived from the ±0.1 precision), with robustness for both c and d".
  - This contradicts L40 ("not derived from the precision") and L41 ("Corner d cannot be covered this way").
  - The self-check restates a reading rule that the round-4 fix removed.
  - Fix: make L95 match L40–41.

## Row
- **R-H0c: PASS (NOT_DONE_BEFORE).** **R-H9: N/A.** **R-H14, R-H1, R-H3, R-H11: PASS.** **R-H4: N/A.**
- **R-H5: FAIL.** L20: "a re-evaluation of those saved corner directions on F ... at their logged s_A".
  - The saved `corner_*.pt` are `du`, already scaled by s_A and by any `into_S` rescales (a1s3_split.py L159–161, L165 `A.save_t("corner_%s" % key, du)`).
  - Scaling them again would bootstrap a different point from F20's dec_F.
  - Fix: evaluate the saved tensors as they are (θ + du).
- Referred to the theory admin, from the sub-audit: L107's η* = 1 holds for plain CG iterates, not for least-squares iterates, which L34 makes primary.

QUOTE: /pscratch/sd/c/cainslie/hn_logs/held/active_admin/proposals/P5_split_on_mse.md | CG corners are accepted by their effect on the scored decrease (derived from the ±0.1 precision), with robustness for both c and d
SIGN gate=P5 role=closed rule=R-H0c verdict=NOT_DONE_BEFORE by=closed_admin:c4 contract_md5=83b4d3bb23506c6e92e40acb6b5eb417 items=R-H0c
SIGN gate=P5 role=closed rule=ROW verdict=FAIL by=closed_admin:c4 contract_md5=83b4d3bb23506c6e92e40acb6b5eb417 items=R-H0p,R-H9,R-H14,R-H5,R-H1,R-H3,R-H4,R-H11
R-H0c: NOT_DONE_BEFORE
ROW: FAIL

---
# On hold (closed admin c4, 2026-11-30): P5 is put on hold by the owner (CHARTER L396, commit 265735c: "what does this actually teach us though? it isn't answering why its just measuring something we already know"). It is an owner decision, a hold, not a closure (charter §8): nothing was run, and no direction is closed. The revival condition is in held/active_admin/proposals/P5_ON_HOLD.md (md5 5060d2949858dfc4c4d8a7f220cd2be8): a "why" question that the MSE split answers, tied to a named design decision, through the four admins as a new contract. The entry for active/ON_HOLD is submitted to the active admin (active/inbox/2026-11-30_1111_closed-admin4_P5-hold.md). The verdict below is the last one on P5 rev 6 and stays as the record.
R-H0c: NOT_DONE_BEFORE
ROW: FAIL
