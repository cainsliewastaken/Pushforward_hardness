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

---
# Closed admin instance c3 (closed_admin:c3), 2026-11-29: re-audit. **This supersedes every earlier closed-instance verdict in this note** (that instance is retired after the CAL12 key dispute was upheld). Sub-audit: `$SCRATCH/hn_logs/held/closed_admin3/sub_P3.md` (HISTORY AUDITOR, parallel). The cited lines were re-read by me.
Contract: `$SCRATCH/hn_logs/held/active_admin/proposals/P3_theory_memory_estimator.md` (md5 22c7367cecfa580a7571443aa9f86aa3).
Decision (from the contract): which gain and second-moment averaging the memory direction's design uses.
Audited: P3 rev 2 (md5 22c7367c…).
- R-H0c: NOT_DONE_BEFORE, with a blocking finding. The derivation (χ > 0, unclipped and finite-dof cases, the variances, the averaging horizon) is not done before. But two things are wrong:
  - (a) The Needed? block omits merged theory/ESTIMATORS.md E1/E3/E4 and ACCOUNTS.md (4), which already give χ̂'s bias at χ = 0 and the pooling's equal-SNR truncation. Those parts are answered, and the "Tried before" claim "never derived" (P3:84) is false.
  - (b) P3:20 says "OH1-r3 step 2 does not wait for the derivation's audit. It names its estimator as … gain=pool … until the audited derivation replaces it" (repeated at P3:97). This is exactly the option the owner declined: STATUS.json OH1, "owner chose to wait for P3's derived estimator rather than run rev 7 on the pooled stand-in"; charter appendix, "OH1 waits for P3's derived memory gain estimator".
  Fix: delete P3:20 and P3:97, or replace them with "OH1 stays held until this derivation is audited (owner, option 2)". Cite E1/E3/E4 and ACCOUNTS (4), and state only the new parts.
