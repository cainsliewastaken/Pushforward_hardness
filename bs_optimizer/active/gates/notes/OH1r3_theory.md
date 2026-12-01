# Gate note: OH1-r3 (OH1 v3) — theory admin, instance theory_admin3, 2026-11-29

- **Audited:** `$SCRATCH/hn_logs/held/oh1/v3/CONTRACT.md`, rev 6.1, md5 135e73b2cca29a8f657ee5e2f3f23b9a. The run must use a committed copy with the same text (the contract pin, CHANGES 28).
- **Code read:** `held/oh1/v3/oh1.py`, md5 14479047485b9a949d81a3a9d996a0f4: the xsep path (lines 332 and 390–393) and pi1.
- **Calibration:** PASS this session (`$SCRATCH/hn_logs/held/theory_admin3/calibration.md`).
- **Earlier rounds:** rev 3 FAIL and rev 4 FAIL (R-H3 only). Details in `$SCRATCH/hn_logs/held/theory_admin3/gate_oh1_v3.md`; the noise analysis is in `oh1_v3_noise.md` there.
- **Authorship:** this instance did not write the contract or the code.

## R-H0a: what the theory already answers (unchanged since rev 3)
- **Not decided: the end loss after 600 steps.** BEST_STEP §8, verbatim: "Anything about more than one step or about the final loss." It is measured.
- **Answered (a computation, done): the cost per step.** It is counted, and T4 checks it against logged flops to within 0.2F.
- **Answered: the scale for a given u.** DESIGN O4, verbatim: "$\min_\eta\Phi_1(\eta u)$ is attained at $$\eta^*=-\frac{\bar g\cdot u}{u^\top Gu}$$".
- **Answered in direction only: the jsub cut.** BEST_STEP Theorem 12, verbatim: "the noisier a mode's reading, the less the step follows it". So a scale read on fewer sequences, not shrunk, follows more noise. The theory gives no magnitude over 600 steps.
- **M3's setting.** DESIGN §2, verbatim: "$d_t$ is a function of $\mathcal I_t$, and $\theta_{t+1}=\theta_t+d_t$". It holds with xsep=1. I checked the code:
  - the scale's sequences come from `ys.draw(min(a["jsub"], B), gsep)`, using their own generator, 7070+seed;
  - `xnext` is not called under xsep;
  - the training batches are unchanged.

## Delta, revs 5–6.1
- **R-H3: fixed.** The missing truncations are now stated. QUOTE: "**pi1's prior is the last estimate (persistence)** [truncation: no transport of these second moments between steps]". λ's pi1 averaging (lamavg=pi1) is stated as not derived and equal across arms. The orders ktr, gdeg and kedge are parameters, fixed at 1, and any other value raises (B2).
- **R-H00 and R-H8 (the noise step): done.**
  - Arms 7–8 are the lean=0 twins of arms 1–2.
  - The rule is: n = ⌈2(σ_r/0.005)²⌉; θ = max(0.01, 2·SE); "not resolved" is a possible outcome.
  - Non-blocking: QUOTE "σ_r is the spread of the lean=1 − lean=0 end differences, with the seed effect paired out." The 0.006 cut-off and the n formula are written for the per-run σ_r. That is the sd of the paired differences divided by √2. Applying them to the sd of the differences itself is conservative: it only adds seeds. State the √2.
- **Flop reconciliation: the worker's figure is correct, and my "about 2e12" was wrong.**
  - Step 1 is 600 × (8.87 + 6.00 + 9.32 + 6.45) F × 1.51e8 = 2.78e12 per seed, so 8.3e12 for 3 seeds.
  - The lean=1 lines are reused as arms 1–2 of the main run. So the new cost of the noise step is only arms 7–8: 600 × 15.77F × 1.51e8 × 3 = 4.3e12.
- **(b2), cadence of λ and the samp GG basis together (CODE_AUDIT F4): PASS on my row.**
  - λ and the samp basis are both estimates of G, so (b2) still names the operator.
  - Rev 6.1 states correctly that (b2) holds only under SOAP's zero-reading GG decay, and decides only "do not thin the sampled reading under SOAP's GG averaging".
  - Whether (b2) stays in the rule is the active admin's ruling.
- **Disclosed constants (owner rules 833f6be and 18ab70d): PASS.**
  - b2=0.95, pf=10 and the zero-reading decay come from published SOAP; their open derivation is DESIGN §1 item 3. etol and nback are in control arm 4 only.
  - Non-blocking (R-S2): "do not depend on their values" for (a) and (b1) overstates. Those differences are measured at fixed values of the constants, and their sizes may still interact with the constants, as (b2)'s does. Better wording: "are measured at SOAP's values".

