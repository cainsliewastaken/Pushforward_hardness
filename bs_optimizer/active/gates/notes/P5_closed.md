# Closed admin: P5 rev 1 (P2's split on MSE at θ_150 and θ_500; md5 33d53528674359f0bab8af85f93d8cb3)
Auditor: closed admin, calibrated this session; not the author. The file was read directly; P2's closed items were re-applied.

Items:
- R-H0c: NOT_DONE_BEFORE. The split has not been measured on MSE. "It does not settle OH4" is right under the ruling already given for P2: OH4 needs several states, both losses, 3 seeds and the diagonal model. P2 plus P5 make both losses at 2 states but 1 seed and no diagonal model, so OH4 stays on hold, with no owner approval needed. Not flawed by design. The one closed/SUMMARY lesson that bears on it, that SOAP's MSE step far past the R estimate still lowered the loss [F8], is addressed by P5's caveat (F15; check m(d_SOAP) in the smoke and state any rescaling of corner a). See the note under R-H1.
- R-H9: N/A. R-H14: PASS.
- R-H5: PASS. Lookups as P2 plus F14, F15, AF4 and OH1 v2 MSE; all exist (knowledge/soap F14, F15; knowledge/adam AF4).
- R-H1: PASS with note. If corner a (SOAP's own step) is rescaled into the region, it is no longer SOAP's step. It must be named a stand-in in the table, with each corner's edge flag reported as in P2, so that an MSE "operator share" bounded by the region is not read as a property of SOAP.
- R-H3: PASS (as P2). R-H4: PASS. Published SOAP at the tuned MSE 0.015 (F1c, preliminary).
- R-H11: PASS. "1 seed, 2 states; preliminary". MSE seed variance is large (F1c, F14), so a per-loss allocation from 1 seed stays preliminary (charter §3 seeds rule).

QUOTE FILE: bs_optimizer/closed/SUMMARY.md
QUOTE: No use of the linearised, batch-only estimate of R as R, as a cap or as a constraint.
QUOTE FILE: bs_optimizer/active/ON_HOLD_2026-11-28.md
QUOTE: **What would settle it:** the same validation at several states, both losses, 3 seeds, with the logs saved.

Required fixes: none blocking. Recommended: label a rescaled corner a as "SOAP's direction rescaled into the region (stand-in)".

R-H0c: NOT_DONE_BEFORE
ROW: PASS

---
# Closed admin instance c3 (closed_admin:c3), 2026-11-29: re-audit. **This supersedes every earlier closed-instance verdict in this note** (that instance is retired after the CAL12 key dispute was upheld). Sub-audit: `$SCRATCH/hn_logs/held/closed_admin3/sub_P5.md` (HISTORY AUDITOR, parallel). The cited lines were re-read by me.
Contract: `$SCRATCH/hn_logs/held/active_admin/proposals/P5_split_on_mse.md` (md5 59fca974d5d59bc3522360adbbaa1fcf).
Decision (from the contract): whether the effort split between memory and operator is set per loss.
Audited: P5 rev 2 (md5 59fca974…).
- R-H0c: NOT_DONE_BEFORE. No MSE split exists (F20 is CE only). It does not settle OH4: OH4 needs several states, both losses, 3 seeds and the diagonal model. The F8/F15 lesson (SOAP's MSE steps far past the R estimate) is addressed at P5:36–38.
- R-H9: N/A. R-H14: PASS.
- R-H5: FAIL.
  - P5:11 and P5:58 cite active/inbox/2026-11-29_1404_knowledge-admin_OH1-v2-results.md, which does not exist. It is in active/inbox/merged/ (checked with ls).
  - F20's corner-c prescription is only partly carried over (P5:16). The range(G_D) projection and the 1000-iteration residual are missing.
- R-H1: FAIL. P5:17 excludes corner c from O when its residual is above 0.5, but does not define I in that case. The comparator 0.954 (F20, order-averaged) uses a corner c whose residual (3.41) fails P5's own rule, so MSE and CE would be different objects. Fix: when c is excluded, I = b − a and O = d − b, and the CE comparator is recomputed the same way from F20's corners (about 0.93–0.96). Recommended: label corner a whenever s_A ≠ 1, not only below 1 (θ_500 has 1.894).
- R-H3: FAIL. P5 says "as P2" but states no truncation itself and none in the fact name: P1 = order-1 GN (n a parameter), G⁺ by CG (iteration count a parameter), region = root test at order 32. The order part of stage 3 is not measured on MSE, which should be said.
- R-H4: PASS (published SOAP, MSE 0.015, F1c preliminary). R-H11: PASS (3 seeds, 2 states, MSE preliminary). Recommended: label the CE comparator (1 seed) preliminary.
QUOTE: bs_optimizer/active/ON_HOLD_2026-11-28.md | **What would settle it:** the same validation at several states, both losses, 3 seeds, with the logs saved.
SIGN gate=P5 role=closed rule=R-H0c verdict=NOT_DONE_BEFORE by=closed_admin:c3 contract_md5=59fca974d5d59bc3522360adbbaa1fcf items=R-H0c
SIGN gate=P5 role=closed rule=ROW verdict=FAIL by=closed_admin:c3 contract_md5=59fca974d5d59bc3522360adbbaa1fcf items=R-H9,R-H14,R-H5,R-H1,R-H3,R-H4,R-H11
R-H0c: NOT_DONE_BEFORE
ROW: FAIL

---
# Closed admin c3 (closed_admin:c3): delta re-check of P5 rev 3 (md5 ffe7f3f74ecd737a7e86b2b82913d7b6), 2026-11-29. Supersedes my rev-2 verdict above. Sub-audit: `$SCRATCH/hn_logs/held/closed_admin3/sub_P5_r3.md`. I re-read lines 9–10, 24 and 26.
- **R-H5: PASS.** The OH1 v2 results path is now `active/inbox/merged/…` (P5:14, :77), and it exists. F20's corner-c prescription is in: m is projected onto range(G_D) first (P5:19), MINRES-QLP or a least-squares solve is allowed (P5:20), and residuals are logged at 64/250/1000 iterations (P5:23).
- **R-H3: PASS.** The truncations are stated at P5:43–47 and in the fact name (P5:79). The order part is stated as not measured on MSE.
- **R-H1: FAIL (new form; text only).**
  - The round-2 fixes are in: with c excluded, I = b − a and O = d − b (P5:27); corner a is labelled whenever s_A ≠ 1 (P5:55).
  - The CE comparator recomputes to 0.932 without c (0.958 if max(O, 0) is taken after averaging) and 0.954 with c, matching P5:10–11.
  - But P5:26 reports every result with and without each CG corner, and compares the with-c MSE share, where c is projected onto range(G_D), against CE's 0.954. That 0.954 rests on F20's unprojected CG(250) iterate, which FACTS F20 calls "not −G_D⁺m". The two sides are different objects.
  - P5:9 still says "fails the validity rule below", though P5:24 dropped the 0.5 rule.
  - Fix: show 0.954 side by side only, labelled "not a G⁺ solve (F20)". Decide on the without-c comparison (0.932, with F20's θ_150 edge-bound label) until CE's corner c is redone with the same projection. Reword P5:9.
- **Non-blocking:**
  - The stall rule (P5:25) should name each corner's own right-hand side.
  - Give a source for the 12.1 s at P5:70 (`bso_A1s3_r1/state500.log:7`).
  - "Treated as exact at 1 seed" (P5:12) says more than charter §3 allows.
- **R-H0c: NOT_DONE_BEFORE** (no MSE split exists; OH4 not settled). **R-H14, R-H4, R-H11: PASS** (unchanged).
QUOTE: bs_optimizer/active/ON_HOLD_2026-11-28.md | **What would settle it:** the same validation at several states, both losses, 3 seeds, with the logs saved.
SIGN gate=P5 role=closed rule=R-H0c verdict=NOT_DONE_BEFORE by=closed_admin:c3 contract_md5=ffe7f3f74ecd737a7e86b2b82913d7b6 items=R-H0c
SIGN gate=P5 role=closed rule=ROW verdict=FAIL by=closed_admin:c3 contract_md5=ffe7f3f74ecd737a7e86b2b82913d7b6 items=R-H9,R-H14,R-H5,R-H1,R-H3,R-H4,R-H11
R-H0c: NOT_DONE_BEFORE
ROW: FAIL