- R-H14: FAIL. Running OH1-r3 step 2 on pool would take OH1 out of its hold on the same evidence the hold rests on (a1/a9/a10, oh1r3_miss.md), with no new owner decision. That is an unchanged return. Add OH1 (held for P3; P3 does not move it) to the movement history.
- R-H5: FAIL. Lookups miss the merged theory (above). The 0.11 figure is unsourced (the source gives 0.15). Line references are stale.
- R-H3: FAIL. M3's truncations are not stated: one scalar reading per direction, degree m (a parameter, OH5 note 3), off-diagonal covariance dropped, basis fixed between refreshes (DESIGN M3).
- R-H11: FAIL. The one-seed diagnostics (arms 9/10) are used as explanation (P3:13–17, :83) without a preliminary label.
- R-H1: PASS (estimator against Theorem 12's χ_k; pooling named a truncation). R-H9, R-H4: N/A.
QUOTE: bs_optimizer/active/ON_HOLD_2026-11-28.md | **Current status: on hold, held by the owner until P3**
SIGN gate=P3 role=closed rule=R-H0c verdict=NOT_DONE_BEFORE by=closed_admin:c3 contract_md5=22c7367cecfa580a7571443aa9f86aa3 items=R-H0c
SIGN gate=P3 role=closed rule=ROW verdict=FAIL by=closed_admin:c3 contract_md5=22c7367cecfa580a7571443aa9f86aa3 items=R-H9,R-H14,R-H5,R-H1,R-H3,R-H4,R-H11
R-H0c: NOT_DONE_BEFORE
ROW: FAIL

---
# Closed admin c3 (closed_admin:c3): delta re-check of P3 rev 2.1 (md5 7eb042e1ceb511b695578ca076c244df), 2026-11-29. Supersedes my rev-2 verdict above for the items named here.
Checked the diff against rev 2 (22c7367c…). Per its CHANGES, only line 7 and the two removed lines changed.
- **Fixed, R-H0c (b) and R-H14: PASS.** The lines planning OH1-r3 step 2 on gain=pool before the derivation are gone (grep: no "does not wait", no "step 2"). Line 7 now reads "the memory direction's next design (OH1 v4 and later); OH1 stays on hold until this derivation is audited (owner, 2026-11-29, option 2)". That agrees with the charter appendix ("OH1 waits for P3's derived memory gain estimator") and with STATUS.json OH1 next. P3 now moves nothing out of hold, and OH1 v4 on the audited gain would be new content, not an unchanged return.
- **R-H11: now PASS.** Line 11's blanket label ("all inputs unaudited or preliminary, labelled") plus "seed 5, unaudited" on the diagnostics meets the label rule. Their reading ("about 0.12 of the 0.16 miss") stays a preliminary input for "why now", not an explanation the derivation rests on.
- **Still FAIL (unchanged in rev 2.1; text-only fixes, no effect on the derivation's method):**
  - R-H0c (a) / R-H5: line 83 still says the pi1 and pool estimators were "never derived". The Needed?/Lookups blocks still omit theory/ESTIMATORS.md E1/E3/E4 and ACCOUNTS.md (4), which already give χ̂'s bias at χ = 0 (E[χ̂] ≈ 0.363, w ≈ 2/π) and pooling's equal-SNR truncation. Fix: cite them, and say the task derives only what they do not (χ > 0, the unclipped and finite-dof cases, the variances, the averaging horizon and drift).
  - R-H3: M3's truncations are not stated: one scalar reading per direction, degree m (a parameter, OH5 note 3), off-diagonal covariance dropped, basis fixed between refreshes (DESIGN M3). Fix: one line in the stop condition, and say whether item 2 is derived for m = 1 only.
- My items do not need a GPU or a run, and nothing is at risk of repetition or closure. These are the only two remaining closed-row items, each one line.
QUOTE: bs_optimizer/active/ON_HOLD_2026-11-28.md | **Current status: on hold, held by the owner until P3**
SIGN gate=P3 role=closed rule=R-H0c verdict=NOT_DONE_BEFORE by=closed_admin:c3 contract_md5=7eb042e1ceb511b695578ca076c244df items=R-H0c
SIGN gate=P3 role=closed rule=ROW verdict=FAIL by=closed_admin:c3 contract_md5=7eb042e1ceb511b695578ca076c244df items=R-H14,R-H5,R-H3,R-H11
R-H0c: NOT_DONE_BEFORE
ROW: FAIL

---
# Closed admin c3 (closed_admin:c3): delta re-check of P3 rev 2.2 (md5 d1e934449fb4b72b3765844ca0150507), 2026-11-29. Supersedes my rev-2.1 verdict above.
I checked the lines that CHANGES rev 2.2 names, against the cited files.
- **R-H0c (a) / R-H5: PASS.**
  - Line 40 of the Needed? block cites theory/ESTIMATORS.md E1, E3, E4 and ACCOUNTS.md (4) (merged 4a440d6), and its E3 values match ESTIMATORS lines 41–42: two halves 0.363 / 0.637; within-batch 0.151 / 0.484.
  - Line 85 now reads "analysed in part by ESTIMATORS E3–E4 and ACCOUNTS (4) (χ = 0 and the pool identity); the rest is not derived". The false "never derived" is gone.
  - Items 1–2 (lines 26, 29) keep only what those files do not give: χ > 0, the variances, pi1's time averaging, and E4's [open] estimator with horizon T_avg as a parameter.
  - The 0.37 → 0.15 at line 15 matches its cited source, held/theory_admin3/oh1r3_miss.md:113 ("0.37 → 0.15"), and is labelled one seed, preliminary.
- **R-H3: PASS.** Line 31 states M3's truncations: one scalar reading per direction; the conditional mean affine in the reading, Theorem 13 degree m a parameter, with items 1–2 derived for m = 1 and saying what m > 1 adds; off-diagonal covariance dropped. This meets OH5 note 3 ("m as a parameter").
- **Unchanged and PASS from rev 2.1:** R-H0c (b) and R-H14 (OH1 stays on hold until this derivation is audited; P3 moves nothing), and R-H11. Also PASS from rev 2: R-H1 (estimator against Theorem 12's χ_k). R-H9 and R-H4: N/A.
- My row is complete. P3 is a derivation with no GPU and no run. It repeats nothing closed or on hold, and it closes nothing.
QUOTE: bs_optimizer/active/ON_HOLD_2026-11-28.md | **Current status: on hold, held by the owner until P3**
SIGN gate=P3 role=closed rule=R-H0c verdict=NOT_DONE_BEFORE by=closed_admin:c3 contract_md5=d1e934449fb4b72b3765844ca0150507 items=R-H0c
SIGN gate=P3 role=closed rule=ROW verdict=PASS by=closed_admin:c3 contract_md5=d1e934449fb4b72b3765844ca0150507 items=R-H9,R-H14,R-H5,R-H1,R-H3,R-H11
R-H0c: NOT_DONE_BEFORE
ROW: PASS