## Prediction (unchanged where not stated; seed 5, end/floor)
| arm | step 600 (90% range) |
|---|---|
| 1 | 1.337 (1.315–1.36) |
| 6 | 1.345 (1.325–1.37) |
| 2 | 1.352 (1.33–1.375) |
| 3 | 1.347 |
| 4 | 1.347 |
| 5 | 1.349 |
| 7 (lean=0 twin of 1) | equal to arm 1 within ±σ_r |
| 8 (lean=0 twin of 2) | equal to arm 2 within ±σ_r |
| SOAP | 1.3604 |

- **σ_r:** 0.005 (0.003–0.011); P(σ_r ≤ 0.006) = 55%.
- **Differences:**
  - arm 6 − arm 1: +0.008 ± 0.010;
  - arm 2 − arm 6: +0.010 ± 0.010 (gne ties λ and the basis cadence).
- **Branches at n = 3:** P(b1) = 40%, P(b2) = 40%, P(a) = 35%. "Not resolved" is likely if σ_r > 0.006.
- **Instability:** P(any non-finite value in a decision arm) = 5%.

## Row
- R-H1: PASS
- R-H2: PASS
- R-H2a: PASS
- R-H2b: N/A (before the run)
- R-H3: PASS
- R-H6: PASS
- R-H7: PASS
- R-H8: PASS
- R-H11: PASS
- R-H14: PASS
- R-H00: PASS
- R-H0 (Needed? and Lookups present and correct): PASS

QUOTE FILE: $SCRATCH/hn_logs/held/oh1/v3/CONTRACT.md
QUOTE: **Its setting holds only with `xsep=1`** (rev 4): each training batch B_t is a fresh uniform draw, independent of the targets and of the earlier batches, and θ_{t+1} depends on B_t and on the separate scale sequences S_t, not on B_{t+1}.

R-H0a: PARTLY_ANSWERED
ROW: PASS

---
# Delta audit, rev 6.3.1 (CONTRACT.md md5 4de83f9c62304830a4e2fa91e042bb4e; theory admin 3)
- **The decision now rests on (a) against (b1) only (arm 6 − arm 1).** Rule: (b1) if D > θ; (a) if D < θ − 2·SE; otherwise "not resolved"; θ = max(0.01, 2·SE).
  - Sound: every outcome is distinct and noise-aware, and "not resolved" routes no effort.
  - (b2) is now a conditional number that opens the GG-averaging task if it exceeds θ. That is consistent with my rev 6.1 point that (b2) depends on the underived decay rule. PASS.
- **Both wording notes are folded in.**
  - QUOTE: "σ_r = sd(lean=1 − lean=0 end differences over the 6 pairs: arms 1 and 2 × 3 seeds) / √2, since each run carries noise σ_r." This is correct and matches the n formula.
  - "Measured at SOAP's values" is used for (a) and (b1).
- **Restated odds for the new rule.** D = arm 6 − arm 1 is predicted at +0.008, with sd 0.006 for the prediction and SE about 0.004 for the measurement once n is set by step 1. So θ = 0.01 and (a) needs D < 0.002.
  - P(b1) = 40%;
  - P(a) = 20%;
  - P(not resolved) = 40%.
- **The reported (b2), arm 2 − arm 6:** +0.010 ± 0.010, with gne tying the λ and samp-basis cadences. So P(> θ, which opens the GG-averaging task) = 45%.
  - The contract's line 206 carries the worker's 35% from my earlier λ-only figure (+0.007). My figure for the tied cadence is +0.010.
- **Other row items:** unchanged (PASS).

R-H0a: PARTLY_ANSWERED
ROW: PASS

---
DIAG arm 10 (arm 1, xsep=0, so the scale is read on the NEXT training batch via xfit, as v2; gain=pi1 kept; seed 5, 600 steps): predicted 1.490 (90% 1.45–1.52), P(≤ 1.37) = 10%. Reasoning: R-H2b cause (1) is the per-direction clipped pi1 gain (mean χ ≈ 0.47, so u is noise-filled and η* shrinks 3–10× from k≈50). xsep only changes where â₁ and uᵀGu are read, and both reads are unbiased and independent of u, so the curve should track arm 1 (1.4971). The xfit pre-fit of the next reading along u touches one direction per step: a few 1e-3 either way. Reading rule (rev 6.4 appendix) checked: sound, with σ_r ≈ 0.003, far below the 1.37 cut. Wording fix: arm 10 reads on the NEXT training batch (xfit), not "the training batch". The cap is tested by neither arm (T4 ruled it out to k=100).

