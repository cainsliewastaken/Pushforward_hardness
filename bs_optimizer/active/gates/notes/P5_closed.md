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
