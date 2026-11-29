# Closed admin: P3 rev 1 (derive the memory estimator, gain and second-moment averaging; md5 c4de4c9aebd681602cf29e5c4fe36297)
Auditor: closed admin, calibrated this session; not the author. The lookups were done directly: the file is 53 lines, under the §2a split threshold; the cited lines were read.

Items:
- R-H0c: NOT_DONE_BEFORE. No derivation of the χ estimator or of the second-moment averaging exists in closed/, ON_HOLD or theory/; DESIGN calls it open. It is a derivation, not a measurement of something the theory gives, so it is not flawed by design. C8 is correctly not touched: this explains the gain, it does not tune SOAP. OH5 and OH3 are cited as served but not settled. That is right: OH5's settlement asks for the theory account first, then published SOAP at 3 seeds (ON_HOLD OH5), and closed-admin note 3 asks for "the per-direction gain as M3 states (with Lemma M3a's half-batch noise), per-tensor pooling as a stated truncation arm", which matches P3's items 2–3.
- R-H9: N/A (no closure). R-H14: PASS. "Movement history: OH5, OH3 (on hold; this does not move them)."
- R-H5: PASS. Lookups present; tried-before lists the pi1/pool estimators "never derived".
- R-H1: PASS. Estimator against the exact χ_k of Theorem 12; the pooled ratio is named a truncation.
- R-H3: PASS. Horizon T_avg is a parameter; the drift condition is stated; clipping is a stated variant.
- R-H4: N/A (no optimizer comparison).
- R-H11: PASS. The motivating numbers (P2, the OH1-r3 miss, F5) are labelled preliminary or unaudited and used only for "why now", not built on.

QUOTE FILE: bs_optimizer/active/ON_HOLD_2026-11-28.md
QUOTE: **What would settle it:** that account first (charter stage 3), then published SOAP at 3 seeds.

Required fixes: none.

R-H0c: NOT_DONE_BEFORE
ROW: PASS