R-H0a: PARTLY_ANSWERED
ROW: PASS

---
DIAG scored (seed 5, step 600): arm 10 (xsep=0) 1.4987, my prediction 1.490 (1.45–1.52): held; xsep has no effect (arm 10 equals arm 1 within σ_r). Arm 9 (gain=pool) 1.3741, my prediction 1.345 (1.33–1.37): missed narrowly; direction held (it recovers 75% of the gap). Reading: "the gain estimator" (1.374 is about 1.3 σ_r above the 1.37 cut and about 40 σ_r below arm 10). Remaining +0.042 against v2: opens after k≈100, so not the cap. It points to the pooled gain staying at 0.15–0.27 against an effective 0.1 for const (M4: the gain should decay). Step 2: gain=pool [stated truncation], edge=none, xsep=1, control arm 3 (const) kept. Details in held/theory_admin3/oh1r3_miss.md.

R-H0a: PARTLY_ANSWERED
ROW: PASS

---
# Run scoring (SWARM_SETUP §2b, R-H2b0; theory admin 3)
Values: end/floor at step 600, from `$SCRATCH/hn_logs/bso_OH1_v3_ce/*.json`. Predictions: this note §3 and the rev 6.x deltas.
Reasons cite `held/theory_admin3/oh1r3_miss.md` and theory/ESTIMATORS.md.

SCORED: OH1_T3c | v3 defaults equal v2 (max abs held diff 0) | max abs held diff 0, flops and eta equal | held | T3C OK
SCORED: OH1_T6 | finite; F/step(20-100) within 0.05 of 8.87 / 6.62 / 6.00 | finite; 8.883 / 6.633 / 6.013 | held | T6 OK
SCORED: OH1_T6 (printed chi) | none written; F5 measures pooled chi 0.046–0.224 on CE | mean chi 0.43–0.50 over 100 steps, all three arms | missed | the per-direction clipped pi1 estimate (ESTIMATORS E3); this was visible before step 1, and no gate compared it with F5
SCORED: OH1r3_smoke | smoke passes (REPRO OK, ALLDONE) | REPRO OK 1.3642, ALLDONE | held | smoke criteria only
SCORED: OH1r3_s1_a1_s5 | 1.337 (1.315–1.36) | no measurement (provenance) | missed | exit 4: a mid-run bench commit (PROVENANCE CHANGED); rerun as _r2
SCORED: OH1r3_s1_a2_s5 | 1.352 (1.33–1.375) | no measurement (provenance) | missed | exit 4: mid-run commit; rerun as _r2
SCORED: OH1r3_s1_a7_s5 | equal to arm 1 within sigma_r | no measurement (provenance) | missed | exit 4: mid-run commit; rerun as _r2
SCORED: OH1r3_s1_a8_s5 | equal to arm 2 within sigma_r | no measurement (provenance) | missed | exit 4: mid-run commit; rerun as _r2
SCORED: OH1r3_s1_a1_s5_r2 | 1.337 (1.315–1.36) | 1.4971 | missed | cause (1): the per-direction 1-dof clipped chi stand-in fills u with noise, and eta* shrinks 3–10x (ESTIMATORS E3)
SCORED: OH1r3_s1_a2_s5_r2 | 1.352 (1.33–1.375) | 1.4933 | missed | as arm 1 (same estimator)
SCORED: OH1r3_s1_a7_s5_r2 | equal to arm 1 within sigma_r (absolute 1.337) | 1.4944 (twin difference 0.0027) | held | twin criterion held; absolute missed as arm 1
SCORED: OH1r3_s1_a8_s5_r2 | equal to arm 2 within sigma_r (absolute 1.352) | 1.4977 (twin difference 0.0044) | held | twin criterion held; absolute missed as arm 2
SCORED: OH1r3_s1_a1_s6 | SOAP − 0.022 = 1.2948 (±0.015) | 1.4476 | missed | as arm 1 s5
SCORED: OH1r3_s1_a1_s7 | SOAP − 0.042 = 1.3066 (±0.015) | 1.4597 | missed | as arm 1 s5
SCORED: OH1r3_s1_a2_s6 | SOAP − 0.007 = 1.3098 (±0.015) | 1.4406 | missed | as arm 1 s5
SCORED: OH1r3_s1_a2_s7 | SOAP − 0.027 = 1.3216 (±0.015) | 1.4679 | missed | as arm 1 s5
SCORED: OH1r3_s1_a7_s6 | equal to arm 1 within sigma_r | 1.4522 (twin difference 0.0046) | held | twin criterion
SCORED: OH1r3_s1_a7_s7 | equal to arm 1 within sigma_r | 1.4634 (twin difference 0.0037) | held | twin criterion
SCORED: OH1r3_s1_a8_s6 | equal to arm 2 within sigma_r | 1.4427 (twin difference 0.0021) | held | twin criterion
SCORED: OH1r3_s1_a8_s7 | equal to arm 2 within sigma_r | 1.4625 (twin difference 0.0054) | held | twin criterion
SCORED: OH1r3_s1 (sigma_r) | 0.005 (0.003–0.011); P(sigma_r ≤ 0.006) 55% | 0.0030 | held | n = 3 under the rule; lean's 2.4e-4 offset bounded at ≲ 0.0045 (oh1r3_miss.md)
SCORED: OH1r3_s1 (arm 2 − arm 1) | +0.015 ± 0.010 | −0.004 / −0.007 / +0.008, mean −0.001 | missed | measured with the stand-in gain, so it does not read as a cost-cut effect
SCORED: OH1r3_diag_smoke_a9 | smoke passes | REPRO OK, ALLDONE | held | smoke criteria
SCORED: OH1r3_diag_smoke_a10 | smoke passes | REPRO OK, ALLDONE | held | smoke criteria
SCORED: OH1r3_diag_a9_s5 | 1.345 (1.33–1.37) | 1.3741 | missed | narrow (0.004, about 1.3 sigma_r above the range); direction held (recovers 75% of the gap); the pooled chi stays at 0.15–0.27 late (ESTIMATORS E4, M4)
SCORED: OH1r3_diag_a10_s5 | 1.490 (1.45–1.52) | 1.4987 | held | xsep has no effect; equals arm 1 within sigma_r

R-H0a: PARTLY_ANSWERED
ROW: PASS

---
# Scoring corrections (theory admin instance 5, theory_admin:t5, 2026-11-29 15:55), on the knowledge admin's verified flags (`held/knowledge_admin4/FLAGS_2026-11-29.md` FLAG-3, FLAG-4; ledger `held/knowledge_admin4/ledger/OH1.md` lines 37, 49). Each SCORED line below supersedes the line with the same label above.
Decision (OH1r3_active.md, R-H00): the decision is a single identified cut (scale read, arm 1 → 6); no DECISION key line exists in that older-format note, so none is copied here.
QUOTE: bs_optimizer/theory/ESTIMATORS.md | Where the true gain is 0, the clipped single-reading estimate makes the step follow the batch reading with weight about 0.48–0.64.
- (a) The four provenance-failed step-1 runs finished: `bso_OH1_v3_ce/failed_provchange_1506/ce_s5_a{1,2,7,8}.json` hold full 600-step ends (read by me: 1.497139, 1.493328, 1.494369, 1.497724), equal to the _r2 reruns. Exit 4 was the end-of-run PROVENANCE CHANGED check (one bench commit mid-run). So "no measurement" was wrong: they are measurements with a provenance flag, and they confirm the _r2 values (rerun equal to 6 digits).
- (b) The rev 3 prediction "pi1 against const: 0 ± 0.02 (not measured with jvp; pool was +0.01 at k=100)" (`held/oh1/v3/dbg/CONTRACT_rev3.md:138`) was never scored. Like-for-like debug (CE seed 5, 100 steps, both eta=line, `dbg_oh1_gpu1/log.txt:13, 23`): pi1 − const = +0.1406. "Not measured with jvp" was also false (pi1 jvp debugs 1.8875, 1.8432). The prediction is missed by 7× its band. R-H2b: cause (1), the per-direction clipped single-reading estimator (E3); the prediction failed R-H8, because it was not derived from the measured behaviour of the code's estimator that existed at the time.
- (c) Arm 9 (gain=pool) χ, predicted "Mean pooled χ is about 0.1–0.25, as in F5 with transport, and η is about 0.01–0.02 at k=100" (`held/theory_admin3/oh1r3_miss.md:66`): run mean of the 60 logged χ = 0.172 (min 0.033, max 0.367), held; at k = 100 χ = 0.27, 0.02 above the band, missed narrowly; η at k = 100 = 0.0128, held. Against F5 (pooled along SOAP, CE 0.02: 0.046–0.224): inside on the run mean and late (0.15–0.20 from k = 400), above early (0.34–0.37 at k ≤ 30). Different optimizer state (OH1 with transport), so a comparison, not a contradiction.
- (d) FLAG-4, pi1's χ against F5: the pi1 means 0.41–0.58 (0.43–0.50 in the T6 print) lie 2–10× above F5's 0.046–0.224, and also above the single-reading 1-dof value E[χ̂] = 0.36 at χ = 0 (E3). So pi1's time averaging and kurtosis rule raise χ̂'s bias further, rather than lowering it. That is a new, scoreable statement for P3's item 1 (the effect of pi1's averaging): predicted sign "raises the bias", now measured.
SCORED: OH1r3_s1_a1_s5 | 1.337 (1.315–1.36) | 1.4971 (provenance flag: one mid-run bench commit; equal to _r2) | missed | as _r2: cause (1), per-direction clipped chi (ESTIMATORS E3)
SCORED: OH1r3_s1_a2_s5 | 1.352 (1.33–1.375) | 1.4933 (provenance flag; equal to _r2) | missed | as arm 1
SCORED: OH1r3_s1_a7_s5 | equal to arm 1 within sigma_r (absolute 1.337) | 1.4944 (provenance flag; twin difference 0.0027) | held | twin criterion held; absolute missed as arm 1
SCORED: OH1r3_s1_a8_s5 | equal to arm 2 within sigma_r (absolute 1.352) | 1.4977 (provenance flag; twin difference 0.0044) | held | twin criterion held; absolute missed as arm 2
SCORED: OH1_v3_rev3_pi1_vs_const | 0 ± 0.02 | +0.1406 (100-step debug, eta=line, like for like) | missed | cause (1) per-direction clipped chi (E3); R-H8: the basis "not measured with jvp" was false
SCORED: OH1r3_diag_a9_s5 (chi) | mean pooled chi 0.1–0.25; eta 0.01–0.02 at k=100 | run mean 0.172; chi 0.27 at k=100; eta 0.0128 at k=100 | held | run mean and eta held; k=100 chi 0.02 above the band
R-H0a: PARTLY_ANSWERED
ROW: PASS
- Erratum to (d) above (theory_admin:t5): the true χ along OH1 is not known to be 0, so pi1's 0.41–0.58 above the 1-dof single-reading value 0.36 at χ = 0 does not by itself show that pi1's averaging raises the bias; it shows pi1 sits above E3's χ = 0 values and 2–10× above F5's pooled values. No sign was predicted beforehand; the averaging effect stays P3 item 1's question.
R-H0a: PARTLY_ANSWERED
ROW: PASS

## Miss triage (owner PS12 rule) — theory_admin:tm5, 2026-11-30
Every missed SCORED label of OH1-r3 gets a routing line. Per-step causes first (target, estimator, readout, code). Task status: STATUS.json OH1 = on_hold_inconclusive, next "superseded by the OH1v4 entry (derived gain, MEMORY_GAIN); OH1-r3 RUN lines are not to be run". No current decision reads any OH1-r3 number.
Group G-OH1r3-prov (first attempts, SCORED L116–L119): no measurement; cause = code/provenance (a mid-run bench commit tripped PROVENANCE CHANGED, exit 4), not theory; rerun as _r2 and the flagged originals rescored at L150–L153. Nothing open.
Group G-OH1r3-pi1 (measured misses, SCORED L120–L121, L124–L127, L150–L151, L154): cause = the ESTIMATOR — gain=pi1, the per-direction clipped single-reading gain, a stand-in for M3's χ (theory/ACCOUNTS.md L35–L36; theory/ESTIMATORS.md E3 L30; theory/MEMORY_GAIN.md Theorem 1 L110 and Proposition 2 L163 explain its upward effective weight and why it does not average). Target, readout and code ruled out in the cited lines. Explained, and the design moved to the predictable pooled gain (OH1 v4).
Group G-OH1r3-diag (SCORED L136): the late pooled-gain gap (pool +0.04 vs v2's fixed 0.1; ACCOUNTS.md L44) is the question now carried by OH1 v4 and its derived-gain why-task BESTGAIN (WHY-OPEN at MSEgap_theory.md L846–L849, OHCE_theory.md L210–L211). Routed there, not reopened here.
MISS-ROUTED: OH1r3_s1_a1_s5 | no task: see group lines "G-OH1r3-prov" (L116, aborted) and "G-OH1r3-pi1" (L150, measured) above; explained at theory/ACCOUNTS.md L35–L36, superseded by OH1 v4
MISS-ROUTED: OH1r3_s1_a2_s5 | no task: see group lines "G-OH1r3-prov" (L117) and "G-OH1r3-pi1" (L151) above; explained at theory/ACCOUNTS.md L35–L36, superseded by OH1 v4
MISS-ROUTED: OH1r3_s1_a7_s5 | no task: see group line "G-OH1r3-prov" above (L118 aborted; rescored held at L152)
MISS-ROUTED: OH1r3_s1_a8_s5 | no task: see group line "G-OH1r3-prov" above (L119 aborted; rescored held at L153)
MISS-ROUTED: OH1r3_s1_a1_s5_r2 | no task: see group line "G-OH1r3-pi1" above (pi1 clipped single-reading gain; ESTIMATORS E3)
MISS-ROUTED: OH1r3_s1_a2_s5_r2 | no task: see group line "G-OH1r3-pi1" above (same estimator as arm 1)
MISS-ROUTED: OH1r3_s1_a1_s6 | no task: see group line "G-OH1r3-pi1" above (pi1 clipped single-reading gain)
MISS-ROUTED: OH1r3_s1_a1_s7 | no task: see group line "G-OH1r3-pi1" above (pi1 clipped single-reading gain)
MISS-ROUTED: OH1r3_s1_a2_s6 | no task: see group line "G-OH1r3-pi1" above (pi1 clipped single-reading gain)
MISS-ROUTED: OH1r3_s1_a2_s7 | no task: see group line "G-OH1r3-pi1" above (pi1 clipped single-reading gain)
MISS-ROUTED: OH1_v3_rev3_pi1_vs_const | no task: see group line "G-OH1r3-pi1" above (pi1 vs const +0.1406; cause (1) E3; its basis "not measured with jvp" was false, ACCOUNTS.md L47 area)
MISS-ROUTED: OH1r3_diag_a9_s5 | no task: see group line "G-OH1r3-diag" above (late pooled-gain gap; why carried by BESTGAIN, WHY-OPEN MSEgap_theory.md L846–L849)

## Routing fix (DEBTROUTE format) — theory_admin:tm5 (fork), 2026-11-30
Two gate-counted misses had no routing line (DEBTROUTE_code.md MUST 1: the gate's SCOREDLINE counts a qualifier before the first "|"). R-H2b, per-step causes first:
- OH1_T6 (the "(printed chi)" line, L114, the last counting OH1_T6 line): (i) target: none written for chi; F5's pooled 0.046–0.224 was the only reference; (ii) ESTIMATOR, the cause: gain=pi1 is the per-direction clipped single-reading gain, a stand-in for M3's χ (theory/ESTIMATORS.md E3; theory/MEMORY_GAIN.md Theorem 1 and Proposition 2: stuck at κ = 1 or 0, E χ̂ ≈ 0.36–0.53 at χ = 0 for any law); (iii) readout: mean over tensors and 100 steps, as printed; (iv) code: pi1_update verbatim in MEMORY_GAIN's check, no bug. Explained; pi1 is superseded by OH1 v4's ppool. No decision reads it.
- OH1r3_s1 (the "(arm 2 − arm 1)" line, L133): (i) target: the cost-cut arm's effect, which the prediction assumed was measurable; (ii) ESTIMATOR, the cause: both arms ran with the pi1 stand-in gain, whose noise dominated both ends (1.44–1.50 vs 1.29–1.35 predicted; G-OH1r3-pi1 above), so the difference does not measure the cost cut; (iii) readout: paired per seed, 3 seeds, σ_r 0.003; (iv) code: twins reproduce within σ_r (a7/a8). Superseded by OH1 v4; OH1-r3 RUN lines are not to be run.
MISS-ROUTED: OH1_T6 | no task: explained at bs_optimizer/theory/ESTIMATORS.md E3 and MEMORY_GAIN.md Theorem 1 / Proposition 2 (pi1 clipped single-reading gain); superseded by OH1 v4's ppool gain; no decision reads it
MISS-ROUTED: OH1r3_s1 | no task: the arm 2 − arm 1 difference was measured with the pi1 stand-in gain (group G-OH1r3-pi1 above), so it cannot read as a cost-cut effect; superseded by OH1 v4; no decision reads it
